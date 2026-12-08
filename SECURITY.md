# Security

What this repo assumes, and how it holds:

| Risk | Control | Where |
|---|---|---|
| The model picks a tool argument that reads or overwrites files outside its job | File tools are confined to `AGENT_WORKSPACE`; `..`, absolute paths and outbound symlinks are refused | `shared/tools.py`, `tests/test_tool_sandbox.py` |
| The model is steered (for example by a fetched page) into calling internal services | `fetch_url` refuses non-http(s), localhost, private, link-local and metadata addresses, re-checks every redirect, caps size and time; `AGENT_FETCH_ALLOWLIST` narrows hosts | same |
| A tool crashes mid-run | The error goes back to the model as an `is_error` tool result; the run continues or ends cleanly | `shared/base_agent.py` |
| Runaway loops or cost | Iteration cap, token cap, request timeout, retries with backoff, per-run token accounting | same |
| API keys leak from the browser pages | Keys are held in memory only, never in `localStorage`; pages are documented as local, single-user | `interfaces/README.md` |
| Secrets read by a coding agent working in this repo | Claude Code deny rules on `.env`, keys and secrets; no `curl`/`wget` | `.claude/settings.json` |
| An unreviewed change merges | CODEOWNERS requires a human approval; CI gates lint, types, tests and evals | `.github/` |

Report a vulnerability by opening a private security advisory on this repository.
