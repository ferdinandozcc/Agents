I've created `risk_register.md` with all four risks, because no register existed. I dated them 2026-12-22 and used the likelihood and impact scores you gave me.

## Priority order for leadership review

| Rank | Risk | L×I | Score | Rating | Mitigation |
|---|---|---|---|---|---|
| 1 | Vendor delay on the payments API | 4×5 | **20** | Critical | Weekly vendor call and a shortlisted fallback provider |
| 2 | Data migration errors | 3×4 | **12** | High | Two dry runs before cut-over |
| 3 | Key engineer leaving before go-live | 2×4 | **8** | Medium | None |
| 4 | Scope creep from sales requests | 3×2 | **6** | Medium | None |

## Flags needing attention
1. **The vendor delay on the payments API (score 20) should lead the review.** The mitigation is reasonable, but the fallback is only shortlisted. I'd ask leadership to set a trigger for switching, such as a missed milestone date, and a decision-by date.
2. **The key engineer risk and the scope creep risk have no mitigation.**
   - For the engineer, options include knowledge-sharing or documentation, a named backup, and retention conversations.
   - For scope creep, a change-control gate for sales requests would address it.
   - Scope creep scores low, but it is cheap to fix.
3. **None of the risks has an owner.** I put "TBC" in every owner field, so please tell me who owns each one.
4. **The mitigations have no owners or due dates.** I can't tell whether any action is overdue until they do. The dry runs for data migration need dates that fall before cut-over.
5. **Residual risk hasn't been assessed.** For the two unmitigated risks, residual risk equals the inherent score. For the other two, I need your view on the score after mitigation.
6. **I assigned the categories myself** (Supplier, Technical/Data, People, Scope), so please confirm them.

If you send me the owners, due dates and residual scores, I'll update the register.

# Risk Register

Last updated: 2026-12-22

Scoring: Likelihood (1-5) x Impact (1-5). Rating bands: 1-5 Low, 6-11 Medium, 12-19 High, 20-25 Critical.

| ID | Risk | Category | Owner | Date Identified | L | I | Score | Rating | Mitigation | Mitigation Status / Due | Residual Risk |
|----|------|----------|-------|-----------------|---|---|-------|--------|------------|-------------------------|---------------|
| R1 | Vendor delay on the payments API | Supplier / Delivery | TBC | 2026-12-22 | 4 | 5 | 20 | Critical | Weekly vendor call; fallback provider shortlisted | In progress / due date TBC | TBC (not yet assessed) |
| R3 | Data migration errors | Technical / Data | TBC | 2026-12-22 | 3 | 4 | 12 | High | Two dry runs before cut-over | Planned / due date TBC | TBC (not yet assessed) |
| R2 | Key engineer leaving before go-live | People / Resourcing | TBC | 2026-12-22 | 2 | 4 | 8 | Medium | NONE | No plan | Same as inherent (8) |
| R4 | Scope creep from sales requests | Scope / Delivery | TBC | 2026-12-22 | 3 | 2 | 6 | Medium | NONE | No plan | Same as inherent (6) |

## Flags
- R2 and R4: no mitigation plan.
- All risks: no owner assigned.
- R1 and R3: mitigations have no owner or due dates, so overdue status can't be tracked.
- Residual risk not yet assessed for any risk.
- Categories were assigned by me and need confirming.
