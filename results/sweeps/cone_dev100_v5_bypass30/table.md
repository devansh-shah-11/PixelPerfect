backend airsim, fast stack da2, delay 1.0 s, split test

Judge: qwen3-vl-8b-probe-L-18

| Policy | flights | crash rate [95% CI] | crashes/km | success | calls/flight | query rate | mission time (s) | safety retained, reference = 1 [95% CI] |
|---|---|---|---|---|---|---|---|---|
| always | 100 | 0.10 [0.06 to 0.17] | 1.09 | 0.78 | 30.1 | 0.098 | 60.6 | n/a |
| gate_mlp | 100 | 0.14 [0.09 to 0.22] | 1.56 | 0.78 | 18.0 | 0.060 | 47.9 | n/a |
| oracle | 100 | 0.02 [0.01 to 0.07] | 0.27 | 0.95 | 2.6 | 0.012 | 24.2 | n/a |

Outcome of every flight (the crash rate alone hides flights that never land):

| Policy | landed | crashed | left_area | lost | timeout |
|---|---|---|---|---|---|
| always | 78 | 10 | 0 | 12 | 0 |
| gate_mlp | 78 | 14 | 0 | 8 | 0 |
| oracle | 95 | 2 | 0 | 3 | 0 |
