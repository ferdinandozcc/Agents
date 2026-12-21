# Sprint 49 Retrospective

**Attendees:** Ana, Luis, Marta, Pablo
**Timebox:** 45 min (suggested split below)

---

## 1. Check-in and previous actions (5 min)

| Action from last retro | Owner | Status | Next step |
|---|---|---|---|
| Fix the flaky tests | Luis | **Not done** | Ask Luis what got in the way, without judgement. Decide: carry over with a date, or drop it. |
| Agree a definition of ready | Marta | **Done** | Close it. |

---

## 2. What went well (5 min)

- **Pairing on the checkout bug worked** (Ana, Luis). This is worth keeping as a practice.
  - *Continue:* pair on hard bugs when two people can work on them together.

---

## 3. What didn't go well (10 min)

| Theme | Votes | Notes |
|---|---|---|
| **Deploy pipeline takes ~40 minutes** | 3 | Systemic, not a person problem. Blocks everyone. |
| **Standups run long** | 1 | Linked to the idea below. |

**Idea raised:** Split the standup by squad (Pablo).

---

## 4. Dot-vote on priorities (5 min)

Each person gets **2 dots**. The three votes already recorded point clearly at the pipeline, so the team should confirm this quickly:

- Pipeline: likely #1
- Standups: likely #2

Ask the team to confirm or move their dots. Keep the vote short and don't debate it again.

---

## 5. Action items (15 min)

Each item needs an owner, a measure, and a review point. Two of the three owners still need to be agreed in the room.

| # | Action | Owner | Measure of success | Review |
|---|---|---|---|---|
| 1 | **Cut deploy pipeline time.** First step: profile the pipeline to find the slowest stages, then agree a target (e.g., under 20 min). | **To confirm** (needs a volunteer) | Pipeline time measured and target agreed | Next retro |
| 2 | **Trial squad-based standups** for one sprint, as Pablo proposed. | Pablo | Standups finish within 15 min | Sprint 50 retro |
| 3 | **Flaky tests:** carry over or drop (decision needed). If carried over, set a date. | Luis (if kept) | Decision recorded today | Sprint 50 planning |

**Possible link to check:** Flaky tests often cause pipeline reruns, which may add to the 40 minutes. Worth a quick look when working on action 1, but don't assume it.

---

## 6. Close (5 min)

- Quick round: one word on how the sprint felt.
- Confirm the action owners are written in the board or tracker.
- Thank the team for raising the pipeline issue. Naming it is what makes it fixable.

---

**Open items for the team before we close:**
1. Who owns the deploy pipeline work?
2. Is the flaky test fix still a priority? If yes, when is it due?
3. Do you agree to trial squad standups in Sprint 50?

I can write these actions and the next-sprint tracker to a file if you want a record.