# Cosplay voice changer, Rev 0.7 (preliminary)

Through-hole carrier for an ESP32-C3 SuperMini, an INMP441 microphone on a cable and a plug-in MAX98357A amplifier. 55 x 35 mm, 2 layers, 1 oz copper.

**Not released for fabrication.** Finish "Before ordering boards" in [docs/bringup-checklist.md](docs/bringup-checklist.md) first.

## Safety

- **J1 has no fuse and no reverse-polarity protection.** Both must be in the cable. 5 V regulated only, 2 A max.
- **Remove JP1 if J1 and USB will both be connected.** With JP1 fitted, the power bank and your PC would be joined.
- **Neither speaker wire is GND.** The speaker connects to the amplifier breakout only.
- The microphone is 3.3 V only.
- Raise the volume in steps, away from your ears and other people's. It is meant to be loud.

## Power and USB

The amplifier can stay plugged in for all of these.

| Use | J1 | JP1 | USB |
|---|---|---|---|
| Normal use | Connected | Fitted | Unplugged |
| Quick upload; USB powers everything, low volume only | Unplugged | Fitted | Connected |
| Testing at full volume with the serial report | Connected | **Removed** | Connected |
| **Never** | Connected | Fitted | Connected |

## Phone control

1. On first start, connect USB and open the serial monitor (115200). It prints the Wi-Fi password, which is different for every unit.
2. Join the `voice-changer` Wi-Fi and open http://192.168.4.1. If the page does not load, turn mobile data off.
3. Choose the effect and set volume, mic gain, noise gate, pitch and robot tone. Changes apply at once. "Save as start-up settings" keeps them; expect a possible click.

It always starts muted. The button steps mute, clean, pitch, robot, and works without a phone.

**For a noisy hall:** hold the mic close to your mouth. Watch the meter while silent and set the noise gate just above it. Then raise mic gain, then volume; back off if it howls.

## Wearing it

- **Mic cable:** up to about 1 m. A slim Cat6 patch cable (about 4 mm) bends more easily than normal Cat5e; set `MIC_D` in `enclosure.py` to its diameter. Pair each of SCK, WS, SD and 3V3 with its own GND wire, and join the four GND wires into J2's two GND pins. Join L/R to GND at the mic. Put a plug in the cable near your neck, so you can take the mask off without the pouch. If the sound crackles, add 33 ohm in the SD wire at the mic end.
- **Mic holder:** see below. Turn the board off before unplugging the mic cable.
- **Speaker:** mount it facing out, not inside the closed pouch, at least 15 mm from the antenna and as far from the mic as you can.
- **Pouch:** keep the antenna end pointing up or out, away from your body, the power bank, keys and coins.

## Mic holder (inside the mask)

Two printed parts, 37 x 27 x 12 mm. Print `mic-holder-base.stl` and `mic-holder-cap.stl` as they lie, without supports, in PETG or PLA.

Melt the two M2 x 3 brass inserts into the base with a soldering iron before anything else goes in.

1. Tie L/R to GND at the module. Solder the wires on the side with the **metal can** and trim them flush on the other side.
2. Put the module in with the **metal can down and the bare side with the small hole up**, facing your mouth. The other way round it will sound muffled.
3. Lay a 14 mm disc of 3 mm open-cell foam (mic windscreen foam) on top. Do not glue or tape over the hole.
4. Fit the cap with two M2 x 8 machine screws into the brass inserts, just until snug. Hold the cable with two small zip ties.
5. Fix the flat back to the mask with foam tape, which also blocks knocks, or sew it through the holes.

Place it 2-4 cm from the corner of your mouth, not straight in front, so breath passes it. Keep the grille off your skin. Replace the foam when it gets damp.

## Contents

| Path | What it is |
|---|---|
| `hardware/` | KiCad 10 project; open `voice-changer.kicad_pro`. `3dmodels/` holds simple models of the two plug-in modules |
| `docs/` | Decisions, pin map, checklist, [to-do list](docs/todo.md) |
| `tools/` | Scripts used to generate and check the design; read its README first |
| `firmware/voice_changer/` | Firmware with phone control. Also prints the test report |
| `enclosure/` | 3D-printable case, 61 x 49 x 31 mm (`uv run enclosure.py`), and mic holder (`uv run mic_holder.py`): STL, STEP and build123d scripts. `preview.py` puts the board from KiCad (`board.step`) in the case, checks the fit and draws the previews; `assembly.step` is the result |
| `manufacturing/` | Schematic PDF, BOM, 1:1 fit print, board images, ERC/DRC reports. No Gerbers yet |
