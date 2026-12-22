## Summary
The last sprint, at 27 points, is a real dip, but the forecast holds at about 4 sprints.

**Velocity**
- The last 3 sprints (36, 40, 27) average **34.3 points**.
- All 5 sprints average 35.0.
- The 4 sprints before the last one average 37.0. A fifth below that is 29.6, and 27 is about 27% under 37.0, so I'm flagging it as a drop.

**What to check on the 27-point sprint**
This is a planning signal, not a verdict on the team. I'd look at:
- Unplanned work or production incidents.
- Stories that carried over or were split late.
- PTO or holidays in that sprint.
- Blocked dependencies or reviews and test environments that were slow.
- Scope added mid-sprint.

If the cause was a one-off, the 3-sprint average of 34.3 is probably a little pessimistic. If it's structural, the lower number is the more honest one.

**Forecast**
- 120 points ÷ 34.3 ≈ 3.5, which rounds up to **4 sprints**.
- Using the 5-sprint average of 35.0 gives 3.4, which is also 4 sprints.
- Even if the PTO sprint comes in lower, 4 sprints still holds. For example, at about 31 points next sprint, 89 points remain, and that's about 2.6 more sprints at 34.3.
- The 4-sprint result is fairly stable. It would slip to 5 sprints only if velocity fell below 30 points per sprint (120 ÷ 4) on average.

**Capacity for next sprint**
I don't know your team size or sprint length, so I assumed a 6-person team on a 10-day sprint:
- The PTO removes 6 of 60 person-days, which is 10% of capacity.
- That puts the plan at about **31 points** (34.3 × 0.9).
- If your team is smaller, the reduction is bigger. For example, with 5 people it's 12%, or about 30 points.

Send me your actual team size and sprint length and I'll tighten this number.

## DATA
average_last_3: 34.3
last_sprint_drop: yes
forecast_sprints: 4
capacity_adjusted: yes