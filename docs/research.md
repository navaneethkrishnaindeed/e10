# Stage A — Research

Sources and supplier classes as of December 2026. Prices are typical Indian retail (Robu, Robokits, Amazon.in, IndiaMART) and will move.

## 1. Target geometry

ISSF General Technical Rules 6.3.4.3 (10 m air rifle):

- Black aiming mark (rings 4–9): **30.5 mm ± 0.1 mm** outside diameter.
- 10-zone: **0.5 mm ± 0.1 mm** diameter. It is a **white dot**, not a black ring.
- Scoring-ring line weight (rings 1–9): 0.1–0.2 mm.
- Minimum visible card: 80 mm × 80 mm.

This machine is for **2 m** practice. Angular size of the 30.5 mm black at 10 m equals a **6.1 mm** black at 2 m (20 %). The 10-dot stays **0.5 mm** physical, as specified.

Master art (see `target/`): filled 6.1 mm black circle, 0.5 mm white knockout, no other scoring rings, no decoration.

## 2. Printing the 0.5 mm 10-dot

| Process | 0.5 mm knockout | Contrast | Home-workshop | Verdict |
|---|---|---|---|---|
| 300 dpi inkjet | ~6 px; fills in | Variable | Yes | Fail |
| 600 dpi mono laser | ~12 px | High | Yes | Minimum acceptable if loupe-proofed |
| 1200 dpi mono laser | ~24 px | High | Yes | Recommended for DIY |
| Offset / flexo (continuous stationery) | Plate-limited, typically better than 0.1 mm | High | No (send out) | Best for production rolls |
| Thermal POS | Soft edge, fades | Poor | Yes | Reject |

**Minimum acceptable resolution: 600 dpi laser**, measured: white-dot diameter 0.4–0.6 mm on three consecutive prints.

**Recommended: 1200 dpi laser** for prototypes; **offset or flexo** on 80 GSM continuous stationery for replacement rolls.

Do not use thermal paper. Do not add grey fills or drop shadows; they destroy contrast at 2 m.

## 3. Paper materials

| Material | Surface | Feed | Opacity | Tear at holes | India availability | Cost | Notes |
|---|---|---|---|---|---|---|---|
| 80 GSM matte uncoated woodfree / maplitho | Matte, laser/inkjet | Good | Adequate | Good | Plotter rolls, cut sheets | Low | **Selected** |
| 70 GSM 1-ply computer stationery | Matte | Tractor-ready | Marginal show-through | Fair | Fanfold, widely sold | Lowest | Prototype COTS option |
| 60 GSM POS/woodfree roll | Matte | Thin, curls | Poor | Tears at 4 mm holes | 57/80/105 mm rolls | Low | Too light |
| Reinforced-margin continuous (mylar edge) | Matte centre | Excellent | Good | Excellent | Custom, rare | High | Overkill |
| Thermal POS roll | Shiny, heat-sensitive | Easy | Good | Fair | Everywhere | Low | Reject (print + fade) |
| 90–100 GSM plotter | Matte | Stiff | Excellent | Excellent | Oddy / maplitho rolls | Medium | Optional if 80 GSM curls |

**Selected: 80 GSM matte uncoated woodfree, 1-ply, ~0.10 mm thick.**

Reasons: printable black, enough opacity that a spent target behind the window does not ghost, stiff enough for 12.7 mm pin pitch, cheap.

### Roll geometry (selected)

| Spec | Value | Reason |
|---|---:|---|
| Web width | 120 mm | Compact; 6.1 mm black has generous margin; CAD `paper_width` can rebuild 241 mm |
| Hole rows | Both edges, ISO 2784 | Positive feed, anti-skew |
| Hole Ø | 4.0 ± 0.1 mm | ISO 2784 |
| Hole pitch | 12.7 ± 0.05 mm | ISO 2784 |
| Hole centreline | 6.0 ± 0.7 mm from edge | ISO 2784 |
| Hole-row span | 108 mm | 120 − 2×6 |
| Grammage | 80 GSM | Opacity + stiffness |
| Thickness | ~0.10 mm | Consistent wrap on 45 mm hub |
| Core ID | 32 mm | Stronger than 25 mm POS cores; printed hubs fit |
| Max roll OD | 90 mm | Compact; ~45 m of 80 GSM × 120 mm |
| Curl | Low (woodfree, not thermal) | Presentation window stays flat |

