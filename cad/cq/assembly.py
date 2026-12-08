"""Full visual assembly: printed parts + motor + paper + trap steel + screws.

World: X back→front, Y left→right, Z up.
Aiming window is on the front. Supply/tractor/take-up sit below Z=100; the idler sits above Z=180.
"""

from __future__ import annotations

import math

import cadquery as cq

import hardware as H
import params as P
from parts import PARTS

PETG = cq.Color(0.18, 0.42, 0.62)
PETG2 = cq.Color(0.22, 0.50, 0.70)
STEEL = cq.Color(0.72, 0.73, 0.74)
SHAFT = cq.Color(0.55, 0.55, 0.58)
MOTOR_C = cq.Color(0.12, 0.12, 0.12)
CAM_C = cq.Color(0.82, 0.18, 0.16)
PAPER = cq.Color(0.96, 0.96, 0.94)
BLACK = cq.Color(0.05, 0.05, 0.05)
RUBBER = cq.Color(0.15, 0.15, 0.15)
TRAY = cq.Color(0.35, 0.35, 0.38)
COVER = cq.Color(0.25, 0.45, 0.65, 0.85)
WHITE = cq.Color(0.94, 0.94, 0.92)

# Pull lids off the body so the interior is visible in the STEP.
EXPLODE_FRONT = 100.0
EXPLODE_REAR = 100.0
EXPLODE_TOP = 80.0
EXPLODE_MOTOR = 60.0


def _add(assy: cq.Assembly, solid, name: str, color: cq.Color) -> None:
    assy.add(solid, name=name, color=color)


def _left_plate(p: cq.Workplane) -> cq.Workplane:
    return (
        p.rotate((0, 0, 0), (1, 0, 0), -90)
        .mirror("XY")
        .translate((0, -P.PLATE_T, 0))
    )


def _right_plate(p: cq.Workplane) -> cq.Workplane:
    return p.rotate((0, 0, 0), (1, 0, 0), 90).translate((0, P.INNER_WIDTH + P.PLATE_T, 0))


def _along_y(p: cq.Workplane, x: float, y: float, z: float) -> cq.Workplane:
    """Print +Z becomes world +Y."""
    return p.rotate((0, 0, 0), (1, 0, 0), -90).translate((x, y, z))


def _front_panel(p: cq.Workplane, x: float) -> cq.Workplane:
    return (
        p.rotate((0, 0, 0), (0, 0, 1), 90)
        .rotate((0, 0, 0), (0, 1, 0), 90)
        .translate((x, P.INNER_WIDTH / 2.0, 0.0))
    )


def _m3_at(x, y, z, rx=0, ry=0, rz=0, length=8.0) -> cq.Workplane:
    s = H.m3_pan(length)
    if rx:
        s = s.rotate((0, 0, 0), (1, 0, 0), rx)
    if ry:
        s = s.rotate((0, 0, 0), (0, 1, 0), ry)
    if rz:
        s = s.rotate((0, 0, 0), (0, 0, 1), rz)
    return s.translate((x, y, z))


def _m4_at(x, y, z, rx=0, ry=0, rz=0, length=20.0) -> cq.Workplane:
    s = H.m4_pan(length)
    if rx:
        s = s.rotate((0, 0, 0), (1, 0, 0), rx)
    if ry:
        s = s.rotate((0, 0, 0), (0, 1, 0), ry)
    if rz:
        s = s.rotate((0, 0, 0), (0, 0, 1), rz)
    return s.translate((x, y, z))


def _nylock_at(x, y, z, rx=0, ry=0, rz=0) -> cq.Workplane:
    s = H.m4_nylock()
    if rx:
        s = s.rotate((0, 0, 0), (1, 0, 0), rx)
    if ry:
        s = s.rotate((0, 0, 0), (0, 1, 0), ry)
    if rz:
        s = s.rotate((0, 0, 0), (0, 0, 1), rz)
    return s.translate((x, y, z))


def _grub_at(x, y, z, rx=0, ry=0, rz=0, length=6.0) -> cq.Workplane:
    s = H.m3_grub(length)
    if rx:
        s = s.rotate((0, 0, 0), (1, 0, 0), rx)
    if ry:
        s = s.rotate((0, 0, 0), (0, 1, 0), ry)
    if rz:
        s = s.rotate((0, 0, 0), (0, 0, 1), rz)
    return s.translate((x, y, z))


