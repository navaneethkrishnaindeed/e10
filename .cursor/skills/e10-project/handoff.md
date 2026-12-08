# Agent handoff (learned on this machine)

Facts later agents keep getting wrong:

1. **`E10_assembly.step` is not what you slice.** Give the printer `cad/stl/*.stl` per `PRINT_LIST.txt`.
2. Early STEP had three disconnected paper boxes and a tray not under the plate. Current model is one web + hopper drawer. Do not revert to three islands.
3. First tractor layout put the 8 mm shaft **in the window**; pellets would hit it. Tractor is now Z=48; paper comes from a **top idler**, down the window, then to the tractor.
4. Trap plate must be **thin in X, 130 mm in Y**. A +Y rotation made a grey triangle sticking through the side.
5. Lids stay **exploded** so the user can see inside.
6. Drive is **GT2 belt + clutch**, not connecting gears. Motor gearbox is already the reduction.
7. Sprocket STL is a hub with pin **holes**; teeth are bought dowels. Current STEP also instances 24 pin solids.
8. `paper_guide_rear` is a printed part; it must stay in the assembly if the print list still has it.
9. Architecture.md still describes an older “sprocket then window” order. **CAD path wins.**
10. No live-fire or measurement validation has been done. Punch-jig vs sprocket pitch, cam vs 6.1 mm in the window, and clutch are unproven.
11. User wants answers short and literal; say when something is visual-only or untested.
12. 2 m use with a 10 m FWB 900 + Centra Spy zero: white `aim_slider` with a **1.22 mm** black (not 6.1 mm) on a Z-only centreline rail (slot 155–205, default Z≈185); paper hit is 6.1 mm at Z=140. Front cover is notched so it does not hide the aim plate. Do not add left/right travel.

Python that works here: `C:\Users\NavaneethKrishna\AppData\Local\Programs\Python\Python312\python.exe`.
