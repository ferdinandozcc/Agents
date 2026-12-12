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
    return "\n".join(parts)


def report() -> list[dict]:
    rows = []
    for agent in AGENTS:
        passed = total = 0
        floor: set[str] = set()
        value: set[str] = set()
        for case in cases(agent):
            for name, ok, _ in grade(agent, case, echo(case)):
                total += 1
                passed += ok
                (floor if ok else value).add(name)
        rows.append({"agent": agent, "passed": passed, "total": total, "rate": passed / total,
                     "floor_checks": sorted(floor), "value_checks": sorted(value - floor)})
    return rows


def main() -> None:
    rows = report()
    print("| Agent | A copy of the input passes | Checks that measure the agent's work |")
    print("|---|---|---|")
    for r in rows:
        print(f"| {r['agent']} | {r['passed']}/{r['total']} ({r['rate']:.0%}) | {len(r['value_checks'])} |")
    passed, total = sum(r["passed"] for r in rows), sum(r["total"] for r in rows)
    print(f"\nOverall a copy of the input passes {passed}/{total} checks ({passed / total:.0%}). "
          f"The gate needs {PASS_RATE:.0%}, so no agent can pass by repeating its input.")


if __name__ == "__main__":
    main()
