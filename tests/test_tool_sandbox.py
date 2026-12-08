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
