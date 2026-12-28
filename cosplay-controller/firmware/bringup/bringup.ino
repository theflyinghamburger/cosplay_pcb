// Hardware bring-up test for the cosplay controller, Rev 0.2.
// Needs: esp32 Arduino core 3.x or later (compiled with 4.0.0), Adafruit NeoPixel. Board: "DOIT ESP32 DEVKIT V1".
//
// Program over USB with the module in the board. Unplug J1 and J2 first, unless
// you have checked that your module has the diode between USB 5 V and VIN.
// Serial monitor: 115200. The module's blue LED also blinks once per I2C device.
//
// The run switch on J12 is only a signal to GPIO34. Power stays on when it is
// open, so this code is what turns everything off.
//
// Switch closed: chase on J3, J4, J5, J6 in turn, then the optional tests below.
// Switch open or unplugged: LEDs black, load outputs, servo pulses and audio off.
#include <Adafruit_NeoPixel.h>
#include <Wire.h>
#include "board_pins.h"

// Leave at 0 until the JP1 voltage is set and checked with a test load.
#define ENABLE_LOAD_TEST  0
#define ENABLE_SERVO_TEST 0
#define ENABLE_AUDIO_TEST 0  // quiet 440 Hz tone on J15

constexpr uint16_t PIXELS = 8;       // pixels driven per strip
constexpr uint8_t  BRIGHTNESS = 20;  // of 255; keep low on USB power (about 1 A for everything)
constexpr uint32_t DEBOUNCE_MS = 30;

#if ENABLE_AUDIO_TEST
#include <ESP_I2S.h>
I2SClass i2s;
#endif

Adafruit_NeoPixel strip[4] = {
  {PIXELS, PIN_LED[0], NEO_GRB + NEO_KHZ800}, {PIXELS, PIN_LED[1], NEO_GRB + NEO_KHZ800},
  {PIXELS, PIN_LED[2], NEO_GRB + NEO_KHZ800}, {PIXELS, PIN_LED[3], NEO_GRB + NEO_KHZ800}};

bool running = false;

void allOff() {
  for (uint8_t p : PIN_OUT) digitalWrite(p, LOW);
  for (auto &s : strip) { s.clear(); s.show(); }
}

// Debounced switch. Turns everything off as soon as RUN is lost.
bool poll() {
  static bool last = false;
  static uint32_t since = 0;
  bool now = digitalRead(PIN_SWITCH) == LOW;
  if (now != last) { last = now; since = millis(); }
  if (now != running && millis() - since >= DEBOUNCE_MS) {
    running = now;
    if (!running) allOff();
  }
  return running;
}

// Delay that keeps polling; false if stopped.
bool wait(uint32_t ms) {
  for (uint32_t t = millis(); millis() - t < ms; delay(1))
    if (!poll()) return false;
  return poll();
}

void setup() {
  for (uint8_t p : PIN_OUT) { digitalWrite(p, LOW); pinMode(p, OUTPUT); }
  for (uint8_t p : PIN_LED) { digitalWrite(p, LOW); pinMode(p, OUTPUT); }
  pinMode(PIN_SWITCH, INPUT);  // external pull-up R13
  pinMode(PIN_STATUS, OUTPUT);
  for (auto &s : strip) { s.begin(); s.setBrightness(BRIGHTNESS); }
  allOff();

  Serial.begin(115200);
  Wire.begin(PIN_SDA, PIN_SCL);
  Wire.setTimeOut(20);
  for (uint8_t a = 0x08; a < 0x78; a++) {
    Wire.beginTransmission(a);
    if (Wire.endTransmission() == 0) {
      Serial.printf("I2C device at 0x%02X\n", a);
      digitalWrite(PIN_STATUS, HIGH); delay(200);
      digitalWrite(PIN_STATUS, LOW);  delay(200);
    }
  }
}

void loop() {
  if (!poll()) { delay(1); return; }

  for (auto &s : strip) {
    for (uint16_t i = 0; i < PIXELS; i++) {
      s.clear();
      s.setPixelColor(i, s.Color(255, 255, 255));
      s.show();
      if (!wait(80)) return;
    }
    s.clear(); s.show();
  }

#if ENABLE_LOAD_TEST
  for (uint8_t p : PIN_OUT) {  // one output at a time
    digitalWrite(p, HIGH);
    if (!wait(500)) return;
    digitalWrite(p, LOW);
    if (!wait(500)) return;
  }
#endif

#if ENABLE_SERVO_TEST
  ledcAttach(PIN_SERVO, 50, 14);
  for (uint32_t us : {1400, 1600, 1500}) {  // small movement around centre
    ledcWrite(PIN_SERVO, us * 16384 / 20000);
    if (!wait(600)) break;
  }
  ledcDetach(PIN_SERVO);
#endif

#if ENABLE_AUDIO_TEST
  i2s.setPins(PIN_I2S_BCLK, PIN_I2S_WS, PIN_I2S_DOUT);
  if (i2s.begin(I2S_MODE_STD, 16000, I2S_DATA_BIT_WIDTH_16BIT, I2S_SLOT_MODE_STEREO)) {
    for (uint32_t n = 0; n < 16000 && poll(); n++) {  // one second
      int16_t v = 1500 * sinf(2 * PI * 440 * n / 16000);
      int16_t frame[2] = {v, v};
      i2s.write((uint8_t *)frame, sizeof frame);
    }
    i2s.end();
  }
#endif
}