Length on a 90 mm OD / 32 mm ID core, 80 GSM, 120 mm wide: about **45–50 m** (~880–980 targets at 50.8 mm pitch).

### Tractor holes: buy or make?

- **Fanfold 9.5 in × 11 in 1-ply computer paper with sprocket holes is a retail item in India** (Coimbatore, Pune, Mohali converters). Typical 70–80 GSM, ₹250–500 per 500-form pack.
- **Tractor-hole paper in a 120 mm roll is not a retail SKU.** The same converters will custom-print and punch it (MOQ applies).
- **Prototype path:** laser-print A4 80 GSM → cut 120 mm strips → splice → punch with `jigs/punch_jig`.
- **Production path:** send `target/master.pdf` to a continuous-stationery printer; specify ISO 2784 holes, 120 mm gross width, 50.8 mm image pitch, 32 mm core.

### Suggested Indian supplier classes

| Need | Where |
|---|---|
| Fanfold tractor paper | Focus Print Forms (Coimbatore), Vinayaka Continuous Stationery (Pune), RP Paper Impex (Mohali), IndiaMART “1 ply computer stationery 80 GSM” |
| Custom printed 120 mm roll | Same converters; ask for custom width + sprocket punch + rewind |
| 80 GSM plotter/maplitho roll (plain) | Oddy / Atul Paper (Sonipat), local CAD-plotter shops; slit to 120 mm |
| A4 80 GSM laser | Any stationer |

## 4. Motors (India, typical 2026 street prices)

| Type | Example SKU | Torque | Speed | Driver | Noise | Price | Fit |
|---|---|---|---|---|---|---|---|
| N20 micro geared DC | 12 V 100 RPM | ~0.5–1.5 kg·cm stall | High | MOSFET | Quiet | ₹80–150 | Too weak, plastic gears |
| JGA25-370 geared DC | 12 V 30 RPM | Rated ~1 kg·cm, stall ~4 | 30 RPM | MOSFET | Low | ₹350–450 | **Minimum-cost; torque-marginal** |
| 37 mm metal-gear DC | 12 V 20–30 RPM | Rated ≥5 kg·cm typical | 20–30 RPM | MOSFET | Low-medium | ₹400–600 | **Recommended** |
| NEMA 17 stepper | 4.2 kg·cm hold | Holding, not running | Needs step pulses | A4988/TB6600 | Medium | ₹400–800 + driver | Accurate; extra electronics |
| 28BYJ-48 + ULN2003 | ~0.3 kg·cm | 4–15 RPM geared | ULN2003 | Medium | ₹150 | Weak, 5 V, not dual-shaft friendly |

See `docs/calculations.md` for the torque budget. Recommended motor: **37 mm 12 V 30 RPM metal-gear, rated ≥5 kg·cm** (Robu / local “37GB 12V 30RPM”). Shaft usually 6 mm D-cut.

## 5. Transmission hardware

| Arrangement | Reliability | Complexity | Cost | Notes |
|---|---|---|---|---|
| Printed spur gears as reduction | Poor (wear) | Medium | Low | Not used as the reduction |
| Timing belt tractor drive | Good | Medium | Medium | Used only for take-up slip drive |
| Direct-drive from geared motor | Good | Low | Low | **Selected for tractor shaft** |
| GT2 16T printed pulleys | Fair | Low | Low | Take-up only, with felt slip clutch |
| 608ZZ bearings + 8 mm silver steel | Excellent | Low | Low | All rotating shafts |

## 6. Electronics (no ESP32)

Long 555 delays need a **CMOS** 555 (TLC555 / LMC555 / ICM7555). Bipolar NE555 leaks and drifts on a 47 µF electrolytic.

Off-the-shelf “NE555 0–60 s relay modules” are delay-on or delay-off. They **cannot** stop a motor on a cam pulse. The control board is a small discrete circuit (see `electronics/`).

## 7. Commercial analogues (paper feed, not scoring)

- Dot-matrix tractor units (Epson, TVS): dual pin feed, 12.7 mm pitch — geometry copied (ISO 2784).
- Label rewinders: supply + slip-clutch take-up — clutch idea copied.
- 35 mm film sprockets: radial pins, wrap engagement — sprocket idea copied.
- Slide-projector cam index: motor runs until a cam switch — electronics idea copied.

No camera, no EST, no Wi-Fi.
