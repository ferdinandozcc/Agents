# Security

What this repo assumes, and how it holds:

| Risk | Control | Where |
|---|---|---|
| The model picks a tool argument that reads or overwrites files outside its job | File tools are confined to `AGENT_WORKSPACE`; `..`, absolute paths and outbound symlinks are refused | `shared/tools.py`, `tests/test_tool_sandbox.py` |
| The model is steered (for example by a fetched page) into calling internal services | `fetch_url` refuses non-http(s), localhost, private, link-local and metadata addresses, re-checks every redirect, caps size and time; `AGENT_FETCH_ALLOWLIST` narrows hosts | same |
| Nobody set a workspace, so the tools get the folder the code runs in, with `.env` and the loop itself | Unset, the workspace is `agent_workspace/`, a folder of its own | `shared/tools.py`, `tests/test_tool_sandbox.py` |
| The model sends something to a person or an outside system on its own, because of its prompt, a document it read or a page it fetched | The loop never runs a tool whose effect is external. It records the request and stops asking after two. A person approves at a terminal, and that runs the stored request byte for byte, once. The tool checks again and refuses any other call | `shared/approvals.py`, `shared/effects.py`, `tests/test_approval_line.py` |
| A new tool is added and nobody says what it does | A tool with no listed effect is held like an external one, and a test fails until it is listed | `shared/effects.py`, `tests/test_all_agents.py` |
| The model writes its own approval | The approval folder must be outside the workspace or every request is refused, and the file tools can't leave the workspace | `shared/approvals.py` |
| The model calls a tool the agent never declared | Refused before any tool code runs | `shared/base_agent.py` |
| The model sends text out inside a URL | The query string of `fetch_url` is capped at 256 characters. This limits the channel and does not close it, see below | `shared/tools.py` |
| One agent's answer steers the next one in a chain | The chain is code. The next agent gets the answer as marked material, code compares the requirement ids on both sides, and neither agent has a tool that sends | `operations/tender_pipeline/pipeline.py`, `tests/test_tender_pipeline.py` |
| A file is approved and then changed before it leaves | The request carries the file's SHA-256 and the delivery re-checks it | `shared/delivery.py` |
| A chain of agents spends one cap per agent | The cap is for the chain. Each step counts what the earlier ones spent | `shared/base_agent.py`, `tests/test_tender_pipeline.py` |
| A tool crashes mid-run | The error goes back to the model as an `is_error` tool result; the run continues or ends cleanly | `shared/base_agent.py` |
| Runaway loops or cost | Iteration cap, token cap, request timeout, retries with backoff, per-run token accounting | same |
| API keys leak from the browser pages | Keys are held in memory only, never in `localStorage`; pages are documented as local, single-user | `interfaces/README.md` |
| Secrets read by a coding agent working in this repo | Claude Code deny rules on `.env`, keys and secrets; no `curl`/`wget` | `.claude/settings.json` |
| An unreviewed change merges | CODEOWNERS requires a human approval; CI gates lint, types, tests and evals | `.github/` |

## What the approval line does not cover

It is a seatbelt for the model, not a security boundary for the machine.

- **Anyone who can run code here can approve.** The name given with `--by` is typed, not verified, and the records are not signed. The control is that the agents have no shell and can't reach the approval folder.
- **A read can still carry text out.** `fetch_url` and the web search send their URL or query to someone else's server. The query cap keeps that to a few hundred characters per call, and the path and the host name are not capped. `AGENT_FETCH_ALLOWLIST` is the setting that closes it, by naming the hosts an agent may ask.
- **The workspace is not a delivery folder.** A file leaves it one way, through `shared/delivery.py`, after a person approves that file's exact contents. If something of yours reads the workspace and sends it on, a write there is a send, and it is not held.
- **Four agents keep their own data file** next to their code, at a path the code fixes. The model chooses what goes in it, not where it goes.
- **Tested with a scripted model.** The tests prove the line holds whatever the model does. They don't measure how often a real model tries.

Report a vulnerability by opening a private security advisory on this repository.
