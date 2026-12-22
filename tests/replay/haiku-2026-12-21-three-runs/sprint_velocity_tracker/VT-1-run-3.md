**Short answer:** At the 5-sprint average of 35 points, the 120-point backlog finishes in **4 sprints**, and the upcoming PTO probably doesn't change that. The 27-point sprint is the one to investigate, because if velocity settles near 27 the finish moves to 5 sprints.

**Velocity status**
- 5-sprint average: **35.0** (34, 38, 36, 40, 27)
- 3-sprint average: **34.3** (36, 40, 27)
- The last sprint (27) is **about 23% below the average** and **about 33% below the prior sprint (40)**. I'm flagging it as a drop.
- The first four sprints were stable (34 to 40). One low sprint doesn't establish a trend, but the cause should be known before you plan on 35.
- I don't have data on what happened in that sprint. Common causes include scope creep, carryover, incidents, unplanned absences, or a estimation change. Any of these would change how much weight the 27 should get.

**Forecast for 120 points**

| Velocity assumption | Sprints needed |
|---|---|
| 40 (best recent sprint) | 3 |
| 35 (5-sprint average) | 4 |
| 34 (3-sprint average) | 4 |
| 27 (last sprint, sustained) | 5 |

**PTO impact (next sprint)**
Two engineers out for 3 days each costs 6 person-days. I don't know your team size or sprint length, so I'm using an assumption: a 10-day sprint with 5 engineers gives 50 person-days, a 12% capacity loss. That puts the next sprint at roughly **31 points** instead of 35.

- With 31 next sprint and 35 after: 31 + 35 + 35 = 101 points after three sprints, leaving 19. Sprint 4 covers that with room to spare.
- Result: still 4 sprints, with roughly 15 to 20 points of buffer.

If your team is smaller, the hit is larger. For example, 2 engineers out for 3 days on a 4-person team is about 30% of capacity, which would drop the sprint to around 24 points and push the total toward 5 sprints.

**Recommendations**
1. Find the cause of the 27-point sprint before committing a date. If it was a one-off (an incident, a holiday), plan on 35. If it reflects a new trend, plan on 27 to 30.
2. Plan the PTO sprint at about 31 points unless your team is much smaller or larger than I assumed.
3. Give stakeholders a range: **4 sprints as the likely date, 5 sprints as the risk case.**

**To firm up the calendar dates, I need:**
- Sprint length and the start date of the next sprint
- Team size (for the PTO calculation)
- Any known scope changes or holidays in the next 4 to 5 sprints