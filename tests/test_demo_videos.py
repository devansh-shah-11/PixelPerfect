"""Demo videos: quota bookkeeping, and one short raycast run end to end."""
from __future__ import annotations

import json

import pytest
import yaml

from eval.demo_videos import main, outcome_of, parse_quota, quota_full, take


def test_quota_takes_until_full():
    quota, picked = parse_quota(["landed=2", "crashed=1"]), {}
    assert [take(o, quota, picked) for o in ["landed", "crashed", "landed", "crashed", "landed", "lost"]] == \
        [True, True, True, False, False, False]
    assert quota_full(quota, picked)


def test_outcome_falls_back_without_extra():
    assert outcome_of({"extra": {"outcome": "lost"}}) == "lost"
    assert outcome_of({"crashed": True}) == "crashed"
    assert outcome_of({"crashed": False, "reached_goal": True}) == "landed"


def test_refuses_test_split(tmp_path):
    with pytest.raises(SystemExit):
        main(["--config", "x.yaml", "--policy", "never", "--split", "test", "--seeds", "1", "--out-root", str(tmp_path)])


def test_flies_renders_and_resumes(tmp_path):
    cfg = yaml.safe_load(open("configs/sweeps/raycast_cone_smoke.yaml"))
    cfg["backend_kw"] = {"width": 80, "height": 45}
    cfg["loop"] = {"t_max": 2.0}
    path = tmp_path / "c.yaml"
    path.write_text(yaml.safe_dump(cfg))
    args = ["--config", str(path), "--policy", "never", "--split", "train", "--seeds", "100000", "100001",
            "--quota", "landed=5", "--max-flights", "2", "--out-root", str(tmp_path / "d"), "--no-log"]
    main(args)
    rows = [json.loads(l) for l in (tmp_path / "d" / "summary.jsonl").read_text().splitlines()]
    assert [r["seed"] for r in rows] == [100000, 100001]
    assert all(list((tmp_path / "d" / f"train_{s}_never").glob("flight.*")) for s in (100000, 100001))
    stamp = (tmp_path / "d" / "train_100000_never" / "result.json").stat().st_mtime
    main(args)  # resume: nothing is flown again
    assert (tmp_path / "d" / "train_100000_never" / "result.json").stat().st_mtime == stamp
