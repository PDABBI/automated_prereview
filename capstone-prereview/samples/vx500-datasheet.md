# VX500DS: VX-500 Edge Vision Processor Data Sheet

**Revision:** 3 | **Release date:** 1 March 2026 | **Classification:** PUBLIC

> SYNTHETIC SAMPLE DATA. VX-500 is a fictional product created for a training project.
> All names, part numbers, and values are invented.


<!-- Source PDF page 1 -->

VX500DS VX-500 Edge Vision Processor Data Sheet Rev. 3 — 1 March 2026 Product data sheet


<!-- Source PDF page 2 -->

VX-500 Edge Vision Processor Data Sheet

## 1 Introduction

The VX-500 is an edge vision processor with four application cores, a neural processing
unit (NPU), and an image signal processor for up to two cameras.

**Table 1. Feature summary**

| Subsystem | Features |
| --- | --- |
| Application cores | 4 cores, up to 1.6 GHz |
| Neural processing unit | Up to 4 TOPS (INT8) |
| Camera interface | 2x 4-lane camera input |
| Memory | 1x 32-bit LPDDR4X interface, up to 3733 MT/s |
| Connectivity | 1x PCIe Gen 3 x1, 4x UART, 4x SPI, 6x I2C |
| Package | 14 x 14 mm FCBGA, 0.65 mm pitch |

### 1.1 Ordering information

**Table 2. Orderable part numbers**

| Part number | Temperature grade | Package | Silicon revision |
| --- | --- | --- | --- |
| VX500-CQ-A0 | Commercial: 0 °C Ta to 90 °C Tj | 14 x 14 mm FCBGA | A0 |
| VX500-CQ-B0 | Commercial: 0 °C Ta to 90 °C Tj | 14 x 14 mm FCBGA | B0 |
| VX500-IQ-B0 | Industrial: -40 °C Ta to 105 °C Tj | 14 x 14 mm FCBGA | B0 |

1. A0 parts are engineering samples for evaluation only.

2. Contact your sales representative for availability.


<!-- Source PDF page 3 -->

VX-500 Edge Vision Processor Data Sheet

## 2 Electrical characteristics

### 2.1 Operating ranges

**Table 3. Operating ranges**

| Symbol | Description | Min | Typ | Max | Unit | Condition |
| --- | --- | --- | --- | --- | --- | --- |
| VDD_CORE | Core logic supply | 0.72 | 0.8 | 0.88 | V | — |
| VDD_NPU | NPU supply | 0.72 | 0.8 | 0.88 | V | — |
| VDDIO_1, VDDIO_2, VDDIO_AUX | I/O supply, 1.8 V mode | 1.71 | 1.8 | 1.89 | V | — |
| VDDIO_1, VDDIO_2, VDDIO_AUX | I/O supply, 3.3 V mode | 3.135 | 3.3 | 3.465 | V | — |
| VDD_PLL | PLL supply | 1.71 | 1.8 | 1.89 | V | — |

### 2.2 Clock sources

#### 2.2.1 32 MHz crystal specification

**Table 4. 32 MHz crystal specification**

| Symbol | Description | Min | Typ | Max | Unit | Condition |
| --- | --- | --- | --- | --- | --- | --- |
| fXTAL | Frequency | — | 32 | — | MHz | — |
| CL | Load capacitance | — | 10 | — | pF | — |
| ESR | Equivalent series resistance | — | — | 80 | Ω | — |
| DL | Drive level | — | — | 150 | µW | — |

#### 2.2.2 Internal RC oscillator

**Table 5. Internal RC oscillator**

| Symbol | Description | Min | Typ | Max | Unit | Condition |
| --- | --- | --- | --- | --- | --- | --- |
| FIRC | Frequency | — | 48 | — | MHz | Trimmed |
| ACC | Frequency accuracy | — | ± 1.0 | ± 3.0 | % | VDD_CORE ≥ 0.72 V, TJ = 25 °C |


<!-- Source PDF page 4 -->

VX-500 Edge Vision Processor Data Sheet

### 2.3 Maximum supply currents

**Table 6. Maximum supply currents**

