"""Learned read-out (probe) on the frozen VLM's hidden state: "is something in the flight path within d_pos?".

    python -m vlm.probe --features results/vlm_features/qwen8b --results results/sweeps/cone_vlm_data/results.jsonl \\
        --out results/vlm_probe/qwen8b [--d-pos 8 --d-clear 30]

Several data rounds train one probe: give one ``--features`` directory and one ``--results`` file per round (any
order). Rounds must use disjoint seeds, so the seed-grouped folds stay grouped across rounds.

Why: on the 60 train data flights the 8B said yes on ~80% of calls whatever was ahead (AUROC of its yes/no score
0.56 to 0.58, AGENT_LOG 2026-11-28). This fits a linear head on the hidden state ``vlm.features`` stored, with labels
from the simulator's true distances (offline only, CLAUDE.md rule 5). At run time the probe reads only the VLM's
hidden state of the picture.

Labels (D23 cuts; sensitivity via ``--d-pos``): hazard distance = the nearer of a placed obstacle in the corridor
(``d_placed``, family not ground) and map scenery in the flight tube (``d_scenery``). 1 if it is under ``d_pos``,
0 if nothing (ground included) is within ``d_clear``, otherwise the frame is left out.

The data flights are train seeds only, so scoring is by grouped cross-validation, never by frame (rule 4):

* ``seed``: 5 folds over seeds (both flights of a seed, never and always, stay in one fold);
* ``pose``: leave one start pose out (the pose is drawn by seed, so this is also grouped by seed): does the probe
  carry to a part of the map it never saw?

In each outer fold the L2 strength is chosen by an inner 3-fold seed split of the training part only. Reported per
layer: AUROC with a 95% seed-bootstrap interval, recall at FPR 0.15 (the D23 point, read off the pooled out-of-fold
ROC), recall per hazard type, the same for the VLM's own yes/no score on the same frames, and, when the per-flight
logs are readable, the subset depth missed (estimate clear at ``d_pos``, the frames the gate sends). The layer is
picked on seed-CV AUROC, so its number is slightly optimistic; the real test is the closed-loop val sweep.
The final model (fit on all frames) is pickled with the cut at FPR 0.15 on the pooled out-of-fold scores.
"""
from __future__ import annotations

import argparse
import json
import math
import pickle
import time
from pathlib import Path
from typing import Any, Sequence

import numpy as np

from gate.train import LEAK_AUROC, auroc, auroc_ci, cut_at_fpr

D23_FPR = 0.15
C_GRID = (1e-3, 1e-2, 1e-1)


def _num(x: Any) -> float:
    return math.inf if x is None else float(x)


def label(row: dict[str, Any], d_pos: float, d_clear: float,
          clear_ignores_ground: bool = False) -> tuple[int | None, str | None]:
    """(label, kind) of one index row; kind is "placed", "scenery" or "clear"; label None = left out.

    ``clear_ignores_ground``: "clear" means no placed obstacle and no flight-tube scenery within ``d_clear``, whatever
    the ground does. By default a ground hit inside ``d_clear`` blocks "clear" too, and at cruise height (~2.3 m) the
    corridor always meets the ground within ~28 m, so no cruise frame can be clear and the camera height alone
    separates the classes (laptop probe run 2026-12-07, AGENT_LOG). ``d_placed`` is the min over placed boxes and the
    ground (``sim.raycast.corridor_truth``), so an obstacle farther than the ground hit is hidden; on the data flights
    the nearest ground hit is 10.3 m, so no hazard under 8 m is hidden, but one between the ground hit and ``d_clear``
    can be labelled clear."""
    placed = _num(row.get("d_placed"))
    hazard_placed = placed if row.get("family") not in (None, "ground") else math.inf
    scenery = _num(row.get("d_scenery"))
    hazard = min(hazard_placed, scenery)
    if hazard < d_pos:
        return 1, ("scenery" if scenery <= hazard_placed else "placed")
    if min(hazard_placed if clear_ignores_ground else placed, scenery) >= d_clear:
        return 0, "clear"
    return None, None


