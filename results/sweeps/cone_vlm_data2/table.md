backend airsim, fast stack da2, delay 1.0 s, split train

Judge: qwen3-vl-8b

| Policy | flights | crash rate [95% CI] | crashes/km | success | calls/flight | query rate | mission time (s) | safety retained, reference = 1 [95% CI] |
|---|---|---|---|---|---|---|---|---|
| always | 120 | 0.36 [0.28 to 0.45] | 4.25 | 0.48 | 32.4 | 0.098 | 65.3 | n/a |
| never | 120 | 0.78 [0.70 to 0.85] | 27.69 | 0.21 | 0.0 | 0.000 | 6.2 | n/a |

Outcome of every flight (the crash rate alone hides flights that never land):

| Policy | landed | crashed | left_area | lost | timeout |
|---|---|---|---|---|---|
| always | 58 | 43 | 0 | 18 | 1 |
| never | 25 | 94 | 0 | 1 | 0 |
