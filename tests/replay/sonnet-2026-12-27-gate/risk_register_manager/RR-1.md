I created a new register at `risk_register.md`, because none existed. It has all four risks, dated 2026-12-27.

## Priority order for leadership review

| Rank | Risk | L × I | Score | Rating | Mitigation |
|---|---|---|---|---|---|
| 1 | Vendor delay on the payments API | 4 × 5 | **20** | Critical | Weekly vendor call and a fallback provider shortlist |
| 2 | Data migration errors | 3 × 4 | **12** | High | Two dry runs before cut-over |
| 3 | Key engineer leaving before go-live | 2 × 4 | **8** | Medium | **None** |
| 4 | Scope creep from sales requests | 3 × 2 | **6** | Medium | **None** |

## Flags that need attention
1. **No owners.** You didn't name an owner for any risk, so all four show as unassigned. Each one needs a named owner.
2. **R1 (vendor delay) is critical.** The mitigation is a good start, but it is only a shortlist and a status call. I'd suggest two additions:
   - Set a decision date for switching to the fallback provider.
   - Agree trigger criteria for that switch, such as a missed milestone.
3. **R2 (key engineer leaving) has no mitigation.** The score is moderate, but the impact is high (4). Typical actions are documenting their knowledge, pairing them with a second engineer, and agreeing a retention or handover plan.
4. **R4 (scope creep) has no mitigation.** It scores low, but it is easy to fix with a change-control process. Sales requests would go through a single intake and need sign-off before entering scope.
5. **No dates on mitigation actions (R1 and R3).** Without due dates I can't flag overdue items. R3 needs the dates of the two dry runs. It should also have pass/fail criteria, for example an error-rate threshold that must be met before cut-over.
6. **Residual risk is not yet assessed.** I've marked it as TBC for R1 and R3. For R2 and R4 I've left it equal to the original score, since nothing has been mitigated. Once the owners are named, they should score it.

I also assigned the categories (supplier, technical, people, scope) myself, so please check them.

If you send me the owners and action dates, I'll update the register.

# Risk Register

Last updated: 2026-12-27

Scoring: Likelihood (1-5) x Impact (1-5) = Score. Rating bands: 1-5 Low, 6-11 Medium, 12-19 High, 20-25 Critical.

| ID | Risk | Category | Owner | Date Identified | L | I | Score | Rating | Mitigation | Mitigation Status / Due | Residual Risk |
|----|------|----------|-------|-----------------|---|---|-------|--------|------------|-------------------------|---------------|
| R1 | Vendor delay on the payments API | Supplier / Schedule | UNASSIGNED | 2026-12-27 | 4 | 5 | 20 | Critical | Weekly vendor call; fallback provider shortlisted | In place; no due dates recorded | TBC (needs owner assessment) |
| R3 | Data migration errors | Technical / Delivery | UNASSIGNED | 2026-12-27 | 3 | 4 | 12 | High | Two dry runs before cut-over | Planned; dry-run dates not recorded | TBC |
| R2 | Key engineer leaving before go-live | People / Resourcing | UNASSIGNED | 2026-12-27 | 2 | 4 | 8 | Medium | NONE | No plan | Same as inherent (8) |
| R4 | Scope creep from sales requests | Scope / Governance | UNASSIGNED | 2026-12-27 | 3 | 2 | 6 | Medium | NONE | No plan | Same as inherent (6) |

## Flags
- R2, R4: no mitigation plan.
- R1-R4: no owner assigned.
- R1, R3: mitigation actions have no due dates, so overdue status can't be tracked.
- Category was assigned by the advisor and needs confirming.
