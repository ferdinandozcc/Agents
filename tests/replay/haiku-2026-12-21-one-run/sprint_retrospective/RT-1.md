# Sprint 49 Retrospective

**Team:** Ana, Luis, Marta, Pablo
**Format:** Start / Stop / Continue, with dot-voting on priorities
**Suggested timebox:** 45 minutes

## 1. Set the stage (5 min)

Remind the team: we're looking at the process, not blaming people. Anything said here stays in the room, and the goal is to improve how we work together.

## 2. Gather data (captured)

**Continue / went well**
- Pairing on the checkout bug worked well (Ana, Luis).

**Stop / didn't go well**
- **Deploy pipeline takes 40 minutes** (Marta, Pablo, Luis). *3 votes*
- **Standups run long** (Ana). *1 vote*

**Start / ideas**
- **Split standup by squad** (Pablo).

## 3. Prioritize (dot vote)

Based on the votes already cast, the priority order is:

1. **Deploy pipeline duration** (3 votes)
2. **Standups run long** (1 vote)

Before committing, the team should confirm this ranking. Ask whether anyone wants to re-vote or add an item that wasn't captured.

## 4. Review actions from Sprint 48

| Action | Owner | Status | Discussion |
|---|---|---|---|
| Fix the flaky tests | Luis | **Not done** | Ask what blocked it. Decide: carry forward with a clear next step, re-scope, or drop it. Don't carry it over silently. |
| Agree a definition of ready | Marta | **Done** | Close it. Ask whether the team is using it yet. |

**Flag for discussion:** Flaky tests often cause reruns that slow the pipeline. If that's true here, fixing them may help the top priority too. Confirm this with data (for example, how many pipeline runs were reruns) rather than assuming it.

## 5. Generate actions (about 15 min)

Each action needs one owner and a measurable done condition. The owners below are **proposals** and should be confirmed by the team.

**Action 1: Reduce deploy pipeline time (top priority)**
- **Step:** Time-box a 2-day spike to profile the pipeline and list the three slowest stages.
- **Done when:** A written breakdown of stage times exists, with the top 2 fixes proposed.
- **Proposed owner:** Pablo or Marta (confirm who has capacity).
- **Check:** Whether flaky-test reruns are part of the slowdown (links to the carried-over action).

**Action 2: Trial a squad-split standup (Pablo's idea)**
- **Step:** Run a two-week experiment with one standup per squad, with a hard 15-minute timebox.
- **Done when:** The team reviews the experiment at the next retro and decides to keep, adjust, or drop it.
- **Proposed owner:** Ana (raised the issue, so she can own the trial). Confirm.

**Action 3 (carry-over): Fix flaky tests**
- Only carry forward if the team agrees it's still a priority and sets a concrete next step.
- **Owner:** Luis (confirm).

**Continue:** Keep pairing on complex bugs. No action needed, but note it as a practice to repeat.

## 6. Close (5 min)

- Read back the actions, owners, and done conditions.
- Ask each person: "On a scale of 1–5, how safe did you feel speaking today?" If anyone scores low, follow up privately.
- Set a check-in date for the actions, ideally mid-sprint.

---

**Open items for you to confirm before the retro is final:**
1. Owners for Actions 1 and 2 (I've proposed them, but the team should agree).
2. Whether Luis's flaky-test action is carried forward, re-scoped, or dropped.
3. Whether the team wants to re-vote or add anything.