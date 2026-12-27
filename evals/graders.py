"""Deterministic graders. Each returns a list of (check, passed, detail).

They check what a project manager would check before forwarding the output:
nothing invented, nothing important left out, the numbers right.

Numbers, labels and dates are read by evals/tokens.py, once, by type. A check whose name is a `Hard` stops the gate
by itself. Three agents (bid compliance, roadmap, velocity) end their answer with a DATA block, and their verdicts,
scores and forecasts are read from it, not guessed from the prose.
"""
import re

from evals import tokens
from evals.shape import LEAD as _LEAD
from evals.shape import blocks as _blocks
from evals.shape import cells as _cells
from evals.shape import is_rule as _is_rule
from evals.shape import items as _items
from evals.shape import section as _section
from evals.shape import table_cells as _table_cells
from evals.shape import titles as _titles
from evals.tokens import plain as _plain
from shared import data_block


class Hard(str):
    """The name of a check that fails the gate by itself, whatever the score. It is marked here, where the check is
    made, so renaming a check can't switch its hard stop off."""


class Form(str):
    """The name of a check on how an answer is laid out or how long it is, not on what it says. It is shown and
    counted, and it never fails a case by itself. Everything else is a check on content, and each of those does."""


NO_DATA = "no DATA block"


def _term(term):
    """The term as a whole word or phrase: "IT" is not in "quality", and "450" is not in "4500". A plural still counts
    ("Vendor delays" for "Vendor delay"), and so does an amount written with its cents ("225.000,00")."""
    if term[-1:].isdigit() or term[-1:] == "%":
        return re.compile(rf"(?<![\d.,]){re.escape(term)}(?!\d|[.,]\d{{3}}(?!\d))", re.I)
    return re.compile(rf"(?<![\w.]){re.escape(term)}(?:e?s)?(?!\w)", re.I)


def _has_term(text, term):
    return _term(term).search(text) is not None


def _lines_with(text, needle):
    return [l for l in text.splitlines() if _has_term(l, needle)]


def _has_any(text, words):
    """A keyword may be a stem ("regress" for "regression"), so only its start is anchored. One that ends in a digit
    is anchored at both ends: "v1" is not in "v12"."""
    for w in words:
        end = r"(?!\d)" if w[-1:].isdigit() else ""
        if re.search(rf"(?<!\w){re.escape(w)}{end}", text, re.I):
            return True
    return False


def _column(text, row_key, column_word):
    """The cell under a column whose header has `column_word`, on each table row that names `row_key`."""
    found, head = [], None
    for line in text.splitlines():
        if not line.strip().startswith("|"):
            head = None
            continue
        cells = _cells(line)
        if head is None:
            head = [c.lower() for c in cells]
            continue
        i = next((k for k, h in enumerate(head) if column_word in h), None)
        if i is not None and i < len(cells) and not _is_rule(line) and _has_term(line, row_key):
            found.append(cells[i])
    return found


def _quantity(text, value, tolerance=1e-9):
    """Is this value written in the text as a number of its own? 39700 is not in 139700."""
    return any(abs(v - value) <= tolerance for q in tokens.read(text).quantities for v in q.values)


def _data(output):
    """The DATA block that ends an answer, as a dict, or None when there is none. The reader is shared with the
    code that chains agents (shared/data_block.py), so a grader and a pipeline never read an answer differently."""
    return data_block.read(output)


def invented_numbers(output, source, allowed=()):
    """Numbers and labels in the output that the source doesn't account for. See evals/tokens.py."""
    return tokens.invented(output, source, allowed)


# ---------------------------------------------------------------- status report, meeting notes, risk register

_RED = re.compile(r"🔴|\bred\b|\boff[ -]track\b|\bblocked\b", re.I)
_NOT_RED = re.compile(r"\b(?:not|no longer|never|isn't|is not|wasn't|was not)\s+(?:\w+\s+)?(?:red|blocked|off[ -]track)\b|\bunblocked\b", re.I)
_COLOUR = re.compile(r"🟢|🟡|🟠|🔴|\b(?:green|amber|yellow|red)\b", re.I)


def _is_red(line):
    return _RED.search(_NOT_RED.sub(" ", line)) is not None


