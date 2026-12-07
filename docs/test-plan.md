# Stage E — Non-projectile bench tests

No pellets. No compressed air. Paper and timer only.

## Equipment

Stopwatch, steel ruler (0.5 mm), marker, 100-target punched strip or a 9.5 in fanfold leader, IR thermometer or thermocouple tape, this log (`docs/test-log.md`).

## Tests and acceptance

| ID | Test | Method | Pass |
|---|---|---|---|
| T1 | Single increment | MANUAL ADVANCE, measure hole count and window centre | Exactly 4 holes (50.8 ± 1.0 mm); black centred in window ±2 mm |
| T2 | Repeat feed | 100 consecutive MANUAL or timed advances | No missed holes; cumulative error ≤ 4 mm over 100 cycles (≤ 0.04 mm/cycle average) |
| T3 | Timing | Pot at the 40 s mark, 10 cycles, stopwatch edge-to-edge of motor-on | Mean 36–44 s (±10 %). Record min/max |
| T4 | Timing range | Pot ends | Tmin 8–15 s, Tmax ≥ 90 s (or as marked if you calibrated a shorter cap) |
| T5 | Skew | Draw a pencil line along one hole row for 500 mm of paper | Hole-row wander ≤ 1 mm vs plate edge |
| T6 | Feed consistency | Measure 10 successive increments | σ ≤ 1 mm, no increment outside 50.8 ± 2 mm |
| T7 | Motor heating | 30 min timed operation, 40 s interval | Gearbox case ≤ 55 °C; MOSFET ≤ 70 °C |
| T8 | Gear / pin wear | After T2+T7, inspect pins and cam | No bent pins; cam lobe still lifts the switch |
| T9 | Tear | Clutch at operating tightness, 50 advances | No torn or oval holes |
| T10 | Over-clutch | Tighten nylock until it tears, then back off | Record the “too tight” position; operating point is ≥ 1/2 turn looser |
| T11 | Roll swap | Timed change of supply roll | ≤ 3 min, no tools except optional hex key |
| T12 | Pause / start | PAUSE mid-wait, wait 10 s, START | No motor pulse until a full interval (or until MANUAL) |
| T13 | Manual vs auto | MANUAL during wait | One increment, timer restarts |
| T14 | Long duration | 2 h timed run | T1 still true at the end; no belt walk-off |
| T15 | Jam behaviour | Hold paper (gloved) to stall for 2 s, then PAUSE | Fuse or MOSFET survives; no melted PETG. Then clear jam per maintenance |

## Failures to record

Date, ID, what you saw, suspected cause, change made, retest result. Revise `cad/cq/params.py` or the cam clocking before reprinting a pile of plates.
