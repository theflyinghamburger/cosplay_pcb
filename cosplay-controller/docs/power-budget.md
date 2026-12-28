# Power and thermal budget

Calculated values. Measure before relying on them.

## 5 V rail

| Source | Limit | Left for LEDs, loads, amplifier and servo |
|---|---|---|
| USB, through the module's VIN pin | About 1 A in total: the small diode on the module sets this | About 0.5 A |
| J1 external 5 V | 5 A (F1) | About 4.5 A |

- One WS2812 pixel at full white takes about 60 mA. USB runs about **8** pixels at full white, J1 about **75**. Dimmed or coloured pixels take less, so set a brightness cap in firmware.
- On USB the bus sits near 4.6 V, because of the module diode. The HCT125 needs at least 4.5 V. Check U2 pin 14 under load.
- The two sources can be connected together only if the module has a diode between USB 5 V and VIN. Check yours first (see `bringup-checklist.md`).
- F3 and F4 are 1.1 A PTCs at room temperature, about 0.75 A at 60 C. A servo that stalls above that will trip F4.

## 11 V rail

3S pack, 12.6 V max, 2 A (F2). It only feeds the load outputs. The battery needs its own fuse and BMS.

**The run switch does not disconnect the battery.** D7 draws about 2 mA whenever the pack is plugged in. Unplug it after use so it is not over-discharged.

## Copper (1 oz, IPC-2221 external layer, 10 C rise)

| Path | Narrowest width | Calculated capacity | Design current |
|---|---|---|---|
| J1 to F1 | 3.5 mm | 5.9 A | 5 A |
| 5 V trunk | 3.6 mm | 6.0 A | 5 A |
| LED branches | 2.5 mm | 4.6 A | 4 A |
| USB / ESP32 link | 1.5 mm | 3.2 A | 1.1 A (F3) |
| 11 V path, at Q1 pins | 1.9 mm | 3.8 A | 2 A (F2) |
| VLOAD at JP1 | 1.5 mm | 3.2 A | 0.4 A |
| 5 V to JP1 | 1.0 mm | 2.4 A | 0.4 A |
| Servo rail | 1.0 mm | 2.4 A | 1.1 A (F4) |

- F1 is a 5 A fuse and protects against shorts, not mild overloads. Do not run one LED output above 4 A.
- A hard short on a 5 V load wire goes through 1.0 mm copper until F1 blows. Check the board after any such short.

## Q1 (IRF5305)

0.06 ohm max at 10 V gate drive: 2 A gives 0.12 V drop and 0.24 W, about 15 C rise at 62 C/W. No heatsink needed. The tab is live at battery voltage; keep it insulated.

## U3 (ULN2803A, ST datasheet)

| Case | Dissipation | Rise at 55 C/W |
|---|---|---|
| 4 outputs x 100 mA, 1.1 V max drop | 0.44 W | 24 C |
| 4 outputs x 200 mA, 1.1 V | 0.88 W | 48 C |

- Only 100 mA per output is approved for Rev 0.2.
- The load sees the JP1 voltage minus about 1.1 V. A 5 V relay on USB power gets only about 3.5 V and may not pull in. A 12 V relay on a flat 3S pack (about 9 V) gets about 8 V. Check the pull-in voltage.
- Solid-state relays with a 3-32 V DC input suit these outputs well: + to V+, - to OUT.
