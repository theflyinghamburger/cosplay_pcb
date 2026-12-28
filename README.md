# Cosplay PCBs

Three ESP32 boards for cosplay props and masks, each with a KiCad 10 project, firmware and a 3D-printable case. All are two-layer and through-hole, so they can be soldered by hand.

> **Preliminary: nothing here has been built or tested on hardware.** Module sizes come from published drawings. Before ordering a board, work through its `docs/bringup-checklist.md`.

| | [cosplay-controller](cosplay-controller/) | [superMiniCombo](superMiniCombo/) | [voiceChanger](voiceChanger/) |
|---|---|---|---|
| | ![Controller board](cosplay-controller/manufacturing/board-top.png) | ![Compact controller board](superMiniCombo/manufacturing/board-top.png) | ![Voice changer board](voiceChanger/manufacturing/board-top.png) |
| **Use it for** | Large props with many outputs | Smaller props with lights and sound | Changing your voice inside a mask |
| **Module** | DOIT ESP32 DEVKIT V1 | ESP32-C3 SuperMini | ESP32-C3 SuperMini |
| **LED strips (WS2812B)** | 4 | 2 | None |
| **Switched loads** | 4, at 5 V or 11 V | 2, at 5 V | None |
| **Audio** | I2S header | MAX98357A amplifier, INMP441 microphone | MAX98357A amplifier, INMP441 microphone |
| **Power** | USB, 5 V, or 3S battery for the loads | 5 V, 2 A | 5 V, 2 A |
| **Board size** | 96 x 70 mm | 88 x 65 mm | 55 x 35 mm |
| **Firmware** | Hardware test sketch | Hardware test sketch | Voice effects with phone control |
| **Revision** | 0.2 | 0.4 | 0.7 (no Gerbers yet) |

## Before you power anything

Each board has different power rules, so read its README first. In particular:

- Not every 5 V input has reverse-polarity protection. Check polarity with a meter.
- The run switches on the two controllers only signal the firmware. **They do not cut power.**
- Load outputs drive relay coils or solid-state relay inputs, not heavy loads directly.
- Connecting USB and external 5 V together can damage things. Each README says when it is allowed.

## Finding your way around

Every project has `hardware/` (KiCad), `firmware/` (Arduino), `docs/` (decisions, pin map, checklist) and `manufacturing/` (schematic PDF, BOM, 1:1 fit print). Cases are in `enclosure/`, or `mechanical/` for superMiniCombo.

[Cosplay_Controller_PCB_Handoff.md](Cosplay_Controller_PCB_Handoff.md) is the original design brief for the first controller.

## License

[Beerware](LICENSE): keep the notice, do what you like, and buy me a beer if we ever meet. There is no warranty.
