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

Quantities are in [`docs/printed-parts.md`](../docs/printed-parts.md). Print two of `sprocket_hub`, `supply_hub`, `pulley_16t_gt2`; four of `shaft_collar` and `spacer_m4`; six of `bearing_cap`.
