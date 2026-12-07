"""Generate 1:1 target SVG/PDF and dimensioned drawing SVGs. No CadQuery required."""

from __future__ import annotations

import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys_path_cq = ROOT / "cad" / "cq"

import sys

sys.path.insert(0, str(sys_path_cq))
import params as P  # noqa: E402

TARGET = ROOT / "target"
DRAW = ROOT / "cad" / "drawings"
ELEC = ROOT / "electronics"


def _esc(s: str) -> str:
    return s.replace("&", "&amp;")


# --- Target ---

def target_svg() -> str:
    n = 5
    pitch = P.ADVANCE_MM
    w = P.PAPER_WIDTH
    h = n * pitch
    black_r = 6.1 / 2.0
    ten_r = 0.5 / 2.0
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm"',
        f' viewBox="0 0 {w} {h}">',
        "<title>E10 2 m hybrid air-rifle practice target — 1:1 mm</title>",
        '<rect width="100%" height="100%" fill="white"/>',
        '<g id="guides" fill="none" stroke="#888888" stroke-width="0.1">',
        f'<rect x="0" y="0" width="{w}" height="{h}"/>',
    ]
    y0 = -P.HOLE_ROW_SPAN / 2.0
    cx = w / 2.0
    for i in range(int(h / P.HOLE_PITCH) + 1):
        y = 6.35 + i * P.HOLE_PITCH
        if y > h - 1:
            break
        for row in (P.HOLE_EDGE, w - P.HOLE_EDGE):
            parts.append(
                f'<circle cx="{row}" cy="{y}" r="{P.HOLE_DIA/2}" stroke="#000000" fill="none"/>'
            )
    parts.append("</g>")
    parts.append('<g id="targets">')
    for i in range(n):
        cy = pitch * (i + 0.5)
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="{black_r}" fill="#000000"/>')
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="{ten_r}" fill="#ffffff"/>')
        parts.append(
            f'<text x="4" y="{cy + 1.5}" font-size="2.2" font-family="Arial" fill="#666">{i+1}</text>'
        )
    parts.append("</g>")
    parts.append(
        f'<text x="{cx}" y="3.2" text-anchor="middle" font-size="2" font-family="Arial" fill="#444">'
        f"E10  6.1 mm black  0.5 mm 10-dot  pitch {pitch} mm  web {w} mm  print 100%</text>"
    )
    parts.append("</svg>")
    return "\n".join(parts)


def _pdf_stream_target() -> bytes:
    """A4 page, 120 mm column, 5 targets, millimetres via 72/25.4 pt."""
    # PDF user space points. We'll set a mm coordinate system.
    # 1 mm = 72/25.4 pt
    mm = 72.0 / 25.4
    a4w, a4h = 210.0, 297.0
    cmds = []
    def T(x, y):
        return x * mm, y * mm

    # white background
    cmds.append("1 1 1 rg 0 0 210 297 re f")
    # crop marks for 120 mm web, centred
    x0 = (a4w - P.PAPER_WIDTH) / 2.0
    y0 = 20.0
    w = P.PAPER_WIDTH
    n = 5
    h = n * P.ADVANCE_MM
    cmds.append("0 0 0 RG 0.2 w")
    # frame
    cmds.append(f"{x0} {y0} {w} {h} re S")
    # holes
    cmds.append("0.15 w")
    for i in range(int(h / P.HOLE_PITCH) + 1):
        y = y0 + 6.35 + i * P.HOLE_PITCH
        if y > y0 + h - 1:
            break
        for hx in (x0 + P.HOLE_EDGE, x0 + w - P.HOLE_EDGE):
            r = P.HOLE_DIA / 2.0
            # circle approx 4 beziers
            k = 0.552284749831 * r
            cmds.append(
                f"{hx+r} {y} m {hx+r} {y+k} {hx+k} {y+r} {hx} {y+r} c "
                f"{hx-k} {y+r} {hx-r} {y+k} {hx-r} {y} c "
                f"{hx-r} {y-k} {hx-k} {y-r} {hx} {y-r} c "
                f"{hx+k} {y-r} {hx+r} {y-k} {hx+r} {y} c S"
            )
    # targets (PDF y from bottom — y0 is bottom of strip)
    for i in range(n):
        cy = y0 + P.ADVANCE_MM * (i + 0.5)
        cx = x0 + w / 2.0
        r = 6.1 / 2.0
        k = 0.552284749831 * r
        cmds.append("0 0 0 rg")
        cmds.append(
            f"{cx+r} {cy} m {cx+r} {cy+k} {cx+k} {cy+r} {cx} {cy+r} c "
            f"{cx-k} {cy+r} {cx-r} {cy+k} {cx-r} {cy} c "
            f"{cx-r} {cy-k} {cx-k} {cy-r} {cx} {cy-r} c "
            f"{cx+k} {cy-r} {cx+r} {cy-k} {cx+r} {cy} c f"
        )
        r = 0.5 / 2.0
        k = 0.552284749831 * r
        cmds.append("1 1 1 rg")
        cmds.append(
            f"{cx+r} {cy} m {cx+r} {cy+k} {cx+k} {cy+r} {cx} {cy+r} c "
            f"{cx-k} {cy+r} {cx-r} {cy+k} {cx-r} {cy} c "
            f"{cx-r} {cy-k} {cx-k} {cy-r} {cx} {cy-r} c "
            f"{cx+k} {cy-r} {cx+r} {cy-k} {cx+r} {cy} c f"
        )
    # note: content stream uses mm because we wrap with cm scale
    stream = "\n".join(cmds).encode("ascii")
    # Better: apply mm scale in content stream
    header = f"{mm:.8f} 0 0 {mm:.8f} 0 0 cm\n".encode("ascii")
    return header + stream


