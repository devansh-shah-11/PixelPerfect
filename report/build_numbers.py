"""Number sheet for the report: every number the paper may quote, computed from result files (laptop, CPU only).

    .venv/bin/python report/build_numbers.py

Writes report/NUMBERS.md (value, meaning, source, method) and the figure data report/figures/*.csv.
Copied numbers (from *.md reports) are marked "copied"; everything else is recomputed here from results.jsonl.
"""
from __future__ import annotations

import json
import subprocess
from collections import Counter
from pathlib import Path

import numpy as np

from eval.metrics import read_results, wilson_ci
from eval.paired import compare

REPO = Path(__file__).resolve().parents[1]
OUT = REPO / "report" / "NUMBERS.md"
FIG = REPO / "report" / "figures"
POL = ["never", "gate_mlp", "always", "oracle"]
NAME = {"never": "never", "gate_mlp": "gate", "always": "always", "oracle": "oracle"}
HZ = ("placed", "scenery")

rows: list[tuple[str, str, str, str, str]] = []  # id, value, meaning, source, method


def add(key: str, value, meaning: str, source: str, method: str = "computed") -> None:
    rows.append((key, str(value), meaning, source, method))


def jsonl(path: Path) -> list[dict]:
    return [json.loads(l) for l in open(path) if l.strip()]


def git_jsonl(rev_path: str) -> list[dict]:
    txt = subprocess.run(["git", "show", rev_path], cwd=REPO, capture_output=True, text=True, check=True).stdout
    return [json.loads(l) for l in txt.splitlines() if l.strip()]


def window(r: dict, w: float = 3.0) -> tuple[float, list[dict]]:
    c = r["extra"].get("crash") or {}
    t = c.get("t", r["mission_time_s"])
    return t, [v for v in r["extra"].get("vlm_calls", []) if t - w <= v["t"] <= t]


def cause(r: dict) -> str:
    """One cause per crash, checked in this order. Uses only per-flight fields of results.jsonl."""
    e = r["extra"]
    if e.get("collision_source") == "scenery":
        return "scenery"
    if r["policy"] == "never":
        return "never_asks"
    if far_warning(r):
        return "far_warning_bypass"
    _, win = window(r)
    if not win:
        return "no_call_3s"
    if any(v["answer"] for v in win):
        return "yes_still_crashed"
    if any(v["truth"] in HZ for v in win):
        return "probe_no_at_hazard"
    return "asked_too_early"


def fwd_m(r: dict, t0: float, t1: float, v: float = 5.0) -> float:
    """Forward metres flown in [t0, t1]: time in cruise/bypass phases times v, minus 1 s per call (the hold)."""
    ph = r["extra"]["phases"] + [[t1, "end"]]
    d = sum(max(0.0, min(b, t1) - max(a, t0)) for (a, p), (b, _) in zip(ph, ph[1:]) if p in ("cruise", "bypass"))
    holds = sum(1 for c in r["extra"]["vlm_calls"] if t0 < c["t"] <= t1 and c["phase"] in ("cruise", "bypass"))
    return v * max(0.0, d - holds)


def far_warning(r: dict) -> bool:
    """Crashed into the obstacle of the last 'yes': that yes came at a true distance > 15 m and the drone then flew
    that distance (+-2 m). The 15 + 2 m bypass ended before it. Estimated from phases (no flight logs)."""
    c = r["extra"].get("crash") or {}
    yes = [v for v in r["extra"].get("vlm_calls", []) if v["answer"] and v["t"] < c.get("t", 0)]
    if not yes:
        return False
    y = yes[-1]
    return y["truth_min"] > 15 and abs(fwd_m(r, y["t"], c["t"]) - y["truth_min"]) <= 2.0


