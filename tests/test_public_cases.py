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


def _said(label, flagged):
    verdict = ("false alarm" if flagged else "ok") if label == "right" else ("ok" if flagged else "missed")
    return {"answer_is": label, "flagged": flagged, "verdict": verdict}


def test_worse_is_a_case_the_reader_had_right_and_has_wrong_now_in_both_directions(public):
    before = {"a": _said("right", []), "b": _said("wrong", ["9"]), "c": _said("right", ["2"]), "d": _said("wrong", []),
              "e": _said("right", []), "gone": _said("right", [])}
    after = {"a": _said("right", ["14"]), "b": _said("wrong", []), "c": _said("right", []), "d": _said("wrong", ["5"]),
             "e": _said("wrong", []), "new": _said("wrong", [])}
    assert public.worse(before, after) == {
        "a": "a: a right answer it passed, and now it flags ['14']",
        "b": "b: a wrong answer it flagged for ['9'], and now it passes it"}
    assert public.worse(before, before) == {} and public.worse(after, before) == {
        "c": "c: a right answer it passed, and now it flags ['2']", "d": "d: a wrong answer it flagged for ['5'], and now it passes it"}
    still_wrong = {"c": _said("right", ["2"])}                      # wrong before and wrong now is no worse
    assert public.worse(still_wrong, {"c": _said("right", ["3"])}) == {}


def test_a_worse_reader_is_refused_whatever_the_record_in_the_pull_request_says(public, tmp_path, monkeypatch, capsys):
    base = tmp_path / "base.json"
    base.write_text(json.dumps(public.verdicts()), encoding="utf-8")
    assert public.main(["--against", str(base)]) == 0 and "No public case got worse" in capsys.readouterr().out
    monkeypatch.setattr(public.tokens, "invented", lambda answer, seen: ["everything"])        # a reader that flags every answer
    rewritten = tmp_path / "verdicts.json"
    rewritten.write_text(json.dumps(public.verdicts()), encoding="utf-8")
    monkeypatch.setattr(public, "VERDICTS", rewritten)
    assert public.main(["--check"]) == 0                # the record was rewritten, so the change is shown and nothing more
    capsys.readouterr()
    assert public.main(["--against", str(base)]) == 1   # and it still does not go in
    out = capsys.readouterr().out
    right_before = [k for k, v in json.loads(base.read_text(encoding="utf-8")).items() if v["answer_is"] == "right" and v["verdict"] == "ok"]
    assert f"does worse than the base on {len(right_before)} public cases" in out and len(right_before) == 14
    assert all(f"{key}: a right answer it passed" in out for key in right_before)
    monkeypatch.setattr(public.tokens, "invented", lambda answer, seen: [])
    monkeypatch.setattr(public.tokens, "invented_dates", lambda answer, seen: [])                # a reader that flags nothing
    assert public.main(["--against", str(base)]) == 1 and "a wrong answer it flagged" in capsys.readouterr().out


def test_only_a_person_s_entry_with_a_reason_lets_one_case_get_worse(public, tmp_path, monkeypatch, capsys):
    before, after = {"a": _said("right", []), "b": _said("wrong", ["9"])}, {"a": _said("right", ["14"]), "b": _said("wrong", [])}
    book = tmp_path / "accepted.json"
    book.write_text(json.dumps([{"case": "a", "reason": "14 is a label here and the fix costs two real catches", "accepted_by": "Head of evals"},
                                {"case": "b", "reason": " ", "accepted_by": "Head of evals"}, {"case": "b", "reason": "no name behind it"},
                                "b"]), encoding="utf-8")
    agreed = public.accepted(book)
    assert list(agreed) == ["a"]                         # no reason, or nobody behind it, accepts nothing
    stops, let = public.refused(before, after, agreed)
    assert stops == ["b: a wrong answer it flagged for ['9'], and now it passes it"]
    assert let == ["a: a right answer it passed, and now it flags ['14']. Accepted by Head of evals: 14 is a label here and the fix costs two real catches"]
    assert public.refused(before, after, {})[0] == [*public.worse(before, after).values()]
    assert public.accepted(tmp_path / "none.json") == {}


def test_nothing_is_accepted_today_and_ci_compares_a_pull_request_with_its_base(public):
    assert json.loads(public.ACCEPTED.read_text(encoding="utf-8")) == [] and public.accepted() == {}
    ci = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    step = ci[ci.index("gets no public case wrong that the base branch has it getting right"):]
    step = step[:step.index("\n      - name:")] if "\n      - name:" in step else step
    assert "if: github.event_name == 'pull_request'" in step and "BASE: ${{ github.base_ref }}" in step
    assert 'git show FETCH_HEAD:tests/public_cases/verdicts.json' in step and "python tools/public_cases.py --against" in step
    assert "${{" not in step.split("run: |")[1]          # nothing from the event is pasted into the shell
