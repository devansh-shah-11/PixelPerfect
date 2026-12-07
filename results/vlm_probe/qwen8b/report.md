# VLM probe, d_pos 8.0 m, clear 30.0 m


2543 labelled frames of 4960 ({'placed': 49, 'scenery': 440, 'clear': 2054}), 60 train seeds, poses {0: 317, 1: 284, 2: 682, 3: 564, 4: 312, 5: 384}. Best layer -9 (picked on seed-CV AUROC), C 0.01.

## Seed-grouped CV (5 folds)

| scorer | AUROC [95% CI, seeds] | recall @ FPR 0.15 | FPR | recall per type | frames |
|---|---|---|---|---|---|
| VLM yes/no score | 0.584 [0.50 to 0.66] | 0.26 | 0.15 | placed 0.14 (n=49), scenery 0.28 (n=440) | 2543 (489 pos) |
| height only (lower = hazard) | 0.674 [0.56 to 0.83] | 0.58 | 0.15 | placed 0.94 (n=49), scenery 0.54 (n=440) | 2543 (489 pos) |
| probe layer -1 | 0.981 [0.97 to 0.99] | 0.97 | 0.15 | placed 0.98 (n=49), scenery 0.97 (n=440) | 2543 (489 pos) |
| probe layer -9 | 0.983 [0.98 to 0.99] | 0.98 | 0.15 | placed 0.98 (n=49), scenery 0.97 (n=440) | 2543 (489 pos) |
| probe layer -18 | 0.977 [0.97 to 0.99] | 0.97 | 0.15 | placed 0.96 (n=49), scenery 0.97 (n=440) | 2543 (489 pos) |

## Leave one start pose out

| scorer | AUROC [95% CI, seeds] | recall @ FPR 0.15 | FPR | recall per type | frames |
|---|---|---|---|---|---|
| probe layer -1 | 0.949 [0.93 to 0.96] | 0.88 | 0.15 | placed 0.92 (n=49), scenery 0.88 (n=440) | 2543 (489 pos) |
| probe layer -9 | 0.952 [0.94 to 0.96] | 0.91 | 0.15 | placed 0.92 (n=49), scenery 0.91 (n=440) | 2543 (489 pos) |
| probe layer -18 | 0.938 [0.92 to 0.95] | 0.90 | 0.15 | placed 0.96 (n=49), scenery 0.89 (n=440) | 2543 (489 pos) |

AUROC per held-out pose: layer -1: {0: 0.9408795962509012, 1: 0.9725167410714286, 2: 0.9262416505063563, 3: 0.9876367845117845, 4: 0.9741644256626969, 5: 0.9773681515617}; layer -9: {0: 0.8951774413201955, 1: 0.9817243303571429, 2: 0.9466575091575091, 3: 0.9879524410774411, 4: 0.970226661544372, 5: 0.9798259088581669}; layer -18: {0: 0.9575823119442441, 1: 0.9373604910714286, 2: 0.9198987287222581, 3: 0.9867950336700337, 4: 0.975509028044564, 5: 0.9710872162485066}

## Frames depth missed (estimate clear at d_pos; what the gate sends)

| scorer | AUROC [95% CI, seeds] | recall @ FPR 0.15 | FPR | recall per type | frames |
|---|---|---|---|---|---|
| VLM yes/no score | 0.593 [0.52 to 0.66] | 0.28 | 0.15 | placed 0.15 (n=47), scenery 0.30 (n=321) | 2417 (368 pos) |
| height only (lower = hazard) | 0.816 [0.74 to 0.89] | 0.74 | 0.15 | placed 0.96 (n=47), scenery 0.70 (n=321) | 2417 (368 pos) |
| probe layer -1 | 0.976 [0.97 to 0.98] | 0.96 | 0.15 | placed 0.98 (n=47), scenery 0.96 (n=321) | 2417 (368 pos) |
| probe layer -9 | 0.978 [0.97 to 0.99] | 0.97 | 0.15 | placed 0.98 (n=47), scenery 0.97 (n=321) | 2417 (368 pos) |
| probe layer -18 | 0.971 [0.96 to 0.98] | 0.96 | 0.15 | placed 0.96 (n=47), scenery 0.96 (n=321) | 2417 (368 pos) |

## Placed hazards: recall by family at the same cut (FPR 0.15)

- VLM yes/no score: box_1m_black 0.00 (n=2), box_1m_grey 0.00 (n=3), glass_pane_alpha20 0.16 (n=32), pole_10cm_axis_y 1.00 (n=1), wall_white_featureless 0.25 (n=4), wire_1cm_axis_z 0.00 (n=4), wire_3cm_axis_z 0.00 (n=3)
- probe layer -1: box_1m_black 1.00 (n=2), box_1m_grey 1.00 (n=3), glass_pane_alpha20 0.97 (n=32), pole_10cm_axis_y 1.00 (n=1), wall_white_featureless 1.00 (n=4), wire_1cm_axis_z 1.00 (n=4), wire_3cm_axis_z 1.00 (n=3)
- probe layer -9: box_1m_black 1.00 (n=2), box_1m_grey 1.00 (n=3), glass_pane_alpha20 0.97 (n=32), pole_10cm_axis_y 1.00 (n=1), wall_white_featureless 1.00 (n=4), wire_1cm_axis_z 1.00 (n=4), wire_3cm_axis_z 1.00 (n=3)
- probe layer -18: box_1m_black 1.00 (n=2), box_1m_grey 1.00 (n=3), glass_pane_alpha20 1.00 (n=32), pole_10cm_axis_y 1.00 (n=1), wall_white_featureless 0.50 (n=4), wire_1cm_axis_z 1.00 (n=4), wire_3cm_axis_z 1.00 (n=3)
- probe layer -1, depth missed: box_1m_black 1.00 (n=2), box_1m_grey 1.00 (n=3), glass_pane_alpha20 0.97 (n=32), pole_10cm_axis_y 1.00 (n=1), wall_white_featureless 1.00 (n=2), wire_1cm_axis_z 1.00 (n=4), wire_3cm_axis_z 1.00 (n=3)
- probe layer -9, depth missed: box_1m_black 1.00 (n=2), box_1m_grey 1.00 (n=3), glass_pane_alpha20 0.97 (n=32), pole_10cm_axis_y 1.00 (n=1), wall_white_featureless 1.00 (n=2), wire_1cm_axis_z 1.00 (n=4), wire_3cm_axis_z 1.00 (n=3)
- probe layer -18, depth missed: box_1m_black 1.00 (n=2), box_1m_grey 1.00 (n=3), glass_pane_alpha20 1.00 (n=32), pole_10cm_axis_y 1.00 (n=1), wall_white_featureless 0.00 (n=2), wire_1cm_axis_z 1.00 (n=4), wire_3cm_axis_z 1.00 (n=3)

D23 pass: recall >= 0.60 at FPR <= 0.15. Train seeds only; val is for the closed-loop sweep.
