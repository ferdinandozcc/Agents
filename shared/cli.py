"""Command line for the whole library.

    python -m shared.cli list [--category product] [--tested evaluated]
    python -m shared.cli show status_report
    python -m shared.cli run status_report "Draft this week's status report"
    python -m shared.cli chat prd_writer
"""
from __future__ import annotations

import argparse
import json
import sys

from shared.catalog import CATALOG


def _catalog() -> list[dict]:
    return json.loads(CATALOG.read_text())


def _find(agent_id: str) -> dict:
    for rec in _catalog():
        if rec["id"] == agent_id:
            return rec
    sys.exit(f"unknown agent: {agent_id} (try: python -m shared.cli list)")


def _instance(rec: dict):
    from evals.discover import ROOT, load
    _, cls = load(ROOT / rec["path"])
    return cls()


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="agents", description="Run any agent in the library.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    ls = sub.add_parser("list", help="list agents")
    ls.add_argument("--category")
    ls.add_argument("--tested", choices=["evaluated", "structural"])
    sub.add_parser("show", help="show one agent").add_argument("id")
    run = sub.add_parser("run", help="run one agent on one task and print the result")
    run.add_argument("id")
    run.add_argument("task")
    run.add_argument("--usage", action="store_true", help="print tokens (and cost, if rates are set) to stderr")
    sub.add_parser("chat", help="interactive session with one agent").add_argument("id")
    args = ap.parse_args(argv)

    if args.cmd == "list":
        rows = [r for r in _catalog()
                if (not args.category or r["category"] == args.category)
                and (not args.tested or r["tested"] == args.tested)]
        for r in rows:
            print(f"{r['id']:<32} {r['category']:<12} {r['tested']:<11} {r['description']}")
        print(f"\n{len(rows)} agents", file=sys.stderr)
    elif args.cmd == "show":
        print(json.dumps(_find(args.id), indent=2))
    elif args.cmd == "run":
        agent = _instance(_find(args.id))
        print(agent.run(args.task))
        if args.usage:
            print(json.dumps(agent.usage.as_dict()), file=sys.stderr)
    elif args.cmd == "chat":
        _instance(_find(args.id)).chat()
    return 0


if __name__ == "__main__":
    sys.exit(main())
