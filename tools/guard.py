"""A Claude Code PreToolUse hook: the coding agent gets the same limits as the agents it builds.

Claude Code sends the tool call as JSON on stdin. Exit 2 refuses it before it runs, and the reason on stderr goes back
to the model. Exit 0 lets it through. It refuses:
  - anything that calls the paid model (`--live` evals or smoke runs, starting a workflow): a person decides to spend;
  - setting repository secrets or variables;
  - editing the recorded live runs, these rules, this guard or the hook settings.
It is a seatbelt, not a security boundary: a script can get round it. CI and review are what stop a bad change.
"""
from __future__ import annotations

import json
import re
import sys

PROTECTED = ("demo/recorded_runs.json", "tests/public_cases/accepted.json", "CLAUDE.md", "tools/guard.py", ".claude/settings.json")
DECISIONS = re.compile(r"evals\.(run|smoke)\b[^|;&]*--live|gh\s+workflow\s+run|gh\s+(secret|variable)\s+set"
                                                                                            r"|actions/workflows/[^\s\"']+/dispatches|shared\.approvals\s+(approve|reject)|shared\.switch\s+run\b|chain_live\.py\b[^|;&]*--live")
WRITES = re.compile(r"(^|\s|;|&)(rm|mv|cp|tee|truncate|touch|sed\s+-i|perl\s+-pi)\b|>>?|git\s+(checkout|restore)\s+--?\s")


def _protected(path: str) -> str | None:
    p = path.replace("\\", "/")
    return next((x for x in PROTECTED if x in p), None)


def check(call: dict) -> str | None:
    """The reason to refuse this tool call, or None to let it run."""
    tool, inp = call.get("tool_name", ""), call.get("tool_input") or {}
    if tool == "Bash":
        cmd = inp.get("command", "")
        if DECISIONS.search(cmd):
            return ("Refused: this calls the paid model or changes what a run may spend, and a person decides that "
                    "(CLAUDE.md). Say in the PR which run is needed and what it would cost at most.")
        hit = next((x for x in PROTECTED if x in cmd), None)
        if hit and WRITES.search(cmd):
            return f"Refused: {hit} is not changed by a coding agent (CLAUDE.md). Propose the change in the PR text."
        return None
    if tool in ("Edit", "Write", "MultiEdit", "NotebookEdit"):
        hit = _protected(inp.get("file_path") or inp.get("notebook_path") or "")
        if hit:
            return f"Refused: {hit} is not changed by a coding agent (CLAUDE.md). Propose the change in the PR text."
    return None


def main() -> int:
    try:
        call = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    reason = check(call)
    if reason:
        print(reason, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
