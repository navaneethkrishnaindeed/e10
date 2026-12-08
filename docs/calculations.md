# Stage C — Engineering calculations

Units: mm, N, N·m, s. kg·cm shown in parallel because motor sellers in India quote that.

All CAD numbers live in `cad/cq/params.py`. If a constant changes, change it there and rebuild.

## 1. Assumptions

| ID | Assumption | Value | Notes |
|---|---|---:|---|
| A1 | Paper grammage | 80 g/m² | Selected stock |
| A2 | Paper thickness | 0.10 mm | Typical 80 GSM woodfree |
| A3 | Web width | 120 mm | Compact default |
| A4 | Max roll OD | 90 mm | Frame limit |
| A5 | Core OD (wound on) | 32 mm | Printed hub |
| A6 | Max remaining length | 50 m | See §2 |
| A7 | Operating web tension | 2–4 N | Below hole tear-out |
| A8 | Design tension | 4 N | Used for torque |
| A9 | Start / misalign factor | 3 | Binding, felt drag, clutch |
| A10 | Gravity | 9.81 m/s² | |
| A11 | Advance time target | 0.7–1.5 s | Gentle, no slap |
| A12 | Hole pitch | 12.7 mm | ISO 2784 |
| A13 | Pins per sprocket | 12 | |
| A14 | Advance | 4 pitches = 50.8 mm | |

## 2. Roll capacity

Paper volume on the core:

\[
V = L \cdot w \cdot t = 50 \times 0.120 \times 0.00010 = 6.0 \times 10^{-4}\ \mathrm{m}^3
\]

Annulus:

\[
\pi (R^2 - r^2) w = V \implies R^2 - r^2 = \frac{V}{\pi w} = 1.59 \times 10^{-3}\ \mathrm{m}^2
\]

\(r = 16\ \mathrm{mm} \Rightarrow R \approx 43\ \mathrm{mm}\) (OD 86 mm). Fits the 90 mm envelope.

Mass: \(m = 0.080 \times 0.120 \times 50 = 0.48\ \mathrm{kg}\).

Targets per roll at 50.8 mm: \(L / 0.0508 \approx 984\). At 40 s/target that is ~11 hours continuous — a bench figure, not a session plan.

## 3. Sprocket geometry

Pitch diameter for \(N\) pins at pitch \(p\):

\[
D_p = \frac{N p}{\pi} = \frac{12 \times 12.7}{\pi} = 48.511\ \mathrm{mm}
\]

\[
R_p = 24.256\ \mathrm{mm}
\]

Hub OD is 45.0 mm (radius 22.5 mm) so the paper sits on the pins, not stretched on a too-large drum.

Pin: Ø3.0 mm steel, 10 mm long, press-fit, radial protrusion to 27.5 mm (5.0 mm beyond hub). Hole Ø4.0 mm gives 0.5 mm radial clearance per side.

One increment:

\[
\theta = \frac{4}{12} \times 360^\circ = 120^\circ = \frac{2\pi}{3}\ \mathrm{rad}
\]

Arc = \(R_p \times \theta = 24.256 \times 2.0944 = 50.80\ \mathrm{mm}\). Matches 4 × 12.7.

## 4. Running torque at the tractor shaft

Force at the pitch radius: \(F = 4\ \mathrm{N}\) (A8).

\[
T_\mathrm{run} = F R_p = 4 \times 0.024256 = 0.097\ \mathrm{N\cdot m} = 0.99\ \mathrm{kg\cdot cm}
\]

(1 kg·cm = 0.0981 N·m.)

Supply inertia (order of magnitude): treat the full roll as a disk, \(I \approx \tfrac12 m R^2 = 0.5 \times 0.48 \times 0.043^2 = 4.4 \times 10^{-4}\ \mathrm{kg\cdot m}^2\).

Linear advance 50.8 mm in 1.0 s, accelerate in 0.15 s:

\[
a \approx \frac{0.0508}{0.15 \times 0.5}\ \text{(triangle)}\ \sim 0.7\ \mathrm{m/s}^2
\]

Paper linear: \(F_I = m a \approx 0.34\ \mathrm{N}\) — small next to 4 N tension.

**Design torque** with A9:

\[
T_\mathrm{des} = 3 \times 0.097 = 0.29\ \mathrm{N\cdot m} = 3.0\ \mathrm{kg\cdot cm}
\]

## 5. Motor selection against \(T_\mathrm{des}\)

| Motor | Rated | Stall | 30 RPM shaft | Margin vs 3.0 kg·cm rated |
|---|---:|---:|---|---|
| JGA25-370 12 V 30 RPM | ~1.0 kg·cm | ~4 | Direct | **0.3× — minimum-cost only** |
| 37 mm 12 V 30 RPM metal gear | ≥5 kg·cm typical | ≫10 | Direct | **≥1.6× — selected** |
| NEMA 17 4.2 kg·cm | 4.2 hold | n/a | Needs ~2:1 if running torque ~50 % hold | Not used |

Direct drive: no printed reduction. Coupling is a clamp, not a torque multiplier.

## 6. Speed

