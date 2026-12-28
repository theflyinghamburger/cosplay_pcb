# Design decisions, Rev 0.7

| ID | Decision | Why |
|---|---|---|
| D-01 | The board has a 11.8 x 6 mm notch under the antenna | The end pads are only about 3 mm from the antenna end of the SuperMini, so the module can overhang by just 1.1-1.5 mm. The notch removes the board under the antenna instead |
| D-02 | Copper is kept about 15 mm (14.6 mm at the closest corner) from the assumed antenna area, except the SuperMini's own pads and three short tracks (GPIO3, GPIO4, 3V3) plus the start of GPIO7 | Those pins are inside the 15 mm zone on the module itself. The tracks leave directly away from the antenna |
| D-03 | SuperMini footprint: rows 15.24 mm apart, 5V row on the right when USB points up | Several published KiCad footprints and the espboards drawing agree. The maker publishes no drawing, so measure yours |
| D-04 | J3 follows the Adafruit 3006 board file (17.78 x 19.05 mm), speaker end facing the right edge | It is the only published layout found. Clones may differ |
| D-05 | J1 is two solder pads with strain-relief holes | Smaller than a terminal. The plug that disconnects power must be in the cable |
| D-06 | Two M2 holes added | There was room, and both are more than 15 mm from the antenna. Use nylon screws if you can |
| D-07 | The USB plug hangs over the lower left of the board | There is about 11 mm of height under it with 8.5 mm sockets. Only low parts are placed near it |
| D-08 | Every GND pin uses thermal reliefs, on both layers | Easier to solder by hand |
| D-09 | The amplifier may stay plugged in during USB work. This replaces the handoff's instruction to unplug it | The MAX98357A datasheet allows -0.3 to +6 V on BCLK, LRCLK and DIN whatever the supply voltage, and says power sequencing does not matter. GAIN and SD, which are limited by the supply, are not driven by this board. Assumes a genuine chip |
| D-10 | JP1 is the only link between the J1 and USB 5 V supplies | With it removed, both can be connected; they share only GND and the I2S signals |
| D-11 | The firmware always starts muted and defaults to 30 % volume. 100 % drives the amplifier to its limit | Owner wants maximum loudness, but a safe start |
| D-12 | R3 and R4 (33 ohm) feed only the mic cable | They damp ringing on a cable of up to about 1 m. The amplifier is fed directly, so cable reflections stay away from its clock |
| D-13 | C4 (10 uF) added to the mic supply, C1 raised to 220 uF | Wi-Fi now runs all the time and shares the mic's 3.3 V; a 3 ohm speaker takes larger peaks. C1 keeps its size |
| D-14 | 3 ohm speaker | **Outside the published data:** the datasheet covers 4 and 8 ohm. Estimated about 3 W, with peaks near 1.5 A against a 1.6 A continuous limit. The chip has short-circuit and over-temperature protection. Test for heat; a 4 ohm speaker loses only about 1 dB |
| D-15 | GAIN stays open (9 dB) | At 5 V a full-scale signal already reaches the supply limit, so more amplifier gain only adds distortion |
| D-16 | Control is a page served by the board's own Wi-Fi, with a random password per unit | Works at a convention with no network or app, and strangers cannot change it. Radio power is set low to reduce mic noise |
| D-17 | Settings are written to flash only when "Save" is pressed | Flash writes can interrupt the audio |
| D-18 | The case lid has two posts just above the amplifier's outer corners | They stop it shaking out of its socket. Both lid screws are far from the antenna |
| D-19 | Mic holder fits the common round module: 14 mm, 1.6 mm thick, centre hole | Several published footprints agree; sizes are at the top of `mic_holder.py`. The mic is a bottom-port type, so sound enters through the module's bare side |
| D-20 | The module is clamped between a ledge and foam, not glued | The foam stops breath noise and softens knocks, and can be replaced |
| D-21 | Brass M2 x 3 heat-set inserts with machine screws, instead of self-tapping screws | They survive repeated opening. Posts grew to 6 mm to leave 1.4 mm of plastic around the 3.2 mm hole, and the lid screws moved 0.2 mm |

## Checks

ERC: 0. DRC: 0. Schematic and board match. No exclusions.
