from pathlib import Path

from eval.report_points import main, points

V3 = Path(__file__).resolve().parents[1] / "results/sweeps/cone_vlm_response_v3"


def test_points_match_the_v3_table():
    rows = {r["policy"]: r for r in points("v3", V3)}
    assert {p: r["crashes"] for p, r in rows.items()} == {"always": 13, "gate_mlp": 6, "never": 25, "oracle": 5}
    assert all(r["flights"] == 40 for r in rows.values())
    assert rows["gate_mlp"]["calls_per_flight"] == 19.1
    assert rows["never"]["crash_lo"] < rows["never"]["crash_rate"] < rows["never"]["crash_hi"]


def test_cli_writes_csv(tmp_path):
    out = tmp_path / "pts.csv"
    main(["--sweep", f"v3={V3}", "--out", str(out)])
    lines = out.read_text().splitlines()
    assert lines[0].startswith("sweep,policy,label,flights,crashes")
    assert len(lines) == 5
