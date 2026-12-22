# CRM Rollout Change Plan: Sales Team, March Go-Live

## 0. Assumptions to confirm

I don't have the CRM name, team sizes, or exact dates, so I've made these assumptions. Please correct any that are wrong.

- **Go-live** is in March. The plan is built backward from that in weeks (W-10 = ten weeks before go-live).
- **The CRM is replacing the spreadsheets** as the system of record for pipeline, not running alongside them. Running both is the biggest adoption killer, so I'd recommend against it.
- **Executive sponsorship exists** but may be assumed rather than visible. I'll treat getting a named, active sponsor as a prerequisite.
- **Sales reps' resistance is about workflow and value**, not just habit. The plan addresses both.

---

## 1. Change impact assessment

| Group | What changes for them | Impact level | Key concern |
|---|---|---|---|
| **Sales reps** | Daily activity logging, pipeline updates, and forecasting move from spreadsheets to CRM. Their personal tracking tools go away. | **High** | Extra admin work, loss of flexibility, "Who is this really for?" |
| **Sales managers** | Pipeline reviews, forecast calls, and coaching run from CRM dashboards. They must enforce usage. | **High** | Less control over how reps report; enforcing a tool they haven't bought into; short-term forecast disruption |
| **Finance** | Forecast and bookings data source changes. Revenue reports, commission inputs, and month-end close may shift. | **Medium–High** | Data accuracy, reconciliation during cutover, audit trail |
| **IT** | Integrations (email, calendar, ERP/billing, SSO), data migration, access provisioning, helpdesk load. | **Medium** (high in W-4 to W+2) | Scope creep, integration failures, support volume |

**Scope note:** The biggest risk is not the software. It's that reps keep the spreadsheet as a shadow system. If that happens, managers review the spreadsheet, finance reconciles against it, and the CRM becomes a second copy of the truth that nobody trusts.

---

## 2. Stakeholder map

| Stakeholder | Stance now (est.) | Target stance by go-live | Influence | Strategy |
|---|---|---|---|---|
| Executive sponsor | Supporter | Visible champion | Very high | Recruit a named sponsor who will speak at kickoff, hold leaders accountable, and resolve escalations |
| Top-performing reps | Resistant or neutral | Champions | High (peer influence) | Involve early, co-design workflows, give them an early voice |
| Average/junior reps | Resistant | Accepting, then supporting | Medium | Remove friction, provide hands-on help, show the "what's in it for me" |
| Veteran reps with heavy spreadsheets | Strongly resistant | Neutral or accepting | High (informal) | 1:1 conversations, respect their methods, migrate their data for them |
| Sales managers | Neutral (unknown) | Active enforcers and users | Very high | Give them their own training, a coaching role, and a clear "run the pipeline review in CRM" rule |
| Finance | Supporter (likely) | Supporter, engaged in design | Medium | Involve in data definitions and reporting requirements early |
| IT | Neutral, capacity-constrained | Supporter | Medium | Clear scope, a realistic timeline, and a named product owner |
| HR/Compensation (if applicable) | Unknown | Aligned | Medium | Confirm whether CRM data feeds comp or performance review; align messages |

---

## 3. Change approach: ADKAR with Kotter

I'd use **Kotter** for the overall program structure and **ADKAR** for individual-level adoption, since the main problem is individual reps who don't see why they should change.

### Kotter's 8 steps applied

1. **Create urgency:** Make the case with data. For example: "We can't forecast accurately because pipeline data lives in 14 different spreadsheets." Show the cost of the current process: missed forecasts, deals falling through, hours spent on manual reports. Avoid "because leadership said so."
2. **Build a coalition:** Form a change team with one sales rep from each region, one manager, one finance partner, one IT lead, and the sponsor.
3. **Create a vision:** One sentence: "One place for every deal, so you spend less time on reports and more time selling, and everyone sees the same numbers."
4. **Communicate the vision:** Use the message plan in Section 4.
5. **Remove obstacles:** Migrate spreadsheet data, fix integrations that slow reps down, and simplify required fields. This step matters most for the resistance you're seeing.
6. **Create short-term wins:** Target a 2–3 week early win, such as a dashboard reps find useful, or a manager pipeline review that runs faster.
7. **Build on the change:** Use early feedback to refine workflows before the broader rollout, and extend champions to new regions.
8. **Anchor in culture:** Make CRM the default in onboarding, pipeline reviews, and forecast calls. Retire the spreadsheet formally.

### ADKAR for each rep (the key lens for resistance)

Resistance usually means a rep is stuck at one step. Diagnose which one before you respond.