| Symbol | Description | Min | Typ | Max | Unit | Condition |
| --- | --- | --- | --- | --- | --- | --- |
| VDD_CORE | Core logic supply | — | — | 2800 | mA | — |
| VDD_NPU | NPU supply | — | — | 1500 | mA | — |
| VDDIO_1 | I/O bank 1 supply | — | — | 60 | mA | — |

**Table continues on the next page...**


<!-- Source PDF page 5 -->

VX-500 Edge Vision Processor Data Sheet

**Table 6. Maximum supply currents...continued**

| Symbol | Description | Min | Typ | Max | Unit | Condition |
| --- | --- | --- | --- | --- | --- | --- |
| VDDIO_2 | I/O bank 2 supply | — | — | 60 | mA | — |
| VDD_PLL | PLL supply | — | — | 25 | mA | — |

### 2.4 Power sequencing

**Table 7. Power-up and power-down timing**

| Symbol | Description | Min | Typ | Max | Unit | Condition |
| --- | --- | --- | --- | --- | --- | --- |
| tRAMP | Supply ramp time | 0.1 | — | 10 | ms | — |
| tSEQ | Delay from VDD_CORE to VDDIO supplies | 0 | 0.5 | — | ms | — |
| tPD | Power-down delay for all rails to discharge to 0 V | — | 100 | — | ms | — |

VDD_CORE

VDD_PLL

VDDIO_1, VDDIO_2

*Figure 3. Power-up sequence* [Graphic: see source PDF]


<!-- Source PDF page 6 -->

VX-500 Edge Vision Processor Data Sheet

### 2.5 Reset timing

**Table 8. Reset timing**

| Symbol | Description | Min | Typ | Max | Unit | Condition |
| --- | --- | --- | --- | --- | --- | --- |
| tRST | RESET_N pulse width | 10 | — | — | µs | — |
| tBOOT | Reset release to first instruction fetch | — | 150 | — | µs | — |

### 2.6 GPIO AC parameters

**Table 9. GPIO AC parameters**

| Symbol | Description | Min | Typ | Max | Unit | Condition |
| --- | --- | --- | --- | --- | --- | --- |
| tR | Rise time | 1.2 | — | 3.5 | ns | VDDIO = 3.3 V, drive strength X2 |
| tF | Fall time | 1.1 | — | 3.2 | ns | VDDIO = 3.3 V, drive strength X2 |

### 2.7 ADC

**Table 10. ADC characteristics**

| Symbol | Description | Min | Typ | Max | Unit | Condition |
| --- | --- | --- | --- | --- | --- | --- |
| INL | Integral nonlinearity | — | ± 1.5 | ± 3.0 | LSB | fs = 1 MSPS |
| DNL | Differential nonlinearity | — | ± 0.5 | ± 1.0 | LSB | fs = 1 MSPS |


<!-- Source PDF page 7 -->

VX-500 Edge Vision Processor Data Sheet

### 2.8 UART

**Table 11. UART characteristics**

| Symbol | Description | Min | Typ | Max | Unit | Condition |
| --- | --- | --- | --- | --- | --- | --- |
| fBAUD | Maximum baud rate | — | — | 3 | Mbps | — |

### 2.9 PCIe transmitter

| Symbol | Description | Min | Typ | Max | Unit | Condition |
| --- | --- | --- | --- | --- | --- | --- |
| VTX-DIFF | Differential output swing | 800 | — | 1200 | mV | — |

*Figure 4. PCIe transmitter eye diagram* [Graphic: see source PDF]

## 3 Package information

*Figure 5. 14 x 14 mm FCBGA package outline* [Graphic: see source PDF]


<!-- Source PDF page 8 -->

VX-500 Edge Vision Processor Data Sheet

## 4 Revision history

**Table 12. Revision history**

| Document ID | Release date | Description |
| --- | --- | --- |
| VX500DS v.3 | 1 March 2026 | • Updated ADC DNL value • Added UART section |
| VX500DS v.2 | 1 November 2025 | Initial public release |

Contents: 1 Introduction....2 1.1 Ordering information....2 2 Electrical characteristics....3 2.3 Maximum supply currents....4 2.4 Power sequencing....5 2.5 Reset timing....6 2.8 UART....7 3 Package information....7 4 Revision history....8

Date of release: 1 March 2026
