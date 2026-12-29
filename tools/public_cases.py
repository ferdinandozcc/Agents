"""Run the public cases of github.com/ferdinandozcc/overruled through the reader in evals/tokens.py.

overruled is a public set of small labelled cases: a source, an answer, and a person's label saying whether a
grounding check should flag it. The reader in this repository is one of the checkers in its table. tests/public_cases/
holds those cases as they were at one named commit, and verdicts.json holds what the reader here says about each one.
A change to the reader that moves any verdict fails --check until verdicts.json is written again, so the pull request
shows, case by case, what the change did to answers a person has labelled. No model is called and nothing is paid for.

This is not tools/overruled.py. That one counts the right answers this repository's own graders failed on live runs.
This one runs somebody else's view of the reader, cases written to catch it, in both directions.

    python tools/public_cases.py                    # write verdicts.json from today's reader
    python tools/public_cases.py --check            # fail, with every difference, if a verdict moved
    python tools/public_cases.py --take ../overruled  # copy the cases from a checkout of overruled, at its commit
"""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from evals import tokens  # noqa: E402

HOME = ROOT / "tests" / "public_cases"
CASES, SOURCE, VERDICTS = HOME / "overruled", HOME / "source.json", HOME / "verdicts.json"
READER = ROOT / "evals" / "tokens.py"
THEIR_COPY = "adapters/_typed_reader_source.py"         # where overruled keeps its copy of this repository's reader


def short(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:8]


def cases(folder: Path = CASES) -> list[dict]:
    return [json.loads(path.read_text(encoding="utf-8")) for path in sorted(folder.glob("*.json"))]


def flagged(case: dict) -> list[str]:
    """What the reader flags in the answer of one case, given everything its author was shown."""
    seen = "\n".join((case["source"], *case["material"]))
    return [*tokens.invented(case["answer"], seen), *tokens.invented_dates(case["answer"], seen)]


def verdicts(folder: Path = CASES) -> dict[str, dict]:
    """case -> the person's label, what the reader flagged, and what that makes of it."""
    out = {}
    for case in cases(folder):
        found = flagged(case)
        if case["answer_is"] == "right":
            verdict = "false alarm" if found else "ok"
        else:
            verdict = "ok" if found else "missed"
        out[case["id"]] = {"answer_is": case["answer_is"], "flagged": found, "verdict": verdict}
    return out


def counts(said: dict[str, dict]) -> dict[str, int]:
    right = [v for v in said.values() if v["answer_is"] == "right"]
    wrong = [v for v in said.values() if v["answer_is"] == "wrong"]
    return {"right": len(right), "false_alarms": sum(v["verdict"] == "false alarm" for v in right),
            "wrong": len(wrong), "missed": sum(v["verdict"] == "missed" for v in wrong)}


def differences(before: dict[str, dict], after: dict[str, dict]) -> list[str]:
    lines = []
    for key in sorted(set(before) | set(after)):
        was, now = before.get(key), after.get(key)
        if was is None:
            lines.append(f"{key}: new, {now['verdict']} (labelled {now['answer_is']}), flagged {now['flagged'] or 'nothing'}")
        elif now is None:
            lines.append(f"{key}: has a verdict on record and is no longer among the cases")
        elif was != now:
            lines.append(f"{key} (labelled {now['answer_is']}): was {was['verdict']}, flagged {was['flagged'] or 'nothing'}. "
                         f"Now {now['verdict']}, flagged {now['flagged'] or 'nothing'}")
    return lines


def summary(said: dict[str, dict], source: dict) -> list[str]:
    n = counts(said)
    lines = [f"{len(said)} public cases from {source['repo']} at {source['commit'][:7]}",
             f"  right answers the reader flags   {n['false_alarms']} of {n['right']}",
             f"  wrong answers the reader passes  {n['missed']} of {n['wrong']}"]
    here = short(READER)
    if source["reader_there"] != here:
        lines.append(f"  The reader here is {here}. The copy overruled ran at that commit is {source['reader_there']}, "
                     "so its own table shows another reader than this one.")
    return lines


def take(checkout: Path) -> None:
    """Copy the cases from a checkout of overruled and write down which commit they are."""
    git = shutil.which("git")
    if not git:
        raise SystemExit("git is needed to say which commit the cases are")

    def said(*args: str) -> str:
        return subprocess.run([git, "-C", str(checkout), *args], capture_output=True, text=True, check=True).stdout.strip()  # noqa: S603  fixed arguments

    commit, dirty = said("rev-parse", "HEAD"), said("status", "--porcelain", "--", "cases", THEIR_COPY)
    if dirty:
        raise SystemExit(f"{checkout} has changes that are not committed, so no commit names what would be copied:\n{dirty}")
    theirs = sorted((checkout / "cases").glob("*.json"))
    if not theirs:
        raise SystemExit(f"no cases in {checkout / 'cases'}")
    for old in CASES.glob("*.json"):
        old.unlink()
    CASES.mkdir(parents=True, exist_ok=True)
    for path in theirs:
        (CASES / path.name).write_bytes(path.read_bytes())
    SOURCE.write_text(json.dumps({"repo": "https://github.com/ferdinandozcc/overruled", "commit": commit,
                                  "cases": len(theirs), "reader_there": short(checkout / THEIR_COPY)}, indent=2) + "\n",
                      encoding="utf-8")


def main(argv: list[str]) -> int:
    if "--take" in argv:
        take(Path(argv[argv.index("--take") + 1]).resolve())
    source = json.loads(SOURCE.read_text(encoding="utf-8"))
    now = verdicts()
    if "--check" in argv:
        moved = differences(json.loads(VERDICTS.read_text(encoding="utf-8")), now)
        if moved:
            print("A change to the reader moved what it says about a public case. Read each line, then run\n"
                  "python tools/public_cases.py and commit verdicts.json so the pull request shows it.\n")
            print("\n".join(moved))
            return 1
    else:
        VERDICTS.write_text(json.dumps(now, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("\n".join(summary(now, source)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
