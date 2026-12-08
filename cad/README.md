# CAD

Parametric source: [`cq/params.py`](cq/params.py) + [`cq/parts.py`](cq/parts.py) + [`cq/assembly.py`](cq/assembly.py).

Rebuild STL and STEP (Python 3.10+ with CadQuery 2):

```
python cad/cq/build.py
```

| Folder | What |
|---|---|
| [stl/](stl/) | Print these |
| [step/](step/) | Editable solids + `E10_assembly.step` |
| [drawings/](drawings/) | Dimensioned SVG, millimetres |

Quantities are in [`docs/printed-parts.md`](../docs/printed-parts.md). Print two of `sprocket_hub`, `supply_hub`, `pulley_16t_gt2`, `idler_sleeve`; four of `shaft_collar`; **three** of `spacer_m4`; eight of `bearing_cap`.

Open [`step/E10_assembly.step`](step/E10_assembly.step) to see the machine (pins, GT2 belt, nylocks, paper hole rows, collars). Front, top, and rear lids are pulled off so the interior is visible. Print from [`stl/`](stl/), not from this STEP.
