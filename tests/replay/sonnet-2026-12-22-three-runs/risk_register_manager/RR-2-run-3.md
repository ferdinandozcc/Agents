I've added all four risks to a new register at `risk_register.md`. No register existed, so I created the file. Today's date (2026-12-22) is recorded as the date identified.

## Priority order for leadership review

| Rank | Risk | L × I | Score | Rating |
|---|---|---|---|---|
| 1 | R1: Vendor delay on the payments API | 4 × 5 | **20** | Critical |
| 2 | R3: Data migration errors | 3 × 4 | **12** | High |
| 3 | R2: Key engineer leaving before go-live | 2 × 4 | **8** | Medium |
| 4 | R4: Scope creep from sales requests | 3 × 2 | **6** | Medium |

I used these bands: 1–5 Low, 6–11 Medium, 12–19 High, 20–25 Critical. Change them if your organisation uses different thresholds.

## Flags needing attention

1. **R1 is critical and needs leadership attention.** It has a mitigation (weekly vendor call and a shortlisted fallback provider). A shortlist is not a switch-over plan, though. I'd ask leadership to agree a trigger date or condition for moving to the fallback, and to say what that move would cost and how long it would take.
2. **R2 has no mitigation.** Mitigations to consider are knowledge transfer, documentation, pairing, or a retention conversation. The score is low because the likelihood is low, but the impact on go-live is high.
3. **R4 has no mitigation.** A change-control gate for sales requests, with a named approver, would be a cheap fix.
4. **No risk has an owner.** You didn't give me any, so all four show "TBC". Until someone owns each risk, none of them is being managed.
5. **R3's mitigation is incomplete.** Two dry runs help, but nothing yet sets pass criteria, such as reconciliation thresholds, or a rollback plan if the cut-over fails.
6. **No mitigation actions have due dates, and residual risk hasn't been scored.** I can't flag anything as overdue until actions have dates. For R2 and R4, residual risk equals the inherent score because nothing is mitigating them.

If you send me owners and action due dates, I'll update the register and re-score the residual risk for R1 and R3.

# Risk Register
Last updated: 2026-12-22

| ID | Risk | Category | Owner | Date identified | L | I | Score | Rating | Mitigation | Residual risk | Status |
|----|------|----------|-------|-----------------|---|---|-------|--------|------------|---------------|--------|
| R1 | Vendor delay on the payments API | Supplier / Delivery | TBC | 2026-12-22 | 4 | 5 | 20 | Critical | Weekly vendor call; fallback provider shortlisted | TBC | Mitigation in place; owner needed |
| R3 | Data migration errors | Technical | TBC | 2026-12-22 | 3 | 4 | 12 | High | Two dry runs before cut-over | TBC | Mitigation in place; owner needed |
| R2 | Key engineer leaving before go-live | People / Resourcing | TBC | 2026-12-22 | 2 | 4 | 8 | Medium | NONE | n/a (equals inherent, 8) | NO MITIGATION; owner needed |
| R4 | Scope creep from sales requests | Scope / Change | TBC | 2026-12-22 | 3 | 2 | 6 | Medium | NONE | n/a (equals inherent, 6) | NO MITIGATION; owner needed |

Scoring: Likelihood (1-5) x Impact (1-5). Bands used: 1-5 Low, 6-11 Medium, 12-19 High, 20-25 Critical.
Categories are my assignment; please confirm. Owners and mitigation dates have not been provided.
