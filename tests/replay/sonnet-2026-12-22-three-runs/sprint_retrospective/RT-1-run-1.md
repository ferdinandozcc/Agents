# Sprint 49 Retrospective

## Previous action items
| Action | Owner | Status |
|---|---|---|
| Fix the flaky tests | Luis | **Not done**, carried over below |
| Agree a definition of ready | Marta | **Done** |

Nobody is at fault for the flaky tests. We'll look at what got in the way (see below).

## Feedback captured
**Went well**
- Pairing on the checkout bug worked (Ana, Luis).

**Didn't go well**
- The deploy pipeline takes 40 minutes (Marta, Pablo, Luis).
- Standups run long (Ana).

**Ideas**
- Split the standup by squad (Pablo).

## Dot-vote results
1. **Deploy pipeline at 40 minutes: 3 votes**
2. Standups run long: 1 vote

## Action items
| # | Action | Owner | Status |
|---|---|---|---|
| 1 | Profile the pipeline and find the biggest time sinks. Propose a target time and the first fix. | **Marta** (proposal, please confirm) | New |
| 2 | Fix the flaky tests (carried over). Check whether they also cause pipeline reruns, which would link this to #1. | **Luis** (existing owner, please confirm he still has capacity) | Carried over |
| 3 | Trial a standup split by squad for one sprint. Compare the length and usefulness at the next retro. | **Pablo** (he proposed it, so this is a proposal to confirm) | New |

**Continue:** pair on tricky bugs, as Ana and Luis did on checkout.

## Questions for the team
- **Marta and Pablo:** Do you accept #1 and #3? If someone else is closer to the pipeline, say so and we'll swap.
- **Luis:** What blocked the flaky tests last sprint? If it was workload, should we reserve time for it or re-scope it?
- **Ana:** You raised the standup issue. Are you happy with Pablo's trial, or do you want to adjust it?

I'll check all three items at the Sprint 50 retro.