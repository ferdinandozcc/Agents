# CRM Rollout Change Plan: Sales Team, March Go-Live

## 1. Assumptions and Gaps

I've assumed the following. Please confirm or correct them:

- **Go-live:** first Monday in March. All timeline weeks are counted back from this date (Week 0).
- **Scope:** the CRM replaces the sales team's spreadsheet pipeline tracking and handles opportunity, activity, and forecast data. Finance and IT have integration and reporting roles.
- **Headcount (unknown):** roughly 20-80 reps, 3-8 managers, a small finance group, and IT support.
- **Sponsor:** a VP of Sales or CRO is willing to make CRM use a condition of pipeline reviews and comp/forecast processes.

## 2. Impact Assessment

| Group | What changes | Impact level | Biggest risk |
|---|---|---|---|
| **Sales reps** | Daily activity logging, opportunity stages, required fields, mobile use, retiring spreadsheets | **High** | Data entry feels like extra work with no benefit; productivity dip during transition |
| **Sales managers** | Pipeline reviews run from CRM, coaching from dashboards, forecast submission in CRM | **High** | Managers keep asking for spreadsheet exports, which signals the old way is still acceptable |
| **Finance** | Forecast source changes, bookings reconciliation, possibly revenue and commission data feeds | **Medium** | Forecast numbers shift during cutover, and finance loses trust in the data |
| **IT** | Integrations (email, calendar, ERP/billing), access provisioning, SSO, data migration, support model | **Medium-High** | Broken integrations or poor data migration cause early failures that reps then cite as proof the tool doesn't work |

## 3. Stakeholder Map

| Stakeholder | Current stance | Influence | Core concern | What they need to move |
|---|---|---|---|---|
| Executive sponsor | Supporter | Very high | Business results, visible commitment | A clear narrative, a small set of metrics, and a visible role |
| Sales leadership (VP/CRO) | Supporter | High | Forecast accuracy | Confidence in the timeline and a mandate to enforce usage |
| Top-performing reps | **Resistor (high influence)** | High (informal) | Losing their working system, time cost | Input into design, evidence that the CRM saves time, a say in fixing it |
| Average reps | Neutral to resistor | Medium | Extra admin, fear of being micromanaged | Speed, mobile access, quick wins, no duplicate entry |
| Sales managers | Neutral | High | Losing their reporting and visibility | Better dashboards than their spreadsheets, a training path, and a clear rule for reviews |
| Finance | Neutral | Medium | Data accuracy, reconciliation burden | Data definitions agreed up front, a reconciliation report, and an early look at the data |
| IT | Supporter (likely) | Medium | Workload, integration risk, support load | Scoped requirements, a realistic schedule, and a support escalation path |

**Resistance diagnosis:** the spreadsheet reluctance is rarely about the spreadsheet. Usually it's one or more of these:
1. **No personal payoff.** Reps enter data that mainly helps management.
2. **Loss of control and autonomy.** Their personal system feels like theirs.
3. **Past tool failures.** Earlier CRM or tool rollouts may have died, and reps remember.
4. **Fear of surveillance.** Activity tracking can feel like a monitoring tool.
5. **Skill or confidence gaps.** Some reps may be uncomfortable with the software.

Interview 5-8 reps, including at least two of the high performers, to find out which of these applies. Don't assume the answer. Their answers should shape the design.

## 4. Change Framework

I've used **Kotter's 8 steps** for the program-level plan and **ADKAR** for individual and group-level tracking.

### Kotter mapped to the timeline

