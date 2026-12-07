Positive: nearest true surface in the window closer than 15 m. Negative: farther than 30 m. In between: ambiguous, excluded. Intervals: 95%, resampling whole flights.

### All frames, cut at confidence 0

| Model / condition | n_pos (flights) | n_neg | recall [95% CI] | precision | FPR | AUROC |
|---|---|---|---|---|---|---|
| Qwen/Qwen3-VL-2B-Instruct / both | 1457 (168) | 1353 | 0.37 [0.31 to 0.43] | 0.88 | 0.06 | 0.67 |
| Qwen/Qwen3-VL-8B-Instruct / both | 1457 (168) | 1353 | 0.14 [0.10 to 0.18] | 1.00 | 0.00 | 0.79 |
| yolo_world:yolov8l-worldv2.pt:crop near15 all / both | 1457 (168) | 1353 | 0.05 [0.03 to 0.07] | 1.00 | 0.00 | 0.52 |
| yolo_world:yolov8l-worldv2.pt:crop near15 placed / both | 1457 (168) | 1353 | 0.03 [0.01 to 0.05] | 1.00 | 0.00 | 0.52 |
| yolo_world:yolov8l-worldv2.pt:crop near30 all / both | 1457 (168) | 1353 | 0.08 [0.06 to 0.11] | 1.00 | 0.00 | 0.54 |
| yolo_world:yolov8l-worldv2.pt:crop near30 placed / both | 1457 (168) | 1353 | 0.05 [0.03 to 0.07] | 1.00 | 0.00 | 0.53 |
| yolo_world:yolov8l-worldv2.pt:crop near8 all / both | 1457 (168) | 1353 | 0.02 [0.01 to 0.03] | 1.00 | 0.00 | 0.51 |
| yolo_world:yolov8l-worldv2.pt:crop near8 placed / both | 1457 (168) | 1353 | 0.01 [0.00 to 0.02] | 1.00 | 0.00 | 0.51 |
| yolo_world:yolov8l-worldv2.pt:crop nearany all / both | 1457 (168) | 1353 | 0.88 [0.84 to 0.93] | 0.49 | 1.00 | 0.26 |
| yolo_world:yolov8l-worldv2.pt:crop nearany placed / both | 1457 (168) | 1353 | 0.75 [0.71 to 0.80] | 0.46 | 0.97 | 0.30 |
| yoloe:yoloe-26l-seg.pt:crop near15 all / both | 1457 (168) | 1353 | 0.10 [0.06 to 0.15] | 1.00 | 0.00 | 0.55 |
| yoloe:yoloe-26l-seg.pt:crop near15 placed / both | 1457 (168) | 1353 | 0.05 [0.02 to 0.08] | 1.00 | 0.00 | 0.52 |
| yoloe:yoloe-26l-seg.pt:crop near30 all / both | 1457 (168) | 1353 | 0.13 [0.09 to 0.17] | 1.00 | 0.00 | 0.56 |
| yoloe:yoloe-26l-seg.pt:crop near30 placed / both | 1457 (168) | 1353 | 0.07 [0.04 to 0.10] | 1.00 | 0.00 | 0.53 |
| yoloe:yoloe-26l-seg.pt:crop near8 all / both | 1457 (168) | 1353 | 0.06 [0.03 to 0.08] | 1.00 | 0.00 | 0.53 |
| yoloe:yoloe-26l-seg.pt:crop near8 placed / both | 1457 (168) | 1353 | 0.03 [0.01 to 0.05] | 1.00 | 0.00 | 0.51 |
| yoloe:yoloe-26l-seg.pt:crop nearany all / both | 1457 (168) | 1353 | 0.91 [0.87 to 0.95] | 0.49 | 1.00 | 0.35 |
| yoloe:yoloe-26l-seg.pt:crop nearany placed / both | 1457 (168) | 1353 | 0.88 [0.84 to 0.92] | 0.49 | 1.00 | 0.39 |
| yoloe:yoloe-26s-seg.pt:crop near15 all / both | 1457 (168) | 1353 | 0.10 [0.06 to 0.14] | 1.00 | 0.00 | 0.55 |
| yoloe:yoloe-26s-seg.pt:crop near15 placed / both | 1457 (168) | 1353 | 0.07 [0.04 to 0.10] | 1.00 | 0.00 | 0.53 |
| yoloe:yoloe-26s-seg.pt:crop near30 all / both | 1457 (168) | 1353 | 0.12 [0.08 to 0.17] | 1.00 | 0.00 | 0.56 |
| yoloe:yoloe-26s-seg.pt:crop near30 placed / both | 1457 (168) | 1353 | 0.08 [0.05 to 0.11] | 1.00 | 0.00 | 0.54 |
| yoloe:yoloe-26s-seg.pt:crop near8 all / both | 1457 (168) | 1353 | 0.06 [0.04 to 0.08] | 1.00 | 0.00 | 0.53 |
| yoloe:yoloe-26s-seg.pt:crop near8 placed / both | 1457 (168) | 1353 | 0.04 [0.03 to 0.06] | 1.00 | 0.00 | 0.52 |
| yoloe:yoloe-26s-seg.pt:crop nearany all / both | 1457 (168) | 1353 | 0.90 [0.86 to 0.94] | 0.49 | 1.00 | 0.36 |
| yoloe:yoloe-26s-seg.pt:crop nearany placed / both | 1457 (168) | 1353 | 0.82 [0.78 to 0.87] | 0.48 | 0.97 | 0.35 |
| yoloe:yoloe-26s-seg.pt:full near15 all / both | 1457 (168) | 1353 | 0.14 [0.10 to 0.19] | 1.00 | 0.00 | 0.57 |
| yoloe:yoloe-26s-seg.pt:full near15 placed / both | 1457 (168) | 1353 | 0.14 [0.10 to 0.19] | 1.00 | 0.00 | 0.57 |
| yoloe:yoloe-26s-seg.pt:full near30 all / both | 1457 (168) | 1353 | 0.17 [0.12 to 0.22] | 1.00 | 0.00 | 0.58 |
| yoloe:yoloe-26s-seg.pt:full near30 placed / both | 1457 (168) | 1353 | 0.16 [0.12 to 0.21] | 1.00 | 0.00 | 0.58 |
| yoloe:yoloe-26s-seg.pt:full near8 all / both | 1457 (168) | 1353 | 0.09 [0.06 to 0.13] | 1.00 | 0.00 | 0.55 |
| yoloe:yoloe-26s-seg.pt:full near8 placed / both | 1457 (168) | 1353 | 0.09 [0.06 to 0.13] | 1.00 | 0.00 | 0.55 |
| yoloe:yoloe-26s-seg.pt:full nearany all / both | 1457 (168) | 1353 | 0.96 [0.94 to 0.98] | 0.51 | 1.00 | 0.37 |
| yoloe:yoloe-26s-seg.pt:full nearany placed / both | 1457 (168) | 1353 | 0.18 [0.13 to 0.23] | 0.92 | 0.02 | 0.58 |

### M2 gate: recall on visible types (not wires, not empty) >= 0.60

