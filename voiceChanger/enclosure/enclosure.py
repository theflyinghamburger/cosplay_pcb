# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.15.0"]
# ///
"""Two-part 3D-printable case for the cosplay voice changer, Rev 0.7.

Run:  uv run enclosure.py        (writes the STL and STEP files next to this script)

Units are mm. X matches the PCB, 0..55 left to right. Y = 0 is the PCB's antenna edge and
Y = -35 its connector edge. Z = 0 is the underside of the case.
Use plain PLA or PETG. No carbon, metal or glitter-metal filament, and no metallic paint:
they block the Wi-Fi antenna.
"""
import sys
from pathlib import Path
from build123d import *

# ---- Change these to suit your printer and parts ----
WALL = 2.0
FLOOR = 2.0
LID = 2.0
SOCKET = 8.5         # height of the female headers the modules plug into
HEADROOM = 22.0      # board top to lid. 18 is enough if the speaker wires are soldered to
                     # the amplifier instead of using its screw terminal
FIT = 0.3            # gap between lid and base; raise it if the lid is tight
INSERT_HOLE = 3.2    # for M2 x 3 mm brass heat-set inserts, about 3.5 mm outside: measure yours
POST = 6.0           # leaves 1.4 mm of plastic around each insert
SCREW_CLEAR = 2.4
# Cable outside diameters
MIC_D, BUTTON_D, POWER_D, SPEAKER_D = 5.0, 3.4, 4.5, 4.5

# ---- From the PCB ----
PCB_W, PCB_H, PCB_T = 55.0, 35.0, 1.6
HOLES = [(3.0, -32.0), (52.3, -22.6)]
RESTS = [(22.5, -2.2), (53.4, -33.4)]                # support only: no copper or solder here
AMP_POSTS = [(52.0, -3.5), (52.0, -17.3)]            # corners of the amplifier, clear of its screw terminal
MODULE_TOP = SOCKET + 2.5 + 1.6                      # socket + pin header body + module PCB
USB_X, USB_Z = 9.62, MODULE_TOP + 1.6                # centre of the USB-C port
STANDOFF = 3.5                                       # trim solder joints below 3 mm

# ---- Case size ----
X0, X1 = -0.8, PCB_W + 0.8           # inside faces
Y0, Y1 = -41.2, 4.0                  # room for cable bends at the front, the antenna at the back
ZB = FLOOR + STANDOFF + PCB_T        # top of the PCB
RIM = ZB + HEADROOM
LID_SCREWS = [(20.0, -38.6), (53.2, -38.6)]          # both far from the antenna
HOOKS = [(22.0, 30.0), (44.0, 52.0)]                 # X ranges of the lid hooks, antenna side
ZC = RIM - 6.0                                       # height of the cable holes
FRONT = [(27.0, MIC_D), (36.5, BUTTON_D), (46.0, POWER_D)]  # x, diameter
SPEAKER_Y = -10.4


