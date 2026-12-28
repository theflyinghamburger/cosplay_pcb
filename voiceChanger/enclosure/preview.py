# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.15.0", "pyvista==0.46.3", "pillow"]
# ///
"""Assemble the KiCad board and the case in build123d, check the fit and draw the previews.

Run:  uv run preview.py
Reads board.step, exported from KiCad. After changing the board, export it again:
  kicad-cli pcb export step --drill-origin --subst-models -f -o board.step ../hardware/voice-changer.kicad_pcb
Writes assembly.step, preview.png and mic-holder-preview.png.
"""
from pathlib import Path
import numpy as np
import pyvista as pv
from PIL import Image
from build123d import *
import enclosure as case
import mic_holder as mic

HERE = Path(__file__).parent
BLUE, ORANGE = "#4a6fa5", "#e8923a"
# KiCad's STEP colours are per face and do not survive the import, so colour by part name
COLORS = {"voice-changer_PCB": "#1f6b3a", "R_Axial": "#d9b380", "C_Disc": "#cf6d26", "CP_Radial": "#2466ba",
          "JST": "#eeeee4", "PinHeader": "#222222", "PinSocket": "#222222", "module-pcb": "#26262b", "header": "#1a1a1a",
          "pin": "#d9b34d", "usb-c": "#c0c0c5", "chip": "#55555c", "antenna": "#cc4033", "speaker-terminal": "#2f8f55"}


def leaves(node, place=Location(), group=""):
    """Every solid as (KiCad part, name, solid in its final position)."""
    if not node.children:
        for solid in node.solids():
            yield group, node.label, solid.moved(place)
    for child in node.children:
        yield from leaves(child, place * node.location, group or child.label)


def color_of(group, label):
    if group.startswith("MAX98357A") and label == "module-pcb":
        return "#5c3390"
    return next((c for k, c in COLORS.items() if label.startswith(k)), "#999999")


def load_board():
    """The board from KiCad, moved to its place on the standoffs."""
    board = import_step(HERE / "board.step")
    return board.moved(Location((0, -case.PCB_H, case.FLOOR + case.STANDOFF)))


def overlap(a, b):
    both = a & b
    return 0 if both is None else sum(s.volume for s in both.solids())


def draw(plot, shape, color, lift=0):
    points, faces = shape.tessellate(0.05, 0.2)
    mesh = pv.PolyData(np.array([tuple(p) for p in points]), np.hstack([[3, *f] for f in faces]))
    plot.add_mesh(mesh.translate((0, 0, lift)), color=color, split_sharp_edges=True, smooth_shading=True)


def picture(name, *views):
    """Draw each (shapes, camera, target) and put them side by side."""
    images = []
    for shapes, eye, target in views:
        plot = pv.Plotter(off_screen=True, window_size=(1000, 800))
        plot.background_color = "white"
        plot.enable_anti_aliasing("ssaa")
        for shape, color, lift in shapes:
            if shape is not None and shape.solids():
                draw(plot, shape, color, lift)
        plot.camera_position = [eye, target, (0, 0, 1)]
        images.append(plot.screenshot(return_img=True))
        plot.close()
    Image.fromarray(np.hstack(images)).save(HERE / name)


def main():
    board, base, lid = load_board(), case.make_base(), case.make_lid()
    parts = list(leaves(board))
    drawn, whole = Compound([s for _, _, s in parts]).bounding_box(), board.bounding_box()
    assert (drawn.min - whole.min).length < 0.05 and (drawn.max - whole.max).length < 0.05, "parts are misplaced"
    clashes = [(g, n, name, round(v, 2)) for g, n, s in parts for name, c in (("base", base), ("lid", lid)) if (v := overlap(s, c)) > 0.01]
    size = whole.size
    print(f"board from KiCad: {len(parts)} solids, {size.X:.1f} x {size.Y:.1f} x {size.Z:.1f} mm; clashes with the case: {clashes or 'none'}")
    base.label, base.color = "case-base", Color(BLUE)
    lid.label, lid.color = "case-lid", Color(ORANGE)
    export_step(Compound(label="voice-changer", children=[base, lid, board]), HERE / "assembly.step")

    colored = [(base, BLUE), (lid, ORANGE)] + [(s, color_of(g, n)) for g, n, s in parts]
    front = Pos(28, -70, 0) * Box(200, 2 * (70 - 11), 200)       # the section is at Y = -11, through both modules
    picture("preview.png",
            ([(s, c, 26 if s is lid else 0) for s, c in colored], (80, -150, 128), (27, -18, 24)),
            ([(s - front, c, 0) for s, c in colored], (27, -125, 40), (27, 0, 15)))

    # Mic holder. The INMP441 module is not on the board, so it is modelled here
    m_base, m_cap = mic.make_base(), mic.make_cap()
    pcb = mic.cyl(0, 0, mic.SEAT, mic.SEAT + mic.MODULE_T, mic.MODULE_D) - mic.cyl(0, 0, 0, 20, 1.2)
    can = mic.box(-2.4, 2.4, -1.9, 1.9, mic.SEAT - 1.1, mic.SEAT)
    foam = mic.cyl(0, 0, mic.SEAT + mic.MODULE_T, mic.TOP, mic.MODULE_D)
    cable = Pos(mic.CUP / 2 + 13, 0, mic.FLOOR + mic.CABLE_D / 2) * Rot(0, 90, 0) * Cylinder(mic.CABLE_D / 2, 24)
    pieces = [(m_base, BLUE, 0), (pcb, "#5c3390", 7), (can, "#c0c0c5", 7), (cable, "#333333", 0), (foam, "#555555", 14), (m_cap, ORANGE, 22)]
    print("mic holder clashes:", [round(v, 2) for s in (pcb, can, foam, cable) for h in (m_base, m_cap) if (v := overlap(s, h)) > 0.01] or "none")
    half = Pos(0, -50, 0) * Box(200, 100, 100)
    picture("mic-holder-preview.png",
            (pieces, (55, -75, 70), (5, 0, 14)),
            ([(s - half, c, 0) for s, c, _ in pieces], (8, -85, 16), (8, 0, 5)))


if __name__ == "__main__":
    main()
