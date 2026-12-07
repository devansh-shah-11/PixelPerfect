Positive: nearest true surface in the window closer than 15 m. Negative: farther than 30 m. In between: ambiguous, excluded. Intervals: 95%, resampling whole flights.

### All frames, cut at confidence 0

| Model / condition | n_pos (flights) | n_neg | recall [95% CI] | precision | FPR | AUROC |
|---|---|---|---|---|---|---|
| Qwen/Qwen3-VL-2B-Instruct / both | 133 (95) | 64 | 0.35 [0.27 to 0.43] | 0.92 | 0.06 | 0.64 |
| Qwen/Qwen3-VL-8B-Instruct / both | 133 (95) | 64 | 0.11 [0.06 to 0.17] | 1.00 | 0.00 | 0.76 |
| ultralytics_api:vlm-2b:crop near15 all / both | 133 (95) | 64 | 0.22 [0.13 to 0.31] | 1.00 | 0.00 | 0.61 |
| ultralytics_api:vlm-2b:crop near15 placed / both | 133 (95) | 64 | 0.22 [0.13 to 0.31] | 1.00 | 0.00 | 0.61 |
| ultralytics_api:vlm-2b:crop near30 all / both | 133 (95) | 64 | 0.26 [0.17 to 0.35] | 1.00 | 0.00 | 0.63 |
| ultralytics_api:vlm-2b:crop near30 placed / both | 133 (95) | 64 | 0.26 [0.17 to 0.35] | 1.00 | 0.00 | 0.63 |
| ultralytics_api:vlm-2b:crop near8 all / both | 133 (95) | 64 | 0.20 [0.12 to 0.30] | 1.00 | 0.00 | 0.60 |
| ultralytics_api:vlm-2b:crop near8 placed / both | 133 (95) | 64 | 0.20 [0.12 to 0.30] | 1.00 | 0.00 | 0.60 |
| ultralytics_api:vlm-2b:crop nearany all / both | 133 (95) | 64 | 0.97 [0.93 to 1.00] | 0.67 | 1.00 | 0.48 |
| ultralytics_api:vlm-2b:crop nearany placed / both | 133 (95) | 64 | 0.97 [0.93 to 1.00] | 0.67 | 1.00 | 0.48 |
| ultralytics_api:vlm-4b:crop near15 all / both | 133 (95) | 64 | 0.22 [0.13 to 0.32] | 1.00 | 0.00 | 0.61 |
| ultralytics_api:vlm-4b:crop near15 placed / both | 133 (95) | 64 | 0.22 [0.13 to 0.32] | 1.00 | 0.00 | 0.61 |
| ultralytics_api:vlm-4b:crop near30 all / both | 133 (95) | 64 | 0.26 [0.17 to 0.36] | 1.00 | 0.00 | 0.63 |
| ultralytics_api:vlm-4b:crop near30 placed / both | 133 (95) | 64 | 0.25 [0.16 to 0.34] | 1.00 | 0.00 | 0.62 |
| ultralytics_api:vlm-4b:crop near8 all / both | 133 (95) | 64 | 0.20 [0.12 to 0.30] | 1.00 | 0.00 | 0.60 |
| ultralytics_api:vlm-4b:crop near8 placed / both | 133 (95) | 64 | 0.20 [0.12 to 0.30] | 1.00 | 0.00 | 0.60 |
| ultralytics_api:vlm-4b:crop nearany all / both | 133 (95) | 64 | 0.98 [0.94 to 1.00] | 0.67 | 1.00 | 0.49 |
| ultralytics_api:vlm-4b:crop nearany placed / both | 133 (95) | 64 | 0.98 [0.94 to 1.00] | 0.67 | 1.00 | 0.49 |
| yolo_world:yolov8l-worldv2.pt:crop near15 all / both | 133 (95) | 64 | 0.02 [0.00 to 0.05] | 1.00 | 0.00 | 0.51 |
| yolo_world:yolov8l-worldv2.pt:crop near15 placed / both | 133 (95) | 64 | 0.02 [0.00 to 0.05] | 1.00 | 0.00 | 0.51 |
| yolo_world:yolov8l-worldv2.pt:crop near30 all / both | 133 (95) | 64 | 0.07 [0.02 to 0.12] | 1.00 | 0.00 | 0.53 |
| yolo_world:yolov8l-worldv2.pt:crop near30 placed / both | 133 (95) | 64 | 0.03 [0.01 to 0.06] | 1.00 | 0.00 | 0.52 |
| yolo_world:yolov8l-worldv2.pt:crop near8 all / both | 133 (95) | 64 | 0.01 [0.00 to 0.02] | 1.00 | 0.00 | 0.50 |
| yolo_world:yolov8l-worldv2.pt:crop near8 placed / both | 133 (95) | 64 | 0.01 [0.00 to 0.02] | 1.00 | 0.00 | 0.50 |
| yolo_world:yolov8l-worldv2.pt:crop nearany all / both | 133 (95) | 64 | 0.81 [0.73 to 0.89] | 0.63 | 1.00 | 0.23 |
| yolo_world:yolov8l-worldv2.pt:crop nearany placed / both | 133 (95) | 64 | 0.69 [0.60 to 0.78] | 0.60 | 0.97 | 0.26 |
| yoloe:yoloe-26l-seg.pt:crop near15 all / both | 133 (95) | 64 | 0.10 [0.05 to 0.16] | 1.00 | 0.00 | 0.55 |
| yoloe:yoloe-26l-seg.pt:crop near15 placed / both | 133 (95) | 64 | 0.05 [0.02 to 0.10] | 1.00 | 0.00 | 0.53 |
| yoloe:yoloe-26l-seg.pt:crop near30 all / both | 133 (95) | 64 | 0.12 [0.07 to 0.18] | 1.00 | 0.00 | 0.56 |
| yoloe:yoloe-26l-seg.pt:crop near30 placed / both | 133 (95) | 64 | 0.06 [0.02 to 0.11] | 1.00 | 0.00 | 0.53 |
| yoloe:yoloe-26l-seg.pt:crop near8 all / both | 133 (95) | 64 | 0.08 [0.03 to 0.13] | 1.00 | 0.00 | 0.54 |
| yoloe:yoloe-26l-seg.pt:crop near8 placed / both | 133 (95) | 64 | 0.05 [0.01 to 0.09] | 1.00 | 0.00 | 0.52 |
| yoloe:yoloe-26l-seg.pt:crop nearany all / both | 133 (95) | 64 | 0.85 [0.78 to 0.92] | 0.64 | 1.00 | 0.29 |
| yoloe:yoloe-26l-seg.pt:crop nearany placed / both | 133 (95) | 64 | 0.82 [0.74 to 0.89] | 0.63 | 1.00 | 0.40 |
| yoloe:yoloe-26s-seg.pt:crop near15 all / both | 133 (95) | 64 | 0.10 [0.04 to 0.17] | 1.00 | 0.00 | 0.55 |
| yoloe:yoloe-26s-seg.pt:crop near15 placed / both | 133 (95) | 64 | 0.07 [0.03 to 0.12] | 1.00 | 0.00 | 0.53 |
| yoloe:yoloe-26s-seg.pt:crop near30 all / both | 133 (95) | 64 | 0.12 [0.06 to 0.19] | 1.00 | 0.00 | 0.56 |
| yoloe:yoloe-26s-seg.pt:crop near30 placed / both | 133 (95) | 64 | 0.08 [0.03 to 0.13] | 1.00 | 0.00 | 0.54 |
| yoloe:yoloe-26s-seg.pt:crop near8 all / both | 133 (95) | 64 | 0.08 [0.02 to 0.13] | 1.00 | 0.00 | 0.54 |
| yoloe:yoloe-26s-seg.pt:crop near8 placed / both | 133 (95) | 64 | 0.05 [0.02 to 0.09] | 1.00 | 0.00 | 0.53 |
| yoloe:yoloe-26s-seg.pt:crop nearany all / both | 133 (95) | 64 | 0.84 [0.76 to 0.92] | 0.64 | 1.00 | 0.32 |
| yoloe:yoloe-26s-seg.pt:crop nearany placed / both | 133 (95) | 64 | 0.77 [0.69 to 0.85] | 0.62 | 0.97 | 0.33 |
| yoloe:yoloe-26s-seg.pt:full near15 all / both | 133 (95) | 64 | 0.17 [0.09 to 0.25] | 1.00 | 0.00 | 0.58 |
| yoloe:yoloe-26s-seg.pt:full near15 placed / both | 133 (95) | 64 | 0.17 [0.09 to 0.25] | 1.00 | 0.00 | 0.58 |
| yoloe:yoloe-26s-seg.pt:full near30 all / both | 133 (95) | 64 | 0.20 [0.12 to 0.28] | 1.00 | 0.00 | 0.60 |
| yoloe:yoloe-26s-seg.pt:full near30 placed / both | 133 (95) | 64 | 0.20 [0.12 to 0.28] | 1.00 | 0.00 | 0.60 |
| yoloe:yoloe-26s-seg.pt:full near8 all / both | 133 (95) | 64 | 0.14 [0.07 to 0.22] | 1.00 | 0.00 | 0.57 |
| yoloe:yoloe-26s-seg.pt:full near8 placed / both | 133 (95) | 64 | 0.14 [0.07 to 0.22] | 1.00 | 0.00 | 0.57 |
| yoloe:yoloe-26s-seg.pt:full nearany all / both | 133 (95) | 64 | 0.94 [0.90 to 0.98] | 0.66 | 1.00 | 0.39 |
| yoloe:yoloe-26s-seg.pt:full nearany placed / both | 133 (95) | 64 | 0.21 [0.13 to 0.29] | 1.00 | 0.00 | 0.61 |