| Model / condition | visible n_pos (flights) | recall at 0 [95% CI] | cut tuned on val | train recall / FPR at that cut | verdict |
|---|---|---|---|---|---|
| Qwen/Qwen3-VL-2B-Instruct / both | 999 (122) | 0.30 [0.24 to 0.36] | -0.12 | 0.31 / 0.12 | FAIL (recall 0.30 at cut 0) |
| Qwen/Qwen3-VL-8B-Instruct / both | 999 (122) | 0.10 [0.06 to 0.14] | -4.02 | 0.58 / 0.21 | FAIL (recall 0.10 at cut 0) |
| yolo_world:yolov8l-worldv2.pt:crop near15 all / both | 999 (122) | 0.07 [0.04 to 0.11] | 0.00 | 0.07 / 0.00 | FAIL (recall 0.07 at cut 0) |
| yolo_world:yolov8l-worldv2.pt:crop near15 placed / both | 999 (122) | 0.05 [0.02 to 0.08] | 0.00 | 0.04 / 0.00 | FAIL (recall 0.05 at cut 0) |
| yolo_world:yolov8l-worldv2.pt:crop near30 all / both | 999 (122) | 0.12 [0.08 to 0.16] | 0.00 | 0.12 / 0.00 | FAIL (recall 0.12 at cut 0) |
| yolo_world:yolov8l-worldv2.pt:crop near30 placed / both | 999 (122) | 0.08 [0.05 to 0.11] | 0.00 | 0.07 / 0.00 | FAIL (recall 0.08 at cut 0) |
| yolo_world:yolov8l-worldv2.pt:crop near8 all / both | 999 (122) | 0.03 [0.01 to 0.05] | 0.00 | 0.03 / 0.00 | FAIL (recall 0.03 at cut 0) |
| yolo_world:yolov8l-worldv2.pt:crop near8 placed / both | 999 (122) | 0.02 [0.01 to 0.03] | 0.00 | 0.02 / 0.00 | FAIL (recall 0.02 at cut 0) |
| yolo_world:yolov8l-worldv2.pt:crop nearany all / both | 999 (122) | 0.83 [0.77 to 0.89] | 0.67 | 0.02 / 0.10 | FAIL: recall 0.83 but FPR 1.00 at cut 0 (says yes too often) |
| yolo_world:yolov8l-worldv2.pt:crop nearany placed / both | 999 (122) | 0.70 [0.64 to 0.75] | 0.13 | 0.07 / 0.07 | FAIL: recall 0.70 but FPR 0.97 at cut 0 (says yes too often) |
| yoloe:yoloe-26l-seg.pt:crop near15 all / both | 999 (122) | 0.15 [0.10 to 0.21] | 0.00 | 0.15 / 0.00 | FAIL (recall 0.15 at cut 0) |
| yoloe:yoloe-26l-seg.pt:crop near15 placed / both | 999 (122) | 0.07 [0.04 to 0.11] | 0.00 | 0.07 / 0.00 | FAIL (recall 0.07 at cut 0) |
| yoloe:yoloe-26l-seg.pt:crop near30 all / both | 999 (122) | 0.19 [0.13 to 0.25] | 0.00 | 0.19 / 0.00 | FAIL (recall 0.19 at cut 0) |
| yoloe:yoloe-26l-seg.pt:crop near30 placed / both | 999 (122) | 0.10 [0.06 to 0.14] | 0.00 | 0.10 / 0.00 | FAIL (recall 0.10 at cut 0) |
| yoloe:yoloe-26l-seg.pt:crop near8 all / both | 999 (122) | 0.08 [0.05 to 0.12] | 0.00 | 0.09 / 0.00 | FAIL (recall 0.08 at cut 0) |
| yoloe:yoloe-26l-seg.pt:crop near8 placed / both | 999 (122) | 0.04 [0.02 to 0.07] | 0.00 | 0.04 / 0.00 | FAIL (recall 0.04 at cut 0) |
| yoloe:yoloe-26l-seg.pt:crop nearany all / both | 999 (122) | 0.87 [0.81 to 0.92] | 0.89 | 0.02 / 0.05 | FAIL: recall 0.87 but FPR 1.00 at cut 0 (says yes too often) |
| yoloe:yoloe-26l-seg.pt:crop nearany placed / both | 999 (122) | 0.83 [0.77 to 0.88] | 0.25 | 0.06 / 0.06 | FAIL: recall 0.83 but FPR 1.00 at cut 0 (says yes too often) |
| yoloe:yoloe-26s-seg.pt:crop near15 all / both | 999 (122) | 0.15 [0.09 to 0.21] | 0.00 | 0.15 / 0.00 | FAIL (recall 0.15 at cut 0) |
| yoloe:yoloe-26s-seg.pt:crop near15 placed / both | 999 (122) | 0.10 [0.06 to 0.14] | 0.00 | 0.09 / 0.00 | FAIL (recall 0.10 at cut 0) |
| yoloe:yoloe-26s-seg.pt:crop near30 all / both | 999 (122) | 0.18 [0.13 to 0.24] | 0.00 | 0.18 / 0.00 | FAIL (recall 0.18 at cut 0) |
| yoloe:yoloe-26s-seg.pt:crop near30 placed / both | 999 (122) | 0.12 [0.08 to 0.16] | 0.00 | 0.12 / 0.00 | FAIL (recall 0.12 at cut 0) |
| yoloe:yoloe-26s-seg.pt:crop near8 all / both | 999 (122) | 0.08 [0.05 to 0.12] | 0.00 | 0.09 / 0.00 | FAIL (recall 0.08 at cut 0) |
| yoloe:yoloe-26s-seg.pt:crop near8 placed / both | 999 (122) | 0.06 [0.04 to 0.09] | 0.00 | 0.06 / 0.00 | FAIL (recall 0.06 at cut 0) |
| yoloe:yoloe-26s-seg.pt:crop nearany all / both | 999 (122) | 0.86 [0.79 to 0.91] | 0.80 | 0.06 / 0.13 | FAIL: recall 0.86 but FPR 1.00 at cut 0 (says yes too often) |
| yoloe:yoloe-26s-seg.pt:crop nearany placed / both | 999 (122) | 0.77 [0.71 to 0.83] | 0.19 | 0.06 / 0.10 | FAIL: recall 0.77 but FPR 0.97 at cut 0 (says yes too often) |
| yoloe:yoloe-26s-seg.pt:full near15 all / both | 999 (122) | 0.21 [0.14 to 0.27] | 0.00 | 0.21 / 0.00 | FAIL (recall 0.21 at cut 0) |
| yoloe:yoloe-26s-seg.pt:full near15 placed / both | 999 (122) | 0.20 [0.14 to 0.27] | 0.00 | 0.20 / 0.00 | FAIL (recall 0.20 at cut 0) |
| yoloe:yoloe-26s-seg.pt:full near30 all / both | 999 (122) | 0.24 [0.18 to 0.31] | 0.00 | 0.25 / 0.00 | FAIL (recall 0.24 at cut 0) |
| yoloe:yoloe-26s-seg.pt:full near30 placed / both | 999 (122) | 0.24 [0.18 to 0.30] | 0.00 | 0.24 / 0.00 | FAIL (recall 0.24 at cut 0) |
| yoloe:yoloe-26s-seg.pt:full near8 all / both | 999 (122) | 0.14 [0.09 to 0.19] | 0.00 | 0.14 / 0.00 | FAIL (recall 0.14 at cut 0) |
| yoloe:yoloe-26s-seg.pt:full near8 placed / both | 999 (122) | 0.14 [0.08 to 0.19] | 0.00 | 0.14 / 0.00 | FAIL (recall 0.14 at cut 0) |
| yoloe:yoloe-26s-seg.pt:full nearany all / both | 999 (122) | 0.94 [0.92 to 0.97] | 0.64 | 0.04 / 0.09 | FAIL: recall 0.94 but FPR 1.00 at cut 0 (says yes too often) |
| yoloe:yoloe-26s-seg.pt:full nearany placed / both | 999 (122) | 0.26 [0.20 to 0.33] | 0.00 | 0.27 / 0.02 | FAIL (recall 0.26 at cut 0) |

### yoloe:yoloe-26s-seg.pt:full nearany all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 1.00 [1.00 to 1.00] | 102 | 1.00 | 0.48 |
| box_1m_black | 137 (19) | 0.99 [0.98 to 1.00] | 165 | 1.00 | 0.31 |
| box_1m_grey | 145 (19) | 0.97 [0.94 to 0.99] | 112 | 1.00 | 0.37 |
| building_block | 131 (17) | 0.76 [0.61 to 0.88] | 61 | 1.00 | 0.12 |
| glass_pane_alpha20 | 106 (11) | 1.00 [1.00 to 1.00] | 79 | 1.00 | 0.34 |
| none | 1 (1) | 1.00 [n/a] | 780 | 1.00 | 0.44 |
| pole_10cm_axis_z | 233 (26) | 1.00 [1.00 to 1.00] | 15 | 1.00 | 0.44 |
| wall_white_featureless | 137 (13) | 0.88 [0.79 to 0.96] | 23 | 1.00 | 0.09 |
| wire_1cm_axis_z | 187 (18) | 1.00 [1.00 to 1.00] | 4 | 1.00 | 0.46 |
| wire_3cm_axis_z | 270 (27) | 1.00 [1.00 to 1.00] | 12 | 1.00 | 0.51 |

### yoloe:yoloe-26s-seg.pt:full nearany all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.91 | 0 | n/a |
| 3-6 m | 326 (132) | 0.92 | 0 | n/a |
| 6-10 m | 438 (147) | 0.98 | 0 | n/a |
| 10-20 m | 466 (136) | 1.00 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 1.00 |

### Qwen/Qwen3-VL-2B-Instruct / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.81 [0.72 to 0.89] | 102 | 0.10 | 0.94 |
| box_1m_black | 137 (19) | 0.15 [0.06 to 0.27] | 165 | 0.10 | 0.61 |
| box_1m_grey | 145 (19) | 0.26 [0.15 to 0.39] | 112 | 0.14 | 0.67 |
| building_block | 131 (17) | 0.00 [0.00 to 0.00] | 61 | 0.05 | 0.02 |
| glass_pane_alpha20 | 106 (11) | 0.15 [0.09 to 0.23] | 79 | 0.09 | 0.69 |
| none | 1 (1) | 1.00 [n/a] | 780 | 0.02 | 0.99 |
| pole_10cm_axis_z | 233 (26) | 0.53 [0.40 to 0.65] | 15 | 0.20 | 0.83 |
| wall_white_featureless | 137 (13) | 0.08 [0.03 to 0.14] | 23 | 0.09 | 0.44 |
| wire_1cm_axis_z | 187 (18) | 0.57 [0.43 to 0.72] | 4 | 0.00 | 0.82 |
| wire_3cm_axis_z | 270 (27) | 0.49 [0.36 to 0.61] | 12 | 0.00 | 0.79 |

### Qwen/Qwen3-VL-2B-Instruct / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.31 | 0 | n/a |
| 3-6 m | 326 (132) | 0.29 | 0 | n/a |
| 6-10 m | 438 (147) | 0.41 | 0 | n/a |
| 10-20 m | 466 (136) | 0.41 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.06 |

### Qwen/Qwen3-VL-8B-Instruct / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.00 [0.00 to 0.00] | 102 | 0.00 | 0.86 |
| box_1m_black | 137 (19) | 0.00 [0.00 to 0.00] | 165 | 0.00 | 0.72 |
| box_1m_grey | 145 (19) | 0.00 [0.00 to 0.00] | 112 | 0.00 | 0.81 |
| building_block | 131 (17) | 0.00 [0.00 to 0.00] | 61 | 0.00 | 0.22 |
| glass_pane_alpha20 | 106 (11) | 0.02 [0.00 to 0.05] | 79 | 0.00 | 0.87 |
| none | 1 (1) | 0.00 [n/a] | 780 | 0.00 | 0.94 |
| pole_10cm_axis_z | 233 (26) | 0.40 [0.26 to 0.53] | 15 | 0.00 | 0.90 |
| wall_white_featureless | 137 (13) | 0.01 [0.00 to 0.02] | 23 | 0.00 | 0.77 |
| wire_1cm_axis_z | 187 (18) | 0.29 [0.16 to 0.44] | 4 | 0.00 | 0.90 |
| wire_3cm_axis_z | 270 (27) | 0.19 [0.10 to 0.30] | 12 | 0.00 | 0.87 |

