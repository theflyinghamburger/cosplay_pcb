# Pin map

Pads L1 and R1 are at the USB end; numbers rise toward the antenna. Check this against the printed labels on your module.

| Pad | Module pin | Net | Goes to |
|---|---|---|---|
| L1 | VIN | VIN_ESP | 5 V through JP1 |
| L2 | GND | GND |  |
| L3 | GPIO13 | AUDIO_WS | J15.4 |
| L4 | GPIO12 | - | Boot strap, unused |
| L5 | GPIO14 | AUDIO_BCLK | J15.3 |
| L6 | GPIO27 | OUT3_CTL | U3 pins 5+6, J9 |
| L7 | GPIO26 | OUT2_CTL | U3 pins 3+4, J8 |
| L8 | GPIO25 | OUT1_CTL | U3 pins 1+2, J7 |
| L9 | GPIO33 | OUT4_CTL | U3 pins 7+8, J10 |
| L10 | GPIO32 | SERVO_PWM | R17 to J13.3 |
| L11 | GPIO35 | GPIO35_AUX | J17.4, input only |
| L12 | GPIO34 | SWITCH_N | J12, LOW = RUN |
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
| R11 | GPIO21 | I2C_SDA | J16.3 |
| R12 | GPIO3 (RX0) | - | USB serial |
| R13 | GPIO1 (TX0) | - | USB serial |
| R14 | GPIO22 | I2C_SCL | J16.4 |
| R15 | GPIO23 | AUDIO_DOUT | J15.5 |

## Connectors (pin 1 first)

| Connector | Pins |
|---|---|
| J1 | 5V, GND |
| J2 | HV+, GND (12.6 V max) |
| J3-J6 | 5V, DATA, GND (LED 1-4) |
| J7-J10 | VLOAD, SWx- (loads 1-4) |
| J11 | 5V, VLOAD, HV (selector switch) |
| J12 | SW, GND |
| J13 | GND, SERVO_5V, signal |
| J14 | 5-6V, GND (servo supply) |
| J15 | 3V3, GND, BCLK, WS, DATA |
| J16 | 3V3, GND, SDA, SCL |
| J17 | 3V3, GND, IO4, IO35, IO36, IO39 |
| J18 | SW, GND (JST-XH, not fitted) |
