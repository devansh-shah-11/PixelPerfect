# VLM probe, d_pos 8.0 m, clear 30.0 m

Frames at or below 4.0 m only.

337 labelled frames of 4960 ({'placed': 46, 'scenery': 225, 'clear': 66}), 56 train seeds, poses {0: 57, 1: 37, 2: 62, 3: 47, 4: 47, 5: 87}. Best layer -18 (picked on seed-CV AUROC), C 0.1.

## Seed-grouped CV (5 folds)

| scorer | AUROC [95% CI, seeds] | recall @ FPR 0.15 | FPR | recall per type | frames |
|---|---|---|---|---|---|
| VLM yes/no score | 0.657 [0.58 to 0.74] | 0.29 | 0.14 | placed 0.11 (n=46), scenery 0.32 (n=225) | 337 (271 pos) |
| height only (lower = hazard) | 0.991 [0.98 to 1.00] | 0.98 | 0.14 | placed 0.91 (n=46), scenery 0.99 (n=225) | 337 (271 pos) |
| probe layer -1 | 0.840 [0.77 to 0.90] | 0.67 | 0.14 | placed 0.70 (n=46), scenery 0.66 (n=225) | 337 (271 pos) |
| probe layer -9 | 0.837 [0.78 to 0.88] | 0.64 | 0.14 | placed 0.57 (n=46), scenery 0.66 (n=225) | 337 (271 pos) |
| probe layer -18 | 0.878 [0.82 to 0.92] | 0.68 | 0.14 | placed 0.70 (n=46), scenery 0.67 (n=225) | 337 (271 pos) |

## Leave one start pose out

| scorer | AUROC [95% CI, seeds] | recall @ FPR 0.15 | FPR | recall per type | frames |
|---|---|---|---|---|---|
| probe layer -1 | 0.761 [0.69 to 0.83] | 0.45 | 0.14 | placed 0.54 (n=46), scenery 0.43 (n=225) | 337 (271 pos) |
| probe layer -9 | 0.742 [0.67 to 0.81] | 0.46 | 0.14 | placed 0.48 (n=46), scenery 0.46 (n=225) | 337 (271 pos) |
| probe layer -18 | 0.737 [0.66 to 0.81] | 0.36 | 0.14 | placed 0.54 (n=46), scenery 0.32 (n=225) | 337 (271 pos) |

AUROC per held-out pose: layer -1: {0: 0.7777777777777778, 1: 0.7579365079365079, 2: 0.8176538908246225, 3: 0.9023809523809524, 4: 0.891891891891892, 5: 0.8449367088607596}; layer -9: {0: 0.6535947712418301, 1: 0.7023809523809524, 2: 0.7735191637630662, 3: 0.8952380952380953, 4: 0.9081081081081082, 5: 0.8686708860759493}; layer -18: {0: 0.8562091503267975, 1: 0.7619047619047619, 2: 0.775842044134727, 3: 0.7952380952380952, 4: 0.8324324324324324, 5: 0.9287974683544304}

## Frames depth missed (estimate clear at d_pos; what the gate sends)

| scorer | AUROC [95% CI, seeds] | recall @ FPR 0.15 | FPR | recall per type | frames |
|---|---|---|---|---|---|
| VLM yes/no score | 0.658 [0.58 to 0.74] | 0.29 | 0.14 | placed 0.11 (n=45), scenery 0.33 (n=212) | 323 (257 pos) |
| height only (lower = hazard) | 0.991 [0.98 to 1.00] | 0.98 | 0.14 | placed 0.91 (n=45), scenery 0.99 (n=212) | 323 (257 pos) |
| probe layer -1 | 0.835 [0.77 to 0.89] | 0.66 | 0.14 | placed 0.69 (n=45), scenery 0.66 (n=212) | 323 (257 pos) |
| probe layer -9 | 0.833 [0.77 to 0.88] | 0.63 | 0.14 | placed 0.56 (n=45), scenery 0.65 (n=212) | 323 (257 pos) |
| probe layer -18 | 0.873 [0.81 to 0.92] | 0.66 | 0.14 | placed 0.69 (n=45), scenery 0.66 (n=212) | 323 (257 pos) |

## Placed hazards: recall by family at the same cut (FPR 0.15)

- VLM yes/no score: box_1m_black 0.00 (n=2), box_1m_grey 0.00 (n=3), glass_pane_alpha20 0.12 (n=32), pole_10cm_axis_y 1.00 (n=1), wall_white_featureless 0.00 (n=1), wire_1cm_axis_z 0.00 (n=4), wire_3cm_axis_z 0.00 (n=3)
- probe layer -1: box_1m_black 1.00 (n=2), box_1m_grey 1.00 (n=3), glass_pane_alpha20 0.66 (n=32), pole_10cm_axis_y 1.00 (n=1), wall_white_featureless 1.00 (n=1), wire_1cm_axis_z 0.50 (n=4), wire_3cm_axis_z 0.67 (n=3)
- probe layer -9: box_1m_black 0.50 (n=2), box_1m_grey 0.67 (n=3), glass_pane_alpha20 0.53 (n=32), pole_10cm_axis_y 1.00 (n=1), wall_white_featureless 1.00 (n=1), wire_1cm_axis_z 0.50 (n=4), wire_3cm_axis_z 0.67 (n=3)
- probe layer -18: box_1m_black 1.00 (n=2), box_1m_grey 0.67 (n=3), glass_pane_alpha20 0.69 (n=32), pole_10cm_axis_y 1.00 (n=1), wall_white_featureless 1.00 (n=1), wire_1cm_axis_z 0.25 (n=4), wire_3cm_axis_z 1.00 (n=3)
- probe layer -1, depth missed: box_1m_black 1.00 (n=2), box_1m_grey 1.00 (n=3), glass_pane_alpha20 0.66 (n=32), pole_10cm_axis_y 1.00 (n=1), wire_1cm_axis_z 0.50 (n=4), wire_3cm_axis_z 0.67 (n=3)
- probe layer -9, depth missed: box_1m_black 0.50 (n=2), box_1m_grey 0.67 (n=3), glass_pane_alpha20 0.53 (n=32), pole_10cm_axis_y 1.00 (n=1), wire_1cm_axis_z 0.50 (n=4), wire_3cm_axis_z 0.67 (n=3)
- probe layer -18, depth missed: box_1m_black 1.00 (n=2), box_1m_grey 0.67 (n=3), glass_pane_alpha20 0.69 (n=32), pole_10cm_axis_y 1.00 (n=1), wire_1cm_axis_z 0.25 (n=4), wire_3cm_axis_z 1.00 (n=3)

D23 pass: recall >= 0.60 at FPR <= 0.15. Train seeds only; val is for the closed-loop sweep.
