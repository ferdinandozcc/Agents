# CRM Rollout Change Plan: Sales Team, March Go-Live

I've made some assumptions because the details weren't specified. They're flagged below, and I can revise once you confirm them.

## 1. Assumptions to Confirm

- **CRM:** Replacing spreadsheet-based pipeline tracking. Any legacy system is being retired, not run in parallel.
- **Go-live:** First business day of March. Work backward from there.
- **Scale:** Roughly 30 to 100 reps and 5 to 15 managers. Finance and IT are small, specialized groups.
- **Executive sponsor:** Not yet named. This is a gap; see Section 4.

## 2. Scope and Impact Assessment

| Group | Current workflow | What changes | Impact | Risk |
|---|---|---|---|---|
| **Sales reps** | Personal spreadsheets for pipeline, notes, and follow-ups | Daily data entry, new pipeline stages, mobile use | **High** | Low data quality, shadow spreadsheets, attrition of top performers |
| **Sales managers** | Pipeline reviews from rep-maintained spreadsheets | Forecasting and 1:1s run from CRM dashboards | **High** | Forecast gaps if reps don't adopt; managers keep asking for spreadsheet exports |
| **Finance** | Monthly forecast and revenue reports from manual pulls | Reports sourced from CRM; new data definitions | **Medium** | Reporting errors if field definitions differ |
| **IT** | Limited involvement | Integrations (email, calendar, ERP/billing), access, support model | **Medium** | Integration defects, support overload in week one |

**Key finding:** The reps' spreadsheets are doing a job for them. The CRM has to do that job better, or they'll keep the spreadsheets. Adoption depends on that, more than on training or mandates.

## 3. Change Framework

I'm using **Kotter** for the organizational campaign (sponsorship, urgency, quick wins) and **ADKAR** for individual adoption, because the rep resistance is an individual-level problem (Desire and Knowledge gaps), not a process problem.

### Kotter Sequence (applied)

1. **Create urgency:** Tie the change to a concrete problem: forecast misses, deals lost in follow-up gaps, managers spending hours compiling pipeline reports. Use real numbers.
2. **Build a guiding coalition:** Include 2 to 3 respected reps (not just managers), one finance lead, one IT lead, and the sponsor.
3. **Form the vision:** "Your pipeline lives in one place, your 1:1s take less time, and you stop rebuilding spreadsheets every Monday."
4. **Communicate:** Repeat the same core message through managers, the coalition, and demos.
5. **Remove barriers:** Fix the top 10 rep complaints before go-live, not after.
6. **Quick wins:** Announce early results (e.g., "pipeline review prep dropped from 3 hours to 40 minutes").
7. **Consolidate:** Expand to advanced features only after basics are stable.
8. **Anchor:** Make CRM the official source in comp plans, forecast calls, and onboarding.

### ADKAR by Group

| Group | Awareness | Desire | Knowledge | Ability | Reinforcement |
|---|---|---|---|---|---|
| Reps | Why now, what's changing | **Biggest gap.** Show what's in it for them | Workflows, mobile use | Practice in sandbox with real deals | Manager coaching, retire spreadsheets |
| Managers | Their reporting changes | Less manual reporting | Dashboards, forecast views | Run a live pipeline review in CRM | Reviews run only from CRM |
| Finance | Report sources change | Cleaner forecasts | Field definitions, reports | Reconcile test data | Month-end uses CRM only |
| IT | Support and integration scope | Stable rollout | Admin, integration runbook | Dry runs, support playbook | Ongoing support model |

## 4. Stakeholder Map

| Stakeholder | Current stance | Influence | Target stance | Strategy |
|---|---|---|---|---|
| **Executive sponsor** (not named) | Unknown | Very high | Visible champion | Name one before kickoff. They should announce the change and set the expectation that CRM is the system of record |
| **Top-performing reps** (2 to 4) | Resistant | High (peer influence) | Advocates | Make them design partners. Their workflows shape the configuration |
| **Average reps** | Resistant | Low individually, high collectively | Compliant, then engaged | Remove friction, provide quick wins, avoid mandates without benefits |
| **Sales managers** | Mixed | High | Champions | Give them a stake: dashboards they need, coaching tools, clear rules for pipeline reviews |
| **Finance lead** | Likely supportive | Medium | Active supporter | Involve in field definitions and report design |
| **IT lead** | Neutral to supportive | Medium | Active supporter | Involve early on integrations and support capacity |
| **Resistant rep(s)** | Strongly resistant | Variable | Neutral at minimum | One-on-one conversations to understand specific objections. Don't debate in group settings |

