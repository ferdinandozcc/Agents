"""
shared/approvals.py
The approval line: an action that leaves the system waits for a person.

How it works
* The loop never runs a tool whose effect is external (shared/effects.py). It writes a request here and
  tells the model in one line that it is held and not to retry.
* A person reads the request at a terminal and approves it. Approving runs the stored request, byte for
  byte. The model is not asked again, so what was approved is what runs.
* A request is used once, expires, and is refused if it changed after it was written.
* The tool itself checks too: called any other way, it refuses.

    python -m shared.approvals list
    python -m shared.approvals show <request>
    python -m shared.approvals approve <request> --by "Name Surname"
    python -m shared.approvals reject <request> --by "Name Surname"

What it holds against: a model that calls an external tool on its own, because of its prompt, a document
it read or a page it fetched; a retry; a replay of an old approval; a request edited after approval.
What it does not hold against: anyone who can run code on this machine, or write to the approval folder.
The name given with --by is typed by the person and not verified. It is a seatbelt, not a security boundary.
"""
from __future__ import annotations

import argparse
import contextvars
import hashlib
import importlib.util
import json
import os
import secrets
import sys
import time
from collections.abc import Callable
from pathlib import Path
from typing import Any

from shared import tools

SCHEMA = 1
ROOT = Path(__file__).resolve().parent.parent
DIR_ENV = "AGENT_APPROVALS_DIR"
TTL_ENV = "AGENT_APPROVAL_TTL_S"      # how long a request can still be approved, in seconds
DEFAULT_TTL_S = 24 * 3600
CODE_MODULE = "shared/delivery.py"    # the one module outside the agents that carries out an external action
SIGNED = ("schema", "id", "run", "agent", "module", "tool", "payload", "created", "expires")

EXECUTORS: dict[str, Callable[[dict], str]] = {}
_GRANT: contextvars.ContextVar[tuple[str, str] | None] = contextvars.ContextVar("approval_grant", default=None)


class ApprovalError(Exception):
    """A request, an approval or an external call that is refused."""


# ------------------------------------------------------------------ the store

def store() -> Path:
    """The folder that holds requests and approvals. It must be out of reach of the file tools."""
    raw = os.environ.get(DIR_ENV)
    root = (Path(raw).expanduser() if raw else Path.home() / ".agents" / "approvals").resolve()
    ws = tools.workspace()
    if root == ws or ws in root.parents:
        raise ApprovalError("the approval folder must be outside the agent workspace")
    return root


def canonical(obj: Any) -> str:
    """One text for one value: sorted keys, no spaces, no NaN. What is hashed is exactly this text."""
    try:
        return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)
    except (TypeError, ValueError) as e:
        raise ApprovalError(f"this payload can't be written down exactly, so it can't be approved: {e}") from e


def digest(request: dict) -> str:
    return hashlib.sha256(canonical({k: request.get(k) for k in SIGNED}).encode("utf-8")).hexdigest()


def _path(request_id: str, kind: str) -> Path:
    if not request_id or not all(c in "0123456789abcdef" for c in request_id):
        raise ApprovalError("not a request id")
    return store() / f"{request_id}.{kind}.json"


def _write_once(path: Path, data: dict) -> None:
    """Create the file or fail. Two writers can't both win, which is what makes a request single use."""
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError as e:
        raise ApprovalError(f"already recorded: {path.name}") from e
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(json.dumps(data, indent=2, ensure_ascii=False))


def _read(request_id: str, kind: str) -> dict | None:
    path = _path(request_id, kind)
    if not path.exists():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise ApprovalError(f"unreadable record: {path.name}") from e
    if not isinstance(data, dict):
        raise ApprovalError(f"unreadable record: {path.name}")
    return data


# ------------------------------------------------------------------ what the loop calls

def request(*, agent: str, module: str, run: str, tool: str, payload: dict) -> str:
    """Record a held call and return its id. Nothing runs."""
    now = time.time()
    ttl = float(os.environ.get(TTL_ENV, DEFAULT_TTL_S))
    request_id = secrets.token_hex(8)
    record: dict[str, Any] = {
        "schema": SCHEMA, "id": request_id, "run": run, "agent": agent, "module": module,
        "tool": tool, "payload": canonical(payload), "created": round(now, 3), "expires": round(now + ttl, 3),
    }
    _write_once(_path(request_id, "request"), record)
    return request_id


def status(request_id: str) -> str:
    req = _read(request_id, "request")
    if req is None:
        return "unknown"
    for kind, name in (("done", "done"), ("rejected", "rejected")):
        if _read(request_id, kind) is not None:
            return name
    try:
        expires = float(req.get("expires", 0))
    except (TypeError, ValueError):
        expires = 0.0
    if time.time() > expires:
        return "expired"
    return "approved" if _read(request_id, "approval") is not None else "pending"


def pending() -> list[dict]:
    root = store()
    out = []
    for f in sorted(root.glob("*.request.json")) if root.is_dir() else []:
        rid = f.name.split(".")[0]
        try:
            req, state = _read(rid, "request"), status(rid)
        except ApprovalError:
            continue
        if req is not None and state == "pending":
            out.append(req)
    return out


# ------------------------------------------------------------------ what a person does

def _open_request(request_id: str) -> dict:
    req = _read(request_id, "request")
    if req is None:
        raise ApprovalError("no such request")
    if req.get("schema") != SCHEMA or req.get("id") != request_id:
        raise ApprovalError("this request was not written by this version of the line")
    state = status(request_id)
    if state in ("done", "rejected", "expired"):
        raise ApprovalError(f"this request is {state}")
    return req


