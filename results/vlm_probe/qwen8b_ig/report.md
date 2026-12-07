# VLM probe, d_pos 8.0 m, clear 30.0 m


Clear = no placed obstacle or flight-tube scenery within d_clear; the ground is ignored.

3558 labelled frames of 4960 ({'placed': 49, 'scenery': 440, 'clear': 3069}), 60 train seeds, poses {0: 454, 1: 489, 2: 909, 3: 737, 4: 473, 5: 496}. Best layer -9 (picked on seed-CV AUROC), C 0.01.

## Seed-grouped CV (5 folds)

| scorer | AUROC [95% CI, seeds] | recall @ FPR 0.15 | FPR | recall per type | frames |
|---|---|---|---|---|---|
| VLM yes/no score | 0.604 [0.52 to 0.68] | 0.27 | 0.15 | placed 0.16 (n=49), scenery 0.28 (n=440) | 3558 (489 pos) |
| height only (lower = hazard) | 0.552 [0.44 to 0.69] | 0.30 | 0.15 | placed 0.39 (n=49), scenery 0.30 (n=440) | 3558 (489 pos) |
| probe layer -1 | 0.927 [0.90 to 0.95] | 0.84 | 0.15 | placed 0.82 (n=49), scenery 0.84 (n=440) | 3558 (489 pos) |
| probe layer -9 | 0.932 [0.91 to 0.95] | 0.86 | 0.15 | placed 0.80 (n=49), scenery 0.87 (n=440) | 3558 (489 pos) |
| probe layer -18 | 0.927 [0.90 to 0.94] | 0.85 | 0.15 | placed 0.76 (n=49), scenery 0.86 (n=440) | 3558 (489 pos) |

## Leave one start pose out

| scorer | AUROC [95% CI, seeds] | recall @ FPR 0.15 | FPR | recall per type | frames |
|---|---|---|---|---|---|
| probe layer -1 | 0.863 [0.83 to 0.89] | 0.69 | 0.15 | placed 0.67 (n=49), scenery 0.69 (n=440) | 3558 (489 pos) |
| probe layer -9 | 0.877 [0.85 to 0.90] | 0.69 | 0.15 | placed 0.73 (n=49), scenery 0.69 (n=440) | 3558 (489 pos) |
| probe layer -18 | 0.875 [0.84 to 0.90] | 0.72 | 0.15 | placed 0.71 (n=49), scenery 0.72 (n=440) | 3558 (489 pos) |

AUROC per held-out pose: layer -1: {0: 0.8748443337484434, 1: 0.8655872327238922, 2: 0.8593904573472338, 3: 0.8653510857505151, 4: 0.890865093768905, 5: 0.917062477164779}; layer -9: {0: 0.8291451698985945, 1: 0.8504028509451503, 2: 0.8823339167491059, 3: 0.8792994135362181, 4: 0.9016938898971567, 5: 0.9225185726464499}; layer -18: {0: 0.8863636363636364, 1: 0.7938487759528974, 2: 0.8616638764173198, 3: 0.8629339039467429, 4: 0.880096793708409, 5: 0.923858238947753}

## Frames depth missed (estimate clear at d_pos; what the gate sends)

| scorer | AUROC [95% CI, seeds] | recall @ FPR 0.15 | FPR | recall per type | frames |
|---|---|---|---|---|---|
| VLM yes/no score | 0.612 [0.54 to 0.68] | 0.29 | 0.15 | placed 0.17 (n=47), scenery 0.30 (n=321) | 3430 (368 pos) |
| height only (lower = hazard) | 0.673 [0.59 to 0.75] | 0.38 | 0.15 | placed 0.38 (n=47), scenery 0.38 (n=321) | 3430 (368 pos) |
| probe layer -1 | 0.905 [0.88 to 0.93] | 0.79 | 0.15 | placed 0.81 (n=47), scenery 0.79 (n=321) | 3430 (368 pos) |
| probe layer -9 | 0.913 [0.89 to 0.93] | 0.82 | 0.15 | placed 0.79 (n=47), scenery 0.82 (n=321) | 3430 (368 pos) |
| probe layer -18 | 0.905 [0.88 to 0.93] | 0.80 | 0.15 | placed 0.74 (n=47), scenery 0.80 (n=321) | 3430 (368 pos) |

## Placed hazards: recall by family at the same cut (FPR 0.15)

- VLM yes/no score: box_1m_black 0.00 (n=2), box_1m_grey 0.00 (n=3), glass_pane_alpha20 0.19 (n=32), pole_10cm_axis_y 1.00 (n=1), wall_white_featureless 0.25 (n=4), wire_1cm_axis_z 0.00 (n=4), wire_3cm_axis_z 0.00 (n=3)
- probe layer -1: box_1m_black 1.00 (n=2), box_1m_grey 1.00 (n=3), glass_pane_alpha20 0.84 (n=32), pole_10cm_axis_y 1.00 (n=1), wall_white_featureless 0.75 (n=4), wire_1cm_axis_z 0.50 (n=4), wire_3cm_axis_z 0.67 (n=3)
- probe layer -9: box_1m_black 1.00 (n=2), box_1m_grey 1.00 (n=3), glass_pane_alpha20 0.84 (n=32), pole_10cm_axis_y 1.00 (n=1), wall_white_featureless 0.75 (n=4), wire_1cm_axis_z 0.25 (n=4), wire_3cm_axis_z 0.67 (n=3)
- probe layer -18: box_1m_black 0.50 (n=2), box_1m_grey 0.67 (n=3), glass_pane_alpha20 0.81 (n=32), pole_10cm_axis_y 1.00 (n=1), wall_white_featureless 0.75 (n=4), wire_1cm_axis_z 0.50 (n=4), wire_3cm_axis_z 0.67 (n=3)
- probe layer -1, depth missed: box_1m_black 1.00 (n=2), box_1m_grey 1.00 (n=3), glass_pane_alpha20 0.84 (n=32), pole_10cm_axis_y 1.00 (n=1), wall_white_featureless 0.50 (n=2), wire_1cm_axis_z 0.50 (n=4), wire_3cm_axis_z 0.67 (n=3)
- probe layer -9, depth missed: box_1m_black 1.00 (n=2), box_1m_grey 1.00 (n=3), glass_pane_alpha20 0.84 (n=32), pole_10cm_axis_y 1.00 (n=1), wall_white_featureless 0.50 (n=2), wire_1cm_axis_z 0.25 (n=4), wire_3cm_axis_z 0.67 (n=3)
- probe layer -18, depth missed: box_1m_black 0.50 (n=2), box_1m_grey 0.67 (n=3), glass_pane_alpha20 0.81 (n=32), pole_10cm_axis_y 1.00 (n=1), wall_white_featureless 0.50 (n=2), wire_1cm_axis_z 0.50 (n=4), wire_3cm_axis_z 0.67 (n=3)

D23 pass: recall >= 0.60 at FPR <= 0.15. Train seeds only; val is for the closed-loop sweep.