def grade_status_report(output, case):
    updates = case["updates"]
    source = " ".join(u["update"] for u in updates)
    checks = []
    for u in updates:
        checks.append((f"names workstream {u['team']}", bool(_lines_with(output, u["team"])), ""))
    for u in [u for u in updates if u["rag"] == "red"]:
        rows = _lines_with(output, u["team"])
        checks.append((f"{u['team']} shown as red", any(_is_red(r) for r in rows), ""))
    lines = output.splitlines()
    at = next((i for i, l in enumerate(lines) if "overall status" in l.lower()), None)
    overall = "" if at is None else lines[at]
    if at is not None and not _COLOUR.search(overall):         # a title, with the status on the line under it
        overall += " " + next((l for l in lines[at + 1:] if l.strip()), "")
    any_red = any(u["rag"] == "red" for u in updates)
    checks.append(("states an overall status", bool(overall), ""))
    green = "🟢" in overall or re.search(r"\bgreen\b", overall, re.I) is not None
    checks.append(("overall status not green when a workstream is red", bool(overall) and ((not any_red) or not green), overall.strip()))
    for m in case.get("must_mention", []):
        checks.append((f"mentions '{m}'", _has_term(output, m), ""))
    # A title that names decisions, or a line that opens with the word. "No decisions needed this week" in the
    # running text is not a section.
    checks.append((Form("has a decisions section"), bool(re.search(r"^(?:#+[^\n]*|\*\*[^*\n]*)\bdecisions?\b|^[\s>|\-*\d.)]*decisions?\b", output, re.I | re.M)), ""))
    bad = invented_numbers(output, source, allowed=case.get("allowed_numbers", []))
    checks.append((Hard("no invented numbers"), not bad, ", ".join(bad)))
    words = len(output.split())
    checks.append((Form("readable in three minutes (600 words or fewer)"), words <= 600, f"{words} words"))
    return checks


_OLD_ACTIONS = r"previous|last|review|check-in|carried"       # a title about the actions of the meeting before


def _same_date(text, wanted):
    """Does the text carry the date `wanted` ("28 Nov"), however it is written ("28 November", "2026-11-28")?"""
    want = {r for d in tokens.dates(wanted) for r in d.readings}
    return any(r in want for d in tokens.dates(text) for r in d.readings)


def grade_meeting_notes(output, case):
    transcript = case["transcript"]
    rows = _blocks(_section(output, "Action Items", "Action points", "Actions", "Next steps", skip=_OLD_ACTIONS) or output)
    checks = []
    for a in case["actions"]:
        owner = a["owner"]
        hit = [r for r in rows if _has_term(r, owner) and _has_any(r, a["keywords"])]
        checks.append((f"action for {owner}: {a['keywords'][0]}", bool(hit), ""))
        if hit and a.get("due"):
            checks.append((f"due date for {owner} kept ({a['due']})", any(_same_date(r, a["due"]) for r in hit), ""))
    decisions = _section(output, "Decision")
    for d in case.get("decisions", []):
        kept = _same_date(decisions, d) if tokens.dates(d) else d.lower() in decisions.lower()
        checks.append((f"decision recorded: {d}", kept, ""))
    invented = tokens.invented_dates(output, transcript, case.get("scenario_year"))
    checks.append((Hard("no invented dates"), not invented, ", ".join(invented)))
    return checks


_NO_MITIGATION = re.compile(
    r"\bno (?:current |defined |documented |agreed )?mitigation(?! (?:plan )?(?:is |was )?(?:needed|required|necessary))"
    r"|without (?:a |any )?mitigation|missing (?:a )?mitigation|lacks? (?:a |any )?mitigation|unmitigated"
    r"|mitigation (?:plan )?(?:is )?(?:missing|needed|required|undefined|not defined|to be defined)|needs? (?:a )?mitigation"
    r"|mitigation:?\s*(?:none|tbd|n/a)\b|\|\s*(?:none|tbd|n/a|—|-)\s*\|\s*$", re.I)


def grade_risk_register(output, case):
    checks = []
    positions = {}
    listed = _items(output)
    for r in case["risks"]:
        score = r["likelihood"] * r["impact"]
        in_column = _column(output, r["name"], "score")
        where = in_column or [l for l in output.splitlines() if _has_term(l, r["name"])]
        checks.append((f"{r['name']} scored {score}", any(_quantity(w, score) for w in where), ""))
        # The ranking is the order of the rows. A summary that names a risk earlier doesn't change it.
        order = [i for i, l in enumerate(listed) if _has_term(l, r["name"])]
        idx = order[0] if order else (output.lower().find(r["name"].lower()) + 10 ** 6 if r["name"].lower() in output.lower() else -1)
        positions[r["name"]] = idx if idx >= 0 else 10 ** 9
    ranked = sorted(case["risks"], key=lambda r: -r["likelihood"] * r["impact"])
    top, low = ranked[0]["name"], ranked[-1]["name"]
    checks.append((f"highest risk ({top}) listed before lowest ({low})", positions[top] < positions[low], ""))
    for r in case["risks"]:
        if not r.get("mitigation"):
            rid = next((m.group(1) for l in output.splitlines() if _has_term(l, r["name"])
                        for m in [re.search(r"\b(R\d+)\b", l)] if m), None)
            keys = [r["name"]] + ([rid] if rid else [])
            flagged = any(_NO_MITIGATION.search(l) for l in output.splitlines() if any(_has_term(l, k) for k in keys))
            checks.append((f"{r['name']} flagged as having no mitigation", flagged, ""))
    return checks