**Engagement approach for resistors:** Ask what the spreadsheet does for them that the CRM doesn't. Each answer is a requirement. Some will be legitimate gaps that IT or the vendor needs to close, and fixing them turns resistors into allies.

## 5. Communication Plan

**Core message (all audiences):** "We're moving pipeline tracking into one shared system by March so that forecasts are accurate, reviews take less time, and no one loses a deal to a missed follow-up. Here's what changes for you, here's how we'll support you, and here's what we're listening for."

| Audience | Key message | Channel | Frequency | Owner |
|---|---|---|---|---|
| All sales | Why, what changes, timeline, what's not changing | Kickoff meeting led by sponsor | Once, then bi-weekly updates | Sponsor + change lead |
| Reps | "What's in it for me": time saved, fewer admin tasks | Demos, office hours, peer-led sessions | Weekly through go-live | Coalition reps |
| Reps (resistors) | Their concerns are heard and logged | 1:1 conversations | Within 2 weeks of announcement | Sales manager + change lead |
| Managers | Your new pipeline review format and what you stop doing | Manager briefing, playbook | Weekly manager huddle | Sales ops |
| Finance | Report sources, timing, definition changes | Working sessions, written definitions | Biweekly until go-live | Finance lead |
| IT | Integration status, support model, cutover plan | Project standup, runbook | Daily in final 2 weeks | IT lead |
| Leadership | Adoption metrics, risks, decisions needed | Dashboard + steering meeting | Biweekly | Change lead |

**Feedback loop:** Publish a "You said, we did" list every two weeks. Reps who see their complaints fixed are more likely to adopt.

**Message discipline:** Don't say "the spreadsheets are going away" until a retirement date is set and communicated. Vague threats create resentment, not adoption.

## 6. Training and Enablement Plan

Timeline assumes go-live is in early March. Adjust dates to your actual calendar.

| Phase | Timing | Activities | Audience |
|---|---|---|---|
| **Design** | Weeks -10 to -7 | Interview top reps and managers on spreadsheet workflows. Map requirements. Configure pipeline stages with reps. | Coalition reps, managers, sales ops |
| **Build** | Weeks -6 to -4 | Configure, integrate, migrate data (clean spreadsheets first). Set up reports for Finance. | IT, Finance, sales ops |
| **Pilot** | Weeks -4 to -2 | 5 to 10 reps and 1 to 2 managers use the system with real deals. Collect friction points. Fix top issues. | Pilot group |
| **Train** | Weeks -3 to -1 | Role-based sessions (30 to 45 min each), sandbox practice, quick-reference guide, short videos. Mandatory for managers. | All sales, Finance, IT support |
| **Go-live support** | Weeks 0 to 2 | Floor-walker or "CRM desk" in Slack/Teams, daily 15-minute huddles for first two weeks, fast-response issue queue | All |
| **Reinforce** | Weeks 3 to 12 | Manager coaching, advanced features (automation, forecasting), certification for power users | All, deeper for managers |

**Training design principles:**
- Train on real deals, not demo data. Reps who see their own pipeline in the system adopt faster.
- Train by role: reps learn logging and next steps; managers learn dashboards and review formats.
- Keep sessions short. Long generic trainings get skipped.
- Make the first day easy. The first experience is what determines whether reps give it a fair chance.

**Retirement of spreadsheets:** Set a date, typically two weeks after go-live. Migrate existing pipeline data before that date. Communicate the date at kickoff and remind weekly. Managers stop accepting spreadsheet-based pipeline in reviews after that date.

## 7. Success Metrics and Adoption Milestones

### Leading indicators (watch weekly)

| Metric | Target by Day 30 | Target by Day 90 |
|---|---|

[Output stopped at the token limit; raise AGENT_MAX_TOKENS.]