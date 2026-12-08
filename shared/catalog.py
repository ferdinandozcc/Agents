"""The agent catalog: one generated record per agent, so 108 folders behave like one library.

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

CATALOG = ROOT / "catalog.json"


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
            "tested": "evaluated" if rel in evaluated else "structural",
            "eval_cases": f"evals/cases/{evaluated[rel]}.json" if rel in evaluated else None,
        })
    return records


def render(records: list[dict]) -> str:
    return json.dumps(records, indent=2, ensure_ascii=False) + "\n"


def main(argv: list[str]) -> int:
    text = render(build())
    if "--check" in argv:
        if not CATALOG.exists() or CATALOG.read_text() != text:
            print("catalog.json is out of date: run `python -m shared.catalog`", file=sys.stderr)
            return 1
        print(f"catalog.json is current ({len(json.loads(text))} agents)")
        return 0
    CATALOG.write_text(text)
    print(f"wrote {CATALOG.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
