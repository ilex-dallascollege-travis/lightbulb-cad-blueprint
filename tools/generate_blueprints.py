#!/usr/bin/env python3
"""Generate the annotated engineering reference sheets for the lightbulb study.

Outputs (into drawings/):
  LB-001_Lightbulb_FrontView_Annotated.png / .pdf  - dimensioned front view
  LB-002_Lightbulb_ComponentBreakdown.png / .pdf    - numbered parts callouts

Reference geometry (all values in mm, nominal A19-style lamp with E26 base):
  overall height 110, glass envelope height 83, globe diameter 60,
  base height 27, base barrel diameter 26, screen diameter 10.

Requirements: Python 3, matplotlib, numpy.
Usage: python3 tools/generate_blueprints.py   (run from the repository root)
"""

from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, Rectangle
from matplotlib.transforms import Affine2D

OUT = Path(__file__).resolve().parent.parent / "drawings"

# ---------------------------------------------------------------- geometry ---
BASE_H = 27.0        # screw base height (bottom contact to top rim)
BASE_R = 13.25       # screw base barrel radius -> Ø26 (E26)
COLLAR_R = 14.0      # top collar radius -> Ø28
GLASS_H = 83.0       # visible glass height
TOTAL_H = BASE_H + GLASS_H  # 110
GLOBE_R = 30.0       # globe radius -> Ø60
FILAMENT_Y = 76.0    # filament height above bottom contact

# Right-hand side of the glass profile, bottom (neck) to top (dome).
GLASS_PROFILE = [
    (13.0, BASE_H),
    (15.0, 34.0),
    (22.0, 44.0),
    (28.0, 56.0),
    (GLOBE_R, 68.0),
    (29.5, 78.0),
    (26.0, 88.0),
    (20.0, 97.0),
    (12.0, 104.5),
]


def catmull_rom(points, samples=40):
    """Smooth open curve through the given points (Catmull-Rom spline)."""
    pts = np.asarray(points, float)
    ghost_start = 2 * pts[0] - pts[1]
    ghost_end = 2 * pts[-1] - pts[-2]
    full = np.vstack([ghost_start, pts, ghost_end])
    out = []
    for i in range(1, len(full) - 2):
        p0, p1, p2, p3 = full[i - 1], full[i], full[i + 1], full[i + 2]
        t = np.linspace(0, 1, samples, endpoint=False)[:, None]
        out.append(
            0.5
            * (
                2 * p1
                + (-p0 + p2) * t
                + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t**2
                + (-p0 + 3 * p1 - 3 * p2 + p3) * t**3
            )
        )
    out.append(pts[-1][None, :])
    return np.vstack(out)


def glass_outline():
    right = GLASS_PROFILE + [(0.0, TOTAL_H)]
    left = [(-x, y) for x, y in reversed(GLASS_PROFILE)]
    return catmull_rom(right + left)


# ------------------------------------------------------------- primitives ---
LW_OBJ = 1.9      # visible object lines
LW_INT = 1.1      # internal thin lines
LW_DIM = 0.8      # dimension / extension lines
LW_CENTER = 0.8


