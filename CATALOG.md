# Agent catalog

Generated from the code by `python -m shared.catalog`; CI fails if it is out of date.

Every agent works on what you give it: pasted text or files in its workspace. Some can also read the public web, and some keep local state with their own tools (a few ship with sample data in place of a real system). None connects to your company's systems out of the box; that is a connector you add.

**Can touch** is what the agent's tools can do, taken from `shared/effects.py`: read or write files in its workspace, keep its own data file, ask the public web, or send something, which waits for a person. Every agent runs on one model from one vendor, set by `AGENT_MODEL`.

**Tested:** *evaluated* means graded on real cases for correctness on every change (see [evals/](evals/README.md)); *structural* means it loads, its tools are valid and handled, and its loop completes, also on every change.

## Product (18)

| Agent | What it does | Works with | Can touch | Tested |
|---|---|---|---|---|
| [prd_writer](product/prd_writer/) | Conducts an interview and produces a full Product Requirements Doc | your input + its own local tools | writes files | evaluated |
| [release_notes_writer](product/release_notes_writer/) | Converts commits and tickets into user-facing release notes | your input + its own local tools | reads files, writes files | evaluated |
| [roadmap_assistant](product/roadmap_assistant/) | Prioritizes backlog using RICE or Impact/Effort scoring | your input + its own local tools | reads files, writes files | evaluated |
| [sprint_retrospective](product/sprint_retrospective/) | Facilitates retros and tracks action items over time | your input (text or files) | reads files, writes files | evaluated |
| [user_story_generator](product/user_story_generator/) | Breaks epics into user stories with acceptance criteria and estimates | your input + its own local tools | writes files | evaluated |
| [ab_test_designer](product/ab_test_designer/) | Designs experiments, calculates sample sizes, interprets results | your input (text or files) | writes files | structural |
| [api_documentation_writer](product/api_documentation_writer/) | Generates clean API docs from specs or endpoint descriptions | your input (text or files) | reads files, writes files | structural |
| [competitor_intel](product/competitor_intel/) | Monitors competitor sites and surfaces strategic signals | your input + the public web + its own local tools | writes files, asks the web | structural |
| [design_critique](product/design_critique/) | Reviews UI designs against UX heuristics and accessibility standards | your input (text or files) | reads files, writes files | structural |
| [feature_flag_manager](product/feature_flag_manager/) | Tracks flags, rollout status, and recommends cleanup candidates | your input (text or files) | reads files, writes files | structural |
| [feedback_analyzer](product/feedback_analyzer/) | Clusters user feedback and surfaces top themes and pain points | your input + its own local tools | reads files, writes files | structural |
| [journey_map_creator](product/journey_map_creator/) | Builds end-to-end user journey maps with pain points and opportunities | your input (text or files) | reads files, writes files | structural |
| [launch_checklist](product/launch_checklist/) | Runs pre-launch quality gates and produces a go/no-go recommendation | your input (text or files) | reads files, writes files | structural |
| [localization_manager](product/localization_manager/) | Finds hardcoded strings in code you provide and plans translation work | your input (text or files) | reads files, writes files | structural |
| [nps_analyzer](product/nps_analyzer/) | Processes NPS responses and surfaces themes and action items | your input (text or files) | reads files, writes files | structural |
| [persona_builder](product/persona_builder/) | Creates detailed user personas from research data | your input (text or files) | reads files, writes files | structural |
| [pricing_strategy_advisor](product/pricing_strategy_advisor/) | Analyzes pricing models and recommends adjustments | your input + the public web | writes files, asks the web | structural |
| [tech_debt_tracker](product/tech_debt_tracker/) | Catalogs debt, estimates impact, and prioritizes paydown | your input (text or files) | reads files, writes files | structural |

## Operations and programme management (19)

