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
from eval.paired import compare, mcnemar_exact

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


def fail_compare(a: list[dict], b: list[dict]) -> dict:
    """Paired over shared seeds: crash, and crash-or-lost (any outcome but 'landed'), with exact McNemar p."""
    ra, rb = {r["seed"]: r for r in a}, {r["seed"]: r for r in b}
    seeds = sorted(set(ra) & set(rb))
    out = {"seeds": len(seeds)}
    for what, f in (("crash", lambda r: r["extra"]["outcome"] == "crashed"), ("crash_or_lost", lambda r: r["extra"]["outcome"] != "landed")):
        x = sum(f(ra[s]) and not f(rb[s]) for s in seeds)
        y = sum(f(rb[s]) and not f(ra[s]) for s in seeds)
        out[what] = {"a": sum(f(ra[s]) for s in seeds), "b": sum(f(rb[s]) for s in seeds), "only_a": x, "only_b": y,
                     "mcnemar_p": round(mcnemar_exact(x, y), 3)}
    return out


MECH = ["never_asks", "entered_descent", "entered_turn", "not_asked", "vlm_said_no", "yes_still_crashed", "scenery"]


def mechanism(r: dict, flights: Path, scfg) -> str:
    """One mechanism per crash, from the flight log and the frozen course geometry (ground truth, analysis only).
    The crashed-into obstacle's 'on-path window' is the last unbroken run of frames in which the drone's swept path
    (heading ray, obstacle inflated by the drone radius 0.3 m) meets it within 8 m. Shorter than 1 s: it came into the
    path by a descent ('entered_descent', most actions in the last 1.5 s are descend) or a turn/climb ('entered_turn').
    Otherwise: no question in the window ('not_asked'), all answers no ('vlm_said_no'), or a yes ('yes_still_crashed')."""
    import math
    from dataclasses import replace

    from sim.geometry import ray_obb
    from sim.scenario import generate

    c = r["extra"].get("crash") or {}
    if c.get("kind") not in ("obstacle", "guard_obstacle") or c.get("obstacle") is None:
        return "scenery"
    if r["policy"] == "never":
        return "never_asks"
    b = generate(r["seed"], r["split"], scfg).obbs()[c["obstacle"]]
    big = replace(b, half=tuple(h + 0.3 for h in b.half))
    fr = [json.loads(x) for x in open(flights / f"test-{r['seed']}-{r['policy']}.jsonl")]
    i0 = len(fr)
    for i in range(len(fr) - 1, -1, -1):
        x, y, z, yaw = fr[i]["pose"][:4]
        d = float(ray_obb(np.array([x, y, z], float), np.array([[math.cos(yaw), math.sin(yaw), 0.0]]), big)[0])
        if d < 8.0:
            i0 = i
        else:
            break
    if i0 == len(fr) or fr[-1]["t"] - fr[i0]["t"] < 1.0:
        last = [f["action_taken"] for f in fr if f["t"] >= fr[-1]["t"] - 1.5]
        return "entered_descent" if last.count("descend") * 2 > len(last) else "entered_turn"
    asked = [f for f in fr[i0:] if f["asked"]]
    if not asked:
        return "not_asked"
    return "yes_still_crashed" if any(f["vlm_answer"] for f in asked) else "vlm_said_no"


def auroc(y: list[int], s: list[float]) -> float:
    from sklearn.metrics import roc_auc_score
    return float(roc_auc_score(y, s))


def gate_on_flights(runs: list[tuple[Path, list[dict]]]) -> tuple[float, int, int]:
    """AUROC of the logged gate score for the depth-error label (true corridor surface < 8 m while the estimate says
    >= 8 m) over every logged frame of the given gate flights."""
    y, s = [], []
    for flights, rs in runs:
        for r in rs:
            if r["policy"] != "gate_mlp":
                continue
            for line in open(flights / f"test-{r['seed']}-gate_mlp.jsonl"):
                f = json.loads(line)
                if f.get("gate_score") is None or f.get("corridor_min_gt") is None or f.get("corridor_min_est") is None:
                    continue
                y.append(int(f["corridor_min_gt"] < 8.0 and f["corridor_min_est"] >= 8.0))
                s.append(float(f["gate_score"]))
    return auroc(y, s), len(y), sum(y)


