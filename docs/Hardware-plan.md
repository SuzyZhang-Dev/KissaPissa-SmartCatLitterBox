# KissaPissa Hardware and Wiring Plan

## 1. Summary

- **Computer:** Raspberry Pi Zero W 2
- **Sensors:** ammonia/gas sensor (through an external ADC), load cells from a salvaged scale (through an HX711), PIR motion sensor, (NoIR) camera with infrared lighting.
- **User interface on the device:** one WS2812B RGB LED and one push button.
- **Construction:** a stripboard carrying the ADC, resistors, transistor and the connection points for every sensor. The Pi plugs onto two 1×16 female headers on the board. Cables run from the board to each sensor.
- **Power:** one 5 V micro-USB power supply for everything (NF1.18).

## 2. System overview

```
                         ┌──────── Stripboard (Pi plugged on face-down) ───────┐
  Gas sensor  ── A0 ──▶  │ divider ──▶ MCP3002 ADC ── SPI ──┐                  │
  (SEN0440)   ── 5V/GND  │                                  │                  │
                         │                                  ▼                  │
  Load cells ──▶ HX711 ──┼── DOUT/SCK ─────────────▶  ┌──────────────┐         │
                         │                            │ Raspberry Pi │         │
  PIR sensor ────────────┼── signal ────────────────▶ │  Zero (2) W  │         │
                         │                            │              │         │
  Push button ───────────┼── GPIO4 ───────────────▶   │  GPIO header │         │
                         │                            └──────────────┘         │
  WS2812B LED ◀──────────┼── 330 Ω ◀── GPIO18 ──────────────┘ │                │
  IR LEDs ◀── BC337 ◀────┼── 1 kΩ ◀── GPIO22 ─────────────────┘                │
                         └─────────────────────────────────────────────────────┘
  NoIR camera ◀── ribbon cable (SC1892) ──▶ Pi camera connector
  5 V power supply ──▶ Pi micro-USB power input ──▶ 5 V / 3.3 V on the stripboard
```

## 3. Hardware

- DFRobot SEN0440 MEMS gas sensor (MiCS-5524)
- Seeed Grove HX711 load cell amplifier
- Seeed Grove mini PIR motion sensor
- Raspberry Pi Camera v2 
- Microchip MCP3002-I/P, 2-channel 10-bit SPI ADC
- 8mm WS2812B RGB LED
- Some IR LED
- Some button

| Part | Qty | 100% Necessary? |
|---|---|---|
| Resistor 10 kΩ (gas sensor divider, top) | 1 | Yes | 
| Resistor 15 kΩ (gas sensor divider, bottom) | 1 | Yes | 
| Resistor 330 Ω (WS2812B data line) | 1 | No | 
| Resistor 47 Ω (IR LED current) | 1 | Yes | 
| Resistor 1 kΩ (BC337 base) | 1 | Yes | 
| Capacitor 100 nF, ceramic or film (MCP3002 supply and CH0 input) | 2 | Yes | 
| Capacitor 100 µF electrolytic, 10 V or more (5 V rail) | 1 | Yes | 
| Diode 1N4148 (WS2812B supply) | 1 | No | 
| Transistor BC337 (IR LED switch) | 1 | Yes | 
| Solid-core wire: CAT5e cable, 8 conductors | - | - |
| Solder, heat-shrink, zip ties, spiral wrap | — | — | 
| M2.5 screws for the Pi, M2 screws for the camera (or printed pegs) | ~8 | — | 

## 4. Power

Some USB power supply with a good cable (important!).

## 5. GPIO pin map

Physical pin numbers on the 40-pin header. Pin 1 is the pin next to the square solder pad.

