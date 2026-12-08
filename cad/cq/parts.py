"""Printable E10 solids. Each part is in print orientation, millimetres."""

from __future__ import annotations

import math

import cadquery as cq

import params as P


def _plate_xy() -> cq.Workplane:
    return cq.Workplane("XY").box(P.PLATE_W, P.PLATE_H, P.PLATE_T, centered=(False, False, False))


def _bearing_boss(x: float, y: float) -> cq.Workplane:
    return (
        cq.Workplane("XY")
        .transformed(offset=(x, y, P.PLATE_T))
        .circle(P.BOSS_OD / 2.0)
        .extrude(P.BOSS_H)
    )


def side_plate(cam_side: bool) -> cq.Workplane:
    """Inner face is Z=0? No: inner bosses grow in +Z. Print inner-face on bed: this model has outer face at Z=0, inner at Z=PLATE_T+boss.

    Print: flip so inner face (bosses) is on the bed — slicer: rotate 180 about X, or print as-is with outer on bed (bosses up). Recommended: bosses up.
    """
    body = _plate_xy()
    for xy in P.SHAFT_XY:
        body = body.union(_bearing_boss(*xy))

    solid = body
    pocket_z = P.PLATE_T + P.BOSS_H - P.BEARING_W
    for x, y in P.SHAFT_XY:
        bore = (
            cq.Workplane("XY")
            .transformed(offset=(x, y, pocket_z))
            .circle(P.BEARING_BORE / 2.0)
            .extrude(P.BEARING_W + 2.0)
        )
        shaft = (
            cq.Workplane("XY")
            .transformed(offset=(x, y, -2))
            .circle(P.SHAFT_BORE / 2.0)
            .extrude(P.PLATE_T + P.BOSS_H + 8)
        )
        solid = solid.cut(bore).cut(shaft)

    for x, y in P.CORNER_HOLES:
        rod = (
            cq.Workplane("XY")
            .transformed(offset=(x, y, -2))
            .circle(P.M4_CLR / 2.0)
            .extrude(P.PLATE_T + P.BOSS_H + 8)
        )
        solid = solid.cut(rod)

    # Cap screw holes around each bearing (M3, 20 mm PCD-ish on 16 mm)
    for cx, cy in P.SHAFT_XY:
        for ang in (45.0, 135.0, 225.0, 315.0):
            dx = 12.0 * math.cos(math.radians(ang))
            dy = 12.0 * math.sin(math.radians(ang))
            hs = (
                cq.Workplane("XY")
                .transformed(offset=(cx + dx, cy + dy, -1))
                .circle(P.M3_CLR / 2.0)
                .extrude(P.PLATE_T + 4)
            )
            solid = solid.cut(hs)

    if cam_side:
        # switch mount holes left of tractor
        tx, ty = P.TRACTOR_XY
        for dx, dy in ((-28.0, 18.0), (-28.0, 6.0)):
            hs = (
                cq.Workplane("XY")
                .transformed(offset=(tx + dx, ty + dy, -1))
                .circle(P.M3_CLR / 2.0)
                .extrude(P.PLATE_T + 4)
            )
            solid = solid.cut(hs)
        # drag brake
        sx, sy = P.SUPPLY_XY
        for dx, dy in ((18.0, 18.0), (18.0, 6.0)):
            hs = (
                cq.Workplane("XY")
                .transformed(offset=(sx + dx, sy + dy, -1))
                .circle(P.M3_CLR / 2.0)
                .extrude(P.PLATE_T + 4)
            )
            solid = solid.cut(hs)
        # electronics box — outside, rear, below the aiming window
        for x, y in ((24.0, 70.0), (64.0, 70.0), (24.0, 102.0), (64.0, 102.0)):
            hs = (
                cq.Workplane("XY")
                .transformed(offset=(x, y, -1))
                .circle(P.M3_CLR / 2.0)
                .extrude(P.PLATE_T + 4)
            )
            solid = solid.cut(hs)
    else:
        tx, ty = P.TRACTOR_XY
        # motor mount
        for dx, dy in ((-22.0, -22.0), (22.0, -22.0), (-22.0, 22.0), (22.0, 22.0)):
            hs = (
                cq.Workplane("XY")
                .transformed(offset=(tx + dx, ty + dy, -1))
                .circle(P.M3_CLR / 2.0)
                .extrude(P.PLATE_T + 4)
            )
            solid = solid.cut(hs)

    # cover / window / guide holes on front and top
    for x, y in ((100.0, 8.0), (100.0, 172.0), (8.0, 90.0), (192.0, 90.0)):
        hs = (
            cq.Workplane("XY")
            .transformed(offset=(x, y, -1))
            .circle(P.M3_CLR / 2.0)
            .extrude(P.PLATE_T + 4)
        )
        solid = solid.cut(hs)

    return solid


