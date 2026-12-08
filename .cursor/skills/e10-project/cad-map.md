# CAD map

## Source

All mm live in `cad/cq/params.py`. Parts are **print orientation**; `assembly.py` rotates into world (X back→front, Y left→right, Z up).

| Module | Role |
|---|---|
| `params.py` | Constants, `summary()` |
| `parts.py` | `PARTS` dict of printable builders |
| `hardware.py` | Shafts, 608ZZ, screws, nylocks, motor, paper roll/web, pins, GT2 belt |
| `assembly.py` | `build_assembly()` colours + explode |
| `build.py` | Every part → `cad/stl/*.stl` + `cad/step/*.step`, then `E10_assembly.step` |

## Shafts (plate XY = world XZ)

| Shaft | XY | Cut length |
|---|---|---|
| Supply | 48, 42 | 180 mm |
| Tractor | 138, 48 | 200 mm |
| Take-up | 170, 34 | 190 mm |
| Idler | 188, 188 | 180 mm |

Bearings 608ZZ ×8 (4 shafts × 2). Caps ×8.

## Paper in the STEP

`hardware.paper_web_path()` unions ~0.8 mm ribbons (real paper is 0.10 mm) with ISO holes and 6.1 mm blacks on the window face. Rolls stay as cylinders; ribbon meets them at tangents.

## Trap in the STEP

`trap_housing` hopper + drawer mouth; `pellet_tray` exploded +40 mm in X; `pellet_chute` from plate lower edge. Steel/rubber face +X, width along Y.

## Rebuild

Full: `python cad/cq/build.py` (CadQuery 2). Prefer Python 3.12 full install on Windows, not the Store alias.

Do not commit `__pycache__`.