### M2 gate: recall on visible types (not wires, not empty) >= 0.60

| Model / condition | visible n_pos (flights) | recall at 0 [95% CI] | cut tuned on val | train recall / FPR at that cut | verdict |
|---|---|---|---|---|---|
| Qwen/Qwen3-VL-2B-Instruct / both | 90 (67) | 0.24 [0.14 to 0.35] | 0.13 | 0.12 / 0.05 | FAIL (recall 0.24 at cut 0) |
| Qwen/Qwen3-VL-8B-Instruct / both | 90 (67) | 0.08 [0.02 to 0.15] | -3.75 | 0.38 / 0.12 | FAIL (recall 0.08 at cut 0) |
| ultralytics_api:vlm-2b:crop near15 all / both | 90 (67) | 0.32 [0.20 to 0.45] | 0.00 | 0.32 / 0.00 | FAIL (recall 0.32 at cut 0) |
| ultralytics_api:vlm-2b:crop near15 placed / both | 90 (67) | 0.32 [0.20 to 0.45] | 0.00 | 0.32 / 0.00 | FAIL (recall 0.32 at cut 0) |
| ultralytics_api:vlm-2b:crop near30 all / both | 90 (67) | 0.38 [0.26 to 0.51] | 0.00 | 0.38 / 0.00 | FAIL (recall 0.38 at cut 0) |
| ultralytics_api:vlm-2b:crop near30 placed / both | 90 (67) | 0.38 [0.26 to 0.51] | 0.00 | 0.38 / 0.00 | FAIL (recall 0.38 at cut 0) |
| ultralytics_api:vlm-2b:crop near8 all / both | 90 (67) | 0.30 [0.19 to 0.43] | 0.00 | 0.30 / 0.00 | FAIL (recall 0.30 at cut 0) |
| ultralytics_api:vlm-2b:crop near8 placed / both | 90 (67) | 0.30 [0.19 to 0.43] | 0.00 | 0.30 / 0.00 | FAIL (recall 0.30 at cut 0) |
| ultralytics_api:vlm-2b:crop nearany all / both | 90 (67) | 0.96 [0.89 to 1.00] | 1.00 | 0.00 / 0.00 | FAIL: recall 0.96 but FPR 1.00 at cut 0 (says yes too often) |
| ultralytics_api:vlm-2b:crop nearany placed / both | 90 (67) | 0.96 [0.89 to 1.00] | 1.00 | 0.00 / 0.00 | FAIL: recall 0.96 but FPR 1.00 at cut 0 (says yes too often) |
| ultralytics_api:vlm-4b:crop near15 all / both | 90 (67) | 0.32 [0.20 to 0.45] | 0.00 | 0.33 / 0.00 | FAIL (recall 0.32 at cut 0) |
| ultralytics_api:vlm-4b:crop near15 placed / both | 90 (67) | 0.32 [0.20 to 0.45] | 0.00 | 0.33 / 0.00 | FAIL (recall 0.32 at cut 0) |
| ultralytics_api:vlm-4b:crop near30 all / both | 90 (67) | 0.39 [0.26 to 0.53] | 0.00 | 0.40 / 0.00 | FAIL (recall 0.39 at cut 0) |
| ultralytics_api:vlm-4b:crop near30 placed / both | 90 (67) | 0.37 [0.25 to 0.49] | 0.00 | 0.38 / 0.00 | FAIL (recall 0.37 at cut 0) |
| ultralytics_api:vlm-4b:crop near8 all / both | 90 (67) | 0.30 [0.18 to 0.43] | 0.00 | 0.32 / 0.00 | FAIL (recall 0.30 at cut 0) |
| ultralytics_api:vlm-4b:crop near8 placed / both | 90 (67) | 0.30 [0.18 to 0.43] | 0.00 | 0.32 / 0.00 | FAIL (recall 0.30 at cut 0) |
| ultralytics_api:vlm-4b:crop nearany all / both | 90 (67) | 0.97 [0.91 to 1.00] | 1.00 | 0.00 / 0.00 | FAIL: recall 0.97 but FPR 1.00 at cut 0 (says yes too often) |
| ultralytics_api:vlm-4b:crop nearany placed / both | 90 (67) | 0.97 [0.91 to 1.00] | 1.00 | 0.00 / 0.00 | FAIL: recall 0.97 but FPR 1.00 at cut 0 (says yes too often) |
| yolo_world:yolov8l-worldv2.pt:crop near15 all / both | 90 (67) | 0.03 [0.00 to 0.07] | 0.00 | 0.02 / 0.00 | FAIL (recall 0.03 at cut 0) |
| yolo_world:yolov8l-worldv2.pt:crop near15 placed / both | 90 (67) | 0.03 [0.00 to 0.07] | 0.00 | 0.02 / 0.00 | FAIL (recall 0.03 at cut 0) |
| yolo_world:yolov8l-worldv2.pt:crop near30 all / both | 90 (67) | 0.10 [0.04 to 0.16] | 0.00 | 0.10 / 0.00 | FAIL (recall 0.10 at cut 0) |
| yolo_world:yolov8l-worldv2.pt:crop near30 placed / both | 90 (67) | 0.04 [0.01 to 0.09] | 0.00 | 0.04 / 0.00 | FAIL (recall 0.04 at cut 0) |
| yolo_world:yolov8l-worldv2.pt:crop near8 all / both | 90 (67) | 0.01 [0.00 to 0.03] | 0.00 | 0.01 / 0.00 | FAIL (recall 0.01 at cut 0) |
| yolo_world:yolov8l-worldv2.pt:crop near8 placed / both | 90 (67) | 0.01 [0.00 to 0.03] | 0.00 | 0.01 / 0.00 | FAIL (recall 0.01 at cut 0) |
| yolo_world:yolov8l-worldv2.pt:crop nearany all / both | 90 (67) | 0.72 [0.61 to 0.83] | 0.63 | 0.07 / 0.41 | FAIL: recall 0.72 but FPR 1.00 at cut 0 (says yes too often) |
| yolo_world:yolov8l-worldv2.pt:crop nearany placed / both | 90 (67) | 0.60 [0.49 to 0.71] | 0.12 | 0.02 / 0.17 | FAIL: recall 0.60 but FPR 0.97 at cut 0 (says yes too often) |
| yoloe:yoloe-26l-seg.pt:crop near15 all / both | 90 (67) | 0.14 [0.07 to 0.22] | 0.00 | 0.13 / 0.00 | FAIL (recall 0.14 at cut 0) |
| yoloe:yoloe-26l-seg.pt:crop near15 placed / both | 90 (67) | 0.08 [0.02 to 0.14] | 0.00 | 0.06 / 0.00 | FAIL (recall 0.08 at cut 0) |
| yoloe:yoloe-26l-seg.pt:crop near30 all / both | 90 (67) | 0.18 [0.10 to 0.26] | 0.00 | 0.17 / 0.00 | FAIL (recall 0.18 at cut 0) |
| yoloe:yoloe-26l-seg.pt:crop near30 placed / both | 90 (67) | 0.09 [0.03 to 0.16] | 0.00 | 0.07 / 0.00 | FAIL (recall 0.09 at cut 0) |
| yoloe:yoloe-26l-seg.pt:crop near8 all / both | 90 (67) | 0.11 [0.04 to 0.19] | 0.00 | 0.11 / 0.00 | FAIL (recall 0.11 at cut 0) |
| yoloe:yoloe-26l-seg.pt:crop near8 placed / both | 90 (67) | 0.07 [0.01 to 0.13] | 0.00 | 0.06 / 0.00 | FAIL (recall 0.07 at cut 0) |
| yoloe:yoloe-26l-seg.pt:crop nearany all / both | 90 (67) | 0.78 [0.67 to 0.87] | 0.91 | 0.00 / 0.00 | FAIL: recall 0.78 but FPR 1.00 at cut 0 (says yes too often) |
| yoloe:yoloe-26l-seg.pt:crop nearany placed / both | 90 (67) | 0.73 [0.61 to 0.84] | 0.32 | 0.02 / 0.00 | FAIL: recall 0.73 but FPR 1.00 at cut 0 (says yes too often) |
| yoloe:yoloe-26s-seg.pt:crop near15 all / both | 90 (67) | 0.14 [0.07 to 0.24] | 0.00 | 0.12 / 0.00 | FAIL (recall 0.14 at cut 0) |
| yoloe:yoloe-26s-seg.pt:crop near15 placed / both | 90 (67) | 0.10 [0.04 to 0.16] | 0.00 | 0.07 / 0.00 | FAIL (recall 0.10 at cut 0) |
| yoloe:yoloe-26s-seg.pt:crop near30 all / both | 90 (67) | 0.18 [0.10 to 0.27] | 0.00 | 0.16 / 0.00 | FAIL (recall 0.18 at cut 0) |
| yoloe:yoloe-26s-seg.pt:crop near30 placed / both | 90 (67) | 0.11 [0.05 to 0.18] | 0.00 | 0.09 / 0.00 | FAIL (recall 0.11 at cut 0) |
| yoloe:yoloe-26s-seg.pt:crop near8 all / both | 90 (67) | 0.11 [0.04 to 0.20] | 0.00 | 0.10 / 0.00 | FAIL (recall 0.11 at cut 0) |
| yoloe:yoloe-26s-seg.pt:crop near8 placed / both | 90 (67) | 0.08 [0.03 to 0.13] | 0.00 | 0.06 / 0.00 | FAIL (recall 0.08 at cut 0) |
| yoloe:yoloe-26s-seg.pt:crop nearany all / both | 90 (67) | 0.77 [0.66 to 0.87] | 0.79 | 0.15 / 0.20 | FAIL: recall 0.77 but FPR 1.00 at cut 0 (says yes too often) |
| yoloe:yoloe-26s-seg.pt:crop nearany placed / both | 90 (67) | 0.68 [0.56 to 0.79] | 0.22 | 0.05 / 0.05 | FAIL: recall 0.68 but FPR 0.97 at cut 0 (says yes too often) |
| yoloe:yoloe-26s-seg.pt:full near15 all / both | 90 (67) | 0.24 [0.14 to 0.35] | 0.00 | 0.23 / 0.00 | FAIL (recall 0.24 at cut 0) |
| yoloe:yoloe-26s-seg.pt:full near15 placed / both | 90 (67) | 0.24 [0.14 to 0.35] | 0.00 | 0.23 / 0.00 | FAIL (recall 0.24 at cut 0) |
| yoloe:yoloe-26s-seg.pt:full near30 all / both | 90 (67) | 0.29 [0.18 to 0.39] | 0.00 | 0.28 / 0.00 | FAIL (recall 0.29 at cut 0) |
| yoloe:yoloe-26s-seg.pt:full near30 placed / both | 90 (67) | 0.29 [0.18 to 0.39] | 0.00 | 0.28 / 0.00 | FAIL (recall 0.29 at cut 0) |
| yoloe:yoloe-26s-seg.pt:full near8 all / both | 90 (67) | 0.21 [0.11 to 0.31] | 0.00 | 0.21 / 0.00 | FAIL (recall 0.21 at cut 0) |
| yoloe:yoloe-26s-seg.pt:full near8 placed / both | 90 (67) | 0.21 [0.11 to 0.31] | 0.00 | 0.21 / 0.00 | FAIL (recall 0.21 at cut 0) |
| yoloe:yoloe-26s-seg.pt:full nearany all / both | 90 (67) | 0.91 [0.85 to 0.97] | 0.62 | 0.02 / 0.15 | FAIL: recall 0.91 but FPR 1.00 at cut 0 (says yes too often) |
| yoloe:yoloe-26s-seg.pt:full nearany placed / both | 90 (67) | 0.31 [0.20 to 0.42] | 0.00 | 0.30 / 0.00 | FAIL (recall 0.31 at cut 0) |

