backend raycast, fast stack blind, delay 1.0 s, split test

Judge: surrogate VLM

| Policy | flights | crash rate [95% CI] | crashes/km | success | calls/flight | query rate | mission time (s) | safety retained, reference = 1 [95% CI] |
|---|---|---|---|---|---|---|---|---|
| always | 100 | 0.03 [0.01 to 0.08] | 0.35 | 0.95 | 27.6 | 0.099 | 55.4 | n/a |
| oracle | 100 | 0.07 [0.03 to 0.14] | 1.12 | 0.93 | 1.1 | 0.007 | 17.6 | n/a |

Outcome of every flight (the crash rate alone hides flights that never land):

| Policy | landed | crashed | left_area | lost | timeout |
|---|---|---|---|---|---|
| always | 95 | 3 | 0 | 2 | 0 |
| oracle | 93 | 7 | 0 | 0 | 0 |
