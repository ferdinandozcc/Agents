"""Draws the README's images: the scorecard, the animated flow of a change through the gate, the three questions
answered by tests, and how to adapt it.

  python tools/readme_art.py            # rewrite docs/readme/*.svg
  python tools/readme_art.py --check    # exit 1 if docs/readme/ is out of date (CI)

Every number in an image is computed here from the repo (catalog.json, the eval cases, the graders), so an image can't
say something the code doesn't. Text is drawn as outlines of Schibsted Grotesk (SIL Open Font Licence, tools/fonts).
Each image comes in a light and a dark version. Needs fonttools and brotli (in the dev extras).
"""
from __future__ import annotations

import json
import re
import sys
from functools import lru_cache
from html import escape
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from evals.baseline import echo  # noqa: E402
from evals.run import AGENTS, PASS_RATE, cases, grade  # noqa: E402

OUT = ROOT / "docs" / "readme"
FONT = ROOT / "tools" / "fonts" / "schibsted-grotesk.woff2"
W = 960

LIGHT = {"bg": "#F3F6F5", "card": "#FFFFFF", "line": "#D6DFDC", "ink": "#142326", "muted": "#55676A", "pine": "#173F44",
         "arrow": "#2C6A6F", "tint": "#E3EFED", "mark": "#E6F36B", "on_mark": "#173F44", "chip": "#FFFFFF"}
DARK = {"bg": "#10282C", "card": "#173F44", "line": "#2F5B5F", "ink": "#F3F6F5", "muted": "#A9C4C0", "pine": "#F3F6F5",
        "arrow": "#9FC0BB", "tint": "#1D4A50", "mark": "#E6F36B", "on_mark": "#173F44", "chip": "#173F44"}


@lru_cache
def _font(weight: int):
    font = instantiateVariableFont(TTFont(FONT), {"wght": weight})
    return font, font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm


def width(text: str, size: float, weight: int = 400) -> float:
    _, glyphs, cmap, upm = _font(weight)
    return sum(glyphs[cmap.get(ord(c), ".notdef")].width for c in text) * size / upm


def text(x: float, y: float, s: str, size: float, fill: str, weight: int = 400, anchor: str = "start") -> str:
    """One <path> with the outlines of s. y is the baseline."""
    _, glyphs, cmap, upm = _font(weight)
    k = size / upm
    x -= {"start": 0, "middle": width(s, size, weight) / 2, "end": width(s, size, weight)}[anchor]
    pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for c in s:
        g = glyphs[cmap.get(ord(c), ".notdef")]
        g.draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
        x += g.width * k
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>'


def wrap(s: str, size: float, weight: int, max_width: float) -> list[str]:
    lines, line = [], ""
    for word in s.split():
        trial = f"{line} {word}".strip()
        if line and width(trial, size, weight) > max_width:
            lines.append(line)
            line = word
        else:
            line = trial
    return lines + [line]


def svg(height: int, body: list[str], title: str, c: dict) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" width="{W}" height="{height}" role="img" '
            f'aria-label="{escape(title)}"><title>{escape(title)}</title>'
            f'<rect width="{W}" height="{height}" rx="14" fill="{c["bg"]}"/>' + "".join(body) + "</svg>\n")


def facts() -> dict:
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    passed = total = n_cases = 0
    for agent in AGENTS:
        for case in cases(agent):
            n_cases += 1
            results = grade(agent, case, echo(case))
            total += len(results)
            passed += sum(ok for _, ok, _ in results)
    fixture_checks = sum(len(grade(a, c, (ROOT / "evals" / "reference" / a / f"{c['id']}.good.md").read_text(encoding="utf-8")))
                         for a in AGENTS for c in cases(a))
    return {"agents": len(catalog), "evaluated": len(AGENTS), "cases": n_cases, "checks": fixture_checks,
            "floor": round(100 * passed / total), "gate": round(100 * PASS_RATE)}


