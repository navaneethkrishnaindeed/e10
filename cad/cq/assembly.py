"""Place printed parts on the three shafts so the STEP assembly can be checked for collisions."""

from __future__ import annotations

import cadquery as cq

import params as P
from parts import PARTS


def _wp(solid: cq.Workplane) -> cq.Workplane:
    return solid


def build_assembly() -> cq.Assembly:
    assy = cq.Assembly(name="E10")

    left = PARTS["side_plate_left"]()
    right = PARTS["side_plate_right"]()

    # Print coords: X depth, Y height, Z thickness, bosses +Z (inner).
    # World: X depth, Y between plates, Z height.
    # Left: outer at Y=0, inner at Y=PLATE_T, bosses into +Y.
    # Rx(-90): (x,y,z) -> (x, z, -y). Then translate (0, 0, PLATE_H) so Z>=0.
    # (x, y, z) -> (x, z, PLATE_H - y)
    # inner bosses +Z become +Y. Inner face was Z=PLATE_T -> Y=PLATE_T.
    # We want inner face at Y=0. Translate Y by -PLATE_T.

    def plate_loc(y_inner: float, flip: bool) -> cq.Location:
        # After Rx-90 and Z lift:
        # left: y_inner = 0 means inner face at Y=0, plate occupies Y=-T..0 if we shift -T
        if not flip:
            # left plate: bosses toward +Y (inside)
            return cq.Location(cq.Vector(0, y_inner - P.PLATE_T, P.PLATE_H), cq.Vector(1, 0, 0), -90)
        # right plate: bosses toward -Y. Rotate 180 about Z after the same Rx.
        # Simpler: Rx(+90) so +Z print -> -Y, then put inner face at y_inner.
        # Rx(+90): (x,y,z)->(x,-z,y). Translate (0, y_inner + PLATE_T, 0) so inner Z=T -> Y=y_inner.
        return cq.Location(cq.Vector(0, y_inner + P.PLATE_T, 0), cq.Vector(1, 0, 0), 90)

    assy.add(left, name="side_plate_left", loc=plate_loc(0.0, False), color=cq.Color(0.2, 0.4, 0.6))
    assy.add(right, name="side_plate_right", loc=plate_loc(P.INNER_WIDTH, True), color=cq.Color(0.2, 0.4, 0.6))

    def shaft_axis(xy, y0, length, name):
        x, z = xy[0], xy[1]
        rod = cq.Workplane("XY").circle(P.SHAFT_D / 2.0).extrude(length)
        # rod along Z in local; rotate to +Y
        loc = cq.Location(cq.Vector(x, y0, z), cq.Vector(1, 0, 0), -90)
        assy.add(rod, name=name, loc=loc, color=cq.Color(0.7, 0.7, 0.7))

    shaft_axis(P.SUPPLY_XY, -8.0, P.SHAFT_SUPPLY_L, "shaft_supply")
    shaft_axis(P.TRACTOR_XY, -18.0, P.SHAFT_TRACTOR_L, "shaft_tractor")
    shaft_axis(P.TAKEUP_XY, -12.0, P.SHAFT_TAKEUP_L, "shaft_takeup")

    def hub_on_tractor(part_name: str, y: float, name: str):
        # sprocket print: axis +Z. Want axis +Y. Rx(-90), origin at hub bottom.
        loc = cq.Location(
            cq.Vector(P.TRACTOR_XY[0], y, P.TRACTOR_XY[1]),
            cq.Vector(1, 0, 0),
            -90,
        )
        assy.add(PARTS[part_name](), name=name, loc=loc, color=cq.Color(0.15, 0.15, 0.15))

    ys = P.sprocket_y_from_left_inner()
    hub_on_tractor("sprocket_hub", ys - P.SPROCKET_W / 2.0, "sprocket_left")
    hub_on_tractor("sprocket_hub", P.INNER_WIDTH - ys - P.SPROCKET_W / 2.0, "sprocket_right")

    cam_y = -P.PLATE_T - 4.0 - P.CAM_T
    loc_cam = cq.Location(
        cq.Vector(P.TRACTOR_XY[0], cam_y, P.TRACTOR_XY[1]),
        cq.Vector(1, 0, 0),
        -90,
    )
    assy.add(PARTS["cam_disc"](), name="cam_disc", loc=loc_cam, color=cq.Color(0.8, 0.2, 0.2))

    loc_cpl = cq.Location(
        cq.Vector(
            P.TRACTOR_XY[0],
            P.INNER_WIDTH + P.PLATE_T + 4.0,
            P.TRACTOR_XY[1],
        ),
        cq.Vector(1, 0, 0),
        -90,
    )
    assy.add(PARTS["shaft_coupling_6_8"](), name="coupling", loc=loc_cpl, color=cq.Color(0.3, 0.3, 0.3))

    loc_win = cq.Location(
        cq.Vector(P.PLATE_W + 1.0, P.INNER_WIDTH / 2.0, P.TRACTOR_XY[1]),
        cq.Vector(0, 1, 0),
        90,
    )
    assy.add(PARTS["window_frame"](), name="window_frame", loc=loc_win, color=cq.Color(0.9, 0.9, 0.9, 0.4))

    return assy