def write_pdf(path: Path, stream: bytes, page_pt=(595.27, 841.89)) -> None:
    w, h = page_pt
    objects = []

    def obj(payload: bytes) -> int:
        objects.append(payload)
        return len(objects)

    obj(b"<< /Type /Catalog /Pages 2 0 R >>")
    obj(b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>")
    obj(
        f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {w:.2f} {h:.2f}] "
        f"/Contents 4 0 R /Resources << >> >>".encode("ascii")
    )
    obj(f"<< /Length {len(stream)} >>\nstream\n".encode("ascii") + stream + b"\nendstream")

    out = bytearray(b"%PDF-1.4\n")
    offsets = [0]
    for i, payload in enumerate(objects, start=1):
        offsets.append(len(out))
        out += f"{i} 0 obj\n".encode("ascii") + payload + b"\nendobj\n"
    xref = len(out)
    out += f"xref\n0 {len(objects)+1}\n".encode("ascii")
    out += b"0000000000 65535 f \n"
    for off in offsets[1:]:
        out += f"{off:010d} 00000 n \n".encode("ascii")
    out += f"trailer << /Size {len(objects)+1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode(
        "ascii"
    )
    path.write_bytes(out)


def drawing_svg(name: str, title: str, lines: list[str], w=220.0, h=200.0) -> str:
    body = "\n".join(lines)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}">
  <rect width="100%" height="100%" fill="white"/>
  <text x="8" y="8" font-size="4" font-family="Arial">{_esc(title)}</text>
  <text x="8" y="13" font-size="2.5" font-family="Arial">E10  units mm  do not scale</text>
  {body}
