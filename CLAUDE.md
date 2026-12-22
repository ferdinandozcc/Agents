# CLAUDE.md

Short on purpose: only what Claude can't work out by reading the repo. Each rule ends with the code or test that
enforces it, and `tests/test_house_rules.py` fails if one of those references disappears.

- Every agent extends `shared/base_agent.py`. Change the loop there, never copy it into an agent. `shared/base_agent.py::BaseAgent` `tests/test_all_agents.py`
- Model-chosen tool arguments are untrusted. File and URL tools go through `shared/tools.py` (workspace-confined, no private addresses). Don't add a tool that touches disk or network without the same checks and a test in `tests/test_tool_sandbox.py`. `shared/tools.py::safe_path` `tests/test_tool_sandbox.py::test_paths_outside_the_workspace_are_refused` `tests/test_tool_sandbox.py::test_unsafe_urls_are_refused_before_any_request`
- A new agent ships with its catalog entry (`python -m shared.catalog`). An agent that other agents or the MCP server will call ships with eval cases and a grader in `evals/` too. Use `/new-agent`. `shared/catalog.py::build` `tests/test_cli_catalog_utils.py::test_catalog_is_current_and_complete`
- Graders are plain code. Use a model judge only for checks code can't express, never for numbers or dates. A grader that stops catching its bad reference fails a test. `evals/graders.py` `tests/test_evals.py::test_every_good_reference_passes_and_every_bad_one_fails`
- The gate is per case: every case passes 90% of checks of its own with no invented number or date, and a copy of the input never reaches it. Don't lower it to make a change pass. `evals/run.py::PASS_RATE` `tests/test_evals.py::test_a_copy_of_the_input_never_reaches_the_gate`
- An action that reaches people waits for a person. What a tool does is listed in `shared/effects.py`, an unlisted tool is held, and a coding agent never runs `python -m shared.approvals approve` or `reject`. `shared/approvals.py::release` `shared/effects.py::effect_of` `tests/test_approval_line.py::test_an_external_call_is_recorded_and_not_run` `tests/test_all_agents.py::test_every_declared_tool_has_a_listed_effect`
- Some changes cost money. A pull request that touches `shared/`, any `agent.py`, `catalog.json`, the gate workflow or anything in `evals/` except Markdown is marked red until a person runs its live evals on the paid model. A pull request never starts them, and `--live` runs and the Live evals workflow spend too. A person decides to spend, so a coding agent never starts one, and every paid workflow has a spend cap per agent run. `.github/workflows/evals-on-prompt-change.yml` `.github/workflows/live-evals.yml` `tools/guard.py::check` `tests/test_house_rules.py::test_every_workflow_that_calls_the_model_has_a_spend_cap` `tests/test_gate_workflow.py::test_the_paid_step_runs_only_when_a_person_starts_the_workflow`
- `docs/index.html` is built by `tools/build_demo.py`, never edited by hand. `demo/recorded_runs.json` holds live runs as recorded; a coding agent doesn't edit it. `tests/test_demo.py::test_the_committed_page_is_what_the_code_builds` `tools/guard.py::PROTECTED`

Done means: `ruff check .`, `mypy shared mcp_server evals`, `pytest -q`, `python -m shared.catalog --check` (catalog.json and CATALOG.md), `python tools/build_demo.py --check` (docs/index.html) and `python tools/readme_art.py --check` (the README images) all pass. The hook runs the fast ones after each edit. `.github/workflows/ci.yml`

`tools/guard.py` is wired as a Claude Code hook (`.claude/settings.json`). It refuses the commands and edits above
before they run. It is a seatbelt, not a security boundary.
