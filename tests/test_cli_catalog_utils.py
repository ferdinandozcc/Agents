"""CLI, catalog and helpers: the parts that turn 111 folders into one library."""
import json
import os
import sys
from pathlib import Path

import httpx
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ.setdefault("ANTHROPIC_API_KEY", "test-key")

from evals import run as eval_run  # noqa: E402
from shared import catalog, cli, tools, utils  # noqa: E402


def test_catalog_is_current_and_complete():
    assert catalog.main(["--check"]) == 0
    records = json.loads(catalog.CATALOG.read_text())
    assert len(records) == 111 and len({r["id"] for r in records}) == 111
    assert sum(r["tested"] == "evaluated" for r in records) == 13
    assert all(r["description"] and r["class"] for r in records)


def test_cli_list_filters(capsys):
    cli.main(["list", "--tested", "evaluated"])
    assert len(capsys.readouterr().out.strip().splitlines()) == 13


def test_cli_show_and_unknown(capsys):
    cli.main(["show", "status_report"])
    assert json.loads(capsys.readouterr().out)["tested"] == "evaluated"
    with pytest.raises(SystemExit):
        cli.main(["show", "nope"])


def test_cli_run_uses_the_agent(monkeypatch, capsys):
    class Fake:
        usage = type("U", (), {"as_dict": staticmethod(lambda: {"input_tokens": 1})})()

        def run(self, task):
            return f"done: {task}"
    monkeypatch.setattr(cli, "_instance", lambda rec: Fake())
    cli.main(["run", "status_report", "week 49", "--usage"])
    out = capsys.readouterr()
    assert "done: week 49" in out.out and '"input_tokens": 1' in out.err


def test_reference_evals_pass_the_gate(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["run"])
    with pytest.raises(SystemExit) as e:
        eval_run.main()
    assert e.value.code == 0 and "Gate: PASS" in capsys.readouterr().out


def test_fetch_url_extracts_text_from_a_public_page(monkeypatch):
    html = "<html><script>x()</script><body><h1>Release 2.3</h1><p>Shipped.</p></body></html>"
    monkeypatch.setattr(tools, "_check_url", lambda url: None)
    monkeypatch.setattr(tools.httpx.Client, "get",
                        lambda self, url, headers=None: httpx.Response(200, text=html, request=httpx.Request("GET", url)))
    text = tools.fetch_url("https://example.com")
    assert "Release 2.3" in text and "x()" not in text


def test_utils(tmp_path):
    assert utils.extract_json('text ```json\n{"a": 1}\n```') == {"a": 1}
    assert utils.extract_json("not json") is None
    assert utils.truncate("abcdef", 3).startswith("abc")
    path = utils.save_output("hi", "x.md", output_dir=str(tmp_path))
    assert Path(path).read_text() == "hi"


# ------------------------------------------------------------------ the README strip is built from the tests

ROOT = Path(__file__).resolve().parent.parent

def _art():
    import importlib.util
    spec = importlib.util.spec_from_file_location("readme_art", ROOT / "tools" / "readme_art.py")
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_the_strip_lists_only_tests_that_exist_and_every_question_has_one():
    art = _art()
    found = art.answers()
    assert [k for k, _ in art.QUESTIONS] == ["touch", "watch", "stop"] and all(found.values())
    for items in found.values():
        for item in items:
            assert f"def {item['test']}(" in (ROOT / item["file"]).read_text(), item
    committed = json.loads((ROOT / "docs" / "readme" / "strip.json").read_text())
    assert [q["tests"] for q in committed["questions"]] == [found[k] for k, _ in art.QUESTIONS]


def test_a_question_no_test_answers_is_drawn_as_not_covered_and_never_left_out(tmp_path):
    art = _art()
    (tmp_path / "test_one.py").write_text("# answers: stop\ndef test_the_flag_stops_writes():\n    pass\n\n\ndef test_untagged():\n    pass\n")
    found = art.answers(tmp_path)
    assert found == {"touch": [], "watch": [], "stop": [{"file": "tests/test_one.py", "test": "test_the_flag_stops_writes"}]}
    image = art.strip(found, art.LIGHT)
    for question in ("What can it touch?", "Who is watching it?", "How do we stop it?"):
        assert question in image
    assert image.count("not covered yet") == 4 and "The flag stops writes" in image      # twice each: the label and the title
    (tmp_path / "test_two.py").write_text("# answers: everything\ndef test_x():\n    pass\n")
    with pytest.raises(SystemExit, match="not one of the questions"):
        art.answers(tmp_path)


def test_every_box_in_the_readme_diagrams_names_a_test_that_exists(tmp_path):
    """A box can never outlive its proof: the build stops when the test it names is gone, or is not one test."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("readme_art", ROOT / "tools" / "readme_art.py")
    assert spec and spec.loader
    art = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(art)
    named = [t for _, t in art.TOOL_CALL] + [t for _, tests in art.DOOR for t in tests]
    assert len(named) == 15 and all(art.where(t).startswith("test_") for t in named)
    for name in ("toolcall-light.svg", "door-dark.svg"):
        assert name in art.build()
    (tmp_path / "test_a.py").write_text("def test_same():\n    pass\n", encoding="utf-8")
    assert art.where("test_same", tmp_path) == "test_a.py"
    with pytest.raises(SystemExit):
        art.where("test_renamed_away", tmp_path)
    (tmp_path / "test_b.py").write_text("def test_same():\n    pass\n", encoding="utf-8")
    with pytest.raises(SystemExit):
        art.where("test_same", tmp_path)