def sprocket_hub() -> cq.Workplane:
    w = P.SPROCKET_W
    hub = cq.Workplane("XY").circle(P.HUB_OD / 2.0).extrude(w)
    flange = (
        cq.Workplane("XY")
        .circle(P.FLANGE_OD / 2.0)
        .extrude(P.FLANGE_T)
    )
    body = hub.union(flange)
    shaft = (
        cq.Workplane("XY")
        .transformed(offset=(0, 0, -1))
        .circle(P.SHAFT_BORE / 2.0)
        .extrude(w + 4)
    )
    body = body.cut(shaft)

    for i in range(P.PIN_COUNT):
        cutter = (
            cq.Workplane("YZ")
            .workplane(offset=P.HUB_OD / 2.0 + 1.0)
            .circle(P.PIN_DRILL / 2.0)
            .extrude(-(P.PIN_LEN + 2.0))
            .translate((0, 0, w / 2.0))
        )
        body = body.cut(cutter.rotate((0, 0, 0), (0, 0, 1), i * (360.0 / P.PIN_COUNT)))

    setscrew = (
        cq.Workplane("XZ")
        .workplane(offset=P.HUB_OD / 2.0 + 1.0)
        .transformed(offset=(0, w / 2.0, 0))
        .circle(1.5)
        .extrude(-(P.HUB_OD / 2.0 + 2.0))
    )
    body = body.cut(setscrew)
    return body


def _core_hub(length: float, clutch_face: bool = False) -> cq.Workplane:
    body = cq.Workplane("XY").circle(P.HUB_CORE_OD / 2.0).extrude(length)
    if clutch_face:
        disc = cq.Workplane("XY").circle(22.0).extrude(3.0)
        body = body.union(disc)
    shaft = (
        cq.Workplane("XY")
        .transformed(offset=(0, 0, -1))
        .circle(P.SHAFT_BORE / 2.0)
        .extrude(length + 4)
    )
    body = body.cut(shaft)
    setscrew = (
        cq.Workplane("XZ")
        .workplane(offset=20)
        .transformed(offset=(0, length / 2.0, 0))
        .circle(1.5)
        .extrude(-30)
    )
    body = body.cut(setscrew)
    if clutch_face:
        # M4 through for nylock stack
        m4 = (
            cq.Workplane("XY")
            .transformed(offset=(0, 0, -1))
            .circle(2.2)
            .extrude(6)
        )
        # don't through-shaft: skip, nylock is on shaft end not through hub axis
        del m4
    return body


def supply_hub() -> cq.Workplane:
    return _core_hub(16.0)


def takeup_hub_idle() -> cq.Workplane:
    return _core_hub(16.0)


def takeup_hub_driven() -> cq.Workplane:
    return _core_hub(20.0, clutch_face=True)


def paper_guide_rear() -> cq.Workplane:
    w = P.PAPER_WIDTH + 8.0
    body = cq.Workplane("XY").box(w, 20.0, 12.0, centered=(True, True, False))
    slot = (
        cq.Workplane("XY")
        .transformed(offset=(0, 2.0, 4.0))
        .box(P.PAPER_WIDTH + 1.0, 16.0, 10.0, centered=(True, True, False))
    )
    body = body.cut(slot)
    for x in (-w / 2.0 + 8.0, w / 2.0 - 8.0):
        hs = (
            cq.Workplane("XY")
            .transformed(offset=(x, 0, -1))
            .circle(P.M3_CLR / 2.0)
            .extrude(16)
        )
        body = body.cut(hs)
    return body


