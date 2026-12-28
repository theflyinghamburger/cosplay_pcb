# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.15.0"]
# ///
"""3D-printable case for the ESP32-C3 cosplay controller, Rev 0.4.

Run:  uv run enclosure.py     (writes STEP and STL files one folder up)

Units are mm. X and Y match the PCB: X = 0..88, Y = 0 at the antenna edge and -65 at the
USB and power edge. Z = 0 is the underside of the case. Component heights are typical
values, NOT measured parts: check the fit list in docs/enclosure-plan.md.
"""
from pathlib import Path
from build123d import *

WALL, FLOOR, LID = 2.0, 2.0, 2.2
STANDOFF = 3.5          # solder tails under the board
HEADROOM = 26.0         # board top to lid
FIT = 0.3               # lid lip gap; raise it if the lid is tight
INSERT_HOLE = 4.0       # for M3 x 4 mm brass heat-set inserts, about 4.3 mm outside. Board only, nylon screws
GRIP = 0.5              # how far each lid clip hooks into the wall: less = easier to open
CLIP_L, CLIP_W, CLIP_T = 12.0, 14.0, 1.5

W, H, T = 88.0, 65.0, 1.6
HOLES = [(4, -61), (84.2, -61.2), (33.5, -4), (57, -4)]
X0, X1, Y0, Y1 = -1.0, W + 1.0, -H - 1.0, 3.0     # inside faces; the antenna overhangs the board by up to 1.6
ZB = FLOOR + STANDOFF + T                         # top of the board
RIM = ZB + HEADROOM
CLIPS = [(-1, -16), (-1, -49), (1, -16), (1, -49)]   # (left or right wall, Y)
USB_X, USB_Z = 10.5, ZB + 13.6                    # socket 8.5 + pin strip 2.5 + module 1.0 + half a USB-C port

# wall openings: (low, high, z low, z high)
RIGHT = [(-10.9, -1.1), (-22.2, -12.4), (-38.6, -23.7), (-55.0, -40.1)]   # J4, J5, J2, J3
BOTTOM = [(63.3, 73.4, ZB + 0.5, ZB + 10),        # J1 5 V input
          (44.0, 60.4, ZB + 11, ZB + 22),         # speaker wires, from the amplifier module
          (21.0, 42.0, ZB + 12, RIM + 1),         # J6, J10 (and J8/J9) cables: open at the top
          (USB_X - 8.5, USB_X + 8.5, USB_Z - 7, USB_Z + 7)]


def box(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)


def cyl(x, y, z0, z1, d):
    return Pos(x, y, (z0 + z1) / 2) * Cylinder(d / 2, z1 - z0)


def outer(z0, z1, top):
    """Rounded box outline with a small chamfer on the outside top or bottom edge."""
    w, h = X1 - X0 + 2 * WALL, Y1 - Y0 + 2 * WALL
    p = Pos((X0 + X1) / 2, (Y0 + Y1) / 2, z0) * extrude(RectangleRounded(w, h, 3), z1 - z0)
    face = p.faces().sort_by(Axis.Z)[-1 if top else 0]
    return chamfer(face.outer_wire().edges(), 0.8)


def hook(side, y, base, depth, half, width):
    """Wedge on a side wall: 45 degree ramps let it click in and pull out again."""
    z = RIM - CLIP_L + 2.5
    s = Polyline((base, z - half), (base + side * depth, z - half + depth), (base + side * depth, z + half - depth), (base, z + half), close=True)
    return Pos(0, y + width / 2, 0) * extrude(make_face(Plane.XZ * s), width, dir=(0, -1, 0))


def make_tray():
    p = outer(0, RIM, top=False) - box(X0, X1, Y0, Y1, FLOOR, RIM + 1)
    for x, y in HOLES:
        p += cyl(x, y, FLOOR - 0.5, FLOOR + STANDOFF, 6.5)
    p += box(X1 - 3.5, X1 + 0.5, -2.0, Y1 + 0.5, FLOOR - 0.5, FLOOR + STANDOFF)   # rest under the J4 corner
    for a, b in RIGHT:
        p -= box(X1 - 0.5, X1 + WALL + 0.5, a, b, ZB + 0.5, ZB + 10)
    for a, b, z0, z1 in BOTTOM:
        p -= box(a, b, Y0 - WALL - 0.5, Y0 + 0.5, z0, z1)
    # cable-tie holes: a pair under each opening, below the board
    for c in [(a + b) / 2 for a, b in RIGHT]:
        for d in (-2.5, 2.5):
            p -= box(X1 - 0.5, X1 + WALL + 0.5, c + d - 1.25, c + d + 1.25, FLOOR + 0.6, FLOOR + 2.8)
    for c in [(a + b) / 2 for a, b, *_ in BOTTOM[:3]]:
        for d in (-2.5, 2.5):
            p -= box(c + d - 1.25, c + d + 1.25, Y0 - WALL - 0.5, Y0 + 0.5, FLOOR + 0.6, FLOOR + 2.8)
    for x, y in HOLES:
        p -= cyl(x, y, 0.8, RIM, INSERT_HOLE)
    for side, y in CLIPS:                         # pockets for the lid clips
        p -= hook(side, y, X1 if side > 0 else X0, GRIP + 0.2, 1.9, CLIP_W + 1)
    for x in (X0 - WALL, X1 + WALL):              # coin slots for opening the lid
        p -= box(x - 1.2, x + 1.2, -40, -26, RIM - 1.4, RIM + 1)
    return p


