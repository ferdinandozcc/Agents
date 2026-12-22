## What and why

## Agents affected
<!-- A change to an evaluated agent is marked red until a person runs "Evals on prompt change" on this branch. It says what the run costs at most. -->

## Checklist
- [ ] `ruff check .`, `mypy`, `pytest` pass
- [ ] `python -m shared.catalog --check` passes
- [ ] New tools that touch files or the network use `safe_path` / `_check_url`, with a test
- [ ] Change to an evaluated agent, `shared/` or `evals/`: a person ran the live evals on the last commit and they passed