def sweep_summary(tag: str, rs: list[dict], src: str, desc: str) -> None:
    n_by = Counter(r["policy"] for r in rs)
    for p in POL:
        f = [r for r in rs if r["policy"] == p]
        if not f:
            continue
        n = len(f)
        k = sum(r["crashed"] for r in f)
        lo, hi = wilson_ci(k, n)
        out = Counter(r["extra"]["outcome"] for r in f)
        calls = sum(r["n_calls"] for r in f) / n
        mt = sum(r["mission_time_s"] for r in f) / n
        wires = sum(1 for r in f if r["crashed"] and ((r["extra"].get("crash") or {}).get("family") or "").startswith("wire"))
        a = f"{tag}.{NAME[p]}"
        add(f"{a}.crashes", f"{k}/{n}", f"{desc}: crashed flights", src)
        add(f"{a}.crash_rate", f"{k/n:.2f} [{lo:.2f}, {hi:.2f}]", f"{desc}: crash rate, Wilson 95% CI", src)
        add(f"{a}.landed", out["landed"], f"{desc}: flights that landed at the goal", src)
        add(f"{a}.lost", out["lost"], f"{desc}: flights ended 'lost' (no progress to the goal for 30 s)", src)
        add(f"{a}.calls_per_flight", f"{calls:.1f}", f"{desc}: mean VLM calls per flight", src)
        add(f"{a}.mission_time_s", f"{mt:.1f}", f"{desc}: mean flight time (s)", src)
        add(f"{a}.wire_crashes", wires, f"{desc}: crashes into a 1 cm or 3 cm wire", src)
    add(f"{tag}.n_seeds", len({r["seed"] for r in rs}), f"{desc}: number of courses", src)


def yes_rates(tag: str, rs: list[dict], src: str, desc: str, pols=("gate_mlp", "always", "oracle")) -> None:
    for p in pols:
        calls = [c for r in rs if r["policy"] == p for c in r["extra"].get("vlm_calls", [])]
        if not calls:
            continue
        hz = [c for c in calls if c["truth"] in HZ]
        cl = [c for c in calls if c["truth"] == "clear"]
        if hz:
            add(f"{tag}.{NAME[p]}.yes_at_hazard", f"{sum(c['answer'] for c in hz)}/{len(hz)} = {np.mean([c['answer'] for c in hz]):.2f}",
                f"{desc}: share of calls answered yes when a hazard was within 8 m (ground truth)", src)
        if cl:
            add(f"{tag}.{NAME[p]}.yes_at_clear", f"{sum(c['answer'] for c in cl)}/{len(cl)} = {np.mean([c['answer'] for c in cl]):.2f}",
                f"{desc}: share of calls answered yes when nothing was within 30 m", src)


