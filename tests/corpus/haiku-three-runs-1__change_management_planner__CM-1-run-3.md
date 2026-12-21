# CRM Rollout Change Plan: Sales Team, March Go-Live

## 0. Assumptions to confirm

I've made some assumptions to build this plan. Please correct any that are wrong:

- **Team size:** roughly 50 to 150 sales reps, 5 to 15 managers, a small finance team, and a small IT team supporting the rollout.
- **Go-live:** a single cutover in March, not phased by region or product.
- **Current state:** sales pipeline, forecasts, and account notes live in spreadsheets, and some data needs migration.
- **Executive sponsor:** a named VP or CRO is willing to visibly own the change.
- **Timeline anchor:** I've used "T-minus" weeks counted back from the March go-live date, so you can map them to real dates.

---

## 1. Change impact assessment

| Group | What changes for them | Impact | Biggest risk |
|---|---|---|---|
| **Sales reps** | Daily pipeline updates, activity logging, and account notes move from spreadsheets into the CRM. Their personal workflows change. | **High** | Low adoption. Data stays in spreadsheets, and the CRM becomes a compliance chore. |
| **Sales managers** | Pipeline reviews, coaching, and forecast calls run from CRM data instead of rep spreadsheets. They must enforce usage. | **High** | Managers keep asking reps for spreadsheet updates, which signals the old system still matters. |
| **Finance** | Forecast source changes. Stage definitions, revenue recognition fields, and reporting shift. | **Medium-High** | Forecast numbers don't reconcile in the first close cycle. Trust in the new data drops. |
| **IT** | Integrations (email, calendar, ERP, billing), SSO, data migration, access provisioning, and first-line support. | **Medium** | Integration or data quality problems on go-live day, with no support path defined. |

---

## 2. Stakeholder map

Stakeholders are placed by their current position on the change, with the desired position in parentheses.

**Sales reps (largest group; most resistance)**
- **Resistors:** veteran reps with personal spreadsheet systems that work for them, and reps who see the CRM as "management surveillance." They are often your top performers, so their resistance spreads.
- **Neutral:** most of the team. They'll follow the lead of top performers and managers.
- **Supporters:** newer reps who struggled to stay organized and see the CRM as help.

**Sales managers**
- **Supporters (conditional):** managers who want better forecast visibility.
- **Neutral/resistant:** managers who rely on personal relationships and "gut feel" forecasts, or who avoid conflict with their reps.
- *Key risk:* managers who still accept spreadsheets in their 1:1s and forecast calls.

**Finance**
- **Supporters:** the finance lead who has been asking for cleaner pipeline data.
- **Neutral:** analysts who worry about reconciliation work during the transition.

**IT**
- **Supporters:** the project team and the integration lead.
- **Neutral:** support desk and security, who need clear ownership and handoffs.

**Leadership**
- **Sponsor (must be visible):** the exec sponsor must personally use the CRM in forecast calls and stop accepting spreadsheet forecasts.

**Action:** Name the top 5 to 8 influential reps (regardless of formal title) and get them into the design process early. Turning a resistor into a co-designer is the most effective move in this plan.

---

## 3. Why reps are resisting spreadsheets

"They like their spreadsheets" is usually a symptom. Before you respond, diagnose which of these is driving it, using ADKAR:

| ADKAR element | Likely reason reps resist | Test to confirm |
|---|---|---|
| **Awareness** | They don't understand why the change is happening or what's wrong with the current system. | Ask: "What problem would the CRM solve for you?" If the answer is blank, this is the gap. |
| **Desire** | Spreadsheets are fast and personal. They feel the CRM adds clicks with no personal payoff. "What's in it for me?" is unanswered. | Ask: "What do you lose if we switch?" |
| **Knowledge** | They don't know how to do the new workflow, or they were never shown it. | Ask them to walk you through a deal in the CRM. |
| **Ability** | The CRM is slow, has too many required fields, or doesn't work on mobile. Their spreadsheet is faster. | Time a common task in both systems. |
| **Reinforcement** | Nothing happens when they don't use the CRM, and their spreadsheet is still accepted in reviews. | Check whether any manager has rejected a spreadsheet forecast. |

