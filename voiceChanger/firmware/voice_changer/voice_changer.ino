// Cosplay voice changer, Rev 0.7. Also the bring-up test: the serial report shows mic level and timing.
// Needs: esp32 Arduino core 3.x (compiled with 3.3.12). Board: "Nologo ESP32C3 Super Mini", USB CDC On Boot: Enabled (the default).
//
// USB: either unplug J1, or remove JP1. Never connect J1 and USB together with JP1 fitted.
// With J1 unplugged and JP1 fitted, USB powers everything: keep the volume low.
//
// Phone control: join the "voice-changer" Wi-Fi, then open http://192.168.4.1
// The password is made on first start and printed on the serial monitor (115200)
// until a phone joins. Erasing the flash makes a new one.
//
// Always starts muted. Each button press steps: mute -> clean -> pitch -> robot -> mute.
#include <Preferences.h>
#include <WebServer.h>
#include <WiFi.h>
#include <driver/i2s_std.h>
#include <esp_timer.h>
#include "board_pins.h"
#include "page.h"
#include "voice.h"

constexpr char WIFI_NAME[] = "voice-changer";
constexpr wifi_power_t WIFI_POWER = WIFI_POWER_8_5dBm;  // enough for a phone in your hand; less noise in the mic
constexpr int FRAMES = 128;                             // 4 ms per block
constexpr int DMA_BLOCKS = 3;

static i2s_chan_handle_t tx, rx;
static Voice voice;
static Settings settings;
static volatile uint8_t mode = MUTE;
static WebServer server(80);
static Preferences store;
static String password;
static int levelDb = -99;
static volatile uint32_t lostBlocks, ioErrors, worstUs;
static volatile int32_t peakL, peakR;

static bool IRAM_ATTR onLost(i2s_chan_handle_t, i2s_event_data_t *, void *) {
  lostBlocks = lostBlocks + 1;
  return false;
}

static void setMode(uint8_t m) {
  mode = m;
  voice.request(Mode(m));
}

// Also reads the button: loop() can wait seconds for a phone that dropped off,
// and the button must always be able to mute.
static void audioTask(void *) {
  static Button button;
  static int32_t buf[FRAMES * 2];  // left, right, left, right...
  for (;;) {
    if (button.update(digitalRead(PIN_BUTTON) == LOW, millis())) setMode((mode + 1) % MODE_COUNT);
    size_t n = 0;
    if (i2s_channel_read(rx, buf, sizeof buf, &n, 100) != ESP_OK || n != sizeof buf) {
      ioErrors = ioErrors + 1;  // the driver sends zeros while we have nothing to play
      vTaskDelay(1);
      continue;
    }
    int64_t t0 = esp_timer_get_time();
    int32_t l = 0, r = 0;
    for (int i = 0; i < FRAMES; i++) {
      int32_t x = buf[2 * i] >> 8, other = buf[2 * i + 1] >> 8;  // 24-bit data, left-justified
      l = max(l, abs(x));
      r = max(r, abs(other));
      buf[2 * i] = buf[2 * i + 1] = voice.process(x) * 256;  // same signal to both slots
    }
    if (l > peakL) peakL = l;
    if (r > peakR) peakR = r;
    uint32_t us = esp_timer_get_time() - t0;
    if (us > worstUs) worstUs = us;
    if (i2s_channel_write(tx, buf, sizeof buf, &n, 100) != ESP_OK) ioErrors = ioErrors + 1;
  }
}

static void startAudio() {
  i2s_chan_config_t chan = I2S_CHANNEL_DEFAULT_CONFIG(I2S_NUM_0, I2S_ROLE_MASTER);
  chan.dma_desc_num = DMA_BLOCKS;
  chan.dma_frame_num = FRAMES;
  chan.auto_clear = true;  // silence, not a repeated buffer, if the task is late
  ESP_ERROR_CHECK(i2s_new_channel(&chan, &tx, &rx));  // one port, shared BCLK and WS

  i2s_std_config_t cfg = {
    .clk_cfg = I2S_STD_CLK_DEFAULT_CONFIG(SAMPLE_RATE),
    .slot_cfg = I2S_STD_PHILIPS_SLOT_DEFAULT_CONFIG(I2S_DATA_BIT_WIDTH_32BIT, I2S_SLOT_MODE_STEREO),
    .gpio_cfg = {
      .mclk = I2S_GPIO_UNUSED,
      .bclk = gpio_num_t(PIN_I2S_BCLK),
      .ws = gpio_num_t(PIN_I2S_WS),
      .dout = gpio_num_t(PIN_I2S_TX),
      .din = gpio_num_t(PIN_I2S_RX),
      .invert_flags = {},
    },
  };
  ESP_ERROR_CHECK(i2s_channel_init_std_mode(tx, &cfg));
  ESP_ERROR_CHECK(i2s_channel_init_std_mode(rx, &cfg));
  i2s_event_callbacks_t cb = {};
  cb.on_recv_q_ovf = onLost;
  ESP_ERROR_CHECK(i2s_channel_register_event_callback(rx, &cb, nullptr));
  ESP_ERROR_CHECK(i2s_channel_enable(tx));
  ESP_ERROR_CHECK(i2s_channel_enable(rx));
  // Above loop() and the web page, below the Wi-Fi driver
  if (xTaskCreate(audioTask, "audio", 4096, nullptr, 20, nullptr) != pdPASS) abort();
}

