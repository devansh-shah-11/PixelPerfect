"""vlm.probe_judge: the probe head as plain numbers, and the judge on a fake 8B (no GPU, no download)."""
import json

import numpy as np

from vlm import probe as P
from vlm.probe_judge import ProbeJudge


def _fitted(dim=6, seed=0):
    rng = np.random.default_rng(seed)
    X = rng.normal(size=(200, dim)).astype(np.float16).astype(np.float32)  # stored as float16, like vlm.features
    y = (X[:, 0] + 0.3 * rng.normal(size=200) > 0).astype(int)
    return P._model(1.0).fit(X, y), X


def _head_file(tmp_path, cut=0.0, layer=-9):
    model, _ = _fitted()
    head = P.export_head(model, layer=layer, cut=cut, model_id="Qwen/Qwen3-VL-8B-Instruct")
    p = tmp_path / "probe.json"
    p.write_text(json.dumps(head))
    return p, model


def test_exported_head_matches_sklearn():
    model, X = _fitted()
    head = P.export_head(model, layer=-1, cut=0.0)
    ours = np.array([P.head_score(head, x) for x in X[:20]])
    assert np.allclose(ours, model.decision_function(X[:20]), atol=1e-6)


class FakeProbeJudge(ProbeJudge):
    """The 8B replaced by a fixed hidden state; records what it was shown."""

    def __init__(self, probe, hidden, **kw):
        super().__init__(probe, **kw)
        self._yes_ids, self._no_ids = [1], [2]
        self.hidden, self.seen = np.asarray(hidden, dtype=np.float32), None

    def _hidden(self, images, layers):
        self.seen = (len(images), self.prompt, tuple(layers))
        return np.zeros(4), {i: self.hidden for i in layers}


def test_answer_is_the_head_score_against_the_cut(tmp_path):
    path, model = _head_file(tmp_path, cut=0.0)
    img = np.zeros((9, 16, 3), dtype=np.uint8)
    hazard, clear = np.array([3.0, 0, 0, 0, 0, 0]), np.array([-3.0, 0, 0, 0, 0, 0])
    j = FakeProbeJudge(path, hazard)
    a = j.ask(img, img, img)
    assert a.answer and np.isclose(a.confidence, model.decision_function(hazard[None].astype(np.float32))[0], atol=1e-4)
    assert j.seen[0] == 2 and j.seen[2] == (-9,)  # overlay + crop, one pass at the probe's layer
    assert j.last_direction is None and j.last_vlm_score is not None
    assert not FakeProbeJudge(path, clear).ask(img, img, img).answer
    assert not FakeProbeJudge(path, hazard, tau=1e9).ask(img, img, img).answer  # tau overrides the stored cut


def test_judge_uses_the_feature_extraction_inputs(tmp_path):
    from vlm.judge import QwenVLJudge
    from vlm.features import use_flight_inputs

    ref = QwenVLJudge()
    use_flight_inputs(ref)
    path, _ = _head_file(tmp_path)
    j = FakeProbeJudge(path, np.zeros(6))
    assert (j.prompt, j.use_overlay, j.use_crop, j.invert) == (ref.prompt, ref.use_overlay, ref.use_crop, ref.invert)
    assert j.spec == "Qwen/Qwen3-VL-8B-Instruct"


def test_factory_builds_the_probe_judge(tmp_path):
    from eval.factory import make_judge

    path, _ = _head_file(tmp_path, layer=-1)
    j, label = make_judge("probe", probe=str(path))
    assert isinstance(j, ProbeJudge) and label == "qwen3-vl-8b-probe-L-1" and j._model is None  # lazy: no load yet
