# Calculations and Reference Numbers

These are the worked numbers behind the drawing. Values come from the nominal
sizes in [design notes](design-notes.md). They were checked with
`tools/generate_blueprints.py`. Use them as a study reference, not as
manufacturing data.

## 1. Unit conversions and the A19 size

Lamp size codes describe the glass envelope. For an **A19** lamp, the number
"19" is the globe diameter in eighths of an inch:

```
Ø = 19 / 8 inch
  = 2.375 in
  = 2.375 × 25.4 mm
  = 60.325 mm  ≈  Ø60 mm
```

This is why the globe is drawn at Ø60. The "A" is the traditional pear-shaped
bulb silhouette.

Metric and imperial links used in this project:

| Value | mm | inch |
|---|---|---|
| 1 inch | 25.4 | 1.000 |
| A19 globe diameter | 60.3 | 2.375 |
| E26 base diameter | 26.0 | 1.024 |
| Overall height (model) | 110.0 | 4.331 |
| Globe diameter (model) | 60.0 | 2.362 |

## 2. Glass profile length (arc length)

The outline has 10 profile points per side. The script samples the smooth curve
and adds up the segment lengths:

```
Right-hand profile length  ≈ 101.1 mm
Full outline (both sides)  ≈ 202.1 mm
```

Practical use: this is the glass length a glassblower or a 2D cutting template
would follow. For a 3D revolve, the **profile** is the right-hand curve only.

## 3. Enclosed volume and front-view area of the glass

Treat the right-hand profile as a curve `r(y)` from y = 27 to y = 110 and
revolve it about the centerline:

```
V = π ∫ r(y)² dy        (y = 27 … 110)
  ≈ 147.4 cm³  (full solid of revolution, no wall thickness)

Projected front-view area:
A = ∫ 2·r(y) dy
  ≈ 37.8 cm²
```

Wall thickness matters in 3D. Using an inner offset of `t` from the outer profile:

| Glass wall `t` | Inner volume | Glass material volume (V − V_inner) |
|---|---|---|
| 0.50 mm | 141.5 cm³ | ≈ 5.9 cm³ |
| 0.75 mm | 138.6 cm³ | ≈ 8.8 cm³ |
| 1.00 mm | 135.7 cm³ | ≈ 11.7 cm³ |

A real A19 wall is about **0.5–1.0 mm** thick. The table shows why the wall
is thin: even 1 mm of glass adds about 12 cm³ of material.

## 4. Support wires

Each support wire runs from the stem top to the filament end:

```
Start  (1.6, 43.0)
End    (13.0, 76.0)

Δx = 11.4 mm
Δy = 33.0 mm
Length = √(11.4² + 33.0²) = √(129.96 + 1089.0) = √1218.96
       ≈ 34.91 mm
```

Angle from vertical: `atan(11.4 / 33.0) ≈ 19.1°`.
So each wire is about **34.9 mm** long, and the pair opens up like a narrow "V".

## 5. Filament and screw thread

**Filament (graphic).** Span 26 mm, 6 full waves:

```
Wavelength = 26 / 6 = 4.33 mm per cycle
Amplitude  = 1.6 mm  (peak to peak 3.2 mm)
Curve length is ≈ 2–3 % longer than the straight span (small amplitude)
```

**Screw thread (graphic vs. real).** In 2D the thread is five slanted lines.
They rise 1.0 mm over 26 mm of width:

```
Slope angle = atan(1.0 / 26.0) = 2.20°
```

That slope only makes the thread look right in 2D. A real E26 base uses a
helical thread with a pitch of about **2.82 mm** (about 9 threads per 25.4 mm).
For Phase 2, model the thread as a true helix:

```
Threads over a 13 mm barrel ≈ 13 / 2.82 ≈ 4.6 turns
```

A 2D drawing with 5 slanted lines is therefore a good visual match.

## 6. Tolerance stack-up (base height)

The base height is a chain of features. With a general tolerance of ±0.5 mm on
each step:

| Feature | Nominal | Tolerance |
|---|---|---|
| Contact dome | 6.0 | ±0.5 |
| Taper | 3.0 | ±0.5 |
| Thread barrel | 12.0 | ±0.5 |
| Collar to rim | 6.0 | ±0.5 |
| **Total (worst case)** | **27.0** | **±2.0** |

Worst-case stack = sum of tolerances. In practice, steps are not independent:
the base is one turned part, so the total height should be toleranced once
(27.0 ±0.5) instead of tolerancing each step. This is a useful lesson for the
next drawing: **do not over-dimension a chain**.

## 7. Electrical order-of-magnitude check (example only)

For a 60 W lamp on a 120 V supply:

```
Current at full brightness:  I = P / V = 60 / 120 = 0.50 A
Hot resistance:              R = V² / P = 120² / 60 = 240 Ω
Cold resistance:             ≈ 1/10 to 1/15 of hot ≈ 16 – 24 Ω
```

The cold resistance is much lower, so the switch-on current (the "inrush")
is several times the running current. This does not change the drawing, but it
is the reason the filament is a long, thin tungsten coil and not a short thick
wire. Numbers are nominal examples for a standard 60 W lamp. See
[electrical notes](electrical-notes.md).
