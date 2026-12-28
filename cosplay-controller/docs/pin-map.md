# Pin map

Pads L1 and R1 are at the USB end; numbers rise toward the antenna. Check this against the printed labels on your module.

| Pad | Module pin | Net | Goes to |
|---|---|---|---|
| L1 | VIN | VIN_ESP | 5 V out when USB is connected, 5 V in from J1; joined to the bus by F3 |
| L2 | GND | GND |  |
| L3 | GPIO13 | AUDIO_WS | J15.1 |
| L4 | GPIO12 | - | Boot strap, unused |
| L5 | GPIO14 | AUDIO_BCLK | J15.2 |
| L6 | GPIO27 | OUT3_CTL | U3 pins 5+6, J9 |
| L7 | GPIO26 | OUT2_CTL | U3 pins 3+4, J8 |
| L8 | GPIO25 | OUT1_CTL | U3 pins 1+2, J7 |
| L9 | GPIO33 | OUT4_CTL | U3 pins 7+8, J10 |
| L10 | GPIO32 | SERVO_PWM | R17 to J13.3 |
| L11 | GPIO35 | GPIO35_AUX | J17.4, input only |
| L12 | GPIO34 | SWITCH_N | J12, LOW = RUN, HIGH = OFF |
| L13 | GPIO39 (VN) | GPIO39_AUX | J17.6, input only |
| L14 | GPIO36 (VP) | GPIO36_AUX | J17.5, input only |
| L15 | EN | - | Unused |
| R1 | 3V3 | +3V3 | Output from the module; light loads only |
| R2 | GND | GND |  |
| R3 | GPIO15 | - | Boot strap, unused |
| R4 | GPIO2 | - | Module LED |
| R5 | GPIO4 | GPIO4_AUX | J17.3 |
| R6 | GPIO16 (RX2) | LED1_3V3 | U2 pin 2, J3 |
| R7 | GPIO17 (TX2) | LED2_3V3 | U2 pin 5, J4 |
| R8 | GPIO5 | - | Boot strap, unused |
| R9 | GPIO18 | LED3_3V3 | U2 pin 9, J5 |
| R10 | GPIO19 | LED4_3V3 | U2 pin 12, J6 |
| R11 | GPIO21 | I2C_SDA | J16.4 |
| R12 | GPIO3 (RX0) | - | USB serial |
| R13 | GPIO1 (TX0) | - | USB serial |
| R14 | GPIO22 | I2C_SCL | J16.3 |
| R15 | GPIO23 | AUDIO_DOUT | J15.3 |

## Connectors (pin 1 first)

| Connector | Pins |
|---|---|
| J1 | +5V, GND (external 5 V, 5 A max) |
| J2 (XT30) | GND, +11V (12.6 V max). Plus and minus are printed on the board |
| J3-J6 | 5V, DATA, GND (LED 1-4) |
| J7-J10 | V+, OUT- (loads 1-4) |
| JP1 | 5V, VLOAD, 11V. Cap on 1-2 = 5 V loads, on 2-3 = 11 V loads, no cap = loads off |
| J12 | SWITCH, GND. Closed = RUN |
| J13 | GND, SERVO_5V, signal |
| J15 | LRC (WS), BCLK, DIN, GAIN (not connected), SD (not connected), GND, 5V |
| J16 | GND, 3V3, SCL, SDA |
| J17 | 3V3, GND, IO4, IO35, IO36, IO39 |
