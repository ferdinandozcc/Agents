# Changelog

## 2026-12-12

- **First pass^3 run:** 19 of 22 cases met the bar in all three runs (86%), against 99% of checks overall. The roadmap assistant ranked the backlog wrongly in one run.
- **Roadmap ranking in code.** The scoring tool takes values on the user's own scale, returns missing values as an error instead of filling defaults, and ranks in code; the prompt keeps the tool's order.
- The manual live-evals workflow can run only some agents (`only`).
- **Graders are tested against a copy of the input.** `python -m evals.baseline` shows what an answer that only repeats its input scores: 42% of checks overall, and never the 90% gate. A test keeps it that way, and requires every agent to have at least two checks the copy fails.
- Two loose checks found by the baseline and tightened: the status report now needs an overall status line, and the tender reader must list each requirement, not only mention it. With them, a copy of the input went from 50% to 42% of checks.
- **A planted number must be caught.** A mutation test adds an invented number to every good reference that has a number check, and the grader must fail it.
- **pass^k for live evals.** `python -m evals.run --live --repeat 3` runs each case three times and reports the share of cases that met the bar in every run. The manual workflow uses 3 by default and now covers the 13 evaluated agents.
- **Spend cap per run.** `AGENT_MAX_COST_USD` stops the loop before the next model call once a run reaches the cap. A cap without prices is refused, because it can't be measured. The live workflow sets Sonnet 5.5 list prices, with their source.
- ADR 6: graders are tested too, in both directions.

## 2026-12-10

- Three evaluated agents for public tenders in `operations/`: `tender_requirements_reader`, `bid_compliance_checker` and `grant_justification_reviewer`. Each has three eval cases, one of them adversarial, plus graders and reference outputs. The library is now 111 agents, 13 of them evaluated.

## 2.0.0 (2026-12-08)

**Security**
- Browser interfaces no longer persist API keys in `localStorage`; keys live in memory for the tab only, and old stored keys are removed on load.
- File tools are confined to a workspace; URL fetching refuses private, loopback and metadata addresses and re-checks redirects.

**Agent loop**
- Model, token limit, iterations, timeout and retries are configured by environment, not hardcoded.
- Prompt caching on system prompt and tools.
- A tool that raises is returned to the model as an error result.
- Token accounting per run, with cost when rates are configured; optional JSONL traces.
- `max_tokens` stops are flagged instead of silently truncated.

**Library**
- `catalog.json` records every agent with its tools and test level; CI fails if it is stale.
- `python -m shared.cli` to list, show, run and chat with any agent.
- MCP server exposing the evaluated agents to Claude Code, Claude Desktop or any MCP client.
- Fixed doubled class names (`...AgentAgent`) in 91 agents and removed a dead `search_web` branch from 79.
- `CATALOG.md`, generated from the code: what each agent does, what it reads, and how far it is tested. Descriptions no longer claim integrations the agents do not have.

**Quality gates**
- Live evals run automatically on pull requests that change an evaluated agent or the shared loop.
- Ruff, mypy, coverage floor (80%), Dependabot, CODEOWNERS, PR template.
- Claude Code project setup: `CLAUDE.md`, deny rules, post-edit verification hook, `/new-agent` command, eval-reviewer subagent.
- Architecture decision records in `docs/adr/`.

## 1.x (2026-04-13 to 2026-11-29)
- 108 agents across seven areas on one shared loop; structural tests for all; deep evals for 10 project-management agents; browser interfaces.