**Most likely finding:** Desire and Reinforcement, not Knowledge. Reps resist when the CRM gives them no personal benefit and the old way still works without consequence. Training alone won't fix that.

**Tactics to address it:**
- **Let reps co-design the configuration.** Take the fields and views they use in their spreadsheets and build them into the CRM. Every rep should see at least one feature that solves a problem they already have, such as a pipeline view they like or email logging that saves time.
- **Remove the double-entry burden.** Don't run two systems indefinitely. Set a retirement date for the spreadsheets, and let the CRM handle the data they currently track manually.
- **Give reps something they keep.** Offer a personal dashboard or mobile view that is more useful than their spreadsheet.
- **Acknowledge the loss.** Name what they'll miss, such as the flexibility and control of their own system, and explain how the CRM addresses those needs or what the trade-off is. Don't pretend the change is costless.
- **Make the spreadsheet a non-option at the right moments.** Pipeline reviews and forecast calls run only from the CRM after the cutover date.

---

## 4. Roadmap: Kotter's 8 steps mapped to the timeline

| Kotter step | Timing | Key actions |
|---|---|---|
| **1. Create urgency** | T-10 | Share the business case: forecast accuracy problems, lost deals, manual reporting hours. Use real examples from the current spreadsheet process. |
| **2. Build a guiding coalition** | T-10 | Form a group with the exec sponsor, a sales manager champion, a top rep champion, a finance lead, and an IT lead. |
| **3. Form a strategic vision** | T-9 | One-page vision: "One source of truth for every deal, with less admin for reps and reliable forecasts for leadership." |
| **4. Enlist a volunteer army** | T-8 to T-5 | Recruit 8 to 12 rep champions (one per 10 to 15 reps), at least half of them skeptics. Train them first. |
| **5. Enable action / remove barriers** | T-6 to T-2 | Co-design sessions, fix the top usability pain points, finalize integrations and migration, and remove the "required field" friction that reps hate. |
| **6. Generate short-term wins** | Go-live to +4 weeks | Celebrate early wins: first full pipeline review from CRM, a rep who closed a deal faster using CRM alerts, finance reconciling without manual work. |
| **7. Sustain acceleration** | +4 to +10 weeks | Retire spreadsheets on a fixed date. Make CRM the only source for forecast calls. Fix issues quickly and publicly. |
| **8. Institute change** | +10 weeks onward | Add CRM usage to manager scorecards and onboarding. Retire the old process in writing. Review adoption monthly. |

### Week-by-week sprint view (counted back from March go-live)

- **T-10 to T-8:** Sponsor alignment, impact assessment (done in this plan), champion selection, leadership message.
- **T-7 to T-5:** Rep co-design sessions (3 sessions of 60 min), data migration mapping, integration build begins, finance defines stage and forecast definitions.
- **T-4 to T-3:** Build and test. Pilot with champions and 1 or 2 volunteer teams. Fix the top 10 usability issues from the pilot.
- **T-2:** Manager training, rep training, and go/no-go decision.
- **T-1:** Cutover prep, data migration final run, support model live, announce spreadsheet retirement date.
- **Go-live week:** Hypercare, daily standup for issues, champions on call.
- **+1 to +12 weeks:** Reinforcement and adoption tracking (see Section 7).

---

## 5. Communication plan

**Principles:** Managers deliver the "why" to their teams, not HR or IT. Use two-way channels. Be specific about dates and what goes away. Repeat the key messages often.

| Audience | Key message | Sender | Channel | Frequency |
|---|---|---|---|---|
| **All sales reps** | "We're moving to one system so you spend less time on admin and leadership can back your deals. Here's what changes, what goes away, and how we'll help." | Exec sponsor (launch), then their manager | Kickoff meeting, short video

[Output stopped at the token limit; raise AGENT_MAX_TOKENS.]