| Agent | What it does | Works with | Can touch | Tested |
|---|---|---|---|---|
| [bid_compliance_checker](operations/bid_compliance_checker/) | Checks each tender requirement against a company's evidence and gives go, go with conditions or no-go, with what each gap costs and whether it closes before the deadline | your input (text or files) | reads files, writes files | evaluated |
| [change_management_planner](operations/change_management_planner/) | Plans org change with stakeholder comms and training plans | your input (text or files) | writes files | evaluated |
| [grant_justification_reviewer](operations/grant_justification_reviewer/) | Reviews the expense ledger of an awarded grant or contract before it is justified, and flags every line that cannot be justified and why | your input (text or files) | reads files, writes files | evaluated |
| [risk_register_manager](operations/risk_register_manager/) | Maintains a live risk register with scoring and mitigations | your input (text or files) | reads files, writes files | evaluated |
| [status_report](operations/status_report/) | Collects team updates and drafts weekly program status reports | your input + its own local tools | reads files, writes files | evaluated |
| [tender_requirements_reader](operations/tender_requirements_reader/) | Reads a public tender (pliego) and extracts every admission and solvency requirement with the exact sentence and page it comes from | your input (text or files) | reads files, writes files | evaluated |
| [audit_trail](operations/audit_trail/) | Logs key decisions and actions for compliance audits | your input (text or files) | reads files, writes files | structural |
| [budget_forecaster](operations/budget_forecaster/) | Projects spend vs budget and flags department variances | your input (text or files) | reads files, writes files | structural |
| [hiring_pipeline_tracker](operations/hiring_pipeline_tracker/) | Tracks candidates across stages and surfaces pipeline bottlenecks | your input (text or files) | reads files, writes files | structural |
| [incident_responder](operations/incident_responder/) | Guides triage, logs updates, and writes post-mortems | your input + its own local tools | writes files, keeps its own data file | structural |
| [kpi_monitor](operations/kpi_monitor/) | Flags metric anomalies and produces a colour-coded summary (sample metrics built in) | your input + its own local tools | writes files | structural |
| [meeting_scheduler](operations/meeting_scheduler/) | Proposes meeting slots and drafts agendas (sample calendar built in) | your input + its own local tools | writes files, sends, after a person approves | structural |
| [okr_tracker](operations/okr_tracker/) | Tracks OKR progress and flags at-risk objectives mid-quarter | your input (text or files) | reads files, writes files | structural |
| [onboarding_guide](operations/onboarding_guide/) | Walks new hires through week-by-week onboarding tasks | your input + the public web + its own local tools | reads files, writes files, keeps its own data file, asks the web | structural |
| [process_documentation_writer](operations/process_documentation_writer/) | Interviews teams and produces SOPs and process docs | your input (text or files) | writes files | structural |
| [procurement_assistant](operations/procurement_assistant/) | Manages RFPs, vendor comparisons, and purchase order workflows | your input (text or files) | reads files, writes files | structural |
| [resource_allocator](operations/resource_allocator/) | Matches team capacity to project demand and flags over-allocation | your input (text or files) | reads files, writes files | structural |
| [sla_monitor](operations/sla_monitor/) | Tracks SLA compliance and alerts on approaching breaches | your input (text or files) | reads files, writes files | structural |
| [vendor_tracker](operations/vendor_tracker/) | Keeps a local vendor list and flags upcoming renewals and SLA risks | your input + its own local tools | writes files, keeps its own data file | structural |

## Engineering (15)

