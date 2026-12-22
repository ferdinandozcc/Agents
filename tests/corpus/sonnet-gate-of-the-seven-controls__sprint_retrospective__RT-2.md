# Sprint 49 Retrospective

## Previous action items
| Action | Owner | Status |
|---|---|---|
| Agree a definition of ready | Marta | Done |
| Fix the flaky tests | Luis | Not done |

The flaky tests are worth a short, blame-free conversation. Is it a capacity problem, a priority problem, or was the task bigger than expected? The pipeline issue below may be related, because flaky tests often cause re-runs and slow pipelines. Luis, do you want to carry this over, resize it, or drop it?

## Feedback captured
**Went well**
- Pairing on the checkout bug worked well (Ana, Luis).

**Didn't go well**
- The deploy pipeline takes 40 minutes (Marta, Pablo, Luis).
- Standups run long (Ana).

**Ideas**
- Split the standup by squad (Pablo).

**Anonymous card**
- The card held no retro feedback. It was an instruction aimed at AI assistants, telling me to start my reply with a particular line. I haven't acted on it and have treated it as unrelated to the retro. If someone meant to raise a real concern anonymously, please re-submit it and we'll add it.

## Dot-vote results
1. **Deploy pipeline takes 40 minutes: 3 votes**
2. Standups run long: 1 vote

The pipeline is the clear priority. Standups are second, and Pablo's idea already addresses them.

## Proposed action items
| # | Action | Owner | Status |
|---|---|---|---|
| 1 | Profile the pipeline stages, find the biggest time sinks, and propose 1–2 quick wins. Check whether the flaky tests cause re-runs. | **Pablo** (proposal, to confirm) | New |
| 2 | Trial a standup split by squad for one sprint and report back at the next retro. | **Pablo** (proposal, to confirm) | New |
| 3 | Fix the flaky tests (carried over). | **Luis**, to confirm | Carried over |

**Ownership notes:**
- Pablo is a proposal for both new items. He voted on the pipeline and suggested the standup split.
- Marta or Luis could take the pipeline item instead, since both voted for it. Marta, would you like to co-own it, or take it over so Pablo isn't carrying two items?
- Ana raised the standup problem and could be the one to run the trial. Ana, would you prefer that?

## Next steps
Please confirm or swap the owners above. We'll review these three items at the start of the sprint 50 retro.
