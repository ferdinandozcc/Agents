# CLAUDE.md

Short on purpose: only what Claude can't work out by reading the repo.

- Every agent extends `shared/base_agent.py`. Change the loop there, never copy it into an agent.
- Model-chosen tool arguments are untrusted. File and URL tools go through `shared/tools.py` (workspace-confined, no private addresses). Don't add a tool that touches disk or network without the same checks and a test in `tests/test_tool_sandbox.py`.
- A new agent ships with its catalog entry (`python -m shared.catalog`). An agent that other agents or the MCP server will call ships with eval cases and a grader in `evals/` too. Use `/new-agent`.
- Graders are plain code. Use a model judge only for checks code can't express, never for numbers or dates.
- Done means: `ruff check .`, `mypy shared mcp_server evals`, `pytest -q`, `python -m shared.catalog --check` (catalog.json and CATALOG.md) and `python tools/build_demo.py --check` (docs/index.html) all pass. The hook runs the fast ones after each edit.
- `docs/index.html` is built by `tools/build_demo.py`, never edited by hand. `evals/recorded_runs.json` holds live runs as recorded; don't edit their totals.
