"""Bought hardware modelled only for the visual assembly (not printed)."""

from __future__ import annotations

import math

import cadquery as cq

import params as P


def shaft(length: float, d: float = P.SHAFT_D) -> cq.Workplane:
    return cq.Workplane("XZ").circle(d / 2.0).extrude(length)


def bearing_608() -> cq.Workplane:
    return (
        cq.Workplane("XY")
        .circle(P.BEARING_OD / 2.0)
        .circle(P.BEARING_ID / 2.0)
        .extrude(P.BEARING_W)
    )


def m3_pan(length: float) -> cq.Workplane:
    head = cq.Workplane("XY").circle(2.75).extrude(1.8)
    shank = cq.Workplane("XY").circle(1.45).extrude(-length)
    return head.union(shank)


def m4_pan(length: float) -> cq.Workplane:
    head = cq.Workplane("XY").circle(3.5).extrude(2.2)
    shank = cq.Workplane("XY").circle(1.95).extrude(-length)
    return head.union(shank)


def m4_nylock() -> cq.Workplane:
    return cq.Workplane("XY").polygon(6, 7.0).extrude(4.0).faces(">Z").hole(3.3)


def m4_washer() -> cq.Workplane:
    return cq.Workplane("XY").circle(5.0).circle(2.2).extrude(0.8)


def m3_grub(length: float = 6.0) -> cq.Workplane:
    return cq.Workplane("XY").circle(1.5).extrude(length)


def dowel_pin() -> cq.Workplane:
    """Ø3 × 10 mm steel pin. Print/hub axis is +Z; pin sits on +X at mid-width."""
    r0 = P.HUB_OD / 2.0 - (P.PIN_LEN - P.PIN_PROTRUDE)
    return (
        cq.Workplane("YZ")
        .workplane(offset=r0)
        .circle(P.PIN_D / 2.0)
        .extrude(P.PIN_LEN)
        .translate((0, 0, P.SPROCKET_W / 2.0))
    )


def sprocket_pins() -> cq.Workplane:
    body = dowel_pin()
    step = 360.0 / P.PIN_COUNT
    for i in range(1, P.PIN_COUNT):
        body = body.union(dowel_pin().rotate((0, 0, 0), (0, 0, 1), i * step))
    return body


def felt_disc(od: float = 40.0, id_: float = 8.4, t: float = 1.5) -> cq.Workplane:
    return cq.Workplane("XY").circle(od / 2.0).circle(id_ / 2.0).extrude(t)


def gt2_belt(x1: float, z1: float, x2: float, z2: float, y: float, width: float = 6.0) -> cq.Workplane:
    """Closed 6 mm GT2 loop in the XZ plane, around two 16T pulleys."""
    pitch_r = (16 * 2.0) / (2.0 * math.pi)
    r_out = pitch_r + 1.1
    r_in = pitch_r + 0.05
    dx, dz = x2 - x1, z2 - z1
    L = math.hypot(dx, dz)
    ang = math.degrees(math.atan2(dz, dx))
    mx, mz = (x1 + x2) / 2.0, (z1 + z2) / 2.0

    def stadium(r: float) -> cq.Workplane:
        bar = (
            cq.Workplane("XY")
            .box(L, width, 2.0 * r, centered=True)
            .rotate((0, 0, 0), (0, 1, 0), -ang)
            .translate((mx, y, mz))
        )
        c1 = cq.Workplane("XZ").circle(r).extrude(width).translate((x1, y - width / 2.0, z1))
        c2 = cq.Workplane("XZ").circle(r).extrude(width).translate((x2, y - width / 2.0, z2))
        return bar.union(c1).union(c2)

    return stadium(r_out).cut(stadium(r_in))


def motor_37() -> cq.Workplane:
    body = cq.Workplane("XZ").circle(P.MOTOR_OD / 2.0).extrude(58.0)
    shaft = (
        cq.Workplane("XZ")
        .transformed(offset=(0, 0, 0))
        .circle(P.MOTOR_SHAFT_D / 2.0)
        .extrude(-18.0)
    )
    return body.union(shaft)


def kw11() -> cq.Workplane:
    body = cq.Workplane("XY").box(20.0, 6.5, 10.0, centered=(True, True, False))
    lever = (
        cq.Workplane("XY")
        .transformed(offset=(12.0, 0, 5.0))
        .box(16.0, 2.0, 0.8, centered=(False, True, True))
    )
    roller = (
        cq.Workplane("XY")
        .transformed(offset=(26.0, 0, 5.0))
        .circle(2.4)
        .extrude(3.0)
    )
    return body.union(lever).union(roller)


def steel_trap_plate() -> cq.Workplane:
    # Thin in X (faces the shooter), wide in Y (between the plates).
    return cq.Workplane("XY").box(
        P.TRAP_STEEL_T, P.TRAP_STEEL_W, P.TRAP_STEEL_H, centered=(True, True, True)
    )


def rubber_face() -> cq.Workplane:
    return cq.Workplane("XY").box(
        P.TRAP_RUBBER_T, P.TRAP_STEEL_W, P.TRAP_STEEL_H, centered=(True, True, True)
    )


def paper_roll(od: float, width: float = P.PAPER_WIDTH) -> cq.Workplane:
    return (
        cq.Workplane("XY")
        .circle(od / 2.0)
        .circle(P.CORE_ID / 2.0 - 0.2)
        .extrude(width)
    )


