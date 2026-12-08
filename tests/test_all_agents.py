"""Structural tests for every agent: it loads, it is configured correctly, its tools are wired, its loop runs.

No API key and no network: the client is faked and outbound HTTP is blocked.
"""
import copy
from pathlib import Path
from types import SimpleNamespace

import pytest

from evals.discover import ROOT, agent_paths, load

COMMON = {"fetch_url", "read_file", "write_file", "get_current_time"}
PATHS = agent_paths()
IDS = [str(p.relative_to(ROOT).parent) for p in PATHS]


def test_finds_all_agents():
    assert len(PATHS) == 108


@pytest.fixture(params=PATHS, ids=IDS)
def agent(request):
    mod, cls = load(request.param)
    assert cls is not None, "no agent class found"
    return mod, cls


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    import httpx

    def blocked(*a, **k):
        raise RuntimeError("network disabled in tests")
    monkeypatch.setattr(httpx, "get", blocked)
    monkeypatch.setattr(httpx, "post", blocked)
    monkeypatch.setattr(httpx.Client, "send", blocked)


def test_has_its_own_system_prompt(agent):
    from shared.base_agent import BaseAgent
    _, cls = agent
    assert cls.system_prompt != BaseAgent.system_prompt and len(cls.system_prompt) >= 100


def test_tools_are_valid_and_unique(agent):
    _, cls = agent
    names = [t["name"] for t in cls.tools]
    assert len(names) == len(set(names)), f"duplicate tools: {names}"   # the API rejects duplicate names
    for t in cls.tools:
        assert t.get("description") and t.get("input_schema", {}).get("type") == "object", t["name"]


def _dummy(schema):
    props = schema.get("properties", {})
    out = {}
    for k in schema.get("required", []):
        typ = props.get(k, {}).get("type", "string")
        out[k] = {"string": "example", "integer": 1, "number": 1, "boolean": True, "array": [], "object": {}}.get(typ, "example")
    return out


def test_every_declared_tool_has_a_handler(agent, tmp_path, monkeypatch):
    mod, cls = agent
    monkeypatch.chdir(tmp_path)              # any file a tool writes stays in a temp folder
    for name, val in vars(mod).items():      # including data files an agent keeps next to its agent.py
        if isinstance(val, Path) and val.suffix:
            monkeypatch.setattr(mod, name, tmp_path / val.name)
    a = cls()
    for t in cls.tools:
        if t["name"] in COMMON:
            continue
        result = a.handle_tool_call(t["name"], _dummy(t["input_schema"]))
        assert isinstance(result, str), t["name"]
        assert not result.startswith("Unknown tool"), f"{t['name']} is declared but not handled"


class _Fake:
    def __init__(self):
        self.calls = []
        self.messages = self

    def create(self, **kw):
        self.calls.append(copy.deepcopy(kw))
        return SimpleNamespace(content=[SimpleNamespace(type="text", text="ok")])


def test_loop_runs_and_sends_prompt_and_tools(agent):
    _, cls = agent
    a = cls()
    a.client = _Fake()
    assert a.run("hello") == "ok"
    kw = a.client.calls[0]
    assert kw["system"][0]["text"] == cls.system_prompt
    assert [t["name"] for t in kw.get("tools", [])] == [t["name"] for t in cls.tools]
