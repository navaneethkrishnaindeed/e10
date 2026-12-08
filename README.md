# E10 Automatic Paper Target Machine

Paper-transport and target-presentation machine for indoor 2 m air-rifle *training*. It advances a continuous pre-printed paper target every 40 s (adjustable).

**Scope boundary:** this package is the paper mechanism only. Any installation intended for projectile use needs a separately assessed, professionally designed range-safety arrangement.

## Architecture

Dual ISO 2784 tractor sprockets, 12 V metal-gear DC motor, 3-lobe cam + microswitch index, CMOS 555 interval timer. Paper pitch is locked to sprocket holes. Electronics do not count steps.

Default advance: **50.8 mm** (four 12.7 mm hole pitches). Default interval: **40 s**.

## Folder map

| Path | Contents |
|---|---|
| [docs/](docs/) | Research, architecture, calculations, print parts, assembly, maintenance, tests |
| [target/](target/) | 1:1 SVG/PDF target masters and print-proof notes |
| [cad/cq/](cad/cq/) | Parametric CadQuery source (single source of truth) |
| [cad/stl/](cad/stl/) | 3D-printable STLs |
| [cad/step/](cad/step/) | STEP parts and assembly |
| [cad/drawings/](cad/drawings/) | Dimensioned drawings (mm) |
| [electronics/](electronics/) | Schematic, wiring, timing, electronics BOM |
| [bom/](bom/) | Full INR BOM, fastener schedule, min vs recommended |
| [jigs/](jigs/) | Tractor-hole punch jig |

Start here: [docs/architecture.md](docs/architecture.md), then [docs/trap.md](docs/trap.md), [docs/assembly.md](docs/assembly.md), [bom/BOM.md](bom/BOM.md).

Finished-machine model: [cad/step/E10_assembly.step](cad/step/E10_assembly.step).

## Build the CAD exports

Requires Python 3.10+ and CadQuery 2:

```
pip install -r requirements.txt
python cad/cq/build.py
python tools/generate_artwork.py
```

Exports STL, STEP, drawings, and the 1:1 target from `cad/cq/params.py`.