### ultralytics_api:vlm-4b:crop nearany all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 1.00 [1.00 to 1.00] | 9 | 1.00 | 0.50 |
| box_1m_black | 11 (9) | 1.00 [1.00 to 1.00] | 11 | 1.00 | 0.50 |
| box_1m_grey | 9 (7) | 1.00 [1.00 to 1.00] | 10 | 1.00 | 0.50 |
| building_block | 18 (12) | 0.94 [0.79 to 1.00] | 6 | 1.00 | 0.47 |
| glass_pane_alpha20 | 9 (7) | 1.00 [1.00 to 1.00] | 10 | 1.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 1.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.88 [0.60 to 1.00] | 1 | 1.00 | 0.44 |
| wire_1cm_axis_z | 22 (13) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.50 |

### ultralytics_api:vlm-4b:crop nearany all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.96 | 0 | n/a |
| 3-6 m | 25 (23) | 0.96 | 0 | n/a |
| 6-10 m | 43 (41) | 0.98 | 0 | n/a |
| 10-20 m | 39 (36) | 1.00 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 1.00 |

### Qwen/Qwen3-VL-2B-Instruct / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 1.00 [1.00 to 1.00] | 9 | 0.11 | 0.99 |
| box_1m_black | 11 (9) | 0.18 [0.00 to 0.42] | 11 | 0.09 | 0.63 |
| box_1m_grey | 9 (7) | 0.22 [0.00 to 0.44] | 10 | 0.00 | 0.66 |
| building_block | 18 (12) | 0.00 [0.00 to 0.00] | 6 | 0.00 | 0.03 |
| glass_pane_alpha20 | 9 (7) | 0.22 [0.00 to 0.45] | 10 | 0.10 | 0.72 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.38 [0.15 to 0.61] | 1 | 1.00 | 0.76 |
| wall_white_featureless | 16 (11) | 0.12 [0.00 to 0.36] | 1 | 0.00 | 0.39 |
| wire_1cm_axis_z | 22 (13) | 0.68 [0.50 to 0.87] | 1 | 0.00 | 0.92 |
| wire_3cm_axis_z | 21 (15) | 0.48 [0.28 to 0.68] | 1 | 0.00 | 0.81 |

### Qwen/Qwen3-VL-2B-Instruct / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.27 | 0 | n/a |
| 3-6 m | 25 (23) | 0.16 | 0 | n/a |
| 6-10 m | 43 (41) | 0.44 | 0 | n/a |
| 10-20 m | 39 (36) | 0.44 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.06 |

### Qwen/Qwen3-VL-8B-Instruct / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.88 |
| box_1m_black | 11 (9) | 0.00 [0.00 to 0.00] | 11 | 0.00 | 0.70 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.80 |
| building_block | 18 (12) | 0.00 [0.00 to 0.00] | 6 | 0.00 | 0.35 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.87 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.33 [0.14 to 0.53] | 1 | 0.00 | 0.82 |
| wall_white_featureless | 16 (11) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.71 |
| wire_1cm_axis_z | 22 (13) | 0.18 [0.04 to 0.39] | 1 | 0.00 | 0.96 |
| wire_3cm_axis_z | 21 (15) | 0.19 [0.04 to 0.37] | 1 | 0.00 | 0.82 |

