"""The public cases of the overruled repository, run through the reader in evals/tokens.py."""
import importlib.util
import json
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="module")
def public():
    spec = importlib.util.spec_from_file_location("public_cases", ROOT / "tools" / "public_cases.py")
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_the_recorded_verdicts_are_what_the_reader_says_today(public):
    """A change to the reader that moves a labelled public case has to commit the new verdict, so its pull request shows it."""
    was = json.loads(public.VERDICTS.read_text(encoding="utf-8"))
    assert public.differences(was, public.verdicts()) == []


def test_every_case_has_a_verdict_and_the_cases_name_their_commit(public):
    was, source = json.loads(public.VERDICTS.read_text(encoding="utf-8")), json.loads(public.SOURCE.read_text(encoding="utf-8"))
    files = {json.loads(p.read_text(encoding="utf-8"))["id"] for p in public.CASES.glob("*.json")}
    assert files == set(was) and len(files) == source["cases"] >= 38
    assert len(source["commit"]) == 40 and int(source["commit"], 16) and source["repo"].endswith("/overruled")
    assert {v["answer_is"] for v in was.values()} == {"right", "wrong"}
    assert all(case["fictional"] is True for case in public.cases())            # nothing real came in with them


def test_a_label_and_what_was_flagged_make_the_verdict_in_both_directions(public, monkeypatch):
    monkeypatch.setattr(public.tokens, "invented", lambda answer, seen: [])
    monkeypatch.setattr(public.tokens, "invented_dates", lambda answer, seen: [])
    quiet = public.counts(public.verdicts())
    assert quiet["false_alarms"] == 0 and quiet["missed"] == quiet["wrong"] > 0     # a reader that flags nothing misses every wrong one
    monkeypatch.setattr(public.tokens, "invented", lambda answer, seen: ["x"])
    loud = public.counts(public.verdicts())
    assert loud["missed"] == 0 and loud["false_alarms"] == loud["right"] > 0        # and one that flags everything fails every right one


def test_the_reader_is_given_the_source_and_the_material_and_reads_dates_too(public, monkeypatch):
    got = []
    monkeypatch.setattr(public.tokens, "invented", lambda answer, seen: got.append((answer, seen)) or ["7"])
    monkeypatch.setattr(public.tokens, "invented_dates", lambda answer, seen: ["8 Jan"])
    case = {"source": "S", "material": ["M1", "M2"], "answer": "A"}
    assert public.flagged(case) == ["7", "8 Jan"] and got == [("A", "S\nM1\nM2")]


def test_a_moved_verdict_is_named_case_by_case(public):
    before = {"01": {"answer_is": "right", "flagged": ["2"], "verdict": "false alarm"},
              "02": {"answer_is": "wrong", "flagged": ["9"], "verdict": "ok"},
              "03": {"answer_is": "right", "flagged": [], "verdict": "ok"}}
    after = {"01": {"answer_is": "right", "flagged": [], "verdict": "ok"},
             "02": {"answer_is": "wrong", "flagged": [], "verdict": "missed"},
             "04": {"answer_is": "wrong", "flagged": ["5"], "verdict": "ok"}}
    assert public.differences(before, after) == [
        "01 (labelled right): was false alarm, flagged ['2']. Now ok, flagged nothing",
        "02 (labelled wrong): was ok, flagged ['9']. Now missed, flagged nothing",
        "03: has a verdict on record and is no longer among the cases",
        "04: new, ok (labelled wrong), flagged ['5']"]
    assert public.differences(before, before) == []
    still = {**before, "02": {"answer_is": "wrong", "flagged": ["7"], "verdict": "ok"}}      # caught both times, by another token
    assert public.differences(before, still) == ["02 (labelled wrong): was ok, flagged ['9']. Now ok, flagged ['7']"]


def test_the_summary_says_when_the_other_repository_ran_another_reader(public):
    said = json.loads(public.VERDICTS.read_text(encoding="utf-8"))
    n = public.counts(said)
    same = public.summary(said, {"repo": "R", "commit": "abcdef0123", "reader_there": public.short(public.READER)})
    assert same == ["38 public cases from R at abcdef0", f"  right answers the reader flags   {n['false_alarms']} of {n['right']}",
                    f"  wrong answers the reader passes  {n['missed']} of {n['wrong']}"]
    other = public.summary(said, {"repo": "R", "commit": "abcdef0123", "reader_there": "00000000"})
    assert len(other) == 4 and "00000000" in other[3] and "another reader" in other[3]


def test_cases_are_only_taken_from_a_commit(public, tmp_path, monkeypatch):
    there = tmp_path / "overruled"
    (there / "cases").mkdir(parents=True)
    (there / "adapters").mkdir()
    (there / "cases" / "01-a.json").write_text('{"id": "01-a"}', encoding="utf-8")
    (there / public.THEIR_COPY).write_text("x = 1\n", encoding="utf-8")
    for cmd in (["init", "-q"], ["add", "-A"], ["-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q", "-m", "c"]):
        subprocess.run([shutil.which("git") or "git", "-C", str(there), *cmd], check=True)  # noqa: S603  fixed arguments
    home = tmp_path / "home"
    monkeypatch.setattr(public, "CASES", home / "overruled")
    monkeypatch.setattr(public, "SOURCE", home / "source.json")
    (home / "overruled").mkdir(parents=True)
    (home / "overruled" / "99-old.json").write_text("{}", encoding="utf-8")
    public.take(there)
    source = json.loads((home / "source.json").read_text(encoding="utf-8"))
    assert [p.name for p in (home / "overruled").glob("*.json")] == ["01-a.json"]          # the old copy is gone, not mixed in
    assert len(source["commit"]) == 40 and source["cases"] == 1 and source["reader_there"] == public.short(there / public.THEIR_COPY)
    (there / "cases" / "01-a.json").write_text('{"id": "changed"}', encoding="utf-8")
    with pytest.raises(SystemExit, match="not committed"):
        public.take(there)
