# Design decisions, Rev 0.2

| ID | Decision | Why |
|---|---|---|
| D-01 | U1 footprint accepts 25.40 mm **or** 22.86 mm row spacing: the right-hand row has two joined columns | No dimensioned DOIT drawing was found. Fit only one right-hand socket |
| D-02 | Board is 96 x 70 mm (Rev 0.1 was 100 x 87 mm) | Space saved by removing the LED fuses, the selector and the servo input |
| D-03 | Two 5 V sources: USB through the module's VIN pin, or J1 for more current | Owner request. F3 (PTC) joins VIN to the 5 V bus, so J1 also powers the ESP32 |
| D-04 | **No reverse-polarity protection on J1** | Owner decision, 25 Dec 2026. D6 conducts if J1 is reversed and should blow F1, but do not rely on it |
| D-05 | **The run switch is a signal only**, read on GPIO34. It does not cut power | Owner decision, 25 Dec 2026. This replaces the earlier request for a switch that cuts power |
| D-06 | No fuses on the LED outputs | Owner decision. The only protection for a strip is F1 (5 A), so strip wiring must carry 5 A |
| D-07 | JP1 sets all four load outputs to 5 V or 11 V with one jumper cap | Owner request. The cap can only bridge neighbouring pins, so 5 V and 11 V cannot be joined with it |
| D-08 | The 11 V input is an XT30, not a screw terminal | A battery plug cannot go into the 5 V input by mistake |
| D-09 | D6 (P6KE6.8A) clamps the 5 V bus | Limits spikes, and helps F1 blow if a higher voltage gets in |
| D-10 | P-channel MOSFET (IRF5305) on the 11 V input, Vgs clamped at 15 V by D1 | Reverse-polarity protection |
| D-11 | D7 (red) lights whenever 11 V is live | Safety. It draws about 2 mA all the time the battery is plugged in |
| D-12 | Servo runs from the 5 V bus through F4 (PTC); no separate servo input | A stalled servo cannot take the whole 5 A |
| D-13 | J15 follows the MAX98357A breakout, J16 the common OLED order | Modules plug in directly. Orders vary, so compare the labels first |
| D-14 | Headers J15-J17 are 15 mm or more from the antenna, and copper is removed around it | Wi-Fi is needed. Keep wires, batteries and metal away from the top edge |
| D-15 | R15 and R16 are not fitted | I2C modules usually have pull-ups |
| D-16 | R1-R4, R9-R17 and C16 sit under or beside the raised module | Low parts. Keep them flat to the board |
| D-17 | U2 pins 4, 7 and 13, U1 L2 and R2, J17 pin 2 and R4 pin 2 join the ground copper directly | Too little room for thermal reliefs. These joints need a hotter iron |

## DRC exceptions

ERC: none. DRC: 0 errors and 14 `silk_edge_clearance` warnings. All are connector outlines that reach the board edge by design; the fab will clip them.