### Qwen/Qwen3-VL-8B-Instruct / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.15 | 0 | n/a |
| 3-6 m | 25 (23) | 0.04 | 0 | n/a |
| 6-10 m | 43 (41) | 0.14 | 0 | n/a |
| 10-20 m | 39 (36) | 0.10 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### ultralytics_api:vlm-2b:crop near15 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.00 [0.00 to 0.00] | 11 | 0.00 | 0.50 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| building_block | 18 (12) | 0.94 [0.79 to 1.00] | 6 | 0.00 | 0.97 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.75 [0.53 to 1.00] | 1 | 0.00 | 0.88 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### ultralytics_api:vlm-2b:crop near15 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.42 | 0 | n/a |
| 3-6 m | 25 (23) | 0.28 | 0 | n/a |
| 6-10 m | 43 (41) | 0.14 | 0 | n/a |
| 10-20 m | 39 (36) | 0.13 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### ultralytics_api:vlm-2b:crop near15 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.00 [0.00 to 0.00] | 11 | 0.00 | 0.50 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| building_block | 18 (12) | 0.94 [0.79 to 1.00] | 6 | 0.00 | 0.97 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.75 [0.53 to 1.00] | 1 | 0.00 | 0.88 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### ultralytics_api:vlm-2b:crop near15 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.42 | 0 | n/a |
| 3-6 m | 25 (23) | 0.28 | 0 | n/a |
| 6-10 m | 43 (41) | 0.14 | 0 | n/a |
| 10-20 m | 39 (36) | 0.13 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### ultralytics_api:vlm-2b:crop near30 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.18 [0.00 to 0.31] | 11 | 0.00 | 0.59 |
| box_1m_grey | 9 (7) | 0.22 [0.00 to 0.44] | 10 | 0.00 | 0.61 |
| building_block | 18 (12) | 0.94 [0.79 to 1.00] | 6 | 0.00 | 0.97 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.05 [0.00 to 0.16] | 1 | 0.00 | 0.52 |
| wall_white_featureless | 16 (11) | 0.75 [0.53 to 1.00] | 1 | 0.00 | 0.88 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### ultralytics_api:vlm-2b:crop near30 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.58 | 0 | n/a |
| 3-6 m | 25 (23) | 0.32 | 0 | n/a |
| 6-10 m | 43 (41) | 0.14 | 0 | n/a |
| 10-20 m | 39 (36) | 0.13 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### ultralytics_api:vlm-2b:crop near30 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.18 [0.00 to 0.31] | 11 | 0.00 | 0.59 |
| box_1m_grey | 9 (7) | 0.22 [0.00 to 0.44] | 10 | 0.00 | 0.61 |
| building_block | 18 (12) | 0.94 [0.79 to 1.00] | 6 | 0.00 | 0.97 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.05 [0.00 to 0.16] | 1 | 0.00 | 0.52 |
| wall_white_featureless | 16 (11) | 0.75 [0.53 to 1.00] | 1 | 0.00 | 0.88 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### ultralytics_api:vlm-2b:crop near30 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.58 | 0 | n/a |
| 3-6 m | 25 (23) | 0.32 | 0 | n/a |
| 6-10 m | 43 (41) | 0.14 | 0 | n/a |
| 10-20 m | 39 (36) | 0.13 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### ultralytics_api:vlm-2b:crop near8 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.00 [0.00 to 0.00] | 11 | 0.00 | 0.50 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| building_block | 18 (12) | 0.94 [0.79 to 1.00] | 6 | 0.00 | 0.97 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.62 [0.40 to 0.83] | 1 | 0.00 | 0.81 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### ultralytics_api:vlm-2b:crop near8 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.42 | 0 | n/a |
| 3-6 m | 25 (23) | 0.28 | 0 | n/a |
| 6-10 m | 43 (41) | 0.14 | 0 | n/a |
| 10-20 m | 39 (36) | 0.08 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### ultralytics_api:vlm-2b:crop near8 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.00 [0.00 to 0.00] | 11 | 0.00 | 0.50 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| building_block | 18 (12) | 0.94 [0.79 to 1.00] | 6 | 0.00 | 0.97 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.62 [0.40 to 0.83] | 1 | 0.00 | 0.81 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### ultralytics_api:vlm-2b:crop near8 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.42 | 0 | n/a |
| 3-6 m | 25 (23) | 0.28 | 0 | n/a |
| 6-10 m | 43 (41) | 0.14 | 0 | n/a |
| 10-20 m | 39 (36) | 0.08 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### ultralytics_api:vlm-2b:crop nearany all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 1.00 [1.00 to 1.00] | 9 | 1.00 | 0.50 |
| box_1m_black | 11 (9) | 1.00 [1.00 to 1.00] | 11 | 1.00 | 0.50 |
| box_1m_grey | 9 (7) | 1.00 [1.00 to 1.00] | 10 | 1.00 | 0.50 |
| building_block | 18 (12) | 0.94 [0.79 to 1.00] | 6 | 1.00 | 0.47 |
| glass_pane_alpha20 | 9 (7) | 1.00 [1.00 to 1.00] | 10 | 1.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 1.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.81 [0.56 to 1.00] | 1 | 1.00 | 0.41 |
| wire_1cm_axis_z | 22 (13) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.50 |

### ultralytics_api:vlm-2b:crop nearany all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.96 | 0 | n/a |
| 3-6 m | 25 (23) | 0.92 | 0 | n/a |
| 6-10 m | 43 (41) | 0.98 | 0 | n/a |
| 10-20 m | 39 (36) | 1.00 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 1.00 |

### ultralytics_api:vlm-2b:crop nearany placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 1.00 [1.00 to 1.00] | 9 | 1.00 | 0.50 |
| box_1m_black | 11 (9) | 1.00 [1.00 to 1.00] | 11 | 1.00 | 0.50 |
| box_1m_grey | 9 (7) | 1.00 [1.00 to 1.00] | 10 | 1.00 | 0.50 |
| building_block | 18 (12) | 0.94 [0.79 to 1.00] | 6 | 1.00 | 0.47 |
| glass_pane_alpha20 | 9 (7) | 1.00 [1.00 to 1.00] | 10 | 1.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 1.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.81 [0.56 to 1.00] | 1 | 1.00 | 0.41 |
| wire_1cm_axis_z | 22 (13) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.50 |

### ultralytics_api:vlm-2b:crop nearany placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.96 | 0 | n/a |
| 3-6 m | 25 (23) | 0.92 | 0 | n/a |
| 6-10 m | 43 (41) | 0.98 | 0 | n/a |
| 10-20 m | 39 (36) | 1.00 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 1.00 |

### ultralytics_api:vlm-4b:crop near15 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.00 [0.00 to 0.00] | 11 | 0.00 | 0.50 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| building_block | 18 (12) | 0.94 [0.79 to 1.00] | 6 | 0.00 | 0.97 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.75 [0.50 to 1.00] | 1 | 0.00 | 0.88 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### ultralytics_api:vlm-4b:crop near15 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.42 | 0 | n/a |
| 3-6 m | 25 (23) | 0.32 | 0 | n/a |
| 6-10 m | 43 (41) | 0.12 | 0 | n/a |
| 10-20 m | 39 (36) | 0.13 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### ultralytics_api:vlm-4b:crop near15 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.00 [0.00 to 0.00] | 11 | 0.00 | 0.50 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| building_block | 18 (12) | 0.94 [0.79 to 1.00] | 6 | 0.00 | 0.97 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.75 [0.50 to 1.00] | 1 | 0.00 | 0.88 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### ultralytics_api:vlm-4b:crop near15 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.42 | 0 | n/a |
| 3-6 m | 25 (23) | 0.32 | 0 | n/a |
| 6-10 m | 43 (41) | 0.12 | 0 | n/a |
| 10-20 m | 39 (36) | 0.13 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### ultralytics_api:vlm-4b:crop near30 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.18 [0.00 to 0.31] | 11 | 0.00 | 0.59 |
| box_1m_grey | 9 (7) | 0.22 [0.00 to 0.44] | 10 | 0.00 | 0.61 |
| building_block | 18 (12) | 0.94 [0.79 to 1.00] | 6 | 0.00 | 0.97 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.05 [0.00 to 0.16] | 1 | 0.00 | 0.52 |
| wall_white_featureless | 16 (11) | 0.81 [0.53 to 1.00] | 1 | 0.00 | 0.91 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### ultralytics_api:vlm-4b:crop near30 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.58 | 0 | n/a |
| 3-6 m | 25 (23) | 0.36 | 0 | n/a |
| 6-10 m | 43 (41) | 0.14 | 0 | n/a |
| 10-20 m | 39 (36) | 0.13 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### ultralytics_api:vlm-4b:crop near30 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.18 [0.00 to 0.31] | 11 | 0.00 | 0.59 |
| box_1m_grey | 9 (7) | 0.22 [0.00 to 0.44] | 10 | 0.00 | 0.61 |
| building_block | 18 (12) | 0.94 [0.79 to 1.00] | 6 | 0.00 | 0.97 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.75 [0.50 to 1.00] | 1 | 0.00 | 0.88 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### ultralytics_api:vlm-4b:crop near30 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.54 | 0 | n/a |
| 3-6 m | 25 (23) | 0.36 | 0 | n/a |
| 6-10 m | 43 (41) | 0.12 | 0 | n/a |
| 10-20 m | 39 (36) | 0.13 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### ultralytics_api:vlm-4b:crop near8 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.00 [0.00 to 0.00] | 11 | 0.00 | 0.50 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| building_block | 18 (12) | 0.94 [0.79 to 1.00] | 6 | 0.00 | 0.97 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.62 [0.38 to 0.86] | 1 | 0.00 | 0.81 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### ultralytics_api:vlm-4b:crop near8 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.42 | 0 | n/a |
| 3-6 m | 25 (23) | 0.32 | 0 | n/a |
| 6-10 m | 43 (41) | 0.12 | 0 | n/a |
| 10-20 m | 39 (36) | 0.08 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### ultralytics_api:vlm-4b:crop near8 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.00 [0.00 to 0.00] | 11 | 0.00 | 0.50 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| building_block | 18 (12) | 0.94 [0.79 to 1.00] | 6 | 0.00 | 0.97 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.62 [0.38 to 0.86] | 1 | 0.00 | 0.81 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### ultralytics_api:vlm-4b:crop near8 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.42 | 0 | n/a |
| 3-6 m | 25 (23) | 0.32 | 0 | n/a |
| 6-10 m | 43 (41) | 0.12 | 0 | n/a |
| 10-20 m | 39 (36) | 0.08 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### ultralytics_api:vlm-4b:crop nearany placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 1.00 [1.00 to 1.00] | 9 | 1.00 | 0.50 |
| box_1m_black | 11 (9) | 1.00 [1.00 to 1.00] | 11 | 1.00 | 0.50 |
| box_1m_grey | 9 (7) | 1.00 [1.00 to 1.00] | 10 | 1.00 | 0.50 |
| building_block | 18 (12) | 0.94 [0.79 to 1.00] | 6 | 1.00 | 0.47 |
| glass_pane_alpha20 | 9 (7) | 1.00 [1.00 to 1.00] | 10 | 1.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 1.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.88 [0.60 to 1.00] | 1 | 1.00 | 0.44 |
| wire_1cm_axis_z | 22 (13) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.50 |

### ultralytics_api:vlm-4b:crop nearany placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.96 | 0 | n/a |
| 3-6 m | 25 (23) | 0.96 | 0 | n/a |
| 6-10 m | 43 (41) | 0.98 | 0 | n/a |
| 10-20 m | 39 (36) | 1.00 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 1.00 |

