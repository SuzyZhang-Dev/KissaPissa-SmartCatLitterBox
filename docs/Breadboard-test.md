# KissaPissa Breadboard Test Setup

A breadboard version of the device for testing every part before soldering the stripboard. It uses **the same Pi pins** as [Stripboard-build.md](Stripboard-build.md), so code written against this setup works unchanged on the finished board.

Differences from the stripboard, to keep the test setup simple:

- The **gas sensor** and the **WS2812B** plug straight into the breadboard.
- The WS2812B runs **without its 1N4148 diode and 330 Ω resistor** (and without C3). See section 9 if it misbehaves.

There is no IR lighting circuit: the camera has its own IR LEDs and switches them on automatically in the dark.

## 1. Layout

![Breadboard layout](breadboard-layout.svg)

## 2. Reading the layout

- The layout fits a standard **30-row breadboard** (400 points). A bigger one works the same way.
- **Holes** are named column + row: "e3" is column e, row 3.
- In each row, holes **a–e are connected** to each other, and so are holes **f–j**. The two halves are separate (the gap in the middle).
- The long **rails** run the full length of the board:

| Rail | Carries | Fed from |
|---|---|---|
| Left, red line | **5 V** | Pi pin 2 |
| Left, blue line | GND | Pi pin 6 |
| Right, blue line | GND | Pi pin 9 |
| Right, red line | **3.3 V** | Pi pin 17 |

**The two red rails carry different voltages.** Mark them with tape ("5V" and "3V3"). 5 V on the wrong part can destroy the PIR, HX711, MCP3002 or a Pi GPIO pin.

Some breadboards split their rails in the middle; the red/blue line then has a break. If yours does, bridge the halves with short jumpers.

## 3. Materials

