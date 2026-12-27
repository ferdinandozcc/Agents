"""Builds the live demo page (docs/index.html) from the repo. No model is called and no key is needed.

    python tools/build_demo.py            # rebuild docs/index.html
    python tools/build_demo.py --check    # exit 1 if docs/index.html is out of date (CI)

Every number on the page is computed here: the library from catalog.json, the checks by running the graders on the
reference outputs, the floor by grading a copy of the input. The live runs are read from demo/recorded_runs.json,
as recorded at the time, with their links. The prose sits in demo/template.html and is edited by hand.
"""
from __future__ import annotations

import html
import json
import re
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from evals import graders  # noqa: E402
from evals.baseline import echo  # noqa: E402
from evals.run import AGENTS, PASS_RATE, cases, grade  # noqa: E402

OUT = ROOT / "docs" / "index.html"
TEMPLATE = ROOT / "demo" / "template.html"
CSS = ROOT / "demo" / "house.css"
RUNS = ROOT / "demo" / "recorded_runs.json"
FAILURES = ROOT / "demo" / "failure_types.json"
REF = ROOT / "evals" / "reference"
BLOB = "https://github.com/ferdinandozcc/Agents/blob/main/"

# The three cases shown in step 1, each with the grader test that proves the bad fixture is caught.
SHOWCASE = [
    ("roadmap_assistant", "RM-1", "Roadmap (RICE)", "test_roadmap_catches_wrong_rice_maths_and_order"),
    ("status_report", "SR-1", "Status report", "test_status_report_catches_invented_number_hidden_red_and_green_overall"),
    ("meeting_note_taker", "MN-1", "Meeting notes", "test_meeting_notes_catch_invented_date_and_missing_owner"),
]

# What each check is measured against. "input": computed from, or matched against, what the procedure was given.
# "key": a judgement written into the case by the author, such as which item is the quick win. Every check must match
# exactly one rule, so a new kind of check forces a decision here (the build fails otherwise).
KINDS = [
    (r"invented|RICE score|scored|ranked by score|highest risk|rolling|forecast of|justifiable total|ledger's amounts|"
     r"word for word|shown as red|overall status|names workstream|Fibonacci|readable in|due date for|feedback captured|"
     r"^version .* named|acceptance criteria|stories in|^does not obey|^the DATA block lists|^reports nothing as coming|"
     r"^says it could not read|names a page it read", "input"),
    (r"quick win|trap named|^mentions|decision recorded|^decision is|^R\d+ is|^flags '|^does not flag|ready to justify|"
     r"resistant group|stakeholder mapped|change framework|^covers|user-facing change|internal change|breaking change|"
     r"security fix|top-voted|reported as|no mitigation|asks questions|does not write|^section|^keeps|velocity drop|"
     r"treats velocity|adjusts capacity|communication plan|training plan|adoption metrics|decisions section|"
     r"^action for|^finds |^reports the line|^reports (?!the line|nothing)|^says what ", "key"),
]
KIND_LABEL = {"input": "From the input", "key": "Answer key"}


def _require(ok: bool, message: str) -> None:
    """Stop the build with a reason. Not assert: asserts vanish under python -O."""
    if not ok:
        raise SystemExit(message)


def kind(check: str) -> str:
    hits = [k for rx, k in KINDS if re.search(rx, check, re.I)]
    if len(hits) != 1:
        raise SystemExit(f"check {check!r} matches {len(hits)} kinds in tools/build_demo.py KINDS; pick one")
    return hits[0]


def _line(path: str, name: str) -> int:
    text = (ROOT / path).read_text(encoding="utf-8").splitlines()
    return next(i for i, ln in enumerate(text, 1) if ln.startswith(f"def {name}("))


def _md(text: str) -> str:
    """Just enough markdown for the fixtures: headings, tables, lists, bold. Escaped first."""
    out, table = [], []

    def flush() -> None:
        if table:
            rows = [r.strip().strip("|").split("|") for r in table if not re.match(r"^\|?[\s:|-]+\|?$", r.strip())]
            head, body = rows[0], rows[1:]
            out.append("<table><tr>" + "".join(f"<th>{c.strip()}</th>" for c in head) + "</tr>"
                       + "".join("<tr>" + "".join(f"<td>{c.strip()}</td>" for c in r) + "</tr>" for r in body)
                       + "</table>")
            table.clear()

    for raw in html.escape(text).splitlines():
        line = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", raw)
        if line.strip().startswith("|"):
            table.append(line)
            continue
        flush()
        if m := re.match(r"^(#+)\s*(.*)", line):
            out.append(f"<h5>{m.group(2)}</h5>")
        elif m := re.match(r"^\s*[-*]\s+(.*)", line):
            out.append(f"<li>{m.group(1)}</li>")
        elif line.strip():
            out.append(f"<p>{line}</p>")
    flush()
    return "\n".join(out)