### Qwen/Qwen3-VL-8B-Instruct / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.19 | 0 | n/a |
| 3-6 m | 326 (132) | 0.15 | 0 | n/a |
| 6-10 m | 438 (147) | 0.14 | 0 | n/a |
| 10-20 m | 466 (136) | 0.11 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.00 |

### yolo_world:yolov8l-worldv2.pt:crop near15 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.00 [0.00 to 0.00] | 102 | 0.00 | 0.50 |
| box_1m_black | 137 (19) | 0.03 [0.00 to 0.06] | 165 | 0.00 | 0.51 |
| box_1m_grey | 145 (19) | 0.03 [0.01 to 0.06] | 112 | 0.00 | 0.52 |
| building_block | 131 (17) | 0.07 [0.00 to 0.16] | 61 | 0.00 | 0.53 |
| glass_pane_alpha20 | 106 (11) | 0.00 [0.00 to 0.00] | 79 | 0.00 | 0.50 |
| none | 1 (1) | 0.00 [n/a] | 780 | 0.00 | 0.50 |
| pole_10cm_axis_z | 233 (26) | 0.00 [0.00 to 0.00] | 15 | 0.00 | 0.50 |
| wall_white_featureless | 137 (13) | 0.38 [0.25 to 0.53] | 23 | 0.00 | 0.69 |
| wire_1cm_axis_z | 187 (18) | 0.00 [0.00 to 0.00] | 4 | 0.00 | 0.50 |
| wire_3cm_axis_z | 270 (27) | 0.00 [0.00 to 0.00] | 12 | 0.00 | 0.50 |

### yolo_world:yolov8l-worldv2.pt:crop near15 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.05 | 0 | n/a |
| 3-6 m | 326 (132) | 0.02 | 0 | n/a |
| 6-10 m | 438 (147) | 0.05 | 0 | n/a |
| 10-20 m | 466 (136) | 0.07 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.00 |

### yolo_world:yolov8l-worldv2.pt:crop near15 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.00 [0.00 to 0.00] | 102 | 0.00 | 0.50 |
| box_1m_black | 137 (19) | 0.01 [0.00 to 0.04] | 165 | 0.00 | 0.51 |
| box_1m_grey | 145 (19) | 0.01 [0.00 to 0.03] | 112 | 0.00 | 0.51 |
| building_block | 131 (17) | 0.06 [0.00 to 0.14] | 61 | 0.00 | 0.53 |
| glass_pane_alpha20 | 106 (11) | 0.00 [0.00 to 0.00] | 79 | 0.00 | 0.50 |
| none | 1 (1) | 0.00 [n/a] | 780 | 0.00 | 0.50 |
| pole_10cm_axis_z | 233 (26) | 0.00 [0.00 to 0.00] | 15 | 0.00 | 0.50 |
| wall_white_featureless | 137 (13) | 0.25 [0.10 to 0.42] | 23 | 0.00 | 0.62 |
| wire_1cm_axis_z | 187 (18) | 0.00 [0.00 to 0.00] | 4 | 0.00 | 0.50 |
| wire_3cm_axis_z | 270 (27) | 0.00 [0.00 to 0.00] | 12 | 0.00 | 0.50 |

### yolo_world:yolov8l-worldv2.pt:crop near15 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.03 | 0 | n/a |
| 3-6 m | 326 (132) | 0.01 | 0 | n/a |
| 6-10 m | 438 (147) | 0.03 | 0 | n/a |
| 10-20 m | 466 (136) | 0.06 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.00 |

### yolo_world:yolov8l-worldv2.pt:crop near30 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.00 [0.00 to 0.00] | 102 | 0.00 | 0.50 |
| box_1m_black | 137 (19) | 0.15 [0.10 to 0.20] | 165 | 0.00 | 0.58 |
| box_1m_grey | 145 (19) | 0.13 [0.08 to 0.17] | 112 | 0.00 | 0.57 |
| building_block | 131 (17) | 0.07 [0.00 to 0.16] | 61 | 0.00 | 0.53 |
| glass_pane_alpha20 | 106 (11) | 0.00 [0.00 to 0.00] | 79 | 0.00 | 0.50 |
| none | 1 (1) | 0.00 [n/a] | 780 | 0.00 | 0.50 |
| pole_10cm_axis_z | 233 (26) | 0.01 [0.00 to 0.03] | 15 | 0.00 | 0.51 |
| wall_white_featureless | 137 (13) | 0.49 [0.35 to 0.63] | 23 | 0.00 | 0.74 |
| wire_1cm_axis_z | 187 (18) | 0.00 [0.00 to 0.00] | 4 | 0.00 | 0.50 |
| wire_3cm_axis_z | 270 (27) | 0.00 [0.00 to 0.00] | 12 | 0.00 | 0.50 |

### yolo_world:yolov8l-worldv2.pt:crop near30 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.11 | 0 | n/a |
| 3-6 m | 326 (132) | 0.10 | 0 | n/a |
| 6-10 m | 438 (147) | 0.05 | 0 | n/a |
| 10-20 m | 466 (136) | 0.08 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.00 |

### yolo_world:yolov8l-worldv2.pt:crop near30 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.00 [0.00 to 0.00] | 102 | 0.00 | 0.50 |
| box_1m_black | 137 (19) | 0.12 [0.08 to 0.16] | 165 | 0.00 | 0.56 |
| box_1m_grey | 145 (19) | 0.08 [0.03 to 0.11] | 112 | 0.00 | 0.54 |
| building_block | 131 (17) | 0.06 [0.00 to 0.14] | 61 | 0.00 | 0.53 |
| glass_pane_alpha20 | 106 (11) | 0.00 [0.00 to 0.00] | 79 | 0.00 | 0.50 |
| none | 1 (1) | 0.00 [n/a] | 780 | 0.00 | 0.50 |
| pole_10cm_axis_z | 233 (26) | 0.00 [0.00 to 0.02] | 15 | 0.00 | 0.50 |
| wall_white_featureless | 137 (13) | 0.28 [0.12 to 0.45] | 23 | 0.00 | 0.64 |
| wire_1cm_axis_z | 187 (18) | 0.00 [0.00 to 0.00] | 4 | 0.00 | 0.50 |
| wire_3cm_axis_z | 270 (27) | 0.00 [0.00 to 0.00] | 12 | 0.00 | 0.50 |

### yolo_world:yolov8l-worldv2.pt:crop near30 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.05 | 0 | n/a |
| 3-6 m | 326 (132) | 0.06 | 0 | n/a |
| 6-10 m | 438 (147) | 0.03 | 0 | n/a |
| 10-20 m | 466 (136) | 0.06 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.00 |

### yolo_world:yolov8l-worldv2.pt:crop near8 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.00 [0.00 to 0.00] | 102 | 0.00 | 0.50 |
| box_1m_black | 137 (19) | 0.01 [0.00 to 0.02] | 165 | 0.00 | 0.50 |
| box_1m_grey | 145 (19) | 0.01 [0.00 to 0.02] | 112 | 0.00 | 0.50 |
| building_block | 131 (17) | 0.05 [0.00 to 0.12] | 61 | 0.00 | 0.53 |
| glass_pane_alpha20 | 106 (11) | 0.00 [0.00 to 0.00] | 79 | 0.00 | 0.50 |
| none | 1 (1) | 0.00 [n/a] | 780 | 0.00 | 0.50 |
| pole_10cm_axis_z | 233 (26) | 0.00 [0.00 to 0.00] | 15 | 0.00 | 0.50 |
| wall_white_featureless | 137 (13) | 0.13 [0.06 to 0.23] | 23 | 0.00 | 0.57 |
| wire_1cm_axis_z | 187 (18) | 0.00 [0.00 to 0.00] | 4 | 0.00 | 0.50 |
| wire_3cm_axis_z | 270 (27) | 0.00 [0.00 to 0.00] | 12 | 0.00 | 0.50 |

### yolo_world:yolov8l-worldv2.pt:crop near8 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.02 | 0 | n/a |
| 3-6 m | 326 (132) | 0.02 | 0 | n/a |
| 6-10 m | 438 (147) | 0.03 | 0 | n/a |
| 10-20 m | 466 (136) | 0.01 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.00 |

### yolo_world:yolov8l-worldv2.pt:crop near8 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.00 [0.00 to 0.00] | 102 | 0.00 | 0.50 |
| box_1m_black | 137 (19) | 0.00 [0.00 to 0.00] | 165 | 0.00 | 0.50 |
| box_1m_grey | 145 (19) | 0.01 [0.00 to 0.02] | 112 | 0.00 | 0.50 |
| building_block | 131 (17) | 0.05 [0.00 to 0.11] | 61 | 0.00 | 0.52 |
| glass_pane_alpha20 | 106 (11) | 0.00 [0.00 to 0.00] | 79 | 0.00 | 0.50 |
| none | 1 (1) | 0.00 [n/a] | 780 | 0.00 | 0.50 |
| pole_10cm_axis_z | 233 (26) | 0.00 [0.00 to 0.00] | 15 | 0.00 | 0.50 |
| wall_white_featureless | 137 (13) | 0.08 [0.02 to 0.16] | 23 | 0.00 | 0.54 |
| wire_1cm_axis_z | 187 (18) | 0.00 [0.00 to 0.00] | 4 | 0.00 | 0.50 |
| wire_3cm_axis_z | 270 (27) | 0.00 [0.00 to 0.00] | 12 | 0.00 | 0.50 |

