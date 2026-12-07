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


def test_api_reply_shapes_and_rank_scores():
    classes = ("wire", "pole")
    nested = {"images": [{"results": [{"name": "pole", "box": {"x1": 1, "y1": 2, "x2": 3, "y2": 4}},
                                      {"class": 0, "box": [5, 6, 7, 8]}]}]}
    d = parse_api_response(nested, classes)
    assert d == [(1.0, 2.0, 3.0, 4.0, 1.0, "pole"), (5.0, 6.0, 7.0, 8.0, 0.5, "wire")]  # earlier listed = higher score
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