def draw_bulb(ax, ox=0.0, oy=0.0):
    """Draw the front orthographic view with its base centre at (ox, oy)."""
    tr = Affine2D().translate(ox, oy) + ax.transData

    def line(xs, ys, lw, z=3):
        ax.plot(xs, ys, color="black", lw=lw, zorder=z, transform=tr,
                solid_capstyle="round", solid_joinstyle="round")

    # --- glass envelope
    g = glass_outline()
    ax.plot(g[:, 0], g[:, 1], color="black", lw=LW_OBJ, solid_capstyle="round",
            zorder=4, transform=tr)

    # --- base: bottom contact dome
    ax.add_patch(Ellipse((0, 3.0), width=10.0, height=6.0, fill=False, lw=LW_OBJ,
                         zorder=3, transform=tr))
    line([-5.0, -5.0], [3.0, 1.6], LW_OBJ)
    line([5.0, 5.0], [3.0, 1.6], LW_OBJ)

    # --- base: tapered lower body (contact shoulder -> barrel)
    line([-5.0, -5.5], [3.0, 6.0], LW_OBJ)
    line([5.0, 5.5], [3.0, 6.0], LW_OBJ)
    line([-5.5, -BASE_R], [6.0, 9.0], LW_OBJ)
    line([5.5, BASE_R], [6.0, 9.0], LW_OBJ)

    # --- base: threaded barrel
    line([-BASE_R, -BASE_R], [9.0, 21.0], LW_OBJ)
    line([BASE_R, BASE_R], [9.0, 21.0], LW_OBJ)
    for y0 in (10.4, 12.8, 15.2, 17.6, 19.9):
        line([-BASE_R, BASE_R], [y0, y0 + 1.0], LW_INT)
    # thread crest ends (small step at the left and right edges)
    for y0 in (10.4, 12.8, 15.2, 17.6):
        line([-BASE_R - 0.7, -BASE_R], [y0 + 1.0] * 2, LW_INT)
        line([BASE_R, BASE_R + 0.7], [y0] * 2, LW_INT)

    # --- base: top collar / rim
    line([-COLLAR_R, COLLAR_R], [21.0] * 2, LW_OBJ)
    line([-COLLAR_R, -COLLAR_R], [21.0, 24.0], LW_OBJ)
    line([COLLAR_R, COLLAR_R], [21.0, 24.0], LW_OBJ)
    line([-COLLAR_R, -COLLAR_R + 1.5], [24.0, 25.0], LW_OBJ)
    line([COLLAR_R, COLLAR_R - 1.5], [24.0, 25.0], LW_OBJ)
    line([-COLLAR_R + 1.5, COLLAR_R - 1.5], [25.0] * 2, LW_OBJ)
    line([-13.0, 13.0], [BASE_H] * 2, LW_OBJ)

    # --- internal: glass stem (pinch)
    line([-2.2, -2.2], [BASE_H, 41.0], LW_INT, z=2)
    line([2.2, 2.2], [BASE_H, 41.0], LW_INT, z=2)
    ax.add_patch(Ellipse((0, 42.0), width=5.6, height=2.6, fill=False, lw=LW_INT,
                         zorder=2, transform=tr))

    # --- internal: support wires
    for sx in (-1, 1):
        line([sx * 1.6, sx * 13.0], [43.0, FILAMENT_Y], LW_INT, z=2)

    # --- internal: wavy coiled filament
    fx = np.linspace(-13.0, 13.0, 241)
    fy = FILAMENT_Y + 1.6 * np.sin(fx / 26.0 * 2 * np.pi * 6)
    ax.plot(fx, fy, color="black", lw=LW_INT, zorder=2, transform=tr)
    line([-14.6, -13.0], [FILAMENT_Y] * 2, LW_INT, z=2)
    line([13.0, 14.6], [FILAMENT_Y] * 2, LW_INT, z=2)

    # --- centerline (red, dash-dot)
    ax.plot(
        [0, 0],
        [-7.0, TOTAL_H + 7.0],
        color="#c0392b",
        lw=LW_CENTER,
        linestyle=(0, (14, 3, 2, 3)),
        zorder=5,
        transform=tr,
    )


def arrow(ax, tip, direction, size=2.6):
    """Small filled arrowhead with its tip at `tip`, pointing along `direction`."""
    d = np.asarray(direction, float)
    d = d / np.linalg.norm(d)
    n = np.array([-d[1], d[0]])
    p1 = np.asarray(tip) - d * size + n * size * 0.33
    p2 = np.asarray(tip) - d * size - n * size * 0.33
    ax.fill([tip[0], p1[0], p2[0]], [tip[1], p1[1], p2[1]], color="black", lw=0, zorder=6)


def dim_v(ax, x, y1, y2, ext_x, label, text_side=1, gap=1.5, over=1.5, fmt="{:.0f}"):
    """Vertical dimension between y1 and y2 at position x, extension lines from ext_x."""
    for y in (y1, y2):
        s = 1 if x > ext_x else -1
        ax.plot([ext_x + s * gap, x + s * over], [y, y], color="black", lw=LW_DIM, zorder=2)
    ax.plot([x, x], [y1, y2], color="black", lw=LW_DIM, zorder=2)
    arrow(ax, (x, y1), (0, -1))
    arrow(ax, (x, y2), (0, 1))
    ax.text(
        x + text_side * 2.2,
        (y1 + y2) / 2,
        fmt.format(abs(y2 - y1)),
        rotation=90,
        ha="center",
        va="center",
        fontsize=8.5,
        bbox=dict(facecolor="white", edgecolor="none", pad=0.5),
    )