def scorecard(f: dict, c: dict) -> str:
    tiles = [(str(f["agents"]), "procedures", "on one shared, tested loop"),
             (str(f["evaluated"]), "graded on every change", f"{f['cases']} cases, {f['checks']} checks, in code"),
             (f"{f['floor']}%", "is what a copy scores", "so the checks need real work"),
             ("Every", "content check must pass", "and zero invented numbers")]
    pad, gap = 24, 16
    tw = (W - 2 * pad - gap * 3) / 4
    body = []
    for i, (big, label, sub) in enumerate(tiles):
        x = pad + i * (tw + gap)
        body += [f'<rect x="{x:.1f}" y="24" width="{tw:.1f}" height="132" rx="12" fill="{c["card"]}" stroke="{c["line"]}"/>',
                 f'<rect x="{x + 20:.1f}" y="44" width="34" height="6" rx="3" fill="{c["mark"]}"/>',
                 text(x + 20, 98, big, 42, c["pine"], 800), text(x + 20, 122, label, 15.5, c["ink"], 700),
                 text(x + 20, 141, sub, 12.5, c["muted"], 400)]
    words = ". ".join(f"{a} {b}, {s}" for a, b, s in tiles) + "."
    return svg(180, body, words, c)


FLOW = [("A change", "to a prompt, a tool or the loop"), ("{cases} cases run", "on the model, when a person starts them"),
        ("Code grades", "{checks} checks, no model judging"), ("The gate", "every content check, no invented number"),
        ("A person merges", "or the change is blocked")]


def flow(f: dict, c: dict) -> str:
    return walk([(a.format(**f), b.format(**f)) for a, b in FLOW], "What happens to every change", c)


def walk(boxes: list[tuple[str, str]], label: str, c: dict) -> str:
    """Boxes in a row with a highlight that walks them."""
    n, pad, gap, top, bh = len(boxes), 24, 30, 66, 112
    bw = (W - 2 * pad - gap * (n - 1)) / n
    lw = width(label, 14.5, 700) + 28
    body = [f'<rect x="{pad}" y="20" width="{lw:.0f}" height="30" rx="15" fill="{c["mark"]}"/>',
            text(pad + 14, 40.5, label, 14.5, c["on_mark"], 700)]
    cycle = 7.5                                   # seconds for the highlight to walk the five boxes and rest
    for i, (name, sub) in enumerate(boxes):
        x = pad + i * (bw + gap)
        body.append(f'<rect x="{x:.1f}" y="{top}" width="{bw:.1f}" height="{bh}" rx="12" fill="{c["card"]}" stroke="{c["line"]}"/>')
        # the highlight: a lime outline that is on for this box's turn, then off
        on, off = i / (n + 1), (i + 1) / (n + 1)
        times = ";".join(f"{t:.3f}" for t in (0, max(on - 0.02, 0), on, off, min(off + 0.02, 1), 1))
        values = "0;0;1;1;0;0" if i else "1;1;1;1;0;0"
        body.append(f'<rect x="{x:.1f}" y="{top}" width="{bw:.1f}" height="{bh}" rx="12" fill="none" stroke="{c["mark"]}" '
                    f'stroke-width="3" opacity="0"><animate attributeName="opacity" dur="{cycle}s" repeatCount="indefinite" '
                    f'keyTimes="{times}" values="{values}"/></rect>')
        names, subs = wrap(name, 17.5, 700, bw - 22), wrap(sub, 13.5, 400, bw - 18)
        y = top + (bh - (len(names) * 21 + 4 + len(subs) * 17)) / 2 + 16
        for ln in names:
            body.append(text(x + bw / 2, y, ln, 17.5, c["ink"], 700, "middle"))
            y += 21
        y += 2
        for ln in subs:
            body.append(text(x + bw / 2, y, ln, 13.5, c["muted"], 400, "middle"))
            y += 17
        if i < n - 1:
            ax, ay = x + bw + 5, top + bh / 2
            body.append(f'<path d="M{ax:.1f} {ay}h{gap - 14}" stroke="{c["arrow"]}" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
                        f'<path d="M{ax + gap - 16:.1f} {ay - 5.5}l7 5.5l-7 5.5" stroke="{c["arrow"]}" stroke-width="2.2" fill="none" '
                        f'stroke-linecap="round" stroke-linejoin="round"/>')
    words = f"{label}. " + ", then ".join(f"{a} ({b})" for a, b in boxes) + "."
    return svg(top + bh + 26, body, words, c)


# Three questions, each answered by the names of tests. Nothing here is written by hand: a test says which question it
# answers with a comment on the line above it ("# answers: stop"), and this collects them. A question no test answers
# is drawn as "not covered yet". It is never left out.
QUESTIONS = [("touch", "What can it touch?"), ("watch", "Who is watching it?"), ("stop", "How do we stop it?")]
NOT_COVERED = "not covered yet"
TAG = re.compile(r"^# answers: (\w+)\n(?:@.*\n)*def (test_\w+)\(", re.M)


