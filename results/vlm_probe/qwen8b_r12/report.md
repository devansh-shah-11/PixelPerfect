# VLM probe, d_pos 8.0 m, clear 30.0 m


Clear = no placed obstacle or flight-tube scenery within d_clear; the ground is ignored.

20773 labelled frames of 28502 ({'placed': 258, 'scenery': 2626, 'clear': 17889}), 180 train seeds, poses {0: 3141, 1: 2784, 2: 4770, 3: 4477, 4: 2800, 5: 2801}. Features: results/vlm_features/qwen8b, results/vlm_features/qwen8b_data2.


Best layer -18 (picked on seed-CV AUROC), C 0.01.

## Seed-grouped CV (5 folds)

| scorer | AUROC [95% CI, seeds] | recall @ FPR 0.15 | FPR | recall per type | frames |
|---|---|---|---|---|---|
| VLM yes/no score | 0.588 [0.55 to 0.63] | 0.29 | 0.15 | placed 0.38 (n=258), scenery 0.28 (n=2626) | 20773 (2884 pos) |
| height only (lower = hazard) | 0.569 [0.51 to 0.63] | 0.35 | 0.14 | placed 0.59 (n=258), scenery 0.32 (n=2626) | 20773 (2884 pos) |
| probe layer -1 | 0.972 [0.96 to 0.98] | 0.95 | 0.15 | placed 0.88 (n=258), scenery 0.95 (n=2626) | 20773 (2884 pos) |
| probe layer -9 | 0.973 [0.97 to 0.98] | 0.94 | 0.15 | placed 0.88 (n=258), scenery 0.95 (n=2626) | 20773 (2884 pos) |
| probe layer -18 | 0.973 [0.97 to 0.98] | 0.95 | 0.15 | placed 0.89 (n=258), scenery 0.95 (n=2626) | 20773 (2884 pos) |

## Leave one start pose out

| scorer | AUROC [95% CI, seeds] | recall @ FPR 0.15 | FPR | recall per type | frames |
|---|---|---|---|---|---|
| probe layer -1 | 0.907 [0.89 to 0.92] | 0.80 | 0.15 | placed 0.77 (n=258), scenery 0.80 (n=2626) | 20773 (2884 pos) |
| probe layer -9 | 0.907 [0.89 to 0.92] | 0.79 | 0.15 | placed 0.79 (n=258), scenery 0.79 (n=2626) | 20773 (2884 pos) |
| probe layer -18 | 0.894 [0.87 to 0.91] | 0.77 | 0.15 | placed 0.79 (n=258), scenery 0.77 (n=2626) | 20773 (2884 pos) |

AUROC per held-out pose: layer -1: {0: 0.9595512454066832, 1: 0.9124512343048226, 2: 0.8605011107469317, 3: 0.9518943390650922, 4: 0.9190076477770096, 5: 0.9163232671135987}; layer -9: {0: 0.952418123131358, 1: 0.9194771825722059, 2: 0.860286104878042, 3: 0.9514366334709663, 4: 0.9305321349720981, 5: 0.9159346711471689}; layer -18: {0: 0.9456777119067864, 1: 0.9136949644297282, 2: 0.8351776914952922, 3: 0.9468386997306764, 4: 0.923309605923517, 5: 0.9135397271814025}

## Frames depth missed (estimate clear at d_pos; what the gate sends)

| scorer | AUROC [95% CI, seeds] | recall @ FPR 0.15 | FPR | recall per type | frames |
|---|---|---|---|---|---|
| VLM yes/no score | 0.617 [0.58 to 0.65] | 0.32 | 0.15 | placed 0.39 (n=250), scenery 0.31 (n=1903) | 19974 (2153 pos) |
| height only (lower = hazard) | 0.690 [0.64 to 0.74] | 0.45 | 0.14 | placed 0.60 (n=250), scenery 0.43 (n=1903) | 19974 (2153 pos) |
| probe layer -1 | 0.963 [0.96 to 0.97] | 0.93 | 0.15 | placed 0.88 (n=250), scenery 0.94 (n=1903) | 19974 (2153 pos) |
| probe layer -9 | 0.965 [0.96 to 0.97] | 0.93 | 0.15 | placed 0.88 (n=250), scenery 0.93 (n=1903) | 19974 (2153 pos) |
| probe layer -18 | 0.965 [0.96 to 0.97] | 0.93 | 0.15 | placed 0.90 (n=250), scenery 0.94 (n=1903) | 19974 (2153 pos) |

## Placed hazards: recall by family at the same cut (FPR 0.15)

- VLM yes/no score: ball_20cm_red 1.00 (n=2), box_1m_black 0.00 (n=9), box_1m_grey 0.18 (n=11), glass_pane_alpha20 0.43 (n=182), pole_10cm_axis_y 1.00 (n=6), wall_white_featureless 0.12 (n=8), wire_1cm_axis_z 0.22 (n=18), wire_3cm_axis_z 0.27 (n=22)
- probe layer -1: ball_20cm_red 1.00 (n=2), box_1m_black 0.89 (n=9), box_1m_grey 1.00 (n=11), glass_pane_alpha20 0.95 (n=182), pole_10cm_axis_y 1.00 (n=6), wall_white_featureless 0.62 (n=8), wire_1cm_axis_z 0.56 (n=18), wire_3cm_axis_z 0.50 (n=22)
- probe layer -9: ball_20cm_red 1.00 (n=2), box_1m_black 0.78 (n=9), box_1m_grey 1.00 (n=11), glass_pane_alpha20 0.95 (n=182), pole_10cm_axis_y 0.83 (n=6), wall_white_featureless 0.50 (n=8), wire_1cm_axis_z 0.56 (n=18), wire_3cm_axis_z 0.64 (n=22)
- probe layer -18: ball_20cm_red 1.00 (n=2), box_1m_black 0.89 (n=9), box_1m_grey 1.00 (n=11), glass_pane_alpha20 0.95 (n=182), pole_10cm_axis_y 1.00 (n=6), wall_white_featureless 0.75 (n=8), wire_1cm_axis_z 0.67 (n=18), wire_3cm_axis_z 0.55 (n=22)
- probe layer -1, depth missed: ball_20cm_red 1.00 (n=2), box_1m_black 0.86 (n=7), box_1m_grey 1.00 (n=8), glass_pane_alpha20 0.95 (n=182), pole_10cm_axis_y 1.00 (n=6), wall_white_featureless 0.60 (n=5), wire_1cm_axis_z 0.56 (n=18), wire_3cm_axis_z 0.50 (n=22)
- probe layer -9, depth missed: ball_20cm_red 1.00 (n=2), box_1m_black 0.86 (n=7), box_1m_grey 1.00 (n=8), glass_pane_alpha20 0.95 (n=182), pole_10cm_axis_y 0.83 (n=6), wall_white_featureless 0.40 (n=5), wire_1cm_axis_z 0.56 (n=18), wire_3cm_axis_z 0.64 (n=22)
- probe layer -18, depth missed: ball_20cm_red 1.00 (n=2), box_1m_black 0.86 (n=7), box_1m_grey 1.00 (n=8), glass_pane_alpha20 0.95 (n=182), pole_10cm_axis_y 1.00 (n=6), wall_white_featureless 0.80 (n=5), wire_1cm_axis_z 0.72 (n=18), wire_3cm_axis_z 0.59 (n=22)

D23 pass: recall >= 0.60 at FPR <= 0.15. Train seeds only; val is for the closed-loop sweep.