The board uses two 1×16 female headers, so only **pins 1–32** connect. On the stripboard, each pin pair (1+2, 3+4, …) shares one copper strip, so **at most one pin of each pair is used**; the header legs of all other pins are clipped. See [Stripboard-build.md, section 5](Stripboard-build.md#5-header-pins-to-keep-and-clip).

| Pin | Name | Connects to |
|---|---|---|
| 2 | 5 V | Gas sensor, WS2812B (through diode?), IR LEDs |
| 6 | GND | Stripboard ground |
| 7 | GPIO4 | Push button |
| 9 | GND | Stripboard ground |
| 12 | GPIO18 (PWM0) | WS2812B data, through 330 Ω |
| 13 | GPIO27 | PIR output |
| 15 | GPIO22 | 1 kΩ → BC337 base (IR LEDs) |
| 17 | 3.3 V | MCP3002, HX711, PIR |
| 19 | GPIO10 (SPI0 MOSI) | MCP3002 pin 5 (DIN) |
| 21 | GPIO9 (SPI0 MISO) | MCP3002 pin 6 (DOUT) |
| 23 | GPIO11 (SPI0 SCLK) | MCP3002 pin 7 (CLK) |
| 26 | GPIO7 (SPI0 CE1) | MCP3002 pin 1 (CS) |
| 29 | GPIO5 | HX711 DOUT |
| 31 | GPIO6 | HX711 SCK |

**Not connected:**

| Pins | Name | Notes |
|---|---|---|
| 8, 10 | GPIO14 / GPIO15 (UART) | Clipped. No serial console while the board is mounted; debug over SSH, or take the board off |
| 27, 28 | GPIO0 / GPIO1 (ID EEPROM) | Clipped. Reserved for HAT identification |
| 3, 4 | GPIO2 (I2C) / 5 V | Clipped. Spare |
| 33–40 | — | Outside the 1×16 headers |
| All other pins | | Clipped |

**Boot behaviour:** GPIO22 (IR LEDs) is pulled low at boot, so the IR LEDs stay off while the Pi starts. GPIO4 (button) is pulled high at boot, which suits a button to ground.

## 6. Wiring per device

All connections below are made on the stripboard; [Stripboard-build.md](Stripboard-build.md) lists the exact holes.

### 6.1 MCP3002 ADC (on the stripboard)

Pin 1 is next to the notch on the chip. On the stripboard the chip sits with its notch pointing down (toward strip I).

| MCP3002 pin | Connects to |
|---|---|
| 1 CS/SHDN | Pi pin 26 (GPIO7, CE1) |
| 2 CH0 | Midpoint of the gas sensor divider (6.2) |
| 3 CH1 | GND (unused input) |
| 4 VSS | GND |
| 5 DIN | Pi pin 19 (GPIO10) |
| 6 DOUT | Pi pin 21 (GPIO9) |
| 7 CLK | Pi pin 23 (GPIO11) |
| 8 VDD/VREF | 3.3 V |

A 100 nF capacitor connects pin 8 to GND, as close to the chip as possible. On this chip the supply voltage is also the measurement reference, so the capacitor directly affects reading quality.

Never power the MCP3002 from 5 V: its DOUT pin would then send 5 V into the Pi.

### 6.2 Gas sensor (DFRobot SEN0440)

The sensor's pins are 5V, GND, A0 (analog output) and EN (enable, active low).

```
SEN0440 VCC ── 5 V
SEN0440 GND ── GND
SEN0440 EN  ── GND (at the sensor; low = sensor on)
SEN0440 A0  ── 10 kΩ ──┬── MCP3002 CH0 (pin 2)
                       ├── 15 kΩ ── GND
                       └── 100 nF ── GND
```

- The divider scales 0–5 V to 0–3.0 V, inside the MCP3002's 0–3.3 V range.
- The divider and the 100 nF capacitor sit on the stripboard next to the MCP3002, so the cable to the sensor needs only 3 wires.
- The sensor needs about 3 minutes to warm up after power-on.
- The MiCS-5524 reacts to several gases (CO, alcohol, H₂, NH₃ and others), not only ammonia. Treat the reading as a general odour level and calibrate the threshold (F1.3) against real use.

### 6.3 HX711 (Seeed Grove) and load cells

| HX711 board | Connects to |
|---|---|
| VCC (Grove red) | **3.3 V** |
| GND (Grove black) | GND |
| DOUT | Pi pin 29 (GPIO5) |
| SCK | Pi pin 31 (GPIO6) |
| E+, E−, A+, A− | Load cells (below) |

The two signal wires of the Grove cable are yellow and white; check the board's silkscreen for which is DOUT and which is SCK.

Mount the HX711 close to the load cells, so the millivolt-level cell wires stay short. The cable from the HX711 to the stripboard carries digital signals and can be longer.

**Load cells from the salvaged scale:**

*Bathroom scale (four cells with 3 wires each):*

1. Wire colours vary between scales, so identify them with a multimeter. On each cell, the pair with the highest resistance between them (about 2 kΩ) are the outer wires. The third wire is the centre tap; it measures about half that (about 1 kΩ) to each outer wire.
2. Connect the four cells in a ring, outer wire to outer wire: cell 1 → cell 2 → cell 3 → cell 4 → cell 1.
3. The four centre taps are now the four corners of the measuring bridge. The centre taps of cells 1 and 3 go to E+ and E−; those of cells 2 and 4 go to A+ and A−.
4. If the reading decreases when weight is added, swap A+ and A−.

Keep the scale's own frame and feet if possible and place the litter box on top; only its electronics are replaced.

### 6.4 PIR motion sensor (Seeed Grove mini PIR)

| PIR | Connects to |
|---|---|
| VCC (Grove red) | 3.3 V |
| GND (Grove black) | GND |
| SIG (Grove yellow) | Pi pin 13 (GPIO27) |
| Grove white | Not connected |

### 6.5 Push button

Connect the button between GPIO4 (Pi pin 7) and GND. Enable the internal pull-up in software; a pressed button reads 0. Debounce in software.

The physical button is optional: F1.4 allows the box to be marked cleaned either on the device or in the user interface.

### 6.6 WS2812B status LED

```
Pi pin 12 (GPIO18) ── WS2812B DIN
5 V ───────────────── WS2812B VDD        
GND ───────────────── WS2812B GND
XX ────────────────── WS2812B DOUT (flat side)
```

- Mount the LED outside the litter box so no light shines into it (NF1.13).

### 6.7 IR LEDs (camera lighting)

```
5 V ── LED1 (+ → −) ── LED2 (+ → −) ── 47 Ω ── BC337 collector
                                               BC337 emitter ── GND
Pi pin 15 (GPIO22) ── 1 kΩ ── BC337 base
```

- Current is about 45 mA; the TSAL6200 is rated for 100 mA continuous.
- On an LED, the longer leg is + (anode).
- BC337 pinout: with the flat side facing you and the legs pointing down, the pins are collector, base, emitter from left to right.
- The transistor and both resistors sit on the stripboard; the cable to the LEDs needs 2 wires (5 V and the LED − side).
- GPIO22 is pulled low at boot, so the LEDs stay off while the Pi starts. No extra resistor is needed.
- 940 nm is practically invisible to people and cats (NF1.13). Turn the LEDs on only while taking photos.

### 6.8 (NoIR) camera

Connect the Camera v2 to the Pi with the SC1892 cable: the 22-pin end goes into the Pi Zero's camera connector, the 15-pin end into the camera. Point the camera at the litter area only (NF1.10).

We have a Pi Camera V2. This might be an issue. The filter is not easily removable from this model. 

### 6.9 5 V rail capacitor

Place a 100 µF electrolytic capacitor between 5 V and GND on the stripboard. It absorbs the current spikes when the IR LEDs and WS2812B switch, which keeps the gas sensor's analog reading clean. Mind the polarity: the stripe marks the negative leg.

## 7. Stripboard

The full hole-by-hole layout, header pins to keep and clip, track cuts, wire links, component positions, wire tables, build order and checks are in **[Stripboard-build.md](Stripboard-build.md)**. In short:

- **Size:** 22 holes × 20 strips (about 56 × 51 mm), 11 track cuts, 10 wire links.
- **Connection to the Pi:** two 1×16 female headers at the left edge, soldered normally with their sockets facing up. The Pi plugs in face-down.
- **Analog section** (upper middle): MCP3002, its decoupling capacitor, the gas sensor divider and the CH0 filter capacitor.
- **Switching section** (bottom): BC337 with its resistors, the 1N4148 diode and the 100 µF capacitor.
- **Off-board wires:** soldered straight into the board; secure each cable with a zip tie or hot glue so it can't pull loose.

## 8. Cables leaving the stripboard

| Destination | Wires | Signals |
|---|---|---|
| Gas sensor | 3 | 5 V, GND, A0 |
| PIR | 3 (cut Grove cable) | 3.3 V, GND, signal |
| HX711 | 4 (cut Grove cable) | 3.3 V, GND, DOUT, SCK |
| WS2812B | 3 | 5 V after the diode, GND, data |
| Push button | 2 | GPIO4, GND |
| IR LEDs | 2 | 5 V, LED − side |
| Camera | ribbon | Directly to the Pi's camera connector |

That makes 17 wires. Runs going to the same area can share one CAT5e cable (8 conductors), so about three cables are enough. Solid-core CAT5e is fine because nothing moves once installed.

## 9. Mechanical placement

| Part | Placement | Requirement |
|---|---|---|
| Pi + stripboard, HX711 | 3D-printed electronics enclosure outside the litter box, on the back or side. Support the Pi's far side with a printed post or an M2.5 standoff at one of its mounting holes | NF1.15 |
| Load cells | Under the litter box, in the salvaged scale's frame | F3.0 |
| Gas sensor | Near the litter area, above litter level, behind a vented opening or mesh. Not sealed: it needs air flow | F1.0, NF1.15 |
| PIR | Aimed at the box entrance or the inside of the box | F1.1 |
| Camera + IR LEDs | Top or side of the hood, aimed only at the litter area; IR LEDs next to the camera, facing the same way | F2.1, NF1.10, NF1.13 |
| WS2812B + button | On the outside of the electronics enclosure, visible to the user; LED not shining into the box | F1.4, F1.5, NF1.13 |
| Cables | In spiral wrap or printed channels, out of the cats' reach | NF1.16 |

Leave access to the Pi's SD card slot and power connector in the enclosure design.

## 10. Linux interfaces and boot configuration

| Device | Linux interface | Notes |
|---|---|---|
| MCP3002 | `/dev/spidev0.1` (SPI0, chip select CE1) | SPI must be enabled |
| HX711 | Kernel `hx711` driver, read from `/sys/bus/iio/devices/iio:device0/in_voltage0_raw` | Needs `CONFIG_HX711` and a small device-tree overlay (DOUT GPIO5, SCK GPIO6). The kernel driver avoids the timing problems of reading the HX711 from Python on a single-core Pi. Python code must then not use GPIO5 or GPIO6 |
| PIR, button, IR LEDs | libgpiod (GPIO27, GPIO4, GPIO22) | |
| WS2812B | `rpi_ws281x` on GPIO18 (PWM) | Needs root |
| Camera | libcamera / `rpicam-still` | Only one program can use the camera at a time |
| Wi-Fi signal strength | `/proc/net/wireless` | F4.2 |

Boot configuration (`config.txt`, or `ENABLE_SPI_BUS` / `RPI_EXTRA_CONFIG` in meta-raspberrypi):

```
dtparam=spi=on
dtoverlay=imx219
dtparam=audio=off
```

`dtparam=audio=off` keeps the audio driver away from the PWM hardware that drives the WS2812B on GPIO18. Check the camera setting against meta-raspberrypi's documentation for the Yocto branch in use. The UART pins are not connected on the board, so a serial console is only available with the board removed.