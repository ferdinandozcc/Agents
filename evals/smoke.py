"""Live smoke test for every agent.

    python -m evals.smoke --live                 # all agents (needs ANTHROPIC_API_KEY)
    python -m evals.smoke --live --only product  # one category

Each agent gets one short task built from its own description. The checks are deliberately light:
the agent answers, does not hit the iteration limit, and uses the section headings its prompt asks for.
This catches broken agents and prompt regressions; it does not judge quality. Quality is what
evals/run.py checks for the ten project-management agents.

Writes evals/results/smoke.md. Exits with an error if fewer than 95% of agents pass.
"""
import argparse
import os
import re
import sys
import tempfile
from datetime import datetime
from pathlib import Path

from evals.discover import ROOT, agent_paths, description, load

PASS_RATE = 0.95


def task_for(mod):
    what = description(mod) or "your job"
    return (f"Show me what you do ({what}) with a short, realistic example for a small software company. "
            "Make reasonable assumptions instead of asking questions, and do not use any tools.")


def expected_headings(prompt):
    """Markdown headings the system prompt tells the agent to use, e.g. '## Summary'."""
    return re.findall(r"^\s*#{2,3}\s+([A-Z][^\n#]{2,40})$", prompt or "", re.M)


def check(output, prompt):
    checks = [("answers", bool(output and len(output.strip()) > 80)),
              ("does not hit the iteration limit", "Max iterations" not in (output or ""))]
    heads = expected_headings(prompt)
    if heads:
        found = sum(1 for h in heads if h.strip().lower() in (output or "").lower())
        checks.append((f"uses its own headings ({found}/{len(heads)})", found >= max(1, len(heads) // 2)))
    return checks


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--live", action="store_true", help="call the API (required; there is no offline mode)")
    ap.add_argument("--only", help="limit to one category folder, e.g. product")
    args = ap.parse_args()
    if not args.live or not os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("Smoke tests call the API: run with --live and ANTHROPIC_API_KEY set.")
    rows, ok_agents = [], 0
    paths = [p for p in agent_paths() if not args.only or p.parts[-3] == args.only]
    cwd = os.getcwd()
    for path in paths:
        name = "/".join(path.relative_to(ROOT).parts[:-1])
        try:
            mod, cls = load(path)
            agent = cls()
            with tempfile.TemporaryDirectory() as tmp:   # any files the agent writes stay out of the repo
                os.chdir(tmp)
                output = agent.run(task_for(mod))
            checks = check(output, getattr(agent, "system_prompt", ""))
        except Exception as e:                       # a crash is a failure, not a stop
            checks = [(f"runs without error ({type(e).__name__}: {str(e)[:80]})", False)]
        finally:
            os.chdir(cwd)
        passed = all(p for _, p in checks)
        ok_agents += passed
        rows.append((name, passed, [n for n, p in checks if not p]))
        print(f"{'PASS' if passed else 'FAIL'}  {name}", flush=True)
    rate = ok_agents / len(rows) if rows else 0
    lines = [f"# Smoke test (live), {datetime.now():%Y-%m-%d %H:%M}", "",
             f"**{ok_agents}/{len(rows)} agents passed ({rate:.0%}). Gate: {'PASS' if rate >= PASS_RATE else 'FAIL'}** "
             f"(needs {PASS_RATE:.0%}).", "", "| Agent | Result | Failed checks |", "|---|---|---|"]
    lines += [f"| {n} | {'✅' if p else '❌'} | {'; '.join(f) or '-'} |" for n, p, f in rows]
    out = ROOT / "evals" / "results"
    out.mkdir(exist_ok=True)
    (out / "smoke.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[:3]))
    sys.exit(0 if rate >= PASS_RATE else 1)


if __name__ == "__main__":
    main()
