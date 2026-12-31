# IR component and material sources

Vendor documentation reviewed for the IR-0.1 shortlist on 26 December 2026.
These links establish candidate characteristics; they do not establish stock,
price, a final package choice or system performance.

| Candidate / topic | Primary source | Used for |
| --- | --- | --- |
| TSAL6100 | [Vishay datasheet](https://www.vishay.com/docs/81009/tsal6100.pdf) | 940 nm emitter, 5 mm package and angular output |
| BPV10NF | [Vishay datasheet](https://www.vishay.com/docs/81503/bpv10nf.pdf) | Photodiode spectral response, daylight-blocking package and acceptance |
| OPA381 | [TI datasheet](https://www.ti.com/lit/ds/symlink/opa381.pdf) | TIA supply/input/output limits, feedback layout and compensation |
| OPA381AIDGKR | [TI ordering detail](https://www.ti.com/product/OPA381/part-details/OPA381AIDGKR) | Exact DGK package; match adapter before procurement |
| XIAO RP2040 | [Seeed documentation](https://wiki.seeedstudio.com/XIAO-RP2040/) | Original versus Plus, GPIO/ADC, interfaces and power distinctions |
| XIAO package | [Seeed mechanical guide](https://www.seeedstudio.com/blog/wp-content/uploads/2022/08/Seeed-Studio-XIAO-Series-Package-and-PCB-Design.pdf) | Nominal original-board outline; connector/height envelope still to measure |
| 2N3904BU | [onsemi datasheet](https://www.onsemi.com/pdf/datasheet/2n3904-d.pdf) | Low-current switch and manufacturer package/pinout |
| NinjaFlex | [NinjaTek product information](https://ninjatek.com/shop/ninjaflex/) | User-owned material family, 85A hardness, diameter options |
| NinjaFlex printing | [NinjaTek guidelines](https://ninjatek.com/support/printing-guidelines/) | Manufacturer starting ranges, subject to actual printer/nozzle |
| Modulated light barriers | [Vishay receiver discussion](https://origin-www.vishay.com/en/company/press/releases/2023/2023-TSSP93038DF1PZA/) | Sunlight/sensitivity tradeoffs; the integrated receiver is background information, not the selected detector |

The stage-one receiver is analog so raw ambient/signal levels and saturation
remain observable. An integrated remote-control receiver with hidden AGC is
not assumed interchangeable with a PIN photodiode/TIA channel.

## One-pair bench draft review - 27 December 2026

The linked TI OPA381 datasheet, Vishay optical datasheets, onsemi 2N3904
datasheet and Seeed original XIAO RP2040 documentation were revisited for the
[one-pair schematic](../hardware/one-pair/README.md). The draft records the DGK
amplifier pin mapping, onsemi E/B/C order and XIAO A0/GPIO26 and D6/GPIO0
assignments. Feedback and ADC trial populations still require measurements;
vendor specifications do not verify this assembled circuit or its optics.