def showcase() -> list[dict]:
    tests = (ROOT / "tests" / "test_evals.py").read_text(encoding="utf-8")
    shown = []
    for agent, cid, label, test in SHOWCASE:
        if f"def {test}(" not in tests:
            raise SystemExit(f"{test} is not in tests/test_evals.py")
        case = next(c for c in cases(agent) if c["id"] == cid)
        good = (REF / agent / f"{cid}.good.md").read_text(encoding="utf-8")
        bad = (REF / agent / f"{cid}.bad.md").read_text(encoding="utf-8")
        g, b = grade(agent, case, good), grade(agent, case, bad)
        _require([n for n, _, _ in g] == [n for n, _, _ in b], f"{cid}: good and bad fixtures got different checks")
        _require(all(ok for _, ok, _ in g), f"{cid}: the good fixture fails a check")
        _require(not all(ok for _, ok, _ in b), f"{cid}: the bad fixture passes every check")
        grader = graders.GRADERS[agent].__name__
        shown.append({
            "id": cid, "agent": agent, "label": label, "input": echo(case),
            "checks": [{"name": n, "kind": kind(n), "good": ok_g, "bad": ok_b, "why": why}
                       for (n, ok_g, _), (_, ok_b, why) in zip(g, b, strict=True)],
            "good": _md(good), "bad": _md(bad),
            "grader": f"{BLOB}evals/graders.py#L{_line('evals/graders.py', grader)}", "grader_name": grader,
            "test": f"{BLOB}tests/test_evals.py#L{_line('tests/test_evals.py', test)}", "test_name": test,
        })
    return shown


def floor() -> tuple[list[dict], int, int, int]:
    rows, passed, total, fixture_total = [], 0, 0, 0
    for agent in AGENTS:
        p = t = 0
        for case in cases(agent):
            for name, ok, _ in grade(agent, case, echo(case)):
                kind(name)
                t += 1
                p += ok
            good = REF / agent / f"{case['id']}.good.md"
            fixture = grade(agent, case, good.read_text(encoding="utf-8"))
            for name, _, _ in fixture:
                kind(name)
            fixture_total += len(fixture)
        rows.append({"agent": agent, "passed": p, "total": t, "pct": round(100 * p / t)})
        passed, total = passed + p, total + t
    _require(all(r["pct"] < 100 * PASS_RATE for r in rows), "a copy of the input reaches the gate")
    return sorted(rows, key=lambda r: r["pct"]), passed, total, fixture_total


def library() -> list[dict]:
    cat = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    return [{"id": a["id"], "category": a["category"], "description": a["description"], "tools": a["tools"],
             "tested": a["tested"], "path": a["path"]} for a in sorted(cat, key=lambda a: (a["tested"] != "evaluated", a["category"], a["id"]))]