### yolo_world:yolov8l-worldv2.pt:crop near15 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.00 [0.00 to 0.00] | 11 | 0.00 | 0.50 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| building_block | 18 (12) | 0.06 [0.00 to 0.15] | 6 | 0.00 | 0.53 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.12 [0.00 to 0.32] | 1 | 0.00 | 0.56 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### yolo_world:yolov8l-worldv2.pt:crop near15 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.00 | 0 | n/a |
| 3-6 m | 25 (23) | 0.00 | 0 | n/a |
| 6-10 m | 43 (41) | 0.00 | 0 | n/a |
| 10-20 m | 39 (36) | 0.08 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### yolo_world:yolov8l-worldv2.pt:crop near15 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.00 [0.00 to 0.00] | 11 | 0.00 | 0.50 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| building_block | 18 (12) | 0.06 [0.00 to 0.15] | 6 | 0.00 | 0.53 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.12 [0.00 to 0.32] | 1 | 0.00 | 0.56 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### yolo_world:yolov8l-worldv2.pt:crop near15 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.00 | 0 | n/a |
| 3-6 m | 25 (23) | 0.00 | 0 | n/a |
| 6-10 m | 43 (41) | 0.00 | 0 | n/a |
| 10-20 m | 39 (36) | 0.08 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### yolo_world:yolov8l-worldv2.pt:crop near30 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.09 [0.00 to 0.25] | 11 | 0.00 | 0.55 |
| box_1m_grey | 9 (7) | 0.22 [0.00 to 0.44] | 10 | 0.00 | 0.61 |
| building_block | 18 (12) | 0.06 [0.00 to 0.15] | 6 | 0.00 | 0.53 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.31 [0.08 to 0.53] | 1 | 0.00 | 0.66 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### yolo_world:yolov8l-worldv2.pt:crop near30 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.08 | 0 | n/a |
| 3-6 m | 25 (23) | 0.08 | 0 | n/a |
| 6-10 m | 43 (41) | 0.05 | 0 | n/a |
| 10-20 m | 39 (36) | 0.08 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### yolo_world:yolov8l-worldv2.pt:crop near30 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.09 [0.00 to 0.25] | 11 | 0.00 | 0.55 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| building_block | 18 (12) | 0.06 [0.00 to 0.15] | 6 | 0.00 | 0.53 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.12 [0.00 to 0.32] | 1 | 0.00 | 0.56 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### yolo_world:yolov8l-worldv2.pt:crop near30 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.04 | 0 | n/a |
| 3-6 m | 25 (23) | 0.00 | 0 | n/a |
| 6-10 m | 43 (41) | 0.00 | 0 | n/a |
| 10-20 m | 39 (36) | 0.08 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### yolo_world:yolov8l-worldv2.pt:crop near8 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.00 [0.00 to 0.00] | 11 | 0.00 | 0.50 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| building_block | 18 (12) | 0.06 [0.00 to 0.15] | 6 | 0.00 | 0.53 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### yolo_world:yolov8l-worldv2.pt:crop near8 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.00 | 0 | n/a |
| 3-6 m | 25 (23) | 0.00 | 0 | n/a |
| 6-10 m | 43 (41) | 0.00 | 0 | n/a |
| 10-20 m | 39 (36) | 0.03 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### yolo_world:yolov8l-worldv2.pt:crop near8 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.00 [0.00 to 0.00] | 11 | 0.00 | 0.50 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| building_block | 18 (12) | 0.06 [0.00 to 0.15] | 6 | 0.00 | 0.53 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### yolo_world:yolov8l-worldv2.pt:crop near8 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.00 | 0 | n/a |
| 3-6 m | 25 (23) | 0.00 | 0 | n/a |
| 6-10 m | 43 (41) | 0.00 | 0 | n/a |
| 10-20 m | 39 (36) | 0.03 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### yolo_world:yolov8l-worldv2.pt:crop nearany all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 1.00 [1.00 to 1.00] | 9 | 1.00 | 0.51 |
| box_1m_black | 11 (9) | 0.91 [0.75 to 1.00] | 11 | 1.00 | 0.24 |
| box_1m_grey | 9 (7) | 1.00 [1.00 to 1.00] | 10 | 1.00 | 0.34 |
| building_block | 18 (12) | 0.06 [0.00 to 0.15] | 6 | 1.00 | 0.00 |
| glass_pane_alpha20 | 9 (7) | 1.00 [1.00 to 1.00] | 10 | 1.00 | 0.12 |
| none | 0 (0) | n/a [n/a] | 14 | 1.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.31 |
| wall_white_featureless | 16 (11) | 0.56 [0.31 to 0.83] | 1 | 1.00 | 0.02 |
| wire_1cm_axis_z | 22 (13) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.38 |
| wire_3cm_axis_z | 21 (15) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.25 |

### yolo_world:yolov8l-worldv2.pt:crop nearany all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.54 | 0 | n/a |
| 3-6 m | 25 (23) | 0.72 | 0 | n/a |
| 6-10 m | 43 (41) | 0.91 | 0 | n/a |
| 10-20 m | 39 (36) | 0.95 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 1.00 |

### yolo_world:yolov8l-worldv2.pt:crop nearany placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.83 [0.57 to 1.00] | 9 | 0.89 | 0.48 |
| box_1m_black | 11 (9) | 0.73 [0.54 to 1.00] | 11 | 1.00 | 0.40 |
| box_1m_grey | 9 (7) | 0.89 [0.57 to 1.00] | 10 | 1.00 | 0.47 |
| building_block | 18 (12) | 0.06 [0.00 to 0.15] | 6 | 1.00 | 0.02 |
| glass_pane_alpha20 | 9 (7) | 0.78 [0.50 to 1.00] | 10 | 1.00 | 0.22 |
| none | 0 (0) | n/a [n/a] | 14 | 0.93 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.81 [0.61 to 0.96] | 1 | 1.00 | 0.27 |
| wall_white_featureless | 16 (11) | 0.50 [0.24 to 0.75] | 1 | 1.00 | 0.20 |
| wire_1cm_axis_z | 22 (13) | 0.91 [0.73 to 1.00] | 1 | 1.00 | 0.29 |
| wire_3cm_axis_z | 21 (15) | 0.86 [0.71 to 1.00] | 1 | 1.00 | 0.27 |

### yolo_world:yolov8l-worldv2.pt:crop nearany placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.46 | 0 | n/a |
| 3-6 m | 25 (23) | 0.52 | 0 | n/a |
| 6-10 m | 43 (41) | 0.81 | 0 | n/a |
| 10-20 m | 39 (36) | 0.82 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.97 |

