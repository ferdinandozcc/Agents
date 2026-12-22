I've created the register at `risk_register.md` with the four risks, scored and ranked for leadership review. The register didn't exist before, so this is a new file.

## Prioritised for leadership review

| Rank | ID | Risk | L | I | Score | Band | Mitigation status |
|---|---|---|---|---|---|---|---|
| 1 | R-001 | Vendor delay on payments API | 4 | 5 | **20** | High | Partial: weekly vendor call in place; fallback shortlisted but not qualified |
| 2 | R-003 | Data migration errors | 3 | 4 | **12** | Medium | Planned: two dry runs, no dates set |
| 3 | R-002 | Key engineer leaving before go-live | 2 | 4 | **8** | Medium | **None** |
| 4 | R-004 | Scope creep from sales requests | 3 | 2 | **6** | Low | **None** |

Residual scores for R-001 (15) and R-003 (8) are my estimates. They assume the fallback is qualified and the dry runs close out defects. Please confirm or adjust them.

## Flags

1. **No owners on any risk.** All four are marked Unassigned. Each risk needs a named owner before the review.
2. **R-002 has no mitigation.** A key engineer leaving before go-live could affect delivery, and nothing is in place to reduce it. Knowledge sharing, documentation, or retention actions would be a starting point.
3. **R-004 has no mitigation.** Scope creep from sales requests needs a change-control route so requests are assessed and not simply absorbed.
4. **R-001 is the top risk and only partly mitigated.** Define the criteria for switching to the fallback provider, and qualify it before it is needed.
5. **R-003's dry runs have no dates.** Set them and define what success looks like.
6. **No go-live date is recorded**, so I can't check for overdue actions. Adding target dates to every mitigation would let the register flag overdue items automatically.

# Risk Register

Last updated: 2026-12-21 10:55
Scoring: Likelihood (1-5) x Impact (1-5) = Risk Score. Bands: 15-25 High, 8-14 Medium, 1-7 Low.

## Prioritised for Leadership Review

| Rank | ID | Risk | L | I | Score | Band | Owner | Flags |
|------|----|------|---|---|-------|------|-------|-------|
| 1 | R-001 | Vendor delay on payments API | 4 | 5 | 20 | High | Unassigned | Owner missing; fallback provider only shortlisted, not qualified |
| 2 | R-003 | Data migration errors | 3 | 4 | 12 | Medium | Unassigned | Owner missing; dry-run dates not set |
| 3 | R-002 | Key engineer leaving before go-live | 2 | 4 | 8 | Medium | Unassigned | NO MITIGATION; owner missing |
| 4 | R-004 | Scope creep from sales requests | 3 | 2 | 6 | Low | Unassigned | NO MITIGATION; owner missing |

## Risk Details

### R-001: Vendor delay on payments API
- Category: Vendor / Delivery
- Date identified: 2026-12-21
- Owner: Unassigned
- Inherent score: 4 x 5 = 20 (High)
- Mitigations:
  - Weekly call with the vendor (status: in place)
  - Fallback provider shortlisted (status: partial; needs qualification and activation criteria)
- Residual risk (assessor estimate): 3 x 5 = 15 (High). Remains High until a fallback is qualified.
- Flags: Owner missing. Fallback not yet qualified.

### R-002: Key engineer leaving before go-live
- Category: People / Resourcing
- Date identified: 2026-12-21
- Owner: Unassigned
- Inherent score: 2 x 4 = 8 (Medium)
- Mitigations: NONE
- Residual risk: 2 x 4 = 8 (Medium), unchanged
- Flags: NO MITIGATION PLAN. Owner missing.

### R-003: Data migration errors
- Category: Technical / Data
- Date identified: 2026-12-21
- Owner: Unassigned
- Inherent score: 3 x 4 = 12 (Medium)
- Mitigations:
  - Two dry runs before cut-over (status: planned; dates not set)
- Residual risk (assessor estimate): 2 x 4 = 8 (Medium), assuming dry runs are completed and defects are closed.
- Flags: Owner missing. Dry-run dates not recorded.

### R-004: Scope creep from sales requests
- Category: Scope / Commercial
- Date identified: 2026-12-21
- Owner: Unassigned
- Inherent score: 3 x 2 = 6 (Low)
- Mitigations: NONE
- Residual risk: 3 x 2 = 6 (Low), unchanged
- Flags: NO MITIGATION PLAN. Owner missing.

## Attention Required
1. All four risks have no named owner. Assign owners before the leadership review.
2. R-002 and R-004 have no mitigation plan. Untracked mitigation means these risks are unmanaged.
3. R-001 is the top risk (score 20). Qualify the fallback provider and define the trigger for switching.
4. R-003 dry runs need dates and success criteria.
5. No go-live date is recorded, so overdue actions cannot be checked. Add target dates to all mitigations.

## Change Log
- 2026-12-21: Register created with R-001 to R-004.
