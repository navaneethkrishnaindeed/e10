"""Export STL, STEP, and a bbox report. Run from repo root:

    pip install cadquery
    python cad/cq/build.py
"""

from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))

import cadquery as cq

import params as P
from assembly import build_assembly
from parts import PARTS

STL = ROOT / "cad" / "stl"
STEP = ROOT / "cad" / "step"
JIGS = ROOT / "jigs"


def bbox_of(wp: cq.Workplane):
    s = wp.val()
    bb = s.BoundingBox()
    return (bb.xlen, bb.ylen, bb.zlen, bb.xmin, bb.ymin, bb.zmin, bb.xmax, bb.ymax, bb.zmax)


def export_part(name: str, wp: cq.Workplane) -> dict:
    STL.mkdir(parents=True, exist_ok=True)
    STEP.mkdir(parents=True, exist_ok=True)
    stl_path = STL / f"{name}.stl"
    step_path = STEP / f"{name}.step"
    cq.exporters.export(wp, str(stl_path))
    cq.exporters.export(wp, str(step_path))
    if name.startswith("punch_"):
        JIGS.mkdir(parents=True, exist_ok=True)
        cq.exporters.export(wp, str(JIGS / f"{name}.stl"))
    x, y, z, *rest = bbox_of(wp)
    bed_ok = x <= P.BED + 0.1 and y <= P.BED + 0.1
    return {
        "name": name,
        "bbox_mm": (round(x, 2), round(y, 2), round(z, 2)),
        "bed_ok": bed_ok,
        "stl": str(stl_path.relative_to(ROOT)),
    }


def main() -> None:
    print(P.summary())
    print("---")
    report = []
    for name, fn in PARTS.items():
        print(f"building {name}...")
        wp = fn()
        rec = export_part(name, wp)
        report.append(rec)
        print(f"  bbox={rec['bbox_mm']} bed_ok={rec['bed_ok']}")

    print("building assembly STEP...")
    assy = build_assembly()
    STEP.mkdir(parents=True, exist_ok=True)
    assy.save(str(STEP / "E10_assembly.step"))

    fail = [r for r in report if not r["bed_ok"]]
    if fail:
        raise SystemExit(f"parts exceed 220 mm bed: {fail}")
    print("done.")


if __name__ == "__main__":
    main()
