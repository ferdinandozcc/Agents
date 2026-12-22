"""The two switches and the trace masking. No API key, no network."""
import copy
import json
import os
import random
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("ANTHROPIC_API_KEY", "test-key")

from shared import approvals, effects, redact, switch, tools  # noqa: E402
from shared.base_agent import BaseAgent  # noqa: E402

SEND = {"name": "send_offer", "description": "Send.", "input_schema": {"type": "object", "properties": {}}}
NOTE = {"name": "log_note", "description": "Keep a note.", "input_schema": {"type": "object", "properties": {}}}


def text(t):
    return SimpleNamespace(type="text", text=t)


def call(name, inp, i="t1"):
    return SimpleNamespace(type="tool_use", name=name, input=inp, id=i)


class Desk(BaseAgent):
    tools = [tools.READ_FILE_TOOL, tools.WRITE_FILE_TOOL, tools.FETCH_URL_TOOL, tools.GET_CURRENT_TIME_TOOL, SEND, NOTE]

    def __init__(self, replies, during=None):
        super().__init__()
        self.replies, self.calls, self.during, self.ran = list(replies), [], during or {}, []
        self.client = SimpleNamespace(messages=self)

    def create(self, **kw):
        self.calls.append(copy.deepcopy(kw))
        if len(self.calls) in self.during:
            self.during[len(self.calls)]()                   # a person flips the switch while the model is thinking
        return SimpleNamespace(content=self.replies.pop(0))

    def handle_tool_call(self, name, inp):
        self.ran.append(name)
        out = tools.dispatch_common_tool(name, inp)
        return out if out is not None else "noted"


@pytest.fixture
def world(tmp_path, monkeypatch):
    ws = tmp_path / "workspace"
    ws.mkdir()
    (ws / "brief.md").write_text("the brief")
    monkeypatch.setenv("AGENT_WORKSPACE", str(ws))
    monkeypatch.setenv("AGENT_APPROVALS_DIR", str(tmp_path / "approvals"))
    monkeypatch.setitem(effects.EFFECTS, "send_offer", effects.EXTERNAL)
    monkeypatch.setitem(effects.EFFECTS, "log_note", effects.STATE)
    return SimpleNamespace(ws=ws, tmp=tmp_path)


def shown(agent, turn):
    return [r["content"] for r in agent.calls[turn]["messages"][-1]["content"]]


# ------------------------------------------------------------------ the drill

# answers: stop
def test_flipped_to_read_only_mid_run_the_next_write_is_refused_and_reading_goes_on(world):
    """The drill: the flag is flipped while a run is under way, and writes stop at the next tool call."""
    steps = [[call("write_file", {"path": "a.md", "content": "1"})],
             [call("write_file", {"path": "b.md", "content": "2"}), call("read_file", {"path": "brief.md"}, "t2"),
              call("log_note", {}, "t3"), call("send_offer", {}, "t4"), call("fetch_url", {"url": "https://example.org"}, "t5"),
              call("get_current_time", {}, "t6")],
             [text("done")]]
    a = Desk(steps, during={2: lambda: switch.flip(switch.READ_ONLY, "Ana Ruiz")})
    assert a.run("work") == "done"
    assert shown(a, 1)[0].startswith("File written") and (world.ws / "a.md").exists()
    write, read, note, send, fetch, clock = shown(a, 2)
    assert all(r.startswith("Refused") and "switched off right now (read-only)" in r for r in (write, note, send, fetch))
    assert read == "the brief" and not clock.startswith("Refused")
    assert not (world.ws / "b.md").exists() and a.ran == ["write_file", "read_file", "get_current_time"]
    assert a.held == [] and not (world.tmp / "approvals").exists()         # not even a request is recorded


# answers: stop
def test_flipped_to_stop_mid_run_no_further_model_call_is_made(world):
    steps = [[call("read_file", {"path": "brief.md"})], [call("read_file", {"path": "brief.md"}, "t2")], [text("never said")]]
    a = Desk(steps, during={2: lambda: switch.flip(switch.STOP, "Ana Ruiz")})
    out = a.run("work")
    assert out.startswith("Stopped: the stop switch is on") and len(a.calls) == 2
    assert shown_error(a) and a.ran == ["read_file"]                       # the tool call made under stop did not run
    b = Desk([[text("hello")]])
    assert b.run("hi").startswith("Stopped") and b.calls == []             # and a new run doesn't start


def shown_error(agent):
    return agent.conversation_history[-1]["content"][0]["content"].startswith("Refused")


def test_back_to_run_everything_works_again(world):
    switch.flip(switch.STOP, "Ana Ruiz")
    switch.flip(switch.RUN, "Ana Ruiz")
    a = Desk([[call("write_file", {"path": "a.md", "content": "1"})], [text("done")]])
    assert a.run("work") == "done" and (world.ws / "a.md").read_text() == "1"


