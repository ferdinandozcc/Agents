# 2. Test depth matches how an agent is used

**Status:** accepted · **Date:** 2026-11-29

## Context
Hand-written evals for 108 agents would cost weeks and most of them would never be run. But an agent whose output feeds another system unread must be proven right, not just runnable.

## Decision
Three levels, recorded per agent in `catalog.json`:

| Level | Applies to | Proves | Runs |
|---|---|---|---|
| Structural | all 108 | loads, own prompt, valid unique tools, every tool handled, loop completes | every push, no API key |
| Smoke | all 108 | answers a real task, no iteration-limit hit, uses its required headings | on demand |
| Evaluated | 10 project-management agents | nothing invented, nothing important missing, maths right | reference outputs every push; live on every PR that touches them |

Only evaluated agents are exposed through the MCP server by default.

## Consequences
- "Tested on every change" is true for all 108 at the structural level and for the 10 at the correctness level.
- Promoting an agent to evaluated is a checklist (`/new-agent`, step 4), not a judgement call.
