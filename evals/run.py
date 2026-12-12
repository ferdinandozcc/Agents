"""Run the evals.

    python -m evals.run            # grade the reference outputs (no API key needed)
    python -m evals.run --live     # run the real agents on every case and grade them (needs ANTHROPIC_API_KEY)
    python -m evals.run --live --repeat 3   # each case three times: pass^3 counts a case only if all three runs pass

Live runs write evals/results/latest.md and exit with an error when the gate fails:
any invented number or date, or fewer than 90% of checks passing. With --repeat, the report adds pass^k,
the share of cases that met the bar in every run, because one good run doesn't show an agent is reliable.
"""
import argparse
import importlib.util
import json
import re
import sys
from datetime import datetime
from pathlib import Path

from evals.graders import GRADERS

ROOT = Path(__file__).resolve().parent.parent
AGENTS = {
    "status_report": ("operations/status_report/agent.py", "StatusReportAgent"),
    "meeting_note_taker": ("personal/meeting_note_taker/agent.py", "MeetingNoteTakerAgent"),
    "risk_register_manager": ("operations/risk_register_manager/agent.py", "RiskRegisterManagerAgent"),
    "sprint_retrospective": ("product/sprint_retrospective/agent.py", "SprintRetrospectiveAgent"),
    "sprint_velocity_tracker": ("engineering/sprint_velocity_tracker/agent.py", "SprintVelocityTrackerAgent"),
    "user_story_generator": ("product/user_story_generator/agent.py", "UserStoryGeneratorAgent"),
    "release_notes_writer": ("product/release_notes_writer/agent.py", "ReleaseNotesWriterAgent"),
    "prd_writer": ("product/prd_writer/agent.py", "PRDWriterAgent"),
    "roadmap_assistant": ("product/roadmap_assistant/agent.py", "RoadmapAssistantAgent"),
    "change_management_planner": ("operations/change_management_planner/agent.py", "ChangeManagementPlannerAgent"),
    "tender_requirements_reader": ("operations/tender_requirements_reader/agent.py", "TenderRequirementsReaderAgent"),
    "bid_compliance_checker": ("operations/bid_compliance_checker/agent.py", "BidComplianceCheckerAgent"),
    "grant_justification_reviewer": ("operations/grant_justification_reviewer/agent.py", "GrantJustificationReviewerAgent"),
}
CRITICAL = ("no invented numbers", "no invented dates")
PASS_RATE = 0.90


def cases(agent):
    return json.loads((ROOT / "evals" / "cases" / f"{agent}.json").read_text())