</svg>
"""


def dim(x1, y1, x2, y2, label, side=6) -> str:
    return (
        f'<g stroke="#000" stroke-width="0.2" fill="none">'
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>'
        f'</g>'
        f'<text x="{(x1+x2)/2}" y="{(y1+y2)/2 - 1}" font-size="2.4" font-family="Arial" text-anchor="middle">{label}</text>'
    )


def plate_drawing() -> str:
    ox, oy = 15, 25
    W, H = P.PLATE_W / 1.2, P.PLATE_H / 1.2  # still 1:1? Plan wants mm drawings. Use 1:1.
    ox, oy = 10, 16
    s = 1.0
    W, H = P.PLATE_W * s, P.PLATE_H * s
    lines = [
        f'<rect x="{ox}" y="{oy}" width="{W}" height="{H}" fill="none" stroke="#000" stroke-width="0.4"/>'
    ]
    for x, y in (P.SUPPLY_XY, P.TRACTOR_XY, P.TAKEUP_XY):
        lines.append(
            f'<circle cx="{ox+x}" cy="{oy+H-y}" r="{P.BEARING_OD/2}" fill="none" stroke="#000" stroke-width="0.3"/>'
        )
        lines.append(
            f'<circle cx="{ox+x}" cy="{oy+H-y}" r="{P.SHAFT_D/2}" fill="none" stroke="#000" stroke-width="0.3"/>'
        )
    for x, y in P.CORNER_HOLES:
        lines.append(
            f'<circle cx="{ox+x}" cy="{oy+H-y}" r="2.15" fill="none" stroke="#000" stroke-width="0.25"/>'
        )
    lines.append(dim(ox, oy + H + 6, ox + W, oy + H + 6, f"{P.PLATE_W:.0f}"))
    lines.append(dim(ox - 8, oy, ox - 8, oy + H, f"{P.PLATE_H:.0f}"))
    labels = [
        (P.SUPPLY_XY, "supply 8 mm / 608ZZ"),
        (P.TRACTOR_XY, "tractor 8 mm / 608ZZ"),
        (P.TAKEUP_XY, "take-up 8 mm / 608ZZ"),
    ]
    for (x, y), lab in labels:
        lines.append(
            f'<text x="{ox+x+14}" y="{oy+H-y}" font-size="2.4" font-family="Arial">{lab}</text>'
        )
    lines.append(
        f'<text x="{ox}" y="{oy+H+14}" font-size="2.4" font-family="Arial">'
        f"plate t={P.PLATE_T}  boss h={P.BOSS_H}  bearing pocket Ø{P.BEARING_BORE} × {P.BEARING_W} deep</text>"
    )
    return drawing_svg("side_plate", "Side plate (left shown, inner face)", lines, 230, 220)


def sprocket_drawing() -> str:
    ox, oy = 70, 80
    r = P.HUB_OD / 2
    lines = [
        f'<circle cx="{ox}" cy="{oy}" r="{r}" fill="none" stroke="#000" stroke-width="0.4"/>',
        f'<circle cx="{ox}" cy="{oy}" r="{P.FLANGE_OD/2}" fill="none" stroke="#000" stroke-width="0.25"/>',
        f'<circle cx="{ox}" cy="{oy}" r="{P.SHAFT_D/2}" fill="none" stroke="#000" stroke-width="0.3"/>',
        f'<circle cx="{ox}" cy="{oy}" r="{P.PITCH_R:.3f}" fill="none" stroke="#c00" stroke-width="0.2" stroke-dasharray="2 1"/>',
    ]
    for i in range(P.PIN_COUNT):
        a = math.radians(i * 30)
        px = ox + P.PITCH_R * math.cos(a)
        py = oy + P.PITCH_R * math.sin(a)
        lines.append(
            f'<circle cx="{px}" cy="{py}" r="{P.PIN_D/2}" fill="none" stroke="#000" stroke-width="0.25"/>'
        )
    lines.append(
        f'<text x="10" y="18" font-size="2.6" font-family="Arial">pitch Ø {P.PITCH_DIA:.3f}  hub Ø {P.HUB_OD}  '
        f"12× Ø{P.PIN_D}×{P.PIN_LEN} steel  width {P.SPROCKET_W}</text>"
    )
    lines.append(
        f'<text x="10" y="24" font-size="2.6" font-family="Arial">one tooth = {P.HOLE_PITCH} mm paper; '
        f"{P.CAM_LOBES} lobes → {P.ADVANCE_MM} mm</text>"
    )
    return drawing_svg("sprocket", "Tractor sprocket hub", lines, 140, 140)


def assembly_drawing() -> str:
    lines = [
        '<rect x="20" y="40" width="200" height="180" fill="none" stroke="#000" stroke-width="0.4"/>',
        f'<circle cx="{20+P.SUPPLY_XY[0]}" cy="{40+180-P.SUPPLY_XY[1]}" r="45" fill="none" stroke="#888" stroke-dasharray="2 2"/>',
        f'<circle cx="{20+P.TAKEUP_XY[0]}" cy="{40+180-P.TAKEUP_XY[1]}" r="45" fill="none" stroke="#888" stroke-dasharray="2 2"/>',
        f'<circle cx="{20+P.TRACTOR_XY[0]}" cy="{40+180-P.TRACTOR_XY[1]}" r="{P.HUB_OD/2}" fill="none" stroke="#000" stroke-width="0.5"/>',
        f'<rect x="210" y="{40+180-P.TRACTOR_XY[1]-40}" width="8" height="80" fill="none" stroke="#000"/>',
        '<text x="20" y="30" font-size="3" font-family="Arial">left side view  1:1 mm on 200×180 plate</text>',
        f'<text x="{20+P.SUPPLY_XY[0]-10}" y="{40+180-P.SUPPLY_XY[1]+4}" font-size="2.5">supply</text>',
        f'<text x="{20+P.TRACTOR_XY[0]-10}" y="{40+180-P.TRACTOR_XY[1]-28}" font-size="2.5">tractor</text>',
        f'<text x="{20+P.TAKEUP_XY[0]-10}" y="{40+180-P.TAKEUP_XY[1]+4}" font-size="2.5">take-up</text>',
        '<text x="222" y="90" font-size="2.5">window</text>',
        f'<text x="20" y="232" font-size="2.5">inner width {P.INNER_WIDTH}  paper {P.PAPER_WIDTH}  '
        f"shafts 8 mm  608ZZ</text>",
    ]
    return drawing_svg("assembly", "Overall assembly — left side", lines, 250, 250)


def exploded_drawing() -> str:
    items = [
        (30, 40, "left plate + cam + KW11"),
        (90, 40, "supply shaft + hubs"),
        (150, 40, "tractor shaft + sprockets"),
        (30, 100, "take-up + slip clutch"),
        (90, 100, "right plate + motor"),
        (150, 100, "window + front cover"),
        (30, 160, "electronics box"),
        (90, 160, "M4 spacers ×4"),
        (150, 160, "paper roll 120 mm"),
    ]
    lines = []
    for x, y, lab in items:
        lines.append(
            f'<rect x="{x}" y="{y}" width="50" height="40" fill="none" stroke="#000" stroke-width="0.3"/>'
        )
        lines.append(
            f'<text x="{x+25}" y="{y+22}" text-anchor="middle" font-size="2.2" font-family="Arial">{lab}</text>'
        )
    lines.append('<line x1="80" y1="60" x2="90" y2="60" stroke="#000" stroke-width="0.3"/>')
    lines.append('<line x1="140" y1="60" x2="150" y2="60" stroke="#000" stroke-width="0.3"/>')
    lines.append(
        '<text x="10" y="220" font-size="2.4" font-family="Arial">Assemble shafts through left plate, then right plate. '
        "See docs/assembly.md.</text>"
    )
    return drawing_svg("exploded", "Exploded assembly (schematic)", lines, 220, 230)


def motor_drawing() -> str:
    lines = [
        '<rect x="40" y="40" width="50" height="50" fill="none" stroke="#000" stroke-width="0.4"/>',
        '<text x="65" y="68" text-anchor="middle" font-size="3">37 mm</text>',
        '<text x="65" y="74" text-anchor="middle" font-size="2.4">gearbox</text>',
        '<line x1="90" y1="65" x2="130" y2="65" stroke="#000" stroke-width="1.2"/>',
        '<text x="100" y="60" font-size="2.4">6 mm D-shaft</text>',
        '<rect x="130" y="54" width="28" height="22" fill="none" stroke="#000"/>',
        '<text x="144" y="68" text-anchor="middle" font-size="2.2">coupling</text>',
        '<line x1="158" y1="65" x2="210" y2="65" stroke="#000" stroke-width="2"/>',
        '<text x="170" y="58" font-size="2.4">8 mm tractor shaft</text>',
        '<text x="20" y="110" font-size="2.5">motor_mount saddles the 37 mm OD, M3 to right plate on 44 mm square.</text>',
        '<text x="20" y="118" font-size="2.5">Coaxial with TRACTOR_XY = '
        f"{P.TRACTOR_XY} on the plate.</text>",
    ]
    return drawing_svg("motor_mount", "Motor mounting", lines, 230, 140)


def roller_drawing() -> str:
    lines = [
        f'<text x="10" y="20" font-size="2.6" font-family="Arial">Tractor shaft {P.SHAFT_TRACTOR_L:.0f} mm × Ø8</text>',
        f'<text x="10" y="28" font-size="2.6">Supply shaft {P.SHAFT_SUPPLY_L:.0f} mm × Ø8</text>',
        f'<text x="10" y="36" font-size="2.6">Take-up shaft {P.SHAFT_TAKEUP_L:.0f} mm × Ø8</text>',
        '<text x="10" y="50" font-size="2.6">Stack from cam side:</text>',
        '<text x="10" y="58" font-size="2.6">cam 8 → plate 6 → collar 8 → sprocket 12 → paper 96 → sprocket 12 → collar 8 → plate 6 → pulley 12 → coupling 28</text>',
        f'<text x="10" y="72" font-size="2.6">Sprocket pitch Ø {P.PITCH_DIA:.3f}  pin circle span {P.HOLE_ROW_SPAN} mm</text>',
        '<text x="10" y="86" font-size="2.6">GT2 16T printed pulleys, 6 mm belt, felt slip clutch on take-up.</text>',
        '<text x="10" y="100" font-size="2.6">No smooth pinch rollers in the feed path.</text>',
    ]
    return drawing_svg("transmission", "Roller and transmission", lines, 230, 120)


def schematic_svg() -> str:
    return """<svg xmlns="http://www.w3.org/2000/svg" width="280mm" height="180mm" viewBox="0 0 280 180">
  <rect width="100%" height="100%" fill="white"/>
  <text x="8" y="8" font-size="4" font-family="Arial">E10 control schematic — 12 V</text>
  <g fill="none" stroke="#000" stroke-width="0.4" font-family="Arial">
    <rect x="10" y="20" width="40" height="22"/>
    <text x="30" y="33" text-anchor="middle" font-size="3" fill="#000" stroke="none">12V 2A</text>
    <rect x="60" y="20" width="28" height="22"/>
    <text x="74" y="33" text-anchor="middle" font-size="3" fill="#000" stroke="none">F1 D1</text>
    <rect x="100" y="18" width="55" height="50"/>
    <text x="127" y="32" text-anchor="middle" font-size="3" fill="#000" stroke="none">TLC555</text>
    <text x="127" y="40" text-anchor="middle" font-size="2.4" fill="#000" stroke="none">R1+RV1 C1</text>
    <text x="127" y="48" text-anchor="middle" font-size="2.4" fill="#000" stroke="none">T=1.1RC</text>
    <rect x="170" y="18" width="50" height="50"/>
    <text x="195" y="36" text-anchor="middle" font-size="3" fill="#000" stroke="none">CD4013</text>
    <text x="195" y="46" text-anchor="middle" font-size="2.4" fill="#000" stroke="none">SET / RESET</text>
    <rect x="230" y="22" width="40" height="40"/>
    <text x="250" y="40" text-anchor="middle" font-size="3" fill="#000" stroke="none">IRLZ44</text>
    <text x="250" y="48" text-anchor="middle" font-size="2.4" fill="#000" stroke="none">+ D3</text>
    <rect x="230" y="80" width="40" height="22"/>
    <text x="250" y="94" text-anchor="middle" font-size="3" fill="#000" stroke="none">MOTOR</text>
    <rect x="100" y="85" width="55" height="28"/>
    <text x="127" y="102" text-anchor="middle" font-size="3" fill="#000" stroke="none">KW11 cam</text>
    <rect x="20" y="85" width="40" height="22"/>
    <text x="40" y="99" text-anchor="middle" font-size="3" fill="#000" stroke="none">PAUSE</text>
    <rect x="20" y="115" width="40" height="22"/>
    <text x="40" y="129" text-anchor="middle" font-size="3" fill="#000" stroke="none">ADVANCE</text>
    <rect x="100" y="125" width="18" height="14"/><text x="109" y="135" text-anchor="middle" font-size="2.2" fill="#000" stroke="none">G</text>
    <rect x="122" y="125" width="18" height="14"/><text x="131" y="135" text-anchor="middle" font-size="2.2" fill="#000" stroke="none">Y</text>
    <rect x="144" y="125" width="18" height="14"/><text x="153" y="135" text-anchor="middle" font-size="2.2" fill="#000" stroke="none">R</text>
    <line x1="50" y1="31" x2="60" y2="31"/>
    <line x1="88" y1="31" x2="100" y2="31"/>
    <line x1="155" y1="36" x2="170" y2="36"/>
    <line x1="220" y1="36" x2="230" y2="36"/>
    <line x1="250" y1="62" x2="250" y2="80"/>
    <line x1="127" y1="68" x2="127" y2="85"/>
    <line x1="155" y1="99" x2="185" y2="99"/>
    <line x1="185" y1="99" x2="185" y2="68"/>
    <line x1="60" y1="96" x2="100" y2="43"/>
    <line x1="60" y1="126" x2="185" y2="55"/>
  </g>
  <text x="8" y="160" font-size="2.5" font-family="Arial">Cam pulse (C2) resets FF and retriggers 555. Falling 555 output (C4) sets FF. See electronics/circuit.md.</text>
  <text x="8" y="168" font-size="2.5" font-family="Arial">Do not substitute a delay-relay module for the cam latch.</text>
