backend airsim, fast stack da2, delay 1.0 s, split test

Judge: qwen3-vl-8b-probe-L-18

| Policy | flights | crash rate [95% CI] | crashes/km | success | calls/flight | query rate | mission time (s) | safety retained, reference = 1 [95% CI] |
|---|---|---|---|---|---|---|---|---|
| gate_mlp | 100 | 0.09 [0.05 to 0.16] | 1.08 | 0.85 | 17.1 | 0.061 | 45.0 | n/a |
| random | 100 | 0.06 [0.03 to 0.12] | 0.68 | 0.88 | 19.6 | 0.065 | 49.7 | n/a |

Outcome of every flight (the crash rate alone hides flights that never land):

| Policy | landed | crashed | left_area | lost | timeout |
|---|---|---|---|---|---|
| gate_mlp | 85 | 9 | 0 | 6 | 0 |
| random | 88 | 6 | 0 | 6 | 0 |
