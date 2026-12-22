# Sprint 49 Retrospective

## 1. Previous actions check
| Action | Owner | Status |
|---|---|---|
| Agree a definition of ready | Marta | ✅ Done |
| Fix the flaky tests | Luis | ❌ Not done |

The flaky tests action needs a team decision. Was it blocked, under-scoped, or deprioritised? I suggest carrying it over with a clear scope. Luis, please confirm. Flaky tests can also make pipeline runs longer through retries and reruns. The team could check whether that's the case here, but I haven't assumed it.

## 2. Feedback captured

**Went well**
- Pairing on the checkout bug worked well (Ana, Luis).

**Didn't go well**
- The deploy pipeline takes 40 minutes (Marta, Pablo, Luis).
- Standups run long (Ana).

**Ideas**
- Split the standup by squad (Pablo).

## 3. Dot-vote results
1. **Deploy pipeline takes 40 minutes: 3 votes**
2. Standups run long: 1 vote

The pipeline is the clear top priority. Standups come second.

## 4. Action items

| # | Action | Owner | Status |
|---|---|---|---|
| 1 | Investigate why the pipeline takes 40 minutes. Break down time per stage and propose the top 1–2 fixes, such as parallelising or caching, for the next retro. | **Pablo** (*proposal, to confirm*). He voted for this item and is closest to the deploy flow. Marta or Luis could take it instead. | Proposed |
| 2 | Trial a standup split by squad for one sprint, then review whether it shortens standups. | **Pablo** (*proposal, to confirm*), since it was his idea. | Proposed |
| 3 | Fix the flaky tests (carried over). Define the scope and which tests come first. | **Luis** (carried over, to confirm) | Carried over |
| 4 | Keep pairing on complex bugs. | **Ana** (*proposal, to confirm*), to suggest pairing when a tricky ticket comes up. | Proposed |

**Pablo has two proposed actions, and Luis has a carried-over one.** If Pablo's load is a concern, Marta could take the standup trial. She has finished her previous action, so she may have capacity. Please confirm or swap owners.

## 5. To close the session
- Pablo, Ana and Luis: do you accept the actions above? Marta, would you take the standup trial instead of Pablo?
- Is there anything the team wants to add that didn't fit in the categories?

I'll review these four actions at the start of the sprint 50 retro.