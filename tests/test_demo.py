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
    assert (passed, total, fixture_total) == (60, 143, 144)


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
