# VLM probe, d_pos 8.0 m, clear 30.0 m


Clear = no placed obstacle or flight-tube scenery within d_clear; the ground is ignored.

20773 labelled frames of 28502 ({'placed': 258, 'scenery': 2626, 'clear': 17889}), 180 train seeds, poses {0: 3141, 1: 2784, 2: 4770, 3: 4477, 4: 2800, 5: 2801}. Features: results/vlm_features/qwen8b, results/vlm_features/qwen8b_data2.

Placed-hazard frames weighted x10.2 in every fit.

Best layer -18 (picked on seed-CV AUROC), C 0.01.

## Seed-grouped CV (5 folds)

| scorer | AUROC [95% CI, seeds] | recall @ FPR 0.15 | FPR | recall per type | frames |
|---|---|---|---|---|---|
| VLM yes/no score | 0.588 [0.55 to 0.63] | 0.29 | 0.15 | placed 0.38 (n=258), scenery 0.28 (n=2626) | 20773 (2884 pos) |
| height only (lower = hazard) | 0.569 [0.51 to 0.63] | 0.35 | 0.14 | placed 0.59 (n=258), scenery 0.32 (n=2626) | 20773 (2884 pos) |
| probe layer -1 | 0.969 [0.96 to 0.98] | 0.94 | 0.15 | placed 0.88 (n=258), scenery 0.95 (n=2626) | 20773 (2884 pos) |
| probe layer -9 | 0.971 [0.96 to 0.98] | 0.94 | 0.15 | placed 0.89 (n=258), scenery 0.94 (n=2626) | 20773 (2884 pos) |
| probe layer -18 | 0.972 [0.96 to 0.98] | 0.95 | 0.15 | placed 0.92 (n=258), scenery 0.95 (n=2626) | 20773 (2884 pos) |

## Leave one start pose out

| scorer | AUROC [95% CI, seeds] | recall @ FPR 0.15 | FPR | recall per type | frames |
|---|---|---|---|---|---|
| probe layer -1 | 0.906 [0.89 to 0.92] | 0.79 | 0.15 | placed 0.80 (n=258), scenery 0.79 (n=2626) | 20773 (2884 pos) |
| probe layer -9 | 0.905 [0.89 to 0.92] | 0.78 | 0.15 | placed 0.83 (n=258), scenery 0.78 (n=2626) | 20773 (2884 pos) |
| probe layer -18 | 0.887 [0.87 to 0.91] | 0.75 | 0.15 | placed 0.83 (n=258), scenery 0.74 (n=2626) | 20773 (2884 pos) |

AUROC per held-out pose: layer -1: {0: 0.9521395497751585, 1: 0.916741795888929, 2: 0.8665260024035835, 3: 0.9459289094883173, 4: 0.9168305921778446, 5: 0.9143234423079432}; layer -9: {0: 0.9489001672407406, 1: 0.9267490082942662, 2: 0.8563540187188171, 3: 0.9452439570816691, 4: 0.9263050632589774, 5: 0.9183687542750216}; layer -18: {0: 0.9415010461009887, 1: 0.9117279447923154, 2: 0.81881693545902, 3: 0.9462918619945363, 4: 0.9133416867366767, 5: 0.9105483769362235}

## Frames depth missed (estimate clear at d_pos; what the gate sends)

| scorer | AUROC [95% CI, seeds] | recall @ FPR 0.15 | FPR | recall per type | frames |
|---|---|---|---|---|---|
| VLM yes/no score | 0.617 [0.58 to 0.65] | 0.32 | 0.15 | placed 0.39 (n=250), scenery 0.31 (n=1903) | 19974 (2153 pos) |
| height only (lower = hazard) | 0.690 [0.64 to 0.74] | 0.45 | 0.14 | placed 0.60 (n=250), scenery 0.43 (n=1903) | 19974 (2153 pos) |
| probe layer -1 | 0.960 [0.95 to 0.97] | 0.92 | 0.15 | placed 0.88 (n=250), scenery 0.93 (n=1903) | 19974 (2153 pos) |
| probe layer -9 | 0.963 [0.95 to 0.97] | 0.92 | 0.15 | placed 0.89 (n=250), scenery 0.92 (n=1903) | 19974 (2153 pos) |
| probe layer -18 | 0.964 [0.96 to 0.97] | 0.93 | 0.15 | placed 0.92 (n=250), scenery 0.93 (n=1903) | 19974 (2153 pos) |

## Placed hazards: recall by family at the same cut (FPR 0.15)

- VLM yes/no score: ball_20cm_red 1.00 (n=2), box_1m_black 0.00 (n=9), box_1m_grey 0.18 (n=11), glass_pane_alpha20 0.43 (n=182), pole_10cm_axis_y 1.00 (n=6), wall_white_featureless 0.12 (n=8), wire_1cm_axis_z 0.22 (n=18), wire_3cm_axis_z 0.27 (n=22)
- probe layer -1: ball_20cm_red 1.00 (n=2), box_1m_black 0.78 (n=9), box_1m_grey 1.00 (n=11), glass_pane_alpha20 0.97 (n=182), pole_10cm_axis_y 0.83 (n=6), wall_white_featureless 0.62 (n=8), wire_1cm_axis_z 0.56 (n=18), wire_3cm_axis_z 0.50 (n=22)
- probe layer -9: ball_20cm_red 1.00 (n=2), box_1m_black 0.78 (n=9), box_1m_grey 1.00 (n=11), glass_pane_alpha20 0.97 (n=182), pole_10cm_axis_y 0.83 (n=6), wall_white_featureless 0.62 (n=8), wire_1cm_axis_z 0.50 (n=18), wire_3cm_axis_z 0.59 (n=22)
- probe layer -18: ball_20cm_red 1.00 (n=2), box_1m_black 0.89 (n=9), box_1m_grey 1.00 (n=11), glass_pane_alpha20 0.98 (n=182), pole_10cm_axis_y 1.00 (n=6), wall_white_featureless 0.75 (n=8), wire_1cm_axis_z 0.72 (n=18), wire_3cm_axis_z 0.55 (n=22)
- probe layer -1, depth missed: ball_20cm_red 1.00 (n=2), box_1m_black 0.71 (n=7), box_1m_grey 1.00 (n=8), glass_pane_alpha20 0.97 (n=182), pole_10cm_axis_y 0.83 (n=6), wall_white_featureless 0.60 (n=5), wire_1cm_axis_z 0.56 (n=18), wire_3cm_axis_z 0.50 (n=22)
- probe layer -9, depth missed: ball_20cm_red 1.00 (n=2), box_1m_black 0.71 (n=7), box_1m_grey 1.00 (n=8), glass_pane_alpha20 0.97 (n=182), pole_10cm_axis_y 0.83 (n=6), wall_white_featureless 0.60 (n=5), wire_1cm_axis_z 0.56 (n=18), wire_3cm_axis_z 0.59 (n=22)
- probe layer -18, depth missed: ball_20cm_red 1.00 (n=2), box_1m_black 0.86 (n=7), box_1m_grey 1.00 (n=8), glass_pane_alpha20 0.98 (n=182), pole_10cm_axis_y 1.00 (n=6), wall_white_featureless 0.80 (n=5), wire_1cm_axis_z 0.72 (n=18), wire_3cm_axis_z 0.55 (n=22)

D23 pass: recall >= 0.60 at FPR <= 0.15. Train seeds only; val is for the closed-loop sweep.
