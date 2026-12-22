"""Run a coded chain on the real model, a few times, and say how often it finished and why it stopped when it didn't.

    python tools/chain_live.py --live --repeat 3

This spends. Each run of the chain is capped by AGENT_MAX_COST_USD (one cap for the whole chain), so the most a call
can cost is that cap times --repeat. It is started by a person, from the "Chain, live" workflow: a coding agent never
runs it. Without --live it does nothing, and without an API key it fails, because a run that judged nothing is not a
pass.

Each run gets a fresh workspace with the example PRD. Its stories, notes and trace are kept under chain-results/run-N/
with what the chain returned, so a person can read what the model actually wrote.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import shutil
import sys
import tempfile
from dataclasses import asdict
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
EXAMPLE = ROOT / "product" / "release_pipeline" / "example" / "prd.md"


def pipeline() -> Any:
    spec = importlib.util.spec_from_file_location("release_pipeline", ROOT / "product" / "release_pipeline" / "pipeline.py")
    if spec is None or spec.loader is None:
        raise SystemExit("the release pipeline could not be loaded")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["release_pipeline"] = mod
    spec.loader.exec_module(mod)
    return mod


def run(repeat: int, out: Path, *, shipped: str = "all-but-last", version: str = "2.4", **kw: Any) -> list[dict]:
    """Run the chain `repeat` times, each in its own workspace. Returns what each run came back with."""
    chain = pipeline()
    results = []
    for n in range(1, repeat + 1):
        work = Path(tempfile.mkdtemp(prefix="chain-"))
        shutil.copy(EXAMPLE, work / "prd.md")
        os.environ["AGENT_WORKSPACE"] = str(work)
        res = asdict(chain.run("prd.md", shipped=[shipped], version=version, **kw))
        kept = out / f"run-{n}"
        kept.mkdir(parents=True, exist_ok=True)
        if (work / "release").is_dir():
            shutil.copytree(work / "release", kept, dirs_exist_ok=True)
        (kept / "result.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
        results.append(res)
        shutil.rmtree(work, ignore_errors=True)
    return results


def summary(results: list[dict]) -> str:
    done = [r for r in results if r["status"] == "done"]
    costs = [r["cost_usd"] for r in results]
    spent = "not known (no prices set)" if any(c is None for c in costs) else f"{sum(costs):.4f} USD"
    lines = [f"# Chain, live: {len(done)} of {len(results)} runs finished", "",
             f"Release pipeline on the example PRD. Spent: {spent}.", "",
             "| Run | Result | Requirements | Stories | Notes | Shipped, in no note | Why it stopped |", "|---|---|---|---|---|---|---|"]
    for n, r in enumerate(results, 1):
        lines.append(f"| {n} | {r['status']} | {len(r['requirements'])} | {len(r['stories'])} | {len(r['notes'])} | "
                     f"{', '.join(r['unmentioned']) or '-'} | {r['reason'] or '-'} |")
    lines += ["", "A run that stopped is a finding, not a fault of the run: read why. One to three runs say whether the chain "
              "can finish on a real model. They don't say how often it will."]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Run the release chain on the real model and report how often it finished.")
    ap.add_argument("--live", action="store_true", help="really call the model. Without it nothing runs")
    ap.add_argument("--repeat", type=int, default=1, choices=(1, 2, 3))
    ap.add_argument("--out", default="chain-results")
    args = ap.parse_args(argv)
    if not args.live:
        print("Nothing ran. This calls the paid model, so it needs --live, and a person starts it.")
        return 2
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("ANTHROPIC_API_KEY is not set, so nothing was judged. That is not a pass.")
        return 1
    if not os.environ.get("AGENT_MAX_COST_USD"):
        print("AGENT_MAX_COST_USD is not set. A live run of a chain needs its spend cap.")
        return 1
    out = Path(args.out)
    results = run(args.repeat, out)
    text = summary(results)
    (out / "summary.md").write_text(text, encoding="utf-8")
    print(text)
    return 0 if all(r["status"] == "done" for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
