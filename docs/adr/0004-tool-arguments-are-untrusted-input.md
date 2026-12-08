# 4. Tool arguments are untrusted input

**Status:** accepted · **Date:** 2026-12-08

## Context
The model chooses every tool argument, and its context can contain text from fetched pages or user documents. A prompt injection can therefore turn `write_file` or `fetch_url` into a way to overwrite files or reach internal services.

## Decision
- File tools resolve paths inside one workspace (`AGENT_WORKSPACE`) and refuse anything that resolves outside it, including through symlinks.
- `fetch_url` accepts only http(s), refuses loopback, private, link-local and reserved addresses (which covers cloud metadata endpoints), re-validates every redirect hop, and caps time and size. An allowlist can narrow it further.
- Refusals are returned to the model as text, so it can recover, and every case has a test.

## Consequences
- Agents can't write outside their workspace even when asked to; that is intended.
- DNS rebinding between the check and the request is not covered; for an internet-facing deployment, run agents behind an egress proxy.
