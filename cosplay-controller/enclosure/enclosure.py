# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.15.0"]
# ///
"""Two-part 3D-printable case for the cosplay controller, Rev 0.2.

Run:  uv run enclosure.py        (writes the STL and STEP files next to this script)

Units are mm. X and Y match the PCB: X = 0..96 left to right, Y = 0 at the antenna
edge and -70 at the USB/battery edge. Z = 0 is the underside of the case.
"""
import sys
from pathlib import Path
from build123d import *

# ---- Change these to suit your printer and parts ----
WALL = 2.4
FLOOR = 2.4
LID = 2.4
HEADROOM = 24.0      # board top to lid. Q1 is the tallest known part, 19 mm
FIT = 0.3            # gap between lid and base; raise it if the lid is tight
INSERT_HOLE = 4.0    # for M3 x 4 mm brass heat-set inserts, about 4.3 mm outside: measure yours
SCREW_CLEAR = 3.4

# ---- From the PCB ----
PCB_W, PCB_H, PCB_T = 96.0, 70.0, 1.6
HOLES = [(14.5, -3.6), (59.5, -4.0), (4.0, -66.0), (75.0, -66.0)]
STANDOFF = 5.0       # room for solder joints under the board

# ---- Case size ----
X0, X1 = -0.8, PCB_W + 0.8           # inside faces
Y0, Y1 = -(PCB_H + 2.5), 8.0         # +8: antenna overhang (4.3) and lid screws
ZB = FLOOR + STANDOFF + PCB_T        # top of the PCB
RIM = ZB + HEADROOM
LID_SCREWS = [(2.7, 4.6), (PCB_W - 2.7, 4.6)]
HOOKS = [(2.0, 10.0), (81.0, 89.0)]  # X ranges of the front lid hooks


def box(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)


def cyl(x, y, z0, z1, d):
    return Pos(x, y, (z0 + z1) / 2) * Cylinder(d / 2, z1 - z0)


def shell(z0, z1, grow, r):
    w, h = X1 - X0 + 2 * grow, Y1 - Y0 + 2 * grow
    return Pos((X0 + X1) / 2, (Y0 + Y1) / 2, z0) * extrude(RectangleRounded(w, h, r), z1 - z0)


def make_base():
    p = shell(0, RIM, WALL, 3.5) - shell(FLOOR, RIM + 1, 0, 1.1)
    for x, y in HOLES:
        p += cyl(x, y, FLOOR - 0.5, FLOOR + STANDOFF, 6.5)
    for x, y in LID_SCREWS:
        p += cyl(x, y, FLOOR - 0.5, RIM, 7)
        side = X0 - 1 if x < PCB_W / 2 else X1 + 1           # fill the corner behind the post
        p += box(min(x, side), max(x, side), y - 3.5, Y1 + 1, FLOOR - 0.5, RIM)
    for x, y in HOLES:
        p -= cyl(x, y, 1.0, FLOOR + STANDOFF + 1, INSERT_HOLE)
    for x, y in LID_SCREWS:
        p -= cyl(x, y, RIM - 12, RIM + 1, INSERT_HOLE)

    lo, hi = ZB + 0.8, ZB + 9.0      # wire windows
    left, right = (X0 - 5, X0 + 0.01), (X1 - 0.01, X1 + 5)
    front, back = (Y0 - 5, Y0 + 0.01), (Y1 - 0.01, Y1 + 5)
    for y in (3.4, 14.7, 26.0, 37.3):             # J10, J9, J8, J7: loads
        p -= box(*left, -(y + 7.4), -(y - 2.3), lo, hi)
    for y in (14.6, 31.5, 48.4, 65.3):            # J3..J6: LED strips
        p -= box(*right, -(y + 2.3), -(y - 12.5), lo, hi)
    for x in (51.0, 62.3):                        # J12 run switch, J1 5 V
        p -= box(x - 2.3, x + 7.4, *front, lo, hi)
    p -= box(13.4, 28.4, *front, ZB - 0.5, ZB + 10)          # J2 XT30
    p -= box(33.8, 47.8, *front, ZB + 7, RIM + 1)            # USB plug, open at the top
    p -= box(64.0, 82.0, *back, RIM - 7, RIM + 1)            # audio, I2C, servo wires
    for a, b in HOOKS:                                       # pockets for the lid hooks
        p -= box(a - 0.5, b + 0.5, Y0 - 1.5, Y0 + 0.01, RIM - 7.3, RIM - 4.2)
    return p


def make_lid():
    p = shell(RIM, RIM + LID, WALL, 3.5)
    p = chamfer(p.faces().sort_by(Axis.Z)[-1].edges(), 0.6)
    for a, b in HOOKS:
        y = Y0 + FIT
        p += box(a, b, y, y + 1.8, RIM - 7, RIM + 0.5)
        nose = Plane.YZ * Polygon((y + 0.5, RIM - 7), (y, RIM - 7), (y - 1.3, RIM - 5.7), (y - 1.3, RIM - 5.3), (y, RIM - 4.5), (y + 0.5, RIM - 4.5), align=None)
        p += Pos(a, 0, 0) * extrude(nose, b - a, dir=(1, 0, 0))
    for x0, x1 in ((X0 + FIT, X0 + FIT + 1.6), (X1 - FIT - 1.6, X1 - FIT)):
        p += box(x0, x1, -62, -6, RIM - 2.5, RIM + 0.5)      # side ribs keep the lid straight
    for x, y in LID_SCREWS:
        p -= cyl(x, y, RIM - 1, RIM + LID + 1, SCREW_CLEAR)
    p -= cyl(24.15, -44.0, RIM - 1, RIM + LID + 1, 5)        # see the red 11 V light
    for x in range(14, 27, 4):                               # vents over U3
        p -= box(x, x + 2, -32, -8, RIM - 1, RIM + LID + 1)
    for x in range(58, 81, 4):                               # vents over U2 and R5-R8
        p -= box(x, x + 2, -36, -16, RIM - 1, RIM + LID + 1)

    def label(s, x, y, size):
        return Pos(x, y, RIM + LID - 0.6) * extrude(Text(s, size, font_style=FontStyle.BOLD), 1)

    for i, y in enumerate((5.9, 17.2, 28.5, 39.8)):
        p -= label(f"OUT{4 - i}", 5, -y, 3.8)
    for i, y in enumerate((9.5, 26.4, 43.3, 60.2)):
        p -= label(f"LED{i + 1}", 90, -y, 4.2)
    p -= label("11V", 20.9, -63.5, 9)
    p -= label("USB", 40.8, -67, 5)
    p -= label("RUN", 53.2, -67, 4.2)
    p -= label("5V", 65, -67, 5)
    return p


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent
    base, lid = make_base(), make_lid()
    flat_lid = Pos(0, 0, RIM + LID) * Rot(180, 0, 0) * lid   # printed top face down
    export_stl(base, out / "case-base.stl", tolerance=0.02)
    export_stl(flat_lid, out / "case-lid.stl", tolerance=0.02)
    export_step(Compound(label="case", children=[Compound(base, label="base"), Compound(lid, label="lid")]), out / "case.step")
    for n, p in (("base", base), ("lid", lid)):
        b = p.bounding_box().size
        print(f"{n}: {b.X:.1f} x {b.Y:.1f} x {b.Z:.1f} mm, {len(p.solids())} solid, {p.volume / 1000:.0f} cm3, valid {p.is_valid}")
