# Project Brief — Lightbulb CAD Blueprint

| Field | Value |
|---|---|
| Project | Lightbulb CAD Blueprint |
| Author | Ilex Travis (Dallas College) |
| Phase | Phase 1 — CAD & Electrical Foundations |
| Primary tool | AutoCAD (Web) |
| Reference sheet | [LB-001](../drawings/LB-001_Lightbulb_FrontView_Annotated.pdf) |
| Last update | 2026-12-23 |

## 1. Purpose

This project is a study of a simple, everyday object: an incandescent lightbulb.
The goal is to practice the full 2D drafting workflow, from a rough layout to a
dimensioned, annotated blueprint that another person can read.

The project also records my progress. Each new drawing, note and render shows
one more skill learned.

## 2. Scope

In scope:

- 2D orthographic front view of a single incandescent lamp assembly.
- Nominal dimensions for the glass envelope, filament, support wires, stem and
  E26 screw base.
- Annotated reference sheets, hand-drawn study sketches and PNG/PDF exports.
- Supporting documents: design notes, calculations, bill of materials,
  electrical notes, command reference and a learning log.

Out of scope (for Phase 1):

- 3D models, assemblies and photorealistic renders.
- Manufacturing drawings with full GD&T (geometric dimensioning and tolerancing).
- Electrical design, simulation or safety certification.

## 3. Reference object

The drawing uses **nominal A19-style incandescent lamp sizes with an E26
medium screw base**. Values are rounded for study purposes. Verify each value
against a real lamp before any 3D modeling (see [design notes](design-notes.md)
and [calculations](calculations.md)).

## 4. Deliverables

| Type | File | Status |
|---|---|---|
| Native CAD | `cad/Lightbulb_01.dwg` — rough layout | Done |
| Native CAD | `cad/Lightbulb_Front_02.dwg` — detailed front view | Done |
| Render | `renders/01_RoughLayout_FrontView.png` | Done |
| Render | `renders/02_Detailed_FrontView.png` | Done |
| Hand sketch | `drawings/SK-001` — Front Study (to draw by hand) | Planned |
| Hand sketch | `drawings/SK-002` — Cutaway Study (to draw by hand) | Planned |
| Hand sketch | `drawings/SK-003` — Perspective Study (to draw by hand) | Planned |
| Blueprint sheet | [LB-001 Annotated Front View](../drawings/LB-001_Lightbulb_FrontView_Annotated.pdf) (PNG + PDF) | Done |
| Blueprint sheet | [LB-002 Component Breakdown](../drawings/LB-002_Lightbulb_ComponentBreakdown.pdf) (PNG + PDF) | Done |
| Docs | `docs/` — brief, design notes, calculations, BOM, electrical notes, commands, learning log | Done |

## 5. Success criteria

- The front view is symmetrical about the centerline and reads clearly at a glance.
- Every key size has a dimension with units (mm) and a stated tolerance.
- The parts in the drawing match the bill of materials and the parts list on LB-002.
- A reader who has never seen the project can understand the goal, the sizes and
  the reasoning from the README and the docs alone.

## 6. Constraints and assumptions

- AutoCAD Web was used. Some desktop-only tools (for example, advanced dimension
  styles or plotting setups) are not available in the browser version.
- Dimensions are nominal and assumed from public lamp standards and a typical
  A19/E26 lamp. They are not measured from a specific physical part yet.
- The screw thread is drawn as graphic slant lines in 2D. It is not a true helix.
- The annotated sheets LB-001 and LB-002 are generated from a script
  (`tools/generate_blueprints.py`) so that the drawing and the numbers stay
  consistent with this documentation.
