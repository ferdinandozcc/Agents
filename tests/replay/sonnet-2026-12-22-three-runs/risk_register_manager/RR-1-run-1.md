I created a new register at `risk_register.md`, since none existed, and added all four risks dated 2026-12-22.

## Priority order for leadership review

| Rank | Risk | L × I | Score | Rating | Mitigation |
|---|---|---|---|---|---|
| 1 | **R1: Vendor delay on payments API** | 4 × 5 | **20** | Critical | Weekly vendor call and a fallback provider shortlisted |
| 2 | **R3: Data migration errors** | 3 × 4 | **12** | High | Two dry runs before cut-over |
| 3 | **R2: Key engineer leaving before go-live** | 2 × 4 | **8** | Medium | **None** |
| 4 | **R4: Scope creep from sales requests** | 3 × 2 | **6** | Medium | **None** |

## Flags needing attention
1. **R1 is critical (20).** The mitigation is good, but it's only a shortlist. Leadership should decide on a trigger date for switching to the fallback provider. The weekly call alone won't reduce the likelihood much.
2. **R2 and R4 have no mitigation plan.**
   - R2 is a single point of failure on a go-live dependency. Consider knowledge-transfer or documentation, cross-training, and a retention conversation.
   - R4 is low impact but likely. A change-control process with a single intake route for sales requests would deal with it cheaply.
3. **No risk has an owner.** I left owners as "TBC" and didn't guess. Please give me names.
4. **No mitigation action has a due date.** That includes the dry runs for R3 and the fallback decision for R1. Without dates I can't flag overdue actions.
5. **Residual risk is not assessed.** I need your view on the post-mitigation likelihood and impact for R1 and R3. For R2 and R4 residual equals the original score, because there is no mitigation.

If you send owners, dates and residual scores, I'll update the register.

# Risk Register

Last updated: 2026-12-22

Scoring: Likelihood (1-5) x Impact (1-5) = Score. Rating bands: 1-5 Low, 6-11 Medium, 12-19 High, 20-25 Critical.

| ID | Risk | Category | Owner | Date Identified | L | I | Score | Rating | Mitigation | Mitigation Status / Due | Residual Risk |
|----|------|----------|-------|-----------------|---|---|-------|--------|------------|-------------------------|---------------|
| R1 | Vendor delay on the payments API | Supplier / Schedule | TBC | 2026-12-22 | 4 | 5 | 20 | Critical | Weekly call with vendor; fallback provider shortlisted | In place; no due dates recorded | TBC (not yet assessed) |
| R3 | Data migration errors | Technical / Delivery | TBC | 2026-12-22 | 3 | 4 | 12 | High | Two dry runs before cut-over | Planned; dates TBC | TBC (not yet assessed) |
| R2 | Key engineer leaving before go-live | People / Resourcing | TBC | 2026-12-22 | 2 | 4 | 8 | Medium | NONE | No plan | Same as inherent (8) |
| R4 | Scope creep from sales requests | Scope / Governance | TBC | 2026-12-22 | 3 | 2 | 6 | Medium | NONE | No plan | Same as inherent (6) |

## Flags
- No owner is assigned on any risk.
- R2 and R4 have no mitigation plan.
- R1 and R3 have no due dates for their actions, so overdue status can't be tracked.
- Residual risk has not been assessed for any risk.
