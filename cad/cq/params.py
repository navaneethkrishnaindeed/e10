"""Single source of truth for E10 dimensions (millimetres)."""

from __future__ import annotations

import math

# --- Paper / ISO 2784 ---
PAPER_WIDTH = 120.0
PAPER_THICKNESS = 0.10
HOLE_DIA = 4.0
HOLE_PITCH = 12.7
HOLE_EDGE = 6.0  # centreline from web edge
HOLE_ROW_SPAN = PAPER_WIDTH - 2.0 * HOLE_EDGE  # 108
PIN_COUNT = 12
ADVANCE_PITCHES = 4
ADVANCE_MM = ADVANCE_PITCHES * HOLE_PITCH  # 50.8
CAM_LOBES = 3  # 360 / 3 = 120 deg = 4 pitches

PITCH_DIA = PIN_COUNT * HOLE_PITCH / math.pi  # 48.511
PITCH_R = PITCH_DIA / 2.0

# --- Sprocket ---
HUB_OD = 45.0
SPROCKET_W = 12.0
PIN_D = 3.0
PIN_LEN = 10.0
PIN_PROTRUDE = 5.0
PIN_DRILL = 2.95
FLANGE_OD = 52.0
FLANGE_T = 1.5

# --- Frame ---
PLATE_W = 200.0  # depth, X (back → front)
PLATE_H = 200.0  # height, Z in world / Y in print
PLATE_T = 6.0
BOSS_H = 8.0
BOSS_OD = 28.0
BEARING_ID = 8.0
BEARING_OD = 22.0
BEARING_W = 7.0
BEARING_BORE = 22.15
SHAFT_D = 8.0
SHAFT_BORE = 8.20
GAP_PLATE_TO_PAPER = 15.0
INNER_WIDTH = 2.0 * GAP_PLATE_TO_PAPER + PAPER_WIDTH  # 150

# Shafts sit BELOW the 80 mm aiming window so pellets cannot hit them.
# Plate coords: X = back→front, Y = bottom→top (= world Z).
SUPPLY_XY = (48.0, 42.0)
TRACTOR_XY = (138.0, 48.0)
TAKEUP_XY = (170.0, 34.0)
# Above the 80 mm window (Z=100–180). Sleeve OD 20: bottom at Z=178.
IDLER_XY = (188.0, 188.0)
IDLER_SLEEVE_L = 22.0

SHAFT_XY = (SUPPLY_XY, TRACTOR_XY, TAKEUP_XY, IDLER_XY)

# Spacers: none cross the aiming rectangle. Front-top rod deleted on purpose.
CORNER_HOLES = (
    (14.0, 14.0),    # rear bottom
    (186.0, 14.0),   # front bottom (below window)
    (14.0, 186.0),   # rear top (behind the trap plate)
)
M4_CLR = 4.3
M3_CLR = 3.3
M3_TAP = 2.5

# Shaft cut lengths
SHAFT_SUPPLY_L = INNER_WIDTH + 2 * PLATE_T + 16.0  # 178 → cut 180
SHAFT_TRACTOR_L = INNER_WIDTH + 2 * PLATE_T + 36.0  # 198 → cut 200
SHAFT_TAKEUP_L = INNER_WIDTH + 2 * PLATE_T + 26.0  # 188 → cut 190
SHAFT_IDLER_L = INNER_WIDTH + 2 * PLATE_T + 16.0

# Visual paper path
SUPPLY_ROLL_OD = 78.0
TAKEUP_ROLL_OD = 50.0
IDLER_OD = 20.0
PAPER_SHOW_T = 0.8  # thicker than 0.10 so the web is visible in STEP
TRAY_EXPLODE_X = 40.0  # pull the drawer forward in the assembly

# --- Motor (37 mm gearbox, 6 mm D-shaft) ---
MOTOR_OD = 37.0
MOTOR_SHAFT_D = 6.0
COUPLING_L = 28.0
COUPLING_OD = 22.0

# --- Cam ---
CAM_HUB_R = 18.0
CAM_LOBE_R = 8.0
CAM_LOBE_OFFSET = 16.0
CAM_T = 8.0

# --- Window (front plane). Aiming centre well above every shaft. ---
WINDOW = 80.0
WINDOW_FRAME_T = 8.0
WINDOW_CZ = 140.0  # world Z / plate Y of aperture centre
WINDOW_Z0 = WINDOW_CZ - WINDOW / 2.0  # 100
WINDOW_Z1 = WINDOW_CZ + WINDOW / 2.0  # 180

# --- Pellet trap (4.5 mm air-rifle, ~7 J). Steel is bought, not printed. ---
TRAP_STEEL_T = 4.0
TRAP_STEEL_W = 130.0  # must stay inside INNER_WIDTH 150
TRAP_STEEL_H = 130.0
TRAP_ANGLE_DEG = 35.0  # from vertical; kicks pellets down into the tray
TRAP_RUBBER_T = 3.0

# --- Hubs / roll ---
CORE_ID = 32.0
HUB_CORE_OD = 31.6
MAX_ROLL_OD = 90.0

# --- Print ---
BED = 220.0


def sprocket_y_from_left_inner() -> float:
    """Y of left sprocket mid-plane from left inner face."""
    return GAP_PLATE_TO_PAPER + HOLE_EDGE


def summary() -> str:
    lines = [
        f"paper_width={PAPER_WIDTH}",
        f"hole_row_span={HOLE_ROW_SPAN}",
        f"pitch_dia={PITCH_DIA:.3f}",
        f"advance={ADVANCE_MM}",
        f"inner_width={INNER_WIDTH}",
        f"plate={PLATE_W}x{PLATE_H}x{PLATE_T}",
        f"shafts supply/tractor/takeup/idler={SHAFT_SUPPLY_L:.0f}/{SHAFT_TRACTOR_L:.0f}/{SHAFT_TAKEUP_L:.0f}/{SHAFT_IDLER_L:.0f}",
        f"sprocket_y={sprocket_y_from_left_inner()}",
        f"window_z={WINDOW_Z0:.0f}..{WINDOW_Z1:.0f} centre={WINDOW_CZ}",
        f"tractor_z={TRACTOR_XY[1]} (must be < {WINDOW_Z0})",
        f"idler_z={IDLER_XY[1]} (must be > {WINDOW_Z1})",
        f"bed_ok_plates={PLATE_W <= BED and PLATE_H <= BED}",
    ]
    return "\n".join(lines)


if __name__ == "__main__":
    print(summary())