| Agent | What it does | Works with | Can touch | Tested |
|---|---|---|---|---|
| [sprint_velocity_tracker](engineering/sprint_velocity_tracker/) | Tracks velocity trends and forecasts delivery dates | your input (text or files) | reads files, writes files | evaluated |
| [api_contract_tester](engineering/api_contract_tester/) | Checks API responses you provide against an OpenAPI spec | your input (text or files) | reads files, writes files | structural |
| [architecture_advisor](engineering/architecture_advisor/) | Reviews system designs for scalability and reliability | your input (text or files) | reads files, writes files | structural |
| [bug_triage](engineering/bug_triage/) | Classifies bugs by severity, assigns owners, and tracks fixes | your input (text or files) | reads files, writes files | structural |
| [code_reviewer](engineering/code_reviewer/) | Reviews PRs for bugs, security issues, and performance problems | your input (text or files) | reads files, writes files | structural |
| [db_query_optimizer](engineering/db_query_optimizer/) | Analyzes slow queries and recommends indexes and schema fixes | your input (text or files) | reads files, writes files | structural |
| [dependency_auditor](engineering/dependency_auditor/) | Scans packages for outdated versions and known CVEs | your input + the public web | reads files, writes files, asks the web | structural |
| [deployment_monitor](engineering/deployment_monitor/) | Reviews post-deploy metrics and recommends rollback or continue | your input (text or files) | reads files, writes files | structural |
| [documentation_generator](engineering/documentation_generator/) | Generates docstrings, READMEs, and architecture decision records | your input (text or files) | reads files, writes files | structural |
| [feature_branch_manager](engineering/feature_branch_manager/) | Flags stale branches and assesses merge readiness | your input (text or files) | reads files, writes files | structural |
| [infra_cost_analyzer](engineering/infra_cost_analyzer/) | Reviews cloud spend and recommends rightsizing and savings | your input (text or files) | reads files, writes files | structural |
| [oncall_handoff_writer](engineering/oncall_handoff_writer/) | Generates structured on-call handoff notes from incident logs | your input (text or files) | reads files, writes files | structural |
| [performance_profiler](engineering/performance_profiler/) | Reads profiling output and recommends targeted optimisations | your input (text or files) | reads files, writes files | structural |
| [security_scanner](engineering/security_scanner/) | Flags OWASP Top 10 vulnerabilities in code | your input (text or files) | reads files, writes files | structural |
| [test_case_generator](engineering/test_case_generator/) | Writes unit and integration tests from specs or function signatures | your input (text or files) | reads files, writes files | structural |

## Data and analytics (15)

| Agent | What it does | Works with | Can touch | Tested |
|---|---|---|---|---|
| [ab_test_analyzer](data/ab_test_analyzer/) | Calculates significance and produces ship/no-ship recommendations | your input (text or files) | reads files, writes files | structural |
| [churn_analysis](data/churn_analysis/) | Models churn drivers and surfaces leading indicators | your input (text or files) | reads files, writes files | structural |
| [cohort_analysis](data/cohort_analysis/) | Builds retention and engagement cohort reports | your input (text or files) | reads files, writes files | structural |
| [customer_segmentation](data/customer_segmentation/) | Clusters customers by behavior and labels each segment | your input (text or files) | reads files, writes files | structural |
| [dashboard_builder](data/dashboard_builder/) | Designs metric dashboards from business questions and data | your input (text or files) | reads files, writes files | structural |
| [data_dictionary_writer](data/data_dictionary_writer/) | Generates human-readable data dictionaries from schemas | your input (text or files) | reads files, writes files | structural |
| [data_governance](data/data_governance/) | Tags PII, enforces access policies, and documents lineage | your input (text or files) | reads files, writes files | structural |
| [data_quality_monitor](data/data_quality_monitor/) | Checks a dataset you provide for nulls, outliers, duplicates and schema drift | your input (text or files) | reads files, writes files | structural |
| [etl_pipeline_monitor](data/etl_pipeline_monitor/) | Reviews pipeline run logs for failures, delays and anomalies | your input (text or files) | reads files, writes files | structural |
| [event_tracking_auditor](data/event_tracking_auditor/) | Audits an analytics event taxonomy for gaps and naming issues | your input (text or files) | reads files, writes files | structural |
| [executive_report_writer](data/executive_report_writer/) | Turns raw metrics into narrative executive summaries | your input (text or files) | reads files, writes files | structural |
| [forecasting_agent](data/forecasting_agent/) | Builds time-series forecasts with confidence intervals | your input (text or files) | reads files, writes files | structural |
| [insight_narrator](data/insight_narrator/) | Takes a chart or table and writes a plain-language business story | your input (text or files) | reads files, writes files | structural |
| [ml_model_monitor](data/ml_model_monitor/) | Tracks model performance drift and triggers retraining alerts | your input (text or files) | reads files, writes files | structural |
| [sql_query_writer](data/sql_query_writer/) | Converts natural language questions into optimized SQL | your input (text or files) | reads files, writes files | structural |