def poses_of(results_path: str | Path) -> dict[str, int]:
    """episode_id -> start pose index, from a sweep's results.jsonl."""
    out = {}
    for line in Path(results_path).read_text().splitlines():
        if line.strip():
            r = json.loads(line)
            out[r["episode_id"]] = int(r["extra"]["start_index"])
    return out


def depth_estimates(index: Sequence[dict[str, Any]]) -> dict[tuple[str, float], float]:
    """(episode, t) -> corridor_min_est from the per-flight logs named in the index, for the logs that exist here."""
    out: dict[tuple[str, float], float] = {}
    for log in sorted({r["log"] for r in index if r.get("log")}):
        p = Path(log)
        if not p.exists():
            continue
        for line in p.read_text().splitlines():
            if line.strip():
                fr = json.loads(line)
                if fr.get("corridor_min_est") is not None:
                    out[(fr["episode_id"], fr["t"])] = float(fr["corridor_min_est"])
    return out


def _paths(x: str | Path | Sequence[str | Path]) -> list[Path]:
    return [Path(x)] if isinstance(x, (str, Path)) else [Path(v) for v in x]


def _load_layer(features: Sequence[Path], layer: int) -> np.ndarray:
    """Hidden states of one layer for all feature directories, rows in the order of their concatenated indexes."""
    from vlm.features import load

    return np.concatenate([load(f, layer)[1] for f in features], axis=0)


def placed_weights(kinds: np.ndarray) -> np.ndarray:
    """Per-frame weights that give the placed-hazard positives the same total weight as the scenery positives (the
    placed ones are what crashes the drone, and they are few: 49 vs 440 frames in round 1). Other frames weigh 1."""
    w = np.ones(kinds.size)
    n_placed, n_scenery = int((kinds == "placed").sum()), int((kinds == "scenery").sum())
    if n_placed and n_scenery > n_placed:
        w[kinds == "placed"] = n_scenery / n_placed
    return w


def _fit(c: float, X: np.ndarray, y: np.ndarray, w: np.ndarray | None):
    m = _model(c)
    return m.fit(X, y) if w is None else m.fit(X, y, logisticregression__sample_weight=w)


def _model(c: float):
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler

    return make_pipeline(StandardScaler(), LogisticRegression(C=c, class_weight="balanced", max_iter=2000))


def export_head(model: Any, **meta: Any) -> dict[str, Any]:
    """The fitted scaler + logistic head as plain numbers (``probe.json``), so the flight job needs neither pickle nor
    the laptop's sklearn version. ``head_score`` gives the same value as ``model.decision_function``."""
    scaler, lr = model[0], model[-1]
    return {**meta, "mean": scaler.mean_.tolist(), "scale": scaler.scale_.tolist(),
            "coef": lr.coef_[0].tolist(), "intercept": float(lr.intercept_[0])}


def head_score(head: dict[str, Any], h: np.ndarray) -> float:
    """Probe score of one hidden-state vector. The vector is rounded to float16 first, as the training features were
    stored (``vlm.features``), so run-time scores match the ones the cut was set on."""
    x = np.asarray(h, dtype=np.float16).astype(np.float64)
    z = (x - np.asarray(head["mean"])) / np.asarray(head["scale"])
    return float(z @ np.asarray(head["coef"]) + head["intercept"])


def _folds(groups: np.ndarray, k: int, seed: int = 0) -> list[np.ndarray]:
    """k disjoint sets of row indices, whole groups only."""
    g = np.unique(groups)
    rng = np.random.default_rng(seed)
    rng.shuffle(g)
    return [np.flatnonzero(np.isin(groups, part)) for part in np.array_split(g, k) if part.size]