| Kotter step | Action | Timing |
|---|---|---|
| 1. Create urgency | Share the cost of current pipeline problems (forecast misses, lost deals, data gaps) with real examples | Week -10 |
| 2. Build coalition | Form a steering group: sponsor, sales VP, 2 managers, 2-3 reps, finance lead, IT lead | Week -10 |
| 3. Form vision | One-sentence vision: "One source of truth for every deal, so reps spend more time selling and managers coach from facts." | Week -9 |
| 4. Communicate vision | Rep listening sessions, a manager briefing, and a repeated message (see Section 5) | Weeks -8 to -4 |
| 5. Remove obstacles | Fix the top 10 rep pain points in design (mobile, fewer fields, import of existing deals), and define the reporting rule | Weeks -7 to -2 |
| 6. Quick wins | Pilot with one willing team; publish time saved and deals won with CRM visibility | Weeks -3 to 0 |
| 7. Build on change | Expand to all teams after the pilot; add integrations and dashboards based on feedback | Weeks 1 to 6 |
| 8. Anchor in culture | Tie pipeline reviews, forecasting, and onboarding to the CRM; retire spreadsheets permanently | Weeks 6 onward |

### ADKAR for the sales team

| Stage | Question for reps | How we build it |
|---|---|---|
| **Awareness** | Why are we changing? | Explain the forecast and visibility problem with real examples |
| **Desire** | What's in it for me? | Show personal benefits: less admin, faster quotes, pipeline credit, and ending duplicate entry |
| **Knowledge** | How do I use it? | Role-based training with practice on real deals |
| **Ability** | Can I do it on real work? | Sandbox practice, job aids, office hours, and a buddy system |
| **Reinforcement** | Will it stick? | Reviews run in CRM, dashboards, recognition, and no spreadsheet fallback |

## 5. Communication Plan

**Core principle:** the spreadsheets go away on a fixed date. Every message should point toward that date.

| Audience | Key message | Sender | Channel | Cadence |
|---|---|---|---|---|
| **All sales** | "We're moving pipeline to one system so you spend less time on admin and more time selling. Here's the date, here's the training, here's what we'll stop doing." | Sales VP, with the sponsor | Town hall + email | Launch announcement (Week -8), then biweekly |
| **Top reps (informal leaders)** | "We need your help designing this. What would make you actually use it?" | Sales VP, one-on-one | Small-group design sessions | Weekly during design, then as champions |
| **Sales managers** | "Pipeline reviews move to the CRM on [date]. Here's your dashboard and coaching playbook." | CRO | Manager briefing + playbook | Week -6, then weekly manager huddles |
| **Finance** | "Forecast source changes on [date]. Here's the reconciliation and what changes in the numbers." | Finance lead | Working session + data definitions doc | Week -6, then at each cutover checkpoint |
| **IT** | "Integration scope, access timeline, and support model are set. Here's the escalation path." | IT lead | Project plan + runbook | Weekly steering meeting |
| **Resistors (individual)** | Personal conversation: "What would make this worth it for you? Here's what we changed based on your feedback." | Manager or VP | 1:1 | Within 1 week of identifying concern |

**Message rules:**
- Be honest about the cost. Say "this will take some adjustment in weeks 1-2" rather than "it's easy."
- Show what changed because of rep feedback. Nothing builds trust faster.
- Don't use "compliance" language as the main argument. Use results and time saved.
- Repeat the go-live date and the spreadsheet cutoff date in every message.

## 6. Training and Enablement Plan

Train by role, on real deals, and only once reps have access to the system.

| Role | Format | Duration | Timing | Content |
|---|---|---|---|---|
| **Sales reps** | Hands-on workshop + sandbox | 2 x 90 min | Weeks -3 and -2 | Logging activity, updating stages, required fields, mobile app, "10-minute daily routine" |
| **Sales managers** | Workshop + coaching lab | 2 x 60 min + 1 practice review | Weeks -3 and -1 | Running pipeline reviews in CRM, dashboards, forecast submission, coaching from data |
| **Finance** | Working session | 90 min | Weeks -3 to -2 | Reports, forecast reconciliation, data definitions, sign-off process |
| **IT / support** | Technical deep dive + runbook | Half-day | Weeks -4 to -2 | Admin, integrations, troubleshooting, escalation |

**Supporting enablement:**
- **Data migration first:** import each rep's open deals before training, so they see their own pipeline in the CRM from day one. This is the single most effective way to

[Output stopped at the token limit; raise AGENT_MAX_TOKENS.]