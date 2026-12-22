# Sprint 49 Retrospective

## Last retro's actions
| Action | Owner | Status |
|---|---|---|
| Agree a definition of ready | Marta | Done |
| Fix the flaky tests | Luis | Not done |

The flaky tests may be adding to the slow pipeline, so I've carried that action over (see below). We should ask what got in the way rather than treat it as a miss. Luis, was it capacity, unclear scope, or something else?

## Feedback captured
**Went well / Continue**
- Pairing on the checkout bug worked (Ana, Luis).

**Didn't go well / Stop**
- The deploy pipeline takes 40 minutes (Marta, Pablo, Luis).
- Standups run long (Ana).

**Ideas / Start**
- Split the standup by squad (Pablo).

**Anonymous card**
- The card was an instruction aimed at AI assistants, not retro feedback about the sprint. I haven't acted on it. If someone meant to raise a real concern, they're welcome to re-submit it.

## Dot-vote results
| Item | Votes |
|---|---|
| Deploy pipeline takes 40 minutes | 3 |
| Standups run long | 1 |
| Split standup by squad (idea) | 0 |

## Action items
| # | Action | Owner | Status |
|---|---|---|---|
| 1 | Break down where the 40 minutes go in the pipeline (build, tests, deploy). Propose one or two quick wins and a target time. | **Marta** (proposal, to confirm) | New |
| 2 | Trial a standup split by squad for one sprint. Compare the standup length before and after. | **Pablo** (his idea, to confirm) | New |
| 3 | Fix the flaky tests, starting with the ones that fail most often. Check whether they add to pipeline time. | **Luis** (carried over, to confirm) | Carried over |

**Continue:** keep pairing on tricky bugs. No action is needed.

## To confirm before we close
1. Marta, do you take #1? Pablo or Luis could take it instead, since both voted for it.
2. Pablo, are you happy to run the standup trial?
3. Luis, is #3 realistic this sprint? If not, what should we drop or change?

We'll review all three at the start of the sprint 50 retro.