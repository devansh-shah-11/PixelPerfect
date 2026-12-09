backend airsim, fast stack da2, delay 1.0 s, split val

Judge: qwen3-vl-8b-probe-L-9

| Policy | flights | crash rate [95% CI] | crashes/km | success | calls/flight | query rate | mission time (s) | safety retained, oracle = 1 [95% CI] |
|---|---|---|---|---|---|---|---|---|
| always | 40 | 0.07 [0.03 to 0.20] | 0.87 | 0.78 | 27.2 | 0.099 | 54.7 | 1.16 [0.89 to 1.53] |
| gate_mlp | 40 | 0.25 [0.14 to 0.40] | 3.29 | 0.65 | 14.1 | 0.059 | 37.8 | 0.79 [0.45 to 1.20] |
| never | 40 | 0.62 [0.47 to 0.76] | 17.68 | 0.38 | 0.0 | 0.000 | 7.6 | 0.00 [0.00 to 0.00] |
| oracle | 40 | 0.15 [0.07 to 0.29] | 1.99 | 0.80 | 3.0 | 0.014 | 24.9 | 1.00 [1.00 to 1.00] |

Outcome of every flight (the crash rate alone hides flights that never land):

| Policy | landed | crashed | left_area | lost | timeout |
|---|---|---|---|---|---|
| always | 31 | 3 | 0 | 6 | 0 |
| gate_mlp | 26 | 10 | 0 | 4 | 0 |
| never | 15 | 25 | 0 | 0 | 0 |
| oracle | 32 | 6 | 0 | 2 | 0 |
