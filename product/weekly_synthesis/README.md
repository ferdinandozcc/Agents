# Weekly synthesis

Turns one week of figures into one status report per audience, all telling the same numbers. It is plain code, not an
agent. The order never changes, so no model decides it.

```bash
export AGENT_WORKSPACE=./work            # weekly.csv is in here
python product/weekly_synthesis/pipeline.py weekly.csv
python product/weekly_synthesis/pipeline.py weekly.csv --deliver
```

One person usually turns the week's data into what each market lead reads, and the versions drift. A figure is rounded
in one, another market's number slips into the next. Here the numbers are computed once and every version is checked
against them.

The file has four columns, `week,market,metric,value`, with at least two weeks. `example/weekly.csv` is three
fictional markets (Alder, Birch, Cedar) and two weeks.

| Step | Who | What code checks after it |
|---|---|---|
| Compute the facts | code | This week, last week, the change and its percentage, for each market and for the group, each with an id (`F-BIR-REFUNDS`). A rate is never added across markets. A file with a missing week, a repeated line, a value that is not a number or a name that is not a short plain word stops the chain before any model is called |
| Hand over the facts | code | A market lead's writer gets that market's facts and the group's, never another market's. The group's writer gets all of them |
| Write a version for each audience | `status_report` | Every figure on a line is one of the facts cited on that line, exactly as computed. A version can't cite a fact it was not given, name another market, or state a figure with no fact beside it. The facts it lists in its closing DATA block are the ones it cites |
| Keep all or nothing | code | If one version is refused, no version is written. The refused answer is kept in `weekly/rejected-<audience>.md` with the reason |
| Make the readers' copies | code | `weekly/<audience>.md` is the version without the fact ids and the DATA block. The writer's whole answer is kept in `weekly/as-written-<audience>.md` |
| Show what each version used | code | `weekly/trace.md` lists the facts each version cites and, for each audience, the biggest change it was given and did not mention |
| Deliver | a person | With `--deliver` each version is held. It is copied to `AGENT_DELIVERY_DIR` after a person approves that exact file |

One spend cap (`AGENT_MAX_COST_USD`) covers every version.

## What is proven and what is not

Proven, with a scripted model in `tests/test_weekly_synthesis.py`: the arithmetic, what each audience is handed, each
refusal above, the spend cap, and that only the readers' copies can be held for delivery. Each check was broken on
purpose and a test caught it, sixteen of sixteen.

Not proven: this chain has never run on a real model. The status report writer was built to quote figures from
written updates, and whether it puts a fact id on every line that has a figure is unknown until a person starts the
"Chain, live" workflow with the chain set to `weekly`. A first run that stops is a likely result, and why it stops is
what the run is for.

Not checked at all: the words. A version can call a 0.4% fall a collapse and pass. Code checks the figures, a person
reads the tone before approving.

The check on figures is strict on purpose. "Up 12%" is refused when the fact says 12.2%, because two versions that
round differently are the drift this chain exists to stop.

The markets and their figures are fictional.
