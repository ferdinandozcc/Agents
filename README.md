# Agents

111 written procedures for product, delivery and operations work, each one a task an AI can run on one shared and tested loop. They are called agents here, but they are not 111 bots acting on their own: each is a short set of instructions and a few tools, and the loop, the tests and the guardrails are shared. Thirteen of them are evaluated for correctness on every change and can be called from any MCP client.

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

The value is in the instructions and the checks, not in the number of agents. Adding one is a prompt, a few tools and, if others depend on it, eval cases; the loop stays the same.

## If you have five minutes

| File | What to look for |
|---|---|
| [`shared/base_agent.py`](shared/base_agent.py) | The loop every agent shares: configuration, retries, prompt caching, tool errors returned to the model, token and cost accounting, traces |
| [`shared/tools.py`](shared/tools.py) | Tool arguments come from the model, so they are treated as untrusted: files stay in the workspace, no requests to private or metadata addresses |
| [`evals/graders.py`](evals/graders.py) | Graders are plain code. An output with a number or date that isn't in the input fails |
| [`evals-on-prompt-change.yml`](.github/workflows/evals-on-prompt-change.yml) | A pull request that changes an evaluated agent runs its live evals before it can merge |
| [`mcp_server/server.py`](mcp_server/server.py) | The evaluated agents exposed over MCP, with token usage returned on every call |

Design decisions are in [`docs/adr/`](docs/adr), and the security model in [`SECURITY.md`](SECURITY.md).

**How it was built.** With Claude Code as a pair programmer. I decided what the agents are for, designed the shared loop and the test levels, wrote the eval cases and graders, and reviewed every change. The repo's [`CLAUDE.md`](CLAUDE.md), [deny rules and post-edit hook](.claude/settings.json) are the guardrails for that work.

## Run it

```bash
pip install -e ".[dev]"
export ANTHROPIC_API_KEY=...

python -m shared.cli list --tested evaluated
python -m shared.cli run status_report "Draft this week's status report" --usage
python -m shared.cli chat prd_writer
```

Settings are environment variables: `AGENT_MODEL` (default `claude-sonnet-5-5`), `AGENT_MAX_TOKENS`, `AGENT_MAX_ITERATIONS`, `AGENT_TIMEOUT_S`, `AGENT_MAX_RETRIES`, `AGENT_WORKSPACE`, `AGENT_FETCH_ALLOWLIST`, `AGENT_TRACE_DIR`, and `AGENT_PRICE_IN` / `AGENT_PRICE_OUT` (USD per million tokens) to report cost per run.

In Claude Code, the repo's [`.mcp.json`](.mcp.json) registers the MCP server, so you can ask for example "use the agents server to draft a risk register from these notes".

## How the agents are tested

| Level | Agents | What it checks | When |
|---|---|---|---|
| Structural | 111 | Loads, has its own prompt, declares valid tools, handles every tool, completes the loop | Every push, no API key |
| Evaluated | 13 | Nothing invented, nothing important missing, arithmetic correct | Reference outputs on every push; live on every PR that touches them |
| Smoke | 111 | Answers a realistic task without hitting the iteration limit | On demand |

```bash
python -m pytest                                  # 482 tests, no API key needed
python -m evals.run                               # graders on the reference outputs
python -m evals.run --live --only status_report   # live, one agent
```

CI also runs ruff, mypy on the shared code, an 80% coverage floor, and fails if the catalog no longer matches the code.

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
