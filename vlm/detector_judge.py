"""Open-vocabulary detector as the slow system (option 2 of the 2026-12-03 team meeting; D18: the slow system is swappable).

The 8B says "yes" on ~80% of calls whatever is ahead (AGENT_LOG 2026-11-28), so this tries a detector instead: give it
the hazard class names, take its boxes, and answer "yes" when a box overlaps the drawn flight path (the same corridor
window the overlay highlights, ``vlm.overlay.corridor_box``). Same interface as the VLM judges
(``ask(image, path_overlay, crop) -> VLMAnswer``), so it drops into ``eval.sweep`` and ``eval.replay`` unchanged.

Backends:

* ``yoloe`` / ``yolo_world``: Ultralytics open-vocabulary detectors run locally (``pip install ultralytics``; weights
  and, for YOLOE text prompts, a text encoder download on first use). Boxes carry confidences, so ``tau`` is a cut on
  the best overlapping box's confidence and can be tuned like the 8B's.
* ``ultralytics_api``: Ultralytics VLM1 (``vlm-2b`` / ``vlm-4b``), HOSTED ONLY: every frame is uploaded to
  ``api.ultralytics.com`` with the user's API key from the environment (``ULTRALYTICS_API_KEY``; never in configs or
  git). It returns no confidences, so every box scores 1.0: yes when a box overlaps the path (within ``near_m``), else 0.

Which image the detector sees (``view``): ``full`` = the camera frame (not the tinted overlay); ``crop`` = the corridor
plus a margin, enlarged ``upscale`` times, so 1 to 2 px wires become 4 to 8 px (the reason ``vlm.overlay`` makes a crop).

The hosted API's request and reply match the platform's example (checked 2026-12-07: ``data={"model", "classes"}``,
``files={"file"}``, reply ``{"images": [{"results": [{"name", "class", "box": {"x1", ...}}]}]}``). Try one frame with
``python -m vlm.detector_judge --image <png> --backend ultralytics_api`` before any batch run.

No ground truth is used here (CLAUDE.md rule 5): the judge sees only the RGB frame.
"""
from __future__ import annotations

import argparse
import io
import json
import os
import time
from dataclasses import dataclass, field
from typing import Any, Callable, Sequence

import numpy as np
from PIL import Image

from interfaces import VLMAnswer
from vlm.overlay import Box, corridor_box

# Names for the placed families (sim.scenario) and the map scenery the drone hits, in plain words. A detector may
# know some phrasings better than others; this list is a starting point, to be checked on train frames only.
DEFAULT_CLASSES: tuple[str, ...] = (
    "wire", "power line", "cable", "pole", "post", "glass panel", "window", "wall", "box", "ball",
    "tree", "building", "fence", "street lamp",
)
API_URL = "https://api.ultralytics.com/v1/predict"

Detection = tuple[float, float, float, float, float, str]  # x0, y0, x1, y1 (pixels of the camera frame), score, label


def overlaps(det: Detection, box: Box) -> bool:
    """Does a detection (x0, y0, x1, y1 in pixels) intersect the corridor box (r0, r1, c0, c1, half-open)?"""
    x0, y0, x1, y1 = det[:4]
    r0, r1, c0, c1 = box
    return x0 < c1 and x1 > c0 and y0 < r1 and y1 > r0


def crop_with_box(rgb: np.ndarray, box: Box, margin: float = 0.5, upscale: int = 4) -> tuple[np.ndarray, Box]:
    """The corridor plus ``margin`` (as ``vlm.overlay.crop_region``), enlarged ``upscale`` times, and where the
    corridor box lies inside that crop."""
    crop, inner, _ = _crop(rgb, box, margin, upscale)
    return crop, inner