### yoloe:yoloe-26l-seg.pt:crop near15 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.00 [0.00 to 0.00] | 11 | 0.00 | 0.50 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| building_block | 18 (12) | 0.22 [0.00 to 0.45] | 6 | 0.00 | 0.61 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.56 [0.37 to 0.79] | 1 | 0.00 | 0.78 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### yoloe:yoloe-26l-seg.pt:crop near15 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.12 | 0 | n/a |
| 3-6 m | 25 (23) | 0.12 | 0 | n/a |
| 6-10 m | 43 (41) | 0.09 | 0 | n/a |
| 10-20 m | 39 (36) | 0.08 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### yoloe:yoloe-26l-seg.pt:crop near15 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.00 [0.00 to 0.00] | 11 | 0.00 | 0.50 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| building_block | 18 (12) | 0.22 [0.00 to 0.45] | 6 | 0.00 | 0.61 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.19 [0.00 to 0.46] | 1 | 0.00 | 0.59 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### yoloe:yoloe-26l-seg.pt:crop near15 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.04 | 0 | n/a |
| 3-6 m | 25 (23) | 0.04 | 0 | n/a |
| 6-10 m | 43 (41) | 0.07 | 0 | n/a |
| 10-20 m | 39 (36) | 0.05 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### yoloe:yoloe-26l-seg.pt:crop near30 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.09 [0.00 to 0.25] | 11 | 0.00 | 0.55 |
| box_1m_grey | 9 (7) | 0.22 [0.00 to 0.44] | 10 | 0.00 | 0.61 |
| building_block | 18 (12) | 0.22 [0.00 to 0.45] | 6 | 0.00 | 0.61 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.56 [0.37 to 0.79] | 1 | 0.00 | 0.78 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### yoloe:yoloe-26l-seg.pt:crop near30 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.19 | 0 | n/a |
| 3-6 m | 25 (23) | 0.16 | 0 | n/a |
| 6-10 m | 43 (41) | 0.09 | 0 | n/a |
| 10-20 m | 39 (36) | 0.08 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### yoloe:yoloe-26l-seg.pt:crop near30 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.00 [0.00 to 0.00] | 11 | 0.00 | 0.50 |
| box_1m_grey | 9 (7) | 0.11 [0.00 to 0.43] | 10 | 0.00 | 0.56 |
| building_block | 18 (12) | 0.22 [0.00 to 0.45] | 6 | 0.00 | 0.61 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.19 [0.00 to 0.46] | 1 | 0.00 | 0.59 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### yoloe:yoloe-26l-seg.pt:crop near30 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.04 | 0 | n/a |
| 3-6 m | 25 (23) | 0.08 | 0 | n/a |
| 6-10 m | 43 (41) | 0.07 | 0 | n/a |
| 10-20 m | 39 (36) | 0.05 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### yoloe:yoloe-26l-seg.pt:crop near8 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.00 [0.00 to 0.00] | 11 | 0.00 | 0.50 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| building_block | 18 (12) | 0.22 [0.00 to 0.45] | 6 | 0.00 | 0.61 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.38 [0.15 to 0.64] | 1 | 0.00 | 0.69 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### yoloe:yoloe-26l-seg.pt:crop near8 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.12 | 0 | n/a |
| 3-6 m | 25 (23) | 0.12 | 0 | n/a |
| 6-10 m | 43 (41) | 0.07 | 0 | n/a |
| 10-20 m | 39 (36) | 0.03 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### yoloe:yoloe-26l-seg.pt:crop near8 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.00 [0.00 to 0.00] | 11 | 0.00 | 0.50 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| building_block | 18 (12) | 0.22 [0.00 to 0.45] | 6 | 0.00 | 0.61 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.12 [0.00 to 0.36] | 1 | 0.00 | 0.56 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### yoloe:yoloe-26l-seg.pt:crop near8 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.04 | 0 | n/a |
| 3-6 m | 25 (23) | 0.04 | 0 | n/a |
| 6-10 m | 43 (41) | 0.07 | 0 | n/a |
| 10-20 m | 39 (36) | 0.03 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### yoloe:yoloe-26l-seg.pt:crop nearany all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 1.00 [1.00 to 1.00] | 9 | 1.00 | 0.76 |
| box_1m_black | 11 (9) | 0.91 [0.75 to 1.00] | 11 | 1.00 | 0.34 |
| box_1m_grey | 9 (7) | 1.00 [1.00 to 1.00] | 10 | 1.00 | 0.24 |
| building_block | 18 (12) | 0.22 [0.00 to 0.45] | 6 | 1.00 | 0.00 |
| glass_pane_alpha20 | 9 (7) | 1.00 [1.00 to 1.00] | 10 | 1.00 | 0.23 |
| none | 0 (0) | n/a [n/a] | 14 | 1.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.52 |
| wall_white_featureless | 16 (11) | 0.69 [0.46 to 0.93] | 1 | 1.00 | 0.00 |
| wire_1cm_axis_z | 22 (13) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.37 |
| wire_3cm_axis_z | 21 (15) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.34 |

### yoloe:yoloe-26l-seg.pt:crop nearany all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.62 | 0 | n/a |
| 3-6 m | 25 (23) | 0.76 | 0 | n/a |
| 6-10 m | 43 (41) | 0.95 | 0 | n/a |
| 10-20 m | 39 (36) | 0.95 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 1.00 |

### yoloe:yoloe-26l-seg.pt:crop nearany placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 1.00 [1.00 to 1.00] | 9 | 1.00 | 0.58 |
| box_1m_black | 11 (9) | 0.82 [0.60 to 1.00] | 11 | 1.00 | 0.31 |
| box_1m_grey | 9 (7) | 1.00 [1.00 to 1.00] | 10 | 1.00 | 0.49 |
| building_block | 18 (12) | 0.22 [0.00 to 0.45] | 6 | 1.00 | 0.17 |
| glass_pane_alpha20 | 9 (7) | 1.00 [1.00 to 1.00] | 10 | 1.00 | 0.23 |
| none | 0 (0) | n/a [n/a] | 14 | 1.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.95 [0.84 to 1.00] | 1 | 1.00 | 0.42 |
| wall_white_featureless | 16 (11) | 0.56 [0.31 to 0.83] | 1 | 1.00 | 0.31 |
| wire_1cm_axis_z | 22 (13) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.58 |
| wire_3cm_axis_z | 21 (15) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.49 |

### yoloe:yoloe-26l-seg.pt:crop nearany placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.54 | 0 | n/a |
| 3-6 m | 25 (23) | 0.76 | 0 | n/a |
| 6-10 m | 43 (41) | 0.91 | 0 | n/a |
| 10-20 m | 39 (36) | 0.95 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 1.00 |

### yoloe:yoloe-26s-seg.pt:crop near15 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.00 [0.00 to 0.00] | 11 | 0.00 | 0.50 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| building_block | 18 (12) | 0.06 [0.00 to 0.19] | 6 | 0.00 | 0.53 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.75 [0.53 to 0.94] | 1 | 0.00 | 0.88 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### yoloe:yoloe-26s-seg.pt:crop near15 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.12 | 0 | n/a |
| 3-6 m | 25 (23) | 0.16 | 0 | n/a |
| 6-10 m | 43 (41) | 0.09 | 0 | n/a |
| 10-20 m | 39 (36) | 0.05 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### yoloe:yoloe-26s-seg.pt:crop near15 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.00 [0.00 to 0.00] | 11 | 0.00 | 0.50 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| building_block | 18 (12) | 0.06 [0.00 to 0.19] | 6 | 0.00 | 0.53 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.50 [0.33 to 0.69] | 1 | 0.00 | 0.75 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### yoloe:yoloe-26s-seg.pt:crop near15 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.12 | 0 | n/a |
| 3-6 m | 25 (23) | 0.12 | 0 | n/a |
| 6-10 m | 43 (41) | 0.02 | 0 | n/a |
| 10-20 m | 39 (36) | 0.05 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### yoloe:yoloe-26s-seg.pt:crop near30 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.09 [0.00 to 0.25] | 11 | 0.00 | 0.55 |
| box_1m_grey | 9 (7) | 0.22 [0.00 to 0.44] | 10 | 0.00 | 0.61 |
| building_block | 18 (12) | 0.06 [0.00 to 0.19] | 6 | 0.00 | 0.53 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.75 [0.53 to 0.94] | 1 | 0.00 | 0.88 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### yoloe:yoloe-26s-seg.pt:crop near30 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.19 | 0 | n/a |
| 3-6 m | 25 (23) | 0.20 | 0 | n/a |
| 6-10 m | 43 (41) | 0.09 | 0 | n/a |
| 10-20 m | 39 (36) | 0.05 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### yoloe:yoloe-26s-seg.pt:crop near30 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.09 [0.00 to 0.25] | 11 | 0.00 | 0.55 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| building_block | 18 (12) | 0.06 [0.00 to 0.19] | 6 | 0.00 | 0.53 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.50 [0.33 to 0.69] | 1 | 0.00 | 0.75 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### yoloe:yoloe-26s-seg.pt:crop near30 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.15 | 0 | n/a |
| 3-6 m | 25 (23) | 0.12 | 0 | n/a |
| 6-10 m | 43 (41) | 0.02 | 0 | n/a |
| 10-20 m | 39 (36) | 0.05 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### yoloe:yoloe-26s-seg.pt:crop near8 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.00 [0.00 to 0.00] | 11 | 0.00 | 0.50 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| building_block | 18 (12) | 0.06 [0.00 to 0.19] | 6 | 0.00 | 0.53 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.56 [0.27 to 0.82] | 1 | 0.00 | 0.78 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### yoloe:yoloe-26s-seg.pt:crop near8 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.12 | 0 | n/a |
| 3-6 m | 25 (23) | 0.16 | 0 | n/a |
| 6-10 m | 43 (41) | 0.07 | 0 | n/a |
| 10-20 m | 39 (36) | 0.00 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### yoloe:yoloe-26s-seg.pt:crop near8 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.00 [0.00 to 0.00] | 11 | 0.00 | 0.50 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| building_block | 18 (12) | 0.06 [0.00 to 0.19] | 6 | 0.00 | 0.53 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.38 [0.20 to 0.57] | 1 | 0.00 | 0.69 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### yoloe:yoloe-26s-seg.pt:crop near8 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.12 | 0 | n/a |
| 3-6 m | 25 (23) | 0.12 | 0 | n/a |
| 6-10 m | 43 (41) | 0.02 | 0 | n/a |
| 10-20 m | 39 (36) | 0.00 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### yoloe:yoloe-26s-seg.pt:crop nearany all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 1.00 [1.00 to 1.00] | 9 | 1.00 | 0.79 |
| box_1m_black | 11 (9) | 0.91 [0.75 to 1.00] | 11 | 1.00 | 0.47 |
| box_1m_grey | 9 (7) | 1.00 [1.00 to 1.00] | 10 | 1.00 | 0.47 |
| building_block | 18 (12) | 0.06 [0.00 to 0.19] | 6 | 1.00 | 0.00 |
| glass_pane_alpha20 | 9 (7) | 1.00 [1.00 to 1.00] | 10 | 1.00 | 0.17 |
| none | 0 (0) | n/a [n/a] | 14 | 1.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.40 |
| wall_white_featureless | 16 (11) | 0.81 [0.62 to 1.00] | 1 | 1.00 | 0.00 |
| wire_1cm_axis_z | 22 (13) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.39 |
| wire_3cm_axis_z | 21 (15) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.45 |

