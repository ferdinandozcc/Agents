# Sprint 49 Retrospective

**Team:** Ana, Luis, Marta, Pablo
**Suggested timebox:** 45 minutes

| Segment | Time | Purpose |
|---|---|---|
| Check-in and previous actions | 5 min | Review last retro's commitments |
| Gather feedback | 10 min | Capture what went well, what didn't, and ideas |
| Prioritise | 10 min | Vote on the most important items |
| Actions | 15 min | Turn top items into owned, time-bound actions |
| Close | 5 min | Confirm actions and check the mood |

---

## 1. Previous actions

| Action | Owner | Status | Facilitator note |
|---|---|---|---|
| Fix the flaky tests | Luis | ❌ Not done | Carried over, see below. No blame. Ask what got in the way. |
| Agree a definition of ready | Marta | ✅ Done | Celebrate. Ask whether the team is using it in refinement. |

---

## 2. Feedback board (captured as stated)

**Went well**
- Pairing on the checkout bug worked well (Ana, Luis)

**Didn't go well**
- Deploy pipeline takes 40 minutes (Marta, Pablo, Luis): **3 votes**
- Standups run long (Ana): **1 vote**

**Ideas**
- Split the standup by squad (Pablo)

---

## 3. Priorities

- **Deploy pipeline (40 min):** 3 votes. Top priority.
- **Standups run long:** 1 vote. Pablo's squad-split idea addresses this directly, so it can be tested alongside it.

Ask the team to confirm these votes before moving on. Each person should be able to spend their votes freely, including on the carried-over flaky-tests action.

---

## 4. Proposed action items

Owners are proposals. Please confirm them in the session.

**A1. Cut the deploy pipeline time**
- **Problem:** The pipeline takes 40 minutes, and it's the top pain point (3 votes).
- **Action:** Break down the 40 minutes by stage and identify the top two bottlenecks. Check whether flaky test reruns are a large contributor. That would connect this to A3.
- **Proposed owner:** Marta or Pablo (both raised it). To confirm.
- **Done when:** Bottlenecks are documented and at least one fix is agreed. The team should set a target together, for example under 20 minutes.
- **Check-in:** Sprint 50 review.

**A2. Trial squad-based standups**
- **Problem:** Standups run long (1 vote). Pablo proposed splitting by squad.
- **Action:** Run squad-based standups for one sprint, with a 15-minute timebox, and review the result at the sprint 50 retro.
- **Proposed owner:** Pablo (idea owner), with Ana to observe whether it helps. To confirm.
- **Done when:** Trial has run for the full sprint and the team has a yes/no decision on keeping it.
- **Check-in:** Sprint 50 retro.

**A3. Fix the flaky tests (carried over from sprint 48)**
- **Action:** Luis decides whether to re-commit or drop this, and if re-committed, scopes it to something achievable in one sprint (for example, quarantining the worst offenders).
- **Owner:** Luis. Confirm whether he wants to keep it.
- **Question for Luis:** What blocked it? If it's capacity, the team may need to decide what to deprioritise.

**Continue (no owner needed)**
- Keep pairing on bug fixes, as it worked well on the checkout bug.

---

## 5. Closing questions

1. Does each owner agree to their action, with a clear "done" definition?
2. Is there anything blocking A3 that the team should discuss now?
3. Quick mood check (1–5). Did anyone feel unheard today?

---

**Note for the next retro:** Review A1, A2, and A3 first, then the previous retro's items.