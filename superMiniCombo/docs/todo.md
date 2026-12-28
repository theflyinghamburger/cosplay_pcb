# To do later

Paused 2026-12-27. Design files are finished; nothing has been ordered, printed or run on hardware.

## Decide

- [ ] Current drawn by each relay coil or SSR input. The design target is 200 mA per output.
- [ ] Relay switch-on voltage. A 5 V relay sees only about 4 V through the ULN2803A.

## Measure, before ordering the board

- [ ] SuperMini: outline, row spacing, pin order, antenna end (published drawings differ by about 1 mm)
- [ ] MAX98357A breakout: outline and pin order
- [ ] Print `manufacturing/fit-check-1to1.pdf` at 100% and lay the real parts on it
- [ ] Case sizes still estimated: see the checklist in `enclosure-plan.md`

## Buy

- [ ] Fill in price, stock and delivery in `manufacturing/bom.csv`
- [ ] Order boards once the measurements pass. The Gerbers are marked PRELIMINARY until then.

## Build

- [ ] Print the tray and lid first, in PETG, and test the snap. Adjust `GRIP` in `enclosure.py`: 0.4 looser, 0.6 tighter.
- [ ] Trim Q1's leads to under 3 mm below the board
- [ ] Follow `bringup-checklist.md`. The firmware compiles but has never run on a board.

## Regenerating the board

`tools/` holds the scripts that made the schematic, board and manufacturing files.
They are a saved copy and do not run as they are: paths point to a temporary folder
(`/tmp/claude-1000/s/791823787099/scratchpad`), which also held the unpacked KiCad AppImage.
Change those paths first. Editing the KiCad project directly needs none of this,
but running the scripts again would overwrite hand edits.
