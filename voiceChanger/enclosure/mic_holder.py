# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.15.0"]
# ///
"""Holder for a round INMP441 module inside a mask, Rev 0.7.

Run:  uv run mic_holder.py       (writes the STL and STEP files next to this script)

Units are mm. Z = 0 is the flat back that goes against the mask; the grille faces your mouth.
From the back: wires, module (metal can DOWN, sound hole UP), foam disc, cap.
"""
import math
import sys
from pathlib import Path
from build123d import *

# ---- Measure your module and foam, then change these ----
MODULE_D = 14.0      # round PCB
MODULE_T = 1.6       # PCB alone, without the metal can
FOAM_T = 3.0         # open-cell foam disc, squeezed by 0.6 to hold the module
CABLE_D = 4.0        # only sets where the cable lies; zip ties fit any size up to about 6

# ---- Shape ----
FIT = 0.3
FLOOR = 1.6
WIRES = 3.6          # space under the module for the can and soldered wires
WALL = 1.8
CAP = 2.4
GRILLE = 1.4         # thickness of the grille itself
INSERT_HOLE = 3.2                        # for M2 x 3 mm brass heat-set inserts, about 3.5 mm outside
SCREW_CLEAR, SCREW_HEAD = 2.4, 4.4       # M2 x 8 machine screw, pan head

BORE = MODULE_D + 2 * FIT
CUP = BORE + 2 * WALL
SEAT = FLOOR + WIRES                     # underside of the module PCB
TOP = SEAT + MODULE_T + FOAM_T - 0.6     # top of the cup
EAR_Y = CUP / 2 + 1.6
TAIL = CUP / 2 + 14                      # end of the cable tail
TAIL_W = 13.0


def box(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)


def cyl(x, y, z0, z1, d):
    return Pos(x, y, (z0 + z1) / 2) * Cylinder(d / 2, z1 - z0)


def plan(z0, z1):
    """Cup outline with the two screw ears."""
    p = cyl(0, 0, z0, z1, CUP)
    for s in (-1, 1):
        p += cyl(0, s * EAR_Y, z0, z1, 6.0) + box(-3, 3, min(0, s * EAR_Y), max(0, s * EAR_Y), z0, z1)
    return p


def make_base():
    p = plan(0, TOP)
    end = CUP / 2 + 5
    p += Pos((TAIL - end) / 2, 0, 0) * extrude(RectangleRounded(TAIL + end, TAIL_W, 3), FLOOR)
    p -= cyl(0, 0, SEAT, TOP + 1, BORE)                        # module and foam
    p -= cyl(0, 0, FLOOR, SEAT + 0.01, MODULE_D - 2.2)         # leaves a 1.4 mm ledge under the rim
    p -= box(0, CUP, -2.8, 2.8, FLOOR, SEAT + 0.01)            # wires out to the tail
    for y in (-EAR_Y, EAR_Y):
        p -= cyl(0, y, 1.2, TOP + 1, INSERT_HOLE)
    for x in (CUP / 2 + 4, CUP / 2 + 10):                      # zip-tie slots: hold the cable, or sew through
        for y in (-CABLE_D / 2 - 1.6, CABLE_D / 2 + 1.6):
            p -= box(x - 1.5, x + 1.5, y - 0.8, y + 0.8, -1, FLOOR + 1)
    for y in (-3.5, 3.5):                                      # sewing holes at the other end
        p -= cyl(-CUP / 2 - 2.6, y, -1, FLOOR + 1, 2.0)
    return p


def make_cap():
    p = plan(TOP, TOP + CAP)
    p = chamfer(p.faces().sort_by(Axis.Z)[-1].edges(), 0.6)
    p -= cyl(0, 0, TOP - 1, TOP + CAP - GRILLE, BORE - 3.0)    # recess: sound spreads over the foam
    for r, n in ((0, 1), (2.7, 6), (5.0, 12)):
        for i in range(n):
            a = 2 * math.pi * i / n
            p -= cyl(r * math.cos(a), r * math.sin(a), TOP, TOP + CAP + 1, 1.7)
    for y in (-EAR_Y, EAR_Y):
        p -= cyl(0, y, TOP - 1, TOP + CAP + 1, SCREW_CLEAR)
        p -= cyl(0, y, TOP + CAP - 1.4, TOP + CAP + 1, SCREW_HEAD)
    return p


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent
    base, cap = make_base(), make_cap()
    flat_cap = Pos(0, 0, TOP + CAP) * Rot(180, 0, 0) * cap     # printed grille face down
    export_stl(base, out / "mic-holder-base.stl", tolerance=0.02)
    export_stl(flat_cap, out / "mic-holder-cap.stl", tolerance=0.02)
    export_step(Compound(label="mic-holder", children=[Compound(base, label="base"), Compound(cap, label="cap")]), out / "mic-holder.step")
    for n, p in (("base", base), ("cap", cap)):
        b = p.bounding_box().size
        print(f"{n}: {b.X:.1f} x {b.Y:.1f} x {b.Z:.1f} mm, {len(p.solids())} solid, {p.volume / 1000:.1f} cm3, valid {p.is_valid}")
