# Release and bring-up checklist

## Before ordering boards

- [ ] Print `manufacturing/fit-check-1to1.pdf` at 100 %. Check the 50 mm scale bar, then place the real ESP32 module, terminals, XT30, fuse clips and capacitors on it.
- [ ] Compare every module pin label with `pin-map.md`. A 38-pin board does not fit.
- [ ] Check that a USB cable fits with the module in its socket and the wires in J2 and J12.
- [ ] Compare the pin labels of your I2S amplifier and OLED with J15 and J16.
- [ ] Confirm the battery's own fuse and BMS, and the polarity of its XT30 plug.
- [ ] Confirm coil voltages, coil currents and pull-in voltage (see `power-budget.md`).
- [ ] Fill in price, stock and delivery date in the BOM.
- [ ] Review the Gerbers in a viewer, then remove the preliminary marking.

## Check the module diode (once, before using USB and J1 together)

With the module out of the board and unpowered, set a meter to diode mode. Red on the USB 5 V contact and black on VIN should read about 0.2-0.4 V. Swapped, it should read open. If it conducts both ways, **never connect USB and J1 at the same time**.

## First power-up (bench only)

1. Check polarity and orientation of all parts. With power off, check that 5 V, 11 V, VLOAD and 3V3 are not shorted to GND or to each other.
2. **Check J1 polarity with a meter. It has no reverse protection.**
3. ICs, module and JP1 cap out: feed J1 with 5 V limited to 100 mA. Check 5 V at J3 pin 1 and U2 pin 14.
4. Power off J1. Feed J2 with 12 V limited to 100 mA. D7 lights and JP1 pin 3 reads about 12 V. Reverse the supply: D7 stays off and JP1 pin 3 stays near 0 V.
5. Power off. Fit U2, U3 and the module. Connect USB only and load `firmware/bringup`.
6. Check 5 V, 3.3 V and standby current. No load output may switch on during boot, reset or programming.
7. Open and close the run switch, then unplug it. Open or unplugged must turn off LEDs, loads, servo and audio. **Power stays on.**
8. Scope each LED channel at the HCT input, HCT output and first pixel.
9. Connect one short strip on USB, then move to J1 for longer strips. Check F1, the terminals and the trunk for heat.
10. Power off. Set JP1, use a dummy load, set `ENABLE_LOAD_TEST` to 1 and check each output. Then try the real coils and scope the turn-off spike.
11. Test the servo and audio with their flags, on J1 power.
12. Run all four outputs at 100 mA for an hour at the hottest expected temperature. Record drop and U3 temperature.
13. Check Wi-Fi range in the finished prop.
14. Check strain relief before any worn test.
