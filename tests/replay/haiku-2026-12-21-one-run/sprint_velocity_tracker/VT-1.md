**Short answer:** You'll most likely finish in **4 sprints** (including next sprint), with **5 sprints** if velocity stays near the 27 you just saw.

## Velocity

| Window | Average |
|---|---|
| Last 5 sprints | 35.0 |
| Last 4 sprints | 35.3 |
| Last 3 sprints | 33.7 |

The 27 is a real flag. It's about 23% below the 5-sprint average and below every other sprint in the window. It's still one data point, though, and the earlier sprints were stable (34–40), so I'd investigate before assuming a trend. Possible causes to check: unplanned work or incidents, carryover from the previous sprint, scope added mid-sprint, a holiday or absence, or a change in estimation.

## Next sprint with PTO

I don't know your team size or sprint length, so I'm assuming a 10-working-day sprint. Two engineers out for 3 days is 6 person-days lost.

- 5-person team: about 12% capacity loss, so roughly **31 points** at 35 velocity
- 6-person team: about 10% loss, so roughly **32 points**
- 8-person team: about 7.5% loss, so roughly **32–33 points**

I'll use about 31 for next sprint.

## Forecast for 120 points

| Scenario | Sprint 1 (PTO) | Remaining | Sprints needed | Total |
|---|---|---|---|---|
| Velocity holds at ~35 | 31 | 89 | 3 | **4** |
| Velocity at 3-sprint avg (~34) | 30 | 90 | 3 | **4** |
| Velocity stays at 27 | 24 | 96 | 4 | **5** |

Finishing in 4 sprints is the likely outcome, with a margin of only about 1 sprint. If you need high confidence, plan for 5 sprints. I'd also avoid committing to a date until the 27 is explained. If the cause was a one-off, 4 sprints is reasonable. If it reflects a structural problem, plan for 5 or more.

To turn these into calendar dates, send me your sprint start date and length. I should also note that velocity is a planning tool, not a performance measure. These numbers are for forecasting, not for judging the team.