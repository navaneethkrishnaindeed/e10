# Frozen decisions

Do not reopen these unless the user explicitly asks.

## Product

- Indoor **2 m** air-rifle *training* presenter, default **40 s** interval (pot adjustable ~20–60 s).
- Independent of cameras/scoring. The **cam is a 3-lobe mechanical index disc**, not a camera.
- Budget ~₹10k, India COTS, reliability over min-cost.
- Printer: Ender-class **220×220×250 mm**, default **PETG**.

## Transport (Option B)

- Dual ISO 2784 tractor: 120 mm web, Ø4.0 holes, 12.7 mm pitch, 6 mm from edge, 12 pins/sprocket, 108 mm row span.
- Advance **4 pitches = 50.8 mm** = 120° on a 12-pin hub = 3-lobe cam.
- Steel Ø3×10 dowels, 5 mm protrusion; hub OD 45 mm so paper sits on pins (pitch Ø 48.511 mm).
- **Rejected:** friction pinch only; printed gear teeth on the sprocket; second take-up motor; ESP32/stepper counting.

## Drive

- 37 mm 12 V metal-gear DC, ≥5 kg·cm, 6 mm D-shaft → printed `shaft_coupling_6_8` → 8 mm tractor shaft.
- Take-up: printed 16T GT2 pulleys 1:1 + **felt slip clutch** + M4 nylock (not meshing gears).
- Supply: felt drag brake.

## Electronics

- CMOS **555** interval + **CD4013** run latch + MOSFET. Cam KW11 pulse resets the latch (AC-coupled so a held switch cannot deadlock).
- No microcontroller. Schematics in `electronics/`.

## Frame / trap

- Side plates 200×200×6. Three M4 spacers (no rod through the window).
- Window 80×80, centre Z=140. Shafts: supply (48,42), tractor (138,48), take-up (170,34), idler (188,188).
- Trap: 4 mm mild steel, 130 mm wide (inside 150 mm bay), **35°**, top leans back (assembly `Ry(-TRAP_ANGLE_DEG)`), 3 mm rubber, printed hopper + chute + drawer.

## Target

- ISSF 6.1 mm black, 0.5 mm white knockout. Artwork in `target/`.
