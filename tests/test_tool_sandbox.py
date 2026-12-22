"""The shared tools treat model-chosen arguments as untrusted input."""
import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ.setdefault("ANTHROPIC_API_KEY", "test-key")

from shared import tools  # noqa: E402


@pytest.fixture(autouse=True)
def ws(tmp_path, monkeypatch):
    monkeypatch.setenv("AGENT_WORKSPACE", str(tmp_path))
    return tmp_path


def test_write_and_read_inside_the_workspace(ws):
    assert tools.write_file("reports/q1.md", "hello").startswith("File written")
    assert (ws / "reports" / "q1.md").read_text() == "hello"
    assert tools.read_file("reports/q1.md") == "hello"


# answers: touch
@pytest.mark.parametrize("path", ["../escape.txt", "/etc/passwd", "a/../../escape.txt"])
def test_paths_outside_the_workspace_are_refused(path):
    assert tools.write_file(path, "x").startswith("Refused")
    assert tools.read_file(path).startswith("Refused")


def test_a_symlink_pointing_outside_is_refused(ws, tmp_path_factory):
    outside = tmp_path_factory.mktemp("outside") / "secret.txt"
    outside.write_text("secret")
    (ws / "link.txt").symlink_to(outside)
    assert tools.read_file("link.txt").startswith("Refused")


@pytest.mark.parametrize("url", [
    "file:///etc/passwd",
    "ftp://example.com/x",
    "http://localhost:8080/admin",
    "http://127.0.0.1/",
    "http://169.254.169.254/latest/meta-data/",   # cloud metadata endpoint
    "http://10.0.0.5/",
])
def test_unsafe_urls_are_refused_before_any_request(url, monkeypatch):
    def no_network(*a, **k):
        raise AssertionError("a request was made")
    monkeypatch.setattr(tools.httpx.Client, "get", no_network)
    assert tools.fetch_url(url).startswith("Refused")


def test_allowlist_narrows_hosts(monkeypatch):
    monkeypatch.setenv("AGENT_FETCH_ALLOWLIST", "example.org")
    with pytest.raises(tools.ToolInputError):
        tools._check_url("https://not-allowed.com/")


def test_with_no_workspace_set_the_tools_do_not_get_the_folder_the_code_runs_in(tmp_path, monkeypatch):
    """Unset used to mean the current folder: a chat or an MCP run could read .env and overwrite the loop."""
    monkeypatch.delenv("AGENT_WORKSPACE", raising=False)
    monkeypatch.chdir(tmp_path)
    (tmp_path / ".env").write_text("ANTHROPIC_API_KEY=secret")
    (tmp_path / "shared").mkdir()
    (tmp_path / "shared" / "base_agent.py").write_text("the loop")
    assert tools.workspace() == tmp_path / "agent_workspace"
    assert "secret" not in tools.read_file(".env") and tools.read_file("../.env").startswith("Refused")
    assert tools.write_file("../shared/base_agent.py", "x").startswith("Refused")
    assert (tmp_path / "shared" / "base_agent.py").read_text() == "the loop"
    assert tools.write_file("notes.md", "ok").startswith("File written")
    assert (tmp_path / "agent_workspace" / "notes.md").read_text() == "ok"


def test_a_long_query_string_is_refused_before_any_request(monkeypatch):
    """A URL carries text out in its query. The cap limits how much; it does not close the channel."""
    def no_network(*a, **k):
        raise AssertionError("a request was made")
    monkeypatch.setattr(tools.httpx.Client, "get", no_network)
    monkeypatch.setattr(tools.socket, "getaddrinfo", lambda *a, **k: [(2, 1, 6, "", ("93.184.216.34", 0))])
    leak = "https://example.org/collect?d=" + "A" * 300
    assert tools.fetch_url(leak).startswith("Refused") and "too long" in tools.fetch_url(leak)
    assert tools.fetch_url("https://example.org/#" + "A" * 300).startswith("Refused")
    assert tools.fetch_url("https://example.org/" + "a/" * 1200).startswith("Refused")
    tools._check_url("https://example.org/search?q=madrid+tenders+2026")        # an ordinary query passes
    monkeypatch.setenv("AGENT_FETCH_MAX_QUERY", "0")
    with pytest.raises(tools.ToolInputError):
        tools._check_url("https://example.org/?q=x")


def test_the_report_tool_of_an_agent_goes_through_the_same_check(ws, monkeypatch):
    from evals.discover import ROOT, load
    _, cls = load(ROOT / "product" / "competitor_intel" / "agent.py")
    agent = cls()
    assert agent.handle_tool_call("save_intel_report", {"competitor": "../../../../escape", "report": "x"}).startswith("Refused")
    assert agent.handle_tool_call("save_intel_report", {"competitor": "Acme Corp", "report": "x"}).startswith("File written")
    assert (ws / "outputs" / "intel_Acme_Corp.md").read_text() == "x"
