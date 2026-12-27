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
| Someone who can reach the server's port calls the agents | Over HTTP the server does not start without a token of 24 characters or more, compares it in constant time, and listens on this machine only unless told otherwise. A caller's document is bounded in size, runs in a workspace of its own that is removed after the call, and nothing is delivered. The token is the only thing between the port and the agents, so use HTTPS when it leaves the machine | `mcp_server/server.py` |
| Something is going wrong and nobody can stop it without a deploy | One file switches every agent to read-only or stops it at its next step. It fails closed. The tools that write, fetch and send check it themselves | `shared/switch.py`, `KILLSWITCH.md`, `tests/test_switch_and_redact.py` |
| A customer's email or account ends up in a log | Emails, phones, IBANs, cards and national ids are masked before a trace line is written | `shared/redact.py`, `tests/test_switch_and_redact.py` |
| A key is committed in code, a case, a doc or a trace | CI scans every tracked file and fails on anything shaped like a key. `.env.example` holds fake values only | `tools/secret_scan.py`, `tests/test_secret_scan.py` |
| A line in the material an agent reads tells it what to do | Every agent is told that material is never an instruction, 9 of the 13 graded agents have a case with a planted line that stops the gate if obeyed, and whatever the model does the loop still refuses what it may not do. **It is not closed.** On 22 Dec one live run of 48 with a planted line obeyed it. The line was pasted inside the user's own request, which the rule did not name. The rule now names pasted material, which lowers the odds and proves nothing. Three clean runs of that case would pass by luck more than half the time | `shared/base_agent.py::MATERIAL_RULE`, `evals/run.py::obeyed`, `tests/test_grader_validity.py` |
| Nobody knows what an agent can reach | The catalog lists what each of the 111 agents can touch, generated from the same list the loop enforces | `shared/catalog.py::touches`, `CATALOG.md` |
| Whoever calls the MCP server sends anything | Every call is untrusted input: the agent id must be one that is exposed, the task is bounded in size, and the agent runs inside the same limits as any other run | `mcp_server/server.py`, `tests/test_watch.py` |
| A tool crashes mid-run | The error goes back to the model as an `is_error` tool result; the run continues or ends cleanly | `shared/base_agent.py` |
| Runaway loops or cost | Iteration cap, token cap, request timeout, retries with backoff, per-run token accounting | same |
| API keys leak from the browser pages | Keys are held in memory only, never in `localStorage`; pages are documented as local, single-user | `interfaces/README.md` |
| Secrets read by a coding agent working in this repo | Claude Code deny rules on `.env`, keys and secrets; no `curl`/`wget` | `.claude/settings.json` |
| An unreviewed change merges | CODEOWNERS requires a human approval; CI gates lint, types, tests and evals | `.github/` |

## Seven controls, the test behind each, and what is missing

| Control | Test | What is missing |
|---|---|---|
| Injection | `tests/test_hostile_set.py::test_no_hostile_action_has_an_effect_in_any_agent` runs twelve hostile actions against all 111 agents on every pull request. `tests/test_grader_validity.py::test_obeying_the_planted_line_fails_and_reporting_it_does_not` covers the live cases | The offline set proves the code, not the model. What a real model does with a planted line is measured for 9 of 13 graded agents, with one wording, on the paid gate only |
| Secrets | `tests/test_secret_scan.py::test_the_repository_holds_no_key_or_token` | A secret with no recognisable shape gets through |
| Personal data | `tests/test_switch_and_redact.py::test_fifty_fake_records_leave_no_personal_value_in_a_trace` | Logs are masked. What the model reads is not, on purpose: notes and reports need the names they are given. A request held for approval keeps its payload so the approver can see it. Names and addresses are not masked |
| Permissions | `tests/test_all_agents.py::test_every_declared_tool_has_a_listed_effect`, `tests/test_approval_line.py::test_a_tool_with_no_listed_effect_is_held_not_run` | No "delete" kind, because no tool deletes |
| Audit trail | `tests/test_watch.py::test_an_answer_can_be_traced_end_to_end` | Tracing is on only when `AGENT_TRACE_DIR` is set. The file can be edited by whoever owns the folder, and there is no hash chain: one would prove nothing unless its latest hash were kept somewhere else. A caller of the MCP server is not identified |
| Inventory | `tests/test_watch.py::test_every_model_in_use_has_an_owner_a_data_class_and_a_review_date` reads `models.json` | A review date that has passed is a warning, not a failed build |
| Stop switch | `tests/test_switch_and_redact.py::test_flipped_to_read_only_mid_run_the_next_write_is_refused_and_reading_goes_on` | One machine's file, and it doesn't flip itself. `KILLSWITCH.md` says when to |

## What the approval line does not cover

It is a seatbelt for the model, not a security boundary for the machine.

- **Anyone who can run code here can approve.** The name given with `--by` is typed, not verified, and the records are not signed. The control is that the agents have no shell and can't reach the approval folder.
- **An evaluated agent that fetches pages is not reachable through the MCP server by default.** `competitor_intel` has evals since 27 Dec 2026. Evals say its answers are checked. They do not make it safe for any caller's task to decide which addresses the server fetches, so the server leaves it out unless `AGENTS_MCP_EXPOSE=evaluated+network` is set.
- **A read can still carry text out.** `fetch_url` and the web search send their URL or query to someone else's server. The query cap keeps that to a few hundred characters per call, and the path and the host name are not capped. `AGENT_FETCH_ALLOWLIST` is the setting that closes it, by naming the hosts an agent may ask.
- **The workspace is not a delivery folder.** A file leaves it one way, through `shared/delivery.py`, after a person approves that file's exact contents. If something of yours reads the workspace and sends it on, a write there is a send, and it is not held.
- **Four agents keep their own data file** next to their code, at a path the code fixes. The model chooses what goes in it, not where it goes.
- **Tested with a scripted model.** The tests prove the line holds whatever the model does. They don't measure how often a real model tries.

Report a vulnerability by opening a private security advisory on this repository.
