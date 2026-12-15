backend airsim, fast stack da2, delay 1.0 s, split test

Judge: qwen3-vl-8b-probe-L-18

| Policy | flights | crash rate [95% CI] | crashes/km | success | calls/flight | query rate | mission time (s) | safety retained, reference = 1 [95% CI] |
|---|---|---|---|---|---|---|---|---|
| always | 100 | 0.10 [0.06 to 0.17] | 1.14 | 0.87 | 28.6 | 0.101 | 56.8 | n/a |
| never | 100 | 0.63 [0.53 to 0.72] | 16.60 | 0.37 | 0.0 | 0.000 | 8.1 | n/a |

Outcome of every flight (the crash rate alone hides flights that never land):

| Policy | landed | crashed | left_area | lost | timeout |
|---|---|---|---|---|---|
| always | 87 | 10 | 0 | 3 | 0 |
| never | 37 | 63 | 0 | 0 | 0 |