def window_frame() -> cq.Workplane:
    outer_w = P.PAPER_WIDTH + 12.0
    outer_h = P.WINDOW + 16.0
    body = cq.Workplane("XY").box(outer_w, outer_h, P.WINDOW_FRAME_T, centered=(True, True, False))
    aperture = (
        cq.Workplane("XY")
        .transformed(offset=(0, 0, -1))
        .box(P.WINDOW, P.WINDOW, P.WINDOW_FRAME_T + 4, centered=(True, True, False))
    )
    body = body.cut(aperture)
    for x, y in (
        (-outer_w / 2 + 6, -outer_h / 2 + 6),
        (outer_w / 2 - 6, -outer_h / 2 + 6),
        (-outer_w / 2 + 6, outer_h / 2 - 6),
        (outer_w / 2 - 6, outer_h / 2 - 6),
    ):
        hs = (
            cq.Workplane("XY")
            .transformed(offset=(x, y, -1))
            .circle(P.M3_CLR / 2.0)
            .extrude(16)
        )
        body = body.cut(hs)
    # Aim-rail mount, top centre, on the machine midline (no left/right).
    for x in (-8.0, 8.0):
        hs = (
            cq.Workplane("XY")
            .transformed(offset=(x, outer_h / 2.0 - 4.0, -1))
            .circle(P.M3_CLR / 2.0)
            .extrude(16)
        )
        body = body.cut(hs)
    return body


def aim_rail() -> cq.Workplane:
    """Vertical slot on the front centreline. Print Y → world Z. No Y travel."""
    w, h, t = 22.0, P.AIM_RAIL_H, 4.0
    slot_len = P.AIM_SLOT_Z1 - P.AIM_SLOT_Z0
    body = cq.Workplane("XY").box(w, h, t, centered=(True, False, False))
    slot = (
        cq.Workplane("XY")
        .transformed(offset=(0, 4.0 + slot_len / 2.0, -1))
        .box(3.4, slot_len, t + 4, centered=(True, True, False))
    )
    body = body.cut(slot)
    mount_y = (P.WINDOW_CZ + P.WINDOW / 2.0 + 4.0) - P.AIM_RAIL_Z0  # world Z=184
    for x in (-8.0, 8.0):
        hs = (
            cq.Workplane("XY")
            .transformed(offset=(x, mount_y, -1))
            .circle(P.M3_CLR / 2.0)
            .extrude(10)
        )
        body = body.cut(hs)
    return body


def aim_slider() -> cq.Workplane:
    """White square. Black 1.22 mm circle is a separate assembly solid."""
    a = P.AIM_PLATE
    body = cq.Workplane("XY").box(a, a, 3.0, centered=(True, True, False))
    # Lock screw above the 1.22 mm black so the sight picture is not a hole.
    hole = (
        cq.Workplane("XY")
        .transformed(offset=(0, 8.0, -1))
        .circle(P.M3_CLR / 2.0)
        .extrude(8)
    )
    return body.cut(hole)


def motor_mount() -> cq.Workplane:
    """Flange for a 37 mm gearbox. Motor axis is +Z. Bolt to the right plate."""
    body = cq.Workplane("XY").box(50.0, 50.0, 12.0, centered=(True, True, False))
    bore = (
        cq.Workplane("XY")
        .transformed(offset=(0, 0, -1))
        .circle(P.MOTOR_OD / 2.0 + 0.25)
        .extrude(16)
    )
    body = body.cut(bore)
    for x, y in ((-18.0, -18.0), (18.0, -18.0), (-18.0, 18.0), (18.0, 18.0)):
        hs = (
            cq.Workplane("XY")
            .transformed(offset=(x, y, -1))
            .circle(P.M3_CLR / 2.0)
            .extrude(16)
        )
        body = body.cut(hs)
    return body


