# Control circuit

12 V DC only. No microcontroller, no radio, no display.

## Block diagram

```
12 V adapter --fuse--reverse diode--+---- TLC555 monostable (RV1 = interval)
                                    |         | timeout (falling edge)
                                    |         v
                                    |    CD4013 FF1  SET  ---- MANUAL ADVANCE (NO, momentary)
                                    |         | Q
                                    |         +--> red LED (advancing)
                                    |         +--> MOSFET gate (motor)
                                    |         |
                                    |    RESET <---- cam switch pulse (C2 differentiator)
                                    |
                                    +---- yellow LED from 555 output (waiting)
                                    +---- green LED (power)
                                    +---- START/PAUSE (PAUSE = 555 /RESET held low + FF cleared)
```

## How one cycle works

1. START released from PAUSE: 555 is triggered (C3 power-up/trigger network) and OUTPUT goes high for T seconds (yellow on).
2. OUTPUT falling edge, via C4, sets CD4013 Q high. MOSFET on. Motor runs (red on).
3. Cam lobe hits KW11. The NO contact closes. C2 (100 nF) + R9 (10 kΩ) make a ~1 ms pulse into CD4013 RESET — even if the switch stays closed, RESET is not held.
4. The same pulse triggers the 555 again (pin 2, active low, via D2 so the set pulse does not fight RESET).
5. Motor off. Wait T. Repeat.

MANUAL ADVANCE: momentary to CD4013 SET (and a diode into 555 reset so the wait restarts after the move).

PAUSE: 555 pin 4 (/RESET) held low, CD4013 CLR held low. Motor cannot run.

## Why not a ready-made 555 relay module

Those modules delay-on or delay-off. They have no cam RESET input. Using one as the motor switch would either time the *move* (slip) or never stop on the lobe.

## Protection

- F1 1 A or 2 A slow-blow in the 12 V feed.
- D1 1N5819 reverse-polarity.
- D3 1N5819 flyback across the motor.
- C5 1000 µF / 25 V on the 12 V rail.
- C6 100 nF at the 555 pins 1–8.
- R10 100 Ω gate resistor, R11 10 kΩ gate pulldown.
- MOSFET IRLZ44N (or IRLZ34N, or IRLZ44 equivalent logic-level ≥ 5 A).
- Optional: 18 V TVS across 12 V.

## Power

| State | Current (typ.) |
|---|---:|
| Waiting | 40–80 mA (LEDs + 555) |
| Advancing | 0.2–0.5 A (motor rated); stall 1–2 A |
| PSU | 12 V 2 A adapter |

## Component list (control)

See `electronics/bom.csv` and `bom/BOM.md` section Electronics.
