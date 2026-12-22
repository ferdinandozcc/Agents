"""The agent catalog: one generated record per agent, so 111 folders behave like one library.

    python -m shared.catalog            # rewrite catalog.json from the code
    python -m shared.catalog --check    # exit 1 if catalog.json is stale (CI runs this)

Each record says what the agent does, which tools it can call and how far it is tested:
  evaluated   graded on real cases for correctness (no invented numbers, nothing missing, maths right)
  structural  loads, has its own prompt, declares valid tools, handles every tool, completes the loop
"""
from __future__ import annotations

import json
import sys

from evals.discover import ROOT, agent_paths, description, load
from evals.run import AGENTS as EVALUATED
from shared import effects

CATALOG = ROOT / "catalog.json"
CATALOG_MD = ROOT / "CATALOG.md"
COMMON = {"read_file", "write_file", "get_current_time"}
WEB = {"fetch_url", "web_search", "search_web"}
CATEGORY_TITLES = {"product": "Product", "operations": "Operations and programme management", "engineering": "Engineering",
                   "data": "Data and analytics", "sales": "Sales", "marketing": "Marketing", "personal": "Personal productivity"}


def works_with(tools: list[str]) -> str:
    """What an agent reads. None of them connects to company systems out of the box."""
    own = [t for t in tools if t not in COMMON | WEB]
    if own and WEB & set(tools):
        return "your input + the public web + its own local tools"
    if own:
        return "your input + its own local tools"
    if WEB & set(tools):
        return "your input + the public web"
    return "your input (text or files)"


TOUCH = {effects.READ: "reads files", effects.WRITE: "writes files", effects.STATE: "keeps its own data file",
         effects.NETWORK: "asks the web", effects.EXTERNAL: "sends, after a person approves"}


def touches(tools: list[str]) -> list[str]:
    """What the agent's tools can do to the world, from shared/effects.py, in a fixed order. Empty means nothing."""
    kinds = {effects.effect_of(t) for t in tools}
    return [k for k in effects.KINDS if k in kinds and k != effects.NONE]


def build() -> list[dict]:
    evaluated = {path: agent_id for agent_id, (path, _) in EVALUATED.items()}
    records = []
    for path in agent_paths():
        mod, cls = load(path)
        rel = str(path.relative_to(ROOT))
        category, folder = path.relative_to(ROOT).parts[:2]
        records.append({
            "id": folder,
            "category": category,
            "class": cls.__name__ if cls else None,
            "path": rel,
            "description": description(mod),
            "tools": [t["name"] for t in (cls.tools if cls else [])],
            "works_with": works_with([t["name"] for t in (cls.tools if cls else [])]),
            "touches": touches([t["name"] for t in (cls.tools if cls else [])]),
            "tested": "evaluated" if rel in evaluated else "structural",
            "eval_cases": f"evals/cases/{evaluated[rel]}.json" if rel in evaluated else None,
        })
    return records


def render(records: list[dict]) -> str:
    return json.dumps(records, indent=2, ensure_ascii=False) + "\n"


def render_md(records: list[dict]) -> str:
    out = ["# Agent catalog", "",
           "Generated from the code by `python -m shared.catalog`; CI fails if it is out of date.", "",
           "Every agent works on what you give it: pasted text or files in its workspace. Some can also read the public "
           "web, and some keep local state with their own tools (a few ship with sample data in place of a real system). "
           "None connects to your company's systems out of the box; that is a connector you add.", "",
           "**Can touch** is what the agent's tools can do, taken from `shared/effects.py`: read or write files in its "
           "workspace, keep its own data file, ask the public web, or send something, which waits for a person. "
           "Every agent runs on one model from one vendor, set by `AGENT_MODEL`.", "",
           "**Tested:** *evaluated* means graded on real cases for correctness on every change "
           "(see [evals/](evals/README.md)); *structural* means it loads, its tools are valid and handled, and its loop "
           "completes, also on every change.", ""]
    for cat, title in CATEGORY_TITLES.items():
        rows = [r for r in records if r["category"] == cat]
        out += [f"## {title} ({len(rows)})", "", "| Agent | What it does | Works with | Can touch | Tested |", "|---|---|---|---|---|"]
        out += [f"| [{r['id']}]({r['path'].rsplit('/', 1)[0]}/) | {r['description'].rstrip('.')} | {r['works_with']} "
                f"| {', '.join(TOUCH[k] for k in r['touches']) or 'nothing'} | {r['tested']} |" for r in sorted(rows, key=lambda r: (r["tested"] != "evaluated", r["id"]))]
        out.append("")
    return "\n".join(out)


def main(argv: list[str]) -> int:
    records = build()
    text, md = render(records), render_md(records)
    if "--check" in argv:
        stale = [p.name for p, t in ((CATALOG, text), (CATALOG_MD, md)) if not p.exists() or p.read_text() != t]
        if stale:
            print(f"{', '.join(stale)} out of date: run `python -m shared.catalog`", file=sys.stderr)
            return 1
        print(f"catalog is current ({len(records)} agents)")
        return 0
    CATALOG.write_text(text)
    CATALOG_MD.write_text(md)
    print(f"wrote {CATALOG.name} and {CATALOG_MD.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
