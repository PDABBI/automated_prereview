# PM1200 quad-output power management IC data sheet

**Revision:** 1 | **Release date:** 1 May 2026 | **Classification:** PUBLIC

> SYNTHETIC SAMPLE DATA. PM1200 is a fictional product created for a training project.
> All names, part numbers, and values are invented.

PM1200DS PM1200 Quad-Output Power Management IC Data Sheet Rev. 1 — 1 May 2026 Product data sheet

This data sheet is intended for hardware engineers and power-supply designers evaluating or integrating the PM1200. See the PM1200 Evaulation Board guide for reference schematics.

## 1 Introduction

The PM1200 is a quad-output power management integrated circuit (IC). It has three synchronous step-down converters and one low-dropout regulator (LDO), controlled over Inter-Integrated Circuit (I2C).

**Table 1. Feature summary**

| Subsystem | Features |
| --- | --- |
| Buck converters | 3x synchronous, up to 3 A each |
| LDO | 1x 300 mA low-dropout regulator |
| Control | I2C interface, programmable sequencing |
| Protection | Over-current, over-temperature, under-voltage lockout |
| Package | 5 x 5 mm quad flat no-lead (QFN), 0.5 mm pitch |

### 1.1 Ordering information

**Table 2. Orderable part numbers**

| Part number | Temperature grade | Package | Silicon revision |
| --- | --- | --- | --- |
| PM1200-CQ-A1 | Commercial: 0 °C Ta to 85 °C Tj | 5 x 5 mm QFN | A1 |
| PM1200-IQ-A1 | Industrial: -40 °C Ta to 105 °C Tj | 5 x 5 mm QFN | A1 |

## 2 Electrical characteristics

### 2.1 Absolute maximum ratings

Stresses beyond the absolute maximum ratings listed in Table 3 can cause permanent damage to the device. These are stress ratings only; functional operation is not implied.

**Table 3. Absolute maximum ratings**

| Symbol | Description | Min | Typ | Max | Unit | Condition |
| --- | --- | --- | --- | --- | --- | --- |
| VIN_ABS | Input supply, absolute | -0.3 | — | 6.0 | V | — |
| VSW_ABS | Switch node, absolute | -0.3 | — | 6.5 | V | — |
| TSTG | Storage temperature | -55 | — | 150 | °C | — |

### 2.2 Recommended operating conditions

**Table 4. Recommended operating conditions**

| Symbol | Description | Min | Typ | Max | Unit | Condition |
| --- | --- | --- | --- | --- | --- | --- |
| VIN | Input supply voltage | 2.7 | 3.6 | 5.5 | V | — |
| VOUT_BUCK | Buck output voltage | 0.6 | — | 3.3 | V | Programmable |
| TA | Operating ambient temperature | -40 | 25 | 105 | °C | Industrial grade |

### 2.3 Electrical characteristics

**Table 5. Electrical characteristics**

| Symbol | Description | Min | Typ | Max | Unit | Condition |
| --- | --- | --- | --- | --- | --- | --- |
| IQ | Quiescent current | — | 28 | 45 | µA | All converters enabled, no load |
| EFF | Peak efficiency | — | 94 | — | % | VIN = 3.6 V, IOUT = 1 A |
| VREF | Reference accuracy | -1.0 | — | 1.0 | % | -40 to 105 °C |

### 2.4 Power sequencing

**Table 6. Power-up and reset timing**

| Symbol | Description | Min | Typ | Max | Unit | Condition |
| --- | --- | --- | --- | --- | --- | --- |
| tSS | Soft-start ramp time | 0.5 | 1.0 | 2.0 | ms | — |
| tSEQ | Rail-to-rail sequencing delay | 0 | 0.5 | — | ms | — |
| tRST | Reset low pulse width | 10 | — | — | µs | — |

### 2.5 Thermal characteristics

**Table 7. Thermal characteristics**

| Symbol | Description | Min | Typ | Max | Unit | Condition |
| --- | --- | --- | --- | --- | --- | --- |
| RthJA | Junction-to-ambient thermal resistance | — | 32.5 | — | °C/W | QFN, 4-layer board |
| RthJC | Junction-to-case thermal resistance | — | 3.8 | — | °C/W | — |
| TJMAX | Maximum junction temperature | — | — | 125 | °C | — |

## 3 Pin description

**Table 8. Pin assignments**

| Pin | Name | Function |
| --- | --- | --- |
| 1 | VIN | Input supply |
| 2 to 4 | SW1, SW2, SW3 | Buck switch nodes |
| 5 | LDO_OUT | LDO output |
| 6 | SCL | I2C clock |
| 7 | SDA | I2C data |
| 8 | GND | Ground |

## 4 Package information

The PM1200 ships in a 5 x 5 mm QFN package with 0.5 mm lead pitch.

*Figure 1. 5 x 5 mm QFN package outline* 

## 5 Revision history

**Table 9. Revision history**

| Document ID | Release date | Description |
| --- | --- | --- |
| PM1200DS v.1 | 1 May 2026 | Initial public release |

Contents: 1 Introduction....2 1.1 Ordering information....2 2 Electrical characteristics....3 2.1 Absolute maximum ratings....3 2.2 Recommended operating conditions....3 2.3 Electrical characteristics....4 2.4 Power sequencing....5 2.5 Thermal characteristics....5 3 Pin description....6 4 Package information....6 5 Revision history....7
