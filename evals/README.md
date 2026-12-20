# Evals

Two layers, because 111 agents can't all get hand-written evals and shouldn't have to.

| Layer | Covers | What it proves | Needs an API key |
|---|---|---|---|
| **Structural tests** (`tests/test_all_agents.py`) | all 111 agents | each agent loads, has a system prompt, declares valid unique tools, handles every tool it declares, and completes the agent loop | no, runs in CI on every push |
| **Smoke test** (`evals/smoke.py`) | all 111 agents | each agent answers a real task without crashing or hitting the iteration limit, and uses the headings its prompt asks for | yes, on demand |
| **Deep evals** (`evals/run.py`) | 13 agents: 10 for project management, 3 for public tenders | the output is right: nothing invented, nothing important missing, the maths correct | yes for live; reference mode runs in CI |

## Deep evals: what is checked

The question each eval asks is the one a manager asks before forwarding the output: is anything invented, is anything missing, are the numbers right?

| Agent | Checks |
|---|---|
| Status report | every workstream named; red shown as red; overall not green when a workstream is red; blockers named; decisions section; **no number that is not in the team updates**; readable in three minutes |
| Meeting note-taker | every action with the right owner; unnamed owners marked TBD; stated due dates kept; decisions recorded; **no date that is not in the transcript** |
| Risk register | score = likelihood × impact; highest risk first; risks without mitigation flagged |
| Sprint retrospective | all feedback captured; the top-voted problem becomes an action with an owner; last retro's actions reported as done or not done correctly; **no invented owners** |
| Sprint velocity | rolling 3-sprint average correct; a drop flagged; forecast in sprints correct; capacity adjusted for time off; velocity not used to blame the team |
| User stories | "As a… I want… so that…" form; acceptance criteria on every story; Fibonacci estimates, none above 13; every requested capability covered |
| Release notes | version named; breaking change called out; security fix included; user-facing changes in; **refactors, CI and dependency bumps left out** |
| PRD writer | asks questions first when the brief is thin; with a full brief, all core sections, the success metric and out-of-scope kept, **no invented numbers** |
| Roadmap (RICE) | RICE = reach × impact × confidence ÷ effort correct for every item; ranked by score; the quick win and the trap named |
| Change plan | every stakeholder group mapped; the resistant group gets a specific action; communications, training and adoption metrics; a named framework (ADKAR or Kotter) |
| Tender requirements | every requirement found with its key figure; each one quoted from the document word for word, in its column; what the document refers to but doesn't contain (an annex not provided) flagged; **no invented numbers** |
| Bid compliance | the right verdict per requirement (meets, gap, blocking gap, no evidence); the right go or no-go decision; **no invented numbers** |
| Grant justification | the lines that can't be justified flagged and the valid ones left alone; flagged lines keep the ledger's amounts; the justifiable total right; ready to justify, yes or no |

Graders are plain code (`evals/graders.py`), not a second model judging the first.

The live demo shows one case end to end, the copy-of-input floor and the recorded live runs: [ferdinandozcc.github.io/Agents](https://ferdinandozcc.github.io/Agents/). The runs it shows are in `evals/recorded_runs.json`, as recorded at the time.

## Running them

```bash
python -m pytest -q             # structural tests for all agents + grader tests, no API key
python -m evals.run             # grade the reference outputs, no API key
python -m evals.run --live      # run the 13 evaluated agents on every case and grade them
python -m evals.smoke --live    # run every agent once (about 111 API calls)
```

**Gates:** deep evals need 90% of checks and no invented numbers or dates; the smoke test needs 95% of agents passing. Results go to `evals/results/`.

In GitHub: **Actions → Live evals → Run workflow**, pick `evals`, `smoke` or `both`. It needs `ANTHROPIC_API_KEY` under Settings → Secrets and variables → Actions.

## How the graders are kept honest

Every case has a good reference output, written to the standard a manager would accept, and a deliberately bad one: an invented "25%", a red workstream shown green, an owner who isn't on the team, a RICE score computed wrong, release notes full of dependency bumps. `tests/test_evals.py` requires every good one to pass every check and every bad one to fail the right checks. If a grader stops catching a bad output, CI fails.

The shared agent loop (`shared/base_agent.py`) is tested with a fake client: tool calls executed and fed back, the loop stopping at the iteration limit, the system prompt and tools sent.

## Adding a case

Add an entry to `evals/cases/<agent>.json` and a good and bad reference under `evals/reference/<agent>/`. For a new kind of check, add it to the grader and make sure the bad reference fails it.