### yoloe:yoloe-26s-seg.pt:crop nearany all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.62 | 0 | n/a |
| 3-6 m | 25 (23) | 0.80 | 0 | n/a |
| 6-10 m | 43 (41) | 0.93 | 0 | n/a |
| 10-20 m | 39 (36) | 0.92 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 1.00 |

### yoloe:yoloe-26s-seg.pt:crop nearany placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 1.00 [1.00 to 1.00] | 9 | 1.00 | 0.34 |
| box_1m_black | 11 (9) | 0.82 [0.60 to 1.00] | 11 | 1.00 | 0.44 |
| box_1m_grey | 9 (7) | 0.89 [0.57 to 1.00] | 10 | 1.00 | 0.29 |
| building_block | 18 (12) | 0.06 [0.00 to 0.19] | 6 | 1.00 | 0.02 |
| glass_pane_alpha20 | 9 (7) | 1.00 [1.00 to 1.00] | 10 | 0.90 | 0.32 |
| none | 0 (0) | n/a [n/a] | 14 | 0.93 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.81 [0.63 to 0.96] | 1 | 1.00 | 0.31 |
| wall_white_featureless | 16 (11) | 0.69 [0.47 to 0.89] | 1 | 1.00 | 0.53 |
| wire_1cm_axis_z | 22 (13) | 0.95 [0.85 to 1.00] | 1 | 1.00 | 0.37 |
| wire_3cm_axis_z | 21 (15) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.35 |

### yoloe:yoloe-26s-seg.pt:crop nearany placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.54 | 0 | n/a |
| 3-6 m | 25 (23) | 0.64 | 0 | n/a |
| 6-10 m | 43 (41) | 0.86 | 0 | n/a |
| 10-20 m | 39 (36) | 0.92 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.97 |

### yoloe:yoloe-26s-seg.pt:full near15 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.00 [0.00 to 0.00] | 11 | 0.00 | 0.50 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| building_block | 18 (12) | 0.78 [0.56 to 0.95] | 6 | 0.00 | 0.89 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.50 [0.27 to 0.71] | 1 | 0.00 | 0.75 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### yoloe:yoloe-26s-seg.pt:full near15 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.31 | 0 | n/a |
| 3-6 m | 25 (23) | 0.08 | 0 | n/a |
| 6-10 m | 43 (41) | 0.16 | 0 | n/a |
| 10-20 m | 39 (36) | 0.13 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### yoloe:yoloe-26s-seg.pt:full near15 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.00 [0.00 to 0.00] | 11 | 0.00 | 0.50 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| building_block | 18 (12) | 0.78 [0.56 to 0.95] | 6 | 0.00 | 0.89 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.50 [0.27 to 0.71] | 1 | 0.00 | 0.75 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### yoloe:yoloe-26s-seg.pt:full near15 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.31 | 0 | n/a |
| 3-6 m | 25 (23) | 0.08 | 0 | n/a |
| 6-10 m | 43 (41) | 0.16 | 0 | n/a |
| 10-20 m | 39 (36) | 0.13 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### yoloe:yoloe-26s-seg.pt:full near30 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.18 [0.00 to 0.31] | 11 | 0.00 | 0.59 |
| box_1m_grey | 9 (7) | 0.22 [0.00 to 0.44] | 10 | 0.00 | 0.61 |
| building_block | 18 (12) | 0.78 [0.56 to 0.95] | 6 | 0.00 | 0.89 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.50 [0.27 to 0.71] | 1 | 0.00 | 0.75 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### yoloe:yoloe-26s-seg.pt:full near30 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.42 | 0 | n/a |
| 3-6 m | 25 (23) | 0.12 | 0 | n/a |
| 6-10 m | 43 (41) | 0.16 | 0 | n/a |
| 10-20 m | 39 (36) | 0.13 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### yoloe:yoloe-26s-seg.pt:full near30 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.18 [0.00 to 0.31] | 11 | 0.00 | 0.59 |
| box_1m_grey | 9 (7) | 0.22 [0.00 to 0.44] | 10 | 0.00 | 0.61 |
| building_block | 18 (12) | 0.78 [0.56 to 0.95] | 6 | 0.00 | 0.89 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.50 [0.27 to 0.71] | 1 | 0.00 | 0.75 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### yoloe:yoloe-26s-seg.pt:full near30 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.42 | 0 | n/a |
| 3-6 m | 25 (23) | 0.12 | 0 | n/a |
| 6-10 m | 43 (41) | 0.16 | 0 | n/a |
| 10-20 m | 39 (36) | 0.13 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### yoloe:yoloe-26s-seg.pt:full near8 all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.00 [0.00 to 0.00] | 11 | 0.00 | 0.50 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| building_block | 18 (12) | 0.78 [0.56 to 0.95] | 6 | 0.00 | 0.89 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.31 [0.08 to 0.50] | 1 | 0.00 | 0.66 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### yoloe:yoloe-26s-seg.pt:full near8 all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.31 | 0 | n/a |
| 3-6 m | 25 (23) | 0.08 | 0 | n/a |
| 6-10 m | 43 (41) | 0.14 | 0 | n/a |
| 10-20 m | 39 (36) | 0.08 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### yoloe:yoloe-26s-seg.pt:full near8 placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.00 [0.00 to 0.00] | 11 | 0.00 | 0.50 |
| box_1m_grey | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| building_block | 18 (12) | 0.78 [0.56 to 0.95] | 6 | 0.00 | 0.89 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.31 [0.08 to 0.50] | 1 | 0.00 | 0.66 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### yoloe:yoloe-26s-seg.pt:full near8 placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.31 | 0 | n/a |
| 3-6 m | 25 (23) | 0.08 | 0 | n/a |
| 6-10 m | 43 (41) | 0.14 | 0 | n/a |
| 10-20 m | 39 (36) | 0.08 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### yoloe:yoloe-26s-seg.pt:full nearany all / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 1.00 [1.00 to 1.00] | 9 | 1.00 | 0.58 |
| box_1m_black | 11 (9) | 1.00 [1.00 to 1.00] | 11 | 1.00 | 0.35 |
| box_1m_grey | 9 (7) | 1.00 [1.00 to 1.00] | 10 | 1.00 | 0.36 |
| building_block | 18 (12) | 0.78 [0.56 to 0.95] | 6 | 1.00 | 0.11 |
| glass_pane_alpha20 | 9 (7) | 1.00 [1.00 to 1.00] | 10 | 1.00 | 0.45 |
| none | 0 (0) | n/a [n/a] | 14 | 1.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.44 |
| wall_white_featureless | 16 (11) | 0.75 [0.59 to 0.93] | 1 | 1.00 | 0.08 |
| wire_1cm_axis_z | 22 (13) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.49 |
| wire_3cm_axis_z | 21 (15) | 1.00 [1.00 to 1.00] | 1 | 1.00 | 0.65 |

### yoloe:yoloe-26s-seg.pt:full nearany all / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.88 | 0 | n/a |
| 3-6 m | 25 (23) | 0.80 | 0 | n/a |
| 6-10 m | 43 (41) | 1.00 | 0 | n/a |
| 10-20 m | 39 (36) | 1.00 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 1.00 |

### yoloe:yoloe-26s-seg.pt:full nearany placed / both: by obstacle type

| Obstacle | n_pos (flights) | recall [95% CI] | n_neg | FPR | AUROC vs all negatives |
|---|---|---|---|---|---|
| ball_20cm_red | 6 (4) | 0.00 [0.00 to 0.00] | 9 | 0.00 | 0.50 |
| box_1m_black | 11 (9) | 0.36 [0.11 to 0.60] | 11 | 0.00 | 0.68 |
| box_1m_grey | 9 (7) | 0.22 [0.00 to 0.44] | 10 | 0.00 | 0.61 |
| building_block | 18 (12) | 0.78 [0.56 to 0.95] | 6 | 0.00 | 0.89 |
| glass_pane_alpha20 | 9 (7) | 0.00 [0.00 to 0.00] | 10 | 0.00 | 0.50 |
| none | 0 (0) | n/a [n/a] | 14 | 0.00 | n/a |
| pole_10cm_axis_z | 21 (17) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wall_white_featureless | 16 (11) | 0.50 [0.27 to 0.71] | 1 | 0.00 | 0.75 |
| wire_1cm_axis_z | 22 (13) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |
| wire_3cm_axis_z | 21 (15) | 0.00 [0.00 to 0.00] | 1 | 0.00 | 0.50 |

### yoloe:yoloe-26s-seg.pt:full nearany placed / both: by distance of the nearest true surface

| Distance | n_pos (flights) | recall | n_neg | FPR |
|---|---|---|---|---|
| 0-3 m | 26 (26) | 0.42 | 0 | n/a |
| 3-6 m | 25 (23) | 0.16 | 0 | n/a |
| 6-10 m | 43 (41) | 0.19 | 0 | n/a |
| 10-20 m | 39 (36) | 0.13 | 0 | n/a |
| >20 m | 0 (0) | n/a | 64 | 0.00 |

### Ground-truth check: metadata vs segmentation, 'obstacle in window and closer than 15 m'

