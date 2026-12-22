"""The replay set: every saved live answer, and what today's graders say about it."""
import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="module")
def replay():
    spec = importlib.util.spec_from_file_location("replay", ROOT / "tools" / "replay.py")
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_the_recorded_verdicts_are_what_the_graders_say_today(replay):
    """A grader change that moves a saved answer has to commit the new verdicts, so its pull request shows them."""
    was = json.loads(replay.VERDICTS.read_text(encoding="utf-8"))
    assert replay.differences(was, replay.verdicts()) == []


def test_every_saved_answer_has_a_verdict_and_every_set_its_run(replay):
    was = json.loads(replay.VERDICTS.read_text(encoding="utf-8"))
    files = {p.relative_to(replay.REPLAY).as_posix() for p in replay.REPLAY.glob("*/*/*.md")}
    assert files == set(was) and len(files) >= 200
    sets = {s["set"]: s for s in json.loads((replay.REPLAY / "sets.json").read_text(encoding="utf-8"))}
    assert set(sets) == {k.split("/")[0] for k in files}
    for name, s in sets.items():
        assert s["answers"] == sum(k.startswith(name + "/") for k in files) and s["run"].isdigit() and s["model"]


def test_a_moved_verdict_is_named_answer_by_answer(replay):
    before = {"s/a/X-1.md": {"met": True, "failed": [], "held_out": False},
              "s/a/X-2.md": {"met": False, "failed": ["no invented numbers"], "held_out": True}}
    after = {"s/a/X-1.md": {"met": False, "failed": ["names the owner"], "held_out": False},
             "s/a/X-2.md": {"met": True, "failed": [], "held_out": True},
             "s/a/X-3.md": {"met": True, "failed": [], "held_out": False}}
    lines = replay.differences(before, after)
    assert "s/a/X-1.md: case met the bar -> FAILS" in lines and "s/a/X-1.md: names the owner: pass -> FAIL" in lines
    assert "s/a/X-2.md (held out): no invented numbers: fail -> pass" in lines and "s/a/X-3.md: new answer" in lines
    assert replay.differences(before, before) == []


def test_a_grader_that_changes_its_mind_fails_the_check(replay, monkeypatch, capsys):
    real = replay.grade
    monkeypatch.setattr(replay, "grade", lambda agent, case, text: [(n, not ok if str(n).startswith("no invented numbers") else ok, d)
                                                                     for n, ok, d in real(agent, case, text)])
    monkeypatch.setattr(replay.sys, "argv", ["replay.py", "--check"])
    assert replay.main() == 1
    out = capsys.readouterr().out
    assert "no invented numbers" in out and "pass -> FAIL" in out and "commit verdicts.json" in out


def test_one_answer_in_five_is_held_out_and_always_the_same_ones(replay):
    was = json.loads(replay.VERDICTS.read_text(encoding="utf-8"))
    held = [k for k, v in was.items() if v["held_out"]]
    assert 0.12 < len(held) / len(was) < 0.28
    assert all(replay.held_out(k) == v["held_out"] for k, v in was.items())


def test_an_answer_whose_case_is_gone_stops_the_replay(replay, tmp_path):
    (tmp_path / "some-set" / "status_report").mkdir(parents=True)
    (tmp_path / "some-set" / "status_report" / "SR-99.md").write_text("x", encoding="utf-8")
    with pytest.raises(SystemExit):
        replay.verdicts(tmp_path)
