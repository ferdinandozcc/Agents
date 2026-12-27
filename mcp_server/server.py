"""MCP server: the agent library as tools for Claude Code, Claude Desktop or any MCP client.

    python -m mcp_server.server            # stdio transport, for a client on the same machine
    python -m mcp_server.server --http     # the same tools at http://127.0.0.1:8000/mcp, for a workflow tool such as n8n

Register it in Claude Code with the `.mcp.json` at the repo root, then ask, for example,
"use the agents server to draft this week's status report from these updates".

Design choices
* Only the agents that have evals and stay off the network are exposed by default (13). An agent
  without evals can still be useful, but a tool other agents call without a human reading every
  answer should have proven output. AGENTS_MCP_EXPOSE=evaluated+network adds the evaluated agents
  that fetch pages (1), and AGENTS_MCP_EXPOSE=all opens the full catalog.
* `run_agent` runs one agent on one task and returns its answer plus token usage, so the caller
  can see what each delegation cost.
* The catalog is also a resource, so a client can read what exists without calling anything.
* The agents in this repo are hosts that call tools. This server is the other side: a host it does not
  control calls it, so every call is untrusted input. The agent id must be one that is exposed, the task is
  bounded in size, and the agent's limits (workspace, effects, approvals, switch, spend cap) apply as for
  any run. The caller is not identified, so the trace cannot say who asked.
* `run_flow` runs a coded chain (today: release, from a PRD to stories to release notes) on a document the caller
  sends, in a workspace of its own, and returns what the chain wrote and every reason it stopped. It delivers
  nothing: the answer goes back to the caller and to nobody else.
* Over HTTP the server asks for a bearer token (AGENTS_MCP_TOKEN) and refuses to start without one. It listens on
  this machine only unless AGENTS_MCP_HOST says otherwise. The same token opens POST /flows/release, the same chain
  as plain JSON for tools that speak HTTP and not MCP.
* The caller can't approve anything. An action that needs a person is held (shared/approvals.py) and comes
  back in `held`; a person at the machine that runs this server decides it at a terminal.
"""
from __future__ import annotations

import hmac
import importlib.util
import json
import os
import shutil
import sys
import tempfile
import threading
from dataclasses import asdict
from pathlib import Path
from typing import Any

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

from shared.catalog import CATALOG

# The server is called by a host it does not control, so every call is untrusted input: the agent id is checked
# against what is exposed, and the task is text of a bounded size that the agent treats as material to work on.
MAX_TASK_CHARS = int(os.environ.get("AGENTS_MCP_MAX_TASK_CHARS", "20000"))
MAX_DOCUMENT_CHARS = int(os.environ.get("AGENTS_MCP_MAX_DOCUMENT_CHARS", "60000"))
ROOT = Path(__file__).resolve().parent.parent
FLOWS = {"release": "product/release_pipeline/pipeline.py"}      # the coded chains a caller may run, by name
_one_flow_at_a_time = threading.Lock()                           # a chain's workspace is set for the whole process

server = MCPServer(
    name="agents",
    instructions=(
        "A library of task agents (status reports, risk registers, retros, velocity, release notes, "
        "PRDs, RICE roadmaps, change plans...). Call list_agents first, then run_agent with one task. "
        "Agents marked 'evaluated' are graded in CI for invented numbers and missing items."
    ),
)


def exposed() -> list[dict]:
    records = json.loads(CATALOG.read_text())
    choice = os.environ.get("AGENTS_MCP_EXPOSE", "evaluated")
    if choice == "all":
        return records
    # An evaluated agent that reaches the network stays off unless it is asked for. Having evals says its answers
    # are checked. It does not make it safe to let any caller's task decide which addresses this server fetches.
    return [r for r in records if r["tested"] == "evaluated" and (choice == "evaluated+network" or "network" not in r.get("touches", []))]


def make_agent(rec: dict) -> Any:
    """Build an agent instance. Kept separate so tests can swap in an agent with a fake model."""
    from evals.discover import ROOT, load
    _, cls = load(ROOT / rec["path"])
    return cls()


@server.tool(description="List the agents this server exposes: id, category, test level and what each does.")
def list_agents(category: str | None = None) -> list[dict]:
    return [
        {k: r[k] for k in ("id", "category", "tested", "description")}
        for r in exposed()
        if category is None or r["category"] == category
    ]


@server.tool(description="Run one agent on one task. Returns the agent's answer, the tokens it used and any "
                         "action held for a person's approval, which this server can't give.")
def run_agent(agent_id: str, task: str) -> dict:
    rec = next((r for r in exposed() if r["id"] == agent_id), None)
    if rec is None:
        known = ", ".join(r["id"] for r in exposed())
        raise ToolError(f"unknown or unexposed agent '{agent_id}'. Exposed: {known}")
    if not isinstance(task, str) or not task.strip():
        raise ToolError("the task must be a text")
    if len(task) > MAX_TASK_CHARS:
        raise ToolError(f"the task is too long ({len(task)} characters, limit {MAX_TASK_CHARS})")
    agent = make_agent(rec)
    answer = agent.run(task)
    return {"agent": agent_id, "answer": answer, "usage": agent.usage.as_dict(),
            "held": list(getattr(agent, "held", []))}