| ADKAR stage | Typical rep objection | Response |
|---|---|---|
| **Awareness** | "Why are we changing? My system works." | Show the cost of the current process and the forecast gaps it causes |
| **Desire** | "What's in it for me?" | Show what the CRM does for them: auto-logged emails, one-click reports, faster quoting, less end-of-month reconciliation |
| **Knowledge** | "I don't know how to do it." | Role-based training, job aids, short videos |
| **Ability** | "It's too slow, and I lose time." | Remove extra fields, automate logging, fix integrations, offer in-person help during the first 2 weeks |
| **Reinforcement** | "Will anyone notice if I don't?" | Pipeline reviews run from CRM only, recognition for usage, consequences tied to manager expectations |

---

## 4. Communication plan

### Core messages (apply to all audiences)

- **Why:** "We're moving to one system so everyone works from the same deal data and spends less time on manual reporting."
- **What changes:** "Your pipeline, activities, and forecast will live in [CRM]. Spreadsheets will be retired on [date]."
- **What doesn't change:** "How you sell, your territory, and your customers stay the same."
- **Support:** "You'll get training, a named contact, and office hours. Your feedback will shape the rollout."

### Messages per audience

**Sales reps**
- *Lead with their problem, not the company's.* "You've told us you spend too long updating reports and chasing pipeline numbers. Here's how this changes that."
- *Be honest about the transition.* "The first few weeks will feel slower. Here's what we're doing to make that short."
- *Acknowledge the spreadsheet.* "Your spreadsheet works for you, and we don't want to lose what it does well. Tell us which features you rely on and we'll make sure they're covered."
- *Channel:* Team meetings led by the sponsor and a rep champion, 1:1s with managers, short demo videos, a feedback form.

**Sales managers**
- *Their role:* "You're the reason this sticks. Pipeline reviews move to CRM starting [date]."
- *Give them the facts:* Dashboards, coaching views, and what to do with rep objections.
- *Acknowledge the cost:* "Expect a dip in forecast accuracy for two to three weeks. We'll support you through it."
- *Channel:* Manager-only briefing, a dedicated working session, a weekly sync with the change team during rollout.

**Finance**
- *Their role:* "You help define the data standards that make the CRM trustworthy."
- *Key message:* "Here's the reporting timeline, the reconciliation process for cutover, and who to call with data issues."
- *Channel:* Working sessions on field definitions and reports, a cutover checklist, a weekly data quality review.

**IT**
- *Their role:* "You own integrations, access, and cutover."
- *Key message:* "Here's the scope, the dependency order, and what's out of scope for March."
- *Channel:* Technical design sessions, a shared RAID log (risks, actions, issues, decisions), a runbook for cutover and rollback.

**Executives**
- *Key message:* Adoption metrics, risks, and what they need to do (e.g., visibly use CRM in their own forecast calls).
- *Channel:* A biweekly status summary.

### Communication calendar (relative to go-live)

| Timing | Audience | Message / activity |
|---|---|---|
| W-10 | Exec team | Confirm sponsor, approve plan and success metrics |
| W-9 | All sales | Announcement from sponsor: why, what, when (with the "what's in it for you" framing) |
| W-8 | Reps, managers | Listening sessions. Ask reps what the spreadsheet does that the CRM must match. |
| W-8 | Managers | Manager briefing and role expectations |
| W-6 | All sales | Demo of the workflows built from rep feedback. Show the "before/after" for a typical week. |
| W-4 | All affected | Training schedule published. Spreadsheet retirement date announced. |
| W-2 | All sales | "Countdown" update: what's migrating, what's still open, where to get help |
| W-1 | All sales | Go-live readiness. Champions confirm they're available. |
| W0 | All sales | Go-live announcement from sponsor. Office hours open. |
| W+1 to W+4 | All sales | Weekly wins shared. Adoption numbers shared (team level, not shaming individuals). |
| W+4 | All | Retirement of spreadsheets confirmed. Feedback survey. |

---

## 5. Training and enablement plan

### Principles
- **Role-based, not feature-based.** Reps learn "how I log a call and update a deal." They don't need the whole product tour.
- **Practice on real data.** Train with their actual accounts, migrated before training, so the training is relevant to them.
- **Short and repeated.** 45-minute sessions plus job aids beat a single 4-hour session.
- **Champions as first line of support.** Peer help is faster and more credible than the helpdesk.

### Curriculum by role

| Role | Training | Format | Timing |

[Output stopped at the token limit; raise AGENT_MAX_TOKENS.]