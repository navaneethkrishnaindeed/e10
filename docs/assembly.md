# Assembly instructions

Work on a clear bench. Millimetres throughout. Fit the steel trap plate **before** any live fire. See `docs/trap.md`.

## 1. Print and clean

Print the list in `docs/printed-parts.md`. Tap M3 holes with an M3 tap where screws thread into plastic (motor mount, set screws can self-tap once). Ream shaft bores to 8.1 mm. Press Ø3 mm dowels into each sprocket hub until they protrude 5 mm past the Ø45 hub. Both sprockets must have pins in the same angular clocking — use the cam-key flat: align the set-screw hole with a pin.

## 2. Shafts

Cut 8 mm rod:

| Shaft | Length |
|---|---:|
| Supply | 180 mm |
| Tractor | 200 mm |
| Take-up | 190 mm |
| Idler (above window) | 180 mm |

Deburr. Test-fit 608ZZ.

## 3. Left plate (cam side)

1. Press four 608ZZ into the inner bosses (supply, tractor, take-up, **idler at the front-top**).
2. Screw eight bearing caps on the outside with M3×8.
3. Fit `switch_mount` and KW11-3Z so the roller will sit on the cam pitch at the tractor shaft. Do not tighten fully.
4. Fit `drag_brake` with felt over the supply bearing.

## 4. Right plate (motor side)

1. Press four 608ZZ, cap outside.
2. Bolt `motor_mount` over the tractor-shaft axis. The 37 mm gearbox face sits in the saddle; M3×10 into the motor face holes (typical 37 mm pattern is two M3 on a 25–31 mm spacing — the mount is slotted).
3. Fit the motor. Shaft toward the plate, through the clearance hole, into `shaft_coupling_6_8`.

## 5. Tractor stack (build on the shaft before the plates close)

From left (cam) to right (motor), inside the plates:

1. Shaft collar (against left bearing).
2. Left sprocket (pins outboard, set-screw on a pin clock).
3. Paper gap 96 mm of free shaft (120 mm paper minus 12 mm hub each side… hubs occupy the margins).
4. Right sprocket, pins outboard, **same clock as left** (a steel ruler across two pins).
5. Shaft collar.

Outside left: `cam_disc`, set-screw aligned with a pin so a valley stops the 6.1 mm mark in the window (see §8).

Outside right: GT2 pulley, then coupling to the motor.

## 6. Supply and take-up

Idler: two `idler_sleeve` on the front-top shaft, lined up with the paper hole rows. No pins — the web only turns here.

Supply: two `supply_hub` inboard of the bearings, set-screws on the shaft. Core slips over both.

Take-up: `takeup_hub_idle` on the left; on the right, `takeup_hub_driven` + felt disc + `clutch_pressure_cap` + M4 nylock. GT2 pulley on the take-up shaft outside the right plate. Loop a 6 mm GT2 belt (or a 3 mm O-ring if you skipped pulleys) between tractor pulley and take-up pulley. Tension by the nylock, not by stretching the belt to breaking.

## 7. Close the frame

1. Stand left plate. Insert supply, tractor, take-up, and idler shafts through its bearings.
2. Slide all hubs as in §5–6.
3. Offer up the right plate. Coupling must engage the motor shaft.
4. Fit four M4 threaded rods with printed spacers (`INNER_WIDTH` = 150 mm) in the corner holes. Nylock, do not crush the plates.
5. Check shafts spin by hand. Paper path is: off the top of the supply roll, **over the idler** (two `idler_sleeve` on the 8 mm shaft above the window), **down the window face**, ~90° around the tractor sprockets, onto the take-up.

## 8. Cam timing

1. Fit a scrap of punched paper. Centre a printed 6.1 mm black in the 80 mm window.
2. Rotate the cam until the switch roller sits in a valley and the switch is **released**.
3. Tighten the cam set-screw.
4. Jog MANUAL ADVANCE: paper should move 50.8 mm (four holes) and stop with the next black centred. If it overshoots, rotate the cam a few degrees against rotation and retry.

## 9. Electronics

Wire per `electronics/wiring.md`. Box mounts on the left plate outside, below the cam. Keep motor leads away from the paper. Fit the interval pot through the lid. Label 20 / 40 / 60 s after a stopwatch (see `electronics/timing.md`).

## 10. First paper load

1. PAUSE.
2. Drop a 32 mm core on the supply hubs. If using spliced A4 strips, tape the join on the **back** of the web, 5 mm overlap, no tape over holes.
3. Seat both hole rows on the pins. The rear guide should not scrape the pins.
4. Tape the leader to the take-up core.
5. Tighten the clutch until the take-up web is taut and holes are not oval.
6. Slide `trap_housing` in from the front. Insert the **4 mm steel plate** at 35° (top leans back) with the rubber face toward the window. Drop `pellet_chute` so it meets the plate’s lower edge. Slide the `pellet_tray` drawer into the front mouth. Bolt the housing to the side plates.
7. Bolt `aim_rail` to the **top centre** of `window_frame` (two M3). Slide the **white** `aim_slider` (Z only, centreline). Paint a **1.22 mm** black on the plate centre (same angle as 6.1 mm at 10 m). Default lock at Z ≈ 185 mm (H = 60 mm). Aim at that small black; the pellet hits the paper 6.1 mm at Z = 140. After one 2 m group, slide Z, then lock. Front cover has a cut-out so it does not hide this plate. No left/right motion.
8. Screw on front, top, and rear covers. Window centre is at Z=140 mm — above the tractor/supply/take-up shafts, below the idler.
9. START. Confirm one advance per interval. Do not shoot until the steel plate is in.

## Fastener count (assembly)

See `bom/fasteners.md`. Typical: ~40× M3×8, 16× M3×12, 8× M3×16, **3×** M4 spacers (no rod through the window), 8× M4 nylock, 4× M3 grub in the coupling, 2× M3 grub in sprockets, 3× M3 grub in hubs/cam/pulleys. Eight bearing caps (4 shafts × 2). The visual STEP shows these screws in place.
