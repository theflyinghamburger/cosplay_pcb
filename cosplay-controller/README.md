# Cosplay prop controller, Rev 0.2 (preliminary)

Through-hole carrier board for a DOIT ESP32 DEVKIT V1: four WS2812B (NeoPixel) outputs, four outputs for relay coils or solid-state relays, a run/stop switch input, I2S audio, servo, I2C and spare pins. 96 x 70 mm, 2 layers, 1 oz copper.

**Not released for fabrication.** Finish the open items in [docs/bringup-checklist.md](docs/bringup-checklist.md) first.

## Limits

| Item | Limit |
|---|---|
| USB on the ESP32 module | About 1 A for everything: roughly 8 pixels at full white |
| J1, external 5 V | 5 V regulated only, 5 A. **No reverse-polarity protection** |
| J2, 11 V battery (XT30) | 3S pack, 12.6 V max, 2 A. Reverse-polarity protected |
| J7-J10 load outputs | 100 mA each. JP1 sets all four to 5 V or 11 V; move it with the power off |
| J3-J6 LED outputs | No fuse per strip; F1 (5 A) protects all of them |

**The run switch does not cut power.** It signals GPIO34, and the firmware turns the outputs off. Unplug the battery, J1 and USB to remove power.

**Programming:** over USB, with the module in the board. Unplug J1 first unless you have done the module diode check in the checklist.

## Contents

| Path | What it is |
|---|---|
| `hardware/` | KiCad 10 project; open `cosplay-controller.kicad_pro` |
| `docs/` | Decisions, power budget, pin map, checklist, original handoff |
| `firmware/bringup/` | Hardware test sketch |
| `enclosure/` | 3D-printable case: STL, STEP and the build123d script (`uv run enclosure.py`) |
| `manufacturing/` | Schematic PDF and poster, BOM, preliminary Gerbers and drills, ERC/DRC reports, 1:1 fit print |
