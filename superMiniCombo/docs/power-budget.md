# Power and thermal budget

Calculated values. Measure before relying on them.

## 5 V rail

Everything together must stay under **2 A**, or under the power bank or cable rating if that is lower.

| Load | Allowance |
|---|---|
| ESP32-C3 and logic | 0.5 A until measured |
| Two load outputs at 200 mA | 0.4 A |
| Left for LEDs, amplifier and expansion | 1.1 A |

- One WS2812 pixel at full white takes about 60 mA: 1.1 A is about **18** pixels at full white. Set a brightness cap in firmware.
- 3 W of sustained audio takes about 0.71 A. Use an 8 ohm speaker and limit the volume.
- F1 and Q1 lose roughly 0.15 V at 2 A, plus the cable. U2 needs at least 4.5 V: check pin 14 under full load.

## Copper (1 oz, IPC-2221 external layer, 10 C rise)

| Path | Narrowest width | Calculated capacity | Design current |
|---|---|---|---|
| J1 plus to F1 | 2.5 mm | 4.6 A | 2 A (F1 2.5 A) |
| J1 minus to Q1 | 2.0 mm | 3.9 A | 2 A |
| 5 V trunk to the terminals | 3.0 mm | 5.2 A | 2 A |
| 5 V to the amplifier | 2.0 mm | 3.9 A | 0.8 A |
| 5 V to JP1, module and J9 | 1.2 mm | 2.7 A | 0.5 A |
| OUT1, OUT2 | 1.4 mm | 3.0 A | 0.2 A |

## Q1 (IRLZ44N)

0.025 ohm max at 5 V gate drive: 2 A gives 0.05 V and 0.1 W. No heatsink needed. The tab is the input minus wire, not board GND; do not let it touch anything.

## U3 (ULN2803A, ST datasheet)

| Case | Dissipation | Rise at 55 C/W |
|---|---|---|
| 2 outputs x 200 mA, 1.1 V drop | 0.44 W | 24 C |

- Each GPIO drives four inputs, about 3 mA in total at 3.3 V. Check that the pin still reads near 3.3 V when HIGH.
- Four channels in parallel do not share current evenly, so this is not a 2 A output.
- A 5 V relay gets only about 4 V. Check its pull-in voltage at the lowest supply voltage.
