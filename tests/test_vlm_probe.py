"""vlm.probe: labels, grouped folds and an end-to-end run on synthetic hidden states (no GPU)."""
import json
import math

import numpy as np
import pytest

from vlm import probe as P


def test_label_classes_and_left_out_band():
    assert P.label({"d_placed": 5.0, "family": "wire_1cm_axis_z", "d_scenery": math.inf}, 8, 30) == (1, "placed")
    assert P.label({"d_placed": 50.0, "family": "box_1m_grey", "d_scenery": 4.0}, 8, 30) == (1, "scenery")
    assert P.label({"d_placed": 40.0, "family": None, "d_scenery": None}, 8, 30) == (0, "clear")
    assert P.label({"d_placed": 15.0, "family": "box_1m_grey", "d_scenery": 40.0}, 8, 30) == (None, None)
    # the ground is not a hazard, but a near ground is not "clear" either
    assert P.label({"d_placed": 3.0, "family": "ground", "d_scenery": 40.0}, 8, 30) == (None, None)


def test_clear_can_ignore_the_ground():
    ground = {"d_placed": 20.0, "family": None, "d_scenery": 45.0}  # cruise height: the corridor meets the ground at 20 m
    assert P.label(ground, 8, 30) == (None, None)
    assert P.label(ground, 8, 30, clear_ignores_ground=True) == (0, "clear")
    # hazards and the left-out band do not change
    assert P.label({"d_placed": 5.0, "family": "wire_1cm_axis_z", "d_scenery": math.inf}, 8, 30, True) == (1, "placed")
    assert P.label({"d_placed": 15.0, "family": "box_1m_grey", "d_scenery": 40.0}, 8, 30, True) == (None, None)
    assert P.label({"d_placed": 20.0, "family": None, "d_scenery": 12.0}, 8, 30, True) == (None, None)


def test_folds_keep_whole_seeds():
    groups = np.repeat(np.arange(10), 3)
    folds = P._folds(groups, 5)
    assert sorted(np.concatenate(folds).tolist()) == list(range(30))
    for f in folds:
        others = np.setdiff1d(np.arange(30), f)
        assert not set(groups[f]) & set(groups[others])


def _features(tmp_path, n_seeds=20, per=12, dim=16):
    rng = np.random.default_rng(0)
    out = tmp_path / "feat"
    out.mkdir()
    rows, vecs, results = [], [], []
    for k in range(n_seeds):
        seed = 100000 + k
        for pol in ("never", "always"):
            ep = f"train-{seed}-{pol}"
            results.append({"episode_id": ep, "extra": {"start_index": k % 4}})
            for i in range(per):
                pos = i % 3 == 0
                v = rng.normal(size=dim)
                v[0] += 2.0 if pos else -2.0  # the hazard is linearly readable from the hidden state
                rows.append({"episode": ep, "split": "train", "seed": seed, "t": float(i),
                             "d_placed": 4.0 if pos else 60.0, "family": "wire_1cm_axis_z" if pos else None,
                             "d_scenery": math.inf, "score": float(rng.normal()), "log": "", "shard": 0, "row": len(vecs)})
                vecs.append(v)
    np.savez(out / "shard_00000.npz", **{"layer_-1": np.stack(vecs).astype(np.float16)})
    (out / "index.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    res = tmp_path / "results.jsonl"
    res.write_text("".join(json.dumps(r) + "\n" for r in results))
    return out, res


def test_run_separates_readable_hazard_and_writes_outputs(tmp_path):
    feat, res = _features(tmp_path)
    rep = P.run(feat, res, tmp_path / "probe", layers=[-1], grid=(0.1,))
    e = rep["layers"]["-1"]
    assert e["seed_cv"]["auroc"] > 0.9 and e["pose_cv"]["auroc"] > 0.9
    assert abs(rep["vlm_score"]["seed_cv"]["auroc"] - 0.5) < 0.15  # random score: chance
    assert e["seed_cv"]["fpr"] <= 0.15 + 1e-9
    assert not rep["depth_missed_known"]
    assert (tmp_path / "probe" / "probe.pkl").exists() and (tmp_path / "probe" / "report.md").exists()


def test_cli_takes_string_paths(tmp_path):
    feat, res = _features(tmp_path, n_seeds=10)
    P.main(["--features", str(feat), "--results", str(res), "--out", str(tmp_path / "cli"), "--layers", "-1"])
    assert (tmp_path / "cli" / "report.json").exists()


def test_run_refuses_test_split(tmp_path):
    feat, res = _features(tmp_path, n_seeds=4)
    lines = (feat / "index.jsonl").read_text().splitlines()
    lines[0] = json.dumps({**json.loads(lines[0]), "split": "test"})
    (feat / "index.jsonl").write_text("\n".join(lines) + "\n")
    try:
        P.run(feat, res, tmp_path / "probe", layers=[-1], grid=(0.1,))
    except SystemExit:
        return
    raise AssertionError("test-split frames were accepted")


def test_max_alt_drops_high_frames_and_reports_height_and_family(tmp_path):
    feat, res = _features(tmp_path, n_seeds=12)
    lines = [json.loads(x) for x in (feat / "index.jsonl").read_text().splitlines()]
    for i, r in enumerate(lines):  # clear frames high up, hazards at cruise height: height alone separates them
        r["alt"] = 2.2 if r["family"] else (8.0 if i % 2 else 2.2)
        if r["family"] and i % 2:
            r["family"] = "glass_pane_alpha20"
    (feat / "index.jsonl").write_text("".join(json.dumps(r) + "\n" for r in lines))
    full = P.run(feat, res, tmp_path / "all", layers=[-1], grid=(0.1,))
    low = P.run(feat, res, tmp_path / "low", layers=[-1], grid=(0.1,), max_alt=3.0)
    assert low["n_labelled"] < full["n_labelled"] and low["max_alt"] == 3.0
    assert full["height_only"]["seed_cv"]["auroc"] > 0.7 > low["height_only"]["seed_cv"]["auroc"]
    fam = low["layers"]["-1"]["seed_cv"]["per_family"]
    assert set(fam) == {"wire_1cm_axis_z", "glass_pane_alpha20"} and all(v["n"] > 0 for v in fam.values())
    md = (tmp_path / "low" / "report.md").read_text()
    assert "at or below 3.0 m" in md and "height only" in md and "recall by family" in md
    with pytest.raises(SystemExit, match="only one class"):
        P.run(feat, res, tmp_path / "none", layers=[-1], grid=(0.1,), max_alt=0.5)  # nothing left at all
