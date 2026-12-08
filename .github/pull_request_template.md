## What and why

## Agents affected
<!-- Evaluated agents get live evals automatically (see "Evals on prompt change"). -->

## Checklist
- [ ] `ruff check .`, `mypy`, `pytest` pass
- [ ] `python -m shared.catalog --check` passes
- [ ] New tools that touch files or the network use `safe_path` / `_check_url`, with a test
- [ ] Prompt change to an evaluated agent: live evals passed in CI
