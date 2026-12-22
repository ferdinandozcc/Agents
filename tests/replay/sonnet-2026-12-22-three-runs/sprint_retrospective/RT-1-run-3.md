# Sprint 49 Retrospective

## 1. Previous action items
| Action | Owner | Status |
|---|---|---|
| Fix the flaky tests | Luis | **Not done**, carried over (see below) |
| Agree a definition of ready | Marta | **Done** |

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

The pipeline is the clear priority. The standup issue has a ready idea, so it can also get a small action.

## 4. Action items
| # | Action | Owner | Status |
|---|---|---|---|
| 1 | Find where the 40 minutes go (time each pipeline stage). Propose 1–2 changes with estimated savings, such as parallelising steps or caching. | **Marta** (proposal, to confirm) | New |
| 2 | Fix the flaky tests (carried over). Flaky tests often cause pipeline reruns, so this may help action 1. | **Luis** (carried over) | Open |
| 3 | Trial a standup split by squad for one sprint, then review whether it shortens standups. | **Pablo** (proposal, to confirm) | New |

**Please confirm:**
- Marta: are you happy to own the pipeline investigation? I proposed you because you raised it first. Pablo or Luis could take it instead.
- Pablo: are you happy to run the standup trial, since it was your idea?
- Luis: the flaky tests slipped last sprint. Is it a capacity problem or a scoping problem? If it's capacity, we could shrink the scope or move some of it to someone else. Otherwise it stays with you.

## 5. Continue
- Keep pairing on tricky bugs, as Ana and Luis did on the checkout bug.

## Next retro
We'll start by checking actions 1–3.

I can save this summary to a file if you'd like.