def shaft_coupling_6_8() -> cq.Workplane:
    body = cq.Workplane("XY").circle(P.COUPLING_OD / 2.0).extrude(P.COUPLING_L)
    h8 = (
        cq.Workplane("XY")
        .transformed(offset=(0, 0, -1))
        .circle(P.SHAFT_BORE / 2.0)
        .extrude(P.COUPLING_L / 2.0 + 2)
    )
    h6 = (
        cq.Workplane("XY")
        .transformed(offset=(0, 0, P.COUPLING_L / 2.0 - 1))
        .circle(P.MOTOR_SHAFT_D / 2.0 + 0.15)
        .extrude(P.COUPLING_L / 2.0 + 3)
    )
    body = body.cut(h8).cut(h6)
    # D-flat on 6 mm side: cut a chord
    flat = (
        cq.Workplane("XY")
        .transformed(offset=(3.2, 0, P.COUPLING_L / 2.0))
        .box(4.0, 12.0, P.COUPLING_L / 2.0 + 1, centered=(False, True, False))
    )
    body = body.cut(flat)
    for z in (7.0, 12.0, 16.0, 22.0):
        hs = (
            cq.Workplane("XZ")
            .workplane(offset=P.COUPLING_OD / 2.0 + 1)
            .transformed(offset=(0, z, 0))
            .circle(1.5)
            .extrude(-(P.COUPLING_OD / 2.0 + 2))
        )
        body = body.cut(hs)
    return body


def cam_disc() -> cq.Workplane:
    body = cq.Workplane("XY").circle(P.CAM_HUB_R).extrude(P.CAM_T)
    for i in range(P.CAM_LOBES):
        ang = i * (360.0 / P.CAM_LOBES)
        lobe = (
            cq.Workplane("XY")
            .transformed(
                offset=(
                    P.CAM_LOBE_OFFSET * math.cos(math.radians(ang)),
                    P.CAM_LOBE_OFFSET * math.sin(math.radians(ang)),
                    0,
                )
            )
            .circle(P.CAM_LOBE_R)
            .extrude(P.CAM_T)
        )
        body = body.union(lobe)
    shaft = (
        cq.Workplane("XY")
        .transformed(offset=(0, 0, -1))
        .circle(P.SHAFT_BORE / 2.0)
        .extrude(P.CAM_T + 4)
    )
    body = body.cut(shaft)
    setscrew = (
        cq.Workplane("XZ")
        .workplane(offset=P.CAM_HUB_R + P.CAM_LOBE_R)
        .transformed(offset=(0, P.CAM_T / 2.0, 0))
        .circle(1.5)
        .extrude(-(P.CAM_HUB_R + P.CAM_LOBE_R + 2))
    )
    body = body.cut(setscrew)
    return body


def switch_mount() -> cq.Workplane:
    body = cq.Workplane("XY").box(30.0, 20.0, 12.0, centered=(True, True, False))
    for x, y in ((-9.0, 0.0), (9.0, 0.0)):
        hs = (
            cq.Workplane("XY")
            .transformed(offset=(x, y, -1))
            .circle(P.M3_CLR / 2.0)
            .extrude(16)
        )
        body = body.cut(hs)
    # KW11 holes (typical 22 mm spacing, 2.5 mm)
    for x in (-11.0, 11.0):
        hs = (
            cq.Workplane("XZ")
            .workplane(offset=10)
            .transformed(offset=(x, 6.0, 0))
            .circle(1.3)
            .extrude(-20)
        )
        body = body.cut(hs)
    return body


def pulley_16t_gt2() -> cq.Workplane:
    """Approximate 16T GT2 6 mm pulley (pitch 2 mm)."""
    pitch_r = (16 * 2.0) / (2.0 * math.pi)  # 5.093
    od = 2.0 * pitch_r + 0.4
    body = cq.Workplane("XY").circle(od / 2.0 + 3.0).extrude(3.0)  # flange
    barrel = cq.Workplane("XY").transformed(offset=(0, 0, 3)).circle(od / 2.0).extrude(7.0)
    flange2 = cq.Workplane("XY").transformed(offset=(0, 0, 10)).circle(od / 2.0 + 3.0).extrude(2.0)
    body = body.union(barrel).union(flange2)
    shaft = (
        cq.Workplane("XY")
        .transformed(offset=(0, 0, -1))
        .circle(P.SHAFT_BORE / 2.0)
        .extrude(16)
    )
    body = body.cut(shaft)
    # crude tooth gaps
    for i in range(16):
        ang = i * 22.5
        gap = (
            cq.Workplane("XY")
            .transformed(
                offset=(
                    (pitch_r + 0.6) * math.cos(math.radians(ang)),
                    (pitch_r + 0.6) * math.sin(math.radians(ang)),
                    2.5,
                )
            )
            .circle(0.55)
            .extrude(8)
        )
        body = body.cut(gap)
    setscrew = (
        cq.Workplane("XZ")
        .workplane(offset=12)
        .transformed(offset=(0, 6, 0))
        .circle(1.5)
        .extrude(-16)
    )
    body = body.cut(setscrew)
    return body


