# Release and bring-up checklist

## Before ordering boards

- [ ] Print `manufacturing/fit-check-1to1.pdf` at 100 %. Check the 50 mm scale bar, then place the real SuperMini, amplifier, terminals, fuse clips and capacitors on it.
- [ ] **SuperMini:** rows 15.24 mm apart, pin order as in `pin-map.md`. The antenna should sit over the notch: published drawings differ by about 1 mm here.
- [ ] **Amplifier:** MAX98357**A**, pin order LRC BCLK DIN GAIN SD GND VIN, about 17.8 x 19 mm.
- [ ] A USB-C plug fits along the marked path with the module in its socket.
- [ ] Power bank and cable ratings, relay coil or SSR current, and strip lengths fit `power-budget.md`.
- [ ] J1 harness: a USB-C power bank needs a cable or adapter with the correct sink resistors to turn its 5 V on.
- [ ] **Microphone:** INMP441 module. Wire the cable by signal name, not position: J10 is 3V3, GND, SCK, WS, SD, L/R.
- [ ] Fill in price, stock and delivery date in the BOM.
- [ ] Review the Gerbers in a viewer, then remove the preliminary marking.

## First power-up (bench only, not worn)

1. Check polarity and orientation. With power off, check that 5 V and 3V3 are not shorted to GND.
2. Sockets empty, JP1 off: feed J1 with 5 V limited to 100 mA. TP1 reads about 5 V. **Reverse the supply: TP1 to TP2 stays near 0 V.**
3. Power off. Load `firmware/bringup` with the SuperMini **out** of the board. Fit it, U2, U3 and JP1.
4. Power on. Check 5 V, 3V3 and standby current. No load may switch on during power-up or reset.
5. Open and close the run switch, then unplug it. Open or unplugged must turn off LEDs, loads and audio.
6. Scope both LED channels at U2 input, U2 output and the first pixel, with the longest harness.
7. One short strip, then both. Check for sag, and that the power bank neither trips at start-up nor sleeps at idle.
8. Set `ENABLE_LOAD_TEST` to 1. Test small resistive loads, then the real coils. Scope the turn-off spike. Measure GPIO HIGH level, U3 voltage drop and temperature.
9. Power off, fit the amplifier. Set `ENABLE_AUDIO_TEST` to 1. Start quiet. SPK- must not touch GND.
10. Power off, plug in the microphone. Check 3.3 V, not 5 V, on J10 pin 1. The serial log prints min and max levels: they should differ and grow when you speak. Scope BCLK and WS at the microphone end of the cable, and keep it away from the speaker.
11. Run the worst permitted load for an hour in the closed case at the hottest expected temperature. Record voltages and temperatures.
12. Compare Wi-Fi range on the open bench and in the finished prop.
13. Check strain relief and touch temperature before any worn test.

The test sketch does not use Wi-Fi. Repeat steps 6 to 10 with your final firmware and Wi-Fi active.