# ------------------------------------------------------------------ it fails closed

@pytest.mark.parametrize("content", ["", "on", "RUN", "read only", "run-fast\n", "\nrun"])
def test_a_switch_file_that_says_anything_else_is_stop(world, content):
    switch.path().write_text(content)
    assert switch.state() == switch.STOP and tools.write_file("a.md", "x").startswith("Refused")


def test_a_switch_file_the_agents_could_write_to_is_stop(world, monkeypatch):
    for inside in (world.ws / "switch", world.ws / "deep" / "switch"):
        monkeypatch.setenv("AGENT_SWITCH_FILE", str(inside))
        assert switch.state() == switch.STOP


def test_a_switch_file_that_cannot_be_read_is_stop(world, monkeypatch):
    folder = world.tmp / "a-folder"
    folder.mkdir()
    monkeypatch.setenv("AGENT_SWITCH_FILE", str(folder))
    assert switch.state() == switch.STOP


def test_the_environment_sets_it_for_one_process_and_the_file_wins(world, monkeypatch):
    assert switch.state() == switch.RUN
    monkeypatch.setenv("AGENT_SWITCH", "read-only")
    assert switch.state() == switch.READ_ONLY and tools.write_file("a.md", "x").startswith("Refused")
    monkeypatch.setenv("AGENT_SWITCH", "nonsense")
    assert switch.state() == switch.STOP
    switch.flip(switch.RUN, "Ana Ruiz")
    assert switch.state() == switch.RUN


def test_every_kind_of_effect_is_decided(world):
    """A new kind of effect must be placed on one side of read-only on purpose."""
    switch.flip(switch.READ_ONLY, "x")
    assert {k: switch.blocks(k) for k in effects.KINDS} == {
        effects.NONE: False, effects.READ: False, effects.WRITE: True, effects.STATE: True,
        effects.NETWORK: True, effects.EXTERNAL: True}
    switch.flip(switch.STOP, "x")
    assert all(switch.blocks(k) for k in effects.KINDS)


# ------------------------------------------------------------------ the tools check too, and so does the approval line

def test_the_tools_refuse_by_themselves_whoever_calls_them(world, monkeypatch):
    def no_network(*a, **k):
        raise AssertionError("a request was made")
    monkeypatch.setattr(tools.httpx.Client, "get", no_network)
    switch.flip(switch.READ_ONLY, "x")
    assert tools.write_file("a.md", "x").startswith("Refused") and not (world.ws / "a.md").exists()
    assert "fetching from the web is switched off" in tools.fetch_url("https://example.org")
    assert "writing files is switched off" in tools.write_file("b.md", "x")
    assert tools.read_file("brief.md") == "the brief"


# answers: stop
def test_an_approved_request_is_not_sent_while_the_switch_is_on_and_is_not_used_up(world, monkeypatch):
    sent = []
    monkeypatch.setitem(approvals.EXECUTORS, "send_offer", lambda p: (approvals.require("send_offer", p), sent.append(p), "sent")[2])
    rid = approvals.request(agent="Desk", module="", run="r", tool="send_offer", payload={"to": "x"})
    approvals.approve(rid, "Ana Ruiz")
    for mode in (switch.READ_ONLY, switch.STOP):
        switch.flip(mode, "x")
        with pytest.raises(approvals.ApprovalError, match="the switch is on"):
            approvals.release(rid)
    assert sent == [] and approvals.status(rid) == "approved"
    switch.flip(switch.RUN, "x")
    assert approvals.release(rid) == "sent" and sent == [{"to": "x"}]


def test_the_chain_stops_with_a_reason_when_it_cannot_write_its_memo(world, monkeypatch):
    import importlib.util
    spec = importlib.util.spec_from_file_location("tender_pipeline_sw", ROOT / "operations" / "tender_pipeline" / "pipeline.py")
    assert spec and spec.loader
    P = importlib.util.module_from_spec(spec)
    sys.modules["tender_pipeline_sw"] = P
    spec.loader.exec_module(P)
    (world.ws / "tender.md").write_text("t")
    (world.ws / "evidence.md").write_text("e")
    switch.flip(switch.STOP, "x")
    made = []
    res = P.run("tender.md", "evidence.md", make_agent=lambda path: (made.append(path), P.load(path))[1])
    assert res.status == "stopped" and "no DATA block" in res.reason and not (world.ws / "bid").exists()
    assert made == [P.READER]                                       # the reader's loop stopped before any model call


# ------------------------------------------------------------------ the command

