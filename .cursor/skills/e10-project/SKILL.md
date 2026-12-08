---
name: e10-project
description: >-
  Project E10 home-workshop automatic paper-roll target presenter (indoor 2 m
  air-rifle training). Use when working in this repo, editing CadQuery CAD,
  electronics, BOM, docs, STLs/STEP, print lists, the pellet trap, tractor
  feed, 555 timer, or when another agent needs the frozen design, constraints,
  and what is visual-only vs printable.
---

# E10 project context

Compact PETG + hardware machine that **presents a new 6.1 mm ISSF-style black** on a 120 mm paper web every ~40 s. Scope is paper transport and a workshop pellet catcher — not a certified range.

## Before any change

1. Read [decisions.md](decisions.md) (frozen architecture and bans).
2. Treat `cad/cq/params.py` as dimensional source of truth; rebuild exports after CAD edits.
3. Do **not** invent ESP32/Arduino firmware, friction-only feed, or printed sprocket teeth.
4. Print from `cad/stl/` + `cad/stl/PRINT_LIST.txt`. `cad/step/E10_assembly.step` is a look-at file, not slicer input.

## Repo map

| Path | Use |
|---|---|
| `cad/cq/params.py` | All millimetre constants |
| `cad/cq/parts.py` | Printable solids (print orientation) |
| `cad/cq/hardware.py` | Bought bits + paper web for the assembly STEP |
| `cad/cq/assembly.py` | Full visual assembly (exploded lids) |
| `cad/cq/build.py` | Export STL + STEP |
| `docs/` | Architecture, calc, print, trap, assembly |
| `electronics/` | 555 + CD4013 + MOSFET, no MCU |
| `bom/` | INR BOM + fasteners |
| `target/` | 1:1 artwork |
| `jigs/` | Ø4 mm tractor-hole punch jig |

World CAD: **X back→front, Y left→right, Z up**. Aiming window on +X. Window Z = 100–180 (centre 140). Tractor/supply/take-up shafts **below** Z=100. Idler **above** Z=180 at `IDLER_XY=(188,188)`.

Paper path (current CAD, overrides older wording in `docs/architecture.md`): supply rear → over top idler → **down the window face** (one hit-black + hole rows) → wrap tractor sprockets → take-up. Aiming at 2 m with a 10 m zero is a separate **Z-only** `aim_rail` / `aim_slider` on the front centreline (see `params.AIM_Z`).

## What to print vs buy

- **Print:** every STL in `PRINT_LIST.txt` (PETG, 220×220×250 bed). Qty and infill: `docs/printed-parts.md`.
- **Buy:** 8 mm shafts, 608ZZ ×8, Ø3×10 dowels (24), M3/M4 + nylocks, 6 mm GT2 belt ~200 mm, 37 mm 12 V metal-gear motor, 4 mm mild steel trap 130×130, 3 mm rubber, felt, 32 mm cores. Schedule: `bom/fasteners.md`.
- **Paper holes** are punched (jig) or converter-cut ISO 2784 — the printer does not make them.

## CAD rebuild

Windows Python 3.12 if `python` is the Store stub:

```
%LOCALAPPDATA%\Programs\Python\Python312\python.exe cad/cq/build.py
```

Assembly-only after assembly/hardware tweaks:

```
# from cad/cq, sys.path = that folder, then build_assembly().save(.../E10_assembly.step)
```

Keep exploded covers (`EXPLODE_FRONT/REAR=100`, `TOP=80`, `MOTOR=60`, `TRAY_EXPLODE_X=40`) so the interior stays visible in the STEP.

## Honesty rules for this project

- The STEP is a **cartoon of the BOM**, not a verified prototype. Pins, belt, nylocks, and hole rows exist in the current STEP; felt/rubber/threads stay simplified.
- Tractor feed **requires** real Ø4 mm holes at 12.7 mm pitch, 6 mm from each edge, 108 mm row span, steel pins in PETG hubs — not printed gears, not rubber pinch.
- Trap is a **home ~7 J catcher**, not a club backstop. Do not claim it is certified.
- Prefer one-sentence factual answers unless the user asks for analysis or a change.

## If you change geometry

Update `params.py` first, then parts/hardware/assembly, then STLs that actually changed, always `E10_assembly.step` if the machine looks different. Sync `docs/printed-parts.md`, `PRINT_LIST.txt`, `docs/trap.md` / `assembly.md` when parts or shafts appear/disappear.

## Extra resources

- Frozen bans, electronics, and numbers: [decisions.md](decisions.md)
- File-level CAD notes: [cad-map.md](cad-map.md)
- What prior agents already learned: [handoff.md](handoff.md)