def _crop(rgb: np.ndarray, box: Box, margin: float, upscale: int) -> tuple[np.ndarray, Box, tuple[int, int]]:
    r0, r1, c0, c1 = box
    h, w = rgb.shape[:2]
    mr, mc = int(round(margin * (r1 - r0))), int(round(margin * (c1 - c0)))
    rr0, rr1, cc0, cc1 = max(0, r0 - mr), min(h, r1 + mr), max(0, c0 - mc), min(w, c1 + mc)
    crop = rgb[rr0:rr1, cc0:cc1]
    if upscale > 1:
        crop = np.asarray(Image.fromarray(crop).resize((crop.shape[1] * upscale, crop.shape[0] * upscale), Image.BICUBIC))
    inner = ((r0 - rr0) * upscale, (r1 - rr0) * upscale, (c0 - cc0) * upscale, (c1 - cc0) * upscale)
    return np.ascontiguousarray(crop), inner, (rr0, cc0)


def box_depth(det: Detection, box: Box, depth: np.ndarray, q: float = 10.0) -> float:
    """``q``-th percentile of the estimated depth where the detection overlaps the corridor (metres): how far the fast
    stack thinks the detected thing is. A low percentile, so a near part counts even if the box also covers sky."""
    r0, r1, c0, c1 = box
    x0, y0, x1, y1 = det[:4]
    ra, rb = max(r0, int(np.floor(y0))), min(r1, int(np.ceil(y1)))
    ca, cb = max(c0, int(np.floor(x0))), min(c1, int(np.ceil(x1)))
    patch = depth[ra:rb, ca:cb]
    return float(np.percentile(patch, q)) if patch.size else float("inf")


def corridor_score(dets: Sequence[Detection], box: Box, depth: np.ndarray | None = None,
                   near_m: float | None = None) -> tuple[float, Detection | None]:
    """Best score among detections that overlap the corridor (0 and None when none does). With ``near_m`` and an
    estimated ``depth``, only detections the fast stack puts nearer than ``near_m`` count."""
    hits = [d for d in dets if overlaps(d, box)]
    if near_m is not None:
        if depth is None:
            raise ValueError("near_m needs the fast stack's depth (set_depth)")
        hits = [d for d in hits if box_depth(d, box, depth) < near_m]
    if not hits:
        return 0.0, None
    best = max(hits, key=lambda d: d[4])
    return float(best[4]), best


def parse_api_response(reply: Any, classes: Sequence[str]) -> list[Detection]:
    """Detections from the hosted API's JSON. It returns no confidences, so every box scores 1.0: the order of the
    list follows the order of ``classes`` (Ultralytics' example reply, 2026-12-07), not certainty, so it is no score.
    The hosted VLM is a yes/no detector; the distance cut-off (``near_m``) gives its operating points.

    Shapes: ``{"images": [{"results": [...]}]}`` (the documented one), also ``{"results": [...]}``,
    ``{"data": [...]}`` or a bare list; each item has ``box`` = ``{"x1", "y1", "x2", "y2"}`` or ``[x1, y1, x2, y2]``
    (or ``xyxy``), and ``name`` or ``class`` (an index into ``classes``). A ``confidence`` field, if present, is kept
    instead."""
    items: Any = reply
    if isinstance(items, dict):
        if "images" in items and items["images"]:
            items = items["images"][0].get("results", [])
        else:
            items = items.get("results", items.get("data", items.get("predictions")))
    if not isinstance(items, list):
        raise ValueError(f"unrecognised API reply (no list of detections): {json.dumps(reply)[:500]}")
    dets: list[Detection] = []
    for it in items:
        b = it.get("box", it.get("xyxy", it.get("bbox")))
        if isinstance(b, dict):
            x0, y0, x1, y1 = (float(b[k]) for k in ("x1", "y1", "x2", "y2"))
        elif isinstance(b, (list, tuple)) and len(b) == 4:
            x0, y0, x1, y1 = (float(v) for v in b)
        else:
            raise ValueError(f"unrecognised box in API reply: {json.dumps(it)[:300]}")
        label = it.get("name")
        if label is None and isinstance(it.get("class"), int) and 0 <= it["class"] < len(classes):
            label = classes[it["class"]]
        score = float(it["confidence"]) if it.get("confidence") is not None else 1.0
        dets.append((x0, y0, x1, y1, score, str(label)))
    return dets