def _pick_c(X: np.ndarray, y: np.ndarray, seeds: np.ndarray, grid: Sequence[float],
            w: np.ndarray | None = None) -> float:
    if len(grid) == 1:
        return grid[0]
    best, best_c = -1.0, grid[0]
    for c in grid:
        s = np.full(y.size, np.nan)
        for te in _folds(seeds, 3, seed=1):
            tr = np.setdiff1d(np.arange(y.size), te)
            if 0 < y[tr].sum() < tr.size:
                s[te] = _fit(c, X[tr], y[tr], None if w is None else w[tr]).decision_function(X[te])
        m = ~np.isnan(s)
        a = auroc(y[m], s[m])
        if a == a and a > best:
            best, best_c = a, c
    return best_c


def out_of_fold(X: np.ndarray, y: np.ndarray, seeds: np.ndarray, test_sets: list[np.ndarray],
                grid: Sequence[float] = C_GRID, w: np.ndarray | None = None) -> tuple[np.ndarray, list[float]]:
    """Out-of-fold probe scores; each outer fold picks C on its own training part."""
    s = np.full(y.size, np.nan)
    cs = []
    for te in test_sets:
        tr = np.setdiff1d(np.arange(y.size), te)
        if not 0 < y[tr].sum() < tr.size:
            continue
        wt = None if w is None else w[tr]
        c = _pick_c(X[tr], y[tr], seeds[tr], grid, wt)
        cs.append(c)
        s[te] = _fit(c, X[tr], y[tr], wt).decision_function(X[te])
    return s, cs


def summarize(y: np.ndarray, s: np.ndarray, seeds: np.ndarray, kinds: np.ndarray,
              subset: np.ndarray | None = None, families: np.ndarray | None = None) -> dict[str, Any]:
    """AUROC [seed-bootstrap CI], recall at FPR 0.15 and per-type recall at that cut, on rows with a score.
    With ``families``, also recall per family of the placed hazards (wire, glass, box, ...) at the same cut."""
    m = ~np.isnan(s) if subset is None else (~np.isnan(s) & subset)
    y, s, seeds, kinds = y[m], s[m], seeds[m], kinds[m]
    fam = families[m] if families is not None else None
    if not 0 < y.sum() < y.size:
        return {"n": int(y.size), "pos": int(y.sum())}
    cut = cut_at_fpr(y, s, D23_FPR)
    lo, hi = auroc_ci(y, s, seeds)
    per = {k: {"n": int((kinds == k).sum()), "recall": float((s[kinds == k] > cut).mean())}
           for k in ("placed", "scenery") if (kinds == k).any()}
    out = {"n": int(y.size), "pos": int(y.sum()), "pos_seeds": len(set(seeds[y == 1])), "auroc": auroc(y, s),
           "auroc_ci": [lo, hi], "cut": cut, "fpr": float((s[y == 0] > cut).mean()),
           "recall": float((s[y == 1] > cut).mean()), "per_type": per}
    if fam is not None:
        placed = kinds == "placed"
        out["per_family"] = {str(f): {"n": int((placed & (fam == f)).sum()), "recall": float((s[placed & (fam == f)] > cut).mean())}
                             for f in sorted(set(fam[placed]))}
    return out


