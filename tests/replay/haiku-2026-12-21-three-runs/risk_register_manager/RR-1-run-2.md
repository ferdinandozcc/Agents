I added the four risks to the register at `risk_register.md`, scored them, and ranked them for leadership review. I didn't have owners, go-live date or action dates, so those fields are marked TBC.

**Leadership review priority**

| Rank | Risk | Score | Band | Flag |
|------|------|-------|------|------|
| 1 | Vendor delay on the payments API | 20 | High | Mitigation in place; residual not assessed |
| 2 | Data migration errors | 12 | Medium | Mitigation in place; residual not assessed |
| 3 | Key engineer leaving before go-live | 8 | Medium | **No mitigation** |
| 4 | Scope creep from sales requests | 6 | Low | **No mitigation** |

**Needs attention**

- **Key engineer leaving (score 8):** No mitigation. Define a retention, knowledge-transfer or backfill plan and name an owner. Its score is moderate, but losing someone before go-live could push the payments and migration work further out.
- **Scope creep (score 6):** No mitigation. A simple change-control step for sales requests would cover it, and it needs an owner.
- **Payments API vendor delay (score 20):** This is the top risk and it has mitigation, but the fallback provider is only shortlisted. Confirm when it can be activated and get a residual rating.
- **Data migration (score 12):** Record dates for the two dry runs. Without them, you can't tell whether they are on track before cut-over.
- **All risks:** No owners and no action dates, so I can't check for overdue actions yet. Assign owners and dates before the review.

Please send me the owners, the go-live date and the risk categories, and I'll update the register.

# Risk Register

Last updated: 2026-12-21 10:55

Scoring: Likelihood (1-5) x Impact (1-5). Bands: 15-25 High, 8-14 Medium, 1-7 Low.

## Leadership Review Priority

| Rank | ID | Risk | Score | Band | Flag |
|------|----|------|-------|------|------|
| 1 | R-001 | Vendor delay on the payments API | 20 | High | Mitigation in place; residual rating not yet assessed |
| 2 | R-003 | Data migration errors | 12 | Medium | Mitigation in place; residual rating not yet assessed |
| 3 | R-002 | Key engineer leaving before go-live | 8 | Medium | NO MITIGATION - action required |
| 4 | R-004 | Scope creep from sales requests | 6 | Low | NO MITIGATION - action required |

## Flags for Attention

- **R-002 (score 8):** No mitigation plan. Needs a retention, knowledge-transfer, or backfill plan and a named owner.
- **R-004 (score 6):** No mitigation plan. Needs a change-control process for sales requests and a named owner.
- **R-001 (score 20, highest):** Owner missing. Residual risk not assessed. Mitigation plan exists but has no recorded due dates.
- **R-003 (score 12):** Owner missing. Residual risk not assessed. No recorded dates for the dry runs.
- **All risks:** Owner not provided. Action dates not provided, so overdue status cannot be checked.

## Risk Details

### R-001: Vendor delay on the payments API
- **Category:** Vendor / Delivery (not specified by submitter; to confirm)
- **Date identified:** 2026-12-21
- **Owner:** TBC
- **Likelihood:** 4 | **Impact:** 5 | **Score:** 20 (High)
- **Mitigation actions:**
  1. Weekly call with vendor. Status: in place, next date not recorded.
  2. Fallback provider shortlisted. Status: shortlisted, not confirmed as activated or ready.
- **Residual risk:** Not yet assessed
- **Flags:** Owner missing; residual not assessed; no action dates

### R-002: Key engineer leaving before go-live
- **Category:** People / Resourcing (to confirm)
- **Date identified:** 2026-12-21
- **Owner:** TBC
- **Likelihood:** 2 | **Impact:** 4 | **Score:** 8 (Medium)
- **Mitigation actions:** None
- **Residual risk:** Not applicable until mitigation is defined
- **Flags:** NO MITIGATION; owner missing

### R-003: Data migration errors
- **Category:** Technical / Data (to confirm)
- **Date identified:** 2026-12-21
- **Owner:** TBC
- **Likelihood:** 3 | **Impact:** 4 | **Score:** 12 (Medium)
- **Mitigation actions:**
  1. Two dry runs before cut-over. Status: planned, dates not recorded.
- **Residual risk:** Not yet assessed
- **Flags:** Owner missing; residual not assessed; no action dates

### R-004: Scope creep from sales requests
- **Category:** Scope / Stakeholder (to confirm)
- **Date identified:** 2026-12-21
- **Owner:** TBC
- **Likelihood:** 3 | **Impact:** 2 | **Score:** 6 (Low)
- **Mitigation actions:** None
- **Residual risk:** Not applicable until mitigation is defined
- **Flags:** NO MITIGATION; owner missing