@dataclass
class DetectorJudge:
    """``ask`` answers "yes" when the best detection overlapping the flight path scores above ``tau``.

    ``detect`` (image -> detections) can be injected (tests); otherwise the backend is loaded on first use."""

    backend: str = "yoloe"
    model: str = "yoloe-26s-seg.pt"
    classes: tuple[str, ...] = DEFAULT_CLASSES
    tau: float = 0.25
    near_m: float | None = None  # keep only boxes the fast stack's depth puts nearer than this (None: any distance)
    conf: float = 0.05  # local detectors drop boxes below this before the corridor test
    view: str = "crop"
    margin: float = 0.5
    upscale: int = 4
    imgsz: int | None = None
    api_key_env: str = "ULTRALYTICS_API_KEY"
    timeout_s: float = 20.0
    detect: Callable[[np.ndarray], list[Detection]] | None = field(default=None, repr=False)
    last_direction: str | None = field(default=None, init=False)  # read by eval.run_episode; a detector names no side
    last_detections: list[Detection] = field(default_factory=list, init=False, repr=False)
    last_hit: Detection | None = field(default=None, init=False, repr=False)
    last_corridor: list[tuple] = field(default_factory=list, init=False, repr=False)  # boxes over the path + their depth
    _depth: np.ndarray | None = field(default=None, init=False, repr=False)

    def __post_init__(self) -> None:
        if self.backend not in ("yoloe", "yolo_world", "ultralytics_api"):
            raise ValueError(f"backend must be yoloe, yolo_world or ultralytics_api, got {self.backend!r}")
        if self.view not in ("full", "crop"):
            raise ValueError(f"view must be full or crop, got {self.view!r}")
        self.classes = tuple(self.classes)

    @property
    def name(self) -> str:
        stem = os.path.splitext(os.path.basename(self.model))[0]
        return f"ultralytics-{stem}" if self.backend == "ultralytics_api" else stem

    # ---- backends ----------------------------------------------------------------------------------------------

    def _load(self) -> None:
        if self.detect is not None:
            return
        if self.backend == "ultralytics_api":
            self.detect = self._api_detect
            return
        from ultralytics import YOLO, YOLOE  # local backends only; not in the project's main environment

        net = YOLOE(self.model) if self.backend == "yoloe" else YOLO(self.model)
        net.set_classes(list(self.classes))  # YOLOE: fetches the text encoder on first call (Ultralytics docs)
        kw: dict[str, Any] = {"conf": self.conf, "verbose": False}
        if self.imgsz:
            kw["imgsz"] = self.imgsz

        def run(img: np.ndarray) -> list[Detection]:
            r = net.predict(np.ascontiguousarray(img[..., ::-1]), **kw)[0]  # numpy input is read as BGR
            names = r.names
            return [(float(a), float(b), float(c), float(d), float(s), str(names[int(k)]))
                    for (a, b, c, d), s, k in zip(r.boxes.xyxy.tolist(), r.boxes.conf.tolist(), r.boxes.cls.tolist())]

        self.detect = run

    def _api_detect(self, img: np.ndarray) -> list[Detection]:
        key = os.environ.get(self.api_key_env)
        if not key:
            raise RuntimeError(f"set {self.api_key_env} to an Ultralytics Platform API key to use the hosted VLM")
        import requests  # only the hosted backend needs it
        buf = io.BytesIO()
        Image.fromarray(img).save(buf, format="PNG")
        resp = requests.post(API_URL, headers={"Authorization": f"Bearer {key}"},
                             data={"model": self.model, "classes": list(self.classes)},
                             files={"file": ("frame.png", buf.getvalue(), "image/png")}, timeout=self.timeout_s)
        if resp.status_code != 200:
            raise RuntimeError(f"Ultralytics API {resp.status_code}: {resp.text[:500]}")
        self.last_raw = resp.json()
        return parse_api_response(self.last_raw, self.classes)

    # ---- the judge interface ---------------------------------------------------------------------------------

    def set_depth(self, depth: np.ndarray | None) -> None:
        """The fast stack's ESTIMATED depth for the frame about to be asked (never ground truth, rule 5); used by
        ``near_m`` and recorded per box. Cleared after each ``ask``."""
        self._depth = depth

    def score(self, image: np.ndarray) -> tuple[float, float]:
        """(corridor score, seconds) for one RGB frame. Sets ``last_detections`` (all boxes, in camera-frame pixels),
        ``last_hit`` and ``last_corridor`` (boxes over the path, each with the depth the fast stack gives it)."""
        self._load()
        box = corridor_box(image.shape)
        start = time.perf_counter()
        if self.view == "crop":
            img, _, (oy, ox) = _crop(image, box, self.margin, self.upscale)
            k = float(self.upscale)
            dets = [(ox + a / k, oy + b / k, ox + c / k, oy + d / k, s, n) for a, b, c, d, s, n in self.detect(img)]
        else:
            dets = list(self.detect(image))
        latency = time.perf_counter() - start
        depth, self._depth = self._depth, None
        self.last_detections = dets
        self.last_corridor = [(*d, box_depth(d, box, depth) if depth is not None else None) for d in dets if overlaps(d, box)]
        s, self.last_hit = corridor_score(dets, box, depth, self.near_m)
        return s, latency

    def ask(self, image: np.ndarray, path_overlay: np.ndarray | None = None, crop: np.ndarray | None = None) -> VLMAnswer:
        """``confidence`` is the corridor score (a detector confidence, or 1.0 for a hosted-API box), not a logit."""
        s, latency = self.score(image)
        return VLMAnswer(answer=bool(s > self.tau), confidence=float(s), latency_s=float(latency))

    def warmup(self, shape: tuple[int, int] = (225, 400)) -> float:
        return self.ask(np.zeros((*shape, 3), dtype=np.uint8)).latency_s


