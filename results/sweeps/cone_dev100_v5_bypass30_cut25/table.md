backend airsim, fast stack da2, delay 1.0 s, split test

Judge: qwen3-vl-8b-probe-L-18

| Policy | flights | crash rate [95% CI] | crashes/km | success | calls/flight | query rate | mission time (s) | safety retained, reference = 1 [95% CI] |
|---|---|---|---|---|---|---|---|---|
| gate_mlp | 100 | 0.16 [0.10 to 0.24] | 1.75 | 0.75 | 19.0 | 0.061 | 50.2 | n/a |

Outcome of every flight (the crash rate alone hides flights that never land):

| Policy | landed | crashed | left_area | lost | timeout |
|---|---|---|---|---|---|
| gate_mlp | 75 | 16 | 0 | 9 | 0 |
