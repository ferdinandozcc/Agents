# Sprint 49 Retrospective

## 1. Previous action items
| Action | Owner | Status |
|---|---|---|
| Agree a definition of ready | Marta | ✅ Done |
| Fix the flaky tests | Luis | ❌ Not done |

The flaky tests may be adding to the slow pipeline, for example through reruns. I suggest carrying this item over and linking it to the pipeline work below. Luis, does it still have the right scope and priority, or does it need to be smaller or handed over?

## 2. Feedback captured
**Went well**
- Pairing on the checkout bug worked (Ana, Luis).

**Didn't go well**
- The deploy pipeline takes 40 minutes (Marta, Pablo, Luis).
- Standups run long (Ana).

**Ideas**
- Split the standup by squad (Pablo).

## 3. Dot-vote results
| Rank | Topic | Votes |
|---|---|---|
| 1 | Deploy pipeline takes 40 minutes | 3 |
| 2 | Standups run long | 1 |

The pipeline is the clear priority. Pairing is a "Continue" item and needs no action.

## 4. Action items
Owners marked *proposed* are suggestions for the team to confirm.

| # | Action | Owner | Due |
|---|---|---|---|
| 1 | Profile the pipeline, find the top 2–3 time sinks, and propose a target time. Check how much the flaky tests contribute. | **Pablo** (*proposed*) | Before next sprint's mid-point check |
| 2 | Fix the flaky tests (carried over). Share findings with Pablo, since they may feed into item 1. | **Luis** (confirm he still has capacity) | End of next sprint |
| 3 | Trial a standup split by squad for one sprint. Timebox it to 15 minutes and review it at the next retro. | **Ana** (*proposed*, since she raised the issue; Pablo's idea) | Start next sprint |
| 4 | Keep pairing on complex bugs. | Whole team | Ongoing |

## 5. Open questions
- Pablo and Ana, do you accept items 1 and 3?
- Luis, do you want to keep the flaky tests, or should the scope change?
- Do we want a pipeline target, for example under 15 minutes, so we can tell when item 1 is done?

These actions will be the first thing we check at the sprint 50 retro. I can save them to a file if you'd like.