I've added all four risks to the register, saved as `risk_register.md`. Two of them have no mitigation, and none has a named owner yet.

**Scores and leadership review priority**

| Rank | ID | Risk | L × I | Score | Band | Status |
|---|---|---|---|---|---|---|
| 1 | R-001 | Vendor delay on payments API | 4 × 5 | **20** | High | Partial mitigation: weekly vendor call, fallback shortlisted but not ready |
| 2 | R-003 | Data migration errors | 3 × 4 | **12** | Medium | Mitigated: two dry runs before cut-over |
| 3 | R-002 | Key engineer leaving before go-live | 2 × 4 | **8** | Medium | **No mitigation** |
| 4 | R-004 | Scope creep from sales requests | 3 × 2 | **6** | Low | **No mitigation** |

R-002 ranks below R-003 on score, but it needs a leadership decision because it has no controls at all.

**Flags**

- **No mitigation:** R-002 and R-004.
- **No owners:** all four risks. I left the owner field as TBC because you didn't name anyone.
- **No action dates:** I can't tell whether any action is overdue until dates are set.
- **Partial mitigation:** R-001. The fallback provider needs to move from shortlist to ready-to-activate.

**Suggested actions before the review**

- Assign an owner to each risk.
- R-002: agree retention and knowledge-transfer steps, such as documentation, pairing, or backup cover.
- R-004: add a change-request gate for sales scope requests.
- R-001: set a date for the fallback provider decision.
- R-003: confirm the dry-run dates and go/no-go criteria.

The residual scores in the register are my own estimates for discussion, not validated figures. For R-003, I assumed the dry runs would cut the likelihood to 2. Please check that assumption before the review.

# Risk Register

Last updated: 2026-12-21 10:55
Scoring: Likelihood (1-5) x Impact (1-5) = Risk Score. Bands: 15-25 High, 8-14 Medium, 1-7 Low.

| ID | Risk | Category | Owner | Date Identified | L | I | Score | Band | Mitigation | Residual Risk (proposed) | Status / Flags |
|----|------|----------|-------|-----------------|---|---|-------|------|------------|--------------------------|----------------|
| R-001 | Vendor delay on the payments API | Vendor / Delivery | TBC | 2026-12-21 | 4 | 5 | 20 | High | Weekly call with vendor; fallback provider shortlisted | 3x5 = 15 (High) until fallback is contracted | FLAG: Owner missing. Mitigation is partial (fallback shortlisted, not yet ready). No due dates for actions. |
| R-002 | Key engineer leaving before go-live | People / Resourcing | TBC | 2026-12-21 | 2 | 4 | 8 | Medium | None | 2x4 = 8 (no mitigation applied) | FLAG: NO MITIGATION. Owner missing. |
| R-003 | Data migration errors | Technical / Data | TBC | 2026-12-21 | 3 | 4 | 12 | Medium | Two dry runs before cut-over | 2x4 = 8 (estimate, assuming dry runs catch most errors) | FLAG: Owner missing. Dry-run dates not set. |
| R-004 | Scope creep from sales requests | Scope / Commercial | TBC | 2026-12-21 | 3 | 2 | 6 | Low | None | 3x2 = 6 (no mitigation applied) | FLAG: NO MITIGATION. Owner missing. |

## Leadership Review Priority (ranked by score)

1. R-001 Vendor delay on payments API: 20 (High). Largest exposure. Partial mitigation only.
2. R-003 Data migration errors: 12 (Medium). Mitigation in place but dry-run dates not set.
3. R-002 Key engineer leaving: 8 (Medium). No mitigation. Ranked below R-003 on score, but a leadership decision is needed because it has no controls.
4. R-004 Scope creep from sales requests: 6 (Low). No mitigation. Low score, but it is cheap to control with a change-request process.

## Flags Requiring Attention

- NO MITIGATION: R-002 (key engineer retention/knowledge transfer) and R-004 (scope change control). Both need an action plan and an owner.
- NO OWNERS: All four risks. Each needs a named accountable person before the review.
- NO ACTION DUE DATES: Overdue status cannot be assessed until dates are set.
- PARTIAL MITIGATION: R-001. The fallback provider must be moved from shortlist to ready-to-activate.
- Residual scores are proposed estimates for discussion, not validated figures.

## Suggested Actions Before Leadership Review

- Assign owners to R-001 to R-004.
- R-002: agree retention and knowledge-transfer actions (e.g., documentation, pairing, backup cover).
- R-004: introduce a change-request gate for sales scope requests.
- R-001: set a date for fallback provider due diligence and contracting decision.
- R-003: confirm dates for both dry runs and go/no-go criteria.
