"""Demo videos with a fixed mix of outcomes: fly candidate seeds one by one until each outcome has its quota.

    python -m eval.demo_videos --config configs/sweeps/airsim_cone_vlm_probe.yaml --policy gate_mlp --split val \\
        --seeds 101064 101061 101086 101077 --quota landed=2 crashed=1 lost=1 --out-root results/videos/demo_val

Why a loop and not a fixed seed list: on the A100 the same seed does not always repeat its outcome (simulator frames differ
between runs, AGENT_LOG 2026-12-09), so a seed that crashed in a sweep may land in the video run. Each candidate is flown
and rendered with ``eval.flight_video`` into ``<out-root>/<split>_<seed>_<policy>/``; its outcome counts toward its quota if
that quota is not full yet. Stops when every quota is full or after ``--max-flights``. Resumable: a folder with
``result.json`` is not flown again (only rendered if the video is missing). ``<out-root>/summary.jsonl`` lists every
flight and whether it was picked. Not for test seeds (refused): these are for looking, not for measuring.
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path
from typing import Any

import yaml

from eval.flight_video import fly, render
from eval.sweep import _log_run, apply_overrides


def outcome_of(result: dict[str, Any]) -> str:
    """The flight's outcome label (``extra.outcome``; older results fall back to crashed / landed / stopped)."""
    extra = result.get("extra") or {}
    if extra.get("outcome"):
        return str(extra["outcome"])
    return "crashed" if result.get("crashed") else "landed" if result.get("reached_goal") else "stopped"


def take(outcome: str, quota: dict[str, int], picked: dict[str, int]) -> bool:
    """Count ``outcome`` toward its quota if there is room; True if it was taken."""
    if picked.get(outcome, 0) < quota.get(outcome, 0):
        picked[outcome] = picked.get(outcome, 0) + 1
        return True
    return False


def quota_full(quota: dict[str, int], picked: dict[str, int]) -> bool:
    return all(picked.get(k, 0) >= n for k, n in quota.items())


def parse_quota(items: list[str]) -> dict[str, int]:
    out = {}
    for item in items:
        key, sep, n = item.partition("=")
        if not sep:
            raise SystemExit(f"--quota expects outcome=n, got {item!r}")
        out[key] = int(n)
    return out


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--config", required=True, help="sweep config (simulator, stack, judge, controller, scenario)")
    p.add_argument("--policy", required=True, help="a policy name from the config")
    p.add_argument("--split", required=True, choices=["train", "val"])
    p.add_argument("--seeds", type=int, nargs="+", required=True, help="candidate seeds, tried in this order")
    p.add_argument("--quota", nargs="+", default=["landed=2", "crashed=1", "lost=1"], help="outcome=n ...")
    p.add_argument("--max-flights", type=int, default=25)
    p.add_argument("--out-root", required=True)
    p.add_argument("--fps", type=int, default=10)
    p.add_argument("--set", action="append", default=[], metavar="KEY=VALUE", dest="overrides")
    p.add_argument("--no-log", action="store_true", help="do not append to logs/runs.jsonl (tests)")
    a = p.parse_args(argv)

    cfg = apply_overrides(yaml.safe_load(Path(a.config).read_text()), a.overrides)
    cfg["split"] = a.split
    cfg.pop("final_test_run", None)
    quota, picked = parse_quota(a.quota), {}
    root = Path(a.out_root)
    root.mkdir(parents=True, exist_ok=True)
    t0, flown = time.time(), 0
    rows = []
    for seed in a.seeds:
        if quota_full(quota, picked) or flown >= a.max_flights:
            break
        folder = root / f"{a.split}_{seed}_{a.policy}"
        folder.mkdir(exist_ok=True)
        if not (folder / "result.json").exists():
            fly(cfg, seed, a.policy, folder)
            flown += 1
        if not ((folder / "flight.mp4").exists() or (folder / "flight.gif").exists()):
            render(folder, a.fps)
        result = json.loads((folder / "result.json").read_text())
        outcome = outcome_of(result)
        row = {"split": a.split, "seed": seed, "policy": a.policy, "outcome": outcome, "picked": take(outcome, quota, picked),
               "n_calls": result.get("n_calls"), "crash_family": ((result.get("extra") or {}).get("crash") or {}).get("family"),
               "folder": str(folder)}
        rows.append(row)
        print(json.dumps(row), flush=True)
    (root / "summary.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    done = quota_full(quota, picked)
    print(f"picked {picked} of quota {quota}; {flown} flights flown; {'complete' if done else 'INCOMPLETE'}", flush=True)
    if not a.no_log:
        _log_run(a.config, {**cfg, "seeds": a.seeds}, len(rows), time.time() - t0, "complete" if done else f"incomplete {picked}")


if __name__ == "__main__":
    main()
