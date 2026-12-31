# Rev B calculated nominal response

Ideal linear circuit; 400-ohm source, stiff buffered reference. No physical measurements.

| Signal path | Peak gain | Lower -3 dB | Upper -3 dB |
| --- | ---: | ---: | ---: |
| analog | 70.01 dB | 2.86 Hz | 79.57 Hz |
| 50hz_mains | 70.01 dB | 2.86 Hz | 76.03 Hz |
| 60hz_mains | 70.01 dB | 2.86 Hz | 78.21 Hz |

Analog attenuation at 500 Hz relative to peak: -67.3 dB.

| Mains | Digital attenuation at notch center | Worst at center +/-0.1 Hz |
| --- | ---: | ---: |
| 50 Hz | -226.4 dB | -66.8 dB |
| 60 Hz | -249.2 dB | -69.4 dB |

The deep null is mathematical, not a measured system guarantee.
ADC quantization, noise, clock error, mains drift and prior analog clipping limit actual rejection.
Two Q=10 sections tolerate small frequency errors; calibrate the clock/center and measure.
The digital notch follows the ADC; all analog stages must remain linear.
