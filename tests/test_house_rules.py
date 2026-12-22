"""CLAUDE.md's rules point at code, the paid workflows have a spend cap, and the guard refuses what the rules forbid."""
import importlib
import importlib.util
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORKFLOWS = ROOT / ".github" / "workflows"


def test_every_house_rule_points_at_code_that_exists():
    text = (ROOT / "CLAUDE.md").read_text(encoding="utf-8")
    assert len([ln for ln in text.splitlines() if ln.startswith("- ")]) >= 7
    refs = [r for r in re.findall(r"`([^`\s]+)`", text) if "/" in r and not r.startswith("/")]
    assert len(refs) >= 15
    for ref in refs:
        path, _, symbol = ref.partition("::")
        assert (ROOT / path).exists(), ref
        if symbol and path.startswith("tests/"):
            assert f"def {symbol}(" in (ROOT / path).read_text(encoding="utf-8"), ref
        elif symbol:
            mod = importlib.import_module(path.removesuffix(".py").replace("/", "."))
            assert hasattr(mod, symbol), ref


def test_done_means_what_ci_runs():
    ci = (WORKFLOWS / "ci.yml").read_text(encoding="utf-8")
    rules = (ROOT / "CLAUDE.md").read_text(encoding="utf-8")
    for cmd in ("ruff check .", "python -m shared.catalog --check", "python tools/build_demo.py --check"):
        assert cmd in ci and cmd in rules, cmd
    assert "pytest" in ci and "mypy" in ci


# answers: stop
def test_every_workflow_that_calls_the_model_has_a_spend_cap():
    paid = [p for p in sorted(WORKFLOWS.glob("*.yml")) if "--live" in p.read_text(encoding="utf-8")]
    assert {p.name for p in paid} == {"chain-live.yml", "evals-on-prompt-change.yml", "live-evals.yml"}
    for p in paid:
        text = p.read_text(encoding="utf-8")
        for var in ("AGENT_MAX_COST_USD", "AGENT_PRICE_IN", "AGENT_PRICE_OUT"):   # a cap needs prices to count
            assert re.search(rf"^\s+{var}:", text, re.M), (p.name, var)
    # the chain's live run is started by a person and by nothing else
    chain = (WORKFLOWS / "chain-live.yml").read_text(encoding="utf-8")
    assert re.search(r"^on:\n  workflow_dispatch:", chain, re.M) and "pull_request" not in chain and "schedule" not in chain


def test_a_docs_only_change_to_evals_starts_no_paid_run():
    gate = (WORKFLOWS / "evals-on-prompt-change.yml").read_text(encoding="utf-8")
    assert '"!evals/**/*.md"' in gate


def test_the_gate_in_the_rules_is_the_gate_in_the_code():
    from evals.graders import Form
    from evals.run import PASS_RATE, met_the_bar
    rules = (ROOT / "CLAUDE.md").read_text(encoding="utf-8")
    assert PASS_RATE == 0.90 and "under 90% of checks" in rules                 # the line a copy of the input stays under
    assert "every check on what an answer says passes" in rules                 # the bar since 22 Dec
    assert not met_the_bar([("a", True, "")] * 9 + [("b", False, "")])          # 90% of ten is no longer enough
    assert "A check on form is shown and never fails a case alone" in rules
    assert met_the_bar([("a", True, ""), (Form("layout"), False, "")])


def _guard(call: dict) -> int:
    spec = importlib.util.spec_from_file_location("guard", ROOT / "tools" / "guard.py")
    assert spec and spec.loader
    guard = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(guard)
    return 2 if guard.check(call) else 0


def test_the_coding_agent_cannot_spend_or_rewrite_a_recorded_run():
    refused = [
        {"tool_name": "Bash", "tool_input": {"command": "python -m evals.run --live"}},
        {"tool_name": "Bash", "tool_input": {"command": "python -m evals.run --repeat 3 --live --only status_report"}},
        {"tool_name": "Bash", "tool_input": {"command": "python -m evals.smoke --live"}},
        {"tool_name": "Bash", "tool_input": {"command": "gh workflow run live-evals.yml -f repeat=3"}},
        {"tool_name": "Bash", "tool_input": {"command": "gh secret set ANTHROPIC_API_KEY"}},
        {"tool_name": "Edit", "tool_input": {"file_path": str(ROOT / "demo" / "recorded_runs.json")}},
        {"tool_name": "Bash", "tool_input": {"command": "sed -i 's/143/144/' demo/recorded_runs.json"}},
        {"tool_name": "Write", "tool_input": {"file_path": str(ROOT / "CLAUDE.md")}},
        # a person approves what an agent wants to send; a coding agent may read the requests and no more
        {"tool_name": "Bash", "tool_input": {"command": "python -m shared.approvals approve ab12cd34ef567890 --by Someone"}},
        {"tool_name": "Bash", "tool_input": {"command": "cd /repo && python3 -m shared.approvals  reject ab12cd34ef567890 --by x"}},
        # a person switches the agents back on; a coding agent may only slow them down or stop them
        {"tool_name": "Bash", "tool_input": {"command": "python -m shared.switch run"}},
        {"tool_name": "Bash", "tool_input": {"command": "cd /repo && python3 -m shared.switch  run --by Someone"}},
        # a person starts a live run of a chain, as with every run that spends
        {"tool_name": "Bash", "tool_input": {"command": "python tools/chain_live.py --live --repeat 3"}},
        {"tool_name": "Bash", "tool_input": {"command": "cd /repo && python3 tools/chain_live.py --repeat 1 --live"}},
    ]
    allowed = [
        {"tool_name": "Bash", "tool_input": {"command": "python -m evals.run"}},
        {"tool_name": "Bash", "tool_input": {"command": "python -m evals.baseline"}},
        {"tool_name": "Bash", "tool_input": {"command": "python tools/build_demo.py --check"}},
        {"tool_name": "Edit", "tool_input": {"file_path": str(ROOT / "evals" / "graders.py")}},
        {"tool_name": "Read", "tool_input": {"file_path": str(ROOT / "demo" / "recorded_runs.json")}},
        {"tool_name": "Bash", "tool_input": {"command": "python -m shared.approvals list"}},
        {"tool_name": "Bash", "tool_input": {"command": "python -m shared.approvals show ab12cd34ef567890"}},
        {"tool_name": "Bash", "tool_input": {"command": "python -m shared.switch read-only"}},
        {"tool_name": "Bash", "tool_input": {"command": "python tools/chain_live.py"}},
        {"tool_name": "Bash", "tool_input": {"command": "python -m shared.switch stop"}},
        {"tool_name": "Bash", "tool_input": {"command": "python -m shared.switch"}},
        {"tool_name": "Bash", "tool_input": {"command": "python -m evals.run   # then run the tests"}},
        {"tool_name": "Edit", "tool_input": {"file_path": str(ROOT / "shared" / "approvals.py")}},
    ]
    assert [_guard(c) for c in refused] == [2] * len(refused)
    assert [_guard(c) for c in allowed] == [0] * len(allowed)


def test_the_guard_is_wired_before_every_shell_command_and_edit():
    s = json.loads((ROOT / ".claude" / "settings.json").read_text(encoding="utf-8"))
    assert any("Bash" in h["matcher"] and "Edit" in h["matcher"]
               and any("tools/guard.py" in c["command"] for c in h["hooks"]) for h in s["hooks"]["PreToolUse"])
