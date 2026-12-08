#!/usr/bin/env bash
# Runs after every file edit Claude makes. Verification is automatic, not something to remember.
# Exit code 2 sends the output back to Claude as feedback, so it fixes the problem before moving on.
set -uo pipefail
cd "$(git rev-parse --show-toplevel)"
out=$( { ruff check --quiet . && python -m pytest -q -x tests/test_base_agent.py tests/test_tool_sandbox.py \
         && python -m shared.catalog --check; } 2>&1 )
if [ $? -ne 0 ]; then
  echo "$out" | tail -30 >&2
  exit 2
fi