def load_agent(agent):
    path, cls = AGENTS[agent]
    sys.path.insert(0, str(ROOT))
    spec = importlib.util.spec_from_file_location(f"agent_{agent}", ROOT / path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load agent from {ROOT / path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod, getattr(mod, cls)


def run_live(agent, case):
    """Run the agent in an empty workspace and grade what it said plus any document it saved."""
    import os
    import tempfile
    with tempfile.TemporaryDirectory() as ws:
        os.environ["AGENT_WORKSPACE"] = ws
        answer = _run_live(agent, case)
        saved = [p.read_text() for p in sorted(Path(ws).rglob("*.md"))]
    return "\n\n".join([answer, *saved])


def _run_live(agent, case):
    mod, cls = load_agent(agent)
    if agent == "status_report":
        mod.SAMPLE_UPDATES = case["updates"]          # the agent's collect tool returns the case's updates
        return cls().run(case["prompt"])
    if agent == "meeting_note_taker":
        return cls().run(case["prompt"] + case["transcript"])
    return cls().run(case["prompt"])


def grade(agent, case, output):
    """Numbers the agent's own prompt template asks for (e.g. "Next 2 Weeks") are not invented."""
    mod, cls = load_agent(agent)
    texts = [cls.system_prompt] + [v for k, v in vars(mod).items() if k.endswith("TEMPLATE") and isinstance(v, str)]
    template = {n for t in texts for n in re.findall(r"(?<![\w.])\d+(?:[.,]\d+)?", t)}
    case = {**case, "allowed_numbers": sorted(set(case.get("allowed_numbers", [])) | template)}
    return GRADERS[agent](output, case)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--live", action="store_true")
    ap.add_argument("--repeat", type=int, default=1, help="live runs per case; pass^k needs every run to meet the bar")
    ap.add_argument("--only", nargs="*", default=None,
                    help="agent ids to evaluate (default: all evaluated agents); CI passes the agents a pull request changed")
    args = ap.parse_args()
    selected = [a for a in AGENTS if args.only is None or a in args.only]
    if args.only is not None and not selected:
        print("No evaluated agent changed; nothing to run.")
        sys.exit(0)
    repeat = max(1, args.repeat) if args.live else 1
    rows, total, passed, critical_fail = [], 0, 0, []
    every_run_ok: dict[str, bool] = {}
    for agent in selected:
        for case in cases(agent):
            for run in range(1, repeat + 1):
                label = case["id"] if repeat == 1 else f"{case['id']} run {run}"
                if args.live:
                    output = run_live(agent, case)
                else:
                    ref = ROOT / "evals" / "reference" / agent / f"{case['id']}.good.md"
                    if not ref.exists():
                        continue
                    output = ref.read_text()
                if args.live:   # keep every live output, so a failed check can be read, not guessed
                    out_dir = ROOT / "evals" / "results" / "outputs" / agent
                    out_dir.mkdir(parents=True, exist_ok=True)
                    (out_dir / f"{label.replace(' ', '-')}.md").write_text(output)
                checks = grade(agent, case, output)
                ok = sum(p for _, p, _ in checks)
                total += len(checks)
                passed += ok
                crit = [f"{label}: {n} ({d})" for n, p, d in checks if not p and n in CRITICAL]
                critical_fail += crit
                key = f"{agent}/{case['id']}"
                every_run_ok[key] = every_run_ok.get(key, True) and not crit and ok >= PASS_RATE * len(checks)
                rows.append((agent, label, ok, len(checks), [f"{n} {('(' + d + ')') if d else ''}".strip() for n, p, d in checks if not p]))
    rate = passed / total if total else 0
    lines = [f"# Eval results ({'live' if args.live else 'reference outputs'}), {datetime.now():%Y-%m-%d %H:%M}", "",
             "| Agent | Case | Checks passed | Failed checks |", "|---|---|---|---|"]
    lines += [f"| {a} | {c} | {ok}/{n} | {'; '.join(f) or '-'} |" for a, c, ok, n, f in rows]
    gate = rate >= PASS_RATE and not critical_fail
    lines += ["", f"**Overall: {passed}/{total} checks ({rate:.0%}). Gate: {'PASS' if gate else 'FAIL'}** "
              f"(needs {PASS_RATE:.0%} and no invented numbers or dates)."]
    pass_k = sum(every_run_ok.values()) / len(every_run_ok) if every_run_ok else 0
    if repeat > 1:
        lines += [f"pass^{repeat}: {sum(every_run_ok.values())}/{len(every_run_ok)} cases ({pass_k:.0%}) met the bar in all "
                  f"{repeat} runs. Cases that failed at least once: "
                  f"{', '.join(k for k, v in every_run_ok.items() if not v) or 'none'}."]
    report = "\n".join(lines)
    print(report)
    if args.live:
        for a, c, ok, n, failed in rows:
            if failed:
                text = (ROOT / "evals" / "results" / "outputs" / a / f"{c.replace(' ', '-')}.md").read_text()
                print(f"\n::group::{a} {c} output ({ok}/{n})\n{text}\n::endgroup::")
    if args.live:
        out = ROOT / "evals" / "results"
        out.mkdir(exist_ok=True)
        (out / "latest.md").write_text(report + "\n")
        summary = {"date": f"{datetime.now():%Y-%m-%d}", "agents": selected, "passed": passed, "total": total,
                   "rate": round(rate, 4), "gate": gate, "critical_failures": critical_fail,
                   "repeat": repeat, "pass_k": round(pass_k, 4)}
        (out / "latest.json").write_text(json.dumps(summary, indent=2) + "\n")
        with (out / "history.jsonl").open("a") as f:   # one line per live run: the trend, not just the last result
            f.write(json.dumps(summary) + "\n")
    sys.exit(0 if gate else 1)


if __name__ == "__main__":
    main()
