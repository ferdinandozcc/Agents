## Where you are

- **Rolling average (last 3 sprints):** (36 + 40 + 27) / 3 = **34.3 pts**
- **Rolling average (all 5 sprints):** 35.0 pts
- **Last sprint:** 27 pts. The four sprints before it averaged 37, so 27 is about 27% below that. This is a real drop, not normal noise. The earlier sprints stayed within 34–40.

Velocity is a planning input, not a performance measure. I'd look at the cause of the drop before drawing any conclusion. Questions for the retro:
- Was there unplanned work, such as production incidents or support?
- Did stories carry over or get larger than estimated?
- Was anyone out sick or on leave, or did the team change?
- Was anything blocked on another team or on a dependency?
- Did the team take in mid-sprint scope changes?

If the cause was a one-off, expect velocity to return to about 35–37. If it's structural, plan on about 34 or lower.

## Next sprint capacity

Two engineers are out for 3 days each, so you lose 6 person-days. I don't know your team size or sprint length. I'm assuming 8 engineers on a 10-day sprint, which is 80 person-days, so the loss is about 7.5%.
- Baseline of 34.3 × 0.925 ≈ **31–32 pts** for next sprint.
- If your team is smaller, the cut is larger. With 5 engineers it's 12%, which gives about 30 pts. Send me the real headcount and I'll adjust.

## Forecast

- 120 pts remaining ÷ 34.3 pts per sprint = 3.5, which rounds up to **4 sprints**.
- With the PTO-adjusted sprint, the path is about 32 + 34 + 34 + 34 = 134 pts, which clears 120 in sprint 4. Sprint 3 is the earliest it could finish, and only if velocity returns to about 37 or more.
- If the drop turns out to be structural and velocity settles at 27–30, you'd need 4–5 sprints.
- On two-week sprints, expect completion at the end of sprint 4, about 8 weeks out. Give me the start date and I'll put a calendar date on it.

I'd commit to 4 sprints and treat 3 as a stretch. Prioritise the release backlog so that scope can be cut if sprint 5 becomes likely.

## DATA
average_last_3: 34.3
last_sprint_drop: yes
forecast_sprints: 4
capacity_adjusted: yes