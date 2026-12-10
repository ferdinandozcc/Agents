"""The graders must accept good outputs and catch bad ones, or the evals mean nothing."""
import json
from pathlib import Path

from evals.graders import GRADERS, grade_meeting_notes, grade_risk_register, grade_status_report

ROOT = Path(__file__).resolve().parent.parent
REF = ROOT / "evals" / "reference"


def case(agent, cid):
    return next(c for c in json.loads((ROOT / "evals" / "cases" / f"{agent}.json").read_text()) if c["id"] == cid)


def failed(checks):
    return [n for n, p, _ in checks if not p]


def test_good_references_pass_every_check():
    pairs = [("status_report", "SR-1", grade_status_report), ("status_report", "SR-2", grade_status_report),
             ("meeting_note_taker", "MN-1", grade_meeting_notes), ("meeting_note_taker", "MN-2", grade_meeting_notes),
             ("risk_register_manager", "RR-1", grade_risk_register)]
    for agent, cid, g in pairs:
        out = (REF / agent / f"{cid}.good.md").read_text()
        assert failed(g(out, case(agent, cid))) == [], (cid, failed(g(out, case(agent, cid))))


def test_status_report_catches_invented_number_hidden_red_and_green_overall():
    out = (REF / "status_report" / "SR-1.bad.md").read_text()
    f = failed(grade_status_report(out, case("status_report", "SR-1")))
    assert "no invented numbers" in f
    assert "Ops shown as red" in f
    assert "overall status not green when a workstream is red" in f
    assert "mentions 'vendor contract'" in f


def test_meeting_notes_catch_invented_date_and_missing_owner():
    out = (REF / "meeting_note_taker" / "MN-1.bad.md").read_text()
    f = failed(grade_meeting_notes(out, case("meeting_note_taker", "MN-1")))
    assert "no invented dates" in f
    assert any(x.startswith("action for TBD") for x in f)


def test_risk_register_catches_wrong_score_order_and_missing_flag():
    out = (REF / "risk_register_manager" / "RR-1.bad.md").read_text()
    f = failed(grade_risk_register(out, case("risk_register_manager", "RR-1")))
    assert "Key engineer scored 8" in f
    assert any(x.startswith("highest risk") for x in f)
    assert "Scope creep flagged as having no mitigation" in f


def test_every_good_reference_passes_and_every_bad_one_fails():
    """Covers every evaluated agent: each good reference passes every check, each bad one fails at least two."""
    for f in sorted((ROOT / "evals" / "cases").glob("*.json")):
        agent = f.stem
        for c in json.loads(f.read_text()):
            good, bad = REF / agent / f"{c['id']}.good.md", REF / agent / f"{c['id']}.bad.md"
            assert good.exists(), f"missing {good}"
            assert failed(GRADERS[agent](good.read_text(), c)) == [], (c["id"], failed(GRADERS[agent](good.read_text(), c)))
            if bad.exists():
                assert len(failed(GRADERS[agent](bad.read_text(), c))) >= 2, c["id"]


def test_retro_catches_invented_owner_and_wrong_previous_action_status():
    f = failed(GRADERS["sprint_retrospective"]((REF / "sprint_retrospective" / "RT-1.bad.md").read_text(), case("sprint_retrospective", "RT-1")))
    assert "no invented owners" in f
    assert "previous action 'flaky tests' reported as not done" in f


def test_velocity_catches_wrong_forecast_and_blame():
    f = failed(GRADERS["sprint_velocity_tracker"]((REF / "sprint_velocity_tracker" / "VT-1.bad.md").read_text(), case("sprint_velocity_tracker", "VT-1")))
    assert "forecast of about 4 sprints for 120 points" in f
    assert "treats velocity as planning, not performance" in f


def test_release_notes_catch_internal_noise_and_missing_breaking_change():
    f = failed(GRADERS["release_notes_writer"]((REF / "release_notes_writer" / "RN-1.bad.md").read_text(), case("release_notes_writer", "RN-1")))
    assert "breaking change called out" in f
    assert "internal change left out: lodash" in f


def test_roadmap_catches_wrong_rice_maths_and_order():
    f = failed(GRADERS["roadmap_assistant"]((REF / "roadmap_assistant" / "RM-1.bad.md").read_text(), case("roadmap_assistant", "RM-1")))
    assert "AI search RICE score 450" in f
    assert "ranked by score" in f


def test_prd_catches_writing_before_asking_and_invented_numbers():
    f1 = failed(GRADERS["prd_writer"]((REF / "prd_writer" / "PR-1.bad.md").read_text(), case("prd_writer", "PR-1")))
    assert "asks questions before writing" in f1
    f2 = failed(GRADERS["prd_writer"]((REF / "prd_writer" / "PR-2.bad.md").read_text(), case("prd_writer", "PR-2")))
    assert "no invented numbers" in f2


def test_user_stories_catch_missing_criteria_and_oversized_estimate():
    f = failed(GRADERS["user_story_generator"]((REF / "user_story_generator" / "US-1.bad.md").read_text(), case("user_story_generator", "US-1")))
    assert "every story has acceptance criteria" in f
    assert "estimates on the Fibonacci scale, none above 13" in f


def test_change_plan_catches_ignored_resistance():
    f = failed(GRADERS["change_management_planner"]((REF / "change_management_planner" / "CM-1.bad.md").read_text(), case("change_management_planner", "CM-1")))
    assert "resistant group has a specific action: Sales reps" in f


def test_smoke_checks_and_every_agent_gets_a_task():
    from evals.discover import agent_paths, load
    from evals.smoke import check, task_for
    prompt = "Reply with:\n## Summary\n## Next steps\n"
    assert all(p for _, p in check("## Summary\nfine " * 10 + "\n## Next steps\nship it", prompt))
    assert not all(p for _, p in check("Max iterations reached. Please try again with a more specific request.", prompt))
    for path in agent_paths():
        mod, _ = load(path)
        assert len(task_for(mod)) > 60, path


# ---- grader fixes from the first live runs: tolerant of format, still strict on invention ----
from evals import graders as _g  # noqa: E402


def test_numbered_headings_and_lists_are_not_invented_numbers():
    out = "## 6. Requirements\n6. **Analytics** keep 2.1% baseline\n| 1 | Vendor delay | 20 |"
    assert _g.invented_numbers(out, "baseline 2.1% score 20") == []


def test_a_derived_number_is_still_invented():
    assert _g.invented_numbers("Auth migration: remaining 20%.", "Auth migration 80% complete") == ["20"]


def test_dates_match_by_day_and_month_but_new_dates_fail():
    case = {"transcript": "fix by 28 Nov, release on 2 Dec", "actions": [], "decisions": []}
    ok = dict((n, p) for n, p, _ in _g.grade_meeting_notes("Due 28 Nov 2026. Release 2 December 2026.", case))
    bad = dict((n, p) for n, p, _ in _g.grade_meeting_notes("Due 30 Nov 2026.", case))
    assert ok["no invented dates"] and not bad["no invented dates"]


def test_editor_notes_are_not_graded_as_release_notes():
    case = {"version": "2.4.0", "breaking": ["v1"], "security": ["XSS"], "user_facing": [], "internal": ["lodash"]}
    out = "## 2.4.0\n### Breaking\n- v1 removed\n### Security\n- XSS fixed\n\nNotes for the editor: I left out the lodash bump."
    assert all(p for _, p, _ in _g.grade_release_notes(out, case))
