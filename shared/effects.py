"""
shared/effects.py
What each tool does to the world, kept in code and never sent to the model.

The loop reads this before it runs a tool. A tool whose effect is "external" is held for a person
(shared/approvals.py). A tool that is not listed here is treated as external, so forgetting to list a
new tool holds it instead of letting it through. A test fails until every tool an agent declares is listed.

The effect is not part of the tool definition on purpose: that dict goes to the API as it is.
"""
from __future__ import annotations

NONE = "none"          # computes, or returns sample data or the agent's own saved state
READ = "read"          # reads a file in the workspace
WRITE = "write"        # writes a file in the workspace
STATE = "state"        # writes the agent's own data file, at a path the code fixes
NETWORK = "network"    # asks the internet a question; the question itself leaves (see SECURITY.md)
EXTERNAL = "external"  # reaches a person or a system outside: held until a person approves

KINDS = (NONE, READ, WRITE, STATE, NETWORK, EXTERNAL)

EFFECTS: dict[str, str] = {
    # shared tools
    "get_current_time": NONE,
    "read_file": READ,
    "write_file": WRITE,
    "fetch_url": NETWORK,
    "web_search": NETWORK,
    "search_web": NETWORK,
    # agent tools
    "analyze_sentiment": NONE,
    "check_renewal_alerts": NONE,
    "cluster_feedback": NONE,
    "collect_team_updates": NONE,
    "detect_anomaly": NONE,
    "draft_agenda": NONE,
    "estimate_story_points": NONE,
    "extract_action_items": NONE,
    "fetch_metrics": NONE,
    "find_available_slots": NONE,
    "get_briefing_topics": NONE,
    "get_competitors": NONE,
    "get_habits": NONE,
    "get_onboarding_plan": NONE,
    "get_prd_template": NONE,
    "get_vendors": NONE,
    "parse_commits": NONE,
    "score_backlog_items": NONE,
    "save_intel_report": WRITE,
    "add_habit": STATE,
    "add_vendor": STATE,
    "declare_incident": STATE,
    "log_habit": STATE,
    "log_incident_update": STATE,
    "mark_task_complete": STATE,
    "resolve_incident": STATE,
    "send_calendar_invite": EXTERNAL,
    "deliver_file": EXTERNAL,
}

# External actions that only code asks for. No agent declares them, so no model can call them.
CODE_ONLY: tuple[str, ...] = ("deliver_file",)

# Which agents may declare each external tool. A test compares this with the catalog, both ways.
OWNERS: dict[str, tuple[str, ...]] = {
    "send_calendar_invite": ("meeting_scheduler",),
}


def effect_of(tool_name: str) -> str:
    """The tool's effect. An unlisted tool, or a listed one with a value that isn't a kind, is external."""
    effect = EFFECTS.get(tool_name, EXTERNAL)
    return effect if effect in KINDS else EXTERNAL