### yolo_world:yolov8l-worldv2.pt:crop near8 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.01 | 0 | n/a |
| 3-6 m | 326 (132) | 0.01 | 0 | n/a |
| 6-10 m | 438 (147) | 0.02 | 0 | n/a |
| 10-20 m | 466 (136) | 0.01 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.00 |

### yolo_world:yolov8l-worldv2.pt:crop nearany all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 1.00 [1.00 to 1.00] | 102 | 1.00 | 0.54 |
| box_1m_black | 137 (19) | 0.96 [0.91 to 0.99] | 165 | 1.00 | 0.25 |
| box_1m_grey | 145 (19) | 0.96 [0.93 to 0.99] | 112 | 1.00 | 0.31 |
| building_block | 131 (17) | 0.07 [0.00 to 0.16] | 61 | 1.00 | 0.00 |
| glass_pane_alpha20 | 106 (11) | 1.00 [1.00 to 1.00] | 79 | 1.00 | 0.09 |
| none | 1 (1) | 1.00 [n/a] | 780 | 1.00 | 0.76 |
| pole_10cm_axis_z | 233 (26) | 1.00 [1.00 to 1.00] | 15 | 1.00 | 0.31 |
| wall_white_featureless | 137 (13) | 0.74 [0.59 to 0.89] | 23 | 1.00 | 0.03 |
| wire_1cm_axis_z | 187 (18) | 1.00 [1.00 to 1.00] | 4 | 1.00 | 0.37 |
| wire_3cm_axis_z | 270 (27) | 1.00 [1.00 to 1.00] | 12 | 1.00 | 0.30 |

### yolo_world:yolov8l-worldv2.pt:crop nearany all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.70 | 0 | n/a |
| 3-6 m | 326 (132) | 0.85 | 0 | n/a |
| 6-10 m | 438 (147) | 0.91 | 0 | n/a |
| 10-20 m | 466 (136) | 0.97 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 1.00 |

### yolo_world:yolov8l-worldv2.pt:crop nearany placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.97 [0.94 to 1.00] | 102 | 0.98 | 0.54 |
| box_1m_black | 137 (19) | 0.85 [0.76 to 0.94] | 165 | 0.96 | 0.39 |
| box_1m_grey | 145 (19) | 0.81 [0.73 to 0.89] | 112 | 0.95 | 0.36 |
| building_block | 131 (17) | 0.06 [0.00 to 0.14] | 61 | 1.00 | 0.03 |
| glass_pane_alpha20 | 106 (11) | 0.67 [0.54 to 0.82] | 79 | 0.96 | 0.26 |
| none | 1 (1) | 1.00 [n/a] | 780 | 0.97 | 0.41 |
| pole_10cm_axis_z | 233 (26) | 0.80 [0.72 to 0.87] | 15 | 1.00 | 0.25 |
| wall_white_featureless | 137 (13) | 0.64 [0.51 to 0.77] | 23 | 1.00 | 0.37 |
| wire_1cm_axis_z | 187 (18) | 0.90 [0.82 to 0.98] | 4 | 1.00 | 0.32 |
| wire_3cm_axis_z | 270 (27) | 0.85 [0.78 to 0.91] | 12 | 1.00 | 0.26 |

### yolo_world:yolov8l-worldv2.pt:crop nearany placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.57 | 0 | n/a |
| 3-6 m | 326 (132) | 0.69 | 0 | n/a |
| 6-10 m | 438 (147) | 0.79 | 0 | n/a |
| 10-20 m | 466 (136) | 0.85 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.97 |

### yoloe:yoloe-26l-seg.pt:crop near15 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.00 [0.00 to 0.00] | 102 | 0.00 | 0.50 |
| box_1m_black | 137 (19) | 0.07 [0.03 to 0.11] | 165 | 0.00 | 0.54 |
| box_1m_grey | 145 (19) | 0.06 [0.03 to 0.08] | 112 | 0.00 | 0.53 |
| building_block | 131 (17) | 0.24 [0.08 to 0.45] | 61 | 0.00 | 0.62 |
| glass_pane_alpha20 | 106 (11) | 0.00 [0.00 to 0.00] | 79 | 0.00 | 0.50 |
| none | 1 (1) | 0.00 [n/a] | 780 | 0.00 | 0.50 |
| pole_10cm_axis_z | 233 (26) | 0.00 [0.00 to 0.00] | 15 | 0.00 | 0.50 |
| wall_white_featureless | 137 (13) | 0.72 [0.61 to 0.83] | 23 | 0.00 | 0.86 |
| wire_1cm_axis_z | 187 (18) | 0.00 [0.00 to 0.00] | 4 | 0.00 | 0.50 |
| wire_3cm_axis_z | 270 (27) | 0.00 [0.00 to 0.00] | 12 | 0.00 | 0.50 |

### yoloe:yoloe-26l-seg.pt:crop near15 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.16 | 0 | n/a |
| 3-6 m | 326 (132) | 0.06 | 0 | n/a |
| 6-10 m | 438 (147) | 0.10 | 0 | n/a |
| 10-20 m | 466 (136) | 0.10 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.00 |

### yoloe:yoloe-26l-seg.pt:crop near15 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.00 [0.00 to 0.00] | 102 | 0.00 | 0.50 |
| box_1m_black | 137 (19) | 0.03 [0.00 to 0.06] | 165 | 0.00 | 0.51 |
| box_1m_grey | 145 (19) | 0.01 [0.00 to 0.02] | 112 | 0.00 | 0.50 |
| building_block | 131 (17) | 0.24 [0.08 to 0.45] | 61 | 0.00 | 0.62 |
| glass_pane_alpha20 | 106 (11) | 0.00 [0.00 to 0.00] | 79 | 0.00 | 0.50 |
| none | 1 (1) | 0.00 [n/a] | 780 | 0.00 | 0.50 |
| pole_10cm_axis_z | 233 (26) | 0.00 [0.00 to 0.00] | 15 | 0.00 | 0.50 |
| wall_white_featureless | 137 (13) | 0.24 [0.12 to 0.37] | 23 | 0.00 | 0.62 |
| wire_1cm_axis_z | 187 (18) | 0.00 [0.00 to 0.00] | 4 | 0.00 | 0.50 |
| wire_3cm_axis_z | 270 (27) | 0.00 [0.00 to 0.00] | 12 | 0.00 | 0.50 |

### yoloe:yoloe-26l-seg.pt:crop near15 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.07 | 0 | n/a |
| 3-6 m | 326 (132) | 0.02 | 0 | n/a |
| 6-10 m | 438 (147) | 0.05 | 0 | n/a |
| 10-20 m | 466 (136) | 0.06 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.00 |

### yoloe:yoloe-26l-seg.pt:crop near30 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.00 [0.00 to 0.00] | 102 | 0.00 | 0.50 |
| box_1m_black | 137 (19) | 0.18 [0.12 to 0.23] | 165 | 0.00 | 0.59 |
| box_1m_grey | 145 (19) | 0.17 [0.10 to 0.22] | 112 | 0.00 | 0.58 |
| building_block | 131 (17) | 0.24 [0.08 to 0.45] | 61 | 0.00 | 0.62 |
| glass_pane_alpha20 | 106 (11) | 0.00 [0.00 to 0.00] | 79 | 0.00 | 0.50 |
| none | 1 (1) | 0.00 [n/a] | 780 | 0.00 | 0.50 |
| pole_10cm_axis_z | 233 (26) | 0.00 [0.00 to 0.02] | 15 | 0.00 | 0.50 |
| wall_white_featureless | 137 (13) | 0.75 [0.66 to 0.85] | 23 | 0.00 | 0.88 |
| wire_1cm_axis_z | 187 (18) | 0.00 [0.00 to 0.00] | 4 | 0.00 | 0.50 |
| wire_3cm_axis_z | 270 (27) | 0.00 [0.00 to 0.00] | 12 | 0.00 | 0.50 |

### yoloe:yoloe-26l-seg.pt:crop near30 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.21 | 0 | n/a |
| 3-6 m | 326 (132) | 0.13 | 0 | n/a |
| 6-10 m | 438 (147) | 0.10 | 0 | n/a |
| 10-20 m | 466 (136) | 0.11 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.00 |

### yoloe:yoloe-26l-seg.pt:crop near30 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.00 [0.00 to 0.00] | 102 | 0.00 | 0.50 |
| box_1m_black | 137 (19) | 0.10 [0.06 to 0.14] | 165 | 0.00 | 0.55 |
| box_1m_grey | 145 (19) | 0.09 [0.05 to 0.12] | 112 | 0.00 | 0.54 |
| building_block | 131 (17) | 0.24 [0.08 to 0.45] | 61 | 0.00 | 0.62 |
| glass_pane_alpha20 | 106 (11) | 0.00 [0.00 to 0.00] | 79 | 0.00 | 0.50 |
| none | 1 (1) | 0.00 [n/a] | 780 | 0.00 | 0.50 |
| pole_10cm_axis_z | 233 (26) | 0.00 [0.00 to 0.00] | 15 | 0.00 | 0.50 |
| wall_white_featureless | 137 (13) | 0.28 [0.17 to 0.41] | 23 | 0.00 | 0.64 |
| wire_1cm_axis_z | 187 (18) | 0.00 [0.00 to 0.00] | 4 | 0.00 | 0.50 |
| wire_3cm_axis_z | 270 (27) | 0.00 [0.00 to 0.00] | 12 | 0.00 | 0.50 |

