backend airsim, fast stack da2, delay 1.0 s, split val

Judge: qwen3-vl-8b-probe-L-18

| Policy | flights | crash rate [95% CI] | crashes/km | success | calls/flight | query rate | mission time (s) | safety retained, oracle = 1 [95% CI] |
|---|---|---|---|---|---|---|---|---|
| always | 40 | 0.15 [0.07 to 0.29] | 1.55 | 0.57 | 31.9 | 0.099 | 64.2 | 0.86 [0.63 to 1.11] |
| gate_mlp | 40 | 0.15 [0.07 to 0.29] | 1.76 | 0.70 | 17.1 | 0.062 | 44.7 | 0.86 [0.62 to 1.11] |
| never | 40 | 0.62 [0.47 to 0.76] | 17.68 | 0.38 | 0.0 | 0.000 | 7.6 | 0.00 [0.00 to 0.00] |
| oracle | 40 | 0.07 [0.03 to 0.20] | 1.03 | 0.85 | 2.4 | 0.011 | 23.3 | 1.00 [1.00 to 1.00] |

Outcome of every flight (the crash rate alone hides flights that never land):

| Policy | landed | crashed | left_area | lost | timeout |
|---|---|---|---|---|---|
| always | 23 | 6 | 0 | 11 | 0 |
| gate_mlp | 28 | 6 | 0 | 6 | 0 |
| never | 15 | 25 | 0 | 0 | 0 |
| oracle | 34 | 3 | 0 | 3 | 0 |
