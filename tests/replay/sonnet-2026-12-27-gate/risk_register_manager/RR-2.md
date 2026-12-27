I couldn't find an existing register, so I created `risk_register.md` with these four risks. All four are dated 2026-12-27.

## Prioritised for leadership review
Score is likelihood × impact. The rating bands are my assumption: 1–5 Low, 6–9 Medium, 10–15 High, 16–25 Critical.

| Rank | Risk | L × I | Score | Rating | Mitigation |
|---|---|---|---|---|---|
| 1 | R1: Vendor delay on the payments API | 4 × 5 | **20** | Critical | Weekly vendor call and a fallback provider shortlist |
| 2 | R3: Data migration errors | 3 × 4 | **12** | High | Two dry runs before cut-over |
| 3 | R2: Key engineer leaving before go-live | 2 × 4 | **8** | Medium | None |
| 4 | R4: Scope creep from sales requests | 3 × 2 | **6** | Low-Medium | None |

## Flags
- **No owners:** You didn't give an owner for any risk, so all four are "TBC". Every risk needs a named owner.
- **R1 is critical:** It scores 20 even with mitigation in place. Leadership should decide on two points:
  - **Trigger:** What delay date or milestone slip would make us switch to the fallback provider?
  - **Cost of switching:** How long would it take and what would it cost to move to the fallback?
- **R2 has no mitigation:** The impact is high (4). Options include documenting the engineer's knowledge, pairing them with a backup, and retention or handover planning.
- **R4 has no mitigation:** The score is low, but it will probably get worse over time. A change-control process, with sales requests triaged through one gatekeeper, would be a cheap fix.
- **R1 and R3 mitigations are incomplete:** Neither has an action owner or due date, so I can't check for overdue actions. The dry runs for R3 also need dates that fall before cut-over.
- **No residual risk scores:** I haven't scored residual risk for any risk. Please confirm the likelihood and impact you expect after mitigation.

If you send me the owners, due dates and residual scores, I'll update the register. If your register already exists somewhere else, tell me the path and I'll merge these risks into it.

# Risk Register
Created: 2026-12-27

| ID | Risk | Category | Owner | Date identified | L | I | Score | Rating | Mitigation | Mitigation owner / due | Residual risk |
|----|------|----------|-------|-----------------|---|---|-------|--------|-----------|------------------------|---------------|
| R1 | Vendor delay on the payments API | Supplier / Schedule | TBC | 2026-12-27 | 4 | 5 | 20 | Critical | Weekly vendor call; fallback provider shortlisted | TBC / TBC | Not yet assessed |
| R2 | Key engineer leaving before go-live | People / Resourcing | TBC | 2026-12-27 | 2 | 4 | 8 | Medium | NONE | - | Not assessed (unmitigated = 8) |
| R3 | Data migration errors | Technical / Data | TBC | 2026-12-27 | 3 | 4 | 12 | High | Two dry runs before cut-over | TBC / TBC | Not yet assessed |
| R4 | Scope creep from sales requests | Scope / Change control | TBC | 2026-12-27 | 3 | 2 | 6 | Low-Medium | NONE | - | Not assessed (unmitigated = 6) |

Rating bands (assumed): 1-5 Low, 6-9 Medium, 10-15 High, 16-25 Critical.