### yoloe:yoloe-26l-seg.pt:crop near30 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.11 | 0 | n/a |
| 3-6 m | 326 (132) | 0.06 | 0 | n/a |
| 6-10 m | 438 (147) | 0.05 | 0 | n/a |
| 10-20 m | 466 (136) | 0.06 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.00 |

### yoloe:yoloe-26l-seg.pt:crop near8 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.00 [0.00 to 0.00] | 102 | 0.00 | 0.50 |
| box_1m_black | 137 (19) | 0.04 [0.01 to 0.06] | 165 | 0.00 | 0.52 |
| box_1m_grey | 145 (19) | 0.02 [0.00 to 0.04] | 112 | 0.00 | 0.51 |
| building_block | 131 (17) | 0.23 [0.08 to 0.42] | 61 | 0.00 | 0.61 |
| glass_pane_alpha20 | 106 (11) | 0.00 [0.00 to 0.00] | 79 | 0.00 | 0.50 |
| none | 1 (1) | 0.00 [n/a] | 780 | 0.00 | 0.50 |
| pole_10cm_axis_z | 233 (26) | 0.00 [0.00 to 0.00] | 15 | 0.00 | 0.50 |
| wall_white_featureless | 137 (13) | 0.32 [0.22 to 0.44] | 23 | 0.00 | 0.66 |
| wire_1cm_axis_z | 187 (18) | 0.00 [0.00 to 0.00] | 4 | 0.00 | 0.50 |
| wire_3cm_axis_z | 270 (27) | 0.00 [0.00 to 0.00] | 12 | 0.00 | 0.50 |

### yoloe:yoloe-26l-seg.pt:crop near8 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.12 | 0 | n/a |
| 3-6 m | 326 (132) | 0.06 | 0 | n/a |
| 6-10 m | 438 (147) | 0.06 | 0 | n/a |
| 10-20 m | 466 (136) | 0.01 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.00 |

### yoloe:yoloe-26l-seg.pt:crop near8 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.00 [0.00 to 0.00] | 102 | 0.00 | 0.50 |
| box_1m_black | 137 (19) | 0.01 [0.00 to 0.03] | 165 | 0.00 | 0.51 |
| box_1m_grey | 145 (19) | 0.00 [0.00 to 0.00] | 112 | 0.00 | 0.50 |
| building_block | 131 (17) | 0.23 [0.08 to 0.42] | 61 | 0.00 | 0.61 |
| glass_pane_alpha20 | 106 (11) | 0.00 [0.00 to 0.00] | 79 | 0.00 | 0.50 |
| none | 1 (1) | 0.00 [n/a] | 780 | 0.00 | 0.50 |
| pole_10cm_axis_z | 233 (26) | 0.00 [0.00 to 0.00] | 15 | 0.00 | 0.50 |
| wall_white_featureless | 137 (13) | 0.06 [0.01 to 0.12] | 23 | 0.00 | 0.53 |
| wire_1cm_axis_z | 187 (18) | 0.00 [0.00 to 0.00] | 4 | 0.00 | 0.50 |
| wire_3cm_axis_z | 270 (27) | 0.00 [0.00 to 0.00] | 12 | 0.00 | 0.50 |

### yoloe:yoloe-26l-seg.pt:crop near8 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.06 | 0 | n/a |
| 3-6 m | 326 (132) | 0.02 | 0 | n/a |
| 6-10 m | 438 (147) | 0.03 | 0 | n/a |
| 10-20 m | 466 (136) | 0.01 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.00 |

### yoloe:yoloe-26l-seg.pt:crop nearany all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 1.00 [1.00 to 1.00] | 102 | 1.00 | 0.63 |
| box_1m_black | 137 (19) | 0.97 [0.93 to 1.00] | 165 | 1.00 | 0.36 |
| box_1m_grey | 145 (19) | 0.98 [0.96 to 1.00] | 112 | 1.00 | 0.38 |
| building_block | 131 (17) | 0.24 [0.08 to 0.45] | 61 | 1.00 | 0.00 |
| glass_pane_alpha20 | 106 (11) | 1.00 [1.00 to 1.00] | 79 | 1.00 | 0.26 |
| none | 1 (1) | 1.00 [n/a] | 780 | 1.00 | 0.18 |
| pole_10cm_axis_z | 233 (26) | 1.00 [0.99 to 1.00] | 15 | 1.00 | 0.42 |
| wall_white_featureless | 137 (13) | 0.82 [0.72 to 0.92] | 23 | 1.00 | 0.01 |
| wire_1cm_axis_z | 187 (18) | 1.00 [1.00 to 1.00] | 4 | 1.00 | 0.46 |
| wire_3cm_axis_z | 270 (27) | 1.00 [1.00 to 1.00] | 12 | 1.00 | 0.44 |

### yoloe:yoloe-26l-seg.pt:crop nearany all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.78 | 0 | n/a |
| 3-6 m | 326 (132) | 0.87 | 0 | n/a |
| 6-10 m | 438 (147) | 0.94 | 0 | n/a |
| 10-20 m | 466 (136) | 0.97 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 1.00 |

### yoloe:yoloe-26l-seg.pt:crop nearany placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.99 [0.97 to 1.00] | 102 | 1.00 | 0.43 |
| box_1m_black | 137 (19) | 0.87 [0.78 to 0.95] | 165 | 1.00 | 0.27 |
| box_1m_grey | 145 (19) | 0.94 [0.89 to 0.98] | 112 | 1.00 | 0.38 |
| building_block | 131 (17) | 0.24 [0.08 to 0.45] | 61 | 1.00 | 0.16 |
| glass_pane_alpha20 | 106 (11) | 1.00 [1.00 to 1.00] | 79 | 1.00 | 0.30 |
| none | 1 (1) | 1.00 [n/a] | 780 | 1.00 | 0.11 |
| pole_10cm_axis_z | 233 (26) | 0.99 [0.98 to 1.00] | 15 | 1.00 | 0.46 |
| wall_white_featureless | 137 (13) | 0.68 [0.50 to 0.85] | 23 | 1.00 | 0.36 |
| wire_1cm_axis_z | 187 (18) | 0.99 [0.98 to 1.00] | 4 | 1.00 | 0.52 |
| wire_3cm_axis_z | 270 (27) | 1.00 [1.00 to 1.00] | 12 | 1.00 | 0.45 |

### yoloe:yoloe-26l-seg.pt:crop nearany placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.72 | 0 | n/a |
| 3-6 m | 326 (132) | 0.84 | 0 | n/a |
| 6-10 m | 438 (147) | 0.91 | 0 | n/a |
| 10-20 m | 466 (136) | 0.96 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 1.00 |

### yoloe:yoloe-26s-seg.pt:crop near15 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.00 [0.00 to 0.00] | 102 | 0.00 | 0.50 |
| box_1m_black | 137 (19) | 0.08 [0.04 to 0.12] | 165 | 0.00 | 0.54 |
| box_1m_grey | 145 (19) | 0.06 [0.03 to 0.08] | 112 | 0.00 | 0.53 |
| building_block | 131 (17) | 0.14 [0.06 to 0.23] | 61 | 0.00 | 0.57 |
| glass_pane_alpha20 | 106 (11) | 0.00 [0.00 to 0.00] | 79 | 0.00 | 0.50 |
| none | 1 (1) | 0.00 [n/a] | 780 | 0.00 | 0.50 |
| pole_10cm_axis_z | 233 (26) | 0.00 [0.00 to 0.00] | 15 | 0.00 | 0.50 |
| wall_white_featureless | 137 (13) | 0.80 [0.69 to 0.89] | 23 | 0.00 | 0.90 |
| wire_1cm_axis_z | 187 (18) | 0.00 [0.00 to 0.00] | 4 | 0.00 | 0.50 |
| wire_3cm_axis_z | 270 (27) | 0.00 [0.00 to 0.00] | 12 | 0.00 | 0.50 |

### yoloe:yoloe-26s-seg.pt:crop near15 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.18 | 0 | n/a |
| 3-6 m | 326 (132) | 0.08 | 0 | n/a |
| 6-10 m | 438 (147) | 0.09 | 0 | n/a |
| 10-20 m | 466 (136) | 0.09 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.00 |

### yoloe:yoloe-26s-seg.pt:crop near15 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.00 [0.00 to 0.00] | 102 | 0.00 | 0.50 |
| box_1m_black | 137 (19) | 0.07 [0.03 to 0.12] | 165 | 0.00 | 0.54 |
| box_1m_grey | 145 (19) | 0.03 [0.01 to 0.05] | 112 | 0.00 | 0.51 |
| building_block | 131 (17) | 0.14 [0.06 to 0.23] | 61 | 0.00 | 0.57 |
| glass_pane_alpha20 | 106 (11) | 0.00 [0.00 to 0.00] | 79 | 0.00 | 0.50 |
| none | 1 (1) | 0.00 [n/a] | 780 | 0.00 | 0.50 |
| pole_10cm_axis_z | 233 (26) | 0.00 [0.00 to 0.00] | 15 | 0.00 | 0.50 |
| wall_white_featureless | 137 (13) | 0.47 [0.35 to 0.60] | 23 | 0.00 | 0.74 |
| wire_1cm_axis_z | 187 (18) | 0.00 [0.00 to 0.00] | 4 | 0.00 | 0.50 |
| wire_3cm_axis_z | 270 (27) | 0.00 [0.00 to 0.00] | 12 | 0.00 | 0.50 |