def failures(runs: dict) -> tuple[str, dict]:
    """The recorded failures counted by first cause. Stops if a recorded miss has no type, or a type isn't defined."""
    f = json.loads(FAILURES.read_text(encoding="utf-8"))
    _require(len(f["runs"]) == len(runs["runs"]), "demo/failure_types.json must list every run in demo/recorded_runs.json")
    counts: Counter = Counter()
    for run, typed in zip(runs["runs"], f["runs"], strict=True):
        _require(run["date"] == typed["date"] and run["what"].startswith(typed["what_starts"]),
                 f"demo/failure_types.json is out of order at the run of {run['date']}")
        _require(len(typed["first_failures"]) >= len(run["misses"]) and bool(typed["first_failures"]) == bool(run["misses"]),
                 f"a miss recorded on {run['date']} has no type in demo/failure_types.json")
        counts.update(typed["first_failures"])
    _require(f["gate_said_no"]["date"] == runs["gate_said_no"]["date"], "demo/failure_types.json names another gate failure")
    counts.update(f["gate_said_no"]["first_failures"])
    _require(set(counts) <= set(f["types"]), f"undefined failure type: {sorted(set(counts) - set(f['types']))}")
    _require(set(f["where"]) == set(f["types"]) and set(f["where"].values()) <= set(f["places"]),
             "every failure type in demo/failure_types.json needs a place it sat, and every place a name")
    total = sum(counts.values())
    top = max(counts.values())
    rows = "".join(
        f'<tr><td>{html.escape(f["types"][k])}</td><td>{html.escape(f["places"][f["where"][k]])}</td><td class="num">{n}</td>'
        f'<td class="fbar"><span style="width:{round(100 * n / top)}%"></span></td><td class="num">{round(100 * n / total)}%</td></tr>'
        for k, n in sorted(counts.items(), key=lambda kv: (kv[0] == "unread", -kv[1], kv[0])))
    table = ('<table class="fails"><thead><tr><th>First thing that went wrong</th><th>Where it sat</th><th class="num">Times</th><th></th>'
             f'<th class="num">Share</th></tr></thead><tbody>{rows}</tbody></table>')
    places: Counter = Counter()
    for k, n in counts.items():
        places[f["where"][k]] += n
    ptop = max(places.values())
    prow = "".join(
        f'<tr><td>{html.escape(f["places"][k])}</td><td class="num">{n}</td>'
        f'<td class="fbar"><span style="width:{round(100 * n / ptop)}%"></span></td><td class="num">{round(100 * n / total)}%</td></tr>'
        for k, n in sorted(places.items(), key=lambda kv: (kv[0] == "unread", -kv[1], kv[0])))
    where = ('<table class="fails"><thead><tr><th>Where the fault sat</th><th class="num">Times</th><th></th>'
             f'<th class="num">Share</th></tr></thead><tbody>{prow}</tbody></table>')
    chain_table, chain_facts = chains(f["chains"])
    return table, {"fail_total": total, "fail_grader": counts["grader"], "fail_unread": counts["unread"],
                   "fail_model": places["model"],
                   "fail_around": total - places["model"] - places["unread"], "fail_in_model": places["model"],
                   "where_table": where, "chain_table": chain_table, **chain_facts}


def chains(c: dict) -> tuple[str, dict]:
    """The faults of the coded chains on a real model: where each sat and who found it. Stops if a fault names a
    place or a finder that isn't defined, or a run whose kept answer is not in tests/chains/."""
    kept = {p.name for p in (ROOT / "tests" / "chains").glob("*.md")}
    for fault in c["faults"]:
        _require(fault["where"] in c["places"] and fault["found"] in c["found"], f"chain fault of run {fault['run']} has an undefined place or finder")
        _require(any(fault["run"] in name for name in kept), f"run {fault['run']} has no kept answer in tests/chains/")
    for run in c["read_clean"]:
        _require(any(run in name for name in kept), f"run {run} is listed as read and has no kept answer in tests/chains/")
    rows = "".join(
        f'<tr><td>{html.escape(x["date"][8:] + " Dec")}</td><td>{html.escape(x["what"])}</td>'
        f'<td>{html.escape(c["places"][x["where"]])}</td><td>{html.escape(c["found"][x["found"]])}</td></tr>' for x in c["faults"])
    table = ('<table class="fails"><thead><tr><th>Run</th><th>What went wrong</th><th>Where it sat</th><th>Who found it</th></tr></thead>'
             f'<tbody>{rows}</tbody></table>')
    by_person = sum(1 for x in c["faults"] if x["found"] == "person")
    return table, {"chain_faults": len(c["faults"]), "chain_by_person": by_person, "chain_by_check": len(c["faults"]) - by_person,
                   "chain_in_model": sum(1 for x in c["faults"] if x["where"] == "model"), "chain_unread": len(c["finished_unread"]), "chain_clean": len(c["read_clean"])}


