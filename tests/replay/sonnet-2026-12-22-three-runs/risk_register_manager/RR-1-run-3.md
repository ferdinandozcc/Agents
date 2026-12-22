I couldn't find an existing register, so I created `risk_register.md` with these four risks. All were logged on 2026-12-22.

## Prioritised risks

| Rank | ID | Risk | L × I | Score | Rating | Mitigation |
|---|---|---|---|---|---|---|
| 1 | R-001 | Vendor delay on payments API | 4 × 5 | **20** | Critical | Weekly vendor call and a fallback provider shortlisted |
| 2 | R-003 | Data migration errors | 3 × 4 | **12** | High | Two dry runs before cut-over |
| 3 | R-002 | Key engineer leaving before go-live | 2 × 4 | **8** | Medium | None |
| 4 | R-004 | Scope creep from sales requests | 3 × 2 | **6** | Medium | None |

I used these bands: 1–5 Low, 6–11 Medium, 12–19 High, 20–25 Critical.

## Flags needing attention
1. **R-001 is the one to raise with leadership.** It scores 20, and the mitigation is only partly in place. A shortlisted fallback is not a contracted one. I'd suggest setting a trigger date for switching to the fallback.
2. **R-002 and R-004 have no mitigation.**
   - **R-002:** Possible actions are knowledge transfer, documentation, a named backup, or a retention conversation.
   - **R-004:** A change-control gate on sales requests would be the obvious action.
   - **Why act on R-004 despite the low score:** Scope creep often adds pressure on R-001 and R-003.
3. **No risk has an owner.** I put "TBC" for all four because you didn't give owners. Please assign them.
4. **The mitigation actions have no owners or due dates.** That applies to R-001 and R-003, so I can't track overdue actions yet.
5. **Residual risk hasn't been assessed for R-001 and R-003.** I didn't guess at it. For R-002 and R-004 I left residual equal to the inherent score, because there is no mitigation.

If you send me the owners, due dates and your residual-risk estimates, I'll update the register.

# Risk Register

Last updated: 2026-12-22

Scoring: Likelihood (1-5) x Impact (1-5). Bands: 1-5 Low, 6-11 Medium, 12-19 High, 20-25 Critical.

| Rank | ID | Risk | Category | Owner | Date identified | L | I | Score | Rating | Mitigation | Mitigation owner / due | Residual risk | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | R-001 | Vendor delay on the payments API | Supplier / Delivery | TBC | 2026-12-22 | 4 | 5 | 20 | Critical | Weekly vendor call; fallback provider shortlisted | TBC / TBC | TBC (not yet assessed) | Mitigation in place - owner and dates missing |
| 2 | R-003 | Data migration errors | Technical / Delivery | TBC | 2026-12-22 | 3 | 4 | 12 | High | Two dry runs before cut-over | TBC / TBC | TBC (not yet assessed) | Mitigation planned - owner and dates missing |
| 3 | R-002 | Key engineer leaving before go-live | People / Resourcing | TBC | 2026-12-22 | 2 | 4 | 8 | Medium | NONE | - | Equals inherent (8) | NO MITIGATION |
| 4 | R-004 | Scope creep from sales requests | Scope / Governance | TBC | 2026-12-22 | 3 | 2 | 6 | Medium | NONE | - | Equals inherent (6) | NO MITIGATION |

## Flags
- R-002 and R-004: no mitigation plan.
- All risks: no owner assigned.
- R-001 and R-003: mitigation actions have no owner or due dates, so overdue status can't be tracked.
- Residual risk not assessed for R-001 and R-003.
