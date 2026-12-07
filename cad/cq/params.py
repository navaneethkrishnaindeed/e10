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
PLATE_W = 200.0  # depth, X
PLATE_H = 180.0  # height, Y in print coords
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

# Bearing centres on the plate (X = back→front, Y = bottom→top)
SUPPLY_XY = (52.0, 56.0)
TRACTOR_XY = (112.0, 112.0)
TAKEUP_XY = (162.0, 56.0)

CORNER_HOLES = (
    (12.0, 12.0),
    (188.0, 12.0),
    (12.0, 168.0),
    (188.0, 168.0),
)
M4_CLR = 4.3
M3_CLR = 3.3
M3_TAP = 2.5

# Shaft cut lengths
SHAFT_SUPPLY_L = INNER_WIDTH + 2 * PLATE_T + 16.0  # 178 → cut 180
SHAFT_TRACTOR_L = INNER_WIDTH + 2 * PLATE_T + 36.0  # 198 → cut 200
SHAFT_TAKEUP_L = INNER_WIDTH + 2 * PLATE_T + 26.0  # 188 → cut 190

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

# --- Window ---
WINDOW = 80.0
WINDOW_FRAME_T = 8.0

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
        f"shafts supply/tractor/takeup={SHAFT_SUPPLY_L:.0f}/{SHAFT_TRACTOR_L:.0f}/{SHAFT_TAKEUP_L:.0f}",
        f"sprocket_y={sprocket_y_from_left_inner()}",
        f"bed_ok_plates={PLATE_W <= BED and PLATE_H <= BED}",
    ]
    return "\n".join(lines)


if __name__ == "__main__":
    print(summary())
