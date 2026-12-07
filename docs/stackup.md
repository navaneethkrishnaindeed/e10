# Dimensional stack-up

Checked against `cad/cq/params.py` after the CadQuery export (plates 200 × 180 × 14 mm with bosses, all parts ≤ 220 mm in X/Y).

| Check | Value | Result |
|---|---|---|
| Hole-row span | 120 − 2×6 = 108 mm | OK |
| Left sprocket mid-plane | 15 + 6 = 21 mm from left inner face | OK |
| Right sprocket mid-plane | 150 − 21 = 129 mm | OK |
| Mid-plane difference | 108 mm | matches ISO span |
| Pitch diameter | 12 × 12.7 / π = 48.511 mm | OK |
| 120° cam | 4 × 12.7 = 50.80 mm | OK |
| Tractor shaft | 150 + 12 + 36 = 198 mm (cut 200) | OK |
| Side plates on 220 bed | 200 × 180 | OK |
| Front cover width | 150 + 12 = 162 mm | OK |
| 608 pocket | Ø22.15 × 7 mm from inner boss face | OK |
| Shaft through | Ø8.20 mm | OK |

Export bbox (mm): side plates 200 × 180 × 14; sprocket Ø52 × 12; spacer Ø12 × 150 (print standing, Z on Ender-class is 250 mm).