def paper_web(height: float, thick: float = 0.5) -> cq.Workplane:
    return cq.Workplane("XY").box(P.PAPER_WIDTH, thick, height, centered=(True, True, True))


def target_dot() -> cq.Workplane:
    black = cq.Workplane("XY").circle(P.TARGET_BLACK_D / 2.0).extrude(0.2)
    white = cq.Workplane("XY").circle(0.25).extrude(0.25)
    return black.cut(white)


def aim_dot() -> cq.Workplane:
    """1.22 mm black: same angle as 6.1 mm at 10 m, viewed at 2 m."""
    return cq.Workplane("XY").circle(P.AIM_DOT_D / 2.0).extrude(0.5)


def _ribbon(x1: float, z1: float, x2: float, z2: float, y_mid: float, thick: float) -> cq.Workplane:
    """Thin paper strip in the XZ plane, width along Y, from (x1,z1) to (x2,z2)."""
    dx, dz = x2 - x1, z2 - z1
    length = math.hypot(dx, dz) + 0.8  # overlap so unions fuse
    if length < 0.5:
        length = 0.5
    ang = math.degrees(math.atan2(dz, dx))
    return (
        cq.Workplane("XY")
        .box(length, P.PAPER_WIDTH, thick, centered=True)
        .rotate((0, 0, 0), (0, 1, 0), -ang)
        .translate(((x1 + x2) / 2.0, y_mid, (z1 + z2) / 2.0))
    )


def _iso_holes_on_segment(
    x1: float, z1: float, x2: float, z2: float, y_rows, thick: float
):
    """Ø4 mm ISO 2784 holes through a ribbon segment, 12.7 mm pitch."""
    dx, dz = x2 - x1, z2 - z1
    length = math.hypot(dx, dz)
    if length < P.HOLE_PITCH:
        return None
    ang = math.degrees(math.atan2(dz, dx))
    n = int((length - 4.0) / P.HOLE_PITCH)
    if n < 1:
        return None
    cutter = None
    for i in range(n):
        s = 2.0 + (i + 0.5) * P.HOLE_PITCH
        if s >= length - 2.0:
            break
        x = x1 + dx * s / length
        z = z1 + dz * s / length
        for y in y_rows:
            h = (
                cq.Workplane("XY")
                .circle(P.HOLE_DIA / 2.0)
                .extrude(thick + 4.0)
                .translate((0, 0, -(thick + 4.0) / 2.0))
                .rotate((0, 0, 0), (0, 1, 0), -ang)
                .translate((x, y, z))
            )
            cutter = h if cutter is None else cutter.union(h)
    return cutter


def paper_web_path() -> cq.Workplane:
    """One continuous web: supply tangent → idler → window (with targets) → tractor → take-up."""
    y_mid = P.INNER_WIDTH / 2.0
    t = P.PAPER_SHOW_T
    sx, sz = P.SUPPLY_XY
    ix, iz = P.IDLER_XY
    tx, tz = P.TRACTOR_XY
    ux, uz = P.TAKEUP_XY
    rs = P.SUPPLY_ROLL_OD / 2.0
    ri = P.IDLER_OD / 2.0
    rt = P.PITCH_R
    ru = P.TAKEUP_ROLL_OD / 2.0

    # Tangents / wrap corners (XZ)
    p_supply = (sx, sz + rs)  # top of supply roll
    p_idl_rear = (ix - ri, iz)
    p_idl_top = (ix, iz + ri)
    p_idl_front = (ix + ri, iz)
    p_win_bot = (ix + ri, tz + rt)  # down the front plane to sprocket height
    p_sprocket_top = (tx, tz + rt)
    p_sprocket_front = (tx + rt, tz)
    p_takeup = (ux, uz + ru)

    segs = [
        (p_supply, p_idl_rear),
        (p_idl_rear, p_idl_top),
        (p_idl_top, p_idl_front),
        (p_idl_front, p_win_bot),
        (p_win_bot, p_sprocket_top),
        (p_sprocket_top, p_sprocket_front),
        (p_sprocket_front, p_takeup),
    ]
    body = _ribbon(*segs[0][0], *segs[0][1], y_mid, t)
    for a, b in segs[1:]:
        body = body.union(_ribbon(*a, *b, y_mid, t))

    y_rows = (y_mid - P.HOLE_ROW_SPAN / 2.0, y_mid + P.HOLE_ROW_SPAN / 2.0)
    for a, b in segs:
        cutter = _iso_holes_on_segment(a[0], a[1], b[0], b[1], y_rows, t)
        if cutter is not None:
            body = body.cut(cutter)

    # One 6.1 mm hit-black on the window face, machine centreline (aim disc is on the rail).
    x_face = p_idl_front[0] + t / 2.0 - 0.05
    black = (
        cq.Workplane("YZ")
        .workplane(offset=x_face)
        .center(y_mid, P.HIT_Z)
        .circle(P.TARGET_BLACK_D / 2.0)
        .extrude(0.4)
    )
    white = (
        cq.Workplane("YZ")
        .workplane(offset=x_face - 0.1)
        .center(y_mid, P.HIT_Z)
        .circle(0.25)
        .extrude(0.55)
    )
    return body.union(black).cut(white)
