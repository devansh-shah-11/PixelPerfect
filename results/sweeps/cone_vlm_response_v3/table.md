backend airsim, fast stack da2, delay 1.0 s, split val

Judge: qwen3-vl-8b

| Policy | flights | crash rate [95% CI] | crashes/km | success | calls/flight | query rate | mission time (s) | safety retained, oracle = 1 [95% CI] |
|---|---|---|---|---|---|---|---|---|
| always | 40 | 0.33 [0.20 to 0.48] | 3.67 | 0.45 | 34.7 | 0.098 | 70.2 | 0.60 [0.17 to 0.94] |
| gate_mlp | 40 | 0.15 [0.07 to 0.29] | 1.68 | 0.70 | 19.1 | 0.057 | 52.5 | 0.95 [0.63 to 1.28] |
| never | 40 | 0.62 [0.47 to 0.76] | 17.68 | 0.38 | 0.0 | 0.000 | 7.6 | 0.00 [0.00 to 0.00] |
| oracle | 40 | 0.12 [0.05 to 0.26] | 1.72 | 0.80 | 2.4 | 0.012 | 23.5 | 1.00 [1.00 to 1.00] |

Outcome of every flight (the crash rate alone hides flights that never land):

| Policy | landed | crashed | left_area | lost | timeout |
|---|---|---|---|---|---|
| always | 18 | 13 | 0 | 7 | 2 |
| gate_mlp | 28 | 6 | 0 | 6 | 0 |
| never | 15 | 25 | 0 | 0 | 0 |
| oracle | 32 | 5 | 0 | 3 | 0 |
