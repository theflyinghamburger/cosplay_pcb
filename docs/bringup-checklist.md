# Release and bring-up checklist

## Before ordering boards

- [ ] Print `manufacturing/fit-check-1to1.pdf` at 100 %. Check the 50 mm scale bar, then place the real ESP32 module, terminals, fuse clips and capacitors on it.
- [ ] Compare every module pin label with `pin-map.md`. A 38-pin board does not fit.
- [ ] Confirm the power bank's 5 V rating and the 3S pack's protection and fuse.
- [ ] Confirm coil voltages, coil currents and pull-in voltage (see `power-budget.md`).
- [ ] Confirm the switch only needs to stop the firmware. It does not cut power.
- [ ] Fill in price, stock, ETA and check date in `manufacturing/bom.csv`.
- [ ] Review the Gerbers in a viewer, then remove the preliminary marking.

## First power-up (bench only)

1. Inspect polarity and orientation. With power off, check that 5V, VHIGH, VLOAD and 3V3 are not shorted to GND or to each other.
2. **Check J1 polarity with a meter. It has no reverse protection.**
3. ICs and module out, JP1 open: feed J1 with 5 V limited to 100 mA. Check 5 V at TP1 and U2 pin 14.
4. Feed J2 with 12 V limited to 100 mA. Check VHIGH at TP2. Swap the leads: TP2 must stay near 0 V.
5. Power off. Program the module off the board with `firmware/bringup`, fit it with U2 and U3, and fit JP1.
6. Power on. Check 5 V, 3.3 V and standby current. No load output may switch on during boot or reset.
7. Scope each LED channel at the HCT input, HCT output and first pixel.
8. Connect one short strip, then four. Test power-bank startup, idle auto-off and full budget. Fit C12-C15 only if needed.
9. Power off. Wire the J11 selector, use a dummy load, set `ENABLE_LOAD_TEST` to 1 and check each output. Then try the real coils and scope the turn-off spike.
10. Run all four outputs at 100 mA for an hour at the hottest expected temperature. Record drop and U3 temperature.
11. Test switch open, switch unplugged, supply removed and reboot.
12. Check terminal and copper temperature and strain relief before any enclosure or worn test.
