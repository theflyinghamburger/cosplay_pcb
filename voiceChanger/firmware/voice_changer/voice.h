// Voice effects and button logic. Integer maths only in process() (the C3 has no
// FPU) and no Arduino calls, so it can also be tested on a PC. Samples are signed 24-bit.
#pragma once
#include <math.h>
#include <stdint.h>

constexpr int SAMPLE_RATE = 32000;

enum Mode : uint8_t { MUTE, CLEAN, PITCH, ROBOT, MODE_COUNT };  // the button steps in this order
constexpr const char *MODE_NAME[MODE_COUNT] = {"mute", "clean", "pitch", "robot"};

struct Settings {
  int volume = 30;   // 0..100 %. 100 drives the amplifier to its limit
  int gain = 12;     // 0..36 dB of microphone amplification
  int gate = -80;    // dBFS; quieter than this is silenced. -80 = off
  int pitch = 75;    // 50..160 % (below 100 = deeper)
  int robot = 70;    // 30..200 Hz
};

inline int clampInt(int v, int lo, int hi) { return v < lo ? lo : v > hi ? hi : v; }

inline Settings limited(Settings s) {
  s.volume = clampInt(s.volume, 0, 100);
  s.gain = clampInt(s.gain, 0, 36);
  s.gate = clampInt(s.gate, -80, -10);
  s.pitch = clampInt(s.pitch, 50, 160);
  s.robot = clampInt(s.robot, 30, 200);
  return s;
}

// True once per press. A button held at boot is ignored until it is released.
class Button {
 public:
  bool update(bool down, uint32_t nowMs) {
    if (down != raw_) { raw_ = down; since_ = nowMs; }
    if (nowMs - since_ < DEBOUNCE_MS || raw_ == stable_) return false;
    stable_ = raw_;
    return stable_;
  }
 private:
  static constexpr uint32_t DEBOUNCE_MS = 30;
  bool raw_ = true, stable_ = true;  // start as "pressed": a release must come first
  uint32_t since_ = 0;
};

// request() and apply() may be called from another task: each writes whole 32-bit values.
class Voice {
 public:
  static constexpr int32_t CEILING = 8300000;  // limiter, just under full scale (8388607)

  Voice() {
    for (int i = 0; i < 256; i++) sine_[i] = int16_t(32767 * sinf(i * 2 * float(M_PI) / 256));
    apply(Settings());
  }

  void request(Mode m) { wanted_ = m; }  // fades out, switches, fades in
  Mode active() const { return mode_; }

  void apply(Settings s) {
    s = limited(s);
    volumeTarget_ = s.volume * s.volume * 32768 / 10000;  // squared: feels even to the ear
    boostTarget_ = int32_t(256 * powf(10, s.gain / 20.0f));
    gateLevel_ = s.gate <= -80 ? 0 : int32_t(8388607 * powf(10, s.gate / 20.0f));
    pitchStep_ = uint32_t(65536 * (100 - s.pitch) / 100);
    robotStep_ = uint32_t((uint64_t(s.robot) << 32) / SAMPLE_RATE);
  }

  int32_t process(int32_t x) {
    // High-pass, about 160 Hz: removes DC, rumble and bass that a small speaker wastes
    lowpass_ += (int64_t(x) * 256 - lowpass_) >> 5;
    x -= int32_t(lowpass_ >> 8);
    x = mul(x, gateGain(x));

    line_[pos_] = x;
    int32_t y = 0;
    switch (mode_) {
      case CLEAN: y = x; break;
      case PITCH: y = pitchShift(); break;
      case ROBOT: y = ringMod(x); break;
      default: break;
    }
    pos_ = (pos_ + 1) & (LINE - 1);

    int32_t change = boostTarget_ - boost_;  // glide, so moving the slider does not click
    boost_ += change / 256 + (change > 0) - (change < 0);
    int64_t loud = (int64_t(y) * boost_) >> 8;
    y = loud > MAX_IN ? MAX_IN : loud < -MAX_IN ? -MAX_IN : int32_t(loud);
    int32_t target = volumeTarget_;
    volume_ += target > volume_ ? min4(target - volume_) : -min4(volume_ - target);
    return mul(mul(limit(y), volume_), fade());
  }

 private:
  static constexpr int LINE = 2048;            // samples, power of two
  static constexpr uint32_t WINDOW = 1024;     // 32 ms grain; sets the delay of PITCH
  static constexpr int32_t MAX_IN = 1 << 29;
  static constexpr int32_t FADE_STEP = 32768 / (SAMPLE_RATE / 100);  // 10 ms
  static constexpr int GATE_HOLD = SAMPLE_RATE / 5;                  // 200 ms, keeps word endings

  static int32_t mul(int32_t a, int32_t q15) { return int32_t((int64_t(a) * q15) >> 15); }
  static int32_t min4(int32_t v) { return v < 4 ? v : 4; }

  int32_t gateGain(int32_t x) {
    int32_t mag = x < 0 ? -x : x;
    if (mag >= gateLevel_) hold_ = GATE_HOLD;
    else if (hold_ > 0) hold_--;
    if (hold_ > 0) gate_ = gate_ > 32768 - 256 ? 32768 : gate_ + 256;  // opens in 4 ms
    else gate_ = gate_ < 16 ? 0 : gate_ - 16;                         // closes in 64 ms
    return gate_;
  }

  int32_t tap(uint32_t delayQ16) const {
    uint32_t i = delayQ16 >> 16;
    int32_t frac = (delayQ16 & 0xFFFF) >> 1;
    int32_t a = line_[(pos_ - i) & (LINE - 1)], b = line_[(pos_ - i - 1) & (LINE - 1)];
    return a + mul(b - a, frac);
  }

  // Two read heads drift through the delay line; each is silent when it jumps back.
  int32_t pitchShift() {
    delay_ = (delay_ + pitchStep_) & (WINDOW * 65536 - 1);
    uint32_t other = (delay_ + WINDOW * 32768) & (WINDOW * 65536 - 1);
    int32_t w = delay_ >> 10;  // 0..65535 across the window
    w = w < 32768 ? w : 65535 - w;
    return mul(tap(delay_), w) + mul(tap(other), 32767 - w);
  }

  int32_t ringMod(int32_t x) {
    phase_ += robotStep_;
    return mul(x, sine_[phase_ >> 24]) + (x >> 2);
  }

  int32_t limit(int32_t x) {
    int32_t mag = x < 0 ? -x : x;
    env_ -= env_ >> 11;  // about 64 ms release
    if (mag > env_) env_ = mag;
    return env_ <= CEILING ? x : mul(x, ((CEILING >> 8) << 15) / ((env_ >> 8) + 1));
  }

  int32_t fade() {
    if (mode_ != wanted_) {
      gain_ -= FADE_STEP;
      if (gain_ <= 0) { gain_ = 0; mode_ = wanted_; }
    } else if (gain_ < 32768) {
      gain_ += FADE_STEP;
      if (gain_ > 32768) gain_ = 32768;
    }
    return gain_;
  }

  volatile int32_t volumeTarget_, boostTarget_, gateLevel_;
  volatile uint32_t pitchStep_, robotStep_;
  volatile Mode wanted_ = MUTE;

  int32_t line_[LINE] = {};
  int16_t sine_[256];
  uint32_t pos_ = 0, delay_ = 0, phase_ = 0;
  int64_t lowpass_ = 0;
  int32_t env_ = 0, gain_ = 0, volume_ = 0, gate_ = 0, hold_ = 0, boost_ = 256;
  Mode mode_ = MUTE;
};