def main(argv: list[str] | None = None) -> None:
    """One frame through the detector: prints the detections, the corridor score and the answer (and, for the hosted
    API, the raw reply, to check the schema before any batch run)."""
    p = argparse.ArgumentParser(description=main.__doc__.split("\n")[0])
    p.add_argument("--image", required=True)
    p.add_argument("--backend", default="yoloe", choices=["yoloe", "yolo_world", "ultralytics_api"])
    p.add_argument("--model", default=None, help="default: yoloe-26s-seg.pt, yolov8s-worldv2.pt or vlm-2b")
    p.add_argument("--view", default="crop", choices=["full", "crop"])
    p.add_argument("--tau", type=float, default=0.25)
    a = p.parse_args(argv)
    model = a.model or {"yoloe": "yoloe-26s-seg.pt", "yolo_world": "yolov8s-worldv2.pt", "ultralytics_api": "vlm-2b"}[a.backend]
    j = DetectorJudge(backend=a.backend, model=model, view=a.view, tau=a.tau)
    rgb = np.asarray(Image.open(a.image).convert("RGB"))
    try:
        ans = j.ask(rgb)
    finally:
        if getattr(j, "last_raw", None) is not None:
            print("raw reply:", json.dumps(j.last_raw)[:3000])
    print(f"{j.name}: answer {'yes' if ans.answer else 'no'}, corridor score {ans.confidence:.3f}, {ans.latency_s:.2f} s")
    for d in j.last_detections:
        print(f"  {d[5]:14s} score {d[4]:.3f} box {[round(v) for v in d[:4]]}{'  <- in path' if d is j.last_hit else ''}")


if __name__ == "__main__":
    main()