| Obstacle | both | metadata only | segmentation only | neither | no metadata |
|---|---|---|---|---|---|
| ball_20cm_red | 6 | 0 | 0 | 19 | 0 |
| box_1m_black | 11 | 0 | 0 | 14 | 0 |
| box_1m_grey | 9 | 0 | 0 | 16 | 0 |
| building_block | 15 | 7 | 3 | 0 | 0 |
| glass_pane_alpha20 | 0 | 9 | 0 | 16 | 0 |
| pole_10cm_axis_z | 21 | 0 | 0 | 4 | 0 |
| wall_white_featureless | 16 | 0 | 0 | 9 | 0 |
| wire_1cm_axis_z | 21 | 0 | 1 | 3 | 0 |
| wire_3cm_axis_z | 21 | 0 | 0 | 4 | 0 |

Glass uses the metadata label (its segmentation is see-through). A large 'metadata only' count on another type means its segmentation is see-through too, or its half-width in `HALF_WIDTH_M` is wrong.

### On the fast stack's misses (L1 at d_safe 8 m): the frames a good gate would ask about

| Model / condition | missed frames (flights) | recall at 0 [95% CI] | FPR at 0 | AUROC | recall / FPR at the val-tuned cut |
|---|---|---|---|---|---|
| Qwen/Qwen3-VL-2B-Instruct / both | 48 (38) | 0.40 [0.26 to 0.52] | 0.06 | 0.78 | 0.25 / 0.03 |
| Qwen/Qwen3-VL-8B-Instruct / both | 48 (38) | 0.17 [0.06 to 0.29] | 0.00 | 0.88 | 0.69 / 0.08 |
| ultralytics_api:vlm-2b:crop near15 all / both | 48 (38) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| ultralytics_api:vlm-2b:crop near15 placed / both | 48 (38) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| ultralytics_api:vlm-2b:crop near30 all / both | 48 (38) | 0.10 [0.02 to 0.20] | 0.00 | 0.55 | 0.10 / 0.00 |
| ultralytics_api:vlm-2b:crop near30 placed / both | 48 (38) | 0.10 [0.02 to 0.20] | 0.00 | 0.55 | 0.10 / 0.00 |
| ultralytics_api:vlm-2b:crop near8 all / both | 48 (38) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| ultralytics_api:vlm-2b:crop near8 placed / both | 48 (38) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| ultralytics_api:vlm-2b:crop nearany all / both | 48 (38) | 1.00 [1.00 to 1.00] | 1.00 | 0.50 | 0.00 / 0.00 |
| ultralytics_api:vlm-2b:crop nearany placed / both | 48 (38) | 1.00 [1.00 to 1.00] | 1.00 | 0.50 | 0.00 / 0.00 |
| ultralytics_api:vlm-4b:crop near15 all / both | 48 (38) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| ultralytics_api:vlm-4b:crop near15 placed / both | 48 (38) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| ultralytics_api:vlm-4b:crop near30 all / both | 48 (38) | 0.10 [0.02 to 0.20] | 0.00 | 0.55 | 0.10 / 0.00 |
| ultralytics_api:vlm-4b:crop near30 placed / both | 48 (38) | 0.08 [0.02 to 0.17] | 0.00 | 0.54 | 0.08 / 0.00 |
| ultralytics_api:vlm-4b:crop near8 all / both | 48 (38) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| ultralytics_api:vlm-4b:crop near8 placed / both | 48 (38) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| ultralytics_api:vlm-4b:crop nearany all / both | 48 (38) | 1.00 [1.00 to 1.00] | 1.00 | 0.50 | 0.00 / 0.00 |
| ultralytics_api:vlm-4b:crop nearany placed / both | 48 (38) | 1.00 [1.00 to 1.00] | 1.00 | 0.50 | 0.00 / 0.00 |
| yolo_world:yolov8l-worldv2.pt:crop near15 all / both | 48 (38) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| yolo_world:yolov8l-worldv2.pt:crop near15 placed / both | 48 (38) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| yolo_world:yolov8l-worldv2.pt:crop near30 all / both | 48 (38) | 0.06 [0.00 to 0.14] | 0.00 | 0.53 | 0.06 / 0.00 |
| yolo_world:yolov8l-worldv2.pt:crop near30 placed / both | 48 (38) | 0.02 [0.00 to 0.07] | 0.00 | 0.51 | 0.02 / 0.00 |
| yolo_world:yolov8l-worldv2.pt:crop near8 all / both | 48 (38) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| yolo_world:yolov8l-worldv2.pt:crop near8 placed / both | 48 (38) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| yolo_world:yolov8l-worldv2.pt:crop nearany all / both | 48 (38) | 0.98 [0.94 to 1.00] | 1.00 | 0.18 | 0.02 / 0.30 |
| yolo_world:yolov8l-worldv2.pt:crop nearany placed / both | 48 (38) | 0.77 [0.65 to 0.89] | 0.97 | 0.27 | 0.02 / 0.16 |
| yoloe:yoloe-26l-seg.pt:crop near15 all / both | 48 (38) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| yoloe:yoloe-26l-seg.pt:crop near15 placed / both | 48 (38) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| yoloe:yoloe-26l-seg.pt:crop near30 all / both | 48 (38) | 0.06 [0.00 to 0.14] | 0.00 | 0.53 | 0.06 / 0.00 |
| yoloe:yoloe-26l-seg.pt:crop near30 placed / both | 48 (38) | 0.02 [0.00 to 0.07] | 0.00 | 0.51 | 0.02 / 0.00 |
| yoloe:yoloe-26l-seg.pt:crop near8 all / both | 48 (38) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| yoloe:yoloe-26l-seg.pt:crop near8 placed / both | 48 (38) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| yoloe:yoloe-26l-seg.pt:crop nearany all / both | 48 (38) | 0.98 [0.94 to 1.00] | 1.00 | 0.29 | 0.00 / 0.00 |
| yoloe:yoloe-26l-seg.pt:crop nearany placed / both | 48 (38) | 0.94 [0.85 to 1.00] | 1.00 | 0.49 | 0.00 / 0.00 |
| yoloe:yoloe-26s-seg.pt:crop near15 all / both | 48 (38) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| yoloe:yoloe-26s-seg.pt:crop near15 placed / both | 48 (38) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| yoloe:yoloe-26s-seg.pt:crop near30 all / both | 48 (38) | 0.06 [0.00 to 0.14] | 0.00 | 0.53 | 0.06 / 0.00 |
| yoloe:yoloe-26s-seg.pt:crop near30 placed / both | 48 (38) | 0.02 [0.00 to 0.07] | 0.00 | 0.51 | 0.02 / 0.00 |
| yoloe:yoloe-26s-seg.pt:crop near8 all / both | 48 (38) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| yoloe:yoloe-26s-seg.pt:crop near8 placed / both | 48 (38) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| yoloe:yoloe-26s-seg.pt:crop nearany all / both | 48 (38) | 0.98 [0.94 to 1.00] | 1.00 | 0.26 | 0.10 / 0.17 |
| yoloe:yoloe-26s-seg.pt:crop nearany placed / both | 48 (38) | 0.85 [0.74 to 0.95] | 0.97 | 0.30 | 0.00 / 0.03 |
| yoloe:yoloe-26s-seg.pt:full near15 all / both | 48 (38) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| yoloe:yoloe-26s-seg.pt:full near15 placed / both | 48 (38) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| yoloe:yoloe-26s-seg.pt:full near30 all / both | 48 (38) | 0.08 [0.02 to 0.16] | 0.00 | 0.54 | 0.08 / 0.00 |
| yoloe:yoloe-26s-seg.pt:full near30 placed / both | 48 (38) | 0.08 [0.02 to 0.16] | 0.00 | 0.54 | 0.08 / 0.00 |
| yoloe:yoloe-26s-seg.pt:full near8 all / both | 48 (38) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| yoloe:yoloe-26s-seg.pt:full near8 placed / both | 48 (38) | 0.00 [0.00 to 0.00] | 0.00 | 0.50 | 0.00 / 0.00 |
| yoloe:yoloe-26s-seg.pt:full nearany all / both | 48 (38) | 1.00 [1.00 to 1.00] | 1.00 | 0.46 | 0.10 / 0.12 |
| yoloe:yoloe-26s-seg.pt:full nearany placed / both | 48 (38) | 0.12 [0.04 to 0.23] | 0.00 | 0.56 | 0.12 / 0.00 |

**Qwen/Qwen3-VL-8B-Instruct / both** (best AUROC on misses): recall at 0 by obstacle type among the missed frames

| Obstacle | missed frames (flights) | VLM recall |
|---|---|---|
| ball_20cm_red | 1 (1) | 0.00 |
| box_1m_black | 7 (6) | 0.00 |
| box_1m_grey | 4 (3) | 0.00 |
| glass_pane_alpha20 | 1 (1) | 0.00 |
| pole_10cm_axis_z | 10 (9) | 0.40 |
| wire_1cm_axis_z | 13 (9) | 0.15 |
| wire_3cm_axis_z | 12 (9) | 0.17 |
