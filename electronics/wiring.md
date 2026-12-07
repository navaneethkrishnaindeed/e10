# Wiring

All returns to the 12 V adapter negative after D1. Keep motor wires twisted. Cam-switch wires are signal; do not run them parallel to the motor pair for more than 50 mm without a twist.

## Connector map

| Node | Colour suggestion | Goes to |
|---|---|---|
| 12V | red | adapter +, F1, then D1 cathode is the 12V rail |
| GND | black | adapter − |
| M+ | orange | motor + (gearbox red) |
| M− | brown | MOSFET drain; source to GND; flyback D3 cathode to 12V, anode to drain |
| CAM-COM | grey | KW11 COM |
| CAM-NO | white | KW11 NO, other side to C2 |
| START | blue | SPST toggle: open = run, closed to GND = PAUSE on pin 4 and CD4013 CLR |
| ADV | violet | momentary NO to 12V through 10 kΩ into CD4013 SET |

## TLC555 (DIP8)

| Pin | Name | Wiring |
|---|---|---|
| 1 | GND | GND |
| 2 | /TRIG | pull-up 10 kΩ to 12V; C3 100 nF from cam pulse and from START release; active low |
| 3 | OUT | yellow LED + 2.2 kΩ to GND; C4 100 nF to CD4013 SET (series) |
| 4 | /RESET | 10 kΩ to 12V; PAUSE switch shorts to GND |
| 5 | CONT | 10 nF to GND |
| 6 | THR | joined to pin 7, to C1, to R1 |
| 7 | DIS | R1 then RV1 to 12V |
| 8 | VCC | 12V |

C1 negative to GND.

## CD4013 (DIP14) — use FF1 only

| Pin | Name | Wiring |
|---|---|---|
| 1 | Q | MOSFET gate via 100 Ω; red LED + 2.2 kΩ to GND |
| 2 | /Q | unused or tie 10 kΩ |
| 3 | CLK | GND (we use SET/RESET) |
| 4 | RESET | cam pulse (C2 from KW11-NO, R9 10 kΩ to GND) |
| 5 | DATA | GND |
| 6 | SET | 555 falling edge (C4) + MANUAL ADVANCE |
| 7 | VSS | GND |
| 8–13 | FF2 | tie CLK/DATA/SET/RESET of unused FF to GND |
| 14 | VDD | 12V |

## MOSFET

IRLZ44N: gate as above, source GND, drain motor negative. Tab may be 12 V-referred on some packages — insulate from the PETG box.

## LED panel

| LED | Series R | Drive |
|---|---|---|
| Green POWER | 2.2 kΩ | 12V to GND |
| Yellow WAIT | 2.2 kΩ | 555 pin 3 |
| Red ADV | 2.2 kΩ | CD4013 Q |

## Cam switch

KW11-3Z roller lever. COM and NO only. Mount so the roller is in a **valley** (switch released) when the target is in the window. The lobe must **click** once per 120°.

## First power-up (no paper)

1. PAUSE. Plug in. Green on, motor off.
2. START. Yellow on, motor off.
3. MANUAL ADVANCE. Motor runs until you turn the cam by hand through one lobe, then stops. If it never stops, RESET pulse is missing (C2, switch polarity).
4. If it never starts, SET pulse is missing (C4).
