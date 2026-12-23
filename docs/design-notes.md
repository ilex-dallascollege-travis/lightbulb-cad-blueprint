# Design Notes — Geometry, Dimensions and Drafting Conventions

These notes explain how the lightbulb drawing is built and why the numbers are
what they are. The model is a **front orthographic view** of a nominal A19-style
incandescent lamp with an E26 screw base. All units are **millimeters**.

## 1. Dimension schedule

Origin: bottom center of the lamp (bottom of the contact dome, on the centerline).
`y` is the height above the origin. `x` is the horizontal offset from the centerline.

| ID | Feature | Value | Notes |
|---|---|---|---|
| A | Overall height | 110.0 | Contact bottom to top of glass |
| B | Glass envelope height | 83.0 | Base top rim to top of glass (110 − 27) |
| C | Globe diameter | Ø60.0 | Maximum diameter, at y = 68 |
| D | Screw base height | 27.0 | Contact bottom to top rim |
| E | Screw base barrel diameter | Ø26.0 | E26 medium screw base |
| F | Base collar diameter | Ø28.0 | Top rim that meets the glass |
| G | Bottom contact | Ø10.0, 6.0 high | Rounded solder dome |
| H | Glass stem | Ø4.4 | Two lines at x = ±2.2 |
| I | Stem top (pinch) height | 42.0 | Small ellipse cap |
| J | Support wire ends | x = ±13.0, y = 76.0 | Wires start at x = ±1.6, y = 43.0 |
| K | Filament height | 76.0 | Center of the wave |
| L | Filament span | 26.0 | x = −13.0 to +13.0 |
| M | Filament wave | amplitude 1.6, 6 cycles | Graphic coil, wavelength 4.33 |

General tolerance: **±0.5 mm**, stated in note 2 on sheet LB-001.

## 2. Glass envelope profile

The glass outline is a smooth pear shape. It is defined by the right-hand
profile points (x = radius, y = height) and mirrored about the centerline:

| y | 27 | 34 | 44 | 56 | 68 | 78 | 88 | 97 | 104.5 | 110 |
|---|---|---|---|---|---|---|---|---|---|---|
| **x (radius)** | 13.0 | 15.0 | 22.0 | 28.0 | **30.0** | 29.5 | 26.0 | 20.0 | 12.0 | 0.0 |

How to reproduce it in CAD:

1. Draw a vertical centerline through the origin.
2. Plot the profile points on the right of the centerline (use a construction
   layer or point marks).
3. Draw a smooth curve through the points: `SPLINE` (or `PLINE` with fit points).
4. Mirror the curve about the centerline (`MIRROR`) and join the halves.
5. Check that the widest point is exactly Ø60 and the top is at y = 110.

The shoulder (neck) is Ø26 where it enters the base, matching the E26 barrel,
and it tightens slightly to Ø30 just above the base rim. This gives the pear
shape its narrow waist.

## 3. Screw base construction

The E26 base is built from simple shapes, bottom to top:

| y range | Shape | Width |
|---|---|---|
| 0 – 3 | Bottom contact dome (ellipse, top half) | Ø10 |
| 3 – 6 | Contact shoulder | Ø10 → Ø11 |
| 6 – 9 | Taper to barrel | Ø11 → Ø26 |
| 9 – 21 | Thread barrel | Ø26 |
| 21 – 25 | Top collar | Ø28, chamfered top |
| 25 – 27 | Glass seat | Ø26 |

Thread lines: five slanted lines cross the barrel from lower left to upper right.
They rise 1.0 mm across 26 mm of width, a graphic slope of about **2.20°**.
This is a **symbol**, not a real thread (see [calculations §5](calculations.md)).

## 4. Internal parts

- **Stem (pinch):** two vertical lines at x = ±2.2 from the base top (y = 27) to
  y = 41, closed by a small horizontal ellipse at y = 42. In a real lamp this is
  where the glass is pressed around the lead wires to seal the bulb.
- **Support wires:** straight lines from (±1.6, 43) to (±13.0, 76). They hold the
  filament on the centerline and carry current to it.
- **Filament:** a sine-like curve across the top of the support wires,
  `y = 76 + 1.6·sin(2π·6·x/26)`, with short straight lead-ins at each end.

## 5. Drawing conventions used

| Item | Convention |
|---|---|
| Visible outlines | Continuous thick line (≈ 1.9 units in the script) |
| Internal parts | Continuous thin line |
| Dimension and extension lines | Continuous thin line, filled arrowheads |
| Centerline | Red chain line (long dash, short dash), extends ≈ 7 mm past the part |
| Dimensions | Value only, no unit on the line; units stated in the notes block |
| Diameters | Prefix Ø (for example Ø60) |
| Centerline symbol | ℄ |
| Title block | Bottom right: project, drawing no., revision, scale, sheet, units, view, author, date |
| General notes | Top right, numbered |

## 6. Layer plan (for the native CAD file)

| Layer | Color | Linetype | Use |
|---|---|---|---|
| `00-CENTER` | Red | CENTER | Centerlines and axes |
| `01-OUTLINE` | Black | Continuous | Visible object lines |
| `02-INTERNAL` | Grey / Black | Continuous | Filament, wires, stem |
| `03-DIMS` | Blue | Continuous | Dimensions |
| `04-NOTES` | Green | Continuous | Text, leaders, table |
| `05-CONSTRUCTION` | Light grey | Continuous | Profile points, guides (may be frozen) |

Keeping each type on its own layer is a habit I want to keep for every future
drawing. It makes it easy to turn off dimensions or notes before plotting.

## 7. Open questions and next checks

- [ ] Measure one real A19/E26 lamp with calipers and compare with the table.
- [ ] Confirm the true E26 pitch (≈ 2.82 mm) from a data sheet before 3D modeling.
- [ ] Add a top view and a side view (third-angle projection) in Phase 2.
- [ ] Decide how to show the filament coil in 3D: helix with a swept profile.
- [ ] Update the layer table above to match the actual layers in the `.dwg`
      files (names were drawn up after the first two files).

## 8. Revision history

| Rev | Date | Change |
|---|---|---|
| A | 2026-12-22 | First front view in AutoCAD Web (`Lightbulb_01`, `Lightbulb_Front_02`) |
| A | 2026-12-23 | Added annotated sheets LB-001/LB-002 and full documentation set |
