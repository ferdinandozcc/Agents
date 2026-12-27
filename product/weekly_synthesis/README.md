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
| Write a version for each audience | `status_report` | The writer returns lines with fields: a sentence for the reader, and the ids of the facts it rests on. Every figure in a line is in the facts that line names, exactly as computed, and a line that names no fact states no figure. A version can't use a fact it was not given or name another market. In the group's version a line is about one market, named in it, or about the group |
| Keep all or nothing | code | If one version is refused, no version is written. The refused answer is kept in `weekly/rejected-<audience>.md` with the reason |
| Keep to the figures | code | A line that tells the reader something is "TBC" or not provided is refused: that is for the editor. So is a line that rates the week green, amber or red, because no rating was computed |
| Lay out the readers' files | code | `weekly/<audience>.md` is put together by code from the sentences alone, so no fact id is ever in it to be taken out. Each file is read back from disk and refused if it is empty, lacks a sentence or names an id. The writer's whole answer is kept in `weekly/as-written-<audience>.md` |
| Show what each version used | code | `weekly/trace.md` lists the facts each version uses, the biggest change each audience was given and did not mention (the group's facts count for a market lead too), and what each writer told the editor |
| Deliver | a person | With `--deliver` each version is held. It is copied to `AGENT_DELIVERY_DIR` after a person approves that exact file |

One spend cap (`AGENT_MAX_COST_USD`) covers every version.

## What is proven and what is not

Proven, with a scripted model in `tests/test_weekly_synthesis.py`: the arithmetic, what each audience is handed, each
refusal above, the spend cap, that only the readers' files can be held for delivery, and that a fact id in any of nine
dresses never reaches a file. Each check was broken on purpose and a test caught it.

On a real model, two runs so far (26 Dec 2026, runs 51863273478 and 51864735603, 0.06 USD each). Both finished, and
in both every figure in every file was right and no fact id reached a reader. A person then read the eight files and
found what no check looked for:

- Six of the eight told the reader that "blockers, decisions, risks and milestones are TBC". The writer's usual
  report has those sections, the facts had nothing for them, and it said so in a line for readers.
- Four gave a status colour. Nobody computed one. The first run rated one market amber and the second left that
  market's status open, from the same figures.

Both are refused now, and the writer is told the report covers the figures and nothing else. Seven of the eight real
answers are refused today, and all seven pass once those lines are taken out. No run has been made since.
"Done" means the coded checks passed. It has not yet meant a file fit to send.

Still possible: a figure said about the wrong metric of the same market. "Refunds were 1240" passes if the line names
the orders fact. Code knows which facts a line rests on, not which word each figure belongs to.

Not checked at all: the words. A version can call a 0.4% fall a collapse and pass. Code checks the figures, a person
reads the tone before approving.

The check on figures is strict on purpose. "Up 12%" is refused when the fact says 12.2%, because two versions that
round differently are the drift this chain exists to stop.

The markets and their figures are fictional.
