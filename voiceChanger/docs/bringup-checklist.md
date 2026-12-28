# Release and bring-up checklist

## Before ordering boards

- [ ] Print `manufacturing/fit-check-1to1.pdf` at 100 %. Check the 50 mm bar, then place the real modules, connectors and C1 on it.
- [ ] SuperMini: compare every pin label with `pin-map.md`, measure the row spacing (15.24 mm), and find where the antenna really is. It must sit over the notch.
- [ ] Amplifier: compare the pin order and size with J3. Confirm it is a MAX98357**A**, and measure about 1 Mohm from SD to VIN.
- [ ] Plug a USB cable into the module in its sockets and check it clears the board.
- [ ] Decide sockets and total height, speaker, and cable lengths.
- [ ] Print the case and try the parts in it. The two lid posts must land on the amplifier's corners, clear of parts and the screw terminal.
- [ ] Mic: confirm the module is round, 14 mm, with the sound hole on the side without the metal can. Print the holder and try it.
- [ ] Then export and review Gerbers.

## First power-up

1. Before fitting modules: check polarity, and that 5 V, 3V3 and GND are not shorted. With JP1 off, the 5 V bus must not reach U1 pad 1.
2. With no modules, feed J1 with 5 V limited to 100 mA. Check 5 V at J3 pin 7, and at U1 pad 1 only when JP1 is fitted. Check polarity: there is no reverse protection.
3. Power off. Unplug J1. Check that the SuperMini's 5V pin connects to USB 5 V, then fit the module and JP1, leave the amplifier out for this first test, connect USB and load `firmware/voice_changer`. Note the Wi-Fi password it prints.
4. Connect the mic with the real cable. At the mic end, scope BCLK (2.048 MHz) and WS (32 kHz). The serial report should show L following your voice and R near zero.
5. Unplug USB. Fit the amplifier, speaker and JP1. Power from J1 with a current limit of about 1 A. Set the volume to 10 % on the phone page first.
6. It must start silent. Each press moves one step: mute, clean, pitch, robot, mute. Holding the button, at boot or later, must not step repeatedly.
7. Listen for pops at power-up. Measure mic-to-speaker delay.
8. Repeat with the real power bank. Raise the volume in steps to 100 %, talking or playing speech, for 10 minutes in the closed case and pouch. **With 3 ohm this is outside the datasheet:** stop if the amplifier is too hot to touch, cuts out or sounds broken up, and cap the volume or use 4 ohm. Check 5 V sag, resets, and that the bank does not switch off after several minutes muted.
9. Repeat while moving the sliders on the phone page. "worst" must stay well under 4000 us, and "lost" and "errors" must not rise. To read the report with J1 connected, **remove JP1 first**, then connect USB.
10. Mount it in the mask and pouch. Talk, breathe out hard and move your head: move the mic further to the side if breath is loud. Raise the volume slowly, away from your ears, until feedback starts, then stay well below that.
11. Compare Wi-Fi signal and range between the bare board and the finished prop.
