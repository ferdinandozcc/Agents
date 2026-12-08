# 5. Expose the library over MCP

**Status:** accepted · **Date:** 2026-12-08

## Context
The agents were only reachable from Python or the CLI. Teams increasingly work inside an AI client (Claude Code, Claude Desktop) and should be able to delegate a task to a tested agent from there, or from another agent.

## Decision
`mcp_server/server.py` (official MCP Python SDK) exposes two tools, `list_agents` and `run_agent`, and the catalog as a resource. By default only evaluated agents are exposed (ADR 2). `run_agent` returns the answer with its token usage so the caller sees the cost of each delegation.

## Consequences
- One generic tool instead of 108 keeps the client's tool list short and the server small.
- The server is tested over a real stdio connection, not only in-process.
