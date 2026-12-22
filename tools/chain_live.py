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
# chain -> (its folder, its example input, the folder it writes in the workspace)
CHAINS = {"release": ("release_pipeline", "prd.md", "release"), "weekly": ("weekly_synthesis", "weekly.csv", "weekly")}


def pipeline(chain: str = "release") -> Any:
    folder = CHAINS[chain][0]
    spec = importlib.util.spec_from_file_location(folder, ROOT / "product" / folder / "pipeline.py")
    if spec is None or spec.loader is None:
        raise SystemExit(f"the {chain} chain could not be loaded")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[folder] = mod
    spec.loader.exec_module(mod)
    return mod


def run(repeat: int, out: Path, *, chain: str = "release", shipped: str = "all-but-last", version: str = "2.4",
        **kw: Any) -> list[dict]:
    """Run the chain `repeat` times, each in its own workspace. Returns what each run came back with."""
    folder, example, written = CHAINS[chain]
    mod = pipeline(chain)
    results = []
    for n in range(1, repeat + 1):
        work = Path(tempfile.mkdtemp(prefix="chain-"))
        shutil.copy(ROOT / "product" / folder / "example" / example, work / example)
        os.environ["AGENT_WORKSPACE"] = str(work)
        if chain == "release":
            res = asdict(mod.run(example, shipped=[shipped], version=version, **kw))
        else:
            res = asdict(mod.run(example, **kw))
        res["chain_name"] = chain
        kept = out / f"run-{n}"
        kept.mkdir(parents=True, exist_ok=True)
        if (work / written).is_dir():
            shutil.copytree(work / written, kept, dirs_exist_ok=True)
        (kept / "result.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
        results.append(res)
        shutil.rmtree(work, ignore_errors=True)
    return results


def _made(r: dict) -> str:
    if r.get("chain_name") == "weekly":
        left = "; ".join(f"{a}: {line.split(' | ')[0]}" for a, line in r["unmentioned"].items())
        return f"{r['facts']} facts, {len(r['versions'])} versions" + (f". Biggest change not mentioned, {left}" if left else "")
    left = ", ".join(r["unmentioned"])
    return (f"{len(r['requirements'])} requirements, {len(r['stories'])} stories, {len(r['notes'])} notes"
            + (f". Shipped and in no note: {left}" if left else ""))


def summary(results: list[dict]) -> str:
    done = [r for r in results if r["status"] == "done"]
    costs = [r["cost_usd"] for r in results]
    spent = "not known (no prices set)" if any(c is None for c in costs) else f"{sum(costs):.4f} USD"
    name = results[0].get("chain_name", "release") if results else "release"
    lines = [f"# Chain, live: {len(done)} of {len(results)} runs finished", "",
             f"The {name} chain on its example input. Spent: {spent}.", "",
             "| Run | Result | What it made | Why it stopped |", "|---|---|---|---|"]
    for n, r in enumerate(results, 1):
        lines.append(f"| {n} | {r['status']} | {_made(r)} | {r['reason'] or '-'} |")
    lines += ["", "A run that stopped is a finding, not a fault of the run: read why. One to three runs say whether the chain "
              "can finish on a real model. They don't say how often it will."]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Run the release chain on the real model and report how often it finished.")
    ap.add_argument("--live", action="store_true", help="really call the model. Without it nothing runs")
    ap.add_argument("--chain", default="release", choices=sorted(CHAINS))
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
    results = run(args.repeat, out, chain=args.chain)
    text = summary(results)
    (out / "summary.md").write_text(text, encoding="utf-8")
    print(text)
    return 0 if all(r["status"] == "done" for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