def run(features: str | Path | Sequence[str | Path], results: str | Path | Sequence[str | Path], out: str | Path,
        layers: Sequence[int], d_pos: float = 8.0, d_clear: float = 30.0, grid: Sequence[float] = C_GRID,
        max_alt: float | None = None, clear_ignores_ground: bool = False, model_id: str = "Qwen/Qwen3-VL-8B-Instruct",
        balance_placed: bool = False) -> dict[str, Any]:
    """``max_alt``: keep only frames at or below this height (m). The data flights' clear frames are mostly from
    always-ask flights after a climb (median 8.1 m) and their hazard frames at cruise height (2.35 m), so the camera
    height alone separates them partly (AUROC ~0.66); this checks the probe without that cue.

    ``features`` / ``results``: one directory / file, or one per data round (rows concatenated in the given order).
    ``balance_placed``: weight frames with ``placed_weights`` in every fit (folds, C choice and the final model)."""
    from vlm.features import read_index

    features, out = _paths(features), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    index = [r for f in features for r in read_index(f)]
    if any(r.get("split") == "test" for r in index):
        raise SystemExit("test-split frames in the feature index: probe data is train/val only")
    seeds_of = [{int(r["seed"]) for r in read_index(f)} for f in features]
    for i in range(len(seeds_of)):
        for j in range(i + 1, len(seeds_of)):
            if seeds_of[i] & seeds_of[j]:
                raise SystemExit(f"{features[i]} and {features[j]} share seeds: data rounds must use disjoint seeds")
    pose = {k: v for r in _paths(results) for k, v in poses_of(r).items()}
    lab = [label(r, d_pos, d_clear, clear_ignores_ground) for r in index]
    keep = np.array([lb is not None and (max_alt is None or (r.get("alt") is not None and float(r["alt"]) <= max_alt))
                     for r, (lb, _) in zip(index, lab)])
    lab = [lb_k if k else (None, None) for lb_k, k in zip(lab, keep)]
    y = np.array([lb for lb, _ in lab if lb is not None], dtype=int)
    kinds = np.array([k for lb, k in lab if lb is not None])
    if len(set(y.tolist())) < 2:
        raise SystemExit(f"only one class left (hazard {int(y.sum())}, clear {int((y == 0).sum())}) with d_pos {d_pos}, "
                         f"d_clear {d_clear}, max_alt {max_alt}: loosen the filter (e.g. a smaller --d-clear)")
    rows =[r for r, k in zip(index, keep) if k]
    seeds = np.array([int(r["seed"]) for r in rows])
    poses = np.array([pose.get(r["episode"], -1) for r in rows])
    est = depth_estimates(rows)
    missed = np.array([est.get((r["episode"], r["t"]), -math.inf) >= d_pos for r in rows]) if est else None
    vlm_score = np.array([float(r["score"]) for r in rows])
    has_alt = all(r.get("alt") is not None for r in rows)
    alt_score = -np.array([float(r["alt"]) for r in rows]) if has_alt else None  # baseline: lower camera = hazard
    fams = np.array([str(r.get("family")) for r in rows])
    weights = placed_weights(kinds) if balance_placed else None
    seed_sets = _folds(seeds, 5)
    pose_sets = [np.flatnonzero(poses == p) for p in sorted(set(poses))]

    report: dict[str, Any] = {
        "features": [str(f) for f in features], "balance_placed": balance_placed,
        "placed_weight": float(weights[kinds == "placed"][0]) if weights is not None and (kinds == "placed").any() else 1.0,
        "d_pos": d_pos, "d_clear": d_clear, "max_alt": max_alt,
        "clear_ignores_ground": clear_ignores_ground, "n_frames": len(index), "n_labelled": int(y.size),
        "pos": int(y.sum()), "by_type": {k: int((kinds == k).sum()) for k in ("placed", "scenery", "clear")},
        "n_seeds": len(set(seeds)), "poses": {int(p): int((poses == p).sum()) for p in sorted(set(poses))},
        "depth_missed_known": missed is not None,
        "vlm_score": {"seed_cv": summarize(y, vlm_score, seeds, kinds, families=fams),
                      **({"depth_missed": summarize(y, vlm_score, seeds, kinds, missed, fams)} if missed is not None else {})},
        **({"height_only": {"seed_cv": summarize(y, alt_score, seeds, kinds),
                            **({"depth_missed": summarize(y, alt_score, seeds, kinds, missed)} if missed is not None else {})}}
           if alt_score is not None else {}),
        "layers": {},
    }
    oof: dict[int, np.ndarray] = {}
    for layer in layers:
        X = _load_layer(features, layer)[keep]
        s_seed, c_seed = out_of_fold(X, y, seeds, seed_sets, grid, weights)
        s_pose, c_pose = out_of_fold(X, y, seeds, pose_sets, grid, weights)
        oof[layer] = s_seed
        per_pose = {int(p): summarize(y, s_pose, seeds, kinds, poses == p).get("auroc") for p in sorted(set(poses))}
        entry = {"seed_cv": summarize(y, s_seed, seeds, kinds, families=fams), "pose_cv": summarize(y, s_pose, seeds, kinds),
                 "pose_cv_auroc_per_pose": per_pose, "c_seed_folds": c_seed, "c_pose_folds": c_pose}
        if missed is not None:
            entry["depth_missed"] = summarize(y, s_seed, seeds, kinds, missed, fams)
        a = entry["seed_cv"].get("auroc", float("nan"))
        entry["leak_flag"] = bool(a == a and a > LEAK_AUROC)
        report["layers"][str(layer)] = entry
        print(f"[{time.strftime('%H:%M:%S')}] layer {layer}: seed-CV AUROC {a:.3f}, "
              f"pose-CV {entry['pose_cv'].get('auroc', float('nan')):.3f}", flush=True)

    best = max(layers, key=lambda L: report["layers"][str(L)]["seed_cv"].get("auroc", -1.0))
    X = _load_layer(features, best)[keep]
    c = _pick_c(X, y, seeds, grid, weights)
    model = _fit(c, X, y, weights)
    cut = cut_at_fpr(y, oof[best], D23_FPR)
    report.update({"best_layer": best, "final_c": c, "final_cut": cut})
    with open(out / "probe.pkl", "wb") as f:
        pickle.dump({"model": model, "layer": best, "cut": cut, "d_pos": d_pos, "d_clear": d_clear,
                     "features": [str(f) for f in features], "balance_placed": balance_placed}, f)
    head = export_head(model, layer=best, cut=cut, model_id=model_id, d_pos=d_pos, d_clear=d_clear,
                       clear_ignores_ground=clear_ignores_ground, max_alt=max_alt, c=c,
                       features=[str(f) for f in features], balance_placed=balance_placed)
    (out / "probe.json").write_text(json.dumps(head))
    (out / "report.json").write_text(json.dumps(report, indent=2))
    (out / "report.md").write_text(to_markdown(report))
    return report


