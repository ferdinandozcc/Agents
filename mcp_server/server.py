"""MCP server: the agent library as tools for Claude Code, Claude Desktop or any MCP client.

    python -m mcp_server.server        # stdio transport

Register it in Claude Code with the `.mcp.json` at the repo root, then ask, for example,
"use the agents server to draft this week's status report from these updates".

Design choices
* Only the agents that have evals are exposed by default (13). An agent without evals can still be
  useful, but a tool other agents call without a human reading every answer should have proven
  output. AGENTS_MCP_EXPOSE=all opens the full catalog.
* `run_agent` runs one agent on one task and returns its answer plus token usage, so the caller
  can see what each delegation cost.
* The catalog is also a resource, so a client can read what exists without calling anything.
* The agents in this repo are hosts that call tools. This server is the other side: a host it does not
  control calls it, so every call is untrusted input. The agent id must be one that is exposed, the task is
  bounded in size, and the agent's limits (workspace, effects, approvals, switch, spend cap) apply as for
  any run. The caller is not identified, so the trace cannot say who asked.
* The caller can't approve anything. An action that needs a person is held (shared/approvals.py) and comes
  back in `held`; a person at the machine that runs this server decides it at a terminal.
"""
from __future__ import annotations

import json
import os
from typing import Any

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

from shared.catalog import CATALOG

# The server is called by a host it does not control, so every call is untrusted input: the agent id is checked
# against what is exposed, and the task is text of a bounded size that the agent treats as material to work on.
MAX_TASK_CHARS = int(os.environ.get("AGENTS_MCP_MAX_TASK_CHARS", "20000"))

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
    if os.environ.get("AGENTS_MCP_EXPOSE", "evaluated") == "all":
        return records
    return [r for r in records if r["tested"] == "evaluated"]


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


@server.resource("agents://catalog", description="The full agent catalog as JSON.")
def catalog() -> str:
    return CATALOG.read_text()


if __name__ == "__main__":
    server.run("stdio")
