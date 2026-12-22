I've added the four risks to a new register at `risk_register.md`, since no existing register was found. All four are dated 2026-12-21.

**Scored and prioritised for leadership review**

| Rank | ID | Risk | L × I | Score | Rating | Mitigation | Flag |
|---|---|---|---|---|---|---|---|
| 1 | R1 | Vendor delay on payments API | 4 × 5 | 20 | High | Weekly vendor call; fallback shortlisted | No owner or due date; fallback not yet qualified |
| 2 | R3 | Data migration errors | 3 × 4 | 12 | Medium | Two dry runs before cut-over | No owner or dates |
| 3 | R2 | Key engineer leaving before go-live | 2 × 4 | 8 | Medium | **None** | **No mitigation, no owner** |
| 4 | R4 | Scope creep from sales requests | 3 × 2 | 6 | Low | **None** | **No mitigation, no owner** |

I used these rating bands: 15–25 High, 8–14 Medium, 1–7 Low. They're my assumption, so please confirm them with leadership.

**Items that need attention**

- **R1 is the top risk.** It's the only High-rated item, and it has no named owner or due date. The fallback provider is shortlisted but not qualified, so set a date and activation criteria for it.
- **R2 has no mitigation.** Assign an owner and plan, such as knowledge transfer, documentation, and backup cover for critical components.
- **R4 has no mitigation.** It scores low, but it's still unmanaged. Set up a change-control route for sales requests.
- **R3 needs owner and dates.** Confirm when the two dry runs happen and make cut-over conditional on their results.
- **No owners are named for any risk.** I didn't assign any, so these need to be filled in.
- **Overdue actions can't be checked yet** because no due dates were given.
- **Residual scores are my estimates.** For example, I scored R1 at 3 × 4 = 12 after mitigation. Owners should validate these.

# Risk Register

Last updated: 2026-12-21 09:45

Scoring: Likelihood (1-5) x Impact (1-5) = Score (1-25)
Bands (assumed, confirm with leadership): 15-25 High (red) | 8-14 Medium (amber) | 1-7 Low (green)

## Risk Summary

| ID | Risk | Category | Owner | Date Identified | L | I | Score | Rating | Mitigation | Residual L x I (proposed) | Residual Score | Flags |
|----|------|----------|-------|-----------------|---|---|-------|--------|------------|---------------------------|----------------|-------|
| R1 | Vendor delay on the payments API | Vendor / Delivery | TBC | 2026-12-21 | 4 | 5 | 20 | High | Weekly call with vendor; fallback provider shortlisted | 3 x 4 | 12 | No owner; no due date; fallback shortlisted but not yet qualified or activated |
| R3 | Data migration errors | Delivery / Data | TBC | 2026-12-21 | 3 | 4 | 12 | Medium | Two dry runs before cut-over | 2 x 4 | 8 | No owner; no dates for dry runs |
| R2 | Key engineer leaving before go-live | People / Key person | TBC | 2026-12-21 | 2 | 4 | 8 | Medium | None | 2 x 4 (unmitigated) | 8 | NO MITIGATION; no owner |
| R4 | Scope creep from sales requests | Scope / Commercial | TBC | 2026-12-21 | 3 | 2 | 6 | Low | None | 3 x 2 (unmitigated) | 6 | NO MITIGATION; no owner |

## Leadership Priority Order

1. R1 - Payments API vendor delay (20, High)
2. R3 - Data migration errors (12, Medium, upper range)
3. R2 - Key engineer departure (8, Medium, unmitigated)
4. R4 - Scope creep (6, Low, unmitigated)

## Flags Requiring Attention

- **R2 has no mitigation plan.** Assign an owner and define actions (e.g., knowledge-transfer plan, documentation, backup cover for critical components, retention arrangements).
- **R4 has no mitigation plan.** Even at a low score it is unmanaged. Define a change-control route for sales requests and an owner to enforce it.
- **R1 is the highest-scoring risk and has no owner or due date.** The fallback provider is only shortlisted; set a date to qualify it and decide on activation criteria.
- **R3 has no owner or dates.** Confirm when the two dry runs happen and that cut-over is gated on their results.
- **All risks lack owners.** Owners must be named before the register is considered managed.
- **Overdue actions cannot be assessed** because no action due dates were provided.
- **Residual scores are proposed estimates** and need validation by owners.

## Mitigation Action Tracker

| Risk | Action | Owner | Due | Status |
|------|--------|-------|-----|--------|
| R1 | Weekly vendor call | TBC | TBC | Ongoing (confirm) |
| R1 | Qualify and define activation criteria for fallback provider | TBC | TBC | Not started (confirm) |
| R2 | Define mitigation plan | TBC | TBC | Not started |
| R3 | Schedule two dry runs before cut-over | TBC | TBC | Not started (confirm) |
| R4 | Define change-control route for sales scope requests | TBC | TBC | Not started |
