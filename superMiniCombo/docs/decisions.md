# Design decisions, Rev 0.4

"Handoff" is [design-handoff.md](design-handoff.md). Items marked **changed** differ from its starting values.

| ID | Decision | Why |
|---|---|---|
| D-01 | **Changed:** board is 88 x 65 mm, not 80 x 60 | Four terminals fill the right edge, and J10, J6, the amplifier and J1 fill the bottom. The last 2 mm of width keeps the wiring labels visible beside the terminals |
| D-02 | F1 is T2.5A | A 2 A fuse would run at its rating at the 2 A limit. All wiring from J1 on must survive 2.5 A |
| D-03 | Reverse protection is an N-channel MOSFET (Q1, IRLZ44N) in the ground return | Its on-resistance is specified at 5 V gate drive. Common through-hole P-channel parts need about 10 V |
| D-04 | Do not join J1's minus wire to board GND anywhere else | That would bypass Q1 |
| D-05 | Added D1 (P6KE6.8A) on the 5 V bus | Limits spikes, and helps F1 blow if a higher voltage gets in. It is not protection against a 9 V or 12 V supply |
| D-06 | U2 and U3 COM run from the 5 V bus, not from the module side of JP1 | As in the handoff. It is why JP1 alone is not USB isolation |
| D-07 | SuperMini is at the top left, antenna over a notch in the board edge, USB facing down a clear path to the bottom edge | No copper of any kind in the antenna window; no ground pour within 24 mm x 7.6 mm of that corner |
| D-08 | Load terminals are above the LED terminals | U3 connects to them directly, and no LED data line crosses a load line |
| D-09 | R3, R7, R8 and C4 are under the module; C12, D1, R1 and R2 are under the amplifier | Low parts. Keep them flat to the board |
| D-10 | R9-R11 are 0R links | Change to 22-47R only if the scope shows ringing |
| D-11 | This build has the microphone: J10, R12 and C14 are fitted, J8 and J9 are not | Owner decision, 25 Dec 2026. All three share GPIO20. To change profile, change the fitted parts and `EXPANSION` in the firmware together |
| D-12 | C8 and C9 (optional LED bulk) are near the fuse, not at the LED terminals | No room at the edge. For long strips fit 470-1000 uF at the strip instead |
| D-13 | Module pad numbers match the voice changer board | Pad 1 = 5V to 8 = GPIO0, pad 9 = GPIO5 to 16 = GPIO21 |
| D-14 | Q1 pin 3, U3 pin 9, U1 pin 2, U2 pin 4, J8 pin 2, J9 pin 1, J10 pins 2 and 6 join the ground copper directly | Current, or too little room for thermal reliefs. These joints need a hotter iron |

## Profiles

| Profile | Fit | Leave off |
|---|---|---|
| Playback only | Nothing extra | J8, J9, J10, R12-R15, C14, C15 |
| **Microphone (this build)** | J10, R12, C14 | J8, J9, R13-R15, C15 |
| I2C | J8; R13 and R14 only if the device has no pull-ups | J9, J10, R12, R15, C14, C15 |
| Servo | J9, R15; C15 if tests need it | J8, J10, R12-R14, C14 |

## DRC exceptions

ERC: none. DRC: 0 errors and 7 `silk_edge_clearance` warnings. All are terminal outlines that reach the board edge by design; the fab will clip them.