def clutch_pressure_cap() -> cq.Workplane:
    body = cq.Workplane("XY").circle(14.0).extrude(8.0)
    shaft = (
        cq.Workplane("XY")
        .transformed(offset=(0, 0, -1))
        .circle(P.SHAFT_BORE / 2.0)
        .extrude(12)
    )
    return body.cut(shaft)


def drag_brake() -> cq.Workplane:
    body = cq.Workplane("XY").box(30.0, 16.0, 10.0, centered=(True, True, False))
    for x in (-9.0, 9.0):
        hs = (
            cq.Workplane("XY")
            .transformed(offset=(x, 0, -1))
            .circle(P.M3_CLR / 2.0)
            .extrude(14)
        )
        body = body.cut(hs)
    felt_pocket = (
        cq.Workplane("XY")
        .transformed(offset=(0, 6.0, 3.0))
        .box(18.0, 6.0, 8.0, centered=(True, True, False))
    )
    return body.cut(felt_pocket)


def bearing_cap() -> cq.Workplane:
    body = cq.Workplane("XY").circle(14.0).extrude(3.0)
    hole = (
        cq.Workplane("XY")
        .transformed(offset=(0, 0, -1))
        .circle((P.BEARING_OD - 3.0) / 2.0)
        .extrude(6)
    )
    body = body.cut(hole)
    for ang in (45.0, 135.0, 225.0, 315.0):
        hs = (
            cq.Workplane("XY")
            .transformed(
                offset=(12.0 * math.cos(math.radians(ang)), 12.0 * math.sin(math.radians(ang)), -1)
            )
            .circle(P.M3_CLR / 2.0)
            .extrude(6)
        )
        body = body.cut(hs)
    return body


def shaft_collar() -> cq.Workplane:
    body = cq.Workplane("XY").circle(8.0).extrude(8.0)
    shaft = (
        cq.Workplane("XY")
        .transformed(offset=(0, 0, -1))
        .circle(P.SHAFT_BORE / 2.0)
        .extrude(12)
    )
    body = body.cut(shaft)
    setscrew = (
        cq.Workplane("XZ")
        .workplane(offset=9)
        .transformed(offset=(0, 4, 0))
        .circle(1.5)
        .extrude(-12)
    )
    return body.cut(setscrew)


def electronics_box() -> cq.Workplane:
    w, d, h = 90.0, 70.0, 40.0
    t = 2.0
    body = cq.Workplane("XY").box(w, d, h, centered=(True, True, False))
    inner = (
        cq.Workplane("XY")
        .transformed(offset=(0, 0, t))
        .box(w - 2 * t, d - 2 * t, h, centered=(True, True, False))
    )
    body = body.cut(inner)
    # pot hole
    pot = (
        cq.Workplane("XZ")
        .workplane(offset=d / 2.0)
        .transformed(offset=(0, 22, 0))
        .circle(4.0)
        .extrude(-t - 1)
    )
    body = body.cut(pot)
    # gland
    g = (
        cq.Workplane("YZ")
        .workplane(offset=w / 2.0)
        .transformed(offset=(0, 12, 0))
        .circle(4.0)
        .extrude(-t - 1)
    )
    body = body.cut(g)
    for x, y in ((-40, -30), (40, -30), (-40, 30), (40, 30)):
        hs = (
            cq.Workplane("XY")
            .transformed(offset=(x, y, -1))
            .circle(P.M3_CLR / 2.0)
            .extrude(6)
        )
        body = body.cut(hs)
    return body


