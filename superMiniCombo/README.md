# Compact cosplay controller, ESP32-C3 SuperMini, Rev 0.4 (preliminary)

Through-hole carrier board: two WS2812B outputs, two switched 5 V loads, a run/stop switch, a plug-in MAX98357A amplifier and an INMP441 microphone connector. 88 x 65 mm, 2 layers, 1 oz copper.

**Not released for fabrication.** Finish "Before ordering boards" in [docs/bringup-checklist.md](docs/bringup-checklist.md) first.

## Limits

| Item | Limit |
|---|---|
| J1 input | Regulated 5 V only, 2 A total. Reverse-polarity protected. No USB-PD or QC voltages |
| J2, J3 LED outputs | No fuse per strip. F1 (2.5 A) is the only protection, so strip wiring must survive 2.5 A |
| J4, J5 load outputs | Test target 200 mA each. **Not 2 A outputs.** 5 V coils or SSR inputs, no mains |
| J10 microphone | 3.3 V only. J8 (I2C) and J9 (servo) share its GPIO20: **leave them off** |

**The run switch does not cut power.** It signals GPIO4 and the firmware turns the outputs off. Unplug J1 to remove power.

**Programming:** power off, take the SuperMini out of its socket, then connect USB. Removing JP1 alone does not isolate the board.

## Contents

| Path | What it is |
|---|---|
| `hardware/` | KiCad 10 project; open `cosplay-controller-c3.kicad_pro` |
| `docs/` | Decisions, pin map, power budget, checklist, enclosure plan, original handoff |
| `firmware/bringup/` | Hardware test sketch |
| `mechanical/` | 3D-printable case: STL, STEP and the build123d script (`uv run enclosure.py`) |
| `manufacturing/` | Schematic PDF, BOM, preliminary Gerbers and drills, ERC/DRC reports, 1:1 fit print |
