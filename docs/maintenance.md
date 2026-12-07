# Maintenance

Unplug 12 V before opening the covers.

## Each session

- Visual: both hole rows on pins, no torn margin.
- Listen: gearbox should not grind. A single cam click per advance is normal.
- If the aiming mark walks out of the window, re-time the cam (`docs/assembly.md` §8).

## Every ~1 000 advances (one full 50 m roll)

- Blow dust off sprockets and the window.
- Inspect Ø3 mm pins. Replace any bent pin; do not file a hook onto the paper side.
- Check 608ZZ for grit. A drop of light machine oil on the shield is enough; do not soak printed parts in solvent.
- Felt clutch: if take-up is slack, tighten the nylock a quarter turn. If holes ovalise, loosen.
- Felt drag brake: replace if glazed.

## PETG wear parts (reprint)

| Part | Symptom |
|---|---|
| sprocket_hub | Pin holes wallowed; replace hub, reuse pins if straight |
| cam_disc | Lobe flattened; reprint, re-time |
| shaft_coupling_6_8 | Cracked clamp; reprint, check motor alignment |
| pulley_16t_gt2 | Teeth skipped; reprint or buy aluminium 16T |

## Electronics

- 555 interval drift: electrolytic ageing. Recalibrate the panel marks with a stopwatch. Replace C1 if T changes more than 20 % at a fixed pot setting.
- Motor MOSFET: if it is too hot to touch after ten consecutive advances, check stall (jammed paper) and the flyback diode.
- Cam switch: KW11 is cheap; replace if it double-pulses (motor shorts-steps).

## Paper jams

PAUSE. Do not reverse the motor by swapping leads while paper is on the pins — that will tear the margin. Lift the web off the pins, wind slack onto supply, re-seat.

## Storage

Release clutch nylock so felt does not take a set. Remove paper if humidity is high (80 GSM cockles).