def dim_h(ax, y, x1, x2, ext_y, label, text_side=1, gap=1.5, over=1.5):
    """Horizontal dimension between x1 and x2 at position y, extension lines from ext_y."""
    for x in (x1, x2):
        s = 1 if y > ext_y else -1
        ax.plot([x, x], [ext_y + s * gap, y + s * over], color="black", lw=LW_DIM, zorder=2)
    ax.plot([x1, x2], [y, y], color="black", lw=LW_DIM, zorder=2)
    arrow(ax, (x1, y), (-1, 0))
    arrow(ax, (x2, y), (1, 0))
    ax.text(
        (x1 + x2) / 2,
        y + text_side * 2.4,
        label,
        ha="center",
        va="center",
        fontsize=8.5,
        bbox=dict(facecolor="white", edgecolor="none", pad=0.5),
    )


def leader(ax, xy, xytext, label, fontsize=8.0, num=None):
    ax.annotate(
        label,
        xy=xy,
        xytext=xytext,
        fontsize=fontsize,
        ha="left" if xytext[0] >= xy[0] else "right",
        va="center",
        arrowprops=dict(arrowstyle="-|>", color="black", lw=LW_DIM, shrinkA=2, shrinkB=2),
        bbox=dict(facecolor="white", edgecolor="none", pad=0.4),
        zorder=7,
    )
    if num is not None:
        ax.add_patch(
            Ellipse((xytext[0] - 6.0 if xytext[0] >= xy[0] else xytext[0] + 6.0, xytext[1]),
                    width=6.5, height=5.5, fill=False, lw=0.9, zorder=7)
        )


# ------------------------------------------------------------ sheet frame ---
SHEET_W, SHEET_H = 297.0, 210.0
MARGIN = 10.0
DATE = "2026-12-23"
AUTHOR = "ILEX TRAVIS"
SCHOOL = "DALLAS COLLEGE"
PROJECT = "LIGHTBULB CAD BLUEPRINT"
PHASE = "PHASE 1 - CAD & ELECTRICAL FOUNDATIONS"


def new_sheet():
    fig = plt.figure(figsize=(SHEET_W / 25.4, SHEET_H / 25.4))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, SHEET_W)
    ax.set_ylim(0, SHEET_H)
    ax.set_aspect("equal")
    ax.axis("off")
    # outer trim + drawing border
    ax.add_patch(Rectangle((MARGIN, MARGIN), SHEET_W - 2 * MARGIN, SHEET_H - 2 * MARGIN,
                           fill=False, lw=1.6, color="black"))
    ax.add_patch(Rectangle((MARGIN + 3, MARGIN + 3), SHEET_W - 2 * MARGIN - 6,
                           SHEET_H - 2 * MARGIN - 6, fill=False, lw=0.5, color="black"))
    return fig, ax


def title_block(ax, dwg_no, sheet_title, sheet_no="1 OF 1", scale="1:1"):
    x0, y0, w, h = SHEET_W - MARGIN - 3 - 116, MARGIN + 3, 116, 36
    ax.plot([x0, x0 + w], [y0 + h, y0 + h], color="black", lw=1.4)
    ax.plot([x0, x0], [y0, y0 + h], color="black", lw=1.4)
    rows = [y0, y0 + 7.5, y0 + 15.0]          # bottom edge of each data row
    for y in (y0 + 7.5, y0 + 15.0, y0 + 22.5):
        ax.plot([x0, x0 + w], [y, y], color="black", lw=0.6)
    # header band (y0+22.5 .. y0+36)
    ax.text(x0 + 3, y0 + 30.8, PROJECT, fontsize=10.5, fontweight="bold", va="center")
    ax.text(x0 + w - 3, y0 + 30.8, dwg_no, fontsize=11, fontweight="bold", va="center", ha="right")
    ax.text(x0 + 3, y0 + 26.0, PHASE, fontsize=6.3, va="center", color="#333333")
    ax.text(x0, y0 + h + 2.0, sheet_title.upper(), fontsize=7.5, va="bottom", fontweight="bold")

    def cell(x, row_y, label, value):
        ax.text(x + 1.5, row_y + 5.2, label, fontsize=5.0, color="#555555", va="center")
        ax.text(x + 1.5, row_y + 2.2, value, fontsize=7.0, va="center")

    # vertical dividers
    for x in (x0 + 38, x0 + 76):
        ax.plot([x, x], [y0, y0 + 22.5], color="black", lw=0.6)
    cell(x0, rows[2], "DRAWN BY", AUTHOR)
    cell(x0 + 38, rows[2], "INSTITUTION", SCHOOL)
    cell(x0 + 76, rows[2], "DATE", DATE)
    cell(x0, rows[1], "DRAWING NO.", dwg_no)
    cell(x0 + 38, rows[1], "REVISION", "A")
    cell(x0 + 76, rows[1], "SCALE", scale)
    cell(x0, rows[0], "UNITS", "MILLIMETERS")
    cell(x0 + 38, rows[0], "SHEET", sheet_no)
    cell(x0 + 76, rows[0], "VIEW", "FRONT / 2D")
    return x0, y0, w, h


