"""
shared/base_agent.py
The one agent loop every agent in this repository extends.

Subclasses set `system_prompt` and `tools` and override `handle_tool_call`.
Everything that has to be right once, for 111 agents, lives here:

* configuration from the environment (model, token limit, iteration cap), never hardcoded
* retries with backoff and a request timeout (the SDK's, configured, not re-implemented)
* prompt caching on the system prompt and tool definitions, which every turn of the loop resends
* a tool call that raises is returned to the model as an error result instead of crashing the run
* token accounting per run, with cost when the operator sets their per-million-token rates
* an optional spend cap per run (AGENT_MAX_COST_USD) that stops the loop before the next model call
* an optional JSONL trace of every model call and tool call, for debugging and evals
* a tool the agent did not declare is refused before it runs
* a tool that reaches outside is never run by the loop: it is held for a person (shared/approvals.py)
"""

from __future__ import annotations

import json
import os
import sys
import time
import uuid
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from anthropic import Anthropic
from dotenv import load_dotenv
from rich.console import Console
from rich.markdown import Markdown

from shared import approvals, effects

load_dotenv()

console = Console()

MODEL = os.environ.get("AGENT_MODEL", "claude-sonnet-5-5")
MAX_TOKENS = int(os.environ.get("AGENT_MAX_TOKENS", "4096"))
MAX_ITERATIONS = int(os.environ.get("AGENT_MAX_ITERATIONS", "10"))
TIMEOUT_S = float(os.environ.get("AGENT_TIMEOUT_S", "120"))
MAX_RETRIES = int(os.environ.get("AGENT_MAX_RETRIES", "3"))
MAX_COST_ENV = "AGENT_MAX_COST_USD"   # read at run time, so a test or a CI job can set it per run
MAX_TOOL_RESULT_CHARS = 20_000  # a runaway tool result must not blow the context window
MAX_HOLDS = int(os.environ.get("AGENT_MAX_HOLDS", "2"))  # held actions before the run stops asking
REPO = Path(__file__).resolve().parent.parent
HELD = ("Held: this needs a person's approval and has not been sent (request {request}). "
        "Do not call it again. Finish your answer and say that it is waiting.")


@dataclass
class Usage:
    """Tokens used by one agent. Cost is only reported when rates are configured: no invented prices."""

    calls: int = 0
    input_tokens: int = 0
    output_tokens: int = 0
    cache_read_tokens: int = 0
    cache_write_tokens: int = 0
    tool_calls: int = 0
    tool_errors: int = 0
    seconds: float = 0.0
    stop_reasons: list[str] = field(default_factory=list)

    def add(self, usage: Any) -> None:
        self.calls += 1
        if usage is None:
            return
        self.input_tokens += getattr(usage, "input_tokens", 0) or 0
        self.output_tokens += getattr(usage, "output_tokens", 0) or 0
        self.cache_read_tokens += getattr(usage, "cache_read_input_tokens", 0) or 0
        self.cache_write_tokens += getattr(usage, "cache_creation_input_tokens", 0) or 0

    def cost_usd(self) -> float | None:
        """Cost from AGENT_PRICE_IN / AGENT_PRICE_OUT (USD per million tokens), or None if unset.

        Cache reads and writes are billed as a multiple of the input rate; the factors are configurable
        (AGENT_CACHE_READ_FACTOR, default 0.1; AGENT_CACHE_WRITE_FACTOR, default 1.25).
        """
        p_in, p_out = os.environ.get("AGENT_PRICE_IN"), os.environ.get("AGENT_PRICE_OUT")
        if not (p_in and p_out):
            return None
        read_factor = float(os.environ.get("AGENT_CACHE_READ_FACTOR", "0.1"))
        write_factor = float(os.environ.get("AGENT_CACHE_WRITE_FACTOR", "1.25"))
        tokens_in = (
            self.input_tokens
            + self.cache_read_tokens * read_factor
            + self.cache_write_tokens * write_factor
        )
        return round((tokens_in * float(p_in) + self.output_tokens * float(p_out)) / 1e6, 6)

    def as_dict(self) -> dict[str, Any]:
        d: dict[str, Any] = dict(self.__dict__)
        d["cost_usd"] = self.cost_usd()
        return d


