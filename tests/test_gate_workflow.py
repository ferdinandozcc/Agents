"""The live-eval gate: a pull request never spends, a person starts the paid run, and a run that could not judge fails."""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GATE = (ROOT / ".github" / "workflows" / "evals-on-prompt-change.yml").read_text(encoding="utf-8")


def _job(name: str) -> str:
    """The text of one job, from its key to the next job's key."""
    m = re.search(rf"^  {re.escape(name)}:\n(.*?)(?=^  [\w-]+:\n|\Z)", GATE, re.M | re.S)
    assert m, name
    return m.group(1)


def _picker() -> str:
    m = re.search(r"python3 - <<'PY' >> \"\$GITHUB_OUTPUT\"\n(.*?)\n\s+PY\n", GATE, re.S)
    assert m
    return "\n".join(line[10:] if line.startswith(" " * 10) else line for line in m.group(1).splitlines())


def _pick(tmp_path, changed: list[str]) -> dict[str, str]:
    (tmp_path / "changed.txt").write_text("\n".join(changed), encoding="utf-8")
    (tmp_path / "catalog.json").write_text((ROOT / "catalog.json").read_text(encoding="utf-8"), encoding="utf-8")
    (tmp_path / "evals").mkdir(exist_ok=True)
    cases = tmp_path / "evals" / "cases"
    if not cases.exists():
        cases.symlink_to(ROOT / "evals" / "cases")
    out = subprocess.run([sys.executable, "-c", _picker()], cwd=tmp_path, capture_output=True, text=True, check=True,   # noqa: S603
                         env={"AGENT_MAX_COST_USD": "0.25", "PATH": ""}).stdout
    return dict(line.split("=", 1) for line in out.splitlines())


def _evaluated() -> list[dict]:
    return [r for r in json.loads((ROOT / "catalog.json").read_text(encoding="utf-8")) if r["tested"] == "evaluated"]


def test_the_paid_step_runs_only_when_a_person_starts_the_workflow():
    live = _job("live-evals")
    assert "--live" in live and "if: github.event_name == 'workflow_dispatch'" in live
    for name in ("changed", "ask-a-person"):   # the jobs a pull request runs call no model and hold no key
        assert "--live" not in _job(name) and "ANTHROPIC_API_KEY" not in _job(name), name
    assert GATE.count("--live") == 1


def test_a_pull_request_marks_the_commit_red_and_says_the_most_a_run_costs():
    ask = _job("ask-a-person")
    assert "github.event_name == 'pull_request'" in ask
    assert "state=failure" in ask and "$WORST USD" in ask and "state=success" not in ask


def test_only_the_live_run_can_turn_the_mark_green():
    assert GATE.count("state=success") == 1 and "state=success" in _job("live-evals")
    assert 'if [ "$VERDICT" = "success" ]; then state=success' in GATE


def test_no_key_or_nothing_to_judge_fails_and_is_never_called_skipped():
    live = _job("live-evals")
    for guard in ("if: env.ANTHROPIC_API_KEY == ''", "if: env.AGENTS == ''"):
        step = live.split(guard, 1)[1].split("      - ", 1)[0]
        assert "exit 1" in step, guard
    assert "skipped" not in GATE.lower()
    assert live.index("exit 1") < live.index("--live")   # both stops come before anything is spent


def test_a_change_to_the_gate_or_the_catalog_starts_the_gate():
    for path in ('"catalog.json"', '".github/workflows/evals-on-prompt-change.yml"', '"shared/**"', '"evals/**"',
                 '"**/agent.py"'):
        assert f"- {path}" in GATE, path


def test_shared_evals_catalog_and_gate_changes_touch_every_evaluated_agent(tmp_path):
    everyone = " ".join(r["id"] for r in _evaluated())
    for changed in (["shared/tools.py"], ["evals/graders.py"], ["catalog.json"],
                    [".github/workflows/evals-on-prompt-change.yml"]):
        picked = _pick(tmp_path, changed)
        assert picked["agents"] == everyone, changed
        assert float(picked["worst"]) == int(picked["cases"]) * 0.25 > 0


def test_one_agent_file_touches_that_agent_and_docs_touch_none(tmp_path):
    one = _evaluated()[0]
    picked = _pick(tmp_path, [one["path"]])
    assert picked["agents"] == one["id"] and int(picked["cases"]) >= 1
    for changed in (["README.md"], ["evals/README.md"], ["tests/test_evals.py"], []):
        assert _pick(tmp_path, changed) == {"agents": "", "cases": "0", "worst": "0.00"}, changed


def test_each_run_keeps_its_own_results_and_its_record():
    live = _job("live-evals")
    assert "name: eval-results-${{ github.run_id }}-${{ github.run_attempt }}" in live
    assert "run-record.md" in live and "$HEAD_SHA" in live and "$GITHUB_ACTOR" in live
    assert '"budget_stop"' in live


def test_nothing_from_the_branch_is_pasted_into_a_shell_line():
    """Agent ids come from a file on the judged branch, so they reach the shell as a variable, not as text."""
    for line in GATE.splitlines():
        if "${{" in line:
            key = re.match(r"\s*(?:- )?([\w-]+): ", line)
            assert key and key.group(1) != "run", line