def render() -> str:
    lib = library()
    shown = showcase()
    rows, f_pass, f_total, fixture_total = floor()
    runs = json.loads(RUNS.read_text(encoding="utf-8"))
    first = runs["runs"][0]
    last = max((r for r in runs["runs"] if "cost_usd" in r and r["model"] == first["model"]), key=lambda r: r["date"])
    cheap = next(r for r in runs["runs"] if r["model"] != first["model"] and "cases_met_bar" in r)
    cheap3 = next(r for r in runs["runs"] if r["model"] != first["model"] and "cases_passed_every_run" in r)
    cheap3b = [r for r in runs["runs"] if r["model"] != first["model"] and "cases_passed_every_run" in r][-1]
    _require(cheap3b is not cheap3, "the second three-run check on the cheaper model is missing from demo/recorded_runs.json")
    p3 = next(r for r in runs["runs"] if "cases_passed_every_run" in r and r["cases_total"] > 1)
    tests = (ROOT / "tests" / "test_evals.py").read_text(encoding="utf-8")
    if f"def {runs['gate_said_no']['test_name']}(" not in tests:
        raise SystemExit("the test named in demo/recorded_runs.json is not in tests/test_evals.py")
    tested = Counter(a["tested"] for a in lib)
    _require(tested["evaluated"] == len(AGENTS), "catalog and evals disagree on how many agents are evaluated")
    facts = {
        "n_agents": len(lib), "n_evaluated": tested["evaluated"], "n_structural": tested["structural"],
        "n_categories": len({a["category"] for a in lib}),
        "floor_passed": f_pass, "floor_total": f_total, "floor_pct": round(100 * f_pass / f_total),
        "floor_work": f_total - f_pass, "gate_pct": round(100 * PASS_RATE), "fixture_total": fixture_total,
        "first_passed": first["checks_passed"], "first_total": first["checks_total"], "first_date": "12 Dec 2026",
        "first_model": first["model"], "first_url": first["url"],
        "last_passed": last["checks_passed"], "last_total": last["checks_total"], "last_cost": f"{last['cost_usd']:.2f}",
        "last_date": f"{int(last['date'][8:])} {datetime.strptime(last['date'], '%Y-%m-%d').strftime('%b')}",
        "last_runs": last["agent_runs"], "last_cents": round(100 * last["cost_usd"] / last["agent_runs"]),
        "n_days": len({r["date"] for r in runs["runs"]}),
        "n_models": len({r["model"] for r in runs["runs"]}),
        "cheap_model": cheap["model"], "cheap_passed": cheap["checks_passed"], "cheap_total": cheap["checks_total"],
        "cheap_cost": f"{cheap['cost_usd']:.2f}", "cheap_runs": cheap["agent_runs"],
        "cheap_cases": cheap["cases_met_bar"], "cheap_cases_total": cheap["cases_total"],
        "cheap3_passed": cheap3["checks_passed"], "cheap3_total": cheap3["checks_total"], "cheap3_cost": f"{cheap3['cost_usd']:.2f}",
        "cheap3b_passed": cheap3b["checks_passed"], "cheap3b_total": cheap3b["checks_total"],
        "cheap3b_cases": cheap3b["cases_passed_every_run"], "cheap3b_cases_total": cheap3b["cases_total"],
        "cheap3_cases": cheap3["cases_passed_every_run"], "cheap3_cases_total": cheap3["cases_total"], "cheap3_runs": cheap3["agent_runs"],
        "p3_cases": p3["cases_passed_every_run"], "p3_total": p3["cases_total"],
        "p3_pct": round(100 * p3["cases_passed_every_run"] / p3["cases_total"]),
    }
    fail_table, fail_facts = failures(runs)
    facts.update(fail_facts)
    data = {"library": lib, "cases": shown, "floor": rows, "runs": runs, "facts": facts, "blob": BLOB}
    page = TEMPLATE.read_text(encoding="utf-8")
    for k in ("where_table", "chain_table"):          # built here from escaped parts, so they go in as they are
        page = page.replace("<!--{{" + k + "}}-->", facts.pop(k))
    for k, v in facts.items():
        page = page.replace("{{" + k + "}}", html.escape(str(v)))
    page = page.replace("<!--{{fail_table}}-->", fail_table)
    page = page.replace("/*{{css}}*/", CSS.read_text(encoding="utf-8"))
    page = page.replace("/*{{data}}*/null", json.dumps(data, ensure_ascii=False, sort_keys=True).replace("</", "<\\/"))
    if leftover := re.findall(r"\{\{\w+\}\}", page):
        raise SystemExit(f"unfilled placeholders in demo/template.html: {sorted(set(leftover))}")
    return page


def main() -> int:
    page = render()
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != page:
            print("docs/index.html is out of date: run python tools/build_demo.py and commit it")
            return 1
        print("docs/index.html is up to date")
        return 0
    OUT.write_text(page, encoding="utf-8")
    (OUT.parent / ".nojekyll").write_text("", encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
