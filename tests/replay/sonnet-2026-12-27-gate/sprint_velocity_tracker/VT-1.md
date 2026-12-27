## Velocity summary
| Measure | Value |
|---|---|
| Last 3 sprints (36, 40, 27) | 34.3 pts |
| Last 5 sprints | 35.0 pts |
| 4 sprints before the latest | 37.0 pts |
| Latest sprint (27) | about 27% below that 37.0 average |

**Velocity drop:** Yes, the last sprint is a real drop. The threshold is a fifth below 37.0, which is 29.6, and 27 is under it. The data doesn't show why it happened. Before you treat it as a new baseline, check:
- **Unplanned work:** Did bugs, incidents or support load take capacity?
- **Carryover:** Did stories slip into the next sprint? If so, the points may land later rather than disappear.
- **Time off or turnover:** Was anyone out, or was the team smaller?
- **Story sizing:** Were stories larger than estimated, or blocked by dependencies or reviews?

If the cause was a one-off, expect velocity to return toward 35–37. If it was structural, plan around about 30.

## Next sprint capacity
Two engineers will be out for 3 days each, so you lose 6 person-days. I don't know your team size or sprint length, so I assumed a 10-day sprint:
- **Formula:** planned points = 34.3 × (1 − 6 ÷ total person-days)
- **Example:** with 6 engineers (60 person-days), capacity drops 10%, so plan for about 31 points.
- **Example:** with 8 engineers (80 person-days), capacity drops 7.5%, so plan for about 32 points.

Send me your team size and I'll give you a firm number.

## Forecast
Dividing 120 points by the 34.3 average gives 3.5, which rounds up to **4 sprints**.

Even with the PTO-reduced sprint (about 31 points) followed by three sprints at 34.3, you reach about 134 points. That still finishes in 4 sprints, but with only about 14 points of buffer.

| Scenario | Velocity | Sprints |
|---|---|---|
| Optimistic (recovery to the 37 average) | 37 | 4 (3.2) |
| Expected | 34.3 | 4 (3.5) |
| Pessimistic (27 becomes the norm) | 27 | 5 (4.4) |

**Bottom line:** Plan for 4 sprints, and flag 5 as a risk if the drop turns out to be structural. Velocity is a planning tool, so use the drop to ask what got in the team's way, not to judge the team.

## DATA
average_last_3: 34.3
last_sprint_drop: yes
forecast_sprints: 4
capacity_adjusted: yes