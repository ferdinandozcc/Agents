"""Replay every saved live answer through today's graders, and show what a grader change did to them.

tests/replay/ holds real answers from live runs, as the model wrote them (sets.json says which run each set is).
verdicts.json holds what the graders said about each one when it was last written. A change to a grader that moves
any verdict fails --check until verdicts.json is written again, so the pull request carries the before and after of
every answer the change touched, for a person to read. Nobody has to pay for a live run to see what a grader fix did.

These verdicts are the graders' own. They are a record of behaviour, not a label of what is right: the answers a
person has read and labelled are in tests/corpus/. One answer in five is held out, chosen by its name. Fix a grader
against the others, then look at the held-out ones to see whether the fix carried over.

    python tools/replay.py              # write verdicts.json from today's graders
    python tools/replay.py --check      # fail, with every difference, if a verdict moved
    python tools/replay.py --working    # with either: leave the held-out answers out of what is printed
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from evals import shape  # noqa: E402
from evals.run import cases, grade, met_the_bar  # noqa: E402

REPLAY = ROOT / "tests" / "replay"
VERDICTS = REPLAY / "verdicts.json"
HOLD_OUT_ONE_IN = 5


def held_out(key: str) -> bool:
    return int(hashlib.sha256(key.encode()).hexdigest(), 16) % HOLD_OUT_ONE_IN == 0


def verdicts(replay: Path = REPLAY) -> dict[str, dict]:
    """answer -> whether its case met the bar and the names of the checks it failed, by today's graders."""
    out: dict[str, dict] = {}
    by_id: dict[str, dict[str, dict]] = {}
    for path in sorted(replay.glob("*/*/*.md")):
        agent = path.parent.name
        by_id.setdefault(agent, {c["id"]: c for c in cases(agent)})
        case = by_id[agent].get(path.stem.split("-run-")[0])
        key = path.relative_to(replay).as_posix()
        if case is None:
            raise SystemExit(f"{key}: no case by that name any more. Remove the answer or restore the case.")
        checks = grade(agent, case, path.read_text(encoding="utf-8"))
        out[key] = {"met": met_the_bar(checks), "failed": sorted(str(n) for n, ok, _ in checks if not ok),
                    "held_out": held_out(key)}
        unread = shape.problems(path.read_text(encoding="utf-8"))
        if unread:                                # only where there is something to say, so a diff stays readable
            out[key]["shape"] = unread
    return out


def differences(before: dict[str, dict], after: dict[str, dict]) -> list[str]:
    lines = []
    for key in sorted(set(before) | set(after)):
        b, a = before.get(key), after.get(key)
        if b is None or a is None:
            lines.append(f"{key}: {'new answer' if b is None else 'answer removed'}")
            continue
        tag = " (held out)" if a["held_out"] else ""
        if b["met"] != a["met"]:
            lines.append(f"{key}{tag}: case {'met the bar' if b['met'] else 'failed'} -> {'meets the bar' if a['met'] else 'FAILS'}")
        for why in sorted(set(b.get("shape", [])) ^ set(a.get("shape", []))):
            lines.append(f"{key}{tag}: the reader {'now cannot make sense of' if why in a.get('shape', []) else 'now reads'}: {why}")
        for name in sorted(set(b["failed"]) ^ set(a["failed"])):
            lines.append(f"{key}{tag}: {name}: {'pass -> FAIL' if name in a['failed'] else 'fail -> pass'}")
    return lines


def main() -> int:
    now = verdicts()
    working = "--working" in sys.argv
    if "--check" in sys.argv:
        was = json.loads(VERDICTS.read_text(encoding="utf-8")) if VERDICTS.exists() else {}
        moved = differences(was, now)
        shown = [ln for ln in moved if not (working and "(held out)" in ln)]
        if moved:
            print("\n".join(shown))
            print(f"\n{len(moved)} difference(s) on {len(now)} saved answers. If they are what the change meant, run "
                  "python tools/replay.py and commit verdicts.json, so the pull request shows them.")
            return 1
        print(f"replay: {len(now)} saved answers, no verdict moved")
        return 0
    VERDICTS.write_text(json.dumps(now, indent=1, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    held = sum(v["held_out"] for v in now.values())
    print(f"wrote verdicts for {len(now)} saved answers ({held} held out, {sum(v['met'] for v in now.values())} meet the bar)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