def test_turning_agents_back_on_needs_a_terminal_and_turning_them_off_does_not(world, capsys):
    assert switch.main(["stop", "--by", "Ana Ruiz"]) == 0 and switch.state() == switch.STOP
    assert switch.main(["read-only", "--by", "Ana Ruiz"]) == 0 and switch.state() == switch.READ_ONLY
    assert switch.main(["run", "--by", "Ana Ruiz"]) == 2 and switch.state() == switch.READ_ONLY     # no terminal under pytest
    assert switch.main(["status"]) == 0
    out = capsys.readouterr()
    assert "read-only  set by Ana Ruiz at" in out.out and "at a terminal" in out.err


# ------------------------------------------------------------------ masking in traces

def fake_people(n=50):
    """Fifty invented records, the same every run."""
    rng = random.Random(7)  # noqa: S311  made-up test records, the same every run
    first = ["ana", "luis", "marta", "pablo", "ines", "omar", "chen", "aiko", "dara", "noor"]
    letters = "TRWAGMYFPDXBNJZSQVHLCKE"
    people = []
    for i in range(n):
        number = rng.randrange(10_000_000, 99_999_999)
        iban_digits = "".join(str(rng.randrange(10)) for _ in range(22))
        mobile = f"6{rng.randrange(10_000_000, 99_999_999)}"
        people.append({
            "email": f"{first[i % 10]}.{'abcdefghij'[i % 10]}{i}@{['example.org', 'mail.example.com', 'empresa.example.es'][i % 3]}",
            "phone": [f"+34 {mobile[:3]} {mobile[3:6]} {mobile[6:]}", mobile, f"{mobile[:3]}-{mobile[3:6]}-{mobile[6:]}",
                      f"+44 20 7946 {rng.randrange(1000, 9999)}"][i % 4],
            "iban": [f"ES{iban_digits}", f"ES{iban_digits[:2]} " + " ".join(iban_digits[k:k + 4] for k in range(2, 22, 4))][i % 2],
            "id": [f"{number}{letters[number % 23]}", f"X{number // 10}{letters[(number // 10) % 23]}"][i % 2],
            "card": ["4111 1111 1111 1111", "5500-0000-0000-0004", "340000000000009", "4012888888881881"][i % 4],
        })
    return people


# answers: watch
def test_fifty_fake_records_leave_no_personal_value_in_a_trace(world, tmp_path, monkeypatch):
    monkeypatch.setenv("AGENT_TRACE_DIR", str(tmp_path / "traces"))
    people = fake_people()
    calls = [[call("log_note", {"note": f"Customer {p['email']}, tel. {p['phone']}, pays from {p['iban']} or card {p['card']}.",
                                "customer": {"id": p["id"], "contacts": [p["email"], p["phone"]]}}, f"t{i}")]
             for i, p in enumerate(people)]
    monkeypatch.setattr("shared.base_agent.MAX_ITERATIONS", 60)
    Desk([*calls, [text("done")]]).run("log them")
    (file,) = (tmp_path / "traces").iterdir()
    written = file.read_text()
    leaked = [(kind, value) for p in people for kind, value in p.items() if value in written]
    assert leaked == []
    lines = [json.loads(line) for line in written.splitlines() if '"tool"' in line]
    assert len(lines) == 50 and lines[0]["input"] == {
        "note": "Customer [EMAIL], tel. [PHONE], pays from [IBAN] or card [CARD].", "customer": {"id": "[ID]", "contacts": ["[EMAIL]", "[PHONE]"]}}


def test_what_is_not_personal_stays_readable(world):
    kept = ("Budget 225.000 euros, 12 points, 86%, due 2027-01-29 at 10:30, tender FOR-2027-014, requirement R1, "
            "version v2.4.0, ISO 27001, run 9f2c41aa07b3, 0.4500 USD, order 1234567890123456, 9.500 euros, page 2.")
    assert redact.text(kept) == kept
    assert redact.deep({"email": "kept as a key", "n": 3, "ok": True, "none": None}) == {"email": "kept as a key", "n": 3, "ok": True, "none": None}


def test_each_rule_masks_its_own_kind():
    assert redact.text("write to ana@example.org") == "write to [EMAIL]"
    assert redact.text("IBAN ES91 2100 0418 4502 0005 1332.") == "IBAN [IBAN]."              # not read as a phone or a card
    assert redact.text("card 4111 1111 1111 1111") == "card [CARD]" and redact.text("ref 4111 1111 1111 1112") == "ref 4111 1111 1111 1112"
    assert redact.text("DNI 12345678Z and NIE X1234567L") == "DNI [ID] and NIE [ID]"
    assert redact.text("call +34 612 345 678, 912345678 or +44 20 7946 0958") == "call [PHONE], [PHONE] or [PHONE]"
    assert {name for name, _, _ in redact.RULES} == {"email", "iban", "card", "national id", "phone"}
