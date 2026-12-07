"""Score detector judges on the frame bank, side by side with the VLMs (option 2 of the 2026-12-03 meeting).

    python -m vlm.detector_report --rows results/detector_eval.jsonl results/vlm1_2b_eval.jsonl \\
        --vlm results/vlm_eval.jsonl --run results/bank_runs/da2_small.jsonl --out results/detector_eval

``vlm.eval_bank --detectors`` stores, per frame, every box over the drawn path with the fast stack's estimated depth
under it (``dets``). This rebuilds the detector's score for several variants without rerunning the detector:

* ``near``: keep only boxes the estimated depth puts nearer than this (none = any distance);
* ``classes``: all prompted classes, or only the names of the placed obstacle types ("placed"; map scenery dropped).

Each variant is scored exactly like the VLMs (``vlm.eval_bank.summarize``): cut tuned on val at FPR <= 0.15 and
reported on train, recall per obstacle type with flight-resampled intervals, and, with ``--run``, recall on the frames
the fast stack itself misses (the frames the gate would send). The VLM rows (condition "both", the flight setting)
are added for comparison. Variants are many and all are reported: pick on val, not on the train column.

Several ``--rows`` files (e.g. local detectors on the whole bank, the hosted VLM1 on a sample) are scored on the frames
every detector model has, so all rows compare on one set.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Sequence

from vlm.eval_bank import agreement, fast_miss_report, fast_miss_scores, read_rows, report, summarize

NEAR_M: tuple[float | None, ...] = (None, 8.0, 15.0, 30.0)
PLACED_NAMES = {"wire", "power line", "cable", "pole", "post", "glass panel", "window", "wall", "box", "ball"}
CLASS_SETS: dict[str, set[str] | None] = {"all": None, "placed": PLACED_NAMES}


def variant_score(dets: Sequence[Sequence[Any]], near_m: float | None, names: set[str] | None) -> float:
    """Best box score over the path among boxes that pass the distance and class filters (0 when none does)."""
    keep = [d for d in dets if (near_m is None or d[6] < near_m) and (names is None or d[5] in names)]
    return max((float(d[4]) for d in keep), default=0.0)


def variants(rows: Sequence[dict[str, Any]]) -> list[dict[str, Any]]:
    """One derived row per (detector row, near, class set), with ``confidence`` = the variant's score and the model
    named ``<model> near<m> <classes>``. ``answer`` is left at score > 0; the report tunes its own cut."""
    out = []
    for r in rows:
        if "dets" not in r:
            continue
        for near in NEAR_M:
            for cname, names in CLASS_SETS.items():
                s = variant_score(r["dets"], near, names)
                tag = f"{r['model']} near{'any' if near is None else f'{near:g}'} {cname}"
                out.append({**r, "model": tag, "confidence": s, "answer": s > 0})
    return out


def common_frames(rows: Sequence[dict[str, Any]]) -> set[str]:
    """Frames (stems) that every model in ``rows`` has a row for."""
    by_model: dict[str, set[str]] = {}
    for r in rows:
        by_model.setdefault(r["model"], set()).add(r["stem"])
    return set.intersection(*by_model.values()) if by_model else set()


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--rows", required=True, nargs="+", help="vlm.eval_bank --detectors output (JSONL), one or more")
    p.add_argument("--vlm", help="vlm.eval_bank rows of the VLMs, for comparison (condition 'both' is used)")
    p.add_argument("--run", help="perception.run_bank JSONL: adds recall on the fast stack's own misses")
    p.add_argument("--d-pos", type=float, default=15.0)
    p.add_argument("--d-neg", type=float, default=30.0)
    p.add_argument("--d-safe", type=float, default=8.0)
    p.add_argument("--out", required=True, help="output stem: writes <out>.report.md and <out>.summary.json")
    a = p.parse_args(argv)
    det_rows = [r for f in a.rows for r in read_rows(f) if "dets" in r]
    stems = common_frames(det_rows)
    rows = variants([r for r in det_rows if r["stem"] in stems])
    if not rows:
        raise SystemExit(f"no detector rows (with 'dets') on frames common to all models in {a.rows}")
    if a.vlm:  # the same frames only, so every model is scored on one set
        rows += [r for r in read_rows(a.vlm) if r["condition"] == "both" and r["stem"] in stems]
    summary = summarize(rows, a.d_pos, a.d_neg)
    agree = agreement([r for r in rows if r["model"] == rows[0]["model"]], a.d_pos)
    text = report(summary, agree, a.d_pos, a.d_neg)
    out: dict[str, Any] = {"d_pos": a.d_pos, "d_neg": a.d_neg, "frames": len(stems), "summary": summary}
    if a.run:
        from perception.frame_bank import read_jsonl

        est = {r["stem"]: float(r["corridor_min_est"]) for r in read_jsonl(a.run)}
        fm = fast_miss_scores(rows, est, summary, a.d_safe, a.d_pos, a.d_neg)
        text += "\n" + fast_miss_report(fm, a.d_safe)
        out["fast_misses"] = fm
    stem = Path(a.out)
    stem.parent.mkdir(parents=True, exist_ok=True)
    Path(f"{stem}.report.md").write_text(text + "\n")
    Path(f"{stem}.summary.json").write_text(json.dumps(out, indent=1, default=float))
    print(text)


if __name__ == "__main__":
    main()
