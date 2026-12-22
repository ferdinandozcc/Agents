## Velocity summary

| Sprint | Points |
|---|---|
| S1 | 34 |
| S2 | 38 |
| S3 | 36 |
| S4 | 40 |
| S5 | 27 |

- **Rolling average, last 3 sprints:** (36 + 40 + 27) / 3 = **34.3**
- **Rolling average, all 5 sprints:** 35.0
- **Average of the four sprints before the last one:** 37.0

## Velocity drop
Sprint 5 came in at 27 points. That is about 27% below the prior four-sprint average of 37, and the drop threshold is 20%, so I'm flagging it. One sprint is not yet a trend. The first four sprints were stable at 34–40.

Questions to ask in the retro, about the work and not the people:
- Did any stories carry over or get split late?
- Was there unplanned work, such as production incidents, support or interruptions?
- Was there earlier PTO, holidays or onboarding that sprint?
- Were any stories blocked by dependencies, reviews or environments?
- Were stories pointed consistently, or were a few oversized?

If the cause was a one-off, expect velocity to return toward 35–37. If it was structural, plan around 30–34.

## Next sprint capacity
Two engineers will be out for 3 days each. I don't know your team size or sprint length, so I assumed 8 engineers on a 10-day sprint. That gives 6 of 80 person-days lost, or about 7.5%.

- Baseline of 34.3 × 0.925 gives a **planned commitment of about 31–32 points**.
- If your team is smaller, the reduction is larger. With 5 engineers, 6 of 50 person-days are lost (12%), so plan for about 30 points.

Give me the actual team size and sprint length and I'll refine this.

## Delivery forecast
Remaining work is 120 points. At 34.3 points per sprint, that is 3.5 sprints, so **4 sprints**.

- **Next sprint (PTO):** about 32 points, leaving 88.
- **Sprints 2–4:** about 34 points each, which clears the remaining 88 by the end of sprint 4 (about 102 points of capacity).
- **Range:** 4 sprints is the likely outcome. At the pessimistic 27 points per sprint, 120 points would take 4.4, or 5, sprints. At 37–40 it would take 3–4.

Treat velocity as a planning input, not a performance measure. I'd commit to "4 sprints, with a risk of 5" until we know why sprint 5 dipped.

## DATA
average_last_3: 34.3
last_sprint_drop: yes
forecast_sprints: 4
capacity_adjusted: yes