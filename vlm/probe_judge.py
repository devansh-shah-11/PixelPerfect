"""The frozen VLM plus the trained probe head as the slow system (plan 2026-11-27 step 3; D18: the judge is swappable).

``vlm.probe`` trains a logistic head on the frozen Qwen3-VL-8B's hidden state ("is something in the flight path within
8 m?", labels from simulator truth, offline only). This judge runs the same 8B forward pass as ``QwenVLJudge`` on the
same inputs the features were extracted with (path overlay + crop, prompt of condition "both"), reads the last token's
hidden state at the probe's layer, and answers "yes" when the head's score is above the cut. One pass, so the latency
is that of the plain yes/no judge. No ground truth is read here (CLAUDE.md rule 5): only the RGB frame.

    judge = ProbeJudge("results/vlm_probe/qwen8b_ig/probe.json")      # or eval.factory.make_judge("probe", probe=...)
    answer = judge.ask(rgb, overlay, crop)                              # confidence = probe score, tau = the cut

The cut in ``probe.json`` is at FPR 0.15 on the pooled out-of-fold training scores (D23). ``tau`` overrides it; tune
any other cut on val seeds only.
"""
from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any

import numpy as np

from interfaces import VLMAnswer
from vlm.features import use_flight_inputs
from vlm.judge import QwenVLJudge, _slug_model
from vlm.probe import head_score


class ProbeJudge(QwenVLJudge):
    """``QwenVLJudge`` whose answer comes from the probe head on its hidden state, not from the yes/no logits."""

    def __init__(self, probe: str | Path, tau: float | None = None, model_id: str | None = None, **kw: Any) -> None:
        self.head: dict[str, Any] = json.loads(Path(probe).read_text())
        self.probe_path = str(probe)
        self.layer = int(self.head["layer"])
        super().__init__(model_id=model_id or self.head["model_id"],
                         tau=float(self.head["cut"]) if tau is None else float(tau), **kw)
        use_flight_inputs(self)  # the inputs the features were extracted with; an override would break the probe
        self.last_vlm_score: float | None = None  # the plain yes/no score from the same pass, for the logs

    @property
    def label(self) -> str:
        return f"{_slug_model(self.spec)}-probe-L{self.layer}"

    def ask(self, image: np.ndarray, path_overlay: np.ndarray, crop: np.ndarray) -> VLMAnswer:
        start = time.perf_counter()
        vlm_score, hidden = self.features(image, path_overlay, crop, (self.layer,))
        score = head_score(self.head, hidden[self.layer])
        latency = time.perf_counter() - start
        self.last_vlm_score = float(vlm_score)
        self.last_direction = None  # the probe names no side; the controller picks it
        return VLMAnswer(answer=bool(score > self.tau), confidence=float(score), latency_s=float(latency))