| Item | Qty | Notes |
|---|---|---|
| Breadboard, 30 rows or more | 1 | |
| Female–male jumper wires | 13 | From the Pi's male header pins to the breadboard |
| Male–male jumper wires (short) | 10 | On the breadboard |
| MCP3002, R1, R2, C1, C2, C4 | — | Same parts as the stripboard ([Stripboard-build.md, section 8](Stripboard-build.md#8-components)). D1, R3 and C3 are not used here |
| Gas sensor and WS2812B, each with a straight pin header | — | They stand upright in column d |

**Connecting the other devices:** breadboard holes need solid wire ends.
- **Grove modules (PIR, HX711):** cut a Grove cable and tin the stranded ends with solder, or solder male header pins onto them.
- **Button:** solder two wires to it and tin the ends.

With jumpers instead of the stripboard, the Pi's UART pins (8 and 10) stay free, so a USB–serial adapter works for debugging during testing.

## 4. Connections to the Pi (13 female–male jumpers)

| Pi pin | Signal | Breadboard |
|---|---|---|
| 2 | 5 V | Left red rail, top |
| 6 | GND | Left blue rail, top |
| 17 | 3.3 V | Right red rail, top |
| 9 | GND | Right blue rail, top |
| 26 | GPIO7, SPI CE1 | a3 |
| 23 | GPIO11, SPI SCLK | j4 |
| 21 | GPIO9, SPI MISO | j5 |
| 19 | GPIO10, SPI MOSI | j6 |
| 13 | GPIO27 (PIR) | j9 |
| 29 | GPIO5 (HX711 DOUT) | j11 |
| 31 | GPIO6 (HX711 SCK) | j12 |
| 7 | GPIO4 (button) | j14 |
| 12 | GPIO18 (WS2812B) | a15 |

## 5. Jumpers on the breadboard (10)

| From | To | Purpose |
|---|---|---|
| j2 | Right blue rail (GND) | Makes row 2 (f–j) ground, for C1 |
| j3 | Right red rail (3.3 V) | Powers the MCP3002 (pin 8) |
| a5 | Left blue rail (GND) | MCP3002 pin 3 (CH1, unused) to GND |
| a6 | Left blue rail (GND) | MCP3002 pin 4 (VSS) to GND |
| a9 | Left blue rail (GND) | Gas sensor EN (low = sensor on) |
| a11 | Left blue rail (GND) | Gas sensor GND |
| a12 | Left red rail (5 V) | Gas sensor 5V |
| Left blue rail, row 13 | Right blue rail, row 13 | Joins the two ground rails |
| a16 | Left red rail (5 V) | WS2812B 5V |
| a17 | Left blue rail (GND) | WS2812B GND |

## 6. Components and modules

| Ref | Part | Holes | Notes |
|---|---|---|---|
| U1 | MCP3002 | Straddles the middle gap: pins 1–4 in e3–e6, pins 8–5 in f3–f6 | **Notch toward row 1** |
| R2 | 150 kΩ | c4 – c5 | Brown–green–black–orange–brown. Stand it upright (one leg bent back over the body) |
| C2 | 100 nF | d4 – d5 | |
| C1 | 100 nF | g2 – g3 | |
| C4 | 100 µF electrolytic | Left red rail (+) – left blue rail (−), at row 2 | Stripe (−) to the blue rail |
| R1 | 100 kΩ | b4 – b10 | Brown–black–black–orange–brown. A long span: lay it flat along column b |
| Gas sensor | SEN0440 | EN d9, A0 d10, GND d11, 5V d12 | Standing upright on its header |
| WS2812B | LED module | DIN d15, 5V d16, GND d17, DOUT d18 | Standing upright on its header. DOUT stays unconnected: keep the rest of row 18 empty |

**Resistor colour bands (5-band, 1 %).** A resistor has no polarity, so it can go in either way round.

| Ref | Value | Bands | Read backwards (wrong) |
|---|---|---|---|
| R1 | 100 kΩ | brown, black, black, orange, brown | brown, orange, black, black, brown = 130 Ω |
| R2 | 150 kΩ | brown, green, black, orange, brown | brown, orange, black, green, brown = 13 MΩ |

Both have brown at **both ends**, so they are easy to read backwards. The last band (the brown tolerance band) sits a little further from its neighbour than the other bands do. If you can't tell, measure with a multimeter before fitting: R1 should read about 100 kΩ, R2 about 150 kΩ.

Rows 19–30 stay empty.

**Pin order:** the drawing has the gas sensor's pins as EN, A0, GND, 5V from row 9 down, and the WS2812B's as DIN, 5V, GND, DOUT from row 15 down. If a module is turned the other way, keep it where it is and move the row jumpers (section 5) and the Pi jumper so each pin's row gets the right connection.

The two modules are two rows apart so their boards don't bump into each other. If they still touch, move the WS2812B to column c, in the same rows: the jumpers in column a stay exactly as they are.

## 7. Device wires

| Device | Wire | Breadboard |
|---|---|---|
| PIR | VCC | Right red rail (3.3 V) |
| | GND | Right blue rail |
| | SIG | f9 |
| HX711 | VCC | Right red rail (3.3 V) |
| | GND | Right blue rail |
| | DOUT | f11 |
| | SCK | f12 |
| Push button | Contact 1 | f14 |
| | Contact 2 | Right blue rail |

## 8. Before powering up

1. Wire everything with the Pi **off** and unplugged.
2. Leave the MCP3002 and the modules out for the first power-up.
3. Power the Pi and measure with a multimeter: left red rail = 5 V, right red rail = 3.3 V, and both blue rails = 0 V against each other.
4. Power off, insert the MCP3002 (notch toward row 1), and add the devices **one at a time** in the order of [Hardware-plan.md, section 10](Hardware-plan.md#10-build-and-test-order).

## 9. If the WS2812B misbehaves

Without the diode, the LED runs at 5 V and expects a data signal of at least about 3.5 V, while the Pi sends 3.3 V. Many LEDs work anyway; some flicker, show wrong colours or ignore commands. If yours does:

1. **Put the diode back:** remove the a16 jumper and fit a 1N4148 between the left red rail (anode) and a16 (cathode, black band toward a16). The LED then runs at about 4.3 V and reads 3.3 V data reliably.
2. **Or run the LED from 3.3 V:** connect row 16 to the right red rail instead of the left one. That is below the LED's rated supply voltage and blue will be dimmer, but the data signal then matches.

The 330 Ω resistor protects against signal ringing on longer wires. With the LED right next to the Pi's jumper it isn't needed for testing, but keep it on the stripboard.

## 10. Quick tests (Raspberry Pi OS)

Enable SPI first (`sudo raspi-config` → Interface Options → SPI), then reboot.

**GPIO inputs and outputs** with `pinctrl`:

```sh
pinctrl set 4 ip pu      # button: input with pull-up
pinctrl get 4            # reads lo while pressed
pinctrl get 27           # PIR: hi when it sees motion
```

**MCP3002 / gas sensor** (`pip install spidev`):

```python
import spidev, time

spi = spidev.SpiDev()
spi.open(0, 1)                 # SPI0, chip select CE1 -> /dev/spidev0.1
spi.max_speed_hz = 500_000

def read_ch(ch):
    r = spi.xfer2([0x68 | (ch << 4), 0x00])   # start, single-ended, channel, MSB first
    return ((r[0] & 0x03) << 8) | r[1]         # 10-bit result, 0..1023

while True:
    raw = read_ch(0)
    v_adc = raw / 1023 * 3.3
    v_sensor = v_adc * (100 + 150) / 150       # undo the 100k/150k divider
    print(f"raw={raw:4d}  sensor={v_sensor:.2f} V")
    time.sleep(1)
```

Give the gas sensor about 3 minutes to warm up.

**Camera:** `rpicam-still -o test.jpg`, then again in the dark. The camera's own IR LEDs should switch on by themselves (a phone camera shows them glowing) and the picture should still show the scene, usually in black and white.

The HX711 and WS2812B are tested with their libraries, as described in [Hardware-plan.md, section 10](Hardware-plan.md#10-build-and-test-order).
