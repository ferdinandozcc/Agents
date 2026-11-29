"""The shared agent loop, tested with a fake client: no API key, no network."""
import copy
import os
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ.setdefault("ANTHROPIC_API_KEY", "test-key")

from shared import base_agent  # noqa: E402
from shared.base_agent import BaseAgent  # noqa: E402


def text(t):
    return SimpleNamespace(type="text", text=t)


def tool(name, inp, i="t1"):
    return SimpleNamespace(type="tool_use", name=name, input=inp, id=i)


class FakeClient:
    def __init__(self, replies):
        self.replies, self.calls = list(replies), []
        self.messages = self

    def create(self, **kw):
        self.calls.append(copy.deepcopy(kw))
        return SimpleNamespace(content=self.replies.pop(0))


class EchoAgent(BaseAgent):
    tools = [{"name": "lookup", "description": "x", "input_schema": {"type": "object", "properties": {}}}]

    def __init__(self, replies):
        super().__init__()
        self.client = FakeClient(replies)
        self.seen = []

    def handle_tool_call(self, name, inp):
        self.seen.append((name, inp))
        return "42 items"


def test_returns_text_when_no_tool_is_called():
    a = EchoAgent([[text("done")]])
    assert a.run("hi") == "done"
    assert len(a.client.calls) == 1


def test_executes_tools_and_feeds_results_back():
    a = EchoAgent([[tool("lookup", {"q": "x"})], [text("found 42 items")]])
    assert a.run("count") == "found 42 items"
    assert a.seen == [("lookup", {"q": "x"})]
    last_user = a.client.calls[1]["messages"][-1]
    assert last_user["role"] == "user" and last_user["content"][0]["type"] == "tool_result"
    assert last_user["content"][0]["content"] == "42 items"


def test_stops_after_max_iterations():
    loops = [[tool("lookup", {}, i=str(n))] for n in range(base_agent.MAX_ITERATIONS)]
    a = EchoAgent(loops)
    assert a.run("loop").startswith("Max iterations reached")
    assert len(a.client.calls) == base_agent.MAX_ITERATIONS


def test_sends_system_prompt_and_tools():
    a = EchoAgent([[text("ok")]])
    a.run("hi")
    kw = a.client.calls[0]
    assert kw["system"] == a.system_prompt and kw["tools"] == a.tools
