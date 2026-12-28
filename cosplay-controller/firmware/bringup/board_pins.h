// Cosplay controller Rev 0.2 pin map. Single source for GPIO numbers.
#pragma once
#include <stdint.h>

constexpr uint8_t PIN_LED[4]  = {16, 17, 18, 19};  // J3..J6 via SN74HCT125N
constexpr uint8_t PIN_OUT[4]  = {25, 26, 27, 33};  // J7..J10 via paired ULN2803A, HIGH = load on
constexpr uint8_t PIN_SWITCH  = 34;                // J12, signal switch, external pull-up, LOW = RUN, HIGH or unplugged = OFF
constexpr uint8_t PIN_SERVO   = 32;                // J13
constexpr uint8_t PIN_SDA     = 21, PIN_SCL = 22;  // J16
constexpr uint8_t PIN_I2S_BCLK = 14, PIN_I2S_WS = 13, PIN_I2S_DOUT = 23;  // J15
constexpr uint8_t PIN_SPARE_IO = 4;                // J17
constexpr uint8_t PIN_SPARE_IN[3] = {35, 36, 39};  // J17, input only, no internal pulls
constexpr uint8_t PIN_STATUS  = 2;                 // LED on the ESP32 module