### yoloe:yoloe-26s-seg.pt:crop near15 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.15 | 0 | n/a |
| 3-6 m | 326 (132) | 0.06 | 0 | n/a |
| 6-10 m | 438 (147) | 0.05 | 0 | n/a |
| 10-20 m | 466 (136) | 0.05 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.00 |

### yoloe:yoloe-26s-seg.pt:crop near30 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.00 [0.00 to 0.00] | 102 | 0.00 | 0.50 |
| box_1m_black | 137 (19) | 0.18 [0.11 to 0.24] | 165 | 0.00 | 0.59 |
| box_1m_grey | 145 (19) | 0.15 [0.08 to 0.21] | 112 | 0.00 | 0.58 |
| building_block | 131 (17) | 0.14 [0.06 to 0.23] | 61 | 0.00 | 0.57 |
| glass_pane_alpha20 | 106 (11) | 0.00 [0.00 to 0.00] | 79 | 0.00 | 0.50 |
| none | 1 (1) | 0.00 [n/a] | 780 | 0.00 | 0.50 |
| pole_10cm_axis_z | 233 (26) | 0.00 [0.00 to 0.02] | 15 | 0.00 | 0.50 |
| wall_white_featureless | 137 (13) | 0.83 [0.73 to 0.92] | 23 | 0.00 | 0.92 |
| wire_1cm_axis_z | 187 (18) | 0.00 [0.00 to 0.00] | 4 | 0.00 | 0.50 |
| wire_3cm_axis_z | 270 (27) | 0.00 [0.00 to 0.00] | 12 | 0.00 | 0.50 |

### yoloe:yoloe-26s-seg.pt:crop near30 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.22 | 0 | n/a |
| 3-6 m | 326 (132) | 0.14 | 0 | n/a |
| 6-10 m | 438 (147) | 0.09 | 0 | n/a |
| 10-20 m | 466 (136) | 0.10 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.00 |

### yoloe:yoloe-26s-seg.pt:crop near30 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.00 [0.00 to 0.00] | 102 | 0.00 | 0.50 |
| box_1m_black | 137 (19) | 0.12 [0.07 to 0.16] | 165 | 0.00 | 0.56 |
| box_1m_grey | 145 (19) | 0.10 [0.04 to 0.15] | 112 | 0.00 | 0.55 |
| building_block | 131 (17) | 0.14 [0.06 to 0.23] | 61 | 0.00 | 0.57 |
| glass_pane_alpha20 | 106 (11) | 0.00 [0.00 to 0.00] | 79 | 0.00 | 0.50 |
| none | 1 (1) | 0.00 [n/a] | 780 | 0.00 | 0.50 |
| pole_10cm_axis_z | 233 (26) | 0.00 [0.00 to 0.00] | 15 | 0.00 | 0.50 |
| wall_white_featureless | 137 (13) | 0.50 [0.38 to 0.63] | 23 | 0.00 | 0.75 |
| wire_1cm_axis_z | 187 (18) | 0.00 [0.00 to 0.00] | 4 | 0.00 | 0.50 |
| wire_3cm_axis_z | 270 (27) | 0.00 [0.00 to 0.00] | 12 | 0.00 | 0.50 |

### yoloe:yoloe-26s-seg.pt:crop near30 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.17 | 0 | n/a |
| 3-6 m | 326 (132) | 0.10 | 0 | n/a |
| 6-10 m | 438 (147) | 0.05 | 0 | n/a |
| 10-20 m | 466 (136) | 0.05 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.00 |

### yoloe:yoloe-26s-seg.pt:crop near8 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.00 [0.00 to 0.00] | 102 | 0.00 | 0.50 |
| box_1m_black | 137 (19) | 0.04 [0.02 to 0.07] | 165 | 0.00 | 0.52 |
| box_1m_grey | 145 (19) | 0.03 [0.01 to 0.06] | 112 | 0.00 | 0.52 |
| building_block | 131 (17) | 0.14 [0.06 to 0.23] | 61 | 0.00 | 0.57 |
| glass_pane_alpha20 | 106 (11) | 0.00 [0.00 to 0.00] | 79 | 0.00 | 0.50 |
| none | 1 (1) | 0.00 [n/a] | 780 | 0.00 | 0.50 |
| pole_10cm_axis_z | 233 (26) | 0.00 [0.00 to 0.00] | 15 | 0.00 | 0.50 |
| wall_white_featureless | 137 (13) | 0.39 [0.27 to 0.50] | 23 | 0.00 | 0.70 |
| wire_1cm_axis_z | 187 (18) | 0.00 [0.00 to 0.00] | 4 | 0.00 | 0.50 |
| wire_3cm_axis_z | 270 (27) | 0.00 [0.00 to 0.00] | 12 | 0.00 | 0.50 |

### yoloe:yoloe-26s-seg.pt:crop near8 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.15 | 0 | n/a |
| 3-6 m | 326 (132) | 0.08 | 0 | n/a |
| 6-10 m | 438 (147) | 0.06 | 0 | n/a |
| 10-20 m | 466 (136) | 0.00 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.00 |

### yoloe:yoloe-26s-seg.pt:crop near8 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.00 [0.00 to 0.00] | 102 | 0.00 | 0.50 |
| box_1m_black | 137 (19) | 0.04 [0.02 to 0.07] | 165 | 0.00 | 0.52 |
| box_1m_grey | 145 (19) | 0.02 [0.00 to 0.04] | 112 | 0.00 | 0.51 |
| building_block | 131 (17) | 0.14 [0.06 to 0.23] | 61 | 0.00 | 0.57 |
| glass_pane_alpha20 | 106 (11) | 0.00 [0.00 to 0.00] | 79 | 0.00 | 0.50 |
| none | 1 (1) | 0.00 [n/a] | 780 | 0.00 | 0.50 |
| pole_10cm_axis_z | 233 (26) | 0.00 [0.00 to 0.00] | 15 | 0.00 | 0.50 |
| wall_white_featureless | 137 (13) | 0.27 [0.15 to 0.38] | 23 | 0.00 | 0.64 |
| wire_1cm_axis_z | 187 (18) | 0.00 [0.00 to 0.00] | 4 | 0.00 | 0.50 |
| wire_3cm_axis_z | 270 (27) | 0.00 [0.00 to 0.00] | 12 | 0.00 | 0.50 |

### yoloe:yoloe-26s-seg.pt:crop near8 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.13 | 0 | n/a |
| 3-6 m | 326 (132) | 0.06 | 0 | n/a |
| 6-10 m | 438 (147) | 0.03 | 0 | n/a |
| 10-20 m | 466 (136) | 0.00 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.00 |

### yoloe:yoloe-26s-seg.pt:crop nearany all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 1.00 [1.00 to 1.00] | 102 | 1.00 | 0.63 |
| box_1m_black | 137 (19) | 0.98 [0.94 to 1.00] | 165 | 1.00 | 0.43 |
| box_1m_grey | 145 (19) | 0.97 [0.93 to 1.00] | 112 | 1.00 | 0.47 |
| building_block | 131 (17) | 0.14 [0.06 to 0.23] | 61 | 1.00 | 0.00 |
| glass_pane_alpha20 | 106 (11) | 1.00 [1.00 to 1.00] | 79 | 1.00 | 0.22 |
| none | 1 (1) | 1.00 [n/a] | 780 | 1.00 | 0.01 |
| pole_10cm_axis_z | 233 (26) | 1.00 [0.99 to 1.00] | 15 | 1.00 | 0.35 |
| wall_white_featureless | 137 (13) | 0.84 [0.74 to 0.93] | 23 | 1.00 | 0.01 |
| wire_1cm_axis_z | 187 (18) | 1.00 [1.00 to 1.00] | 4 | 1.00 | 0.51 |
| wire_3cm_axis_z | 270 (27) | 1.00 [1.00 to 1.00] | 12 | 1.00 | 0.44 |

### yoloe:yoloe-26s-seg.pt:crop nearany all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.78 | 0 | n/a |
| 3-6 m | 326 (132) | 0.88 | 0 | n/a |
| 6-10 m | 438 (147) | 0.93 | 0 | n/a |
| 10-20 m | 466 (136) | 0.95 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 1.00 |

### yoloe:yoloe-26s-seg.pt:crop nearany placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 1.00 [1.00 to 1.00] | 102 | 1.00 | 0.54 |
| box_1m_black | 137 (19) | 0.85 [0.76 to 0.94] | 165 | 0.99 | 0.39 |
| box_1m_grey | 145 (19) | 0.86 [0.79 to 0.93] | 112 | 0.97 | 0.41 |
| building_block | 131 (17) | 0.14 [0.06 to 0.23] | 61 | 0.98 | 0.05 |
| glass_pane_alpha20 | 106 (11) | 0.87 [0.70 to 0.97] | 79 | 0.96 | 0.37 |
| none | 1 (1) | 1.00 [n/a] | 780 | 0.96 | 0.24 |
| pole_10cm_axis_z | 233 (26) | 0.88 [0.83 to 0.93] | 15 | 1.00 | 0.30 |
| wall_white_featureless | 137 (13) | 0.75 [0.63 to 0.88] | 23 | 1.00 | 0.53 |
| wire_1cm_axis_z | 187 (18) | 0.91 [0.83 to 0.98] | 4 | 1.00 | 0.34 |
| wire_3cm_axis_z | 270 (27) | 0.95 [0.91 to 0.98] | 12 | 1.00 | 0.32 |

