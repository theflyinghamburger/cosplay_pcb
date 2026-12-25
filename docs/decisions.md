# Design decisions, Rev 0.1

| ID | Decision | Why |
|---|---|---|
| D-01 | U1 footprint accepts 25.40 mm **or** 22.86 mm row spacing: the right-hand row has two joined columns | No dimensioned DOIT drawing was found. Community footprints use 25.40 mm, but narrower boards exist. Fit only one right-hand socket |
| D-02 | 100 x 87 mm board, not 85 x 65 mm | Two serviceable 5x20 mm fuses, 13 edge terminals and capacitor positions do not fit the smaller outline |
| D-03 | **No reverse-polarity protection on J1 (5 V)** | Owner decision, 25 Dec 2026: this input is fed from USB. J1 is still a screw terminal, so the lead can be wired backwards. Check polarity with a meter before the first connection |
| D-04 | P-channel MOSFET (IRF5305) on J2, gate pulled to GND by R18, Vgs clamped at 15 V by D1 | Low loss. On-resistance is specified at 10 V gate drive, which a 3S pack roughly provides |
| D-05 | 5x20 mm fuses in clips for F1 and F2, T2A | Replaceable without soldering. Glass fuses have a low interrupt rating, so the battery needs its own fuse and BMS |
| D-06 | F3-F6 are 1.1 A radial PTC positions | A wire link can be fitted instead. One must be fitted or that strip has no 5 V |
| D-07 | Not fitted by default: C12-C15, C17, D2-D5, R15, R16, J18 | Inrush must be tested first; U3 already has clamp diodes; I2C modules often have pull-ups |
| D-08 | No TVS diode footprint | The handoff says to choose one only once the supply and loads are known |
| D-09 | R1-R4 and R9-R12 sit under the ESP32 module | They are low parts, reachable when the module is unplugged. Keep them flat to the board |
| D-10 | Copper is removed around the antenna, and the module overhangs the top edge by about 4 mm | Keep wiring, batteries and metal away from that edge |
| D-11 | No separate pads for LED and SWx signals | Probe R5-R8 leads and the terminal screws. TP1-TP5 cover the rails |
| D-12 | U2 pins 4 and 7 and U1 R2 join the ground pour directly | Tracks left too little room for reliefs. Those joints need a hotter iron |

## DRC exceptions

ERC: none. DRC: 0 errors and 13 `silk_edge_clearance` warnings. All 13 are screw-terminal outlines that reach the board edge by design; the fab will clip them.