def _fmt(e: dict[str, Any]) -> str:
    if "auroc" not in e:
        return f"| n={e.get('n')} pos={e.get('pos')} | | | | |"
    pt = ", ".join(f"{k} {v['recall']:.2f} (n={v['n']})" for k, v in e["per_type"].items())
    return (f"| {e['auroc']:.3f} [{e['auroc_ci'][0]:.2f} to {e['auroc_ci'][1]:.2f}] | {e['recall']:.2f} | {e['fpr']:.2f} "
            f"| {pt} | {e['n']} ({e['pos']} pos) |")


def to_markdown(rep: dict[str, Any]) -> str:
    head = "| scorer | AUROC [95% CI, seeds] | recall @ FPR 0.15 | FPR | recall per type | frames |\n|---|---|---|---|---|---|\n"
    lines = [f"# VLM probe, d_pos {rep['d_pos']} m, clear {rep['d_clear']} m\n",
             (f"Frames at or below {rep['max_alt']} m only.\n" if rep.get("max_alt") is not None else ""),
             ("Clear = no placed obstacle or flight-tube scenery within d_clear; the ground is ignored.\n"
              if rep.get("clear_ignores_ground") else ""),
             f"{rep['n_labelled']} labelled frames of {rep['n_frames']} ({rep['by_type']}), {rep['n_seeds']} train seeds, "
             f"poses {rep['poses']}. Features: {', '.join(rep['features']) if isinstance(rep['features'], list) else rep['features']}.\n",
             (f"Placed-hazard frames weighted x{rep['placed_weight']:.1f} in every fit.\n" if rep.get("balance_placed") else ""),
             f"Best layer {rep['best_layer']} (picked on seed-CV AUROC), C {rep['final_c']}.\n",
             "## Seed-grouped CV (5 folds)\n", head + f"| VLM yes/no score {_fmt(rep['vlm_score']['seed_cv'])}"
             + (f"\n| height only (lower = hazard) {_fmt(rep['height_only']['seed_cv'])}" if "height_only" in rep else "")]
    for L, e in rep["layers"].items():
        lines.append(f"| probe layer {L}{' LEAK?' if e['leak_flag'] else ''} {_fmt(e['seed_cv'])}")
    lines.append("\n## Leave one start pose out\n")
    lines.append(head.rstrip("\n"))
    for L, e in rep["layers"].items():
        lines.append(f"| probe layer {L} {_fmt(e['pose_cv'])}")
    lines.append("\nAUROC per held-out pose: " + "; ".join(f"layer {L}: {e['pose_cv_auroc_per_pose']}" for L, e in rep["layers"].items()))
    if rep["depth_missed_known"]:
        lines.append("\n## Frames depth missed (estimate clear at d_pos; what the gate sends)\n")
        lines.append(head + f"| VLM yes/no score {_fmt(rep['vlm_score']['depth_missed'])}"
                     + (f"\n| height only (lower = hazard) {_fmt(rep['height_only']['depth_missed'])}" if "height_only" in rep else ""))
        for L, e in rep["layers"].items():
            lines.append(f"| probe layer {L} {_fmt(e['depth_missed'])}")
    else:
        lines.append("\nDepth-missed subset not computed: the per-flight logs were not readable here.")
    fam_rows = [(f"probe layer {L}", e.get(key, {})) for L, e in rep["layers"].items() for key in ("seed_cv",)]
    fam_rows += [("probe layer " + str(L) + ", depth missed", e.get("depth_missed", {})) for L, e in rep["layers"].items()]
    fam_rows = [("VLM yes/no score", rep["vlm_score"]["seed_cv"])] + fam_rows
    if any("per_family" in e for _, e in fam_rows):
        lines.append("\n## Placed hazards: recall by family at the same cut (FPR 0.15)\n")
        for name, e in fam_rows:
            if "per_family" in e:
                lines.append(f"- {name}: " + ", ".join(f"{f} {v['recall']:.2f} (n={v['n']})" for f, v in e["per_family"].items()))
    lines.append("\nD23 pass: recall >= 0.60 at FPR <= 0.15. Train seeds only; val is for the closed-loop sweep.\n")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--features", required=True, nargs="+", help="vlm.features output directory, one per data round")
    p.add_argument("--results", required=True, nargs="+",
                   help="results.jsonl of the data-flight sweep(s) (start pose per episode), one per data round")
    p.add_argument("--out", required=True)
    p.add_argument("--layers", type=int, nargs="+", default=[-1, -9, -18])
    p.add_argument("--d-pos", type=float, default=8.0)
    p.add_argument("--d-clear", type=float, default=30.0)
    p.add_argument("--max-alt", type=float, default=None, help="keep only frames at or below this height (m): removes the height cue")
    p.add_argument("--model", default="Qwen/Qwen3-VL-8B-Instruct",
                   help="the VLM the features came from (vlm.features --model); recorded in probe.json for the judge")
    p.add_argument("--clear-ignores-ground", action="store_true",
                   help="'clear' ignores the ground (else no cruise-height frame can be clear; see label())")
    p.add_argument("--balance-placed", action="store_true",
                   help="weight placed-hazard frames so their total equals the scenery positives' (placed_weights)")
    a = p.parse_args(argv)
    start = time.time()
    rep = run(a.features, a.results, a.out, a.layers, a.d_pos, a.d_clear, max_alt=a.max_alt,
              clear_ignores_ground=a.clear_ignores_ground, model_id=a.model, balance_placed=a.balance_placed)
    print(to_markdown(rep))
    print(f"done in {time.time() - start:.0f} s -> {a.out}")


if __name__ == "__main__":
    main()