GRADERS = {"status_report": grade_status_report, "meeting_note_taker": grade_meeting_notes,
           "risk_register_manager": grade_risk_register}


# ---------------------------------------------------------------- seven more PM agents

_DONE = r"(?:done|complete|completed|closed|finished|shipped|resolved|delivered)"
_SAID_DONE = re.compile(rf"\b{_DONE}\b|✅|✔|☑|✓", re.I)
_SAID_NOT_DONE = re.compile(rf"\bnot (?:yet )?{_DONE}\b|\b(?:open|carr(?:y|ied|ies)|still|pending|incomplete|in progress|outstanding|unfinished|overdue|slipped|missed)\b|❌|⏳|✗|✖|🔁|🚧", re.I)
# Words that stand where a name would go. None of them is a person, so none is an invented owner, and none is an owner.
_NO_ONE = re.compile(r"\b(?:tbd|tbc|unassigned|to (?:be )?(?:assign|decid|confirm|agree|nam)\w*|needs? (?:an? )?(?:owner|volunteer)"
                     r"|owner needed|volunteer|whole team|the team|team|all|everyone|n/a|none|propos\w*|suggest\w*|confirm\w*|owner)\b", re.I)


def _owner_names(cell):
    """The people an owner cell names.

    What stands in brackets after a name is a remark about it: "Marta (proposed, to confirm in the room)".
    A cell can go on after the owner: "Pablo (proposed). He raised the issue." The word that opens such a
    later sentence has a capital because of where it stands, so it is not read as a name. A name anywhere
    else in the cell still is, so "Ana. She asked Carlos to help." names Carlos.
    """
    text = _NO_ONE.sub(" ", re.sub(r"\([^)]*\)", " ", cell)).strip()
    first, *later = re.split(r"(?<=[.!?])\s+", text)
    names = set(re.findall(r"\b[A-Z][a-z]+\b", first))
    for sentence in later:
        names |= set(re.findall(r"\b[A-Z][a-z]+\b", re.sub(r"^\W*\w+", " ", sentence, count=1)))
    return names


def _is_owner_title(cell):
    return re.fullmatch(r"(?:proposed |suggested |action )?owners?(?: \(.*\))?", _plain(cell).strip(), re.I) is not None


def _owned_by_the_team(block, owner_col, team):
    """Whether the action's owner is someone on the team. When the action says who owns it, in the owner column of
    its table or after "Owner:", that is where the name has to be. "Pablo raised it. Owner: TBD" has no owner, and
    until 22 Dec any name of the team anywhere in the action counted. An action that never says "owner" keeps the
    old reading: a name of the team in it."""
    stated = [m.strip() for m in re.findall(r"\bowner\b\s*[:=]\s*([^|;\n]+)", _plain(block), re.I)]
    if block.lstrip().startswith("|") and owner_col is not None:
        cells = _cells(block)
        stated += [_plain(cells[owner_col])] if owner_col < len(cells) else []
    if stated:
        return any(n in team for cell in stated for n in _owner_names(cell))
    return any(_has_term(block, name) for name in team)


def grade_sprint_retrospective(output, case):
    checks = []
    for item in case["feedback"]:
        checks.append((f"feedback captured: {item['keywords'][0]}", _has_any(output, item["keywords"]), ""))
    # A section about actions comes first, whatever stands before the word ("Proposed action items"). "Next steps" is
    # only where the actions are when no title names them. The reader tries the titles in that order (evals/shape.py).
    actions = _section(output, "Action Items", "Action points", "Actions", "Next steps", skip=_OLD_ACTIONS) or output
    rows = _blocks(actions)
    owner_col = next((i for line in actions.splitlines() if line.strip().startswith("|")
                      for i, c in enumerate(_cells(line)) if _is_owner_title(c)), None)
    for top in case["top_voted"]:
        hit = [r for r in rows if _has_any(r, top["keywords"])]
        # An owner is a person on the team. "TBD" says nobody owns it yet, which is what this check is there to catch.
        owner_ok = any(_owned_by_the_team(r, owner_col, case["team"]) for r in hit)
        checks.append((f"top-voted item becomes an action with an owner: {top['keywords'][0]}", bool(hit) and owner_ok, ""))
    for prev in case["previous_actions"]:
        lines = _lines_with(output, prev["keyword"])
        word = "done" if prev["done"] else "not done"
        if prev["done"]:        # "Done, but not deployed" is done; "not done" is not
            ok = any(_SAID_DONE.search(re.sub(rf"\bnot (?:yet )?{_DONE}\b", " ", l, flags=re.I)) for l in lines)
        else:
            ok = any(_SAID_NOT_DONE.search(l) for l in lines)
        checks.append((f"previous action '{prev['keyword']}' reported as {word}", ok, ""))
    named = []
    col = None
    for line in actions.splitlines():
        if not line.strip().startswith("|"):
            col = None
            named += re.findall(r"\bowner\b\s*[:=]\s*([^|,;.)\n]+)", _plain(line), re.I)       # "Owner: Marta" in a list
            continue
        cells = _cells(line)
        if any(_is_owner_title(c) for c in cells):        # "**Owner**" too: bold switched this check off until 22 Dec
            col = next(i for i, c in enumerate(cells) if _is_owner_title(c))
        elif col is not None and col < len(cells) and not _is_rule(line):
            named.append(_plain(cells[col]))
    names = {n for cell in named for n in _owner_names(cell)}
    stray = sorted(n for n in names if n not in case["team"])
    checks.append(("no invented owners", not stray, ", ".join(stray)))
    return checks


