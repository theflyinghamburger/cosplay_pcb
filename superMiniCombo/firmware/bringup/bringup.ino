// Bring-up test for the ESP32-C3 cosplay controller, Rev 0.4.
// Board: "ESP32C3 Dev Module", USB CDC On Boot: Enabled.
// Program the module OUT of the carrier, then fit it with the power off.
//
// Everything risky is off by default. Turn tests on one at a time.

#include <Wire.h>
#include <ESP_I2S.h>
#include "board_pins.h"

#ifndef EXPANSION
#define EXPANSION PROFILE_MIC          // J10 fitted: this build
#endif
#ifndef ENABLE_LOAD_TEST
#define ENABLE_LOAD_TEST 0
#endif
#ifndef ENABLE_AUDIO_TEST
#define ENABLE_AUDIO_TEST 0
#endif

const int LED1_COUNT = 8;             // set to your strips
const int LED2_COUNT = 8;
const uint8_t LED_LEVEL = 24;         // 0-255
const int LED_BUDGET_MA = 500;        // both strips together, estimated
const uint32_t DEBOUNCE_MS = 30;
const float TONE_LEVEL = 0.05f;       // keep low for the first test

const int SAMPLE_RATE = (EXPANSION == PROFILE_MIC) ? 32000 : 48000;
const int LED_MAX = 300;
static_assert(LED1_COUNT <= LED_MAX && LED2_COUNT <= LED_MAX, "raise LED_MAX");

struct Strip { int pin; int count; uint8_t rgb[LED_MAX * 3]; };
Strip strips[2] = {{PIN_LED1, LED1_COUNT, {}}, {PIN_LED2, LED2_COUNT, {}}};
static rmt_data_t symbols[LED_MAX * 24];
I2SClass i2s;
bool audioReady = false;
bool running = false;

// ---------- LEDs ----------
// Estimate: 1 mA idle per pixel plus 20 mA per colour at full level. Measure your strips.
uint32_t estimateMilliamps() {
  uint32_t sum = 0;
  for (auto &s : strips) for (int i = 0; i < s.count * 3; i++) sum += s.rgb[i];
  return LED1_COUNT + LED2_COUNT + sum * 20 / 255;
}

void showStrip(Strip &s, uint32_t scale) {
  int n = 0;
  for (int p = 0; p < s.count; p++) {
    const uint8_t grb[3] = {s.rgb[p * 3 + 1], s.rgb[p * 3], s.rgb[p * 3 + 2]};
    for (uint8_t c : grb) {
      uint8_t v = c * scale / 256;
      for (int b = 7; b >= 0; b--) {          // 0.1 us ticks
        bool one = v & (1 << b);
        symbols[n].level0 = 1; symbols[n].duration0 = one ? 8 : 4;
        symbols[n].level1 = 0; symbols[n].duration1 = one ? 4 : 8;
        n++;
      }
    }
  }
  if (!rmtWrite(s.pin, symbols, n, RMT_WAIT_FOR_EVER)) Serial.printf("RMT write failed, GPIO%d\n", s.pin);
}

void showAll() {
  uint32_t ma = estimateMilliamps();
  uint32_t scale = ma > (uint32_t)LED_BUDGET_MA ? 256UL * LED_BUDGET_MA / ma : 256;
  for (auto &s : strips) showStrip(s, scale);
  delayMicroseconds(300);                     // latch
}

void clearAll() {
  for (auto &s : strips) memset(s.rgb, 0, sizeof(s.rgb));
  showAll();
}

// ---------- Run/stop ----------
bool switchClosed() {                         // debounced
  static bool stable = false, last = false;
  static uint32_t since = 0;
  bool now = digitalRead(PIN_SWITCH_N) == LOW;
  if (now != last) { last = now; since = millis(); }
  if (millis() - since >= DEBOUNCE_MS) stable = now;
  return stable;
}

void stopOutputs() {
  digitalWrite(PIN_OUT1, LOW);
  digitalWrite(PIN_OUT2, LOW);
  clearAll();
}

// Waits, but gives up at once when the switch opens. Every test step uses this.
bool waitRun(uint32_t ms) {
  uint32_t t = millis();
  do {
    if (!switchClosed()) { stopOutputs(); running = false; return false; }
    delay(2);
  } while (millis() - t < ms);
  return true;
}

// ---------- Audio ----------
void startAudio() {
  i2s.setPins(PIN_I2S_BCLK, PIN_I2S_WS, PIN_I2S_DOUT, EXPANSION == PROFILE_MIC ? PIN_AUX20 : -1);
  auto width = EXPANSION == PROFILE_MIC ? I2S_DATA_BIT_WIDTH_32BIT : I2S_DATA_BIT_WIDTH_16BIT;
  audioReady = i2s.begin(I2S_MODE_STD, SAMPLE_RATE, width, I2S_SLOT_MODE_STEREO);
  Serial.println(audioReady ? "I2S started" : "I2S FAILED");
}

