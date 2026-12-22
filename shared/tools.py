"""
shared/tools.py
Reusable tool definitions and implementations shared across agents.
"""

import ipaddress
import os
import socket
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

import httpx
from bs4 import BeautifulSoup

from shared import effects, switch

# ---------------------------------------------------------------------------
# Tool definitions (passed to the Anthropic API)
# ---------------------------------------------------------------------------

WEB_SEARCH_TOOL = {
    "name": "web_search",
    "description": "Search the web for current information on a topic. Returns a list of results with titles, URLs, and snippets.",
    "input_schema": {
        "type": "object",
        "properties": {
            "query": {"type": "string", "description": "The search query."},
            "num_results": {"type": "integer", "description": "Number of results to return (default 5).", "default": 5},
        },
        "required": ["query"],
    },
}

FETCH_URL_TOOL = {
    "name": "fetch_url",
    "description": "Fetch and extract the main text content of a webpage.",
    "input_schema": {
        "type": "object",
        "properties": {
            "url": {"type": "string", "description": "The URL to fetch."},
        },
        "required": ["url"],
    },
}

READ_FILE_TOOL = {
    "name": "read_file",
    "description": "Read the contents of a local file.",
    "input_schema": {
        "type": "object",
        "properties": {
            "path": {"type": "string", "description": "Path to the file."},
        },
        "required": ["path"],
    },
}

WRITE_FILE_TOOL = {
    "name": "write_file",
    "description": "Write content to a local file.",
    "input_schema": {
        "type": "object",
        "properties": {
            "path": {"type": "string", "description": "Path to the file."},
            "content": {"type": "string", "description": "Content to write."},
        },
        "required": ["path", "content"],
    },
}

GET_CURRENT_TIME_TOOL = {
    "name": "get_current_time",
    "description": "Get the current date and time.",
    "input_schema": {
        "type": "object",
        "properties": {},
        "required": [],
    },
}


# ---------------------------------------------------------------------------
# Tool implementations
#
# The model chooses the arguments, so every tool treats them as untrusted input:
#   * files are confined to one workspace folder (AGENT_WORKSPACE, default: agent_workspace/ under the
#     current folder, never the current folder itself, which may hold .env and the code);
#     absolute paths, "..", and symlinks that point outside it are refused
#   * URLs must be http(s) and must not resolve to localhost or a private network (no SSRF);
#     AGENT_FETCH_ALLOWLIST (comma-separated hosts) narrows it further
#   * a URL is also a way to send text out, in its query string. The query is capped
#     (AGENT_FETCH_MAX_QUERY, default 256 characters), which limits it and does not close it
#   * every network call has a timeout and a response size cap
# ---------------------------------------------------------------------------

MAX_FETCH_BYTES = 2_000_000
MAX_FETCH_CHARS = 8_000
MAX_FILE_BYTES = 1_000_000
MAX_URL_CHARS = 2_000
MAX_QUERY_ENV = "AGENT_FETCH_MAX_QUERY"
DEFAULT_WORKSPACE = "agent_workspace"


class ToolInputError(ValueError):
    """Raised when a tool argument is refused. The agent loop returns it to the model as an error."""


def workspace() -> Path:
    """The one folder the file tools may touch. Unset, it is a folder of its own, not where the code runs."""
    return Path(os.environ.get("AGENT_WORKSPACE") or DEFAULT_WORKSPACE).resolve()


def safe_path(path: str) -> Path:
    """Resolve `path` inside the workspace or refuse it."""
    root = workspace()
    candidate = (root / path).resolve()  # resolves "..", and follows symlinks before the check
    if candidate != root and root not in candidate.parents:
        raise ToolInputError(f"path outside the agent workspace: {path}")
    return candidate


def _check_url(url: str) -> None:
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        raise ToolInputError(f"only http(s) URLs are allowed: {url}")
    max_query = int(os.environ.get(MAX_QUERY_ENV, "256"))
    if len(url) > MAX_URL_CHARS or len(parsed.query) + len(parsed.fragment) > max_query:
        raise ToolInputError(f"URL or its query is too long to fetch (query limit {max_query} characters)")
    host = parsed.hostname
    allow = [h.strip() for h in os.environ.get("AGENT_FETCH_ALLOWLIST", "").split(",") if h.strip()]
    if allow and not any(host == h or host.endswith("." + h) for h in allow):
        raise ToolInputError(f"host not in AGENT_FETCH_ALLOWLIST: {host}")
    try:
        infos = socket.getaddrinfo(host, None)
    except socket.gaierror as e:
        raise ToolInputError(f"cannot resolve host: {host}") from e
    for info in infos:
        ip = ipaddress.ip_address(info[4][0])
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved or ip.is_multicast:
            raise ToolInputError(f"refusing to fetch a private or local address: {host}")


def fetch_url(url: str) -> str:
    """Fetch and extract text from a URL."""
    if switch.blocks(effects.NETWORK):
        return switch.refusal("fetching from the web")
    try:
        _check_url(url)
        headers = {"User-Agent": "Mozilla/5.0 (compatible; AgentBot/1.0)"}
        # Redirects are not followed blindly: a public URL could redirect to an internal one.
        with httpx.Client(timeout=10, follow_redirects=False) as client:
            response = client.get(url, headers=headers)
            hops = 0
            while response.is_redirect and hops < 3:
                nxt = str(response.next_request.url) if response.next_request else ""
                _check_url(nxt)
                response = client.get(nxt, headers=headers)
                hops += 1
        body = response.content[:MAX_FETCH_BYTES].decode(response.encoding or "utf-8", errors="replace")
        soup = BeautifulSoup(body, "html.parser")
        for tag in soup(["script", "style", "nav", "footer", "header"]):
            tag.decompose()
        text = soup.get_text(separator="\n", strip=True)
        return text[:MAX_FETCH_CHARS]  # limit to avoid context overflow
    except ToolInputError as e:
        return f"Refused: {e}"
    except Exception as e:
        return f"Error fetching URL: {e}"


def read_file(path: str) -> str:
    """Read a file inside the agent workspace."""
    try:
        p = safe_path(path)
        if p.stat().st_size > MAX_FILE_BYTES:
            return f"Refused: file larger than {MAX_FILE_BYTES} bytes: {path}"
        return p.read_text(encoding="utf-8")
    except ToolInputError as e:
        return f"Refused: {e}"
    except Exception as e:
        return f"Error reading file: {e}"


def write_file(path: str, content: str) -> str:
    """Write a file inside the agent workspace."""
    if switch.blocks(effects.WRITE):
        return switch.refusal("writing files")
    try:
        p = safe_path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")
        return f"File written successfully: {path}"
    except ToolInputError as e:
        return f"Refused: {e}"
    except Exception as e:
        return f"Error writing file: {e}"


def get_current_time() -> str:
    """Return the current datetime."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# ---------------------------------------------------------------------------
# Dispatcher — call this from handle_tool_call in any agent
# ---------------------------------------------------------------------------

def dispatch_common_tool(tool_name: str, tool_input: dict) -> str | None:
    """
    Handle common tools. Returns None if the tool is not handled here
    (so the agent can try its own tools).
    """
    if tool_name == "fetch_url":
        return fetch_url(tool_input["url"])
    if tool_name == "read_file":
        return read_file(tool_input["path"])
    if tool_name == "write_file":
        return write_file(tool_input["path"], tool_input["content"])
    if tool_name == "get_current_time":
        return get_current_time()
    return None