class BaseAgent:
    """
    Base agent class. Subclass this and override:
      - system_prompt: str
      - tools: list[dict]
      - handle_tool_call(tool_name, tool_input) -> str
    """

    system_prompt: str = "You are a helpful AI agent."
    tools: list[dict] = []
    model: str = MODEL
    run_id: str | None = None   # one id per run(), on every trace line and every request for approval
    chain_id: str | None = None  # set by code that runs several agents in a row, so their traces can be joined
    spent_before: float = 0.0    # USD the earlier steps of that chain spent: the cap is for the chain, not per step

    def __init__(self) -> None:
        self.client = Anthropic(
            api_key=os.environ.get("ANTHROPIC_API_KEY"),
            max_retries=MAX_RETRIES,  # the SDK retries 429, 5xx and connection errors with backoff
            timeout=TIMEOUT_S,
        )
        self.conversation_history: list[dict] = []
        self.usage = Usage()
        self.held: list[dict[str, str]] = []    # what the last run left waiting for a person
        self._trace_path = self._open_trace()

    # ------------------------------------------------------------------ hook for subclasses

    def handle_tool_call(self, tool_name: str, tool_input: dict) -> str:
        """Override in subclass to handle tool calls."""
        return f"Tool '{tool_name}' not implemented."

    # ------------------------------------------------------------------ request building

    def _system_blocks(self) -> list[dict]:
        # The system prompt and tools are identical on every turn of the loop, so they are
        # marked cacheable: turns 2..n read them from cache instead of paying for them again.
        return [{"type": "text", "text": self.system_prompt, "cache_control": {"type": "ephemeral"}}]

    def _tool_defs(self) -> list[dict]:
        if not self.tools:
            return []
        defs = [dict(t) for t in self.tools]
        defs[-1] = {**defs[-1], "cache_control": {"type": "ephemeral"}}  # one breakpoint caches every tool
        return defs

    def _request(self) -> dict[str, Any]:
        kwargs: dict[str, Any] = {
            "model": self.model,
            "max_tokens": MAX_TOKENS,
            "system": self._system_blocks(),
            "messages": self.conversation_history,
        }
        if self.tools:
            kwargs["tools"] = self._tool_defs()
        return kwargs

    # ------------------------------------------------------------------ tool execution

    def _module(self) -> str:
        """This agent's file inside the repo, so an approved request can find the code that carries it out."""
        # Agents are loaded from their file by path (CLI, MCP server, evals), so the module is often not in
        # sys.modules. The file of the class's own handler is the one that is always there.
        file = getattr(sys.modules.get(type(self).__module__), "__file__", None) \
            or type(self).handle_tool_call.__code__.co_filename
        try:
            return Path(file).resolve().relative_to(REPO).as_posix()
        except ValueError:
            return ""

    def _gate(self, name: str, tool_input: Any) -> tuple[str, bool] | None:
        """What the loop answers instead of running the tool, or None when the tool may run.

        Two checks, both before any tool code runs. The name must be one this agent declared. And a tool
        whose effect is external, or unknown, is recorded for a person and not run.
        """
        if name not in {t["name"] for t in self.tools}:
            self.usage.tool_errors += 1
            self._trace("refused", name=name, reason="not declared")
            return f"Refused: this agent has no tool called {name}.", True
        if effects.effect_of(name) != effects.EXTERNAL:
            return None
        try:
            payload = tool_input if isinstance(tool_input, dict) else {"input": tool_input}
            request = approvals.request(agent=type(self).__name__, module=self._module(),
                                        run=self.run_id or "", tool=name, payload=payload)
        except (approvals.ApprovalError, OSError) as e:   # a request that can't be recorded is not run either
            self.usage.tool_errors += 1
            self._trace("refused", name=name, reason=str(e))
            return f"Refused: {e}", True
        self.held.append({"request": request, "tool": name})
        self._trace("hold", name=name, input=tool_input, request=request)   # written before anything could run
        return HELD.format(request=request), False

    def _run_tool(self, tool_use: Any) -> dict[str, Any]:
        self.usage.tool_calls += 1
        started = time.monotonic()
        gated = self._gate(tool_use.name, tool_use.input)
        if gated is not None:
            block: dict[str, Any] = {"type": "tool_result", "tool_use_id": tool_use.id, "content": gated[0]}
            if gated[1]:
                block["is_error"] = True
            return block
        try:
            result, is_error = str(self.handle_tool_call(tool_use.name, tool_use.input)), False
        except Exception as e:  # a broken tool is information for the model, not a crash for the user
            result, is_error = f"{type(e).__name__}: {e}", True
            self.usage.tool_errors += 1
        if len(result) > MAX_TOOL_RESULT_CHARS:
            cut = len(result) - MAX_TOOL_RESULT_CHARS
            result = result[:MAX_TOOL_RESULT_CHARS] + f"\n[truncated {cut} chars]"
        self._trace(
            "tool",
            name=tool_use.name,
            input=tool_use.input,
            is_error=is_error,
            chars=len(result),
            ms=round((time.monotonic() - started) * 1000),
        )
        block = {"type": "tool_result", "tool_use_id": tool_use.id, "content": result}
        if is_error:
            block["is_error"] = True
        return block

    def _waiting(self) -> str:
        """Said by code at the end of a run that left something held, so the user is told whatever the model wrote."""
        if not self.held:
            return ""
        lines = "\n".join(f"- {h['tool']}, request {h['request']}" for h in self.held)
        return ("\n\nWaiting for a person's approval. Nothing was sent.\n" + lines
                + "\nTo read and decide one, at a terminal: python -m shared.approvals approve <request> --by \"Your name\"")

    # ------------------------------------------------------------------ the loop

    def _max_cost(self) -> float | None:
        """The per-run cap in USD, or None. A cap without prices can't be enforced, so it is refused."""
        cap = os.environ.get(MAX_COST_ENV)
        if not cap:
            return None
        if self.usage.cost_usd() is None and not (os.environ.get("AGENT_PRICE_IN") and os.environ.get("AGENT_PRICE_OUT")):
            raise ValueError(f"{MAX_COST_ENV} needs AGENT_PRICE_IN and AGENT_PRICE_OUT to know what a run costs")
        return float(cap)

    def run(self, user_message: str) -> str:
        """Run the agent on a user message, executing the agentic loop."""
        started = time.monotonic()
        cap = self._max_cost()
        self.run_id, self.held = uuid.uuid4().hex[:12], []
        self.conversation_history.append({"role": "user", "content": user_message})
        try:
            for _ in range(MAX_ITERATIONS):
                own = self.usage.cost_usd()
                spent = None if own is None else round(own + self.spent_before, 6)
                if cap is not None and spent is not None and spent >= cap:
                    self._trace("budget_stop", cost_usd=spent, cap_usd=cap)
                    return (f"Stopped at the spend cap: {spent:.4f} USD of {cap:.4f} USD ({MAX_COST_ENV})."
                            + self._waiting())
                response = self.client.messages.create(**self._request())
                self.usage.add(getattr(response, "usage", None))
                stop = getattr(response, "stop_reason", None) or "end_turn"
                self.usage.stop_reasons.append(stop)
                self._trace("model", stop_reason=stop, usage=self.usage.as_dict())

                tool_uses = [b for b in response.content if b.type == "tool_use"]
                final_text = "\n".join(b.text for b in response.content if b.type == "text").strip()

                if tool_uses:
                    self.conversation_history.append({"role": "assistant", "content": response.content})
                    results = []
                    for tool_use in tool_uses:
                        console.print(f"[dim]→ Using tool: {tool_use.name}[/dim]")
                        results.append(self._run_tool(tool_use))
                    self.conversation_history.append({"role": "user", "content": results})
                    if len(self.held) >= MAX_HOLDS:   # it has been told once; asking again changes nothing
                        self._trace("hold_stop", held=len(self.held))
                        return "Stopped: this run asked more than once for actions that need a person." + self._waiting()
                    continue

                if stop == "max_tokens":
                    final_text += "\n\n[Output stopped at the token limit; raise AGENT_MAX_TOKENS.]"
                self.conversation_history.append({"role": "assistant", "content": final_text})
                return final_text + self._waiting()

            return "Max iterations reached. Please try again with a more specific request." + self._waiting()
        finally:
            self.usage.seconds = round(self.usage.seconds + time.monotonic() - started, 3)
            self._trace("run_end", usage=self.usage.as_dict())

    # ------------------------------------------------------------------ tracing

    def _open_trace(self) -> Path | None:
        trace_dir = os.environ.get("AGENT_TRACE_DIR")
        if not trace_dir:
            return None
        Path(trace_dir).mkdir(parents=True, exist_ok=True)
        stamp = time.strftime("%Y%m%d-%H%M%S")
        # the last part keeps two agents of one class, started in the same second, in separate files
        return Path(trace_dir) / f"{type(self).__name__}-{stamp}-{os.getpid()}-{uuid.uuid4().hex[:6]}.jsonl"

    def _trace(self, event: str, **data: Any) -> None:
        if self._trace_path is None:
            return
        line = {"ts": time.time(), "agent": type(self).__name__, "model": self.model, "run": self.run_id,
                "chain": self.chain_id, "event": event, **data}
        with self._trace_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(line, default=str) + "\n")

    # ------------------------------------------------------------------ interactive use

    def chat(self) -> None:
        """Interactive chat loop for the agent."""
        console.print("\n[bold]Agent ready.[/bold] Type 'exit' to quit.\n")
        while True:
            try:
                user_input = input("You: ").strip()
                if user_input.lower() in ("exit", "quit"):
                    break
                if not user_input:
                    continue
                response = self.run(user_input)
                console.print("\n[bold]Agent:[/bold]")
                console.print(Markdown(response))
                console.print(
                    f"[dim]{self.usage.input_tokens} in / {self.usage.output_tokens} out tokens, "
                    f"{self.usage.cache_read_tokens} read from cache[/dim]\n"
                )
            except KeyboardInterrupt:
                break
