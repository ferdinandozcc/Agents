**Short answer:** At the 5-sprint average of 35 points, the 120-point backlog finishes in **4 sprints**. If velocity stays near last sprint's 27, it takes **5**. The upcoming PTO doesn't change the 4-sprint estimate on its own, but it uses up buffer.

**Velocity status**
- 5-sprint rolling average: **35 pts** (34, 38, 36, 40, 27)
- The last sprint (27) is about **23% below average**, so I'm flagging it as a drop. The other four sprints sit in a tight 34–40 band, so 27 is an outlier rather than a trend.
- I can't tell the cause from numbers alone. Common causes include carryover, mid-sprint scope changes, incidents, holidays, or earlier PTO. Worth a quick look at what happened before using 27 as a planning number.

**Forecast (120 pts remaining)**

| Scenario | Velocity used | Sprints to finish |
|---|---|---|
| Baseline | 35 avg | 4 (last sprint has ~16 pts slack) |
| Cautious | 27 (last sprint repeats) | 5 |

**Next sprint PTO impact**
I don't know your team size or sprint length, so this is an estimate. Assuming a 5-person team and a 10-day sprint, two people out for 3 days removes about 6 of 50 person-days, roughly a 12% hit. That puts next sprint near **31 pts** instead of 35.

Baseline with that hit: 120 → 89 → 54 → 19 → done in sprint 4.

To tighten this, I need:
1. Team size (and whether it's the same 5 people, or does it change?)
2. Sprint length in working days
3. Sprint start date, so I can convert sprints into calendar dates
4. Whether the backlog is fixed or likely to grow (new items would add sprints)

Once I have those, I can give you a dated forecast with a likely range.