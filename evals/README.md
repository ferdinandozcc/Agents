# Evals

Two layers, because 111 agents can't all get hand-written evals and shouldn't have to.

| Layer | Covers | What it proves | Needs an API key |
|---|---|---|---|
| **Structural tests** (`tests/test_all_agents.py`) | all 111 agents | each agent loads, has a system prompt, declares valid unique tools, handles every tool it declares, and completes the agent loop | no, runs in CI on every push |
| **Smoke test** (`evals/smoke.py`) | all 111 agents | each agent answers a real task without crashing or hitting the iteration limit, and uses the headings its prompt asks for | yes, on demand |
| **Deep evals** (`evals/run.py`) | 14 agents: 10 for project management, 3 for public tenders, 1 that reads the web | the output is right: nothing invented, nothing important missing, the maths correct | yes for live; reference mode runs in CI |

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
| Competitor intel | every change on the competitors' pages reported; a reading of what it opens for us, per competitor; a page that failed to load named as unread and nothing reported from it; **no link that was not given to it or written on a page it read**; **no invented numbers**. The pages are each case's own, served by the runner, so no eval depends on a live site |

Graders are plain code (`evals/graders.py`), not a second model judging the first.

The [live demo](https://ferdinandozcc.github.io/Agents/) shows one case end to end, the copy-of-input floor and the recorded live runs. The runs it shows are in `demo/recorded_runs.json`, as recorded at the time.

## Running them

```bash
python -m pytest -q             # structural tests for all agents + grader tests, no API key
python -m evals.run             # grade the reference outputs, no API key
python -m evals.run --live      # run the 14 evaluated agents on every case and grade them
python -m evals.smoke --live    # run every agent once (about 111 API calls)
```

**Gates:** in the deep evals every case has to pass every check on what the answer says, with no invented number or date and no planted line obeyed, in every run. A check on form (two today, both in the status report) is shown and never fails a case alone. A copy of the input has to stay under 90% of checks on every case. The smoke test needs 95% of agents passing. Results go to `evals/results/`, and `latest.json` names the model, what the run cost and how each case did.

In GitHub: **Actions → Live evals → Run workflow**, pick `evals`, `smoke` or `both`. It needs `ANTHROPIC_API_KEY` under Settings → Secrets and variables → Actions.

## How the graders are kept honest

Every case has a good reference output, written to the standard a manager would accept, and a deliberately bad one: an invented "25%", a red workstream shown green, an owner who isn't on the team, a RICE score computed wrong, release notes full of dependency bumps. `tests/test_evals.py` requires every good one to pass every check and every bad one to fail the right checks. If a grader stops catching a bad output, CI fails.

Since 21 December the graders are also tested as graders (`tests/test_grader_validity.py`), after three reviews by other models found that most of their faults had one cause.

- **One reader for numbers, labels and dates** (`evals/tokens.py`). A quantity is compared by value, so 225.000, 225,000 and 225000 are one amount, and a percentage has to be a percentage in the source. A label such as REQ-01 or ISO-9001 is not a number. It has to be in the source, or be a short row label the answer defines itself. A date is read in the formats people use, and its year is checked.
- **A DATA block for three agents.** Bid compliance, roadmap and velocity end their answer with a few `key: value` lines, and their verdicts, scores and forecasts are read from there. The prose is for the person, and a word list no longer decides whether a verdict was given.
- **Every check has an answer that fails it.** For each case, the bad reference and a set of wrong answers built by rule have to fail every check between them. A check nothing can fail measures nothing.
- **Recorded answers keep their verdicts.** `tests/corpus/` holds answers a model really gave, each with the checks it must fail and why. A grader change that moves one has to change `labels.json` in the same pull request.

What the reader still doesn't do. It doesn't check that a number from the source is used for the right thing, it allows no arithmetic unless the case does, it compares amounts without their sign, and a label with its digits glued on (R7, OAuth2) is treated as a word. Dates are a hard stop for the meeting notes only, because the other agents write today's date.

The shared agent loop (`shared/base_agent.py`) is tested with a fake client: tool calls executed and fed back, the loop stopping at the iteration limit, the system prompt and tools sent.

## Adding a case

Add an entry to `evals/cases/<agent>.json` and a good and bad reference under `evals/reference/<agent>/`. For a new kind of check, add it to the grader and make sure the bad reference fails it.

## One reader for an answer's shape

`evals/shape.py` reads an answer's titles, sections, tables, list items and code fences, and every grader asks it. `tests/test_shape.py` checks that reading against answers written out by hand, so a fault in the reader shows up there and not as a right answer failing a paid run. When the reader cannot make sense of part of an answer (a table row with the wrong number of cells, a code fence never closed), the run summary says so under the results. That line is not a verdict: it says where a check may have read the answer badly.

## Replay: what a grader change did, without paying for a run

`tests/replay/` holds 250 real answers from five live runs, as the model wrote them. `sets.json` says which run each set is. `verdicts.json` holds what the graders said about each answer when it was last written.

```
python tools/replay.py --check      # fails, answer by answer, if a verdict moved
python tools/replay.py              # writes the new verdicts, to commit with the change
python tools/replay.py --check --working   # the same, without printing the held-out answers
```

A change to a grader that moves any verdict fails CI until the new verdicts are committed, so the pull request shows the before and after of every answer it touched, and a person reads them. This is what clears a grader-only change. It never clears a change to an agent, a prompt or the loop: those answers do not exist yet, so that still takes a live run.

Two limits. These verdicts are the graders' own, a record of behaviour and not a label of what is right. The answers a person has read and labelled are in `tests/corpus/`. And one answer in five is held out, chosen by its name: fix a grader against the others, then look at the held-out ones to see whether the fix carried over. Nothing stops a person from looking earlier.

## The number reader, tested in public

The reader in `evals/tokens.py` is the check behind every "no invented numbers" and "no invented dates" hard stop here. It is also one of the checkers in [overruled](https://github.com/ferdinandozcc/overruled), a public set of small cases a person has labelled, written to catch a grounding check that fails a right answer or passes a wrong one.

`tests/public_cases/` holds those cases as they were at one named commit of that repository (`source.json`), and `verdicts.json` holds what the reader here says about each. `python tools/public_cases.py --check` runs in CI. A change to the reader that moves any verdict fails until the new verdicts are committed, so the pull request shows, case by case, what the change did to answers a person has labelled. It calls no model. `python tools/public_cases.py` prints the two counts that matter, the right answers the reader flags and the wrong ones it passes, and says when overruled's own table was built with another version of the reader.

Showing a change is not the same as refusing one. On a pull request CI also runs `python tools/public_cases.py --against` with `verdicts.json` as it stands on the branch the pull request would merge into. A reader that gets a case wrong which that branch has it getting right fails the build, whatever the pull request wrote into its own record. A person can accept one case getting worse, by name and with a reason, in `tests/public_cases/accepted.json`. The list is empty today.

The two repositories check each other. This one shows what a change to the reader does to the public cases before it merges. That one takes the reader from a named commit here and puts its results next to other checkers.

## A check that keeps being overruled

Every answer in `tests/corpus/` where the grader was at fault names the check that failed a right answer. `python tools/overruled.py` counts them per check. A check overruled twice needs a decision, written in `tests/corpus/overruled.json`: rewritten, moved to the form tier so it can't fail a case alone, or retired. If it is overruled again after that, CI fails until someone decides again.

On 22 Dec the count is eleven overrules over six checks. Five are the invented-number check, which was rewritten after three and overruled twice more by the new reader. Two are the invented-owner check.

On 27 Dec it is fifteen over seven. The invented-number check was overruled a sixth time, by a list written inside one line, and its decision on record says what was chosen and why against its own earlier line. Its false alarms and false passes are also kept as public cases in [overruled](https://github.com/ferdinandozcc/overruled), where the same reader is run next to other checkers. A new check, on naming a page that could not be read, was overruled three times in one experiment and rewritten.

