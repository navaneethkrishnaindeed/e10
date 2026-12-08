# 3D-printed parts

Material default: **PETG**. PLA is allowed only on the minimum-cost BOM for non-load covers.

Print bed assumed: 220 × 220 × 250 mm.

Walls are “perimeters” in typical slicer language. Infill is gyroid or cubic.

## Print these

| Part name | Qty | Material | Orientation | Infill | Walls | Approx. size (mm) | Purpose | Hardware |
|---|---:|---|---|---:|---:|---|---|---|
| side_plate_left | 1 | PETG | Inner face on bed | 40 % | 4 | 200 × 200 × 6 + bosses | Left frame, cam side | 608ZZ × 4, M3, KW11 |
| side_plate_right | 1 | PETG | Inner face on bed | 40 % | 4 | 200 × 200 × 6 + bosses | Right frame, motor side | 608ZZ × 4, M3, motor |
| sprocket_hub | 2 | PETG | Axis vertical | 50 % | 5 | Ø62 × 12 | Pin carrier | 12 × Ø3×10 dowel, M3 set, 8 mm shaft |
| supply_hub | 2 | PETG | Axis vertical | 40 % | 4 | Ø31.6 × 16 | 32 mm core drive | 8 mm shaft, M3 set |
| takeup_hub_driven | 1 | PETG | Axis vertical | 40 % | 4 | Ø31.6 × 20 | Core + clutch face | 8 mm shaft, felt, M4 nylock |
| takeup_hub_idle | 1 | PETG | Axis vertical | 40 % | 4 | Ø31.6 × 16 | Opposite core support | 8 mm shaft, M3 set |
| paper_guide_rear | 1 | PETG | Flat on bed | 30 % | 3 | 140 × 20 × 12 | Entry flare | M3 to plates |
| window_frame | 1 | PETG | Flat on bed | 30 % | 3 | 140 × 90 × 8 | Presentation aperture 80×80 | M3 |
| aim_rail | 1 | PETG | Flat on bed | 30 % | 3 | 22 × 62 × 4 | Z-slot 155–205, centreline only | M3 × 2 to frame |
| aim_slider | 1 | PETG | Flat on bed | 20 % | 3 | 25 × 25 × 3 | White plate; paint 1.22 mm black | M3 lock above the dot |
| motor_mount | 1 | PETG | Back on bed | 50 % | 4 | 50 × 50 × 12 | 37 mm gearbox flange | M3 × 4 motor, M3 to plate |
| shaft_coupling_6_8 | 1 | PETG | Axis vertical | 50 % | 5 | Ø22 × 28 | 6 mm D-shaft to 8 mm | 4 × M3 grub |
| cam_disc | 1 | PETG | Flat on bed | 40 % | 4 | Ø50 × 8 | 3-lobe index | M3 set, 8 mm shaft |
| switch_mount | 1 | PETG | Flat on bed | 40 % | 3 | 30 × 20 × 12 | KW11 bracket | M2.5/M3, KW11 |
| pulley_16t_gt2 | 2 | PETG | Axis vertical | 40 % | 4 | Ø18 × 12 | Take-up belt | M3 set, 8 mm |
| clutch_pressure_cap | 1 | PETG | Flat on bed | 40 % | 4 | Ø28 × 8 | Compresses felt | M4 nylock, washer |
| drag_brake | 1 | PETG | Flat on bed | 30 % | 3 | 30 × 16 × 10 | Felt pad on supply | M3, felt |
| bearing_cap | 8 | PETG | Flat on bed | 30 % | 3 | Ø28 × 3 | Retain 608ZZ | M3 × 2 |
| idler_sleeve | 2 | PETG | Axis vertical | 40 % | 4 | Ø20 × 22 | Paper turn above window | 8 mm shaft |
| shaft_collar | 4 | PETG | Axis vertical | 40 % | 4 | Ø16 × 8 | End play | M3 set, 8 mm |
| electronics_box | 1 | PETG | Floor on bed | 30 % | 3 | 90 × 70 × 40 | Timer housing | M3, glands |
| electronics_lid | 1 | PETG | Flat on bed | 20 % | 3 | 90 × 70 × 3 | Lid | M3 |
| front_cover | 1 | PETG | Flat on bed | 20 % | 3 | 162 × 200 × 2.5 | Front bezel, 80 mm window | M3 |
| top_cover | 1 | PETG | Flat on bed | 20 % | 3 | 162 × 200 × 2.5 | Top lid | M3 |
| rear_cover | 1 | PETG | Flat on bed | 20 % | 3 | 162 × 200 × 2.5 | Rear lid | M3 |
| trap_housing | 1 | PETG | Flat on bed | 40 % | 4 | 148 × 88 × 108 | Hopper + 35° plate slot + drawer mouth | M3, steel plate |
| pellet_chute | 1 | PETG | Flat on bed | 30 % | 3 | 122 × 16 × 45 | Plate lower edge into drawer | none |
| pellet_tray | 1 | PETG | Flat on bed | 30 % | 3 | 128 × 78 × 20 | Sliding pellet drawer | none |
| motor_shroud | 1 | PETG | Side on bed | 20 % | 3 | 48 × 70 × 48 | Covers 37 mm motor | none |
| punch_jig_base | 1 | PETG | Flat on bed | 30 % | 3 | 160 × 70 × 8 | Hole punch register | 4 mm punch pin |
| punch_jig_lid | 1 | PETG | Flat on bed | 30 % | 3 | 160 × 70 × 4 | Holds strip | M3 hinges/screws |
| spacer_m4 | 3 | PETG | Axis vertical | 30 % | 3 | Ø12 × 150 | Standoffs (none through the window) | M4 rod |

Sprocket hub flange is Ø52 mm; the cylindrical hub is Ø45 mm. Pins add ~5 mm radial protrusion.

## Do not print

| Item | Use instead |
|---|---|
| Shafts | 8 mm silver steel or stainless, cut to length |
| Bearings | 608ZZ metal |
| Sprocket teeth | Ø3 mm steel dowel pins |
| Fasteners | M3/M4 steel, nylock on the clutch |
| Motor, PSU, switch, MOSFET, 555 | COTS |
| Paper cores | Cardboard 32 mm ID, or print only the hubs |
| Felt | Wool/synthetic disc, 1–2 mm |
| GT2 belt | 6 mm wide closed loop, ~200 mm |
| Trap plate | 140 × 130 × 4 mm mild steel at 35° |
| Trap rubber | 3 mm sheet, cut to plate |

## Print notes

- Dry PETG. Warped side plates will skew the shafts.
- Pause sprocket prints at pin-hole height if you prefer to insert dowels while plastic is soft; otherwise drill 2.9 mm and press.
- Do not use brims on hole bores; clean 8.1 mm shaft bores with a 8 mm reamer or drill.
- Cam disc: 3 lobes, print with the set-screw hole on a flat.
