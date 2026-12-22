**Short answer:** At the recent average, the release lands in about **4 sprints**. A continued dip toward 27 points would push it to **5**. Next sprint's PTO takes a bite out of the first sprint either way.

**Velocity status**
- **5-sprint average:** 35.0 points (34, 38, 36, 40, 27)
- **3-sprint average:** 34.3 points (36, 40, 27)
- **Flag:** The latest sprint (27) is 13 points below the prior sprint and about 23% below the 5-sprint average. One sprint isn't a trend, but it's worth understanding before you plan on 35 again. Possible causes to check: unplanned work or incidents, carryover from the previous sprint, a holiday or absence, scope or story-sizing changes, or a new team member ramping up. I don't have sprint-level data, so I can't identify the cause. If you tell me what happened, I can factor it in.

**Forecast for the 120 remaining points**

| Scenario | Points per sprint | Sprints to finish |
|---|---|---|
| Recent 5-sprint average | 35 | 4 (cumulative 140 by sprint 4) |
| Last 3-sprint average | 34 | 4 |
| Latest sprint repeats | 27 | 5 |

**Next sprint with PTO**
I don't have your team size or sprint length, so I assumed 5 engineers on a 10-working-day sprint. Two engineers out for 3 days is 6 of 50 person-days, about 12% of capacity. That gives roughly **31 points** for next sprint instead of 35.

Using that adjusted number and a steady 35 thereafter:
- Sprint 1: 31 (cumulative 31)
- Sprint 2: 35 (cumulative 66)
- Sprint 3: 35 (cumulative 101)
- Sprint 4: 35 (cumulative 136), which finishes the 120 points

If the team is at 27 after the PTO adjustment (about 24 for next sprint), the finish moves to sprint 5.

**Recommendations**
- Plan on **4 sprints** as the base case and treat **5 sprints** as the contingency.
- Commit about 30 points next sprint, not 35, to account for PTO.
- Find out what caused the 27-point sprint before the next planning session.
- If the release date is fixed, the gap between 120 points and 4 sprints of capacity (about 140 at 35/sprint) is only about 20 points. Consider a scope buffer or prioritizing the must-have items.

If you share your team size, sprint length, and the release date, I can turn this into specific calendar dates and a capacity plan per sprint.