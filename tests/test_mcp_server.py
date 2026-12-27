"""The MCP server, tested the way a client uses it: over stdio for the protocol, in-process for behaviour."""
import asyncio
import json
import os
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("ANTHROPIC_API_KEY", "test-key")

from mcp import ClientSession  # noqa: E402
from mcp.client.stdio import StdioServerParameters, stdio_client  # noqa: E402

from mcp_server import server as srv  # noqa: E402


def _text(result):
    return [json.loads(c.text) for c in result.content]


def test_a_real_client_can_connect_over_stdio_and_list_tools():
    async def go():
        params = StdioServerParameters(command=sys.executable, args=["-m", "mcp_server.server"], cwd=str(ROOT),
                                       env={**os.environ, "ANTHROPIC_API_KEY": "test-key"})
        async with stdio_client(params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                tools = await session.list_tools()
                return sorted(t.name for t in tools.tools)
    assert asyncio.run(go()) == ["list_agents", "run_agent", "run_flow"]


def test_only_evaluated_agents_are_exposed_by_default(monkeypatch):
    monkeypatch.delenv("AGENTS_MCP_EXPOSE", raising=False)
    listed = _text(asyncio.run(srv.server.call_tool("list_agents", {})))
    assert len(listed) == 13 and {a["tested"] for a in listed} == {"evaluated"}
    # an evaluated agent that fetches pages is not reachable by any caller unless that is asked for
    assert "competitor_intel" not in {a["id"] for a in listed}
    assert "fetch_url" in next(r for r in json.loads(srv.CATALOG.read_text()) if r["id"] == "competitor_intel")["tools"]
    monkeypatch.setenv("AGENTS_MCP_EXPOSE", "evaluated+network")
    wider = _text(asyncio.run(srv.server.call_tool("list_agents", {})))
    assert len(wider) == 14 and "competitor_intel" in {a["id"] for a in wider}
    monkeypatch.setenv("AGENTS_MCP_EXPOSE", "all")
    assert len(_text(asyncio.run(srv.server.call_tool("list_agents", {})))) == 111


def test_run_agent_returns_answer_and_usage(monkeypatch):
    class FakeAgent:
        usage = SimpleNamespace(as_dict=lambda: {"input_tokens": 10, "output_tokens": 5})

        def run(self, task):
            return f"report for: {task}"
    monkeypatch.setattr(srv, "make_agent", lambda rec: FakeAgent())
    out = _text(asyncio.run(srv.server.call_tool("run_agent", {"agent_id": "status_report", "task": "week 49"})))[0]
    assert out["answer"] == "report for: week 49" and out["usage"]["input_tokens"] == 10


def test_unexposed_agent_is_refused(monkeypatch):
    monkeypatch.delenv("AGENTS_MCP_EXPOSE", raising=False)
    from mcp.server.mcpserver.exceptions import ToolError
    with pytest.raises(ToolError, match="unexposed"):   # a deliberate ToolError reaches the client with its message
        asyncio.run(srv.server.call_tool("run_agent", {"agent_id": "email_triage", "task": "x"}))
