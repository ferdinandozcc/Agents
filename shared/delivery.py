"""
shared/delivery.py
Hand a file from the workspace to the outside, once a person has approved that exact file.

The workspace is where agents write. Nothing reads it and sends it on. A file leaves through here and
nowhere else: code asks (`ask`), the request is held like any external action (shared/approvals.py), and
after a person approves it the file is copied to the delivery folder.

The request carries the file's SHA-256. If the file changed between the request and the approval, by a
later agent run or by anything else, the delivery is refused, because the person approved other bytes.

No agent declares this tool, so a model can't call it. Only code can ask (shared/effects.py::CODE_ONLY).
"""
from __future__ import annotations

import hashlib
import os
import shutil
from pathlib import Path

from shared import approvals, tools

TOOL = "deliver_file"
DIR_ENV = "AGENT_DELIVERY_DIR"
MODULE = "shared/delivery.py"


def folder() -> Path:
    """Where delivered files go. It has to be set, and it has to be out of reach of the file tools."""
    raw = os.environ.get(DIR_ENV)
    if not raw:
        raise approvals.ApprovalError(f"{DIR_ENV} is not set, so there is nowhere to deliver to")
    root = Path(raw).expanduser().resolve()
    ws = tools.workspace()
    if root == ws or ws in root.parents:
        raise approvals.ApprovalError("the delivery folder must be outside the agent workspace")
    return root


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def ask(path: str, *, agent: str, run: str) -> str:
    """Record a request to deliver one workspace file as it is now. Returns the request id. Nothing is copied."""
    try:
        source = tools.safe_path(path)
    except tools.ToolInputError as e:
        raise approvals.ApprovalError(str(e)) from e
    if not source.is_file():
        raise approvals.ApprovalError(f"no such file in the workspace: {path}")
    folder()                                            # refuse now what could never be delivered
    payload = {"path": path, "sha256": sha256(source), "bytes": source.stat().st_size}
    return approvals.request(agent=agent, module=MODULE, run=run, tool=TOOL, payload=payload)


@approvals.external(TOOL)
def deliver_file(payload: dict) -> str:
    """Copy the approved file out. Runs only while a person's approval of this exact payload is being released."""
    approvals.require(TOOL, payload)
    try:
        source = tools.safe_path(str(payload["path"]))
    except tools.ToolInputError as e:
        raise approvals.ApprovalError(str(e)) from e
    if not source.is_file() or sha256(source) != payload["sha256"]:
        raise approvals.ApprovalError("the file is not the one that was approved; ask again for the new version")
    out = folder()
    out.mkdir(parents=True, exist_ok=True)
    target = out / source.name
    if target.exists():
        raise approvals.ApprovalError(f"{target.name} was already delivered; it is not overwritten")
    shutil.copyfile(source, target)
    return f"Delivered {source.name} ({payload['bytes']} bytes, sha256 {payload['sha256'][:12]})."
