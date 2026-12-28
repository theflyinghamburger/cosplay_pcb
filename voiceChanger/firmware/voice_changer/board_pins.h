// Voice changer Rev 0.7 pin map. Single source for GPIO numbers.
#pragma once
constexpr int PIN_I2S_BCLK = 5;  // mic SCK + amp BCLK
constexpr int PIN_I2S_WS   = 6;  // mic WS + amp LRC
constexpr int PIN_I2S_RX   = 3;  // mic SD, 100k pull-down R2
constexpr int PIN_I2S_TX   = 7;  // amp DIN
constexpr int PIN_BUTTON   = 4;  // J4, internal pull-up, LOW = pressed
// GPIO2, 8, 9 are boot straps and GPIO21 prints the boot log: leave them alone.
