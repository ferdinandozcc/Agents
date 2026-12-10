# Changelog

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