def main() -> None:
    FIG.mkdir(parents=True, exist_ok=True)

    # ---------- held-out test run (100 courses, run once, v4 probe) ----------
    tsrc = "results/sweeps/cone_vlm_probe_test/results.jsonl"
    test = jsonl(REPO / tsrc)
    sweep_summary("test", test, tsrc, "Held-out test, 100 courses, v4 probe")
    yes_rates("test", test, tsrc, "Held-out test")
    res = {p: [r for r in read_results(REPO / tsrc) if r.policy == p] for p in POL}
    for a, b in [("gate_mlp", "never"), ("gate_mlp", "always"), ("oracle", "gate_mlp"), ("always", "never"), ("oracle", "always")]:
        c = compare(res[a], res[b])
        add(f"test.paired.{NAME[a]}_vs_{NAME[b]}", json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in c.items()}),
            f"Held-out test: paired {NAME[a]} minus {NAME[b]} over the same courses (crash-rate diff + 95% bootstrap CI, exact McNemar p)", tsrc,
            "eval.paired.compare")
    # figure 2 data
    with open(FIG / "crash_vs_calls_test.csv", "w") as f:
        f.write("policy,calls_per_flight,crash_rate,ci_lo,ci_hi\n")
        for p in POL:
            fl = [r for r in test if r["policy"] == p]
            k, n = sum(r["crashed"] for r in fl), len(fl)
            lo, hi = wilson_ci(k, n)
            f.write(f"{NAME[p]},{sum(r['n_calls'] for r in fl)/n:.2f},{k/n:.3f},{lo:.3f},{hi:.3f}\n")
    # crash causes (figure 3)
    causes = ["never_asks", "far_warning_bypass", "probe_no_at_hazard", "asked_too_early", "no_call_3s", "yes_still_crashed", "scenery"]
    with open(FIG / "crash_causes_test.csv", "w") as f:
        f.write("policy," + ",".join(causes) + ",total\n")
        for p in POL:
            cr = [r for r in test if r["policy"] == p and r["crashed"]]
            cc = Counter(cause(r) for r in cr)
            f.write(NAME[p] + "," + ",".join(str(cc.get(k, 0)) for k in causes) + f",{len(cr)}\n")
            for k in causes:
                if cc.get(k):
                    add(f"test.cause.{NAME[p]}.{k}", cc[k], f"Held-out test: crashes of {NAME[p]} attributed to '{k}' (3 s window; see build_numbers.cause)", tsrc)
    fam = Counter()
    for r in test:
        if r["crashed"]:
            fam[(NAME[r["policy"]], (r["extra"].get("crash") or {}).get("family") or "scenery")] += 1
    for (p, fm), k in sorted(fam.items()):
        add(f"test.family.{p}.{fm}", k, f"Held-out test: {p} crashes into {fm}", tsrc)
    # probe score at hazard 'no' answers just before a crash
    sc = [v["score"] for r in test if r["policy"] != "never" and r["crashed"] for v in window(r)[1] if v["truth"] in HZ and not v["answer"]]
    add("test.probe_no_scores", f"n={len(sc)}, median {np.median(sc):.2f}, range {min(sc):.2f} to {max(sc):.2f}",
        "Held-out test: probe score of 'no' answers at a hazard <8 m in the 3 s before a crash (all asking policies)", tsrc)
    v4cut = json.loads((REPO / "results/vlm_probe/qwen8b_ig/probe.json").read_text())["cut"]
    add("probe_v4.cut", f"{v4cut:.2f}", "v4 probe decision cut (yes when score > cut)", "results/vlm_probe/qwen8b_ig/probe.json", "copied")
    far = [v["truth_min"] for r in test if r["policy"] in ("gate_mlp", "always") for v in r["extra"].get("vlm_calls", []) if v["answer"]]
    add("test.yes_beyond_17m", f"{sum(d > 17 for d in far)}/{len(far)}", "Held-out test (gate + always): yes answers whose true hazard distance was > 17 m (the bypass length)", tsrc)

    # ---------- the same 40 validation courses, several runs ----------
    vals = [("val_raw", "results/sweeps/cone_vlm_response_v3/results.jsonl", None, "Val 40 courses, raw 8B yes/no answer"),
            ("val_v4a", "results/sweeps/cone_vlm_probe_v4/results.jsonl", None, "Val 40 courses, v4 probe, run 1"),
            ("val_v4b", "results/sweeps/cone_vlm_probe_v4_job67314/results.jsonl", None, "Val 40 courses, v4 probe, run 2 (same config)"),
            ("val_v5", None, "1fb5708:results/sweeps/cone_vlm_probe_v5/results.jsonl", "Val 40 courses, v5 probe")]
    vrs = {}
    for tag, path, gitp, desc in vals:
        rs = jsonl(REPO / path) if path else git_jsonl(gitp)
        vrs[tag] = rs
        sweep_summary(tag, rs, path or f"git {gitp}", desc)
        yes_rates(tag, rs, path or f"git {gitp}", desc)
    seeds = [sorted({r["seed"] for r in rs}) for rs in vrs.values()]
    add("val.same_seeds", all(s == seeds[0] for s in seeds), "All four val runs fly the same courses", "the four results files")
    with open(FIG / "val_runs.csv", "w") as f:
        f.write("run,never,gate,always,oracle\n")
        for tag in vrs:
            f.write(tag + "," + ",".join(str(sum(r["crashed"] for r in vrs[tag] if r["policy"] == p)) for p in POL) + "\n")

    # ---------- raw VLM yes-rate during data flights ----------
    dsrc = "results/sweeps/cone_vlm_data/results.jsonl"
    if (REPO / dsrc).exists():
        yes_rates("data1", jsonl(REPO / dsrc), dsrc, "Train data flights, raw 8B answer", pols=("always",))

    # ---------- copied from reports ----------
    cp = "copied"
    add("bench.frames", "1773 train frames (657 positive, 1116 negative); depth misses 489 positives", "Saved-frame benchmark set (positive: surface <8 m; negative: nothing <30 m)", "results/benchmark.md", cp)
    for sysname, rec, fa, au, miss, lat in [("depth only", "0.26 [0.18, 0.33]", "0.00", "0.73", "-", "15 / 15"),
                                            ("VLM 2B", "0.47 [0.40, 0.54]", "0.09", "0.76", "0.48", "76 / 81"),
                                            ("VLM 8B", "0.67 [0.60, 0.73]", "0.14", "0.79", "0.80", "91 / 98"),
                                            ("depth + VLM 2B", "0.61 [0.55, 0.67]", "0.09", "n/a", "-", "91 / 97"),
                                            ("depth + VLM 8B", "0.85 [0.81, 0.89]", "0.14", "n/a", "-", "106 / 113")]:
        add(f"bench.{sysname}", f"recall {rec}, false alarms {fa}, AUROC {au}, recall on depth's misses {miss}, latency median/p95 {lat} ms",
            "Saved frames: obstacle within 8 m", "results/benchmark.md", cp)
    add("bench.family_recall", "depth only: 0.00 on ball, glass, pole, wire 1 cm, wire 3 cm; 1.00 on building, wall. 8B: wire 1 cm 0.87, wire 3 cm 0.84, glass 0.87, pole 0.85", "Saved frames: recall by obstacle type", "results/benchmark.md", cp)
    add("gate.val_auroc", "0.829 [0.753, 0.906] (MLP, depth+temporal+image); depth-variance baseline 0.425 [0.312, 0.544]; GBT same features 0.808",
        "Gate offline: val AUROC for 'depth estimate wrong' (L1 label, 8 m), frame bank", "results/gate_val.json/gate_report.md", cp)
    add("gate.data", "train 9023 frames (1489 positive), val 1830 frames (281 positive, 19 flights)", "Gate training data (frame bank)", "results/gate_val.json/gate_report.md", cp)
    add("probe_v4.depth_missed", "raw 8B score AUROC 0.612, recall@FPR0.15 0.29; height only 0.673 / 0.38; probe layer -9 0.913 / 0.82; 3430 frames (368 pos)",
        "v4 probe, frames depth missed, seed-grouped 5-fold CV, 60 train courses", "results/vlm_probe/qwen8b_ig/report.md", cp)
    add("probe_v4.all", "raw 0.604; height 0.552; probe -9 0.932 (recall 0.86); 3558 frames (489 pos); placed hazards n=49", "v4 probe, all labelled frames, seed CV", "results/vlm_probe/qwen8b_ig/report.md", cp)
    add("probe_v5.data", "20773 labelled frames (placed 258, scenery 2626, clear 17889), 180 train courses; placed frames weighted x10.2; layer -18", "v5 probe training data", "results/vlm_probe/qwen8b_r12_bal/report.md", cp)
    add("probe_v5.depth_missed", "raw 8B 0.617 / 0.32; height only 0.690 / 0.45; probe -18 0.964 / 0.93; 19974 frames (2153 pos)", "v5 probe, frames depth missed, seed CV (AUROC / recall@FPR0.15)", "results/vlm_probe/qwen8b_r12_bal/report.md", cp)
    add("probe_v5.leave_pose_out", "probe -18 AUROC 0.887, recall 0.75", "v5 probe, leave one start pose out", "results/vlm_probe/qwen8b_r12_bal/report.md", cp)
    add("probe_v5.wires", "wire 1 cm 0.72 (n=18), wire 3 cm 0.55 (n=22); glass 0.98 (n=182); raw 8B: 0.22 / 0.27 / 0.43", "v5 probe recall by family at FPR 0.15 (seed CV)", "results/vlm_probe/qwen8b_r12_bal/report.md", cp)
    add("detectors", "YOLO-World v8l and YOLOE-26: recall 0.01 to 0.13 at FPR 0.00 when limited to boxes within 8/15/30 m (by depth), or recall 0.75 to 0.91 at FPR 0.97 to 1.00 without the range limit; AUROC 0.26 to 0.56",
        "Open-vocabulary detectors as the slow system (positive <15 m, negative >30 m, 1457 pos / 1353 neg frames)", "results/detector_full.report.md", cp)
    add("latency.depth", "median 14.8 ms, p95 15.4 ms", "Depth Anything V2-Small metric, A100", "results/vlm_latency_35101.json", cp)
    add("true_depth_reference", "never on true depth: 1/100 crash (0.01 [0.00, 0.05]) on 100 val courses", "Controller with perfect depth", "results/sweeps/cone_headroom_true_depth/table.md", cp)
    add("surrogate.setup", "straight 40 m courses, one obstacle each, surrogate VLM (TPR 0.80, FPR 0.14), 60 val courses", "Surrogate-VLM gate ablation setup (older course layout)", "configs/sweeps/airsim_replay_gates.yaml", cp)
    add("surrogate.offline", "gate-L1 AUROC vs L3 label 0.717 [0.651, 0.778]; gate-L3 0.857 [0.809, 0.900]", "Surrogate VLM: offline gate AUROC on replay frames", "results/gate_replay/replay_gate_report.md", cp)
    add("surrogate.flights", "crash rate: never 0.48, random p10 0.07, gate-L1 q10 0.08, gate-L3 q10 0.12, threshold 0.42, oracle 0.00, always 0.03 (60 courses each)", "Surrogate VLM: closed loop", "results/sweeps/replay_gates_surrogate/table.md", cp)

    # ---------- scenario / setup (copied from config) ----------
    add("setup.courses", "goal 50 to 60 m from start (10 m lateral spread), 3 to 8 obstacles, 35% placed in the path, cruise 1.8 to 2.2 m, 5 m/s, clear or dusk lighting, mission area +-15 m, no obstacle within 8 m of the goal, 6 start poses in CityEnviron",
        "Course generator settings (frozen)", "configs/scenario.yaml", cp)
    add("setup.families", "pole 10 cm, wire 3 cm, wire 1 cm, grey box 1 m, black box 1 m, featureless white wall, glass pane (20% alpha), red ball 20 cm", "Placed obstacle types", "configs/scenario.yaml", cp)
    add("setup.loop", "dt 0.1 s, d_safe 8 m, VLM delay 1 s (drone holds), cooldown 1 s between calls, t_max 120 s, lost after 30 s without progress", "Loop settings of the test and val runs", "eval/run_episode.py LoopConfig; configs/sweeps/airsim_cone_vlm_probe_test.yaml", cp)
    add("setup.camera", "400x225 px, 90 deg horizontal FOV, corridor window rows 0.4 to 0.6, columns 0.45 to 0.55", "Camera and corridor window", "sim/raycast.py; perception/depth_utils.py", cp)
    add("setup.splits", "1000 train / 500 val / 500 test seeds", "Seed lists (frozen)", "configs/seeds.yaml", cp)

    # ---------- write ----------
    lines = ["# Report number sheet", "", "Generated by `report/build_numbers.py`. The paper quotes ONLY numbers in this table.",
             "If a number is not here, write \\todo{number} instead. 'computed' = recomputed from results.jsonl here; 'copied' = copied from the named report file.", "",
             "| id | value | meaning | source | how |", "|---|---|---|---|---|"]
    lines += [f"| `{k}` | {v} | {m} | `{s}` | {h} |" for k, v, m, s, h in rows]
    lines += ["", "## Caveats", "",
              "- Crash causes use per-flight fields only (no frame logs). 'far_warning_bypass' uses a distance estimated from flight phases at 5 m/s minus 1 s per hold.",
              "- The surrogate-VLM rows come from an older straight-course setup; label them 'surrogate VLM' and do not compare them number for number with the cone courses.",
              "- The 100 test courses were flown once with the v4 probe. They were later re-designated as development courses for the bypass/cut experiment (pending).",
              "- Figure data: report/figures/crash_vs_calls_test.csv, crash_causes_test.csv, val_runs.csv; VLM input example: report/figures/vlm_input.png (3 cm wire at 13.3 m, training course)."]
    OUT.write_text("\n".join(lines) + "\n")
    print(f"wrote {OUT} ({len(rows)} rows)")


if __name__ == "__main__":
    main()
