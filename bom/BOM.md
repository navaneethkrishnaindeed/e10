# Bill of materials (INR)

Prices are typical Indian retail, December 2026, GST-inclusive street numbers. They move. Two columns: **Min** (works, less margin) and **Rec** (recommended).

Paper printing is the swing item and is listed separately.

## Mechanical hardware

| Item | Spec | Qty | Min ₹ | Rec ₹ | Supplier class |
|---|---|---:|---:|---:|---|
| 8 mm silver steel / SS rod | 1 m, cut to 180/200/190 | 1 m | 180 | 280 | local hardware / bearing shop |
| 608ZZ bearings | 8×22×7 metal | 8 | 90 | 200 | Robu / local |
| M4 threaded rod | 1 m, cut 4× ~170 | 1 m | 40 | 60 | local |
| M4 nylock + washers | clutch + corners | 10 | 30 | 40 | local |
| Felt sheet | 1–2 mm, 100×100 | 1 | 40 | 80 | craft / hardware |
| GT2 belt 6 mm | closed ~200 mm, or 3 mm O-ring | 1 | 40 | 120 | Robu |
| Rubber feet | 12 mm | 4 | 20 | 40 | local |
| 32 mm cardboard cores | from plotter rolls | 2 | 0 | 20 | reuse |
| Trap steel plate | 140 × 130 × 4 mm mild steel | 1 | 80 | 150 | local fabricator |
| Trap rubber sheet | 3 mm, cut to plate | 1 | 40 | 80 | hardware |
| **Subtotal mechanical** | | | **560** | **1020** | |

## Motors and transmission

| Item | Spec | Qty | Min ₹ | Rec ₹ | Supplier class |
|---|---|---:|---:|---:|---|
| Geared DC motor | JGA25-370 12 V 30 RPM (min) / 37 mm 12 V 30 RPM ≥5 kg·cm (rec) | 1 | 370 | 550 | Robu / local robotics |
| Ø3 mm steel dowel | 10 mm long | 24 | 60 | 90 | hardware (cut from 3 mm rod) |
| M3 grub screws | 6 mm, coupling/hubs | 12 | 20 | 30 | local |
| **Subtotal drive** | | | **450** | **670** | |

## 3D printing

| Item | Spec | Qty | Min ₹ | Rec ₹ | Supplier class |
|---|---|---:|---:|---:|---|
| Filament | PLA ~350 g (min) / PETG ~400 g (rec) | 1 | 250 | 450 | local filament |
| **Subtotal print** | | | **250** | **450** | |

## Electronics

| Item | Spec | Qty | Min ₹ | Rec ₹ | Supplier class |
|---|---|---:|---:|---:|---|
| 12 V 2 A adapter | 5.5/2.1 jack | 1 | 200 | 250 | Amazon.in |
| CMOS 555 | TLC555 / LMC555 / ICM7555 | 1 | 25 | 40 | Robu |
| CD4013 | DIP14 | 1 | 15 | 20 | local |
| IRLZ44N | TO-220 | 1 | 40 | 50 | Robu |
| Passives + LEDs + diodes + caps | see electronics/bom.csv | 1 kit | 80 | 120 | local |
| 2 MΩ panel pot | linear 16 mm | 1 | 30 | 40 | local |
| KW11-3Z roller | cam | 1 | 15 | 20 | Robu |
| Toggle + momentary | START / ADVANCE | 2 | 30 | 45 | local |
| Perfboard, jack, fuse, terminals | | 1 | 80 | 120 | local |
| **Subtotal electronics** | | | **515** | **705** | |

## Paper and printing (per first roll)

| Item | Spec | Qty | Min ₹ | Rec ₹ | Supplier class |
|---|---|---:|---:|---:|---|
| 80 GSM A4 + DIY punch | ~50 m equivalent spliced | 1 | 200 | 200 | stationer |
| Fanfold 9.5 in 1-ply 70–80 GSM | prototype on 241 mm CAD rebuild | 1 pack | 350 | — | IndiaMART continuous stationery |
| Custom 120 mm printed roll, ISO holes | offset/flexo, 32 mm core | 1 | — | 800–2500 | Vinayaka / Focus / RP Paper |
| **Subtotal paper (first article)** | | | **200** | **800** | |

## Miscellaneous

| Item | Spec | Qty | Min ₹ | Rec ₹ | Supplier class |
|---|---|---:|---:|---:|---|
| M3 screws mixed | 8/12/16 mm, ~80 pcs | 1 kit | 80 | 120 | local |
| Heat-shrink, wire | 24 AWG | 1 | 40 | 60 | local |
| Hex keys | 1.5 / 2 / 2.5 mm | 1 | 40 | 80 | already owned often |
| **Subtotal misc** | | | **160** | **260** | |

## Totals

| Build | Mechanical | Drive | Print | Electronics | Paper | Misc | **Total** |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Minimum-cost** | 560 | 450 | 300 | 515 | 200 | 160 | **₹2 185** |
| **Recommended** | 1020 | 670 | 550 | 705 | 800 | 260 | **₹4 005** |

Custom production paper can push the first roll toward ₹2 500; hardware still sits well under ₹10 000. Reliability money is in the **37 mm motor, PETG, metal 608ZZ, steel pins**, not in a second microcontroller.

Minimum-cost torque is marginal (see `docs/calculations.md`). If the JGA25-370 stalls on a full roll, upgrade only the motor.
