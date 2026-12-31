# Rev B bill of materials

Prototype - not bench validated. Values match `design.json` and the generated schematic.

| References | Qty | Value / MPN | Specification |
| --- | ---: | --- | --- |
| R1, R2, R4, R7 | 4 | 10k | 1%, 0.25 W metal film |
| R3, R6 | 2 | 1M | 1%, 0.25 W metal film |
| R5, R8 | 2 | 562k | 1%, 0.25 W metal film |
| R9, R10 | 2 | 9.76k | 1%, 0.25 W metal film |
| R11, R12 | 2 | 4.02k | 1%, 0.25 W metal film |
| R13 | 1 | 1k | 1%, 0.25 W metal film |
| C1, C6 | 2 | 10u NP | Non-polar film preferred, >=16 V, <=10%; low leakage |
| C2, C7 | 2 | 8.2u | Low-leakage electrolytic, >=16 V; measure/select to +/-10%; positive at A_RC/B_RC |
| C3, C10, C14 | 3 | 10u | Electrolytic >=16 V, 20%; positive at BIAS_RAW/5V/SENSOR_3V respectively |
| C4, C9, C13 | 3 | 100n | X7R ceramic >=16 V, 10%; local supply bypass |
| C5, C8 | 2 | 2.4n | C0G/NP0 or film >=16 V, <=2% |
| C11, C12 | 2 | 4.7u X7R | X7R >=16 V on suitable adapter; >=1 uF effective at operating bias; regulator input/output |
| C15 | 1 | 120n film | Film >=16 V, <=2%; low-Q Sallen-Key feedback |
| C16, C18 | 2 | 100n film | Film >=16 V, <=2%; Sallen-Key shunt |
| C17 | 1 | 680n film | Film >=16 V, <=2%; high-Q Sallen-Key feedback |
| C19 | 1 | 100n | C0G or film >=16 V, <=5%; ADC charge reservoir after R13 |
| U1, U2 | 2 | MCP6024-E/P | Microchip quad rail-to-rail op amp, PDIP-14; not LM324/LM358 |
| U3 | 1 | MCP1700-3002E/TO | Microchip 3.0 V LDO, TO-92; 1=GND, 2=VIN, 3=VOUT |
| J1, J2 | 2 | Conn_01x03 | 2.54 mm 3-pin header; J1 is generic wiring connector, not module pinout |
| J3 | 1 | Conn_01x02 | 2.54 mm 2-pin filtered analog output / GND |
| TP1, TP2, TP3, TP4, TP5, TP6, TP7, TP8 | 8 | TestPoint | Wire loop or 2.54 mm test pin; see assembly test-point table |

## Additional assembly items

| Qty | Item |
| ---: | --- |
| 1 | MDU2000 C933801 sensor (3.0 V, 10.587 GHz) |
| 1 | Arduino Uno R3 / ATmega328P at 16 MHz and USB cable |
| 2 | Optional quality DIP-14 IC sockets |
| 1 | Soldered prototype board or custom PCB after layout review |
| As needed | Short screened sensor leads, ground connections, headers/mating connectors and capacitor adapters |

Use 1% resistors and <=2% stable film/C0G filter capacitors. Select C2/C7 by measurement.
C11/C12 must retain >=1 uF at operating bias; do not substitute an arbitrary electrolytic.
Capacitor body sizes/lead pitches must be selected before PCB layout; their footprints are intentionally unassigned.
IC, resistor, header and test-point footprints are assigned as construction references, not a finished PCB.
See `../docs/assembly.md` for connector and test-point assignments. No quantities include spares.
