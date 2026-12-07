# Stage B — Paper transport architecture

## Requirement recap

- One predetermined paper increment per cycle.
- Repeatable stop position.
- Alignment and anti-skew without depending only on rubber-on-paper friction.
- Easy roll change.
- Home-workshop, 3D-printed structure, 220 × 220 × 250 mm printer bed.
- Electronics: timer, not a microcontroller.

## Option A — Friction pinch rollers + timed DC

Two rubber rollers, motor on for a fixed time.

| | |
|---|---|
| Reliability | Poor. Diameter, humidity, and wrap change the feed length. |
| Alignment | Skews as soon as one side slips. |
| Complexity | Lowest. |
| Cost | Lowest. |
| Maintenance | Clean rollers; replace rubber. |
| Verdict | **Rejected.** Violates the “not exclusively friction” requirement and will not hold a 6.1 mm aiming mark in the window. |

## Option B — Dual ISO tractor + geared DC + cam index (selected)

Two 12-pin sprockets on one 8 mm shaft. Steel dowel pins engage ISO 2784 holes on both margins. A 37 mm 12 V geared motor drives that shaft directly. A 3-lobe cam on the same shaft hits a roller microswitch every 120° (50.8 mm of paper). A 555 waits 40 s, then the latch runs the motor until the cam pulse.

```
Supply roll  --guides-->  dual sprockets  -->  front window  -->  take-up (slip clutch)
                              ^                      ^
                         geared DC + cam          presentation
```

| | |
|---|---|
| Reliability | High if pins are steel and both hole rows stay engaged. |
| Alignment | Hole rows lock lateral position and skew. |
| Complexity | Medium (cam, clutch, two sprockets). |
| Cost | Low–medium. |
| Maintenance | Replace felt, pins, bearings. No firmware. |
| Verdict | **Selected.** Matches the electronics constraint and the feed constraint. |

## Option C — Dual tractor + NEMA 17 stepper

Same paper path. Stepper counts 67 steps (or a microstep multiple) per 120°.

| | |
|---|---|
| Reliability | High. |
| Alignment | Same as B. |
| Complexity | Higher: driver, pulse generator, current setting. |
| Cost | Motor + driver + 12–24 V PSU. |
| Maintenance | Driver heat, lost steps if torque is short. |
| Verdict | **Not built.** Accurate, but it needs a pulse source the brief forbids (no ESP32, 555-class electronics). |

## Frozen mechanical concept (B)

1. **Supply** at the rear, 32 mm core, 90 mm max OD, felt drag brake so the roll cannot overrun.
2. **Rear paper guide** sets entry angle onto the sprockets.
3. **Tractor shaft** in the middle: two PETG hubs, 12 × 3 mm steel pins each, 108 mm apart. Paper wraps ~90–120° over the top.
4. **Front window** is a rectangular aperture in the front cover; the aiming mark sits in the geometric centre after each index.
5. **Take-up** at the front-bottom. Driven from the tractor shaft by a GT2 (or O-ring) loop and a **felt slip clutch** so take-up RPM can fall as the wound diameter grows.
6. **Cam** outside the left plate, three lobes, KW11-3Z roller lever. Dwell (stop) is in the valley; the lobe trailing edge issues a reset pulse through a capacitor so a held switch cannot deadlock the latch.
7. **Motor** outside the right plate, 6 mm D-shaft to 8 mm tractor shaft via a printed clamp coupling.

### Why 50.8 mm

Four hole pitches. A 4.5 mm pellet hole cannot overlap the next 6.1 mm black. Integer hole count means the cam and the print repeat stay locked.

Cam lobe count on the 12-pin sprocket (design-time, swap `CAM_LOBES` in `cad/cq/params.py` and reprint the cam):

| Lobes | Shaft rotation | Paper advance |
|---:|---:|---:|
| 2 | 180° | 76.2 mm |
| 3 | 120° | 50.8 mm (default) |
| 4 | 90° | 38.1 mm |

### Why not printed gear teeth on the sprocket

Printed pins wear barrel-shaped and then tear holes. Steel dowels in a PETG hub are replaceable.

### Why a slip clutch, not a second motor

A second motor needs a second driver and tension control. A felt clutch is one nylock nut.

## Operating sequence

1. Load supply roll on rear hubs. Route paper over sprockets so both hole rows sit on pins. Tape or wrap onto the take-up core.
2. Align using the rear guide and the sprocket pins (the pins are the alignment).
3. START: 555 begins the wait (yellow LED).
4. After the pot-set interval (default 40 s), the 555 falling edge sets the run latch. Motor ON (red LED).
5. Paper advances 50.8 mm. Cam pulse resets the latch. Motor OFF.
6. The same pulse retriggers the 555. Cycle repeats until PAUSE.
7. MANUAL ADVANCE sets the run latch immediately (one increment).
