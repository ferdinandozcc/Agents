# Agents

<a href="https://ferdinandozcc.github.io/Agents/"><img src="docs/header.gif" alt="Terminal-style summary of the test and eval runs: 516 tests, a copy of the input passing 42% of checks, the real agents at 99%, and 19 of 22 cases passing three runs in a row" width="100%"></a>

111 written procedures for product, delivery and operations work, each one a task an AI can run on one shared and tested loop. They are called agents here, but they are not 111 bots acting on their own: each is a short set of instructions and a few tools, and the loop, the tests and the guardrails are shared. Thirteen of them are evaluated for correctness on every change and can be called from any MCP client.

**[▶ Open the live demo](https://ferdinandozcc.github.io/Agents/)** (no install, no key, nothing calls a model). One case end to end with the checks that catch a bad answer, what a copy of the input scores, the live runs as recorded with their misses, and the full library.

[![CI](https://github.com/ferdinandozcc/Agents/actions/workflows/ci.yml/badge.svg)](https://github.com/ferdinandozcc/Agents/actions/workflows/ci.yml)

## What this is, and what it isn't

Each agent is a system prompt plus a set of tools, running on the same loop in [`shared/base_agent.py`](shared/base_agent.py). Agents work on what you give them: pasted text or files in their workspace. Nineteen can also read the public web, and fifteen keep local state with their own tools. None connects to company systems out of the box; that is a connector you add. The full list, with what each agent reads and how far it is tested, is in [CATALOG.md](CATALOG.md).

Ten evaluated agents are the project-management ones: status report, meeting notes, risk register, sprint retrospective, sprint velocity, user stories, release notes, PRD, RICE roadmap and change plan. Three more cover public tenders: reading a tender with word-for-word quotes, checking a company's evidence against it, and reviewing the spend before it is justified. Their evals check that nothing is invented, nothing important is missing and the arithmetic is right. Each tender agent also has an adversarial case, such as a turnover figure that sits in an annex nobody provided. The same steps run as a working product in [bid-desk](https://github.com/ferdinandozcc/bid-desk).

## What the AI doesn't do here

Most of the work in this repo is deciding what the model is not trusted with.

- **It doesn't invent numbers or dates.** The graders fail any output that states a number or date the input doesn't contain.
- **It doesn't reach company systems on its own.** No agent connects to Jira, email or a CRM out of the box; a connector is a deliberate addition.
- **It doesn't act outside its workspace.** Tool arguments come from the model, so they are treated as untrusted: files stay in the workspace and requests to private or metadata addresses are refused.
- **It doesn't approve its own changes.** A pull request that changes an evaluated agent runs its live evals before it can merge, and a person reviews it.
- **It doesn't spend without a limit.** With `AGENT_MAX_COST_USD` set, a run stops before the next model call once it reaches the cap. Both workflows that call the paid model set it, and a test fails if one stops.

The value is in the instructions and the checks, not in the number of agents. Adding one is a prompt, a few tools and, if others depend on it, eval cases; the loop stays the same.

## If you have five minutes

| File | What to look for |
|---|---|
| [`shared/base_agent.py`](shared/base_agent.py) | The loop every agent shares: configuration, retries, prompt caching, tool errors returned to the model, token and cost accounting, traces |
| [`shared/tools.py`](shared/tools.py) | Tool arguments come from the model, so they are treated as untrusted: files stay in the workspace, no requests to private or metadata addresses |
| [`evals/graders.py`](evals/graders.py) | Graders are plain code. An output with a number or date that isn't in the input fails |
| [`evals-on-prompt-change.yml`](.github/workflows/evals-on-prompt-change.yml) | A pull request that changes an evaluated agent runs its live evals before it can merge |
| [`mcp_server/server.py`](mcp_server/server.py) | The evaluated agents exposed over MCP, with token usage returned on every call |

Design decisions are in [`docs/adr/`](docs/adr), including why [graders are tested too](docs/adr/0006-graders-are-tested-too.md), and the security model in [`SECURITY.md`](SECURITY.md).

**How it was built.** With Claude Code as a pair programmer. I decided what the agents are for, designed the shared loop and the test levels, wrote the eval cases and graders, and reviewed every change. The repo's [`CLAUDE.md`](CLAUDE.md), [deny rules and post-edit hook](.claude/settings.json) are the guardrails for that work.

## Run it

```bash
pip install -e ".[dev]"
export ANTHROPIC_API_KEY=...

python -m shared.cli list --tested evaluated
python -m shared.cli run status_report "Draft this week's status report" --usage
python -m shared.cli chat prd_writer
```

Settings are environment variables: `AGENT_MODEL` (default `claude-sonnet-5-5`), `AGENT_MAX_TOKENS`, `AGENT_MAX_ITERATIONS`, `AGENT_TIMEOUT_S`, `AGENT_MAX_RETRIES`, `AGENT_WORKSPACE`, `AGENT_FETCH_ALLOWLIST`, `AGENT_TRACE_DIR`, and `AGENT_PRICE_IN` / `AGENT_PRICE_OUT` (USD per million tokens) to report cost per run, and `AGENT_MAX_COST_USD` to stop a run at a spend cap.

In Claude Code, the repo's [`.mcp.json`](.mcp.json) registers the MCP server, so you can ask for example "use the agents server to draft a risk register from these notes".

## How the agents are tested

| Level | Agents | What it checks | When |
|---|---|---|---|
| Structural | 111 | Loads, has its own prompt, declares valid tools, handles every tool, completes the loop | Every push, no API key |
| Evaluated | 13 | Nothing invented, nothing important missing, arithmetic correct | Reference outputs on every push; live on every PR that touches them; pass^3 on demand |
| Smoke | 111 | Answers a realistic task without hitting the iteration limit | On demand |

```bash
python -m pytest                                  # 516 tests, no API key needed
python -m evals.run                               # graders on the reference outputs
python -m evals.baseline                          # what a copy of the input scores, per agent
python -m evals.run --live --only status_report   # live, one agent
python -m evals.run --live --repeat 3             # every case three times, with pass^3
python tools/header.py                            # rebuilds the animation at the top, needs Pillow
python tools/build_demo.py                        # rebuilds the live demo page; --check runs in CI
```

CI also runs ruff, mypy on the shared code, an 80% coverage floor, and fails if the catalog no longer matches the code.

### The graders are tested too

A grader can be wrong in two ways, and both have happened here.

- **Too strict.** On 10 December the first live run of the tender agents failed correct answers on form. A quote was searched across the whole text instead of its column, "annex III" wasn't accepted for "anexo III", and the arithmetic the spend review needs counted as invented. The live gate failed three times before the graders checked what matters, and the reasons are in the commit history.
- **Too loose.** An answer that only repeats its input invents nothing and drops nothing, so it passes every check that guards against that. `python -m evals.baseline` grades that copy for every case. Overall it passes 42% of checks. The highest is 71%, for sprint retrospective, against a gate of 90%, and a test fails if any agent ever reaches it.

On 12 December the real agents scored **143 of 144 checks (99%)** in a live run with the tightened graders ([run](https://github.com/ferdinandozcc/Agents/actions/runs/48974586500)), against 42% for a copy of the input. The one miss was the roadmap assistant not naming a quick win.

The first pass^3 run, the same day, ran every case three times: 427 of 432 checks (99%), but only **19 of 22 cases met the bar in all three runs (86%)**. One good run had hidden that. The roadmap assistant ranked the backlog wrongly in one run, because its scoring tool expected reach on a 1 to 10 scale and silently filled missing values with defaults. The ranking is now computed in code on the user's own scale, a missing value is returned as an error instead of a guess, and the prompt keeps the tool's order. After the fix, the roadmap case passed all three runs ([run](https://github.com/ferdinandozcc/Agents/actions/runs/48977587790)). The change planner and the spend reviewer each missed one check once.

The first baseline run found two loose checks. A status report with no overall status line passed "overall status not green", and the tender reader counted a requirement as found if it appeared anywhere. Both were tightened.

| Agent | A copy of the input passes | Checks that measure the agent's work |
|---|---|---|
| status_report | 14/21 (67%) | 4 |
| meeting_note_taker | 2/9 (22%) | 7 |
| risk_register_manager | 3/7 (43%) | 4 |
| sprint_retrospective | 5/7 (71%) | 2 |
| sprint_velocity_tracker | 3/5 (60%) | 2 |
| user_story_generator | 4/6 (67%) | 2 |
| release_notes_writer | 4/8 (50%) | 4 |
| prd_writer | 5/11 (45%) | 6 |
| roadmap_assistant | 0/7 (0%) | 7 |
| change_management_planner | 4/9 (44%) | 5 |
| tender_requirements_reader | 3/18 (17%) | 13 |
| bid_compliance_checker | 3/16 (19%) | 9 |
| grant_justification_reviewer | 10/19 (53%) | 8 |

## Architecture

```
 Claude Code / Desktop ──► MCP server ──┐
 command line ──────────────────────────┤
                                        ▼
                    catalog ── 111 agents (prompt + tools)
                                        │ extend
                                        ▼
                    shared/base_agent.py   config · retries · caching · tool errors · usage · traces
                    shared/tools.py        files and web, with untrusted-input checks
                                        │
                                Anthropic Messages API
```

## Adding an agent

In Claude Code, `/new-agent <category> <agent_id> "<what it does>"` scaffolds it from an evaluated example, adds it to the catalog and asks for eval cases if other agents will call it. By hand: create `<category>/<agent_id>/agent.py` extending `BaseAgent`, run `python -m shared.catalog`, then `ruff check . && mypy && pytest`.

MIT licence · [Changelog](CHANGELOG.md)
