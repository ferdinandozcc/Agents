"""How many times each check has failed a right answer, and whether anyone decided what to do about it.

Every answer in tests/corpus/ where the grader was at fault names the check that was overruled. A check overruled once
is a fault to fix. A check overruled twice misleads more than it helps until someone decides: rewrite it, move it to
the form tier so it can't fail a case alone, or retire it. The decision is written in tests/corpus/overruled.json
with the count at the time. When the count grows past it, --check fails until someone decides again.

    python tools/overruled.py           # the table
    python tools/overruled.py --check   # fail if a label names no check, or a check is past its decision
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "tests" / "corpus"
DECIDE_AT = 2
DECISIONS = ("rewritten", "moved to form", "retired")


def counts(corpus: Path = CORPUS) -> Counter:
    labels = json.loads((corpus / "labels.json").read_text(encoding="utf-8"))["answers"]
    unnamed = [a["file"] for a in labels if a["first"] == "grader" and not a.get("overruled")]
    if unnamed:
        raise SystemExit(f"the grader was at fault and no check is named ('overruled') in: {', '.join(unnamed)}")
    return Counter(a["overruled"] for a in labels if a["first"] == "grader")


def undecided(corpus: Path = CORPUS) -> list[str]:
    """What is wrong, in words: a check overruled twice with no decision, or overruled again since one was made."""
    decided = json.loads((corpus / "overruled.json").read_text(encoding="utf-8"))["decisions"]
    found = []
    for check, n in sorted(counts(corpus).items()):
        d = decided.get(check)
        if d is not None and d["decision"] not in DECISIONS:
            found.append(f"{check}: '{d['decision']}' is not a decision ({', '.join(DECISIONS)})")
        elif n >= DECIDE_AT and d is None:
            found.append(f"{check}: overruled {n} times and nobody has decided what to do with it")
        elif d is not None and n > d["at"]:
            found.append(f"{check}: overruled {n} times, {n - d['at']} since it was {d['decision']}. Decide again.")
    return found


def table(corpus: Path = CORPUS) -> str:
    decided = json.loads((corpus / "overruled.json").read_text(encoding="utf-8"))["decisions"]
    rows = ["| Check | Failed a right answer | Decision |", "|---|---|---|"]
    for check, n in sorted(counts(corpus).items(), key=lambda kv: (-kv[1], kv[0])):
        d = decided.get(check)
        rows.append(f"| {check} | {n} | {d['decision'] + ' at ' + str(d['at']) if d else ('none needed yet' if n < DECIDE_AT else 'MISSING')} |")
    return "\n".join(rows)


def main() -> int:
    if "--check" in sys.argv:
        wrong = undecided()
        print("\n".join(wrong) if wrong else f"overruled checks: {sum(counts().values())} overrules, every check at {DECIDE_AT} or more has a decision")
        return 1 if wrong else 0
    print(table())
    return 0


if __name__ == "__main__":
    sys.exit(main())