static void readArg(const char *name, int &value) {
  if (server.hasArg(name)) value = server.arg(name).toInt();
}

static void startWifi() {
  WiFi.persistent(false);
  WiFi.mode(WIFI_AP);  // the radio must be on for good random numbers
  password = store.getString("pass", "");
  if (password.length() < 8) {
    password = "";
    for (int i = 0; i < 10; i++) password += "abcdefghjkmnpqrstuvwxyz23456789"[esp_random() % 31];
    store.putString("pass", password);
  }
  WiFi.softAP(WIFI_NAME, password, 1, 0, 2);
  WiFi.setTxPower(WIFI_POWER);

  server.on("/", HTTP_GET, [] { server.send_P(200, "text/html", PAGE); });
  server.on("/state", HTTP_GET, [] {
    char s[160];
    snprintf(s, sizeof s, "{\"mode\":%d,\"volume\":%d,\"gain\":%d,\"gate\":%d,\"pitch\":%d,\"robot\":%d,\"level\":%d,\"lost\":%lu}",
             mode, settings.volume, settings.gain, settings.gate, settings.pitch, settings.robot, levelDb, (unsigned long)lostBlocks);
    server.send(200, "application/json", s);
  });
  server.on("/set", HTTP_POST, [] {
    Settings s = settings;
    readArg("volume", s.volume);
    readArg("gain", s.gain);
    readArg("gate", s.gate);
    readArg("pitch", s.pitch);
    readArg("robot", s.robot);
    settings = limited(s);
    voice.apply(settings);
    int m = mode;
    readArg("mode", m);
    if (m != mode && m >= 0 && m < MODE_COUNT) setMode(m);
    server.send(204);
  });
  // Writing flash can stop the audio for a moment, so it only happens when asked
  server.on("/save", HTTP_POST, [] {
    bool ok = store.putBytes("settings", &settings, sizeof settings) == sizeof settings;
    server.send(ok ? 204 : 500);
  });
  server.begin();
}

void setup() {
  pinMode(PIN_BUTTON, INPUT_PULLUP);
  Serial.begin(115200);
  store.begin("voice");
  if (store.getBytesLength("settings") == sizeof settings) store.getBytes("settings", &settings, sizeof settings);
  settings = limited(settings);
  voice.apply(settings);
  startWifi();
  startAudio();
}

void loop() {
  static uint32_t lastLevel = 0, lastReport = 0;
  static int32_t secondL = 0, secondR = 0;
  server.handleClient();

  if (millis() - lastLevel >= 200) {
    lastLevel = millis();
    int32_t l = peakL, r = peakR;
    peakL = 0;
    peakR = 0;
    levelDb = l > 0 ? int(20 * log10f(l / 8388607.0f)) : -99;
    secondL = max(secondL, l);
    secondR = max(secondR, r);
  }
  if (millis() - lastReport >= 1000) {
    lastReport = millis();
    // Expect: L follows your voice, R stays near 0, worst well under 4000 us, lost and errors not rising
    Serial.printf("%-5s  mic L %7ld R %7ld  worst %lu us  lost %lu  errors %lu\n", MODE_NAME[mode],
                  long(secondL), long(secondR), (unsigned long)worstUs, (unsigned long)lostBlocks, (unsigned long)ioErrors);
    if (WiFi.softAPgetStationNum() == 0)
      Serial.printf("Wi-Fi: %s  password: %s  page: http://192.168.4.1\n", WIFI_NAME, password.c_str());
    secondL = secondR = 0;
    worstUs = 0;
  }
  delay(2);
}
