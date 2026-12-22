"""A check that keeps failing right answers needs a decision, and the count that forces it comes from the corpus."""
import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="module")
def tool():
    spec = importlib.util.spec_from_file_location("overruled", ROOT / "tools" / "overruled.py")
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _corpus(tmp_path, answers, decisions):
    (tmp_path / "labels.json").write_text(json.dumps({"answers": answers}), encoding="utf-8")
    (tmp_path / "overruled.json").write_text(json.dumps({"decisions": decisions}), encoding="utf-8")
    return tmp_path


def _fault(check, n=1):
    return [{"file": f"{check}-{i}.md", "first": "grader", "overruled": check} for i in range(n)]


def test_every_grader_fault_names_its_check_and_every_repeat_has_a_decision(tool):
    assert tool.undecided() == []
    labels = json.loads((tool.CORPUS / "labels.json").read_text(encoding="utf-8"))["answers"]
    assert sum(tool.counts().values()) == sum(a["first"] == "grader" for a in labels) >= 11
    assert all("overruled" not in a for a in labels if a["first"] != "grader")      # only a grader fault is an overrule


def test_one_overrule_needs_no_decision_and_two_do(tool, tmp_path):
    assert tool.undecided(_corpus(tmp_path, _fault("names the owner"), {})) == []
    (why,) = tool.undecided(_corpus(tmp_path, _fault("names the owner", 2), {}))
    assert "overruled 2 times" in why and "nobody has decided" in why
    decided = {"names the owner": {"decision": "moved to form", "at": 2, "what": "x"}}
    assert tool.undecided(_corpus(tmp_path, _fault("names the owner", 2), decided)) == []


def test_overruled_again_after_a_decision_it_has_to_be_decided_again(tool, tmp_path):
    decided = {"names the owner": {"decision": "rewritten", "at": 2, "what": "x"}}
    (why,) = tool.undecided(_corpus(tmp_path, _fault("names the owner", 3), decided))
    assert "1 since it was rewritten" in why and "Decide again" in why


def test_a_decision_is_one_of_three_and_a_fault_without_a_check_stops_the_count(tool, tmp_path):
    decided = {"names the owner": {"decision": "ignored", "at": 2, "what": "x"}}
    (why,) = tool.undecided(_corpus(tmp_path, _fault("names the owner", 2), decided))
    assert "is not a decision" in why
    with pytest.raises(SystemExit):
        tool.counts(_corpus(tmp_path, [{"file": "a.md", "first": "grader"}], {}))
    assert tool.counts(_corpus(tmp_path, [{"file": "a.md", "first": "model"}], {})) == {}


def test_the_table_puts_the_most_overruled_check_first(tool):
    rows = tool.table().splitlines()[2:]
    assert rows[0].startswith("| no invented numbers | 5 | rewritten at 5 |")
    assert any("none needed yet" in r for r in rows) and not any("MISSING" in r for r in rows)
