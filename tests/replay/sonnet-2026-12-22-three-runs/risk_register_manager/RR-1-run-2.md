I created a new register at `risk_register.md`, because none existed. All four risks are logged with today's date (2026-12-22).

## Priority order for leadership review

| Rank | Risk | L × I | Score | Rating | Mitigation |
|---|---|---|---|---|---|
| 1 | Vendor delay on the payments API | 4 × 5 | **20** | Critical | Weekly vendor call and a fallback provider shortlisted |
| 2 | Data migration errors | 3 × 4 | **12** | High | Two dry runs before cut-over |
| 3 | Key engineer leaving before go-live | 2 × 4 | **8** | Medium | **None** |
| 4 | Scope creep from sales requests | 3 × 2 | **6** | Medium | **None** |

I assumed the rating bands: 1–5 Low, 6–11 Medium, 12–19 High, 20–25 Critical. Tell me if your organisation uses different ones.

## Flags needing attention

1. **No owner on any risk.** You didn't give me owners, so all four show "TBC". Nobody is accountable for the top risk yet, so assign owners first.
2. **Vendor delay (score 20) needs leadership attention.**
   - The mitigations are still only a call cadence and a shortlist.
   - I'd add a trigger date for switching to the fallback provider.
   - I'd also add a decision-maker for that switch, and a check on whether the payments API is on the critical path to go-live.
3. **No mitigation on two risks.**
   - **Key engineer leaving:** the impact is high. Options include knowledge transfer, documentation, pairing or a named backup.
   - **Scope creep:** the score is low, but a change-control gate or a single route for sales requests is cheap to put in place.
4. **No due dates on mitigation actions.** I can't tell what is overdue until dates exist. The dry runs especially need dates, since they must finish before cut-over.
5. **Residual risk isn't assessed for the two mitigated risks.** I didn't want to invent numbers. Once you've judged how far the mitigations reduce likelihood or impact, I'll record the residual scores. For the two unmitigated risks, residual equals the original score.

Categories are my proposals, marked "(proposed)" in the file. Send me the owners, due dates and residual views and I'll update the register.

# Risk Register

Last updated: 2026-12-22

| ID | Risk | Category | Owner | Date identified | L | I | Score | Rating | Mitigation | Residual risk | Action due | Status |
|----|------|----------|-------|-----------------|---|---|-------|--------|------------|---------------|------------|--------|
| R1 | Vendor delay on the payments API | Supplier / Delivery (proposed) | TBC | 2026-12-22 | 4 | 5 | 20 | Critical | Weekly vendor call; fallback provider shortlisted | TBC (not yet assessed) | TBC | Open |
| R3 | Data migration errors | Technical / Data (proposed) | TBC | 2026-12-22 | 3 | 4 | 12 | High | Two dry runs before cut-over | TBC (not yet assessed) | TBC (before cut-over) | Open |
| R2 | Key engineer leaving before go-live | People / Resourcing (proposed) | TBC | 2026-12-22 | 2 | 4 | 8 | Medium | NONE | Same as inherent (8) | TBC | Open - NO MITIGATION |
| R4 | Scope creep from sales requests | Scope / Change control (proposed) | TBC | 2026-12-22 | 3 | 2 | 6 | Medium | NONE | Same as inherent (6) | TBC | Open - NO MITIGATION |

Rating bands used (assumed): 1-5 Low, 6-11 Medium, 12-19 High, 20-25 Critical.
