"""
shared/switch.py
Two switches a person can flip while agents are running.

    python -m shared.switch status
    python -m shared.switch read-only --by "Name"     # agents keep reading and answering; nothing is written, fetched or sent
    python -m shared.switch stop --by "Name"          # no agent makes another model call
    python -m shared.switch run --by "Name"           # back to normal; only at a terminal

The state lives in one small file (AGENT_SWITCH_FILE, default ~/.agents/switch), so flipping it reaches
every agent on the machine at its next step, without a restart. AGENT_SWITCH sets the same thing for one
process. The loop checks before every model call and every tool call, and the tools that write, fetch or
send check again themselves.

It fails closed. A switch file the agents could write to, or one that can't be read or says something
else, counts as stop.

When to flip it is a person's call. The file KILLSWITCH.md lists what should make you reach for it.
"""
from __future__ import annotations

import argparse
import os
import sys
import time
from pathlib import Path

from shared import effects

RUN, READ_ONLY, STOP = "run", "read-only", "stop"
STATES = (RUN, READ_ONLY, STOP)
ENV, FILE_ENV = "AGENT_SWITCH", "AGENT_SWITCH_FILE"
ALLOWED_READ_ONLY = (effects.NONE, effects.READ)


def path() -> Path:
    raw = os.environ.get(FILE_ENV)
    return (Path(raw).expanduser() if raw else Path.home() / ".agents" / "switch").resolve()


def state() -> str:
    """run, read-only or stop. The file wins over the environment, and anything unreadable is stop."""
    from shared import tools  # here, not at the top: the tools import this module
    file, ws = path(), tools.workspace()
    if file == ws or ws in file.parents:
        return STOP                   # a switch the file tools can reach is not a switch
    if file.exists():
        try:
            lines = file.read_text(encoding="utf-8").split("\n")
        except OSError:
            return STOP
        return lines[0].strip() if lines[0].strip() in STATES else STOP
    raw = os.environ.get(ENV)
    if raw is None or raw.strip() == "":
        return RUN
    return raw.strip() if raw.strip() in STATES else STOP


def blocks(effect: str) -> bool:
    """Whether a tool with this effect is switched off right now."""
    now = state()
    return now == STOP or (now == READ_ONLY and effect not in ALLOWED_READ_ONLY)


def refusal(what: str) -> str:
    return f"Refused: {what} is switched off right now ({state()}). A person turns it back on."


def flip(to: str, by: str) -> None:
    if to not in STATES:
        raise ValueError(f"not a state: {to}")
    file = path()
    file.parent.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y-%m-%d %H:%M:%S")
    file.write_text(f"{to}\nset by {by.strip() or 'unnamed'} at {stamp}\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="switch", description="Stop agents from writing, or stop them altogether.")
    ap.add_argument("to", choices=["status", *STATES])
    ap.add_argument("--by", default="", help="who is flipping it")
    args = ap.parse_args(argv)
    if args.to == "status":
        file = path()
        note = file.read_text(encoding="utf-8").split("\n")[1:2] if file.exists() else []
        print(state(), *(note if note and note[0] else []), sep="  ")
        return 0
    if args.to == RUN and not (sys.stdin.isatty() and sys.stdout.isatty()):
        print("Refused: turning agents back on is done by a person at a terminal.", file=sys.stderr)
        return 2
    flip(args.to, args.by)
    print(f"{state()}  (file: {path()})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
