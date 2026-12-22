## Where you stand

| Metric | Value |
|---|---|
| Last 3 sprints (36, 40, 27) | **34.3 pts** average |
| Last 5 sprints | 35.0 pts average |
| Sprints before the last one (34, 38, 36, 40) | 37.0 pts average |

**Velocity drop:** Sprint 5 delivered 27 points. That is about 27% below the 37-point average of the four sprints before it, so it counts as a real drop (the threshold is 20%). It is a prompt to ask questions, not a verdict on the team. Things worth checking in the retro:
- Did work carry over, or was a story larger than estimated?
- Were there unplanned items, incidents or interruptions?
- Was anyone out, or was the team blocked on a dependency or review?
- Did the sprint scope change midway?

If the cause was a one-off, expect velocity to go back toward 35–37. If it was structural, such as tech debt or a bottleneck, plan around about 34 or lower.

## Next sprint capacity

Two engineers are out for 3 days each, which is 6 person-days. I don't know your team size or sprint length, so I assumed a 10-day sprint. The loss is then 6 ÷ (10 × team size):
- Team of 6: about 10% loss, so plan for **about 31 points**.
- Team of 8: about 7.5% loss, so plan for **about 31–32 points**.

Tell me your actual team size and I'll make this exact.

## Forecast

- At 34.3 pts/sprint: 120 ÷ 34.3 = 3.5, which rounds up to **4 sprints**.
- With the PTO-reduced next sprint (about 31, then about 34 each): 31 + 34 + 34 = 99 after three sprints, which is short of 120. Sprint 4 brings the total to about 133, so it still takes **4 sprints**.
- Sprint 4 has about 13 points of slack. If velocity stays at 27–30, you'd be at roughly 4–5 sprints, so treat 4 sprints as the target and 5 as the risk case.

Finish date: 4 sprints from the start of next sprint. With 2-week sprints, that is about 8 weeks.

## DATA
average_last_3: 34.3
last_sprint_drop: yes
forecast_sprints: 4
capacity_adjusted: yes