# Enclosure plan, Rev 0.4

Plain rounded box with a snap-in lid, an amplifier support and a USB cover. Outside size 94 x 73 x 35.3 mm. Made for this board; the voice changer case does not fit.

| File in `mechanical/` | Print |
|---|---|
| `tray` | As exported, floor down. The wall openings are bridges of up to 21 mm |
| `lid` | As exported, outside face down. Port labels are engraved 0.5 mm deep |
| `amp-support` | Any orientation. Stands on the PCB under the speaker end of the amplifier; tape or glue it |
| `usb-cover` | Flange down. Presses into the USB opening when it is not in use |

Plain PETG, 0.2 mm layers, 4 walls, 15-25 % infill. No carbon-filled or metallic filament. The board is held by four M3 x 6 nylon screws in M3 x 4 brass heat-set inserts (4.0 mm holes). Do not use longer screws: they would bottom out. The lid has no screws. The insert nearest the antenna is 14.5 mm from its no-copper window, so do not use metal screws.

- **Antenna corner:** plain 2 mm wall, no openings. Keep wires, batteries, speakers and metal 15 mm away, outside the case too.
- **USB opening:** 17 x 14 mm, bottom edge. It gives access only; still program with the module out of the board.
- **Right side:** loads and LED strips. **Bottom:** USB, switch and expansion cables, speaker, 5 V input.
- **Microphone:** its cable shares the 21 mm slot marked SW MIC. The slot is open at the top, so a cable with its plug on drops in before the lid goes on.
- **Lid:** four clips click into the left and right walls. To open, twist a coin in the slot at the middle of either side.
- Tie each harness through the pair of small holes below its opening. USB has none.
- Not waterproof.

## Checked

The board's 3D model, plus boxes for the module, amplifier, fuse, Q1, plugs and wires, does not touch the tray or lid. Q1's leads must be cut to under 3 mm below the board.

## Still to check with real parts

- [ ] Total height of the amplifier in its socket: up to 22 mm above the board was assumed, 26 mm is available
- [ ] USB-C height: opening is centred 13.6 mm above the board
- [ ] USB plug and cable size: 13 x 12 mm was assumed
- [ ] USB cover grip: change the 0.3 mm gap in `make_usb_cover` if it is loose or tight
- [ ] Insert fit in the posts: test one in a scrap print and set `INSERT_HOLE` to suit
- [ ] Lid clips: too tight, lower `GRIP` to 0.4; too loose, raise it to 0.6. `FIT` sets the gap around the lid