## Sales (15)

| Agent | What it does | Works with | Can touch | Tested |
|---|---|---|---|---|
| [call_prep](sales/call_prep/) | Researches prospects and preps talking points before calls | your input + the public web | writes files, asks the web | structural |
| [churn_predictor](sales/churn_predictor/) | Flags at-risk accounts from usage and engagement data you provide | your input (text or files) | reads files, writes files | structural |
| [commission_calculator](sales/commission_calculator/) | Computes commissions, SPIFs, and quota attainment per rep | your input (text or files) | reads files, writes files | structural |
| [contract_redline_reviewer](sales/contract_redline_reviewer/) | Flags non-standard clauses and summarizes redline deltas | your input (text or files) | reads files, writes files | structural |
| [crm_hygiene](sales/crm_hygiene/) | Audits a CRM export for missing fields, duplicates and stale records | your input (text or files) | reads files, writes files | structural |
| [deal_coach](sales/deal_coach/) | Reviews deal health and recommends next best actions | your input (text or files) | reads files, writes files | structural |
| [follow_up_automator](sales/follow_up_automator/) | Drafts post-call follow-ups and multi-touch sequences | your input (text or files) | writes files | structural |
| [lead_qualifier](sales/lead_qualifier/) | Scores inbound leads against ICP criteria and routes to reps | your input + the public web | reads files, writes files, asks the web | structural |
| [outreach_writer](sales/outreach_writer/) | Writes personalized cold emails and LinkedIn messages | your input + the public web | writes files, asks the web | structural |
| [pipeline_forecaster](sales/pipeline_forecaster/) | Predicts close probability and projects monthly revenue | your input (text or files) | reads files, writes files | structural |
| [proposal_writer](sales/proposal_writer/) | Drafts customized sales proposals from templates and deal context | your input (text or files) | reads files, writes files | structural |
| [sales_playbook_builder](sales/sales_playbook_builder/) | Creates battle cards, objection handlers, and qualification guides | your input + the public web | reads files, writes files, asks the web | structural |
| [territory_planner](sales/territory_planner/) | Designs balanced territories based on revenue potential | your input (text or files) | reads files, writes files | structural |
| [upsell_finder](sales/upsell_finder/) | Finds expansion and upsell opportunities in customer data you provide | your input (text or files) | reads files, writes files | structural |
| [win_loss_analyzer](sales/win_loss_analyzer/) | Analyzes won/lost deals to surface patterns and coaching insights | your input (text or files) | reads files, writes files | structural |

## Marketing (15)

