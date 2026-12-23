# Lightbulb CAD Blueprint

**A 2D CAD and drafting study of an incandescent lightbulb**

| | |
|---|---|
| **Author** | Ilex Travis — Dallas College |
| **Status** | Phase 1 complete · Phase 2 planned |
| **Phase** | Phase 1 — CAD & Electrical Foundations |
| **Tools** | AutoCAD (Web), hand sketching, Python (matplotlib) for annotation sheets |
| **Units** | Millimeters (mm) |
| **Reference object** | A19-style incandescent lamp, E26 medium screw base |

---

## Overview

This project takes one everyday object — an incandescent lightbulb — and works
through the full drafting process: planning, hand sketches, a native AutoCAD
model, and finally an annotated blueprint with a title block and parts list.
The repository also keeps the working documents behind the drawing: design
notes, calculations, a bill of materials, electrical notes and a learning log.

The goal is not only a finished sheet. It is a clear record of how the drawing
was planned, measured and checked, and of what I learned along the way.

## Project at a glance

| Stage | Output | Where |
|---|---|---|
| Plan | Goal, scope, milestones | [docs/project-brief.md](docs/project-brief.md) |
| Sketch | Hand-drawn study sketches (planned) | [drawings/](drawings/) — names `SK-001` to `SK-003` reserved |
| Model | 2 AutoCAD `.dwg` files | [cad/](cad/) |
| Render | Rough layout + detailed front view | [renders/](renders/) |
| Document | Geometry, numbers, parts, circuit, commands | [docs/](docs/) |
| Blueprint | 2 annotated sheets, PDF + PNG | [drawings/](drawings/) — `LB-001`, `LB-002` |

## Blueprint sheets

### LB-001 — Annotated Front View

Dimensioned front orthographic view: overall height 110, glass height 83, base
height 27, globe Ø60, base Ø26 (E26). Includes general notes, centerline and a
standard title block.

[![LB-001 Annotated Front View](drawings/LB-001_Lightbulb_FrontView_Annotated.png)](drawings/LB-001_Lightbulb_FrontView_Annotated.pdf)

**Open:** [PDF](drawings/LB-001_Lightbulb_FrontView_Annotated.pdf) · [PNG](drawings/LB-001_Lightbulb_FrontView_Annotated.png)

### LB-002 — Component Breakdown

The same front view with six numbered callouts and a parts list that matches
the [bill of materials](docs/bill-of-materials.md).

[![LB-002 Component Breakdown](drawings/LB-002_Lightbulb_ComponentBreakdown.png)](drawings/LB-002_Lightbulb_ComponentBreakdown.pdf)

**Open:** [PDF](drawings/LB-002_Lightbulb_ComponentBreakdown.pdf) · [PNG](drawings/LB-002_Lightbulb_ComponentBreakdown.png)

## Hand-drawn study sketches

Hand-drawn pencil studies (front study, cutaway study and perspective study) are
planned for the next update. They will be added as `SK-001`, `SK-002` and
`SK-003` in [drawings/](drawings/).

## AutoCAD progress renders

| [01 — Rough layout](renders/01_RoughLayout_FrontView.png) | [02 — Detailed front view](renders/02_Detailed_FrontView.png) |
|:-:|:-:|
| <img src="renders/01_RoughLayout_FrontView.png" width="380"> | <img src="renders/02_Detailed_FrontView.png" width="380"> |
| First blocking in AutoCAD Web (`Lightbulb_01.dwg`) | Full outline with filament, stem and base (`Lightbulb_Front_02.dwg`) |

The `.dwg` source files are in [cad/](cad/). Open them in AutoCAD or a free
DWG viewer. The PNG renders above show the same views without CAD software.

## Milestones

- [x] Research & reference specifications
- [x] Initial rough layout & calculations
- [x] Primary CAD or manual technical draft
- [x] Final annotated blueprint & exported renders
- [x] Supporting documents: design notes, calculations, BOM, electrical notes
- [ ] Hand-drawn blueprint studies (to draw by hand)
- [ ] Phase 2: 3D model, extra views, physical measurements

## Documentation

| Document | What it covers |
|---|---|
| [Project brief](docs/project-brief.md) | Goal, scope, deliverables, success criteria |
| [Design notes](docs/design-notes.md) | Dimension schedule, profile points, base build, layer plan |
| [Calculations](docs/calculations.md) | Unit conversions, arc length, volume, wire length, tolerance stack |
| [Bill of materials](docs/bill-of-materials.md) | Parts that match LB-002 |
| [Electrical notes](docs/electrical-notes.md) | Lamp circuit and how it maps to the drawing |
| [AutoCAD command reference](docs/autocad-command-reference.md) | Commands used and commands to learn next |
| [Learning log](docs/learning-log.md) | Dated growth journal and next steps |
| [Docs index](docs/README.md) | All links in one place |

## Directory layout

```
.
├── cad/          Native AutoCAD source files (.dwg)
├── drawings/     Blueprint sheets (LB-001, LB-002); hand-drawn sketches to be added as SK-###
├── renders/      PNG snapshots from AutoCAD
├── docs/         Brief, design notes, calculations, BOM, electrical notes, command reference, learning log
├── tools/        generate_blueprints.py — rebuilds LB-001 and LB-002
└── README.md
```

### File naming

| Prefix | Meaning | Example |
|---|---|---|
| `LB-###` | Blueprint sheet (annotation set) | `LB-001_Lightbulb_FrontView_Annotated.pdf` |
| `SK-###` | Hand-drawn sketch | `SK-002_HandDrawn_CutawayStudy.png` |
| `##_` | AutoCAD progress render, in order | `02_Detailed_FrontView.png` |
| `Lightbulb_` | Native CAD file | `Lightbulb_Front_02.dwg` |

## Project timeline

| Date | Step |
|---|---|
| 2026-12-08 | Repository structure and roadmap README |
| 2026-12-22 | First AutoCAD front view and detailed front view, with renders |
| 2026-12-23 | Annotated sheets LB-001/LB-002 and full documentation set |

## How to rebuild the blueprint sheets

The annotated sheets are generated from one script so the numbers stay in
sync with the docs:

```bash
python3 -m pip install matplotlib
python3 tools/generate_blueprints.py
```

This writes `LB-001_*.png/.pdf` and `LB-002_*.png/.pdf` into `drawings/`.
Edit the geometry or notes at the top of the script, run it again, and the
sheets update. The calculation notes in [docs/calculations.md](docs/calculations.md)
use the same nominal sizes.

## Design notes in one paragraph

The model is a nominal A19-style lamp with an **E26 screw base**. The glass is
a pear shape with its widest point at **Ø60** (A19 = 19/8 inch = 60.3 mm) at
68 mm above the contact, and the glass top at **110 mm** overall. The base is
**27 mm** high and **Ø26** at the barrel. Inside, a Ø4.4 mm glass stem holds
two support wires (≈ 34.9 mm long) that carry a 26 mm coil at 76 mm height.
The 2D thread is shown with slanted graphic lines; a real E26 thread is a helix
with about 2.82 mm pitch, which is the main item for the 3D phase.

## Next steps

- Measure a real A19/E26 lamp and compare it with the dimension table.
- Add top and side views for third-angle projection.
- Build the 3D model: revolve the glass profile and sweep the filament as a helix.
- Mark the electrical terminals on the assembly drawing.

---

*Built as part of a Dallas College CAD learning path.*