### yoloe:yoloe-26s-seg.pt:crop nearany placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.68 | 0 | n/a |
| 3-6 m | 326 (132) | 0.77 | 0 | n/a |
| 6-10 m | 438 (147) | 0.86 | 0 | n/a |
| 10-20 m | 466 (136) | 0.90 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.97 |

### yoloe:yoloe-26s-seg.pt:full near15 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.00 [0.00 to 0.00] | 102 | 0.00 | 0.50 |
| box_1m_black | 137 (19) | 0.08 [0.04 to 0.12] | 165 | 0.00 | 0.54 |
| box_1m_grey | 145 (19) | 0.04 [0.02 to 0.06] | 112 | 0.00 | 0.52 |
| building_block | 131 (17) | 0.76 [0.61 to 0.88] | 61 | 0.00 | 0.88 |
| glass_pane_alpha20 | 106 (11) | 0.00 [0.00 to 0.00] | 79 | 0.00 | 0.50 |
| none | 1 (1) | 0.00 [n/a] | 780 | 0.00 | 0.50 |
| pole_10cm_axis_z | 233 (26) | 0.00 [0.00 to 0.00] | 15 | 0.00 | 0.50 |
| wall_white_featureless | 137 (13) | 0.65 [0.56 to 0.75] | 23 | 0.00 | 0.82 |
| wire_1cm_axis_z | 187 (18) | 0.00 [0.00 to 0.00] | 4 | 0.00 | 0.50 |
| wire_3cm_axis_z | 270 (27) | 0.00 [0.00 to 0.00] | 12 | 0.00 | 0.50 |

### yoloe:yoloe-26s-seg.pt:full near15 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.26 | 0 | n/a |
| 3-6 m | 326 (132) | 0.08 | 0 | n/a |
| 6-10 m | 438 (147) | 0.14 | 0 | n/a |
| 10-20 m | 466 (136) | 0.13 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.00 |

### yoloe:yoloe-26s-seg.pt:full near15 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.00 [0.00 to 0.00] | 102 | 0.00 | 0.50 |
| box_1m_black | 137 (19) | 0.07 [0.03 to 0.11] | 165 | 0.00 | 0.53 |
| box_1m_grey | 145 (19) | 0.04 [0.02 to 0.06] | 112 | 0.00 | 0.52 |
| building_block | 131 (17) | 0.76 [0.61 to 0.88] | 61 | 0.00 | 0.88 |
| glass_pane_alpha20 | 106 (11) | 0.00 [0.00 to 0.00] | 79 | 0.00 | 0.50 |
| none | 1 (1) | 0.00 [n/a] | 780 | 0.00 | 0.50 |
| pole_10cm_axis_z | 233 (26) | 0.00 [0.00 to 0.00] | 15 | 0.00 | 0.50 |
| wall_white_featureless | 137 (13) | 0.65 [0.56 to 0.75] | 23 | 0.00 | 0.82 |
| wire_1cm_axis_z | 187 (18) | 0.00 [0.00 to 0.00] | 4 | 0.00 | 0.50 |
| wire_3cm_axis_z | 270 (27) | 0.00 [0.00 to 0.00] | 12 | 0.00 | 0.50 |

### yoloe:yoloe-26s-seg.pt:full near15 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.25 | 0 | n/a |
| 3-6 m | 326 (132) | 0.08 | 0 | n/a |
| 6-10 m | 438 (147) | 0.14 | 0 | n/a |
| 10-20 m | 466 (136) | 0.13 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.00 |

### yoloe:yoloe-26s-seg.pt:full near30 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.00 [0.00 to 0.00] | 102 | 0.00 | 0.50 |
| box_1m_black | 137 (19) | 0.20 [0.13 to 0.26] | 165 | 0.00 | 0.60 |
| box_1m_grey | 145 (19) | 0.15 [0.09 to 0.20] | 112 | 0.00 | 0.58 |
| building_block | 131 (17) | 0.76 [0.61 to 0.88] | 61 | 0.00 | 0.88 |
| glass_pane_alpha20 | 106 (11) | 0.00 [0.00 to 0.00] | 79 | 0.00 | 0.50 |
| none | 1 (1) | 0.00 [n/a] | 780 | 0.00 | 0.50 |
| pole_10cm_axis_z | 233 (26) | 0.00 [0.00 to 0.00] | 15 | 0.00 | 0.50 |
| wall_white_featureless | 137 (13) | 0.69 [0.60 to 0.79] | 23 | 0.00 | 0.85 |
| wire_1cm_axis_z | 187 (18) | 0.00 [0.00 to 0.00] | 4 | 0.00 | 0.50 |
| wire_3cm_axis_z | 270 (27) | 0.00 [0.00 to 0.00] | 12 | 0.00 | 0.50 |

### yoloe:yoloe-26s-seg.pt:full near30 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.30 | 0 | n/a |
| 3-6 m | 326 (132) | 0.14 | 0 | n/a |
| 6-10 m | 438 (147) | 0.14 | 0 | n/a |
| 10-20 m | 466 (136) | 0.14 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.00 |

### yoloe:yoloe-26s-seg.pt:full near30 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.00 [0.00 to 0.00] | 102 | 0.00 | 0.50 |
| box_1m_black | 137 (19) | 0.18 [0.12 to 0.25] | 165 | 0.00 | 0.59 |
| box_1m_grey | 145 (19) | 0.14 [0.08 to 0.18] | 112 | 0.00 | 0.57 |
| building_block | 131 (17) | 0.76 [0.61 to 0.88] | 61 | 0.00 | 0.88 |
| glass_pane_alpha20 | 106 (11) | 0.00 [0.00 to 0.00] | 79 | 0.00 | 0.50 |
| none | 1 (1) | 0.00 [n/a] | 780 | 0.00 | 0.50 |
| pole_10cm_axis_z | 233 (26) | 0.00 [0.00 to 0.00] | 15 | 0.00 | 0.50 |
| wall_white_featureless | 137 (13) | 0.69 [0.59 to 0.78] | 23 | 0.00 | 0.84 |
| wire_1cm_axis_z | 187 (18) | 0.00 [0.00 to 0.00] | 4 | 0.00 | 0.50 |
| wire_3cm_axis_z | 270 (27) | 0.00 [0.00 to 0.00] | 12 | 0.00 | 0.50 |

### yoloe:yoloe-26s-seg.pt:full near30 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.30 | 0 | n/a |
| 3-6 m | 326 (132) | 0.13 | 0 | n/a |
| 6-10 m | 438 (147) | 0.14 | 0 | n/a |
| 10-20 m | 466 (136) | 0.14 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.00 |

### yoloe:yoloe-26s-seg.pt:full near8 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.00 [0.00 to 0.00] | 102 | 0.00 | 0.50 |
| box_1m_black | 137 (19) | 0.04 [0.02 to 0.07] | 165 | 0.00 | 0.52 |
| box_1m_grey | 145 (19) | 0.02 [0.00 to 0.04] | 112 | 0.00 | 0.51 |
| building_block | 131 (17) | 0.73 [0.59 to 0.85] | 61 | 0.00 | 0.87 |
| glass_pane_alpha20 | 106 (11) | 0.00 [0.00 to 0.00] | 79 | 0.00 | 0.50 |
| none | 1 (1) | 0.00 [n/a] | 780 | 0.00 | 0.50 |
| pole_10cm_axis_z | 233 (26) | 0.00 [0.00 to 0.00] | 15 | 0.00 | 0.50 |
| wall_white_featureless | 137 (13) | 0.24 [0.17 to 0.32] | 23 | 0.00 | 0.62 |
| wire_1cm_axis_z | 187 (18) | 0.00 [0.00 to 0.00] | 4 | 0.00 | 0.50 |
| wire_3cm_axis_z | 270 (27) | 0.00 [0.00 to 0.00] | 12 | 0.00 | 0.50 |

### yoloe:yoloe-26s-seg.pt:full near8 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.22 | 0 | n/a |
| 3-6 m | 326 (132) | 0.08 | 0 | n/a |
| 6-10 m | 438 (147) | 0.11 | 0 | n/a |
| 10-20 m | 466 (136) | 0.04 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.00 |

### yoloe:yoloe-26s-seg.pt:full near8 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.00 [0.00 to 0.00] | 102 | 0.00 | 0.50 |
| box_1m_black | 137 (19) | 0.03 [0.01 to 0.06] | 165 | 0.00 | 0.51 |
| box_1m_grey | 145 (19) | 0.02 [0.00 to 0.04] | 112 | 0.00 | 0.51 |
| building_block | 131 (17) | 0.73 [0.59 to 0.85] | 61 | 0.00 | 0.87 |
| glass_pane_alpha20 | 106 (11) | 0.00 [0.00 to 0.00] | 79 | 0.00 | 0.50 |
| none | 1 (1) | 0.00 [n/a] | 780 | 0.00 | 0.50 |
| pole_10cm_axis_z | 233 (26) | 0.00 [0.00 to 0.00] | 15 | 0.00 | 0.50 |
| wall_white_featureless | 137 (13) | 0.24 [0.17 to 0.32] | 23 | 0.00 | 0.62 |
| wire_1cm_axis_z | 187 (18) | 0.00 [0.00 to 0.00] | 4 | 0.00 | 0.50 |
| wire_3cm_axis_z | 270 (27) | 0.00 [0.00 to 0.00] | 12 | 0.00 | 0.50 |

### yoloe:yoloe-26s-seg.pt:full near8 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.21 | 0 | n/a |
| 3-6 m | 326 (132) | 0.08 | 0 | n/a |
| 6-10 m | 438 (147) | 0.11 | 0 | n/a |
| 10-20 m | 466 (136) | 0.04 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.00 |