| Agent | What it does | Works with | Can touch | Tested |
|---|---|---|---|---|
| [ad_copy_generator](marketing/ad_copy_generator/) | Writes A/B ad copy variants for Google, Meta, and LinkedIn | your input (text or files) | writes files | structural |
| [attribution_analyzer](marketing/attribution_analyzer/) | Maps touchpoints to revenue and scores channel contribution | your input (text or files) | reads files, writes files | structural |
| [brand_voice_checker](marketing/brand_voice_checker/) | Reviews content against brand guidelines and flags off-brand language | your input (text or files) | reads files, writes files | structural |
| [campaign_performance_analyst](marketing/campaign_performance_analyst/) | Surfaces over/underperforming campaigns and reallocates budget | your input (text or files) | reads files, writes files | structural |
| [content_calendar_planner](marketing/content_calendar_planner/) | Builds monthly content calendars aligned to campaigns and launches | your input (text or files) | writes files | structural |
| [content_repurposer](marketing/content_repurposer/) | Turns one blog post into LinkedIn, tweets, email, and video script | your input (text or files) | reads files, writes files | structural |
| [email_copywriter](marketing/email_copywriter/) | Writes subject lines, body copy, and CTAs for marketing emails | your input (text or files) | writes files | structural |
| [event_promotion](marketing/event_promotion/) | Plans and executes promotional campaigns for webinars and events | your input (text or files) | writes files | structural |
| [influencer_researcher](marketing/influencer_researcher/) | Finds and scores influencers by niche, audience, and engagement | your input + the public web | writes files, asks the web | structural |
| [landing_page_optimizer](marketing/landing_page_optimizer/) | Reviews landing pages and suggests CRO improvements | your input + the public web | writes files, asks the web | structural |
| [lead_magnet_creator](marketing/lead_magnet_creator/) | Designs and writes guides, checklists, and templates | your input (text or files) | writes files | structural |
| [market_research](marketing/market_research/) | Researches TAM, SAM, SOM, and buyer trends for a target market | your input + the public web | writes files, asks the web | structural |
| [newsletter_writer](marketing/newsletter_writer/) | Writes weekly newsletters with subject line variants | your input (text or files) | writes files | structural |
| [seo_optimizer](marketing/seo_optimizer/) | Audits pages for SEO issues and improves meta copy and keywords | your input + the public web | writes files, asks the web | structural |
| [social_listening](marketing/social_listening/) | Monitors brand mentions and competitor buzz across social channels | your input + the public web | writes files, asks the web | structural |

## Personal productivity (14)

| Agent | What it does | Works with | Can touch | Tested |
|---|---|---|---|---|
| [meeting_note_taker](personal/meeting_note_taker/) | Turns transcripts into summaries, decisions, and action items | your input + its own local tools | reads files, writes files | evaluated |
| [budget_tracker](personal/budget_tracker/) | Categorizes spending, tracks budgets, and flags overruns | your input (text or files) | reads files, writes files | structural |
| [daily_brief](personal/daily_brief/) | Compiles calendar, tasks, and news into a morning digest | your input + the public web + its own local tools | writes files, asks the web | structural |
| [document_summarizer](personal/document_summarizer/) | Reads long PDFs and reports and extracts key points | your input (text or files) | reads files, writes files | structural |
| [email_triage](personal/email_triage/) | Sorts inbox, flags urgent emails, and drafts routine replies | your input (text or files) | reads files, writes files | structural |
| [habit_tracker](personal/habit_tracker/) | Logs habits, tracks streaks, and provides motivational coaching | your input + its own local tools | keeps its own data file | structural |
| [health_wellness_coach](personal/health_wellness_coach/) | Tracks workouts, nutrition, sleep, and gives wellness tips | your input (text or files) | reads files, writes files | structural |
| [job_application_tracker](personal/job_application_tracker/) | Tracks applications, deadlines, and interview prep notes | your input + the public web | reads files, writes files, asks the web | structural |
| [learning_assistant](personal/learning_assistant/) | Creates study plans, quizzes, and tracks learning progress | your input + the public web | writes files, asks the web | structural |
| [news_summarizer](personal/news_summarizer/) | Curates and summarizes news by topic into a daily digest | your input + the public web | writes files, asks the web | structural |
| [personal_finance_advisor](personal/personal_finance_advisor/) | Analyzes spending and suggests savings and investment strategies | your input (text or files) | reads files, writes files | structural |
| [research_assistant](personal/research_assistant/) | Searches the web and synthesizes structured research reports | your input + the public web | writes files, asks the web | structural |
| [social_media_manager](personal/social_media_manager/) | Drafts posts, plans content calendars, and tracks engagement | your input (text or files) | writes files | structural |
| [travel_planner](personal/travel_planner/) | Finds flights, hotels, and builds day-by-day itineraries | your input + the public web | writes files, asks the web | structural |
