"""Detector as the slow system (vlm/detector_judge.py), with a fake detector: no ultralytics, no network."""
from __future__ import annotations

import numpy as np
import pytest

from eval.factory import fork_judge, make_judge
from vlm.detector_judge import DetectorJudge, corridor_score, crop_with_box, overlaps, parse_api_response
from vlm.overlay import corridor_box

H, W = 225, 400  # the flight camera's frame size


def frame() -> np.ndarray:
    return np.full((H, W, 3), 128, dtype=np.uint8)


def test_corridor_box_overlap():
    box = corridor_box((H, W))  # rows 90-135, cols 180-220
    assert box == (90, 135, 180, 220)
    assert overlaps((200, 100, 210, 110, 0.9, "pole"), box)
    assert overlaps((0, 0, 181, 91, 0.9, "wall"), box)  # one pixel inside the corner
    assert not overlaps((0, 0, 180, 90, 0.9, "wall"), box)  # touches the corner only (half-open box)
    assert not overlaps((300, 100, 390, 130, 0.9, "tree"), box)  # beside the path
    s, hit = corridor_score([(300, 100, 390, 130, 0.95, "tree"), (190, 95, 200, 120, 0.4, "pole"), (185, 100, 195, 130, 0.6, "post")], box)
    assert s == 0.6 and hit[5] == "post"
    assert corridor_score([], box) == (0.0, None)


def test_crop_keeps_track_of_the_corridor():
    img = frame()
    crop, inner = crop_with_box(img, corridor_box(img.shape), margin=0.5, upscale=4)
    r0, r1, c0, c1 = inner
    assert crop.shape == ((45 + 2 * 22) * 4, (40 + 2 * 20) * 4, 3)  # 45 x 40 corridor, rounded half margins
    assert (r1 - r0, c1 - c0) == (45 * 4, 40 * 4) and (r0, c0) == (22 * 4, 20 * 4)
    # near the image edge the margin is clipped and the inner box moves with it
    _, inner_edge = crop_with_box(img, (0, 45, 0, 40), margin=0.5, upscale=2)
    assert inner_edge == (0, 90, 0, 80)


def test_answer_is_yes_only_for_a_box_in_the_path_above_tau():
    seen = []

    def fake(img):
        seen.append(img.shape)
        return [(10, 10, 30, 30, 0.9, "tree"), (180, 180, 200, 200, 0.3, "wire")]  # crop coordinates

    j = DetectorJudge(detect=fake, tau=0.25, view="crop")
    a = j.ask(frame())
    assert a.answer and a.confidence == pytest.approx(0.3) and a.latency_s >= 0.0
    assert seen[-1] == (356, 320, 3) and j.last_hit[5] == "wire" and len(j.last_detections) == 2
    assert not DetectorJudge(detect=fake, tau=0.5).ask(frame()).answer
    full = DetectorJudge(detect=lambda img: [(195, 100, 205, 120, 0.7, "pole")], view="full")
    assert full.ask(frame()).answer and full.last_direction is None


def test_api_reply_shapes_and_scores():
    classes = ("wire", "pole")
    nested = {"images": [{"results": [{"name": "pole", "box": {"x1": 1, "y1": 2, "x2": 3, "y2": 4}},
                                      {"class": 0, "box": [5, 6, 7, 8]}]}]}
    d = parse_api_response(nested, classes)
    assert d == [(1.0, 2.0, 3.0, 4.0, 1.0, "pole"), (5.0, 6.0, 7.0, 8.0, 1.0, "wire")]  # no confidences: every box scores 1
    assert parse_api_response([{"name": "wire", "xyxy": [0, 0, 1, 1], "confidence": 0.7}], classes)[0][4] == 0.7
    assert parse_api_response({"results": []}, classes) == []
    with pytest.raises(ValueError, match="unrecognised"):
        parse_api_response({"error": "bad key"}, classes)


def test_hosted_backend_needs_a_key(monkeypatch):
    monkeypatch.delenv("ULTRALYTICS_API_KEY", raising=False)
    j = DetectorJudge(backend="ultralytics_api", model="vlm-2b")
    assert j.name == "ultralytics-vlm-2b"
    with pytest.raises(RuntimeError, match="ULTRALYTICS_API_KEY"):
        j.ask(frame())


