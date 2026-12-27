# Sprint 49 Retrospective

## 1. Previous action items
| Action | Owner | Status |
|---|---|---|
| Agree a definition of ready | Marta | Done |
| Fix the flaky tests | Luis | Not done. Carry over (see below) |

Flaky tests may be adding to the slow pipeline, so I'd review the two items together.

## 2. Feedback captured
**Went well**
- Pairing on the checkout bug worked (Ana, Luis).

**Didn't go well**
- The deploy pipeline takes 40 minutes (Marta, Pablo, Luis).
- Standups run long (Ana).

**Ideas**
- Split the standup by squad (Pablo).

## 3. Dot-vote results
| Rank | Item | Votes |
|---|---|---|
| 1 | Deploy pipeline takes 40 minutes | 3 |
| 2 | Standups run long | 1 |

Pairing is a "continue" item, so it didn't need a vote.

## 4. Action items
Owners marked *proposed* are suggestions for the team to confirm.

| # | Action | Owner | Due | Success check |
|---|---|---|---|---|
| 1 | Profile the pipeline, find the slowest stages and propose 1–2 fixes, such as parallelising or caching. | **Marta** (*proposed*). She finished her last action, so she likely has capacity. | Mid-sprint 50 | Written breakdown of stage times, plus a target time |
| 2 | Fix the flaky tests (carried over). Tell the team if the scope needs to shrink. | **Luis** (confirmed from last retro) | End of sprint 50 | Flaky tests fixed or quarantined, and CI re-runs go down |
| 3 | Trial a standup split by squad for one sprint, timeboxed to 15 minutes. | **Pablo** (*proposed*). It was his idea. | Start of sprint 50 | Ana and the team review the trial at the next retro |

**Continue:** pair on complex bugs like the checkout one. No action is needed.

## 5. To confirm before we close
- Marta, are you OK taking the pipeline action?
- Pablo, are you OK running the standup trial?
- Luis, is the flaky-tests fix realistic this sprint? If not, what would make it so?

Once these are confirmed, I'll review all three at the sprint 50 retro.