</svg>
"""


def wiring_svg() -> str:
    return """<svg xmlns="http://www.w3.org/2000/svg" width="240mm" height="150mm" viewBox="0 0 240 150">
  <rect width="100%" height="100%" fill="white"/>
  <text x="8" y="8" font-size="4" font-family="Arial">E10 field wiring</text>
  <g font-family="Arial" font-size="2.6">
    <text x="10" y="24">Adapter 12V+  —red—  F1  —  D1  —  12V rail (box)</text>
    <text x="10" y="32">Adapter 12V−  —black—  GND rail</text>
    <text x="10" y="44">Motor +  —orange—  12V rail</text>
    <text x="10" y="52">Motor −  —brown—  MOSFET drain  (source to GND, D3 flyback)</text>
    <text x="10" y="64">KW11 COM  —grey—  12V rail</text>
    <text x="10" y="72">KW11 NO   —white—  C2  —  CD4013 RESET and 555 TRIG (see circuit.md)</text>
    <text x="10" y="84">PAUSE toggle  —  555 pin4 and CD4013 CLR to GND when paused</text>
    <text x="10" y="92">ADVANCE button  —  12V through 10k into CD4013 SET</text>
    <text x="10" y="108">Green LED  12V—2.2k—LED—GND</text>
    <text x="10" y="116">Yellow LED  555 pin3—2.2k—LED—GND</text>
    <text x="10" y="124">Red LED  CD4013 Q—2.2k—LED—GND</text>
    <text x="10" y="140">Twist motor pair. Keep cam pair short. Insulate MOSFET tab.</text>
  </g>
</svg>
"""


def main() -> None:
    TARGET.mkdir(parents=True, exist_ok=True)
    DRAW.mkdir(parents=True, exist_ok=True)
    ELEC.mkdir(parents=True, exist_ok=True)
    (TARGET / "master.svg").write_text(target_svg(), encoding="utf-8")
    write_pdf(TARGET / "master.pdf", _pdf_stream_target())
    (DRAW / "side_plate.svg").write_text(plate_drawing(), encoding="utf-8")
    (DRAW / "sprocket.svg").write_text(sprocket_drawing(), encoding="utf-8")
    (DRAW / "assembly.svg").write_text(assembly_drawing(), encoding="utf-8")
    (DRAW / "exploded.svg").write_text(exploded_drawing(), encoding="utf-8")
    (DRAW / "motor_mount.svg").write_text(motor_drawing(), encoding="utf-8")
    (DRAW / "transmission.svg").write_text(roller_drawing(), encoding="utf-8")
    (ELEC / "schematic.svg").write_text(schematic_svg(), encoding="utf-8")
    (ELEC / "wiring.svg").write_text(wiring_svg(), encoding="utf-8")
    print("artwork written")


if __name__ == "__main__":
    main()
