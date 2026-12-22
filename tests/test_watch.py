"""Who is watching: an answer traced end to end, the models in use and their owner, and MCP calls as untrusted input."""
import asyncio
import copy
import datetime
import hashlib
import json
import os
import re
import sys
import warnings
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("ANTHROPIC_API_KEY", "test-key")

from shared import tools  # noqa: E402
from shared.base_agent import BaseAgent  # noqa: E402


def sha(text):
    return hashlib.sha256(str(text).encode()).hexdigest()[:16]


class Reader(BaseAgent):
    tools = [tools.READ_FILE_TOOL]

    def __init__(self, replies):
        super().__init__()
        self.replies, self.calls = list(replies), []
        self.client = SimpleNamespace(messages=self)

    def create(self, **kw):
        self.calls.append(copy.deepcopy(kw))
        return SimpleNamespace(content=self.replies.pop(0))

    def handle_tool_call(self, name, inp):
        return tools.dispatch_common_tool(name, inp)


# answers: watch
def test_an_answer_can_be_traced_end_to_end(tmp_path, monkeypatch):
    """From the answer back to the task, through every tool result the model was shown, by ids and fingerprints."""
    ws = tmp_path / "ws"
    ws.mkdir()
    (ws / "brief.md").write_text("The budget is 40,000 EUR.")
    monkeypatch.setenv("AGENT_WORKSPACE", str(ws))
    monkeypatch.setenv("AGENT_TRACE_DIR", str(tmp_path / "traces"))
    call = SimpleNamespace(type="tool_use", name="read_file", input={"path": "brief.md"}, id="t1")
    a = Reader([[call], [SimpleNamespace(type="text", text="The budget is 40,000 EUR.")]])
    task = "What is the budget?"
    answer = a.run(task)
    (file,) = (tmp_path / "traces").iterdir()
    lines = [json.loads(line) for line in file.read_text().splitlines()]
    assert [e["event"] for e in lines] == ["model", "tool", "model", "run_end"] and {e["run"] for e in lines} == {a.run_id}
    end, tool = lines[-1], lines[1]
    assert end["task_sha"] == sha(task) and end["answer_sha"] == sha(answer)
    shown = a.calls[1]["messages"][-1]["content"][0]["content"]                # what the model was given back
    assert tool["name"] == "read_file" and tool["input"] == {"path": "brief.md"} and tool["result_sha"] == sha(shown)
    # a changed answer, a changed tool result or another task no longer matches the trace
    assert end["answer_sha"] != sha(answer + " ") and tool["result_sha"] != sha("The budget is 4,000 EUR.") and end["task_sha"] != sha("x")
    assert answer not in file.read_text() and "40,000" not in file.read_text()    # fingerprints, not copies


def test_a_run_that_crashes_still_closes_its_trace_and_claims_no_answer(tmp_path, monkeypatch):
    monkeypatch.setenv("AGENT_TRACE_DIR", str(tmp_path / "traces"))
    a = Reader([])
    with pytest.raises(IndexError):
        a.run("task")
    (file,) = (tmp_path / "traces").iterdir()
    end = json.loads(file.read_text().splitlines()[-1])
    assert end["event"] == "run_end" and end["answer_sha"] is None and end["task_sha"] == sha("task")


# answers: watch
def test_every_model_in_use_has_an_owner_a_data_class_and_a_review_date():
    """models.json is the list. A model named in the loop or in a workflow and missing from it fails here."""
    listed = {m["model"]: m for m in json.loads((ROOT / "models.json").read_text())}
    used = set()
    for f in [ROOT / "shared" / "base_agent.py", *(ROOT / ".github" / "workflows").glob("*.yml"), ROOT / ".env.example"]:
        used |= set(re.findall(r"claude-[a-z]+-\d[\d-]*\d", f.read_text()))
    assert used and used <= set(listed), f"in use but not listed: {sorted(used - set(listed))}"
    assert set(listed) <= used, f"listed but not in use: {sorted(set(listed) - used)}"
    for name, m in listed.items():
        for field in ("vendor", "used_for", "owner", "data_class", "review_by"):
            assert str(m.get(field, "")).strip(), f"{name} has no {field}"
        due = datetime.date.fromisoformat(m["review_by"])
        if due < datetime.date.today():      # said out loud, not a red build: a calendar date must not block a fix
            warnings.warn(f"{name} was due for review on {due}", stacklevel=1)


# answers: watch
def test_a_call_to_the_mcp_server_is_untrusted_input(monkeypatch):
    from mcp_server import server as srv
    made = []
    monkeypatch.setattr(srv, "make_agent", lambda rec: made.append(rec["id"]) or SimpleNamespace(
        run=lambda task: "ok", usage=SimpleNamespace(as_dict=lambda: {}), held=[]))

    def call(agent_id, task):
        return asyncio.run(srv.server.call_tool("run_agent", {"agent_id": agent_id, "task": task}))
    for agent_id, task in (("status_report", ""), ("status_report", "   "), ("status_report", "x" * (srv.MAX_TASK_CHARS + 1)),
                           ("meeting_scheduler", "book it"), ("../../shared/base_agent", "x"), ("no_such_agent", "x")):
        with pytest.raises(Exception, match="task must be a text|too long|unknown or unexposed"):
            call(agent_id, task)
    assert made == []                                            # nothing was even built for a refused call
    call("status_report", "x" * srv.MAX_TASK_CHARS)
    assert made == ["status_report"]
    names = sorted(t.name for t in asyncio.run(srv.server.list_tools()))
    assert names == ["list_agents", "run_agent"]                 # no tool that approves, flips the switch or delivers
