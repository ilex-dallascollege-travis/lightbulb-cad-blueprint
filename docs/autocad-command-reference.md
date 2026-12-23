# AutoCAD Command Reference — What I Use and What I Am Learning

A personal cheat sheet. Every command here was used in, or is planned for, this
project. AutoCAD Web has a command line that accepts these names.

## Setup and organisation

| Command | What it does | Status |
|---|---|---|
| `UNITS` | Set the drawing units to millimeters and precision | Used |
| `LIMITS` | Set the drawing border size (A4 = 297 × 210 mm) | Used |
| `LAYER` | Create and manage layers (see layer plan in design notes) | Used |
| `LTSCALE` | Scale the dash pattern of centerlines and dashed lines | Learning |
| `OSNAP` / `OSMODE` | Snap to end, midpoint, center, intersection while drawing | Used |
| `ORTHO` | Lock the cursor to horizontal and vertical | Used |

## Drawing

| Command | What it does | Status |
|---|---|---|
| `LINE` | Draw straight segments (base, wires, stem) | Used |
| `CIRCLE` | Circle by center and radius (first rough layout) | Used |
| `ARC` | Arc by three points (early globe outline) | Used |
| `SPLINE` | Smooth curve through profile points (final glass shape) | Used |
| `PLINE` | Connected line and arc segments as one object | Learning |
| `ELLIPSE` | Oval shapes (bottom contact dome, stem cap) | Learning |
| `POINT` | Construction points for the glass profile | Learning |

## Editing

| Command | What it does | Status |
|---|---|---|
| `TRIM` | Cut away line parts that cross an outline | Used |
| `EXTEND` | Lengthen a line to meet another | Learning |
| `OFFSET` | Copy a curve at a distance (glass wall thickness) | Learning |
| `MIRROR` | Copy the glass profile to the other side of the centerline | Used |
| `JOIN` | Merge trimmed segments into one outline | Used |
| `FILLET` | Round a corner with a set radius | Learning |
| `MOVE` / `COPY` / `ROTATE` | Reposition or duplicate parts | Learning |
| `MATCHPROP` | Copy line properties from one object to another | Learning |
| `PURGE` | Remove unused layers and blocks before saving | Learning |
| `AUDIT` / `OVERKILL` | Check the file for errors and duplicate lines | Learning |

## Dimensions and notes

| Command | What it does | Status |
|---|---|---|
| `DIMLINEAR` | Horizontal and vertical dimensions (110, 83, 27) | Used |
| `DIMDIAMETER` | Diameter dimensions with the Ø symbol (Ø60, Ø26) | Learning |
| `DIMSTYLE` | Set text height, arrow size and units for all dimensions | Learning |
| `DIMCENTER` / `CENTERMARK` | Add a centerline symbol to circles | Learning |
| `MLEADER` / `QLEADER` | Leader line with text (part callouts) | Learning |
| `TEXT` / `MTEXT` | Notes block and title block text | Used |
| `TABLE` | Parts list table (item, name, qty, notes) | Learning |

## Output and checking

| Command | What it does | Status |
|---|---|---|
| `ZOOM` | Zoom to the drawing or to a detail | Used |
| `REGEN` | Redraw the screen after edits | Used |
| `SAVEAS` / `SAVE` | Save the `.dwg` file in `cad/` | Used |
| `PLOT` / `EXPORT` | Export to PDF or PNG for `renders/` and `drawings/` | Used |

## Shortcuts worth knowing

| Keys | Effect |
|---|---|
| `F3` | Toggle object snaps |
| `F8` | Toggle ortho mode |
| `F7` | Toggle grid |
| `Ctrl+Z` / `Ctrl+Y` | Undo / redo |
| `Esc` | Cancel the current command |
| `Space` or `Enter` | Repeat the last command |

## Notes for future me

1. **Set layers first.** Draw the centerline on its own layer before any outline.
2. **Mirror, don't redraw.** Draw the right half of a symmetrical shape and mirror it.
3. **Construction points save time.** Place a point layer for the profile, then
   fit a spline. Move the points instead of redrawing the curve.
4. **One dimension per feature.** Over-dimensioning a chain makes the total
   tolerance impossible to meet (see calculations §6).
5. **Save often.** `SAVEAS` into `cad/` with a clear name: `Lightbulb_Front_02.dwg`.
