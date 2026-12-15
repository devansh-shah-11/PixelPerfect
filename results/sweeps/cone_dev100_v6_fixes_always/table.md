backend airsim, fast stack da2, delay 1.0 s, split test

Judge: qwen3-vl-8b-probe-L-18

| Policy | flights | crash rate [95% CI] | crashes/km | success | calls/flight | query rate | mission time (s) | safety retained, reference = 1 [95% CI] |
|---|---|---|---|---|---|---|---|---|
| always | 100 | 0.06 [0.03 to 0.12] | 0.67 | 0.87 | 31.0 | 0.101 | 61.9 | n/a |

Outcome of every flight (the crash rate alone hides flights that never land):

| Policy | landed | crashed | left_area | lost | timeout |
|---|---|---|---|---|---|
| always | 87 | 6 | 0 | 7 | 0 |
