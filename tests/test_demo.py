"""The demo page is built from the repo: every number comes from code or from a recorded run, and every check is
labelled by what it is measured against."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("build_demo", ROOT / "tools" / "build_demo.py")
assert spec and spec.loader
demo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(demo)


def test_the_committed_page_is_what_the_code_builds():
    assert (ROOT / "docs" / "index.html").read_text(encoding="utf-8") == demo.render()


def test_every_check_has_exactly_one_kind():
    _, passed, total, fixture_total = demo.floor()      # floor() classifies every check, or the build stops
    assert (passed, total, fixture_total) == (61, 151, 152)


def test_a_new_kind_of_check_stops_the_build():
    try:
        demo.kind("a check nobody has classified")
    except SystemExit:
        return
    raise AssertionError("an unclassified check was accepted")


def test_the_showcase_bad_fixtures_fail_and_the_good_ones_pass():
    for c in demo.showcase():
        assert all(k["good"] for k in c["checks"])
        assert any(not k["bad"] for k in c["checks"])


def test_the_page_says_which_answers_are_fixtures_and_calls_no_model():
    page = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
    assert "fixtures I wrote to test the grader, not model output" in page
    assert "api.anthropic.com" not in page and "x-api-key" not in page


def test_a_recorded_failure_without_a_type_stops_the_build(tmp_path, monkeypatch):
    import json

    import pytest

    from tools import build_demo

    typed = json.loads(build_demo.FAILURES.read_text(encoding="utf-8"))
    runs = json.loads(build_demo.RUNS.read_text(encoding="utf-8"))
    table, facts = build_demo.failures(runs)
    assert facts["fail_total"] == sum(len(r["first_failures"]) for r in typed["runs"]) + len(typed["gate_said_no"]["first_failures"])
    assert table.count("<tr>") == 1 + len({t for r in typed["runs"] for t in r["first_failures"]} | set(typed["gate_said_no"]["first_failures"]))

    next(r for r in typed["runs"] if r["first_failures"])["first_failures"] = []
    broken = tmp_path / "failure_types.json"
    broken.write_text(json.dumps(typed), encoding="utf-8")
    monkeypatch.setattr(build_demo, "FAILURES", broken)
    with pytest.raises(SystemExit):
        build_demo.failures(runs)
