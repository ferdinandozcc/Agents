# 6. Graders are tested too, in both directions

**Status:** accepted · **Date:** 2026-12-12

## Context
A grader can be wrong in two ways. On 10 December the first live run of the tender agents failed correct answers on form: a quote searched across the whole text instead of the Quote column, "annex III" not accepted for "anexo III", and arithmetic the spend review needs counted as invented. That is a grader too strict. The opposite is quieter: a grader that an answer passes without doing the work. Repeating the input invents nothing and drops nothing, so it passes every check that guards against inventing or dropping.

## Decision
- **A copy of the input is the baseline.** `python -m evals.baseline` grades, for every case, an answer that only repeats what the agent receives. A test fails if that copy reaches the 90% gate for any agent, or if an agent has fewer than two checks the copy fails. The baseline uses only the agent's inputs, never the expected answer.
- **Checks a copy passes are the floor.** They stay, because they catch real failures, but the report separates them from the checks that measure the agent's work.
- **A planted number must be caught.** Every grader with a number check fails a good reference once an invented number is added to it.
- **One good run is not reliability.** Live evals run each case several times (`--repeat 3` by default in the manual workflow) and report pass^k, the share of cases that met the bar in every run.

## Consequences
- The first baseline run found two loose checks: a status report with no overall status line passed "overall status not green", and the tender reader counted a requirement as found if it appeared anywhere, including in a copy of the tender. Both now require the agent's own structure.
- A live run that writes prose instead of the requested table will now fail the tender reader. That is the intended behaviour.
- Live runs with `--repeat 3` cost three times as much. A spend cap per run (`AGENT_MAX_COST_USD`) stops the loop before the next model call.