def electronics_lid() -> cq.Workplane:
    w, d = 90.0, 70.0
    body = cq.Workplane("XY").box(w, d, 3.0, centered=(True, True, False))
    for x, y in ((-40, -30), (40, -30), (-40, 30), (40, 30)):
        hs = (
            cq.Workplane("XY")
            .transformed(offset=(x, y, -1))
            .circle(P.M3_CLR / 2.0)
            .extrude(6)
        )
        body = body.cut(hs)
    # LED holes
    for x in (-15.0, 0.0, 15.0):
        hs = (
            cq.Workplane("XY")
            .transformed(offset=(x, 10, -1))
            .circle(2.6)
            .extrude(6)
        )
        body = body.cut(hs)
    # switch holes
    tog = (
        cq.Workplane("XY")
        .transformed(offset=(-20, -15, -1))
        .circle(3.2)
        .extrude(6)
    )
    adv = (
        cq.Workplane("XY")
        .transformed(offset=(20, -15, -1))
        .circle(6.0)
        .extrude(6)
    )
    pot = (
        cq.Workplane("XY")
        .transformed(offset=(0, -15, -1))
        .circle(4.0)
        .extrude(6)
    )
    return body.cut(tog).cut(adv).cut(pot)


def front_cover() -> cq.Workplane:
    w = P.INNER_WIDTH + 2 * P.PLATE_T
    body = cq.Workplane("XY").box(w, P.PLATE_H, 2.5, centered=(True, False, False))
    win = (
        cq.Workplane("XY")
        .transformed(offset=(0, P.WINDOW_Z0, -1))
        .box(P.WINDOW, P.WINDOW, 6, centered=(True, False, False))
    )
    body = body.cut(win)
    # Aim plate sits above the 80 mm window; lid must not hide it (open through the top).
    aim_cut = (
        cq.Workplane("XY")
        .transformed(offset=(0, P.AIM_COVER_CUT_Z0, -1))
        .box(P.AIM_COVER_CUT_W, P.PLATE_H - P.AIM_COVER_CUT_Z0 + 4.0, 6, centered=(True, False, False))
    )
    body = body.cut(aim_cut)
    for y in (8.0, P.PLATE_H - 8.0):
        for x in (-w / 2 + 8, w / 2 - 8):
            hs = (
                cq.Workplane("XY")
                .transformed(offset=(x, y, -1))
                .circle(P.M3_CLR / 2.0)
                .extrude(6)
            )
            body = body.cut(hs)
    return body


def spacer_m4() -> cq.Workplane:
    body = cq.Workplane("XY").circle(6.0).extrude(P.INNER_WIDTH)
    hole = (
        cq.Workplane("XY")
        .transformed(offset=(0, 0, -1))
        .circle(P.M4_CLR / 2.0)
        .extrude(P.INNER_WIDTH + 4)
    )
    return body.cut(hole)


def punch_jig_base() -> cq.Workplane:
    w = P.PAPER_WIDTH + 20.0
    body = cq.Workplane("XY").box(w, 70.0, 8.0, centered=(True, True, False))
    # 4 pitches, both rows
    y0 = -P.HOLE_ROW_SPAN / 2.0
    for row in (y0, -y0):
        for i in range(5):
            x = (i - 2) * P.HOLE_PITCH
            hs = (
                cq.Workplane("XY")
                .transformed(offset=(x, row, -1))
                .circle(P.HOLE_DIA / 2.0)
                .extrude(12)
            )
            body = body.cut(hs)
    # paper channel
    ch = (
        cq.Workplane("XY")
        .transformed(offset=(0, 0, 5.0))
        .box(w - 8.0, P.PAPER_WIDTH + 0.4, 4.0, centered=(True, True, False))
    )
    # wait: paper width is along Y in this jig (strip along X)
    ch = (
        cq.Workplane("XY")
        .transformed(offset=(0, 0, 5.5))
        .box(w - 4.0, P.PAPER_WIDTH + 0.5, 4.0, centered=(True, True, False))
    )
    body = body.cut(ch)
    for x, y in ((-w / 2 + 8, -28), (w / 2 - 8, -28), (-w / 2 + 8, 28), (w / 2 - 8, 28)):
        hs = (
            cq.Workplane("XY")
            .transformed(offset=(x, y, -1))
            .circle(P.M3_CLR / 2.0)
            .extrude(12)
        )
        body = body.cut(hs)
    return body


