# Power and thermal budget

Calculated values. Measure before relying on them.

## 5 V rail (J1, 2 A max)

| Use | Current |
|---|---|
| ESP32 and logic (reserve) | 0.5 A |
| LEDs, 5 V coils and accessories together | 1.5 A |

- 1.5 A is about 25 pixels at full white (60 mA each), across all four strips. Cap brightness in firmware for more.
- The HCT125 needs at least 4.5 V. Check the rail at U2 pin 14 under full load, including lead and fuse drop.
- Four strips at 2 A each (8 A) is **not** supported.

## Copper (1 oz, IPC-2221 external layer, 10 C rise)

| Path | Narrowest width | Calculated capacity | Design current |
|---|---|---|---|
| 5 V input and main trunk | 3.0 mm | 5.3 A | 2 A |
| 5 V to ESP32 link and J11 | 2.5 mm | 4.7 A | 2 A |
| LED branches | 2.5 mm | 4.7 A | 1.1 A (PTC) |
| 11.1 V path, at Q1 pins | 1.9 mm | 3.8 A | 2 A |
| VLOAD trunk | 2.5 mm | 4.7 A | 0.4 A |
| SW2_N | 1.0 mm | 2.4 A | 0.1 A |
| Servo rail | 1.7 mm | 3.5 A | 2 A |

A 100 mm run of 3 mm copper is about 16 mohm, or 33 mV at 2 A. No high-current path uses a via.

Shared ground, worst case 2 A (5 V) + 2 A (HV) + 2 A (servo), returns through pours on both layers. J1, J2 and J14 are next to each other, so most of it stays along the bottom edge.

## Q1 (IRF5305)

0.06 ohm max at 10 V gate drive: 2 A gives 0.12 V drop and 0.24 W, about 15 C rise at 62 C/W. No heatsink needed. The tab is live at battery voltage; keep it insulated.

## U3 (ULN2803A, ST datasheet)

| Case | Dissipation | Rise at 55 C/W |
|---|---|---|
| 4 pairs x 100 mA, 1.1 V max drop | 0.44 W | 24 C |
| 4 pairs x 200 mA, 1.1 V (100 mA per transistor) | 0.88 W | 48 C |

- Only the 100 mA case is approved for Rev 0.1. Thermal resistance inside a costume enclosure will be worse.
- The load sees VLOAD minus about 1.1 V. A 5 V relay gets about 3.9 V, which may not pull in. A 12 V relay on a flat 3S pack (about 9 V) gets about 8 V. Check pull-in voltage for both.
- Input drive: the datasheet needs 2.4 V for 200 mA per transistor, so 3.3 V is enough here.
