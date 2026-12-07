# VLM probe, d_pos 8.0 m, clear 30.0 m

Frames at or below 3.0 m only.

Clear = no placed obstacle or flight-tube scenery within d_clear; the ground is ignored.

1226 labelled frames of 4960 ({'placed': 40, 'scenery': 222, 'clear': 964}), 60 train seeds, poses {0: 178, 1: 222, 2: 263, 3: 201, 4: 187, 5: 175}. Best layer -18 (picked on seed-CV AUROC), C 0.01.

## Seed-grouped CV (5 folds)

| scorer | AUROC [95% CI, seeds] | recall @ FPR 0.15 | FPR | recall per type | frames |
|---|---|---|---|---|---|
| VLM yes/no score | 0.702 [0.64 to 0.76] | 0.38 | 0.15 | placed 0.23 (n=40), scenery 0.41 (n=222) | 1226 (262 pos) |
| height only (lower = hazard) | 0.547 [0.47 to 0.63] | 0.14 | 0.14 | placed 0.10 (n=40), scenery 0.14 (n=222) | 1226 (262 pos) |
| probe layer -1 | 0.788 [0.73 to 0.84] | 0.59 | 0.15 | placed 0.62 (n=40), scenery 0.59 (n=222) | 1226 (262 pos) |
| probe layer -9 | 0.802 [0.75 to 0.86] | 0.58 | 0.15 | placed 0.60 (n=40), scenery 0.58 (n=222) | 1226 (262 pos) |
| probe layer -18 | 0.803 [0.74 to 0.85] | 0.59 | 0.15 | placed 0.65 (n=40), scenery 0.58 (n=222) | 1226 (262 pos) |

## Leave one start pose out

| scorer | AUROC [95% CI, seeds] | recall @ FPR 0.15 | FPR | recall per type | frames |
|---|---|---|---|---|---|
| probe layer -1 | 0.773 [0.72 to 0.82] | 0.53 | 0.15 | placed 0.60 (n=40), scenery 0.52 (n=222) | 1226 (262 pos) |
| probe layer -9 | 0.761 [0.71 to 0.81] | 0.48 | 0.15 | placed 0.57 (n=40), scenery 0.46 (n=222) | 1226 (262 pos) |
| probe layer -18 | 0.708 [0.65 to 0.75] | 0.43 | 0.15 | placed 0.60 (n=40), scenery 0.40 (n=222) | 1226 (262 pos) |

AUROC per held-out pose: layer -1: {0: 0.7395833333333333, 1: 0.7395066273932254, 2: 0.7316143497757848, 3: 0.7315956322648821, 4: 0.8559602649006622, 5: 0.7787081339712919}; layer -9: {0: 0.7326923076923076, 1: 0.7102356406480118, 2: 0.7551569506726457, 3: 0.71169425854174, 4: 0.8725165562913908, 5: 0.7830940988835726}; layer -18: {0: 0.6807692307692308, 1: 0.6785714285714286, 2: 0.761322869955157, 3: 0.7328284607256076, 4: 0.7987490802060339, 5: 0.8203083466241361}

## Frames depth missed (estimate clear at d_pos; what the gate sends)

| scorer | AUROC [95% CI, seeds] | recall @ FPR 0.15 | FPR | recall per type | frames |
|---|---|---|---|---|---|
| VLM yes/no score | 0.704 [0.64 to 0.76] | 0.39 | 0.15 | placed 0.23 (n=39), scenery 0.42 (n=209) | 1210 (248 pos) |
| height only (lower = hazard) | 0.546 [0.46 to 0.63] | 0.14 | 0.14 | placed 0.10 (n=39), scenery 0.15 (n=209) | 1210 (248 pos) |
| probe layer -1 | 0.780 [0.72 to 0.83] | 0.58 | 0.15 | placed 0.62 (n=39), scenery 0.57 (n=209) | 1210 (248 pos) |
| probe layer -9 | 0.797 [0.74 to 0.85] | 0.57 | 0.15 | placed 0.59 (n=39), scenery 0.56 (n=209) | 1210 (248 pos) |
| probe layer -18 | 0.796 [0.73 to 0.85] | 0.58 | 0.15 | placed 0.69 (n=39), scenery 0.56 (n=209) | 1210 (248 pos) |

## Placed hazards: recall by family at the same cut (FPR 0.15)

- VLM yes/no score: box_1m_black 0.00 (n=2), box_1m_grey 0.00 (n=2), glass_pane_alpha20 0.30 (n=27), pole_10cm_axis_y 1.00 (n=1), wall_white_featureless 0.00 (n=1), wire_1cm_axis_z 0.00 (n=4), wire_3cm_axis_z 0.00 (n=3)
- probe layer -1: box_1m_black 0.50 (n=2), box_1m_grey 1.00 (n=2), glass_pane_alpha20 0.78 (n=27), pole_10cm_axis_y 0.00 (n=1), wall_white_featureless 1.00 (n=1), wire_1cm_axis_z 0.00 (n=4), wire_3cm_axis_z 0.00 (n=3)
- probe layer -9: box_1m_black 0.00 (n=2), box_1m_grey 1.00 (n=2), glass_pane_alpha20 0.78 (n=27), pole_10cm_axis_y 0.00 (n=1), wall_white_featureless 1.00 (n=1), wire_1cm_axis_z 0.00 (n=4), wire_3cm_axis_z 0.00 (n=3)
- probe layer -18: box_1m_black 1.00 (n=2), box_1m_grey 1.00 (n=2), glass_pane_alpha20 0.78 (n=27), pole_10cm_axis_y 0.00 (n=1), wall_white_featureless 0.00 (n=1), wire_1cm_axis_z 0.25 (n=4), wire_3cm_axis_z 0.00 (n=3)
- probe layer -1, depth missed: box_1m_black 0.50 (n=2), box_1m_grey 1.00 (n=2), glass_pane_alpha20 0.78 (n=27), pole_10cm_axis_y 0.00 (n=1), wire_1cm_axis_z 0.00 (n=4), wire_3cm_axis_z 0.00 (n=3)
- probe layer -9, depth missed: box_1m_black 0.00 (n=2), box_1m_grey 1.00 (n=2), glass_pane_alpha20 0.78 (n=27), pole_10cm_axis_y 0.00 (n=1), wire_1cm_axis_z 0.00 (n=4), wire_3cm_axis_z 0.00 (n=3)
- probe layer -18, depth missed: box_1m_black 1.00 (n=2), box_1m_grey 1.00 (n=2), glass_pane_alpha20 0.78 (n=27), pole_10cm_axis_y 1.00 (n=1), wire_1cm_axis_z 0.25 (n=4), wire_3cm_axis_z 0.00 (n=3)

D23 pass: recall >= 0.60 at FPR <= 0.15. Train seeds only; val is for the closed-loop sweep.