def load_flow(name: str) -> Any:
    """The chain's module. Kept separate so tests can hand its agents a scripted model."""
    path = ROOT / FLOWS[name]
    spec = importlib.util.spec_from_file_location(f"flow_{name}", path)
    if spec is None or spec.loader is None:
        raise ToolError(f"the {name} flow could not be loaded")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[f"flow_{name}"] = mod
    spec.loader.exec_module(mod)
    return mod


def flow(name: str, document: str, shipped: list[str] | None = None, version: str = "next", **kw: Any) -> dict:
    """Run one coded chain on a document the caller sent. Everything the caller sends is untrusted input."""
    if name not in FLOWS:
        raise ToolError(f"unknown flow '{name}'. Flows: {', '.join(FLOWS)}")
    if not isinstance(document, str) or not document.strip():
        raise ToolError("the document must be a text")
    if len(document) > MAX_DOCUMENT_CHARS:
        raise ToolError(f"the document is too long ({len(document)} characters, limit {MAX_DOCUMENT_CHARS})")
    if shipped is not None and not (isinstance(shipped, list) and all(isinstance(s, str) and len(s) <= 20 for s in shipped)
                                    and len(shipped) <= 200):
        raise ToolError("shipped must be a list of story ids")
    if not isinstance(version, str) or not version.strip() or len(version) > 30 or "\n" in version:
        raise ToolError("the version must be a short text on one line")
    chain = load_flow(name)
    work = Path(tempfile.mkdtemp(prefix="flow-"))
    with _one_flow_at_a_time:
        before = os.environ.get("AGENT_WORKSPACE")
        os.environ["AGENT_WORKSPACE"] = str(work)
        try:
            (work / "prd.md").write_text(document, encoding="utf-8")
            res = asdict(chain.run("prd.md", shipped=shipped, version=version.strip(), deliver=False, **kw))
            texts = {f: (work / f).read_text(encoding="utf-8") for f in res["files"] if (work / f).is_file()}
        finally:
            if before is None:
                os.environ.pop("AGENT_WORKSPACE", None)
            else:
                os.environ["AGENT_WORKSPACE"] = before
            shutil.rmtree(work, ignore_errors=True)
    return {"flow": name, **{k: res[k] for k in ("status", "reason", "chain", "requirements", "stories", "shipped", "notes",
                                                  "unmentioned", "cost_usd")},
            "documents": texts,
            "delivered": False}                     # never: what a caller does with the answer is the caller's to hold


@server.tool(description="Run a coded chain on a document. Flow 'release': from a PRD whose requirements have ids (FR-1) "
                         "to user stories and, when `shipped` lists the stories that shipped, to release notes. Returns "
                         "status 'done' or 'stopped' with the reason, the tracing between requirements, stories and "
                         "notes, and the documents written. It delivers nothing and can't be told to.")
def run_flow(flow_name: str, document: str, shipped: list[str] | None = None, version: str = "next") -> dict:
    return flow(flow_name, document, shipped, version)


class BearerOnly:
    """Lets a request through only with the server's token. Everything else gets 401 and never reaches a tool."""

    def __init__(self, app: Any, token: str) -> None:
        self.app, self.token = app, token.encode()

    async def __call__(self, scope: dict, receive: Any, send: Any) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        given = dict(scope.get("headers") or []).get(b"authorization", b"")
        if not hmac.compare_digest(given, b"Bearer " + self.token):
            await send({"type": "http.response.start", "status": 401,
                        "headers": [(b"content-type", b"application/json"), (b"www-authenticate", b"Bearer")]})
            await send({"type": "http.response.body", "body": b'{"error": "a bearer token is needed"}'})
            return
        await self.app(scope, receive, send)


def http_app(token: str, host: str = "127.0.0.1") -> Any:
    """The MCP endpoint at /mcp and the release chain as plain JSON at POST /flows/release, both behind the token."""
    from starlette.requests import Request
    from starlette.responses import JSONResponse
    from starlette.routing import Route

    async def release(request: Request) -> JSONResponse:
        try:
            body = await request.json()
            if not isinstance(body, dict):
                raise ValueError("the body must be a JSON object")
            out = flow("release", body.get("document", ""), body.get("shipped"), body.get("version", "next"))
        except (ToolError, ValueError) as e:
            return JSONResponse({"status": "refused", "reason": str(e)}, status_code=400)
        return JSONResponse(out)

    app = server.streamable_http_app(host=host)
    app.router.routes.append(Route("/flows/release", release, methods=["POST"]))
    return BearerOnly(app, token)


def serve_http() -> int:
    token = os.environ.get("AGENTS_MCP_TOKEN", "")
    if len(token) < 24:
        print("AGENTS_MCP_TOKEN is not set, or is shorter than 24 characters. Over HTTP anyone who can reach the port "
              "can call the agents, so the server does not start without a token.")
        return 1
    import uvicorn
    host, port = os.environ.get("AGENTS_MCP_HOST", "127.0.0.1"), int(os.environ.get("AGENTS_MCP_PORT", "8000"))
    uvicorn.run(http_app(token, host), host=host, port=port, log_level="warning")
    return 0


@server.resource("agents://catalog", description="The full agent catalog as JSON.")
def catalog() -> str:
    return CATALOG.read_text()


if __name__ == "__main__":
    if "--http" in sys.argv:
        sys.exit(serve_http())
    server.run("stdio")