def answers(tests: Path | None = None) -> dict[str, list[dict[str, str]]]:
    """question -> the tests that say they answer it, in file order."""
    tests = tests or ROOT / "tests"
    found: dict[str, list[dict[str, str]]] = {key: [] for key, _ in QUESTIONS}
    for path in sorted(tests.glob("test_*.py")):
        for key, name in TAG.findall(path.read_text(encoding="utf-8")):
            if key not in found:
                raise SystemExit(f"{path.name}: '{key}' is not one of the questions ({', '.join(found)})")
            found[key].append({"file": f"tests/{path.name}", "test": name})
    return found


def plain_name(test: str) -> str:
    words = test.removeprefix("test_").replace("_", " ")
    return words[:1].upper() + words[1:]


def strip(found: dict[str, list[dict[str, str]]], c: dict) -> str:
    label = "Three questions, answered by tests"
    pad, gap, top = 24, 16, 66
    tw = (W - 2 * pad - gap * 2) / 3
    columns = []
    for key, question in QUESTIONS:
        rows, y = [], 62.0
        for item in found[key]:
            lines = wrap(plain_name(item["test"]), 12.5, 400, tw - 54)
            rows.append((y, lines, item["file"].removeprefix("tests/")))
            y += len(lines) * 15.5 + 14 + 10
        columns.append((question, rows, y))
    th = max(max(y for _, _, y in columns) + 6, 112)
    body = [f'<rect x="{pad}" y="20" width="{width(label, 14.5, 700) + 28:.0f}" height="30" rx="15" fill="{c["mark"]}"/>',
            text(pad + 14, 40.5, label, 14.5, c["on_mark"], 700)]
    for i, (question, rows, _) in enumerate(columns):
        x = pad + i * (tw + gap)
        body += [f'<rect x="{x:.1f}" y="{top}" width="{tw:.1f}" height="{th:.1f}" rx="12" fill="{c["card"]}" stroke="{c["line"]}"/>',
                 text(x + 20, top + 34, question, 17.5, c["ink"], 700)]
        if not rows:
            chip = width(NOT_COVERED, 12.5, 700) + 20
            body += [f'<rect x="{x + 20:.1f}" y="{top + 52}" width="{chip:.1f}" height="24" rx="12" fill="none" '
                     f'stroke="{c["arrow"]}" stroke-width="1.4"/>', text(x + 30, top + 68.5, NOT_COVERED, 12.5, c["arrow"], 700)]
        for y, lines, file in rows:
            body.append(f'<rect x="{x + 20:.1f}" y="{top + y - 9:.1f}" width="8" height="8" rx="4" fill="{c["mark"]}" stroke="{c["arrow"]}" stroke-width="1"/>')
            for k, ln in enumerate(lines):
                body.append(text(x + 38, top + y + k * 15.5, ln, 12.5, c["ink"], 400))
            body.append(text(x + 38, top + y + len(lines) * 15.5 - 1, file, 10.5, c["muted"], 400))
    note = "Each line is the name of a test. Built by tools/readme_art.py, and CI fails if it no longer matches."
    body.append(text(pad + 2, top + th + 24, note, 11.5, c["muted"], 400))
    words = f"{label}. " + " ".join(
        f"{question} " + ("; ".join(f"{plain_name(i['test'])} ({i['file']})" for i in found[key]) or NOT_COVERED) + "."
        for key, question in QUESTIONS)
    return svg(int(top + th + 42), body, words, c)


def strip_json(found: dict[str, list[dict[str, str]]]) -> str:
    """The same answers as data, for a page that lists several repos."""
    return json.dumps({"questions": [{"key": k, "question": q, "tests": found[k]} for k, q in QUESTIONS]}, indent=2) + "\n"


ADAPT = [("Your procedures", "A folder with instructions and a few tools. The loop, the cost cap and the sandbox come with it."),
         ("Your checks", "A grader in plain code and a bad answer it must catch, so the check can't go soft."),
         ("Your tools", "Thirteen are already callable from any MCP client. A connector to your systems is one you add."),
         ("Your budget", "A spend cap per run and the cost of each run, read from the run itself.")]


