# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.15.0"]
# ///
"""Simple 3D models of the two plug-in modules, for KiCad's 3D view and STEP export.

Run:  uv run modules.py
Origin = pad 1 of the footprint at the top of the carrier board. X as in the footprint, Y up.
Outlines follow the footprints; small parts on the modules are only indicative.
"""
from pathlib import Path
from build123d import *

SOCKET, HEADER, PCB = 8.5, 2.5, 1.6      # female socket, pin header body, module board
Z0 = SOCKET + HEADER                     # underside of the module board
Z1 = Z0 + PCB
BLACK, GOLD, SILVER = Color(0.08, 0.08, 0.09), Color(0.85, 0.7, 0.3), Color(0.75, 0.75, 0.77)


def box(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)


def cyl(x, y, z0, z1, d):
    return Pos(x, y, (z0 + z1) / 2) * Cylinder(d / 2, z1 - z0)


def part(shape, label, color):
    solids = list(shape.solids())
    for s in solids:
        s.label, s.color = label, color
    return solids


def header(points, x0, x1, y0, y1):
    pins = [part(box(x - 0.32, x + 0.32, y - 0.32, y + 0.32, SOCKET - 5, Z1 + 1.2), "pin", GOLD)[0] for x, y in points]
    return part(box(x0, x1, y0, y1, SOCKET, Z0), "header", BLACK) + pins


def supermini():
    left, right = [(0, 2.54 * i) for i in range(8)], [(15.24, 2.54 * i) for i in range(8)]
    board = box(-1.38, 16.62, -1.4, 21.1, Z0, Z1)
    for x, y in left + right:
        board -= cyl(x, y, Z0 - 1, Z1 + 1, 1.0)
    usb = extrude(Plane.XZ * Pos(7.62, Z1 + 1.6) * RectangleRounded(8.94, 3.2, 1.5), 7.3)
    usb = Pos(0, -3.0 - usb.bounding_box().min.Y, 0) * usb
    return (part(board, "module-pcb", Color(0.07, 0.07, 0.08))
            + header(left, -1.27, 1.27, -1.27, 19.05) + header(right, 13.97, 16.51, -1.27, 19.05)
            + part(usb, "usb-c", SILVER) + part(box(5.1, 10.1, 7.5, 12.5, Z1, Z1 + 0.9), "chip", Color(0.2, 0.2, 0.22))
            + part(box(5.0, 10.2, 18.2, 20.2, Z1, Z1 + 1.0), "antenna", Color(0.8, 0.25, 0.2)))


def amplifier():
    pins = [(0, -2.54 * i) for i in range(7)]
    board = box(-2.54, 16.51, -16.51, 1.27, Z0, Z1)
    for x, y in pins:
        board -= cyl(x, y, Z0 - 1, Z1 + 1, 1.0)
    for y in (-1.27, -13.97):
        board -= cyl(13.97, y, Z0 - 1, Z1 + 1, 2.5)
    term = box(9.3, 16.5, -11.12, -4.12, Z1, Z1 + 8.8)
    for y in (-9.37, -5.87):
        term -= cyl(12.9, y, Z1 + 6.8, Z1 + 9, 2.8)
        term -= box(14.0, 17, y - 1.2, y + 1.2, Z1 + 1.2, Z1 + 4)
    return (part(board, "module-pcb", Color(0.36, 0.2, 0.55)) + header(pins, -1.27, 1.27, -16.51, 1.27)
            + part(box(3.58, 6.58, -9.12, -6.12, Z1, Z1 + 0.8), "chip", Color(0.2, 0.2, 0.22))
            + part(term, "speaker-terminal", Color(0.15, 0.5, 0.3)))


if __name__ == "__main__":
    here = Path(__file__).parent
    for name, solids in (("ESP32-C3_SuperMini", supermini()), ("MAX98357A_Breakout", amplifier())):
        c = Compound(label=name, children=solids)
        export_step(c, here / f"{name}.step")
        b = c.bounding_box()
        print(name, [round(v, 2) for v in (*b.min, *b.max)], all(s.is_valid for s in solids))