def test_factory_and_fork():
    j, name = make_judge("detector", model="yoloe-26s-seg.pt", classes=["wire", "pole"], tau=0.3)
    assert name == "yoloe-26s-seg" and j.classes == ("wire", "pole") and j.tau == 0.3
    assert fork_judge(j, 101000, 3) is j  # no random draws, so forks share the loaded model
    with pytest.raises(ValueError):
        DetectorJudge(backend="sam")


def test_distance_check_uses_the_fast_stacks_depth():
    from vlm.detector_judge import box_depth

    img = frame()
    depth = np.full((H, W), 50.0, dtype=np.float32)  # far background everywhere
    depth[100:120, 195:205] = 5.0  # something near, inside the path
    building = (150, 60, 260, 140, 0.8, "building")  # big box over the path, mostly far
    pole = (194, 95, 206, 125, 0.4, "pole")
    box = corridor_box(img.shape)
    assert box_depth(pole, box, depth) == 5.0 and box_depth((300, 0, 390, 50, 0.9, "tree"), box, depth) == float("inf")
    j = DetectorJudge(detect=lambda im: [building, pole], view="full", tau=0.25, near_m=8.0)
    j.set_depth(depth)
    a = j.ask(img)
    # the building's box also covers the near pixels, so its 10th percentile is near too: both count, best score wins
    assert a.answer and j.last_hit[5] == "building" and len(j.last_corridor) == 2
    far = depth.copy()
    far[100:120, 195:205] = 50.0
    j.set_depth(far)
    assert not j.ask(img).answer  # everything in the path is far: no
    assert all(c[6] == 50.0 for c in j.last_corridor)
    with pytest.raises(ValueError, match="set_depth"):
        j.ask(img)  # depth is cleared after each ask, so a stale map is never reused
    # crop view: detections come back in camera-frame pixels
    jc = DetectorJudge(detect=lambda im: [(80, 88, 240, 268, 0.5, "wall")], view="crop")  # exactly the inner corridor in the crop
    jc.ask(img)
    assert [round(v) for v in jc.last_detections[0][:4]] == [180, 90, 220, 135]


def test_bank_benchmark_runs_a_detector_with_depth_and_stores_boxes(tmp_path):
    """vlm.eval_bank with a detector judge on the tiny fake bank of tests/test_eval_bank.py, a fake depth model,
    then vlm.detector_report's variants: the distance cut-off acts on the stored boxes without a rerun."""
    from tests.test_eval_bank import bank as bank_fixture  # noqa: F401  (fixture factory below)
    from vlm.detector_report import variant_score, variants
    from vlm.eval_bank import evaluate, select_frames

    import inspect

    b, split_path, _ = inspect.unwrap(bank_fixture)(tmp_path)
    frames = select_frames(b, split_path, ("train", "val"))

    class FakeDepth:
        calls = 0

        def perceive(self, rgb):
            FakeDepth.calls += 1
            d = np.full(rgb.shape[:2], 40.0, dtype=np.float32)
            d[100:120, 190:210] = 6.0
            return type("E", (), {"depth": d})()

    def detect(img):  # one near pole and one far building, both over the path
        return [(192, 100, 208, 118, 0.6, "pole"), (100, 40, 300, 95, 0.9, "building")]

    j = DetectorJudge(detect=detect, view="full")
    rows = evaluate({"det": j}, b, frames, tmp_path / "rows.jsonl", ("both", "raw"), depth_stack=FakeDepth())
    assert len(rows) == len(frames) and {r["condition"] for r in rows} == {"both"}  # prompt conditions skipped
    assert FakeDepth.calls == len(frames)
    dets = rows[0]["dets"]
    assert [d[5] for d in dets] == ["pole", "building"] and dets[0][6] == 6.0 and dets[1][6] == 40.0
    assert variant_score(dets, None, None) == 0.9 and variant_score(dets, 15.0, None) == 0.6 and variant_score(dets, 8.0, {"wire"}) == 0.0
    v = variants(rows)
    assert len(v) == len(rows) * 8 and {r["model"] for r in v} >= {"det nearany all", "det near15 placed"}
    from vlm.detector_report import common_frames

    assert common_frames(rows + [{**rows[0], "model": "other"}]) == {rows[0]["stem"]}  # only frames all models have
    with pytest.raises(ValueError, match="depth_stack"):
        evaluate({"det2": DetectorJudge(detect=detect)}, b, frames, tmp_path / "rows2.jsonl", ("both",))