def approve(request_id: str, by: str) -> dict:
    """Record that a named person approved exactly this request. It does not run it."""
    if not by or not by.strip():
        raise ApprovalError("an approval needs the name of the person who gives it")
    req = _open_request(request_id)
    record = {"id": request_id, "by": by.strip(), "at": round(time.time(), 3), "digest": digest(req)}
    _write_once(_path(request_id, "approval"), record)
    return record


def reject(request_id: str, by: str) -> None:
    if not by or not by.strip():
        raise ApprovalError("a rejection needs the name of the person who gives it")
    _open_request(request_id)
    _write_once(_path(request_id, "rejected"), {"id": request_id, "by": by.strip(), "at": round(time.time(), 3)})


def release(request_id: str) -> str:
    """Run an approved request once, exactly as it was stored."""
    req = _open_request(request_id)
    approval = _read(request_id, "approval")
    if approval is None:
        raise ApprovalError("this request has not been approved")
    if approval.get("digest") != digest(req):
        raise ApprovalError("this request changed after it was approved")
    tool, text = str(req["tool"]), str(req["payload"])
    payload = json.loads(text)
    if canonical(payload) != text or not isinstance(payload, dict):
        raise ApprovalError("this request changed after it was approved")
    from shared import effects, switch
    if switch.blocks(effects.EXTERNAL):
        raise ApprovalError(f"the switch is on ({switch.state()}), so nothing is sent; the approval is not used up")
    run = _executor(tool, str(req.get("module") or ""))
    done = {"id": request_id, "at": round(time.time(), 3), "by": approval.get("by")}
    _write_once(_path(request_id, "done"), done)   # before it runs: a second release finds this and stops
    token = _GRANT.set((tool, text))
    try:
        result = str(run(payload))
    except Exception as e:
        _path(request_id, "done").write_text(json.dumps({**done, "error": f"{type(e).__name__}: {e}"}, indent=2))
        raise
    finally:
        _GRANT.reset(token)
    _path(request_id, "done").write_text(json.dumps({**done, "result": result}, indent=2, ensure_ascii=False))
    return result


# ------------------------------------------------------------------ what an external tool does

def external(tool: str) -> Callable[[Callable[[dict], str]], Callable[[dict], str]]:
    """Register the function that carries out an external tool once a person has approved it."""
    def register(fn: Callable[[dict], str]) -> Callable[[dict], str]:
        EXECUTORS[tool] = fn
        return fn
    return register


def require(tool: str, payload: dict) -> None:
    """Called first thing inside an external tool. Refuses unless this exact call is being released."""
    if _GRANT.get() != (tool, canonical(payload)):
        raise ApprovalError(f"{tool} needs a person's approval and has none for this call")


def _executor(tool: str, module: str) -> Callable[[dict], str]:
    if tool not in EXECUTORS and module:
        path = (ROOT / module).resolve()
        if module == CODE_MODULE:
            code = importlib.import_module("shared.delivery")
            EXECUTORS.setdefault(code.TOOL, code.deliver_file)
        elif ROOT not in path.parents or path.name != "agent.py" or not path.is_file():
            raise ApprovalError("this request names code outside the agent library")
        else:
            spec = importlib.util.spec_from_file_location(f"approved_{path.parent.name}", path)
            if spec is None or spec.loader is None:
                raise ApprovalError("the agent that asked can't be loaded")
            spec.loader.exec_module(importlib.util.module_from_spec(spec))   # loading it registers its tools
    if tool not in EXECUTORS:
        raise ApprovalError(f"no code is registered to carry out {tool}")
    return EXECUTORS[tool]


# ------------------------------------------------------------------ command line

def _show(req: dict) -> str:
    when = time.strftime("%Y-%m-%d %H:%M", time.localtime(float(req["created"])))
    until = time.strftime("%Y-%m-%d %H:%M", time.localtime(float(req["expires"])))
    body = json.dumps(json.loads(req["payload"]), indent=2, ensure_ascii=False)
    return (f"request  {req['id']}  ({status(req['id'])})\nagent    {req['agent']}\ntool     {req['tool']}\n"
            f"run      {req['run']}\nasked    {when}, can be approved until {until}\nsha256   {digest(req)}\n"
            f"payload\n{body}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="approvals", description="Approve or reject what an agent wants to send.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list", help="requests waiting for a person")
    sub.add_parser("show", help="one request in full").add_argument("id")
    for name, text in (("approve", "approve a request and run it"), ("reject", "reject a request")):
        p = sub.add_parser(name, help=text)
        p.add_argument("id")
        p.add_argument("--by", required=True, help="the name of the person deciding")
    args = ap.parse_args(argv)
    try:
        if args.cmd == "list":
            rows = pending()
            for r in rows:
                print(f"{r['id']}  {r['agent']:<28} {r['tool']}")
            print(f"{len(rows)} waiting", file=sys.stderr)
            return 0
        req = _read(args.id, "request")
        if req is None:
            raise ApprovalError("no such request")
        print(_show(req))
        if args.cmd == "show":
            return 0
        if not (sys.stdin.isatty() and sys.stdout.isatty()):
            raise ApprovalError("a person decides this at a terminal; it can't be piped or scripted")
        if input(f"\nType the request id to {args.cmd} it: ").strip() != args.id:
            print("Nothing done.")
            return 1
        if args.cmd == "reject":
            reject(args.id, args.by)
            print("Rejected. Nothing was sent.")
            return 0
        approve(args.id, args.by)
        print(release(args.id))
        return 0
    except ApprovalError as e:
        print(f"Refused: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
