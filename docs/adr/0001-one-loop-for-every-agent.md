# 1. One loop for every agent

**Status:** accepted · **Date:** 2026-04-13, revised 2026-12-08

## Context
108 agents across seven areas. If each agent owned its own call loop, a fix to retries, caching or error handling would mean 108 edits, and they would drift.

## Decision
Every agent extends `shared/base_agent.py` and only declares three things: a system prompt, its tools, and a `handle_tool_call` function. The loop, configuration, retries, prompt caching, tool error handling, token accounting and tracing live in the base class.

## Consequences
- A change to the loop is one change, tested once with a fake client (`tests/test_base_agent.py`) and then exercised by the structural test of every agent.
- Agents can't customise the loop. So far none has needed to; if one does, the base class gets a hook rather than a fork.
- Adding an agent is writing a prompt and tools, which is why 108 exist. The number is a by-product of the design, not a goal; see ADR 2 for how much each one is trusted.
