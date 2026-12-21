"""The shared agent loop, tested with a fake client: no API key, no network."""
import copy
import os
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ.setdefault("ANTHROPIC_API_KEY", "test-key")

import pytest  # noqa: E402

from shared import base_agent, effects  # noqa: E402
from shared.base_agent import BaseAgent  # noqa: E402


@pytest.fixture(autouse=True)
def lookup_is_harmless(monkeypatch):
    """A tool the registry doesn't list is held, so these tests say what their one tool does."""
    monkeypatch.setitem(effects.EFFECTS, "lookup", effects.NONE)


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
    assert kw["system"][0]["text"] == a.system_prompt
    assert [t["name"] for t in kw["tools"]] == [t["name"] for t in a.tools]


def test_system_prompt_and_tools_are_cached():
    a = EchoAgent([[text("ok")]])
    a.run("hi")
    kw = a.client.calls[0]
    assert kw["system"][-1]["cache_control"] == {"type": "ephemeral"}
    assert kw["tools"][-1]["cache_control"] == {"type": "ephemeral"}
    assert "cache_control" not in a.tools[-1], "caching must not mutate the agent's tool definitions"


class BrokenToolAgent(EchoAgent):
    def handle_tool_call(self, name, inp):
        raise KeyError("missing field")


def test_a_tool_that_raises_becomes_an_error_result_not_a_crash():
    a = BrokenToolAgent([[tool("lookup", {})], [text("recovered")]])
    assert a.run("go") == "recovered"
    result = a.client.calls[1]["messages"][-1]["content"][0]
    assert result["is_error"] is True and "KeyError" in result["content"]
    assert a.usage.tool_errors == 1


def test_usage_is_counted_and_cost_only_when_rates_are_set(monkeypatch):
    u = SimpleNamespace(input_tokens=1000, output_tokens=500, cache_read_input_tokens=4000,
                        cache_creation_input_tokens=0)
    a = EchoAgent([[text("ok")]])
    a.client.create = lambda **kw: SimpleNamespace(content=[text("ok")], usage=u, stop_reason="end_turn")
    a.run("hi")
    assert (a.usage.input_tokens, a.usage.output_tokens, a.usage.cache_read_tokens) == (1000, 500, 4000)
    monkeypatch.delenv("AGENT_PRICE_IN", raising=False)
    assert a.usage.cost_usd() is None            # no rates configured: no invented price
    monkeypatch.setenv("AGENT_PRICE_IN", "3")
    monkeypatch.setenv("AGENT_PRICE_OUT", "15")
    assert a.usage.cost_usd() == round((1000 + 4000 * 0.1) * 3 / 1e6 + 500 * 15 / 1e6, 6)


def test_max_tokens_stop_is_flagged():
    a = EchoAgent([[text("half")]])
    a.client.create = lambda **kw: SimpleNamespace(content=[text("half")], stop_reason="max_tokens")
    assert "token limit" in a.run("long")


def test_trace_is_written_when_enabled(tmp_path, monkeypatch):
    monkeypatch.setenv("AGENT_TRACE_DIR", str(tmp_path))
    a = EchoAgent([[tool("lookup", {})], [text("done")]])
    a.run("go")
    import json
    events = [json.loads(line)["event"] for f in tmp_path.iterdir() for line in f.read_text().splitlines()]
    assert events == ["model", "tool", "model", "run_end"]


def test_spend_cap_stops_before_the_next_model_call(monkeypatch):
    u = SimpleNamespace(input_tokens=100_000, output_tokens=10_000, cache_read_input_tokens=0, cache_creation_input_tokens=0)
    replies = [[tool("lookup", {})], [tool("lookup", {}, "t2")], [text("done")]]
    a = EchoAgent(replies)
    a.client.create = lambda **kw: SimpleNamespace(content=replies.pop(0), usage=u, stop_reason="tool_use")
    monkeypatch.setenv("AGENT_PRICE_IN", "3")
    monkeypatch.setenv("AGENT_PRICE_OUT", "15")
    monkeypatch.setenv("AGENT_MAX_COST_USD", "0.5")     # one call costs 0.45 USD, two cost 0.90
    out = a.run("hi")
    assert out.startswith("Stopped at the spend cap") and a.usage.calls == 2 and len(replies) == 1


def test_a_spend_cap_without_prices_is_refused(monkeypatch):
    monkeypatch.delenv("AGENT_PRICE_IN", raising=False)
    monkeypatch.delenv("AGENT_PRICE_OUT", raising=False)
    monkeypatch.setenv("AGENT_MAX_COST_USD", "1")
    try:
        EchoAgent([[text("ok")]]).run("hi")
    except ValueError as e:
        assert "AGENT_PRICE_IN" in str(e)
    else:
        raise AssertionError("a cap that can't be measured must not be silently ignored")