def build_assembly() -> cq.Assembly:
    assy = cq.Assembly(name="E10_complete")
    mid = P.INNER_WIDTH / 2.0
    y_left_outer = -P.PLATE_T
    y_right_outer = P.INNER_WIDTH + P.PLATE_T

    # --- frame ---
    _add(assy, _left_plate(PARTS["side_plate_left"]()), "side_plate_left", PETG)
    _add(assy, _right_plate(PARTS["side_plate_right"]()), "side_plate_right", PETG)

    for i, (x, z) in enumerate(P.CORNER_HOLES):
        sp = PARTS["spacer_m4"]().rotate((0, 0, 0), (1, 0, 0), -90).translate((x, 0, z))
        _add(assy, sp, f"spacer_{i+1}", PETG2)
        _add(assy, _m4_at(x, y_left_outer, z, rx=90, length=16), f"m4_spacer_l{i+1}", STEEL)
        _add(assy, _along_y(H.m4_washer(), x, y_right_outer, z), f"m4_washer_r{i+1}", STEEL)
        _add(assy, _nylock_at(x, y_right_outer + 0.8, z, rx=-90), f"m4_nylock_r{i+1}", STEEL)

    # --- shafts: three below the window, idler above it ---
    def put_shaft(xy, y0, length, name):
        x, z = xy
        rod = H.shaft(length).translate((x, y0, z))
        _add(assy, rod, name, SHAFT)

    put_shaft(P.SUPPLY_XY, -10.0, P.SHAFT_SUPPLY_L, "shaft_supply")
    put_shaft(P.TRACTOR_XY, -20.0, P.SHAFT_TRACTOR_L, "shaft_tractor")
    put_shaft(P.TAKEUP_XY, -12.0, P.SHAFT_TAKEUP_L, "shaft_takeup")
    put_shaft(P.IDLER_XY, -10.0, P.SHAFT_IDLER_L, "shaft_idler")

    # bearings in each plate
    n = 0
    for xy in P.SHAFT_XY:
        x, z = xy
        for y, tag in ((0.5, "L"), (P.INNER_WIDTH - P.BEARING_W - 0.5, "R")):
            b = _along_y(H.bearing_608(), x, y, z)
            n += 1
            _add(assy, b, f"bearing_{tag}_{n}", STEEL)

    # bearing caps + two screws each, outside
    n = 0
    for xy in P.SHAFT_XY:
        x, z = xy
        for y, rx, tag in (
            (y_left_outer, 90, "L"),
            (y_right_outer, -90, "R"),
        ):
            cap = _along_y(PARTS["bearing_cap"](), x, y - (3 if tag == "L" else 0), z)
            n += 1
            _add(assy, cap, f"bearing_cap_{tag}_{n}", PETG2)
            for ang in (45.0, 225.0):
                dx = 12.0 * math.cos(math.radians(ang))
                dz = 12.0 * math.sin(math.radians(ang))
                _add(
                    assy,
                    _m3_at(x + dx, y, z + dz, rx=rx, length=8),
                    f"m3_cap_{tag}_{n}_{int(ang)}",
                    STEEL,
                )

    # --- tractor / paper hubs ---
    ys = P.sprocket_y_from_left_inner()
    tx, tz = P.TRACTOR_XY
    _add(assy, _along_y(PARTS["sprocket_hub"](), tx, ys - P.SPROCKET_W / 2.0, tz), "sprocket_left", BLACK)
    _add(
        assy,
        _along_y(H.sprocket_pins(), tx, ys - P.SPROCKET_W / 2.0, tz),
        "sprocket_pins_left",
        STEEL,
    )
    _add(
        assy,
        _along_y(PARTS["sprocket_hub"](), tx, P.INNER_WIDTH - ys - P.SPROCKET_W / 2.0, tz),
        "sprocket_right",
        BLACK,
    )
    _add(
        assy,
        _along_y(H.sprocket_pins(), tx, P.INNER_WIDTH - ys - P.SPROCKET_W / 2.0, tz),
        "sprocket_pins_right",
        STEEL,
    )
    _add(assy, _along_y(PARTS["shaft_collar"](), tx, 4.0, tz), "collar_tractor_L", PETG2)
    _add(assy, _along_y(PARTS["shaft_collar"](), tx, P.INNER_WIDTH - 12.0, tz), "collar_tractor_R", PETG2)
    _add(assy, _grub_at(tx, 8.0, tz + 8.0, length=6), "grub_collar_tL", STEEL)
    _add(assy, _grub_at(tx, P.INNER_WIDTH - 8.0, tz + 8.0, length=6), "grub_collar_tR", STEEL)
    _add(assy, _grub_at(tx, ys, tz + P.HUB_OD / 2.0, length=6), "grub_sprocket_L", STEEL)
    _add(assy, _grub_at(tx, P.INNER_WIDTH - ys, tz + P.HUB_OD / 2.0, length=6), "grub_sprocket_R", STEEL)

    sx, sz = P.SUPPLY_XY
    _add(assy, _along_y(PARTS["supply_hub"](), sx, 12.0, sz), "supply_hub_L", PETG2)
    _add(assy, _along_y(PARTS["supply_hub"](), sx, P.INNER_WIDTH - 28.0, sz), "supply_hub_R", PETG2)

    ux, uz = P.TAKEUP_XY
    _add(assy, _along_y(PARTS["takeup_hub_idle"](), ux, 12.0, uz), "takeup_idle", PETG2)
    _add(
        assy,
        _along_y(PARTS["takeup_hub_driven"](), ux, P.INNER_WIDTH - 32.0, uz),
        "takeup_driven",
        PETG2,
    )
    _add(
        assy,
        _along_y(H.felt_disc(), ux, P.INNER_WIDTH - 12.5, uz),
        "clutch_felt",
        RUBBER,
    )
    _add(
        assy,
        _along_y(PARTS["clutch_pressure_cap"](), ux, P.INNER_WIDTH - 10.0, uz),
        "clutch_cap",
        PETG2,
    )
    _add(assy, _along_y(H.m4_washer(), ux, P.INNER_WIDTH - 2.0, uz), "clutch_washer", STEEL)
    _add(assy, _nylock_at(ux, P.INNER_WIDTH - 1.2, uz, rx=-90), "clutch_nylock", STEEL)
    _add(assy, _along_y(PARTS["shaft_collar"](), sx, 2.0, sz), "collar_supply_L", PETG2)
    _add(assy, _along_y(PARTS["shaft_collar"](), ux, 2.0, uz), "collar_takeup_L", PETG2)
    _add(assy, _grub_at(sx, 20.0, sz + 16.0, length=6), "grub_supply_L", STEEL)
    _add(assy, _grub_at(sx, P.INNER_WIDTH - 20.0, sz + 16.0, length=6), "grub_supply_R", STEEL)

    # pulleys
    _add(assy, _along_y(PARTS["pulley_16t_gt2"](), tx, y_right_outer + 2.0, tz), "pulley_tractor", BLACK)
    _add(assy, _along_y(PARTS["pulley_16t_gt2"](), ux, y_right_outer + 2.0, uz), "pulley_takeup", BLACK)
    belt_y = y_right_outer + 8.0
    _add(assy, H.gt2_belt(tx, tz, ux, uz, belt_y), "gt2_belt", BLACK)
    _add(assy, _grub_at(tx, y_right_outer + 8.0, tz + 8.0, length=6), "grub_pulley_t", STEEL)
    _add(assy, _grub_at(ux, y_right_outer + 8.0, uz + 8.0, length=6), "grub_pulley_u", STEEL)

    # cam + switch (left, outside)
    cam_y = y_left_outer - P.CAM_T - 2.0
    _add(assy, _along_y(PARTS["cam_disc"](), tx, cam_y, tz), "cam_disc", CAM_C)
    _add(assy, _grub_at(tx, cam_y + 4.0, tz + P.CAM_HUB_R, length=6), "grub_cam", STEEL)
    sw = H.kw11().rotate((0, 0, 0), (0, 1, 0), 90).translate((tx - 32.0, cam_y + 4.0, tz + 8.0))
    _add(assy, sw, "kw11_switch", BLACK)
    _add(assy, PARTS["switch_mount"]().translate((tx - 28.0, cam_y, tz + 6.0)), "switch_mount", PETG2)

    # motor + coupling + shroud (right, outside)
    _add(
        assy,
        _along_y(PARTS["shaft_coupling_6_8"](), tx, y_right_outer + 6.0, tz),
        "coupling",
        BLACK,
    )
    _add(
        assy,
        PARTS["motor_mount"]()
        .rotate((0, 0, 0), (0, 0, 1), 90)
        .translate((tx, y_right_outer, tz)),
        "motor_mount",
        PETG2,
    )
    _add(assy, H.motor_37().translate((tx, y_right_outer + 14.0, tz)), "motor", MOTOR_C)
    for i, gy in enumerate((y_right_outer + 10.0, y_right_outer + 14.0, y_right_outer + 20.0, y_right_outer + 24.0)):
        _add(assy, _grub_at(tx, gy, tz + P.COUPLING_OD / 2.0, length=6), f"grub_coupling_{i}", STEEL)
    _add(
        assy,
        PARTS["motor_shroud"]()
        .rotate((0, 0, 0), (0, 0, 1), 90)
        .translate((tx, y_right_outer + 12.0 + EXPLODE_MOTOR, tz)),
        "motor_shroud",
        COVER,
    )
    for dx, dz in ((-18, -18), (18, -18), (-18, 18), (18, 18)):
        _add(assy, _m3_at(tx + dx, y_right_outer, tz + dz, rx=-90, length=12), f"m3_motor_{dx}_{dz}", STEEL)

    # --- idler sleeves (paper turns here, above the window) ---
    ix, iz = P.IDLER_XY
    sl = P.IDLER_SLEEVE_L
    _add(assy, _along_y(PARTS["idler_sleeve"](), ix, ys - sl / 2.0, iz), "idler_sleeve_L", PETG2)
    _add(
        assy,
        _along_y(PARTS["idler_sleeve"](), ix, P.INNER_WIDTH - ys - sl / 2.0, iz),
        "idler_sleeve_R",
        PETG2,
    )

    # --- paper: wound rolls + one continuous web with targets on the window face ---
    _add(assy, _along_y(H.paper_roll(P.SUPPLY_ROLL_OD), sx, (P.INNER_WIDTH - P.PAPER_WIDTH) / 2.0, sz), "paper_supply", PAPER)
    _add(assy, _along_y(H.paper_roll(P.TAKEUP_ROLL_OD), ux, (P.INNER_WIDTH - P.PAPER_WIDTH) / 2.0, uz), "paper_takeup", PAPER)
    _add(assy, H.paper_web_path(), "paper_web", PAPER)
    guide = (
        PARTS["paper_guide_rear"]()
        .rotate((0, 0, 0), (0, 0, 1), 90)
        .translate((72.0, mid, 96.0))
    )
    _add(assy, guide, "paper_guide_rear", PETG2)
    _add(assy, _m3_at(72.0, 8.0, 96.0, ry=90, length=12), "m3_guide_L", STEEL)
    _add(assy, _m3_at(72.0, P.INNER_WIDTH - 8.0, 96.0, ry=-90, length=12), "m3_guide_R", STEEL)

    # --- window + trap (stay on the machine) ---
    wf = (
        PARTS["window_frame"]()
        .rotate((0, 0, 0), (0, 0, 1), 90)
        .rotate((0, 0, 0), (0, 1, 0), 90)
        .translate((P.PLATE_W + 0.5, mid, P.WINDOW_CZ))
    )
    _add(assy, wf, "window_frame", PETG2)
    _add(
        assy,
        _front_panel(PARTS["aim_rail"](), P.PLATE_W + 8.0).translate((0, 0, P.AIM_RAIL_Z0)),
        "aim_rail",
        PETG2,
    )
    _add(
        assy,
        _front_panel(PARTS["aim_slider"](), P.PLATE_W + 12.0).translate((0, 0, P.AIM_Z)),
        "aim_slider",
        WHITE,
    )
    _add(
        assy,
        _front_panel(H.aim_dot(), P.PLATE_W + 13.5).translate((0, 0, P.AIM_Z)),
        "aim_dot",
        BLACK,
    )
    _add(
        assy,
        _m3_at(P.PLATE_W + 14.0, mid, P.AIM_Z + 8.0, ry=90, length=12),
        "m3_aim_lock",
        STEEL,
    )
    for i, dy in enumerate((-8.0, 8.0)):
        _add(
            assy,
            _m3_at(P.PLATE_W + 10.0, mid + dy, P.WINDOW_CZ + P.WINDOW / 2.0 + 4.0, ry=90, length=12),
            f"m3_aim_rail_{i}",
            STEEL,
        )
    for i, (wy, wz) in enumerate(
        ((mid - 60, P.WINDOW_CZ - 44), (mid + 60, P.WINDOW_CZ - 44), (mid - 60, P.WINDOW_CZ + 44), (mid + 60, P.WINDOW_CZ + 44))
    ):
        _add(assy, _m3_at(P.PLATE_W + 8.0, wy, wz, ry=90, length=12), f"m3_window_{i}", STEEL)

    trap = (
        PARTS["trap_housing"]()
        .rotate((0, 0, 0), (0, 0, 1), -90)
        .translate((148.0, mid, P.WINDOW_Z0 - 8.0))
    )
    _add(assy, trap, "trap_housing", PETG)

    # Plate faces +X (the shooter). Top leans back so pellets glance down-forward into the drawer.
    steel = (
        H.steel_trap_plate()
        .rotate((0, 0, 0), (0, 1, 0), -P.TRAP_ANGLE_DEG)
        .translate((155.0, mid, P.WINDOW_CZ))
    )
    _add(assy, steel, "trap_steel_4mm", STEEL)
    rubber = (
        H.rubber_face()
        .rotate((0, 0, 0), (0, 1, 0), -P.TRAP_ANGLE_DEG)
        .translate((157.5, mid, P.WINDOW_CZ))
    )
    _add(assy, rubber, "trap_rubber", RUBBER)
    chute = (
        PARTS["pellet_chute"]()
        .rotate((0, 0, 0), (0, 0, 1), -90)
        .translate((162.0, mid, 108.0))
    )
    _add(assy, chute, "pellet_chute", PETG2)
    tray = (
        PARTS["pellet_tray"]()
        .rotate((0, 0, 0), (0, 0, 1), -90)
        .translate((148.0 + P.TRAY_EXPLODE_X, mid, P.WINDOW_Z0 - 8.0))
    )
    _add(assy, tray, "pellet_tray", TRAY)

    # Lids pulled off so the interior is visible
    _add(
        assy,
        _front_panel(PARTS["front_cover"](), P.PLATE_W + 2.6 + EXPLODE_FRONT),
        "front_cover",
        COVER,
    )
    top = (
        PARTS["top_cover"]()
        .rotate((0, 0, 0), (0, 0, 1), -90)
        .translate((0.0, mid, P.PLATE_H + EXPLODE_TOP))
    )
    _add(assy, top, "top_cover", COVER)
    rear = _front_panel(PARTS["rear_cover"](), -2.6 - EXPLODE_REAR)
    _add(assy, rear, "rear_cover", COVER)

    # cover screws
    for i, (x, z) in enumerate(((8, 8), (P.PLATE_W - 8, 8), (8, P.PLATE_H - 8), (P.PLATE_W - 8, P.PLATE_H - 8))):
        _add(
            assy,
            _m3_at(
                P.PLATE_W + 3.5 + EXPLODE_FRONT,
                -4 if i % 2 == 0 else P.INNER_WIDTH + 4,
                z,
                ry=90,
                length=10,
            ),
            f"m3_front_{i}",
            STEEL,
        )
        _add(
            assy,
            _m3_at(
                -3.5 - EXPLODE_REAR,
                -4 if i % 2 == 0 else P.INNER_WIDTH + 4,
                z,
                ry=-90,
                length=10,
            ),
            f"m3_rear_{i}",
            STEEL,
        )

    # electronics on left outside, rear, below window
    box = (
        PARTS["electronics_box"]()
        .rotate((0, 0, 0), (1, 0, 0), 90)
        .translate((44.0, y_left_outer - 40.0, 86.0))
    )
    _add(assy, box, "electronics_box", PETG2)
    lid = (
        PARTS["electronics_lid"]()
        .rotate((0, 0, 0), (1, 0, 0), 90)
        .translate((44.0, y_left_outer - 43.0, 86.0))
    )
    _add(assy, lid, "electronics_lid", PETG2)
    for i, (ex, ez) in enumerate(((20.0, 70.0), (68.0, 70.0), (20.0, 102.0), (68.0, 102.0))):
        _add(assy, _m3_at(ex, y_left_outer, ez, rx=90, length=8), f"m3_ebox_{i}", STEEL)

    # drag brake
    _add(assy, PARTS["drag_brake"]().translate((sx + 18.0, y_left_outer - 8.0, sz + 8.0)), "drag_brake", PETG2)

    return assy
