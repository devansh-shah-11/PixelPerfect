backend airsim, fast stack da2, delay 1.0 s, split test

Judge: qwen3-vl-8b-probe-L-9

| Policy | flights | crash rate [95% CI] | crashes/km | success | calls/flight | query rate | mission time (s) | safety retained, oracle = 1 [95% CI] |
|---|---|---|---|---|---|---|---|---|
| always | 100 | 0.16 [0.10 to 0.24] | 1.99 | 0.67 | 24.8 | 0.099 | 49.7 | 0.96 [0.76 to 1.19] |
| gate_mlp | 100 | 0.29 [0.21 to 0.39] | 4.05 | 0.63 | 13.5 | 0.061 | 35.5 | 0.68 [0.49 to 0.88] |
| never | 100 | 0.61 [0.51 to 0.70] | 15.46 | 0.38 | 0.0 | 0.000 | 8.7 | 0.00 [0.00 to 0.00] |
| oracle | 100 | 0.14 [0.09 to 0.22] | 2.00 | 0.84 | 2.9 | 0.014 | 22.8 | 1.00 [1.00 to 1.00] |

Outcome of every flight (the crash rate alone hides flights that never land):

| Policy | landed | crashed | left_area | lost | timeout |
|---|---|---|---|---|---|
| always | 67 | 16 | 0 | 17 | 0 |
| gate_mlp | 63 | 29 | 0 | 8 | 0 |
| never | 38 | 61 | 0 | 1 | 0 |
| oracle | 84 | 14 | 0 | 2 | 0 |
