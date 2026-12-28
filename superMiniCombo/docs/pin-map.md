# Pin map, Rev 0.4

Seen from the component side with the antenna up and USB down. Compare with the labels on your module.

| Pad | Left row | Used for | Pad | Right row | Used for |
|---:|---|---|---:|---|---|
| 8 | GPIO0 | OUT1 (U3 inputs 1-4) | 16 | GPIO21 | Not used; sends boot messages |
| 7 | GPIO1 | OUT2 (U3 inputs 5-8) | 15 | GPIO20 | Microphone data |
| 6 | GPIO2 | Not connected (boot strap) | 14 | GPIO10 | LED 2 data |
| 5 | GPIO3 | LED 1 data | 13 | GPIO9 | Not connected (BOOT) |
| 4 | GPIO4 | Run switch, closed = LOW | 12 | GPIO8 | Not connected (boot strap) |
| 3 | 3V3 | Output, low current only | 11 | GPIO7 | I2S data to amplifier |
| 2 | GND | | 10 | GPIO6 | I2S WS / LRCLK |
| 1 | 5V | From JP1 | 9 | GPIO5 | I2S BCLK |

## Connectors, pin 1 first

| Ref | Pins |
|---|---|
| J1 5 V in | +5V, GND |
| J2, J3 LED | +5V, DATA, GND |
| J4, J5 load | +5V, OUT (switched minus) |
| J6 run switch | GPIO4, GND |
| J7 amplifier | LRC, BCLK, DIN, GAIN (open), SD (open), GND, VIN (5 V) |
| J8 I2C, not fitted | 3V3, GND, SDA, SCL |
| J9 servo, not fitted | GND, 5V, PWM |
| J10 INMP441 | 3V3, GND, SCK, WS, SD, L/R (tied to GND: left slot) |