def sweep_summary(tag: str, rs: list[dict], src: str, desc: str, lost_s: int = 30) -> None:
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
        add(f"{a}.lost", out["lost"], f"{desc}: flights ended 'lost' (no progress to the goal for {lost_s} s)", src)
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
    v5cut = json.loads((REPO / "results/vlm_probe/qwen8b_r12_bal/probe.json").read_text())["cut"]
    add("probe_v5.cut", f"{v5cut:.2f}", "v5 (retrained) probe decision cut (yes when score > cut)", "results/vlm_probe/qwen8b_r12_bal/probe.json", "copied")
    far = [v["truth_min"] for r in test if r["policy"] in ("gate_mlp", "always") for v in r["extra"].get("vlm_calls", []) if v["answer"]]
    add("test.yes_beyond_17m", f"{sum(d > 17 for d in far)}/{len(far)}", "Held-out test (gate + always): yes answers whose true hazard distance was > 17 m (the bypass length)", tsrc)

    # ---------- final held-out test: fresh block, retrained probe + controller fixes ----------
    t2files = ["results/sweeps/cone_test_v6_always_never/results.jsonl", "results/sweeps/cone_test_v6_gate_random/results.jsonl",
               "results/sweeps/cone_test_v6_oracle/results.jsonl"]
    t2src = "results/sweeps/cone_test_v6_*/results.jsonl (random excluded)"
    test2 = [r for f in t2files for r in jsonl(REPO / f) if r["policy"] in POL]
    d2 = "Final held-out test, 100 fresh courses, retrained probe + controller fixes"
    sweep_summary("test2", test2, t2src, d2, lost_s=60)
    yes_rates("test2", test2, t2src, "Final held-out test")
    res2 = {p: [r for f in t2files for r in read_results(REPO / f) if r.policy == p] for p in POL}
    for a, b in [("gate_mlp", "never"), ("gate_mlp", "always"), ("oracle", "gate_mlp"), ("always", "never"), ("oracle", "always")]:
        c = compare(res2[a], res2[b])
        add(f"test2.paired.{NAME[a]}_vs_{NAME[b]}", json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in c.items()}),
            f"Final test: paired {NAME[a]} minus {NAME[b]} (crash-rate diff + 95% bootstrap CI, exact McNemar p)", t2src, "eval.paired.compare")
        fc = fail_compare([r for r in test2 if r["policy"] == a], [r for r in test2 if r["policy"] == b])
        add(f"test2.fail.{NAME[a]}_vs_{NAME[b]}", json.dumps(fc), f"Final test: paired {NAME[a]} vs {NAME[b]}, crash and crash-or-lost counts, exact McNemar p", t2src, "fail_compare")
    add("test2.seed_range", f"{min(r['seed'] for r in test2)} to {max(r['seed'] for r in test2)}", "Final test: course ids (test split, disjoint from the first test block)", t2src)
    with open(FIG / "crash_vs_calls_test2.csv", "w") as f:
        f.write("policy,calls_per_flight,crash_rate,ci_lo,ci_hi\n")
        for p in POL:
            fl = [r for r in test2 if r["policy"] == p]
            k, n = sum(r["crashed"] for r in fl), len(fl)
            lo, hi = wilson_ci(k, n)
            f.write(f"{NAME[p]},{sum(r['n_calls'] for r in fl)/n:.2f},{k/n:.3f},{lo:.3f},{hi:.3f}\n")
    fam2 = Counter((NAME[r["policy"]], (r["extra"].get("crash") or {}).get("family") or "scenery") for r in test2 if r["crashed"])
    for (p, fm), k in sorted(fam2.items()):
        add(f"test2.family.{p}.{fm}", k, f"Final test: {p} crashes into {fm}", t2src)
    # crash mechanisms from the flight logs (gitignored; present on the machine that ran the analysis)
    from sim.scenario import ScenarioConfig, load_scenario_config
    scfg = ScenarioConfig(**load_scenario_config(str(REPO / "configs/scenario.yaml"))["scenario"])
    fdirs = {p: REPO / f"results/sweeps/cone_test_v6_{d}/flights" for p, d in
             (("never", "always_never"), ("always", "always_never"), ("gate_mlp", "gate_random"), ("oracle", "oracle"))}
    if all(d.is_dir() for d in fdirs.values()):
        with open(FIG / "crash_causes_test2.csv", "w") as f:
            f.write("policy," + ",".join(MECH) + ",total\n")
            for p in POL:
                cr = [r for r in test2 if r["policy"] == p and r["crashed"]]
                mc = Counter(mechanism(r, fdirs[p], scfg) for r in cr)
                f.write(NAME[p] + "," + ",".join(str(mc.get(k, 0)) for k in MECH) + f",{len(cr)}\n")
                for k in MECH:
                    if mc.get(k):
                        add(f"test2.mech.{NAME[p]}.{k}", mc[k], f"Final test: crashes of {NAME[p]} by mechanism '{k}' (flight logs + course geometry; see build_numbers.mechanism)",
                            "results/sweeps/cone_test_v6_*/flights (local)", "mechanism")
        au, n, pos = gate_on_flights([(fdirs["gate_mlp"], [r for r in test2 if r["policy"] == "gate_mlp"])])
        add("test2.gate_flight_auroc", f"{au:.3f} ({n} frames, {pos} positive)", "Final test: AUROC of the logged gate score for the depth-error label on every frame of the gate's own flights",
            "results/sweeps/cone_test_v6_gate_random/flights (local)", "computed")
    else:
        print("flight logs missing: test2 crash mechanisms and gate flight AUROC skipped")
    # probe yes-rate on clear calls by altitude (cruise height vs above)
    for lab, cond in (("low", lambda a: a < 3.5), ("high", lambda a: a >= 3.5)):
        cl = [v for r in test2 if r["policy"] != "never" for v in r["extra"]["vlm_calls"] if v["truth"] == "clear" and v.get("alt") is not None and cond(v["alt"])]
        add(f"test2.yes_at_clear_{lab}", f"{sum(v['answer'] for v in cl)}/{len(cl)} = {np.mean([v['answer'] for v in cl]):.2f}",
            f"Final test, gate + always + oracle: yes rate on clear calls (nothing within 30 m) at {'altitude < 3.5 m (cruise height)' if lab == 'low' else 'altitude >= 3.5 m'}", t2src)

    # ---------- development block: the first test courses, reused after the first test ----------
    dbsrc = "results/sweeps/cone_dev100_v5_bypass30/results.jsonl"
    dcsrc = "results/sweeps/cone_dev100_v5_bypass30_cut25/results.jsonl"
    dffiles = ["results/sweeps/cone_dev100_v6_fixes_gate/results.jsonl", "results/sweeps/cone_dev100_v6_fixes_always/results.jsonl"]
    dev_b, dev_c = jsonl(REPO / dbsrc), jsonl(REPO / dcsrc)
    dev_f = [r for f in dffiles for r in jsonl(REPO / f)]
    sweep_summary("dev_bypass", dev_b, dbsrc, "Development courses (first test block), retrained probe + bypass 30 m", lost_s=60)
    sweep_summary("dev_fixes", dev_f, "results/sweeps/cone_dev100_v6_fixes_*/results.jsonl", "Development courses, + controller fixes", lost_s=60)
    sweep_summary("dev_cut", dev_c, dcsrc, "Development courses, retrained probe + bypass 30 m, lower probe cut", lost_s=60)
    pol_of = lambda rs, p: [r for r in rs if r["policy"] == p]  # noqa: E731
    for p in ("gate_mlp", "always", "oracle"):
        add(f"dev.first_vs_bypass.{NAME[p]}", json.dumps(fail_compare(pol_of(test, p), pol_of(dev_b, p))),
            f"Same 100 courses: first test (first probe) vs retrained probe + bypass 30 m, {NAME[p]}", f"{tsrc}; {dbsrc}", "fail_compare")
    for p in ("gate_mlp", "always"):
        add(f"dev.bypass_vs_fixes.{NAME[p]}", json.dumps(fail_compare(pol_of(dev_b, p), pol_of(dev_f, p))),
            f"Development courses: before vs after the controller fixes, {NAME[p]}", f"{dbsrc}; cone_dev100_v6_fixes_*", "fail_compare")
    add("dev.fixes.gate_vs_always", json.dumps(fail_compare(pol_of(dev_f, "gate_mlp"), pol_of(dev_f, "always"))),
        "Development courses with the fixes: gate vs always", "cone_dev100_v6_fixes_*", "fail_compare")
    add("dev.cut_vs_bypass.gate", json.dumps(fail_compare(pol_of(dev_c, "gate_mlp"), pol_of(dev_b, "gate_mlp"))),
        "Development courses: lower probe cut vs default cut, gate", f"{dcsrc}; {dbsrc}", "fail_compare")
    looks = [v for r in dev_f for v in r["extra"]["vlm_calls"] if v.get("reason") == "look"]
    add("dev.fixes.look_calls", f"{len(looks)} calls; placed obstacle within 8 m {sum(v['truth'] == 'placed' for v in looks)}; clear {sum(v['truth'] == 'clear' for v in looks)} "
        f"(yes {sum(v['answer'] for v in looks if v['truth'] == 'clear')})", "Development courses with the fixes (gate + always): questions asked after a descent", "cone_dev100_v6_fixes_*")
    ddir = REPO / "results/sweeps/cone_dev100_v5_bypass30/flights"
    if ddir.is_dir():
        au, n, pos = gate_on_flights([(ddir, dev_b)])
        add("dev.gate_flight_auroc", f"{au:.3f} ({n} frames, {pos} positive)", "Development courses: AUROC of the logged gate score for the depth-error label on the gate's own flights",
            "results/sweeps/cone_dev100_v5_bypass30/flights (local)", "computed")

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
    add("gate.tau", "0.256", "Gate decision cut on its output score, used in every gate flight", "configs/sweeps/airsim_cone_test_v6_gate_random.yaml", cp)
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
    add("setup.loop_final", "as above, plus: t_max 180 s, lost after 60 s without progress, evade bypass 30 m (cut short at the goal); controller fixes: fly to the goal at height after a climb whose bypass was cut short, keep climbing at the mission-area edge, one question when a descent to cruise height ends",
        "Loop and controller settings of the development runs and the final test", "configs/sweeps/airsim_cone_test_v6_*.yaml; control/rules.py; eval/run_episode.py", cp)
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
              "- First test block (ids test.*): 100 courses flown once with the v4 probe; these courses were then reused as development courses (ids dev.*), so they are not held out for the final system.",
              "- Final test (ids test2.*): 100 fresh test courses, flown once, retrained probe + controller fixes. A random-asking baseline was also flown in that run but is excluded here (team decision pending).",
              "- test2.mech.* and *.gate_flight_auroc need the per-frame flight logs (gitignored); the script skips them when the logs are absent.",
              "- Figure data: report/figures/crash_vs_calls_test.csv, crash_causes_test.csv, val_runs.csv; VLM input example: report/figures/vlm_input.png (3 cm wire at 13.3 m, training course)."]
    OUT.write_text("\n".join(lines) + "\n")
    print(f"wrote {OUT} ({len(rows)} rows)")


if __name__ == "__main__":
    main()