### yoloe:yoloe-26s-seg.pt:full nearany placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 110 (17) | 0.02 [0.00 to 0.04] | 102 | 0.00 | 0.50 |
| box_1m_black | 137 (19) | 0.29 [0.21 to 0.38] | 165 | 0.02 | 0.64 |
| box_1m_grey | 145 (19) | 0.17 [0.10 to 0.22] | 112 | 0.04 | 0.58 |
| building_block | 131 (17) | 0.76 [0.61 to 0.88] | 61 | 0.05 | 0.88 |
| glass_pane_alpha20 | 106 (11) | 0.00 [0.00 to 0.00] | 79 | 0.00 | 0.49 |
| none | 1 (1) | 0.00 [n/a] | 780 | 0.02 | 0.49 |
| pole_10cm_axis_z | 233 (26) | 0.00 [0.00 to 0.00] | 15 | 0.00 | 0.49 |
| wall_white_featureless | 137 (13) | 0.69 [0.60 to 0.79] | 23 | 0.00 | 0.84 |
| wire_1cm_axis_z | 187 (18) | 0.00 [0.00 to 0.00] | 4 | 0.00 | 0.49 |
| wire_3cm_axis_z | 270 (27) | 0.00 [0.00 to 0.00] | 12 | 0.00 | 0.49 |

### yoloe:yoloe-26s-seg.pt:full nearany placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 227 (115) | 0.30 | 0 | n/a |
| 3-6 m | 326 (132) | 0.18 | 0 | n/a |
| 6-10 m | 438 (147) | 0.15 | 0 | n/a |
| 10-20 m | 466 (136) | 0.14 | 0 | n/a |
| >20 m | 0 (0) | n/a | 1353 | 0.02 |

### Ground-truth check: metadata vs segmentation, 'obstacle in window and closer than 15 m'

| Obstacle | both | metadata only | segmentation only | neither | no metadata |
|---|---|---|---|---|---|
| ball_20cm_red | 103 | 2 | 7 | 211 | 0 |
| box_1m_black | 130 | 2 | 7 | 216 | 0 |
| box_1m_grey | 137 | 0 | 8 | 210 | 0 |
| building_block | 102 | 78 | 29 | 8 | 0 |
| glass_pane_alpha20 | 0 | 106 | 0 | 121 | 0 |
| pole_10cm_axis_z | 226 | 2 | 7 | 74 | 0 |
| wall_white_featureless | 134 | 0 | 3 | 81 | 0 |
| wire_1cm_axis_z | 184 | 0 | 3 | 43 | 0 |
| wire_3cm_axis_z | 266 | 2 | 4 | 85 | 0 |

Glass uses the metadata label (its segmentation is see-through). A large 'metadata only' count on another type means its segmentation is see-through too, or its half-width in `HALF_WIDTH_M` is wrong.

### On the fast stack's misses (L1 at d_safe 8 m): the frames a good gate would ask about

| Model / condition | missed frames (flights) | recall at 0 [95% CI] | FPR at 0 | AUROC | recall / FPR at the val-tuned cut |
|---|---|---|---|---|---|
| Qwen/Qwen3-VL-2B-Instruct / both | 584 (114) | 0.42 [0.35 to 0.49] | 0.06 | 0.75 | 0.44 / 0.07 |
| Qwen/Qwen3-VL-8B-Instruct / both | 584 (114) | 0.22 [0.16 to 0.28] | 0.00 | 0.89 | 0.79 / 0.14 |
| yolo_world:yolov8l-worldv2.pt:crop near15 all / both | 584 (114) | 0.01 [0.00 to 0.02] | 0.00 | 0.50 | 0.01 / 0.00 |
| yolo_world:yolov8l-worldv2.pt:crop near15 placed / both | 584 (114) | 0.01 [0.00 to 0.01] | 0.00 | 0.50 | 0.01 / 0.00 |
| yolo_world:yolov8l-worldv2.pt:crop near30 all / both | 584 (114) | 0.06 [0.04 to 0.09] | 0.00 | 0.53 | 0.06 / 0.00 |
| yolo_world:yolov8l-worldv2.pt:crop near30 placed / both | 584 (114) | 0.05 [0.03 to 0.07] | 0.00 | 0.52 | 0.05 / 0.00 |
| yolo_world:yolov8l-worldv2.pt:crop near8 all / both | 584 (114) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| yolo_world:yolov8l-worldv2.pt:crop near8 placed / both | 584 (114) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| yolo_world:yolov8l-worldv2.pt:crop nearany all / both | 584 (114) | 0.99 [0.99 to 1.00] | 1.00 | 0.22 | 0.01 / 0.07 |
| yolo_world:yolov8l-worldv2.pt:crop nearany placed / both | 584 (114) | 0.81 [0.76 to 0.85] | 0.97 | 0.30 | 0.05 / 0.06 |
| yoloe:yoloe-26l-seg.pt:crop near15 all / both | 584 (114) | 0.01 [0.01 to 0.02] | 0.00 | 0.51 | 0.01 / 0.00 |
| yoloe:yoloe-26l-seg.pt:crop near15 placed / both | 584 (114) | 0.00 [0.00 to 0.01] | 0.00 | 0.50 | 0.00 / 0.00 |
| yoloe:yoloe-26l-seg.pt:crop near30 all / both | 584 (114) | 0.07 [0.04 to 0.10] | 0.00 | 0.53 | 0.07 / 0.00 |
| yoloe:yoloe-26l-seg.pt:crop near30 placed / both | 584 (114) | 0.04 [0.02 to 0.06] | 0.00 | 0.52 | 0.04 / 0.00 |
| yoloe:yoloe-26l-seg.pt:crop near8 all / both | 584 (114) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| yoloe:yoloe-26l-seg.pt:crop near8 placed / both | 584 (114) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| yoloe:yoloe-26l-seg.pt:crop nearany all / both | 584 (114) | 1.00 [0.99 to 1.00] | 1.00 | 0.35 | 0.03 / 0.05 |
| yoloe:yoloe-26l-seg.pt:crop nearany placed / both | 584 (114) | 0.97 [0.94 to 0.99] | 1.00 | 0.44 | 0.06 / 0.06 |
| yoloe:yoloe-26s-seg.pt:crop near15 all / both | 584 (114) | 0.01 [0.00 to 0.02] | 0.00 | 0.51 | 0.01 / 0.00 |
| yoloe:yoloe-26s-seg.pt:crop near15 placed / both | 584 (114) | 0.01 [0.00 to 0.01] | 0.00 | 0.50 | 0.01 / 0.00 |
| yoloe:yoloe-26s-seg.pt:crop near30 all / both | 584 (114) | 0.06 [0.04 to 0.09] | 0.00 | 0.53 | 0.06 / 0.00 |
| yoloe:yoloe-26s-seg.pt:crop near30 placed / both | 584 (114) | 0.03 [0.02 to 0.05] | 0.00 | 0.52 | 0.03 / 0.00 |
| yoloe:yoloe-26s-seg.pt:crop near8 all / both | 584 (114) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| yoloe:yoloe-26s-seg.pt:crop near8 placed / both | 584 (114) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| yoloe:yoloe-26s-seg.pt:crop nearany all / both | 584 (114) | 0.99 [0.99 to 1.00] | 1.00 | 0.33 | 0.06 / 0.08 |
| yoloe:yoloe-26s-seg.pt:crop nearany placed / both | 584 (114) | 0.88 [0.84 to 0.91] | 0.97 | 0.34 | 0.02 / 0.07 |
| yoloe:yoloe-26s-seg.pt:full near15 all / both | 584 (114) | 0.01 [0.00 to 0.02] | 0.00 | 0.51 | 0.01 / 0.00 |
| yoloe:yoloe-26s-seg.pt:full near15 placed / both | 584 (114) | 0.01 [0.00 to 0.02] | 0.00 | 0.51 | 0.01 / 0.00 |
| yoloe:yoloe-26s-seg.pt:full near30 all / both | 584 (114) | 0.07 [0.04 to 0.10] | 0.00 | 0.53 | 0.07 / 0.00 |
| yoloe:yoloe-26s-seg.pt:full near30 placed / both | 584 (114) | 0.06 [0.04 to 0.09] | 0.00 | 0.53 | 0.06 / 0.00 |
| yoloe:yoloe-26s-seg.pt:full near8 all / both | 584 (114) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| yoloe:yoloe-26s-seg.pt:full near8 placed / both | 584 (114) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| yoloe:yoloe-26s-seg.pt:full nearany all / both | 584 (114) | 1.00 [0.99 to 1.00] | 1.00 | 0.41 | 0.06 / 0.09 |
| yoloe:yoloe-26s-seg.pt:full nearany placed / both | 584 (114) | 0.10 [0.06 to 0.14] | 0.02 | 0.54 | 0.10 / 0.02 |

**Qwen/Qwen3-VL-8B-Instruct / both** (best AUROC on misses): recall at 0 by obstacle type among the missed frames

| Obstacle | missed frames (flights) | VLM recall |
|---|---|---|
| ball_20cm_red | 39 (10) | 0.00 |
| box_1m_black | 58 (13) | 0.00 |
| box_1m_grey | 54 (12) | 0.00 |
| glass_pane_alpha20 | 50 (10) | 0.04 |
| none | 1 (1) | 0.00 |
| pole_10cm_axis_z | 131 (24) | 0.44 |
| wire_1cm_axis_z | 102 (18) | 0.29 |
| wire_3cm_axis_z | 149 (26) | 0.26 |