def punch_jig_lid() -> cq.Workplane:
    w = P.PAPER_WIDTH + 20.0
    body = cq.Workplane("XY").box(w, 70.0, 4.0, centered=(True, True, False))
    y0 = -P.HOLE_ROW_SPAN / 2.0
    for row in (y0, -y0):
        for i in range(5):
            x = (i - 2) * P.HOLE_PITCH
            hs = (
                cq.Workplane("XY")
                .transformed(offset=(x, row, -1))
                .circle(P.HOLE_DIA / 2.0 + 0.15)
                .extrude(8)
            )
            body = body.cut(hs)
    for x, y in ((-w / 2 + 8, -28), (w / 2 - 8, -28), (-w / 2 + 8, 28), (w / 2 - 8, 28)):
        hs = (
            cq.Workplane("XY")
            .transformed(offset=(x, y, -1))
            .circle(P.M3_CLR / 2.0)
            .extrude(8)
        )
        body = body.cut(hs)
    return body


def trap_housing() -> cq.Workplane:
    """Box behind the window: 35° plate slot, hopper floor, drawer mouth at the front bottom."""
    w = P.INNER_WIDTH - 2.0
    d = 88.0
    h = 108.0
    t = 3.0
    body = cq.Workplane("XY").box(w, d, h, centered=(True, True, False))
    inner = (
        cq.Workplane("XY")
        .transformed(offset=(0, t, t))
        .box(w - 2 * t, d - t, h - t, centered=(True, True, False))
    )
    body = body.cut(inner)
    opening = (
        cq.Workplane("XY")
        .transformed(offset=(0, d / 2.0, 8.0 + P.WINDOW / 2.0))
        .box(P.WINDOW + 2.0, 20.0, P.WINDOW + 2.0, centered=(True, True, True))
    )
    body = body.cut(opening)
    plate = (
        cq.Workplane("XY")
        .transformed(offset=(0, -6.0, 50.0), rotate=(P.TRAP_ANGLE_DEG, 0, 0))
        .box(P.TRAP_STEEL_W + 2.0, P.TRAP_STEEL_T + 0.8, P.TRAP_STEEL_H + 8.0, centered=(True, True, True))
    )
    body = body.cut(plate)
    # Hopper ramp: pellets slide toward the front-bottom drawer
    ramp = (
        cq.Workplane("XY")
        .transformed(offset=(0, -10.0, 18.0), rotate=(-32.0, 0, 0))
        .box(w - 8.0, 3.0, 70.0, centered=(True, True, True))
    )
    body = body.union(ramp)
    envelope = cq.Workplane("XY").box(w, d, h, centered=(True, True, False))
    body = body.intersect(envelope)
    # Drawer mouth at front-bottom (print +Y is housing front → world +X)
    mouth = (
        cq.Workplane("XY")
        .transformed(offset=(0, d / 2.0 - 8.0, 2.0))
        .box(w - 18.0, 50.0, 22.0, centered=(True, True, False))
    )
    body = body.cut(mouth)
    for x, z in ((-w / 2 + 8, 12), (w / 2 - 8, 12), (-w / 2 + 8, h - 12), (w / 2 - 8, h - 12)):
        hs = (
            cq.Workplane("YZ")
            .workplane(offset=w / 2.0 if x > 0 else -w / 2.0)
            .transformed(offset=(0, z, 0))
            .circle(P.M3_CLR / 2.0)
            .extrude(-8 if x > 0 else 8)
        )
        body = body.cut(hs)
    return body


def pellet_tray() -> cq.Workplane:
    """Drawer: open top, front lip. Slides out under the hopper."""
    w = P.INNER_WIDTH - 22.0
    d = 70.0
    h = 20.0
    t = 2.0
    body = cq.Workplane("XY").box(w, d, h, centered=(True, True, False))
    pocket = (
        cq.Workplane("XY")
        .transformed(offset=(0, -t, t))
        .box(w - 2 * t, d - t, h, centered=(True, True, False))
    )
    body = body.cut(pocket)
    lip = (
        cq.Workplane("XY")
        .transformed(offset=(0, d / 2.0 + 4.0, 0))
        .box(w, 8.0, 8.0, centered=(True, True, False))
    )
    return body.union(lip)