def box(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(abs(x1 - x0), abs(y1 - y0), abs(z1 - z0))


def cyl(x, y, z0, z1, d):
    return Pos(x, y, (z0 + z1) / 2) * Cylinder(d / 2, z1 - z0)


def shell(z0, z1, grow, r):
    w, h = X1 - X0 + 2 * grow, Y1 - Y0 + 2 * grow
    return Pos((X0 + X1) / 2, (Y0 + Y1) / 2, z0) * extrude(RectangleRounded(w, h, r), z1 - z0)


def make_base():
    p = shell(0, RIM, WALL, 3.0) - shell(FLOOR, RIM + 1, 0, 1.0)
    for x, y in HOLES:
        p += cyl(x, y, FLOOR - 0.5, FLOOR + STANDOFF, POST)
    for x, y in RESTS:
        p += cyl(x, y, FLOOR - 0.5, FLOOR + STANDOFF, 3.0)
    for x, y in LID_SCREWS:
        p += cyl(x, y, FLOOR - 0.5, RIM, POST)
        p += box(x - POST / 2, x + POST / 2, Y0 - 0.5, y, FLOOR - 0.5, RIM)
    for x, y in HOLES:
        p -= cyl(x, y, 0.8, RIM, INSERT_HOLE)
    for x, y in LID_SCREWS:
        p -= cyl(x, y, RIM - 10, RIM + 1, INSERT_HOLE)

    for x, d in FRONT:                               # cable slots, open at the top
        p -= box(x - d / 2, x + d / 2, Y0 - 5, Y0 + 0.01, ZC, RIM + 1)
        p -= Pos(x, Y0 - 2.5, ZC) * Rot(90, 0, 0) * Cylinder(d / 2, 5.02)
    d = SPEAKER_D
    p -= box(X1 - 0.01, X1 + 5, SPEAKER_Y - d / 2, SPEAKER_Y + d / 2, ZC, RIM + 1)
    p -= Pos(X1 + 2.5, SPEAKER_Y, ZC) * Rot(0, 90, 0) * Cylinder(d / 2, 5.02)
    p -= box(USB_X - 7, USB_X + 7, Y0 - 5, Y0 + 0.01, ZB + USB_Z - 4.5, ZB + USB_Z + 4.5)
    for a, b in HOOKS:                               # pockets for the lid hooks
        p -= box(a - 0.5, b + 0.5, Y1 - 0.01, Y1 + 1.4, RIM - 7.3, RIM - 4.2)
    return p


def make_lid():
    p = shell(RIM, RIM + LID, WALL, 3.0)
    p = chamfer(p.faces().sort_by(Axis.Z)[-1].edges(), 0.5)
    for a, b in HOOKS:
        y = Y1 - FIT
        p += box(a, b, y - 1.8, y, RIM - 7, RIM + 0.5)
        nose = Plane.YZ * Polygon((y - 0.5, RIM - 7), (y, RIM - 7), (y + 1.2, RIM - 5.8), (y + 1.2, RIM - 5.3), (y, RIM - 4.5), (y - 0.5, RIM - 4.5), align=None)
        p += Pos(a, 0, 0) * extrude(nose, b - a, dir=(1, 0, 0))
    for x, d in FRONT:                               # tongues close the slots above each cable
        p += box(x - d / 2 + FIT, x + d / 2 - FIT, Y0 - WALL, Y0, ZC + d / 2 - 0.4, RIM + 0.5)
    d = SPEAKER_D
    p += box(X1, X1 + WALL, SPEAKER_Y - d / 2 + FIT, SPEAKER_Y + d / 2 - FIT, ZC + d / 2 - 0.4, RIM + 0.5)
    for x, y in AMP_POSTS:                           # stop the amplifier shaking out of its socket
        p += cyl(x, y, ZB + MODULE_TOP + 0.3, RIM + 0.5, 3.8)
    for x, y in LID_SCREWS:
        p -= cyl(x, y, RIM - 1, RIM + LID + 1, SCREW_CLEAR)
    for x in (40, 43.5, 47):                         # vents over the amplifier
        p -= box(x, x + 1.8, -16, -5, RIM - 1, RIM + LID + 1)

    def label(s, x, y, size):
        return Pos(x, y, RIM + LID - 0.6) * extrude(Text(s, size, font_style=FontStyle.BOLD), 1)

    p -= label("USB", USB_X, -37.5, 4)
    p -= label("UNPLUG 5V FIRST", 16.5, -31.5, 3)            # J1 and USB must not be joined through JP1
    p -= label("MIC", 28.0, -37.5, 4)
    p -= label("BTN", 37.7, -37.5, 4)
    p -= label("5V", 46.6, -37.5, 4)
    p -= label("ANTENNA", 12, 0, 4)
    p -= label("KEEP CLEAR", 12.5, -5.5, 3)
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
