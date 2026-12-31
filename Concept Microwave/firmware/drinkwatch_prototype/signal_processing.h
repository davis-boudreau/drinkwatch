#pragma once
#include "acquisition_config.h"

// Transposed direct-form II; float is 32 bits on the ATmega328P.
struct NotchSection {
  float s1 = 0.0f;
  float s2 = 0.0f;
  float process(float x) {
    const float* c = Acquisition::NOTCH_COEFFS;
    const float y = c[0] * x + s1;
    s1 = c[1] * x - c[3] * y + s2;
    s2 = c[2] * x - c[4] * y;
    return y;
  }
  void reset() { s1 = s2 = 0.0f; }
};

struct LightingNotch {
  NotchSection section[Acquisition::NOTCH_SECTIONS];
  float process(float x) {
    for (uint8_t i = 0; i < Acquisition::NOTCH_SECTIONS; ++i) x = section[i].process(x);
    return x;
  }
  void reset() {
    for (uint8_t i = 0; i < Acquisition::NOTCH_SECTIONS; ++i) section[i].reset();
  }
};
