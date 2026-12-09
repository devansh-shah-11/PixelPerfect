"""Crash rate against VLM calls per flight, one row per (sweep, policy), as CSV for the report's pgfplots figure.

    python -m eval.report_points --sweep v3=results/sweeps/cone_vlm_response_v3 [--sweep v4=...] \
        --out report/figures/crash_vs_calls.csv

Columns: sweep, policy, label (LaTeX-safe policy name), flights, crashes, crash_rate, crash_lo, crash_hi (Wilson 95%), calls_per_flight, success.
Reads only logged ``results.jsonl`` files (CLAUDE.md rule 6), so the figure is regenerated, never typed in.
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

from eval.metrics import by_policy, read_results, wilson_ci

FIELDS = ["sweep", "policy", "label", "flights", "crashes", "crash_rate", "crash_lo", "crash_hi", "calls_per_flight", "success"]


def points(name: str, sweep_dir: str | Path) -> list[dict]:
    """One row per policy in ``<sweep_dir>/results.jsonl``."""
    rows = []
    for policy, eps in sorted(by_policy(read_results(Path(sweep_dir) / "results.jsonl")).items()):
        n, k = len(eps), sum(bool(e.crashed) for e in eps)
        lo, hi = wilson_ci(k, n)
        rows.append({
            "sweep": name, "policy": policy, "label": policy.replace("_", "-"), "flights": n, "crashes": k,
            "crash_rate": round(k / n, 4), "crash_lo": round(lo, 4), "crash_hi": round(hi, 4),
            "calls_per_flight": round(sum(e.n_calls for e in eps) / n, 3),
            "success": round(sum(bool(e.reached_goal) for e in eps) / n, 4),
        })
    return rows


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--sweep", action="append", required=True, help="name=sweep_dir (repeatable)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    rows = []
    for spec in a.sweep:
        name, _, path = spec.partition("=")
        rows += points(name, path)
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} rows -> {out}")


if __name__ == "__main__":
    main()
