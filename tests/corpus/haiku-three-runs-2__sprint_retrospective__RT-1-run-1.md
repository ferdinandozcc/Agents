# Sprint 49 Retrospective

**Team:** Ana, Luis, Marta, Pablo
**Format:** Start / Stop / Continue, with dot-voting on pain points

## 1. Review of Previous Actions (from Sprint 48)

| Action | Owner | Status | Notes |
|---|---|---|---|
| Fix the flaky tests | Luis | **Not done** | Carry over or re-scope (see below) |
| Agree a definition of ready | Marta | **Done** | Close it |

**Discussion for Luis's item (neutral, no blame):** Ask what got in the way and whether the work is still the right priority. Options are to re-commit with a date, split it into smaller pieces, or drop it. If it stays on the list, it should have a clear first step.

## 2. Gather: Feedback Captured

**Went well (Continue)**
- Pairing on the checkout bug worked well (Ana, Luis)

**Didn't go well (Stop / Improve)**
- Deploy pipeline takes 40 minutes (Marta, Pablo, Luis): **3 votes**
- Standups run long (Ana): **1 vote**

**Ideas (Start)**
- Split the standup by squad (Pablo)

## 3. Prioritise: Dot-Vote Result

| Item | Votes |
|---|---|
| Deploy pipeline takes 40 min | 3 |
| Standups run long | 1 |

The pipeline is the clear top priority. Standups are second, and Pablo's idea addresses them directly. Ask the team to confirm these votes before committing to actions.

## 4. Action Items

Limited to two actions so they can realistically be completed in the next sprint. Owners are proposed and need to be confirmed with the team.

| # | Action | Owner | Due | Success measure |
|---|---|---|---|---|
| 1 | **Reduce deploy pipeline time.** First, time each pipeline stage to find where the 40 minutes go. Then pick the largest cause and fix it. Check whether flaky tests are causing reruns, since that would link this to Luis's carry-over. | *Needs a volunteer (Marta or Pablo are the natural candidates)* | Sprint 50 review | Stage timings documented; target runtime agreed |
| 2 | **Trial squad-based standups** for two sprints, as Pablo proposed. | Pablo (proposed) | Sprint 50 retro | Standups finish within the agreed timebox (suggest 15 min) |

**Carry-over:** Flaky tests (Luis). Decide during the session whether to re-commit with a date, re-scope into a smaller first step, or drop it. If it is re-committed, add it to the sprint 50 plan.

**Continue (no action needed):** Keep the pairing approach Ana and Luis used on the checkout bug. Optionally, Ana and Luis could write up a few lines on what worked, so others can use it.

## 5. Closing

- Confirm owners and due dates for each action (both need a volunteer or confirmation).
- Check the team agrees with the dot-vote priorities.
- Decide the fate of the flaky-test item.
- Ask: "Is there anything we didn't say today that we should have?"

**Suggested timebox for the live session (about 40 min):** Check-in 5 · Review actions 5 · Gather and discuss 10 · Confirm votes 5 · Set actions 10 · Close 5