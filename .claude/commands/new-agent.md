---
description: Scaffold a new agent together with its catalog entry and, if it will be called by other agents, its evals
argument-hint: <category> <agent_id> "<one-line job description>"
---

Create a new agent: $ARGUMENTS

1. Read one evaluated agent in the same category first (see `catalog.json`, `tested: evaluated`) and follow its structure.
2. Create `<category>/<agent_id>/agent.py` extending `BaseAgent`, plus a short README. Use shared tools from `shared/tools.py`; any new tool that reads files or the network must reuse `safe_path` / `_check_url`.
3. Run `python -m shared.catalog` to add it to the catalog.
4. Ask me whether this agent will be called by other agents or by the MCP server. If yes, add `evals/cases/<agent_id>.json` with at least three cases (one adversarial: data that tempts it to invent a number), a grader in `evals/graders.py`, a reference output, and register it in `evals/run.py`.
5. Finish only when `ruff check .`, `pytest -q` and `python -m shared.catalog --check` pass. Show me the diff summary.