def notes_block(ax, lines, x=SHEET_W - MARGIN - 3 - 116, top=184):
    ax.text(x, top, "GENERAL NOTES", fontsize=7.5, fontweight="bold", va="top")
    ax.plot([x, x + 116], [top - 2.2, top - 2.2], color="black", lw=0.8)
    for i, line in enumerate(lines):
        ax.text(x, top - 6.2 - i * 4.3, line, fontsize=6.4, va="top")


# ---------------------------------------------------------------- sheet 1 ---
def build_sheet_1():
    fig, ax = new_sheet()
    ox, oy = 95.0, 32.0
    draw_bulb(ax, ox, oy)

    # --- glass height 83 and base height 27 (left chain)
    dim_v(ax, x=ox - 42, y1=oy + BASE_H, y2=oy + TOTAL_H, ext_x=ox - 14.0, label="83", text_side=-1)
    dim_v(ax, x=ox - 42, y1=oy, y2=oy + BASE_H, ext_x=ox - 14.0, label="27", text_side=-1)

    # --- overall height 110 (right side)
    dim_v(ax, x=ox + 42, y1=oy, y2=oy + TOTAL_H, ext_x=ox + 14.0, label="110")

    # --- globe diameter Ø60 (above)
    dim_h(ax, y=oy + TOTAL_H + 13.0, x1=ox - GLOBE_R, x2=ox + GLOBE_R,
          ext_y=oy + 68.0, label="\u00d860")

    # --- base diameter Ø26 (below)
    dim_h(ax, y=oy - 16.0, x1=ox - BASE_R, x2=ox + BASE_R, ext_y=oy + 9.0,
          label="\u00d826 (E26)", gap=2.5)

    # --- features called out by name (full parts list is on LB-002)
    ax.annotate("GLASS ENVELOPE", xy=(ox + 27.0, oy + 96.0), xytext=(ox + 52, oy + 104),
                fontsize=7.2, va="center",
                arrowprops=dict(arrowstyle="-|>", color="black", lw=LW_DIM, shrinkA=2, shrinkB=2),
                bbox=dict(facecolor="white", edgecolor="none", pad=0.4))
    ax.annotate("COILED FILAMENT", xy=(ox + 6.0, oy + 77.0), xytext=(ox + 52, oy + 88),
                fontsize=7.2, va="center",
                arrowprops=dict(arrowstyle="-|>", color="black", lw=LW_DIM, shrinkA=2, shrinkB=2),
                bbox=dict(facecolor="white", edgecolor="none", pad=0.4))
    ax.annotate("E26 SCREW BASE", xy=(ox + 13.25, oy + 15.0), xytext=(ox + 52, oy + 52),
                fontsize=7.2, va="center",
                arrowprops=dict(arrowstyle="-|>", color="black", lw=LW_DIM, shrinkA=2, shrinkB=2),
                bbox=dict(facecolor="white", edgecolor="none", pad=0.4))

    # centerline callout
    ax.text(ox + 2.0, oy + TOTAL_H + 8.0, "\u2104", fontsize=7.5, va="center")

    notes_block(
        ax,
        [
            "1. ALL DIMENSIONS ARE IN MILLIMETERS (mm).",
            "2. GENERAL TOLERANCE: \u00b10.5 mm UNLESS OTHERWISE NOTED.",
            "3. REFERENCE LAMP: A19-STYLE INCANDESCENT, E26 BASE.",
            "4. FRONT ORTHOGRAPHIC VIEW, SYMMETRICAL ABOUT \u2104.",
            "5. NOMINAL SIZES; VERIFY WITH PHYSICAL LAMP BEFORE 3D WORK.",
            "6. MODELED IN AUTOCAD WEB; THIS SHEET IS THE ANNOTATED REFERENCE.",
        ],
    )
    title_block(ax, "LB-001", "Lightbulb - Annotated Front View")

    OUT.mkdir(exist_ok=True)
    for ext in ("png", "pdf"):
        fig.savefig(OUT / f"LB-001_Lightbulb_FrontView_Annotated.{ext}", dpi=200)
    plt.close(fig)


