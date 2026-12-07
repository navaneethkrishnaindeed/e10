# 555 timing

Monostable: \(T = 1.1\,RC\).

| Ref | Value | Role |
|---|---|---|
| C1 | 47 µF, ≥16 V, low-leakage electrolytic (or 47 µF film if you can find it) | Timing capacitor |
| R1 | 220 kΩ | Minimum-period stopper |
| RV1 | 2 MΩ linear **panel** potentiometer | Interval, no circuit change |

| Pot | R total | T |
|---|---:|---:|
| 0 % | 220 kΩ | 11.4 s |
| ~28 % | 773 kΩ | **40 s default** |
| 100 % | 2.22 MΩ | 115 s |

Use **TLC555 / LMC555 / ICM7555**, not a bipolar NE555. Leakage on C1 with a bipolar 555 will stretch and wander the 40 s delay.

After assembly, mark the lid: 20 s / 40 s / 60 s from a stopwatch at T3 in the test plan. Do not trust the calculated percentage until that calibration — C1 is ±20 %.