template <typename T> bool playTone(float hz, uint32_t ms, float full) {
  const int FRAMES = 128;
  static T buf[FRAMES * 2];
  uint32_t total = SAMPLE_RATE * ms / 1000, ramp = SAMPLE_RATE / 50;
  bool ok = true;
  for (uint32_t i = 0; i < total;) {
    if (ok && !switchClosed()) { ok = false; total = min(total, i + ramp); }   // ramp down, then stop
    int k = 0;
    for (; k < FRAMES && i < total; k++, i++) {
      float gain = min(1.0f, min(i, total - i) / (float)ramp);
      T v = (T)(sinf(2 * PI * hz * i / SAMPLE_RATE) * gain * TONE_LEVEL * full);
      buf[2 * k] = buf[2 * k + 1] = v;
    }
    i2s.write((uint8_t *)buf, k * 2 * sizeof(T));
  }
  memset(buf, 0, sizeof(buf));
  for (int i = 0; i < 16; i++) i2s.write((uint8_t *)buf, sizeof(buf));         // silence
  if (!ok) { stopOutputs(); running = false; }
  return ok;
}

void micLevel() {                             // INMP441: 24-bit data in the left 32-bit slot
  static int32_t buf[256];
  int32_t lo = INT32_MAX, hi = INT32_MIN;
  for (int n = 0; n < 20; n++) {
    size_t got = i2s.readBytes((char *)buf, sizeof(buf)) / 4;
    if (n < 4) continue;                      // start-up samples
    for (size_t i = 0; i < got; i += 2) { int32_t v = buf[i] >> 8; lo = min(lo, v); hi = max(hi, v); }
  }
  Serial.printf("Mic min %ld max %ld (24-bit; equal values mean no data)\n", (long)lo, (long)hi);
}

// ---------- Tests ----------
bool testStrips() {
  const uint8_t colours[3][3] = {{LED_LEVEL, 0, 0}, {0, LED_LEVEL, 0}, {0, 0, LED_LEVEL}};
  for (int s = 0; s < 2; s++) {
    Serial.printf("LED%d red, green, blue\n", s + 1);
    for (auto &c : colours) {
      for (int p = 0; p < strips[s].count; p++) memcpy(&strips[s].rgb[p * 3], c, 3);
      showAll();
      if (!waitRun(400)) return false;
    }
    clearAll();
  }
  return true;
}

bool testLoads() {
  for (int pin : {PIN_OUT1, PIN_OUT2}) {
    Serial.printf("OUT%d on for 1 s\n", pin == PIN_OUT1 ? 1 : 2);
    digitalWrite(pin, HIGH);
    if (!waitRun(1000)) return false;
    digitalWrite(pin, LOW);
    if (!waitRun(500)) return false;
  }
  return true;
}

void scanI2C() {
  int found = 0;
  for (uint8_t a = 8; a < 0x78; a++) {
    Wire.beginTransmission(a);
    if (Wire.endTransmission() == 0) { Serial.printf("I2C device at 0x%02X\n", a); found++; }
  }
  if (!found) Serial.println("I2C: nothing found (pull-ups fitted?)");
}

bool testServo() {                            // 50 Hz, 14 bit: 1000-2000 us
  for (int us : {1500, 1300, 1700, 1500}) {
    ledcWrite(PIN_AUX20, us * 16384UL / 20000);
    if (!waitRun(600)) { ledcWrite(PIN_AUX20, 0); return false; }
  }
  ledcWrite(PIN_AUX20, 0);
  return true;
}

void setup() {
  for (int pin : {PIN_OUT1, PIN_OUT2, PIN_LED1, PIN_LED2}) { digitalWrite(pin, LOW); pinMode(pin, OUTPUT); digitalWrite(pin, LOW); }
  pinMode(PIN_SWITCH_N, INPUT_PULLUP);
  Serial.begin(115200);
  Serial.setTxTimeoutMs(0);                   // never block when no USB host is attached

  for (auto &s : strips) {
    if (!rmtInit(s.pin, RMT_TX_MODE, RMT_MEM_NUM_BLOCKS_1, 10000000)) Serial.printf("RMT init failed, GPIO%d\n", s.pin);
    rmtSetEOT(s.pin, 0);
  }
  clearAll();
  if (ENABLE_AUDIO_TEST || EXPANSION == PROFILE_MIC) startAudio();
  if (EXPANSION == PROFILE_I2C) Wire.begin(PIN_AUX20, PIN_AUX21, 100000);
  if (EXPANSION == PROFILE_SERVO) { ledcAttach(PIN_AUX20, 50, 14); ledcWrite(PIN_AUX20, 0); }
}

void loop() {
  bool closed = switchClosed();
  if (closed != running) {
    running = closed;
    Serial.println(running ? "RUN" : "STOP");
    if (!running) stopOutputs();
  }
  if (!running) { delay(5); return; }

  if (!testStrips()) return;
  if (ENABLE_LOAD_TEST && !testLoads()) return;
  if (ENABLE_AUDIO_TEST && audioReady) {
    bool ok = EXPANSION == PROFILE_MIC ? playTone<int32_t>(440, 500, 2147483000.0f) : playTone<int16_t>(440, 500, 32767.0f);
    if (!ok) return;
  }
  if (EXPANSION == PROFILE_MIC && audioReady) micLevel();
  if (EXPANSION == PROFILE_I2C) scanI2C();
  if (EXPANSION == PROFILE_SERVO && !testServo()) return;
  waitRun(1000);
}