Motor 30 RPM no-load. Under load expect ~20–25 RPM.

Time for 120° at 25 RPM:

\[
t = \frac{120}{360} \times \frac{60}{25} = 0.80\ \mathrm{s}
\]

At 20 RPM: 1.00 s. Inside the 0.7–1.5 s window (A11).

Linear speed ~50.8 mm/s. Fine for 80 GSM.

## 7. Starting torque and current

Geared-DC stall current for a 37 mm 12 V unit is typically 1–2 A. Design PSU **12 V 2 A**. MOSFET and fuse sized for 2 A stall, 1 A fuse slow-blow (or 2 A if the fuse nuisance-trips on start — see electronics BOM).

Starting torque of the recommended motor exceeds \(T_\mathrm{des}\) with the gearbox already included. No extra reduction.

## 8. Power

Running: 12 V × 0.3 A ≈ 3.6 W during the ~1 s move, then ~0.5 W (timer + LEDs) for 39 s.

Average over a 40 s cycle: \((3.6 \times 1 + 0.5 \times 39) / 40 \approx 0.58\ \mathrm{W}\).

Idle-paused: ~0.4 W if 12 V remains applied.

## 9. Take-up slip clutch

Tractor linear speed \(v = \omega R_p\) is constant. Take-up radius grows from 16 mm to 43 mm, so required take-up ω falls by 43/16 ≈ 2.7×.

Belt ratio is 1:1 (two 16-tooth pulleys). The clutch must slip more as the roll grows.

Clutch torque must be:

- high enough to wind (overcome empty-core inertia + residual curl) ≈ 0.02–0.05 N·m
- lower than hole tear-out torque at the sprocket

Hole tear-out (order of magnitude): 80 GSM tear ~ 200–400 N/m × 2 mm engaged edge × 2 rows is not a clean model; bench limit is **no torn holes at 6 N web**. Clutch nylock is adjusted until take-up is taut and holes do not ovalise.

## 10. Shafts and bearings

Four 8 mm shafts (supply, tractor, take-up, idler), 608ZZ (8 × 22 × 7) each end.

Radial load per bearing ≪ 8 mm steel yield. 608ZZ dynamic rating is hundreds of newtons. No further strength calc required.

Shaft length (tractor), inner width 150 mm + 2 × 6 mm plates + 18 mm left cam stack + 18 mm right pulley/coupling stack = **198 mm**. Cut 8 mm rod to 200 mm.

## 11. Frame / bed fit

Side plate: 200 mm (depth) × 180 mm (height) × 6 mm. Ender-class bed 220 × 220. **One-piece plates.**

Machine outer width ≈ 150 inner + 12 plates + 40 motor + 20 cam ≈ **222 mm**. Motor hangs to the right; plates themselves are 162 mm across.

## 12. 2 m point of impact vs 10 m zero

FWB 900 sight height from barrel centre \(H = 60\ \mathrm{mm}\) at full raiser (factory 27, with raisers 40–60). Centra Spy clicks cannot take this offset.

Line of sight \(y=0\), bore at \(-H\), zero at 10 m, \(v \approx 168\ \mathrm{m/s}\):

\[
y(2) = -0.8 H + 0.2\,\mathrm{drop}(10) - \mathrm{drop}(2) \approx -45.2\ \mathrm{mm}
\]

Paper hit-black stays 6.1 mm at \(Z=140\). Aim plate is white; the aim black is \(6.1 \times 2/10 = 1.22\ \mathrm{mm}\) so it matches a 10 m inner-ring picture. Default \(Z = 185\); slot \(Z=155\ldots205\) (H ≈ 27–70 mm). Same CAD Y as the paper black. Velocity ±15 m/s moves the offset by < 0.5 mm. The front cover is cut out above the 80 mm window so the aim plate stays visible.

## 13. 555 timing

Monostable: \(T = 1.1\, R C\).

Selected: \(C = 47\ \mu\mathrm{F}\) (low-leakage electrolytic or film), \(R = R_s + R_\mathrm{pot}\), \(R_s = 220\ \mathrm{k}\Omega\), \(R_\mathrm{pot} = 2\ \mathrm{M}\Omega\) linear panel pot.

| | R | T |
|---|---:|---:|
| Minimum (pot 0) | 220 kΩ | 11.4 s |
| Default 40 s | 773 kΩ | 40.0 s (pot ≈ 28 % of 2 MΩ) |
| Maximum (pot 2 MΩ) | 2.22 MΩ | 115 s |

Mark the panel at 20 / 40 / 60 s after a stopwatch calibration. Electrolytic tolerance ±20 %; CMOS 555 is mandatory (see electronics).

## 14. Noise

Geared DC at 20–30 RPM: gearbox whine, estimated 40–55 dB at 1 m. Cam click once per cycle. No stepper resonance.

## 15. What was not guessed

Motor torque, sprocket diameter, RC values, roll OD, and shaft length all come from the equations above plus the ISO 2784 hole standard. If paper_width changes, `params.py` recomputes hole span, inner width, and shaft length; torque barely changes (tension is set by the clutch, not by width, until the web is very wide).
