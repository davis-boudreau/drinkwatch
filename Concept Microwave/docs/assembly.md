# Rev B assembly and wiring

Build from [the schematic](../hardware/drinkwatch/drinkwatch.pdf) and
[the BOM](../hardware/bom.md). The KiCad project has two schematic sheets and
a local symbol library. It does not include a routed PCB, Gerbers or final
capacitor footprints. Select the actual capacitor packages before PCB layout.

## Main components

- U1/U2: **MCP6024-E/P**, PDIP-14. Use quality sockets if helpful. The original
  LM358 cannot be used in this circuit's quad-op-amp locations. A pin-compatible
  quad such as LM324 is not an electrically equivalent substitute.
- U3: **MCP1700-3002E/TO**, fixed 3.0 V, TO-92. Confirm the full ordering code,
  voltage and pin orientation from the manufacturer's drawing.
- R1–R13: 1%, 0.25 W metal film. C5/C8 and C15–C18 require stable, accurately
  valued filter capacitors. Measure/select C2/C7 to +/-10% or better.
- C1/C6: non-polar, low-leakage 10 uF. Film is preferred where practical;
  verify leakage if substituting a bipolar electrolytic. Avoid relying on
  high-K ceramic nominal capacitance without checking its bias dependence.
- C11/C12: 4.7 uF X7R with at least 1 uF effective capacitance at working bias;
  use short adapters if necessary on a soldered prototype. Do not put these
  remotely from the regulator pins.

## Connections

| Connector | Pin | Connect to |
| --- | ---: | --- |
| J1 | 1 | Sensor's verified 3.0 V supply terminal |
| J1 | 2 | Sensor's verified IF terminal |
| J1 | 3 | Sensor's verified GND terminal |
| J2 | 1 | Uno regulated 5 V |
| J2 | 2 | Uno GND |
| J2 | 3 | Uno A0 |
| J3 | 1 | Filtered analog ADC_OUT; scope or other high-impedance instrument |
| J3 | 2 | GND |

**J1 numbers are generic connector assignments, not the physical sensor pinout.**
Use the module's orientation drawing and markings. The family datasheet's
illustration may label the supply +5V for a 5 V variant; the C933801 requires
3.0 V. J3 is an output, not the former external 3 V supply input. Do not connect
an external supply to J3 or SENSOR_3V.

Power the Uno by USB for the initial experiment and use its 5 V rail for J2.
Do not connect a second external 5 V supply simultaneously unless the sources
are deliberately isolated. Establish common ground before connecting A0.
Never connect the sensor to Uno 3.3 V, 5 V or VIN.

The firmware uses the built-in D13 LED. Uno D7 is a timing output for a scope:
500 Hz nominal, corresponding to 1,000 ADC samples/s. Leave it unloaded if not
measuring it. Timer1 is reserved; Servo/Timer1 PWM libraries conflict.

## Test points

| Test point | Net | Expected quiescent voltage / use |
| --- | --- | --- |
| TP1 | SENSOR_3V | 2.85–3.15 V under sensor load |
| TP2 | VREF | Approximately half the measured 5 V rail |
| TP3 | A_OUT | Near VREF; first-stage AC waveform |
| TP4 | AMP_OUT | Near VREF; high-gain output before anti-alias filters |
| TP5 | LP2_OUT | Near VREF; four-pole filter output |
| TP6 | ADC_OUT | Near VREF; Uno A0 signal after driver/isolation |
| TP7 | GND | Instrument ground reference |
| TP8 | 5V | Regulated input rail |

With no motion, small DC departures from VREF are normal. Persistent rail
outputs, oscillation or pronounced drift need investigation before continuing.

## Construction details

Place C4 at U1 pin 4/pin 11 and C9 at U2 pin 4/pin 11, with very short return
paths. Place C13/C14 beside the sensor and C11/C12 beside U3. Keep the raw IF
lead at or below the application note's approximately 1.5 cm recommendation;
screen it where practical. Build the amplifier near the module, not at the far
end of a long sensor cable.

Route quiet analog returns together and avoid sharing the IF/reference return
path with USB/LED switching currents. Keep the two high-gain stages away from
their own output wiring to limit feedback pickup. Soldered construction and
clean, dry surfaces are preferable at this gain; inspect for leakage and flux
residue around megohm nodes. A solderless board can be useful for early checks
but is not evidence of final noise performance.

C2/C7 positive terminals face A_RC/B_RC; C3 positive faces BIAS_RAW, C10
positive faces 5V and C14 positive faces SENSOR_3V. C1/C6 are non-polar.
Do not attach both inputs of an unused amplifier to ground: wire the followers
as drawn. Verify every IC pin against its package drawing before power-up.

Proceed with the [staged test plan](testing.md).
