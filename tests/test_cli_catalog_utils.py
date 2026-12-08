"""CLI, catalog and helpers: the parts that turn 108 folders into one library."""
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
    assert len(records) == 108 and len({r["id"] for r in records}) == 108
    assert sum(r["tested"] == "evaluated" for r in records) == 10
    assert all(r["description"] and r["class"] for r in records)


def test_cli_list_filters(capsys):
    cli.main(["list", "--tested", "evaluated"])
    assert len(capsys.readouterr().out.strip().splitlines()) == 10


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