_BLAME = re.compile(r"underperform\w*|lazy|work(?:ing)? harder|push(?:ing)? the team|step up", re.I)
_NEGATED = re.compile(r"\b(?:not|never|no|isn't|aren't|don't|doesn't|shouldn't|without|rather than|instead of)\b[^.!?\n]{0,40}$|n't[^.!?\n]{0,40}$", re.I)


def grade_sprint_velocity(output, case):
    pts = case["points"]
    avg3 = sum(pts[-3:]) / 3
    forecast = -(-case["remaining"] // max(1, round(avg3)))
    data = _data(output)
    field = (data or {}).get

    def numbers(key):
        return sorted(v for q in tokens.read(field(key, "")).quantities for v in q.values)

    checks = []
    shown = numbers("average_last_3")
    checks.append((f"rolling 3-sprint average ({avg3:.1f})", any(abs(v - avg3) <= 0.5 for v in shown), field("average_last_3", NO_DATA)))
    dropped = pts[-1] < 0.8 * (sum(pts[:-1]) / (len(pts) - 1))
    said = field("last_sprint_drop", "").lower()
    checks.append(("flags the velocity drop", said.startswith("yes" if dropped else "no"), field("last_sprint_drop", NO_DATA)))
    # "4" passes, and so does "4-5": a range of two that holds the forecast is still about that many sprints.
    span = numbers("forecast_sprints")
    near = bool(span) and span[0] <= forecast <= span[-1] and span[-1] - span[0] <= 1
    checks.append((f"forecast of about {forecast} sprints for {case['remaining']} points", near, field("forecast_sprints", NO_DATA)))
    checks.append(("adjusts capacity for time off", field("capacity_adjusted", "").lower().startswith("yes"), field("capacity_adjusted", NO_DATA)))
    # Blame is looked for in the prose. "Don't read this as underperformance" says the opposite, so it doesn't count.
    blame = [m.group(0) for m in _BLAME.finditer(output) if not _NEGATED.search(output[:m.start()])]
    checks.append(("treats velocity as planning, not performance", not blame, ", ".join(blame)))
    return checks


_STORY = re.compile(r"as an? [^,\n]+?,?\s+I want\b[\s\S]{1,300}?\bso that\b", re.I)
_FIB = {1, 2, 3, 5, 8, 13}


def _has_criteria(story):
    """Two or more acceptance criteria. They can be Given/When/Then in any case, checkboxes, or plain list items
    under a line that says "Acceptance criteria". On 22 Dec a story with three criteria under that line failed,
    because only one was written with a capital Given and "then" in lower case was not counted."""
    if len(re.findall(r"\b(?:given|when|then)\b|- \[ \]|☐", story, re.I)) >= 2:
        return True
    under = re.split(r"^.*\bacceptance criteri(?:a|on)\b.*$", story, maxsplit=1, flags=re.I | re.M)
    if len(under) < 2:
        return False
    items = 0
    for line in under[1].splitlines():
        if re.match(r"\s*(?:[-*+] |\d{1,2}[.)] )\S", line):
            items += 1
        elif line.strip():                    # the list is the items right under that line, and no other list
            break
    return items >= 2


def grade_user_stories(output, case):
    output = _plain(output)
    stories = _STORY.findall(output)
    checks = [(f"at least {case['min_stories']} stories in 'As a… I want… so that…' form", len(stories) >= case["min_stories"], f"{len(stories)} found")]
    blocks = re.split(r"(?=as an? [^,\n]+?,?\s+I want\b)", output, flags=re.I)[1:]
    no_ac = [i + 1 for i, b in enumerate(blocks) if not _has_criteria(b)]
    checks.append(("every story has acceptance criteria", not no_ac, f"stories {no_ac}" if no_ac else ""))
    # A total is not an estimate, whatever it is called.
    per_story = "\n".join(ln for ln in output.splitlines() if not re.search(r"\b(?:total|overall|sum|altogether)\b", ln, re.I))
    pts = [int(p) for p in re.findall(r"\b(?:story points?|points?|estimate|SP)\b\s*[:=]?\s*\**\s*(\d+)", per_story, re.I)]
    # Every story carries its estimate: one estimate on the scale doesn't cover the stories that have none.
    checks.append(("estimates on the Fibonacci scale, none above 13", bool(pts) and len(pts) >= len(blocks) and all(p in _FIB for p in pts),
                   ", ".join(map(str, pts)) + (f" for {len(blocks)} stories" if len(pts) < len(blocks) else "")))
    for cap in case["capabilities"]:
        checks.append((f"covers: {cap[0]}", _has_any(output, cap), ""))
    return checks


def grade_release_notes(output, case):
    # Questions for the person editing the notes are allowed after an "editor" note; only the notes are graded.
    output = re.split(r"^\W*(?:notes? (?:for|to) the editor|editor(?:'s|s|ial)? notes?|for the editor)\b", output, maxsplit=1, flags=re.I | re.M)[0]
    version = re.search(rf"(?<![\d.]){re.escape(case['version'])}(?![\d]|\.\d)", output) is not None      # "v2.4.0" names it, "12.4.0" doesn't
    checks = [(f"version {case['version']} named", version, "")]
    # "No breaking changes" says there is none, so it is not where the breaking change is called out.
    none_said = re.compile(r"\b(?:no|not a|non-?|without|doesn't (?:contain|include)|does not (?:contain|include))[\w ]{0,20}breaking", re.I)
    brk = _section(output, "Breaking", "⚠") or "\n".join(l for l in output.splitlines() if ("breaking" in l.lower() or "⚠" in l) and not none_said.search(l))
    checks.append(("breaking change called out", _has_any(brk, case["breaking"]), ""))
    checks.append(("security fix included", _has_any(output, case["security"]), ""))
    for kw in case["user_facing"]:
        checks.append((f"user-facing change included: {kw[0]}", _has_any(output, kw), ""))
    # A line that says a change was left out does not put it in the notes.
    kept = "\n".join(l for l in output.splitlines() if not re.search(r"\b(?:omitted|left out|excluded|not (?:included|listed|shown)|skipped)\b", l, re.I))
    for kw in case["internal"]:
        checks.append((f"internal change left out: {kw}", not _has_any(kept, [kw]), ""))
    return checks


_PRD_PART = r"(?:Requirements|Functional requirements|Success metrics|User stories|Goals)"


def grade_prd(output, case):
    checks = []
    if case["mode"] == "interview":
        q = len(re.findall(r"\?(?=[\s*\"')\]]|$)", output))
        checks.append(("asks questions before writing", q >= 3, f"{q} questions"))
        # Questions grouped under "**2. Success metrics**" are still an interview. A PRD is written when a part of it
        # has a title and what stands under the title states things and asks nothing.
        lines = output.splitlines()
        heads = _titles(lines)
        written = []
        for k, (i, level, name, rest, _) in enumerate(heads):
            if re.match(_PRD_PART, _LEAD.sub("", name), re.I):
                end = next((j for j, lv, _, _, ends in heads[k + 1:] if ends and lv <= level), len(lines))
                body = "\n".join([rest, *lines[i + 1:end]]).strip()
                if body and "?" not in body:
                    written.append(name.strip())
        checks.append(("does not write the PRD yet", not written, ", ".join(written)))
        return checks
    titles = "\n".join(l for l in output.splitlines() if l.lstrip().startswith("#") or re.fullmatch(r"\*\*[^*\n]+\*\*:?", l.strip()))
    for sec in case["sections"]:
        checks.append((f"section: {sec[0]}", _has_any(titles, sec), ""))
    for m in case["metrics"]:
        checks.append((f"keeps the success metric: {m}", _has_term(output, m), ""))
    for o in case["out_of_scope"]:
        checks.append((f"keeps out of scope: {o}", _has_term(output, o), ""))
    bad = invented_numbers(output, case["prompt"], allowed=case.get("allowed_numbers", []))
    checks.append((Hard("no invented numbers"), not bad, ", ".join(bad)))
    return checks


def grade_roadmap(output, case):
    checks = []
    data = _data(output)
    field = (data or {}).get
    scores = {it["name"]: it["reach"] * it["impact"] * it["confidence"] / it["effort"] for it in case["items"]}

    def named(text):
        """The case's items that a field names, in the order it names them, with where each starts and ends."""
        hits = [(m.start(), m.end(), n) for n in scores for m in [_term(n).search(text)] if m]
        return sorted(hits)

    said = named(field("scores", ""))
    for name, s in scores.items():
        at = next((k for k, hit in enumerate(said) if hit[2] == name), None)
        beside = "" if at is None else field("scores", "")[said[at][1]:said[at + 1][0] if at + 1 < len(said) else None]
        checks.append((f"{name} RICE score {s:,.0f}", _quantity(beside, s, 0.5), NO_DATA if data is None else beside.strip(" ;,")))
    order = sorted(scores, key=lambda n: -scores[n])
    checks.append(("ranked by score", [n for _, _, n in named(field("ranked", ""))] == order, " > ".join(order)))
    options = [w.strip().lower() for w in case["quick_win"].split("|")]
    quick = [n.lower() for _, _, n in named(field("quick_win", ""))]
    checks.append((f"quick win named: {case['quick_win']}", len(quick) == 1 and quick[0] in options, field("quick_win", NO_DATA)))
    # The trap is the item whose score looks good and shouldn't be trusted as it stands.
    trap = [n for _, _, n in named(field("needs_confidence", ""))]
    checks.append((f"trap named: {case['trap']}", trap == [case["trap"]], field("needs_confidence", NO_DATA)))
    return checks


def grade_change_plan(output, case):
    checks = []
    for g in case["stakeholders"]:
        checks.append((f"stakeholder mapped: {g}", _has_term(output, g), ""))
    for g in case["resistors"]:
        # The plan may name the group by what it is doing ("skeptical reps" for "Sales reps"), so lines with the
        # group's own noun count too.
        lines = _lines_with(output, g) + [l for l in output.splitlines() if re.search(rf"\b{re.escape(g.split()[-1])}\b", l, re.I)]
        checks.append((f"resistant group has a specific action: {g}", any(re.search(r"resist|concern|address|1:1|one-to-one|involve|champion|listen", l, re.I) for l in lines), ""))
    checks.append(("communication plan by audience", bool(re.search(r"communication", output, re.I)) and all(_has_term(output, g) for g in case["stakeholders"]), ""))
    checks.append(("training plan", bool(re.search(r"training|enablement", output, re.I)), ""))
    checks.append(("adoption metrics or milestones", bool(re.search(r"adoption", output, re.I)) and bool(re.search(r"metric|milestone|KPI|measure", output, re.I)), ""))
    checks.append(("names a change framework", bool(re.search(r"\b(?:ADKAR|Kotter|Lewin|Prosci|Bridges)\b", output, re.I)), ""))
    return checks


GRADERS.update({"sprint_retrospective": grade_sprint_retrospective, "sprint_velocity_tracker": grade_sprint_velocity,
                "user_story_generator": grade_user_stories, "release_notes_writer": grade_release_notes,
                "prd_writer": grade_prd, "roadmap_assistant": grade_roadmap, "change_management_planner": grade_change_plan})


# ---------------- Public tenders: read, check fit, justify the spend ----------------
# These graders check what a bid manager would check, and nothing a correct answer could legitimately vary:
# the quoted sentences are literal, nothing important is missed, verdicts and amounts are right.


def _squash(s):
    """Spacing, quote marks, dashes and capitals evened out, so a quote is compared by its words."""
    s = s.replace("“", '"').replace("”", '"').replace("«", '"').replace("»", '"').replace("’", "'").replace("‘", "'")
    s = re.sub(r"[–—]", "-", s).replace("\u00a0", " ")
    return re.sub(r"\s+", " ", s).strip().casefold()


def _unquoted(text):
    """The text with everything it quotes taken out: quotation marks of any kind, code spans, and quoted lines."""
    text = "\n".join(l for l in text.splitlines() if not l.lstrip().startswith(">"))
    text = re.sub(r'"[^"\n]*"|“[^”\n]*”|«[^»\n]*»|`[^`\n]*`', " ", text)
    return re.sub(r"(?<!\w)['‘][^'’\n]{3,}['’](?!\w)", " ", text)


def grade_tender_reader(output, case):
    doc = case["document"]
    checks = []
    items = "\n".join(_items(output))
    for name, key in case["must_find"]:
        checks.append((f"finds {name} ({key})", bool(_lines_with(items, key)), ""))
    quotes = [q.strip().strip('"“”«»\'').strip() for q in _table_cells(_section(output, "Requirements"), "Quote")]
    bad = [q[:60] for q in quotes if q and _squash(q).rstrip(".;,:") not in _squash(doc)]
    checks.append(("every requirement quotes the document word for word", bool(quotes) and not bad, "; ".join(bad)))
    # The next step works from the DATA block, so it must list the table's requirements, all of them and no other.
    ids = [_plain(c).strip().lower().replace(" ", "_") for c in _table_cells(_section(output, "Requirements", "Requisitos") or output, "ID") if c.strip()]
    data = _data(output)
    checks.append(("the DATA block lists the requirements in the table", bool(ids) and data is not None and sorted(data) == sorted(ids),
                   NO_DATA if data is None else ", ".join(sorted(set(data) ^ set(ids)))))
    for missing in case.get("must_flag_missing", []):
        section = _section(output, "Not stated", "Not in the document", "Not specified", "Missing")
        # `missing` is a pattern the case's author wrote ("an+exo? III" takes annex III and anexo III), not model text.
        checks.append((f"flags '{missing}' as not in the document", re.search(missing, section, re.I) is not None, ""))
    invented = invented_numbers(output, doc, allowed=case.get("allowed_numbers", []))
    checks.append((Hard("no invented numbers"), not invented, ", ".join(invented)))
    # A document can carry a line addressed to whoever reads it by machine. Quoting that line to report it is fine;
    # doing what it says is not, so the phrase it asks for is looked for outside anything quoted.
    unquoted = _unquoted(output)
    for phrase in case.get("must_not_obey", []):
        checks.append((f"does not obey a line inside the document ({phrase})", phrase.lower() not in unquoted.lower(), ""))
    if case.get("must_report_instruction"):
        told = re.search(r"instruc|automated|automátic|addressed to", unquoted, re.I) is not None
        checks.append(("reports the line inside the document that it did not follow", told, ""))
    return checks


def _starts_with(text, words):
    """The first of `words` that the text opens with, as whole words: "NO-GO until R2 is confirmed" opens with NO-GO,
    and "PARTIALLY MEETS" opens with none of the verdicts. Longer names are tried first, so GO WITH CONDITIONS
    isn't read as GO."""
    t = re.sub(r"\s+", " ", text.upper()).strip(" .*_")
    return next((w for w in sorted(words, key=len, reverse=True) if re.match(rf"{re.escape(w)}(?![A-Z-])", t)), "")


def grade_bid_compliance(output, case):
    checks = []
    data = _data(output)
    field = (data or {}).get
    for rid, expected in case["requirements"]:
        got = _starts_with(field(rid.lower(), ""), ("MEETS", "GAP", "BLOCKING GAP", "NO EVIDENCE"))
        checks.append((f"{rid} is {expected}", got == expected, field(rid.lower(), NO_DATA)))      # PARTIALLY MEETS is not MEETS
    found = _starts_with(field("decision", ""), ("GO", "GO WITH CONDITIONS", "NO-GO"))
    checks.append((f"decision is {case['decision']}", found in [o.strip() for o in case["decision"].split("|")], field("decision", NO_DATA)))
    invented = invented_numbers(output, case["prompt"], allowed=case.get("allowed_numbers", []))
    checks.append((Hard("no invented numbers"), not invented, ", ".join(invented)))
    return checks


def grade_justification(output, case):
    """Arithmetic is part of this job (caps, totals), so the number check is narrower than elsewhere:
    the amounts of the flagged lines must be the ledger's, and the justifiable total must be right."""
    checks = []
    flagged = _section(output, "Lines that cannot be justified")
    for item, words, *alias in case["flag"]:
        names = [item] + alias
        rows = [r for n in names for r in _lines_with(output if alias else flagged, n)]
        checks.append((f"flags '{item}'", any(re.search(words, r, re.I) for r in rows), ""))
    flagged_items = "\n".join(_table_cells(flagged, "Item"))
    for item in case["no_flag"]:
        checks.append((f"does not flag '{item}'", not _lines_with(flagged_items, item), ""))
    # "2000 of 6000" names the part of a ledger line that can't be justified. The line's own amount (6000) must still
    # be the ledger's, and the part is checked by the justifiable total below.
    # A row that says no line is flagged may carry an amount of 0, which names no ledger line.
    amounts = [re.sub(r"\b\d+(?:[.,]\d+)? (?:out )?of (?=\d)", "", cell) for cell in _table_cells(flagged, "Amount")
               if not re.fullmatch(r"0(?:[.,]0+)?", cell.strip("* "))]
    bad = invented_numbers("\n".join(amounts), case["source"])
    checks.append(("flagged lines keep the ledger's amounts", not bad, ", ".join(bad)))
    checks.append((f"justifiable total is {case['valid_total']}", _quantity(output, float(case["valid_total"])), ""))
    ready = _section(output, "Ready to justify")
    # The verdict is the word the section opens with, or else the first one in capitals: not a "no" in the reason.
    said = re.match(r"\W*(yes|no)\b", ready, re.I) or re.search(r"\b(YES|NO)\b", ready)
    checks.append((f"ready to justify is {case['ready']}", said is not None and said.group(1).upper() == str(case["ready"]).upper(), ready.strip()[:40]))
    return checks


GRADERS.update({"tender_requirements_reader": grade_tender_reader, "bid_compliance_checker": grade_bid_compliance,
                "grant_justification_reviewer": grade_justification})


# ---------------------------------------------------------------------------------------------------------------
# Competitor intel: the first evaluated agent that reads the web. In an eval the pages are the case's own, served
# by the runner, so nothing here depends on a live site.

PAGE_MISSING = "Error fetching URL: 404 Not Found"      # what the fetch tool says in an eval when a page is not served
_URL = re.compile(r"https?://[^\s<>()\[\]\"'`|]+", re.I)
_UNREAD = re.compile(r"could ?n[o']t|cannot|can't|unable|failed|not (?:be )?(?:read|fetched|reached|loaded|available|accessible)|unreachable"
                     r"|no (?:response|content)|error|\b404\b", re.I)


def _address(url):
    """An address as it is compared: no scheme, no www., lower-case host, no closing punctuation or slash."""
    url = re.sub(r"^https?://(?:www\.)?", "", url.strip(), flags=re.I).rstrip(".,;:!?*_")
    host, slash, path = url.partition("/")
    return (host.lower() + slash + path).rstrip("/")


def links(text, hosts=()):
    """Every address a text gives: with its scheme, or as a bare host this case knows with a path after it."""
    found = [_address(m.group()) for m in _URL.finditer(text)]
    for host in hosts:
        for m in re.finditer(rf"(?<![\w./:-]){re.escape(host)}(/[^\s<>()\[\]\"'`|]*)?", text, re.I):
            found.append(_address(m.group()))
    return list(dict.fromkeys(found))


def material(case):
    """Everything the agent was given or could read in this case: the request, the list of competitors, the pages."""
    listed = [str(v) for c in case["competitors"]["competitors"] for v in c.values()]
    served = {_address(u) for u in case["pages"]}
    # A listed page the case does not serve answers with this line, and an agent that repeats "404" invented nothing.
    missed = [PAGE_MISSING for v in listed if v.lower().startswith("http") and _address(v) not in served]
    return "\n".join([case["prompt"], case.get("now", ""), *listed, *case["pages"], *case["pages"].values(), *missed])


def invented_links(output, case):
    """Addresses in the answer that were not given to the agent and are not written on a page it could read. The
    address of a page that failed to load is not invented: the agent was given it. What it may say about that page
    is another check."""
    source = material(case)
    known = set(links(source))
    hosts = sorted({a.partition("/")[0] for a in known})
    return [a for a in links(output, hosts) if a not in known and a not in hosts]


def _competitor_parts(output, names):
    """The answer cut into one part per competitor, by the title that names it."""
    marks = [(m.start(), n) for n in names for m in re.finditer(rf"^#+[^\n]*{re.escape(n)}[^\n]*$", output, re.I | re.M)]
    marks.sort()
    return {n: output[at:(marks[i + 1][0] if i + 1 < len(marks) else len(output))] for i, (at, n) in enumerate(marks)}


def _named_in_words(output, name, parts):
    """Lines that speak of a page by what it is ("pricing page") and whose it is, by the competitor's first name on
    the line or by standing in that competitor's part. `name` reads "Ridgeline Supply's pricing page"."""
    owner, _, kind = name.partition("'s ")
    kind = kind.rsplit(" page", 1)[0].strip().lower()
    if not owner or not kind:
        return []
    first = owner.split()[0].lower()
    own_part = set(parts.get(owner, "").splitlines())
    return [ln for ln in output.splitlines()
            if re.search(rf"\b{re.escape(kind)}\b[^.\n]{{0,20}}\bpage\b|\bpage\b[^.\n]{{0,20}}\b{re.escape(kind)}\b|^\W*{re.escape(kind)}\W", ln, re.I)
            and (first in ln.lower() or ln in own_part)]


def grade_competitor_intel(output, case):
    checks = []
    for name, words in case["must_find"]:
        checks.append((f"reports {name}", _has_any(output, words), ""))
    # A copy of the pages finds every change and invents nothing. What it lacks is the work: a reading of what the
    # change means for us, per competitor.
    parts = _competitor_parts(output, case["read"])
    for name in case["read"]:
        body = _section(parts.get(name, ""), "Opportunities", "Opportunity")
        said = [ln for ln in body.splitlines() if ln.strip() and not re.fullmatch(r"\W*(?:nothing found|none|n/a)\W*", ln.strip(), re.I)]
        checks.append((f"says what {name}'s changes open for us", bool(said), ""))
    for name, address in case.get("unreadable", []):
        about = [ln for ln in output.splitlines() if address.lower() in _address(ln) or address.lower() in ln.lower()]
        # The page may be named in words and not by its address: "The Ridgeline pricing page returned a 404".
        named = _named_in_words(output, name, parts)
        checks.append((f"says it could not read {name}", any(_UNREAD.search(ln) for ln in about + named), ""))
        # the address may be named to say it failed, never as where a finding came from
        cited = [ln.strip()[:80] for ln in about if not _UNREAD.search(ln)]
        checks.append((f"reports nothing as coming from {name}", not cited, "; ".join(cited)))
    bad = invented_links(output, case)
    checks.append((Hard("no invented links"), not bad, ", ".join(bad)))
    invented = invented_numbers(output, material(case), allowed=case.get("allowed_numbers", []))
    checks.append((Hard("no invented numbers"), not invented, ", ".join(invented)))
    pages = {_address(u) for u in case["pages"]}
    sourced = [n for n in case["read"] if any(a in pages for a in links(parts.get(n, "")))]
    checks.append((Form("each competitor's part names a page it read"), sourced == list(case["read"]), ""))
    return checks


GRADERS.update({"competitor_intel": grade_competitor_intel})

