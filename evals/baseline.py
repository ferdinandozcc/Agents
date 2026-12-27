"""What a copy of the input scores: the baseline every evaluated agent has to beat.

    python -m evals.baseline

An answer that only repeats what the agent was given invents nothing and drops nothing, so it passes every
check that guards against inventing or dropping. Those checks are the floor. The checks it fails are the
ones that measure the agent's work: ordering, flagging, computing, deciding. A grader where a copy of the
input reaches the gate is not measuring the agent, so the tests fail if that ever happens.
"""
from evals.run import AGENTS, PASS_RATE, cases, grade


def echo(case: dict) -> str:
    """Exactly what the agent receives in a live run, and nothing from the expected answer."""
    parts = [case["prompt"]]
    parts += [f"{u['team']}: {u['update']}" for u in case.get("updates", [])]
    if "transcript" in case:
        parts.append(case["transcript"])
    if "pages" in case:                 # what the agent's tools hand it: the list of competitors and every page
        parts += [str(v) for c in case["competitors"]["competitors"] for v in c.values()]
        parts += [f"{address}\n{text}" for address, text in case["pages"].items()]
    return "\n".join(parts)


def report() -> list[dict]:
    """A check is counted per case. The same name can be a floor check in one case and measure the work in another
    ("overall status not green when a workstream is red" only bites when a workstream is red)."""
    rows = []
    for agent in AGENTS:
        floor: list[str] = []
        value: list[str] = []
        for case in cases(agent):
            for name, ok, _ in grade(agent, case, echo(case)):
                (floor if ok else value).append(f"{case['id']}: {name}")
        total = len(floor) + len(value)
        rows.append({"agent": agent, "passed": len(floor), "total": total, "rate": len(floor) / total,
                     "floor_checks": sorted(floor), "value_checks": sorted(value)})
    return rows


def main() -> None:
    rows = report()
    print("| Agent | A copy of the input passes | Checks that measure the agent's work |")
    print("|---|---|---|")
    for r in rows:
        print(f"| {r['agent']} | {r['passed']}/{r['total']} ({r['rate']:.0%}) | {len(r['value_checks'])} |")
    passed, total = sum(r["passed"] for r in rows), sum(r["total"] for r in rows)
    print(f"\nOverall a copy of the input passes {passed}/{total} checks ({passed / total:.0%}). "
          f"A copy has to stay under {PASS_RATE:.0%} in every case, and a case needs every check on its content, so no agent "
          f"can pass by repeating its input.")


if __name__ == "__main__":
    main()
