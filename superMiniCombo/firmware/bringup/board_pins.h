// Pin map, cosplay controller C3, Rev 0.4. ESP32-C3 SuperMini only.
#pragma once

#define PIN_OUT1      0   // ULN2803A group 1, active HIGH
#define PIN_OUT2      1   // ULN2803A group 2, active HIGH
#define PIN_LED1      3
#define PIN_SWITCH_N  4   // closed = LOW = RUN, internal pull-up
#define PIN_I2S_BCLK  5
#define PIN_I2S_WS    6
#define PIN_I2S_DOUT  7
#define PIN_LED2     10
#define PIN_AUX20    20   // mic data, I2C SDA or servo: one only
#define PIN_AUX21    21   // I2C SCL only
// GPIO2, 8, 9 are boot straps and GPIO18, 19 are USB: do not use.

// Must match the ONE expansion connector fitted on the board.
#define PROFILE_PLAYBACK 0   // nothing fitted
#define PROFILE_MIC      1   // J10
#define PROFILE_I2C      2   // J8
#define PROFILE_SERVO    3   // J9
