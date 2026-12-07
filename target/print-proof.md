# Target print proof

Master files: `master.svg`, `master.pdf`. Both are **1:1 millimetres**.

## Artwork (locked)

- White background.
- Filled black circle **6.1 mm** diameter (20 % of ISSF 30.5 mm 10 m black).
- White knockout **0.5 mm** diameter on the same centre (ISSF 10-dot).
- No other rings, numbers, or logos.
- Repeat pitch **50.8 mm**.
- Web **120 mm**. ISO 2784 hole marks in both margins (4.0 mm, 12.7 mm pitch, 6.0 mm from edge).
- Crop / splice marks on the back-side layer only in the SVG (`id="guides"`). Turn that layer off for production print if the converter punches holes themselves.

## Process

| Use | Process | Resolution |
|---|---|---|
| Minimum | Mono laser on 80 GSM | 600 dpi, proof required |
| Recommended DIY | Mono laser | 1200 dpi |
| Production roll | Offset or flexo on 80 GSM continuous | Commercial plate |

Inkjet is not recommended: the 0.5 mm knockout fills.

## Proof measurements (do this once per printer)

Print `master.pdf` at **100 % scale, no fit-to-page**. Under a loupe or 0.05 mm caliper:

| Feature | Spec | Fail if |
|---|---|---|
| Black OD | 6.1 ± 0.15 mm | < 5.9 or > 6.3 |
| White 10-dot OD | 0.5 ± 0.1 mm | filled in, or > 0.7 |
| Pitch, three repeats | 50.8 ± 0.3 mm | scale was “fit to page” |
| Hole-row span | 108 ± 0.5 mm | |

If the white dot is gone, raise laser density down a notch or switch to 1200 dpi. If the black is brown, the toner/ink is wrong; use true black only.