def make_lid():
    p = outer(RIM, RIM + LID, top=True)
    a, b, c, d = X0 + FIT, X1 - FIT, Y0 + FIT, Y1 - FIT
    lip = box(a, b, c, d, RIM - 2, RIM + 0.1) - box(a + 1.5, b - 1.5, c + 1.5, d - 1.5, RIM - 3, RIM)
    for side, y in CLIPS:                         # free the clips from the lip so they can bend
        x = b if side > 0 else a
        lip -= box(x - 2, x + 2, y - CLIP_W / 2 - 1.5, y + CLIP_W / 2 + 1.5, RIM - 3, RIM)
    p += lip
    for side, y in CLIPS:
        x = b if side > 0 else a
        lo, hi = y - CLIP_W / 2, y + CLIP_W / 2
        p += box(min(x, x - side * CLIP_T), max(x, x - side * CLIP_T), lo, hi, RIM - CLIP_L, RIM + 0.1)
        p += box(min(x, x - side * (CLIP_T + 0.8)), max(x, x - side * (CLIP_T + 0.8)), lo, hi, RIM - 0.8, RIM + 0.1)
        p += hook(side, y, x - side * 0.01, GRIP + FIT + 0.01, 1.7, CLIP_W)
    for i in range(6):                            # vents over the ULN2803A and the amplifier
        p -= box(60, 76, -8 - i * 4, -6 - i * 4, RIM - 1, RIM + LID + 1)
        p -= box(44, 60, -44 - i * 3.4, -42.4 - i * 3.4, RIM - 1, RIM + LID + 1)
    # engraved labels beside each opening
    side = [("OUT1", 83, -6), ("OUT2", 83, -17.3), ("LED1", 83, -31.2), ("LED2", 83, -47.5)]
    front = [("USB", USB_X, -61.5), ("SW  MIC", 31.5, -61.5), ("SPK", 52, -63.4), ("5V 2A", 69, -61.5)]
    for s, x, y in side + front + [("ANTENNA", 16, -4), ("NO METAL HERE", 16, -8.5)]:
        p -= Pos(x, y, RIM + LID - 0.5) * extrude(Text(s, font_size=3.6, font_style=FontStyle.BOLD), 1)
    return p


def make_usb_cover():
    """Press-in cover for the USB opening. Print flange down."""
    w, h = 17 - 0.3, 14 - 0.3
    p = box(-9.2, 9.2, -9, 9, 0, 1.6) + box(-w / 2, w / 2, -h / 2, h / 2, 1.5, 1.6 + WALL + 1)
    return p - box(-w / 2 + 1.4, w / 2 - 1.4, -h / 2 + 1.4, h / 2 - 1.4, 1.6, 10)


def make_amp_support():
    """Loose strip that stands on the PCB under the speaker end of the amplifier module. Glue or tape it."""
    return box(0, 15, 0, 1.8, 0, 10.8) + box(0, 1.8, 0, 4.5, 0, 6) + box(13.2, 15, 0, 4.5, 0, 6)


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent
    for name, part in (("tray", make_tray()), ("lid", Rot(180, 0, 0) * make_lid()), ("amp-support", make_amp_support()), ("usb-cover", make_usb_cover())):
        solids = part.solids()
        assert len(solids) == 1 and part.is_valid, (name, len(solids))
        part = Pos(0, 0, -part.bounding_box().min.Z) * part
        export_step(part, str(out / f"{name}.step"))
        export_stl(part, str(out / f"{name}.stl"))
        s = part.bounding_box().size
        print(f"{name}: {s.X:.1f} x {s.Y:.1f} x {s.Z:.1f} mm, {part.volume / 1000:.1f} cm3")