# ---------------------------------------------------------------- sheet 2 ---
def build_sheet_2():
    fig, ax = new_sheet()
    ox, oy = 62.0, 32.0
    draw_bulb(ax, ox, oy)

    bx = ox + 52.0
    callouts = [
        ((ox + 26.0, oy + 88.0), (bx, oy + 101.0), "GLASS ENVELOPE"),
        ((ox + 6.0, oy + 77.0), (bx, oy + 86.0), "COILED FILAMENT"),
        ((ox + 7.5, oy + 60.0), (bx, oy + 71.0), "SUPPORT WIRES"),
        ((ox + 2.2, oy + 34.0), (bx, oy + 56.0), "GLASS STEM (PINCH)"),
        ((ox + BASE_R, oy + 16.0), (bx, oy + 41.0), "SCREW BASE, E26"),
        ((ox + 4.2, oy + 2.2), (bx, oy + 26.0), "BOTTOM CONTACT"),
    ]
    for i, (xy, xytext, label) in enumerate(callouts, start=1):
        ax.add_patch(Ellipse((bx - 5.0, xytext[1]), width=6.2, height=5.4, fill=False, lw=0.9, zorder=7))
        ax.text(bx - 5.0, xytext[1], str(i), fontsize=8, ha="center", va="center", zorder=8)
        ax.annotate(label, xy=xy, xytext=(bx + 1.5, xytext[1]), fontsize=7.6, va="center",
                    arrowprops=dict(arrowstyle="-|>", color="black", lw=LW_DIM, shrinkA=2, shrinkB=2),
                    bbox=dict(facecolor="white", edgecolor="none", pad=0.4), zorder=7)

    # ---- parts list table (right column above the title block)
    tx, tw = SHEET_W - MARGIN - 3 - 116, 116
    ty = 158.0
    cols = [0, 9, 46, 78, 116]
    rows = [
        ("1", "Glass envelope", "1", "Clear glass, pear shape"),
        ("2", "Coiled filament", "1", "Tungsten, nominal"),
        ("3", "Support wires", "2", "Hold filament on axis"),
        ("4", "Glass stem (pinch)", "1", "Seals leads into base"),
        ("5", "Screw base, E26", "1", "\u00d826, 27 mm high"),
        ("6", "Bottom contact", "1", "\u00d810 solder dome"),
    ]
    rh = 6.0
    ax.text(tx, ty + 8.0, "PARTS LIST", fontsize=7.5, fontweight="bold", va="bottom")
    ax.add_patch(Rectangle((tx, ty - rh * (len(rows) + 1)), tw, rh * (len(rows) + 1),
                           fill=False, lw=0.9))
    ax.plot([tx, tx + tw], [ty, ty], color="black", lw=0.9)
    for x in cols[1:-1]:
        ax.plot([tx + x, tx + x], [ty - rh * (len(rows) + 1), ty], color="black", lw=0.5)
    for j, h in enumerate(("ITEM", "PART NAME", "QTY", "NOTES")):
        ax.text(tx + cols[j] + 1.5, ty - rh / 2, h, fontsize=5.8, fontweight="bold", va="center")
    for i, row in enumerate(rows):
        y = ty - rh * (i + 1.5)
        ax.plot([tx, tx + tw], [ty - rh * (i + 1), ty - rh * (i + 1)], color="black", lw=0.4)
        for j, val in enumerate(row):
            ax.text(tx + cols[j] + 1.5, y, val, fontsize=6.2, va="center",
                    ha="center" if j in (0, 2) else "left")

    notes_block(
        ax,
        [
            "1. ITEM NUMBERS MATCH docs/bill-of-materials.md.",
            "2. VIEW IS A FRONT ORTHOGRAPHIC VIEW OF THE ASSEMBLY.",
            "3. ALL DIMENSIONS IN MILLIMETERS; REFER TO DRAWING LB-001.",
            "4. QUANTITIES ARE PER SINGLE LAMP ASSEMBLY.",
        ],
        top=ty - rh * (len(rows) + 1) - 4.0,
    )
    title_block(ax, "LB-002", "Lightbulb - Component Breakdown")

    OUT.mkdir(exist_ok=True)
    for ext in ("png", "pdf"):
        fig.savefig(OUT / f"LB-002_Lightbulb_ComponentBreakdown.{ext}", dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    build_sheet_1()
    build_sheet_2()
    print("Wrote LB-001 and LB-002 (PNG + PDF) to", OUT)
