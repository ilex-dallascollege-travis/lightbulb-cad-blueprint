# Learning Log — Growth Journal

A short record of what changed in this project, what I learned and what comes
next. Dates follow the repository history.

## 2026-12-08 — Start: structure first

**What I did**
- Created the repository and folder structure: `cad/`, `drawings/`, `renders/`, `docs/`.
- Wrote the first README with the goal, scope and milestones.

**What I learned**
- A clear folder plan makes later work faster. Each file type has one home.
- Writing the milestone list first gave me a checklist to work against.

**Open at that point**
- No drawing yet. Only the roadmap.

## 2026-12-22 — First AutoCAD views

**What I did**
- Drew the first rough front-view layout in AutoCAD Web (`Lightbulb_01.dwg`).
- Drew a detailed front view with the filament, support wires, stem and
  screw-base thread lines (`Lightbulb_Front_02.dwg`).
- Saved PNG renders of both views in `renders/`.
- Updated the milestones in the README.

**What I learned**
- Start with the centerline and the main sizes (height, width), then add detail.
- Symmetrical shapes are faster with `MIRROR` than drawing both sides.
- Smooth glass shapes need a spline, not a chain of straight lines.
- The thread on a screw base is a 2D symbol. A real thread is a helix.

**Challenges**
- The globe shape took several tries to look like a pear and not an egg.
- The base rim and collar needed clean joins so the outline reads as one part.

## 2026-12-23 — Supporting documents and reference sheets

**What I did**
- Planned three hand-drawn study sketches: front study, cutaway study and
  perspective study. They will be added as `drawings/SK-001` to `SK-003`.
- Produced two annotated blueprint sheets with title blocks, notes and a parts
  list: LB-001 (dimensioned front view) and LB-002 (component breakdown), each
  as PDF and PNG.
- Wrote the documentation set: project brief, design notes, calculations, bill
  of materials, electrical notes, AutoCAD command reference and this log.
- Renamed the render files with a clear numbering scheme.
- Added `tools/generate_blueprints.py` to regenerate LB-001 and LB-002 and keep
  the numbers consistent with the docs.

**What I learned**
- A drawing is only half the work. Notes, a parts list and a title block make it
  readable by someone else.
- Check numbers before drawing them: the A19 code (19/8 inch = Ø60 mm) explains
  the globe size, and the tolerance stack shows why over-dimensioning is bad.
- Listing the parts in order before drawing makes the breakdown clear:
  envelope, filament, wires, stem, base, contact.
- Keeping one source for the numbers (the script and the docs) stops the drawing
  and the notes from drifting apart.
- File names matter for a portfolio: `LB-001_...` and `SK-001_...` sort well and
  show what the file is at a glance.

**Challenges**
- Making the leader lines point to the right feature on LB-002. Each callout
  had to land on a real point of the drawing.
- Keeping the general notes and the title block clear of the dimension lines.

## Skills gained so far

| Skill | First used | Evidence |
|---|---|---|
| Repository organisation | 2026-12-08 | Folder structure, README |
| AutoCAD 2D drafting (line, circle, arc, spline, trim, mirror) | 2026-12-22 | `cad/Lightbulb_Front_02.dwg` |
| Dimensioning and units | 2026-12-22 | 110, 83, 27, Ø60, Ø26 on LB-001 |
| Technical writing | 2026-12-23 | Docs in `docs/` |
| Working with formulas and checks | 2026-12-23 | `docs/calculations.md` |
| Small script to produce repeated sheets | 2026-12-23 | `tools/generate_blueprints.py` |

## Next steps (Phase 2)

- [ ] Measure one real A19/E26 lamp and record actual sizes in the design notes.
- [ ] Check the layer names in the `.dwg` files against the layer plan.
- [ ] Add top and side views for third-angle projection.
- [ ] Model the bulb in 3D: revolve the glass profile, sweep the coil as a helix.
- [ ] Mark the electrical terminals on the assembly drawing.
- [ ] Export one portfolio sheet that shows the whole project on a single page.