def idler_sleeve() -> cq.Workplane:
    """Printed tube on the idler shaft. Two per machine, at the paper edges. No pins."""
    L = P.IDLER_SLEEVE_L
    body = cq.Workplane("XY").circle(P.IDLER_OD / 2.0).extrude(L)
    bore = (
        cq.Workplane("XY")
        .transformed(offset=(0, 0, -1))
        .circle(P.SHAFT_BORE / 2.0)
        .extrude(L + 4)
    )
    return body.cut(bore)


def pellet_chute() -> cq.Workplane:
    """Short ramp from plate lower edge into the drawer (printed, sits in the housing)."""
    body = (
        cq.Workplane("XY")
        .transformed(rotate=(-32.0, 0, 0))
        .box(P.TRAP_STEEL_W - 8.0, 3.0, 45.0, centered=(True, True, True))
    )
    walls = (
        cq.Workplane("XY")
        .transformed(rotate=(-32.0, 0, 0))
        .box(P.TRAP_STEEL_W - 8.0, 16.0, 3.0, centered=(True, True, True))
    )
    return body.union(walls)


def top_cover() -> cq.Workplane:
    w = P.INNER_WIDTH + 2 * P.PLATE_T
    body = cq.Workplane("XY").box(w, P.PLATE_W, 2.5, centered=(True, False, False))
    for y in (10.0, P.PLATE_W - 10.0):
        for x in (-w / 2 + 8, w / 2 - 8):
            hs = (
                cq.Workplane("XY")
                .transformed(offset=(x, y, -1))
                .circle(P.M3_CLR / 2.0)
                .extrude(6)
            )
            body = body.cut(hs)
    return body


def rear_cover() -> cq.Workplane:
    w = P.INNER_WIDTH + 2 * P.PLATE_T
    body = cq.Workplane("XY").box(w, P.PLATE_H, 2.5, centered=(True, False, False))
    for y in (10.0, P.PLATE_H - 10.0):
        for x in (-w / 2 + 8, w / 2 - 8):
            hs = (
                cq.Workplane("XY")
                .transformed(offset=(x, y, -1))
                .circle(P.M3_CLR / 2.0)
                .extrude(6)
            )
            body = body.cut(hs)
    return body


def motor_shroud() -> cq.Workplane:
    body = cq.Workplane("XY").box(48.0, 70.0, 48.0, centered=(True, False, False))
    hollow = (
        cq.Workplane("XY")
        .transformed(offset=(0, 2.0, 2.0))
        .box(44.0, 70.0, 44.0, centered=(True, False, False))
    )
    body = body.cut(hollow)
    shaft = (
        cq.Workplane("XY")
        .transformed(offset=(0, -1, 24.0))
        .circle(12.0)
        .extrude(8)
    )
    return body.cut(shaft)


PARTS = {
    "side_plate_left": lambda: side_plate(True),
    "side_plate_right": lambda: side_plate(False),
    "sprocket_hub": sprocket_hub,
    "supply_hub": supply_hub,
    "takeup_hub_idle": takeup_hub_idle,
    "takeup_hub_driven": takeup_hub_driven,
    "paper_guide_rear": paper_guide_rear,
    "window_frame": window_frame,
    "aim_rail": aim_rail,
    "aim_slider": aim_slider,
    "motor_mount": motor_mount,
    "shaft_coupling_6_8": shaft_coupling_6_8,
    "cam_disc": cam_disc,
    "switch_mount": switch_mount,
    "pulley_16t_gt2": pulley_16t_gt2,
    "clutch_pressure_cap": clutch_pressure_cap,
    "drag_brake": drag_brake,
    "bearing_cap": bearing_cap,
    "shaft_collar": shaft_collar,
    "electronics_box": electronics_box,
    "electronics_lid": electronics_lid,
    "front_cover": front_cover,
    "trap_housing": trap_housing,
    "pellet_tray": pellet_tray,
    "idler_sleeve": idler_sleeve,
    "pellet_chute": pellet_chute,
    "top_cover": top_cover,
    "rear_cover": rear_cover,
    "motor_shroud": motor_shroud,
    "spacer_m4": spacer_m4,
    "punch_jig_base": punch_jig_base,
    "punch_jig_lid": punch_jig_lid,
}
