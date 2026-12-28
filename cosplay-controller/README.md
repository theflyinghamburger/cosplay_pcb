# Cosplay prop controller, Rev 0.1 (preliminary)

Through-hole carrier board for a DOIT ESP32 DEVKIT V1: four WS2812B outputs, four low-side load outputs, a run/stop switch, and servo, I2S, I2C and spare headers. 100 x 87 mm, 2 layers, 1 oz copper.

**Not released for fabrication.** Finish the open items in [docs/bringup-checklist.md](docs/bringup-checklist.md) first.

## Limits

| Item | Limit |
|---|---|
| J1, 5 V input | 5 V regulated only, 2 A total. **No reverse-polarity protection** |
| J2, high-voltage input | 3S pack, 12.6 V max, 2 A total. Reverse-polarity protected |
| J7-J10 load outputs | 100 mA each until bench-tested. They are not 2 A outputs |
| J11 rail selector | Joins VLOAD to 5 V **or** HV through one break-before-make switch, never both |
| J14 servo supply | External regulated 5-6 V, kept separate from the 5 V bus |

**Programming:** unplug the ESP32 module and program it off the board. Do not connect USB while the board is powered.

## Contents

| Path | What it is |
|---|---|
| `hardware/` | KiCad 10 project; open `cosplay-controller.kicad_pro` |
| `docs/` | Decisions, power budget, pin map, checklist, original handoff |
| `firmware/bringup/` | Hardware test sketch |
| `manufacturing/` | Schematic PDF, BOM, preliminary Gerbers and drills, ERC/DRC reports, 1:1 fit print |
