# Pin map

Pads 1 and 9 are at the USB end; numbers rise toward the antenna. Seen from above (components up, antenna at the top), pads 1-8 are on the left. Compare with the labels on your module.

| Pad | Module pin | Net | Goes to |
|---|---|---|---|
| 1 | 5V | MCU_5V | JP1, then the 5 V bus |
| 2 | GND | GND | |
| 3 | 3V3 | +3V3 | J2.1, C3, C4 (output from the module) |
| 4 | GPIO4 | SWITCH_N | J4.1, LOW = pressed |
| 5 | GPIO3 | I2S_RX | J2.5, R2 |
| 6, 7, 8 | GPIO2, 1, 0 | - | Unused |
| 9 | GPIO5 | I2S_BCLK | J3.2; J2.3 through R3 (MIC_SCK) |
| 10 | GPIO6 | I2S_WS | J3.1; J2.4 through R4 (MIC_WS) |
| 11 | GPIO7 | I2S_TX | J3.3 |
| 12-16 | GPIO8, 9, 10, 20, 21 | - | Unused |

## Connectors (pin 1 first)

| Connector | Pins |
|---|---|
| J1 | +5V, GND |
| J2 | 3V3, GND, SCK, WS, SD, L/R (tied to GND) |
| J3 | LRC, BCLK, DIN, GAIN (open), SD (open), GND, VIN (5 V) |
| J4 | SWITCH, GND |
| JP1 | 5V bus, MCU_5V |