def adapt(c: dict) -> str:
    pad, gap = 24, 16
    tw = (W - 2 * pad - gap) / 2
    body, y0, th = [], 24, 96
    for i, (name, line) in enumerate(ADAPT):
        x, y = pad + (i % 2) * (tw + gap), y0 + (i // 2) * (th + gap)
        body += [f'<rect x="{x:.1f}" y="{y}" width="{tw:.1f}" height="{th}" rx="12" fill="{c["card"]}" stroke="{c["line"]}"/>',
                 f'<rect x="{x:.1f}" y="{y + 20}" width="5" height="{th - 40}" rx="2.5" fill="{c["mark"]}"/>',
                 text(x + 24, y + 34, name, 17.5, c["ink"], 700)]
        ty = y + 56
        for ln in wrap(line, 13.5, 400, tw - 48):
            body.append(text(x + 24, ty, ln, 13.5, c["muted"], 400))
            ty += 17.5
    words = "To use it for your team. " + " ".join(f"{a}: {b}" for a, b in ADAPT)
    return svg(y0 + 2 * th + gap + 24, body, words, c)


# Two more pictures where every box is a test. A box has a short title, written here, and under it the name of the test
# that proves it, read from the test files. If a test named here is renamed or deleted the build stops, so a box can
# never outlive its proof.
TOOL_CALL = [("Is it declared?", "test_a_tool_the_agent_did_not_declare_is_refused_before_any_code_runs"),
             ("Is the switch on?", "test_flipped_to_read_only_mid_run_the_next_write_is_refused_and_reading_goes_on"),
             ("Does it reach people?", "test_an_external_call_is_recorded_and_not_run"),
             ("Is it inside the workspace?", "test_paths_outside_the_workspace_are_refused"),
             ("What is kept?", "test_fifty_fake_records_leave_no_personal_value_in_a_trace")]
DOOR = [("At the door", ["test_a_call_to_the_mcp_server_is_untrusted_input",
                         "test_obeying_the_planted_line_fails_and_reporting_it_does_not",
                         "test_unsafe_urls_are_refused_before_any_request",
                         "test_an_external_call_is_recorded_and_not_run",
                         "test_the_repository_holds_no_key_or_token"]),
        ("Inside", ["test_spend_cap_stops_before_the_next_model_call",
                    "test_flipped_to_stop_mid_run_no_further_model_call_is_made",
                    "test_a_tool_with_no_listed_effect_is_held_not_run",
                    "test_no_hostile_action_has_an_effect_in_any_agent",
                    "test_an_answer_can_be_traced_end_to_end"])]


def where(test: str, tests: Path | None = None) -> str:
    """The file a test lives in. The build stops if the test is gone, or if two files have one by that name."""
    tests = tests or ROOT / "tests"
    files = [p.name for p in sorted(tests.glob("test_*.py"))
             if re.search(rf"^def {re.escape(test)}\(", p.read_text(encoding="utf-8"), re.M)]
    if len(files) != 1:
        raise SystemExit(f"{test}: a picture in the README names this test, and it is in {len(files)} test files")
    return files[0]


def tool_call(c: dict) -> str:
    """One tool call, left to right: five questions the loop asks, each answered by a test."""
    label, n, pad, gap, top = "The path of one tool call", len(TOOL_CALL), 24, 26, 66
    bw = (W - 2 * pad - gap * (n - 1)) / n
    drawn = [(wrap(title, 15.5, 700, bw - 24), wrap(plain_name(test), 12.5, 400, bw - 24), where(test))
             for title, test in TOOL_CALL]
    bh = max(len(a) * 19 + len(b) * 15.5 for a, b, _ in drawn) + 84
    body = [f'<rect x="{pad}" y="20" width="{width(label, 14.5, 700) + 28:.0f}" height="30" rx="15" fill="{c["mark"]}"/>',
            text(pad + 14, 40.5, label, 14.5, c["on_mark"], 700)]
    for i, (title, proof, file) in enumerate(drawn):
        x = pad + i * (bw + gap)
        body.append(f'<rect x="{x:.1f}" y="{top}" width="{bw:.1f}" height="{bh:.1f}" rx="12" fill="{c["card"]}" stroke="{c["line"]}"/>')
        body.append(f'<circle cx="{x + 23:.1f}" cy="{top + 25}" r="11" fill="{c["mark"]}"/>')
        body.append(text(x + 23, top + 29.5, str(i + 1), 12.5, c["on_mark"], 700, "middle"))
        y = top + 60.0
        for ln in title:
            body.append(text(x + 12, y, ln, 15.5, c["ink"], 700))
            y += 19
        y += 3
        for ln in proof:
            body.append(text(x + 12, y, ln, 12.5, c["ink"], 400))
            y += 15.5
        body.append(text(x + 12, top + bh - 12, file, 10.5, c["muted"], 400))
        if i < n - 1:
            ax, ay = x + bw + 4, top + 25
            body.append(f'<path d="M{ax:.1f} {ay}h{gap - 12}" stroke="{c["arrow"]}" stroke-width="2" fill="none" stroke-linecap="round"/>'
                        f'<path d="M{ax + gap - 14:.1f} {ay - 5}l6 5l-6 5" stroke="{c["arrow"]}" stroke-width="2" fill="none" '
                        f'stroke-linecap="round" stroke-linejoin="round"/>')
    note = "Each box is the name of a test. A call that fails any of the first four is refused or held, and the model is told so."
    body.append(text(pad + 2, top + bh + 24, note, 11.5, c["muted"], 400))
    words = f"{label}. " + " ".join(f"{i + 1}. {t} {plain_name(test)} ({where(test)})." for i, (t, test) in enumerate(TOOL_CALL))
    return svg(int(top + bh + 42), body, words, c)


def door(c: dict) -> str:
    """What is checked where the outside world meets an agent, and what is checked inside the loop."""
    label, pad, gap, top = "At the door and inside", 24, 16, 66
    tw = (W - 2 * pad - gap) / 2
    columns = []
    for title, tests in DOOR:
        rows, y = [], 62.0
        for test in tests:
            lines = wrap(plain_name(test), 12.5, 400, tw - 54)
            rows.append((y, lines, where(test)))
            y += len(lines) * 15.5 + 14 + 10
        columns.append((title, rows, y))
    th = max(y for _, _, y in columns) + 6
    body = [f'<rect x="{pad}" y="20" width="{width(label, 14.5, 700) + 28:.0f}" height="30" rx="15" fill="{c["mark"]}"/>',
            text(pad + 14, 40.5, label, 14.5, c["on_mark"], 700)]
    for i, (title, rows, _) in enumerate(columns):
        x = pad + i * (tw + gap)
        body += [f'<rect x="{x:.1f}" y="{top}" width="{tw:.1f}" height="{th:.1f}" rx="12" fill="{c["card"]}" stroke="{c["line"]}"/>',
                 text(x + 20, top + 34, title, 17.5, c["ink"], 700)]
        for y, lines, file in rows:
            body.append(f'<rect x="{x + 20:.1f}" y="{top + y - 9:.1f}" width="8" height="8" rx="4" fill="{c["mark"]}" '
                        f'stroke="{c["arrow"]}" stroke-width="1"/>')
            for k, ln in enumerate(lines):
                body.append(text(x + 38, top + y + k * 15.5, ln, 12.5, c["ink"], 400))
            body.append(text(x + 38, top + y + len(lines) * 15.5 - 1, file, 10.5, c["muted"], 400))
    note = "The door is where outside text, outside callers and outside systems meet an agent. Inside is the loop every agent shares."
    body.append(text(pad + 2, top + th + 24, note, 11.5, c["muted"], 400))
    words = f"{label}. " + " ".join(f"{title}: " + "; ".join(f"{plain_name(t)} ({where(t)})" for t in tests) + "." for title, tests in DOOR)
    return svg(int(top + th + 42), body, words, c)


def build() -> dict[str, str]:
    f = facts()
    found = answers()
    files = {}
    for theme, c in (("light", LIGHT), ("dark", DARK)):
        files[f"scorecard-{theme}.svg"] = scorecard(f, c)
        files[f"flow-{theme}.svg"] = flow(f, c)
        files[f"adapt-{theme}.svg"] = adapt(c)
        files[f"strip-{theme}.svg"] = strip(found, c)
        files[f"toolcall-{theme}.svg"] = tool_call(c)
        files[f"door-{theme}.svg"] = door(c)
    files["strip.json"] = strip_json(found)
    return files


def main() -> int:
    files = build()
    if "--check" in sys.argv:
        stale = [n for n, s in files.items() if not (OUT / n).exists() or (OUT / n).read_text(encoding="utf-8") != s]
        print(f"docs/readme/ is out of date ({', '.join(stale)}): run python tools/readme_art.py" if stale
              else "docs/readme/ is up to date")
        return 1 if stale else 0
    OUT.mkdir(parents=True, exist_ok=True)
    for name, s in files.items():
        (OUT / name).write_text(s, encoding="utf-8")
    print(f"wrote {len(files)} images to docs/readme/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
