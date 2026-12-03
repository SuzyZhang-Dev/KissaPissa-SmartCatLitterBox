# KissaPissa Stripboard Build

All of the device's own circuitry (ADC, resistors, transistor, capacitors and the connection points for every sensor) sits on one piece of stripboard. The Raspberry Pi plugs **face-down** onto two 1×16 female headers on the board; no jumper wires are needed. See [Hardware-plan.md](Hardware-plan.md) for the parts, power and pin map behind this layout.

- **Board size:** 22 holes × 20 strips, about 56 × 51 mm
- **Work:** 11 track cuts, 10 wire links, 12 components, 14 header pins soldered, 17 off-board wires

## 1. Layout

![Stripboard layout](stripboard-layout.svg)

## 2. How the Pi sits on the board

- The two female headers stand on the **component side** with their sockets facing **up**, in hole columns 1 and 2, strips A–P. They are soldered like any normal part.
- The Pi is turned **face-down** (components toward the board) and plugged onto them. Its body hangs off the **left** edge of the board, so nothing on the board is under the Pi.
- The Pi's **pin-1 square solder pad** (visible on its underside, which now faces up) sits over hole **P:1**. The Pi's edge row (pins 2, 4, 6, …, with 5 V at pin 2) is in column 2.
- The two 1×16 headers cover Pi pins 1–32. **Pins 33–40 stick out past the top edge** (beyond strip A) with no socket. Trim the board right above strip A, or keep that area empty.
- Support the Pi's far side in the enclosure, for example with a printed post at one of its M2.5 mounting holes, so the header isn't the only thing holding it.

**Dry-fit before soldering anything:** plug both headers onto the Pi, set the Pi face-down on the board with the header pins through holes A–P in columns 1–2, and check that the pin-1 square pad is over P:1 and the Pi hangs off the left edge.

## 3. Reading the layout

- **Strips** are lettered **A–T** from top to bottom; **holes** are numbered **1–22** from left to right.
- Hole names are written **strip:hole**: "G:14" means strip G, hole 14. Part names (C1, R1, D1, …) have no colon, so they can't be confused with holes.
- The drawing shows the **component side**, with the copper strips seen through the board.
- **The copper side is mirrored.** When you turn the board over to cut tracks or solder, hole 1 is on the right. Before starting, mark hole A:1 on both sides.

## 4. Materials

| Item | Qty | Notes |
|---|---|---|
| Stripboard | 1 | At least 22 holes × 20 strips |
| 1×16 female pin header, 2.54 mm | 2 | Only 14 of the 32 positions are soldered; the rest are clipped (section 5) |
| Insulated solid wire (one CAT5e conductor) | ~40 cm | 8 insulated links |
| Bare wire (resistor leg offcuts) | 2 | 2 short links |
| Components | — | See section 8 |

Tools: soldering iron, side cutters, track cutter or a 3–4 mm drill bit (turned by hand), multimeter, magnifier.

## 5. Header pins to keep and clip

Each strip carries one Pi pin. On every strip, exactly one of the two header positions is used (or neither), so **no cuts are needed between the header rows**. Before soldering, **clip the legs of every unused position flush with the plastic**, so they can't touch the copper. The clipped sockets still grip the Pi's pins; they just aren't connected.

| Strip | Left header (col 1, odd pins) | Right header (col 2, even pins) | Signal |
|---|---|---|---|
| A | **keep** pin 31 | clip pin 32 | GPIO6 (HX711 SCK) |
| B | **keep** pin 29 | clip pin 30 | GPIO5 (HX711 DOUT) |
| C | clip pin 27 | clip pin 28 | — |
| D | clip pin 25 | **keep** pin 26 | GPIO7, SPI CE1 |
| E | **keep** pin 23 | clip pin 24 | GPIO11, SPI SCLK |
| F | **keep** pin 21 | clip pin 22 | GPIO9, SPI MISO |
| G | **keep** pin 19 | clip pin 20 | GPIO10, SPI MOSI |
| H | **keep** pin 17 | clip pin 18 | 3.3 V |
| I | **keep** pin 15 | clip pin 16 | GPIO22 (IR LEDs) |
| J | **keep** pin 13 | clip pin 14 | GPIO27 (PIR) |
| K | clip pin 11 | **keep** pin 12 | GPIO18 (WS2812B) |
| L | **keep** pin 9 | clip pin 10 | GND |
| M | **keep** pin 7 | clip pin 8 | GPIO4 (button) |
| N | clip pin 5 | **keep** pin 6 | GND |
| O | clip pin 3 | clip pin 4 | — |
| P | clip pin 1 | **keep** pin 2 | 5 V |

Per header, counting positions from the **bottom** (strip P = position 1):

- **Left header:** keep positions 4, 5, 7, 8, 9, 10, 11, 12, 15, 16; clip 1, 2, 3, 6, 13, 14.
- **Right header:** keep positions 1, 3, 6, 13; clip all others.

Mark the kept positions with a marker before clipping.

## 6. Track cuts (11)

Each cut removes the copper around one hole, splitting the strip in two. Make all cuts **before** soldering anything.

| Cut at | Left part | Right part | Notes |
|---|---|---|---|
| E:4 | SCLK from the Pi (E:1–3) | ADC pin 5, DIN (E:5–6) | The links swap SCLK and MOSI here |
| E:7 | ADC pin 5 (E:5–6) | ADC pin 4, GND (E:8–22) | Under the ADC socket |
| F:7 | MISO (F:1–6) | ADC pin 3, GND (F:8–22) | Under the ADC socket |
| G:4 | MOSI from the Pi (G:1–3) | ADC pin 7, CLK (G:5–6) | The links swap SCLK and MOSI here |
| G:7 | ADC pin 7 (G:5–6) | ADC pin 2, CH0 (G:8–15) | Under the ADC socket |
| G:16 | CH0 (G:8–15) | Gas sensor A0 (G:17–22) | R1 bridges this cut |
| H:7 | 3.3 V (H:1–6) | ADC pin 1, CS (H:8–22) | Under the ADC socket |
| I:4 | GPIO22 (I:1–3) | GND (I:5–22) | |
| K:7 | GPIO18 (K:1–6) | WS2812B data (K:8–22) | R3 bridges this cut |
| S:6 | GPIO22 (S:1–5) | BC337 base (S:7–22) | R4 bridges this cut |
| T:14 | BC337 collector (T:1–13) | IR LEDs − (T:15–22) | R5 bridges this cut |

After cutting, hold the board up to a light: each cut must show clean board with no copper threads. Check with the multimeter's continuity mode that the two sides of each cut do **not** beep.

## 7. Wire links (10)

| Link | Wire | Purpose |
|---|---|---|
| E:3–G:5 | Insulated | SCLK from the Pi to ADC pin 7 (CLK). Crosses the next link |
| G:3–E:5 | Insulated | MOSI from the Pi to ADC pin 5 (DIN) |
| D:10–H:10 | Insulated | CE1 from the Pi to ADC pin 1 (CS) |
| E:15–F:15 | Bare | Joins ADC pins 4 and 3 (both GND) |
| F:13–I:13 | Insulated | ADC ground to the GND strip I |
| I:17–L:17 | Insulated | GND strip I to the main ground (L) |
| L:19–N:19 | Insulated | Joins the two Pi ground pins (strips L and N) |
| N:21–O:21 | Bare | Ground to strip O |
| O:22–R:22 | Insulated | Ground to strip R (transistor emitter) |
| I:3–S:3 | Insulated | GPIO22 down to the IR LED driver |

The links lie on the component side. E:3–G:5 and G:3–E:5 cross each other diagonally; that's fine because both are insulated.

## 8. Components

| Ref | Part | Holes | Mounting |
|---|---|---|---|
| U1 | MCP3002 in a DIP-8 socket | Pins 5–8: E:6, F:6, G:6, H:6. Pins 4–1: E:9, F:9, G:9, H:9 | **Notch toward strip I** (downward): pin 1 is at H:9. Fit the socket only after cuts E:7–H:7 |
| R1 | 10 kΩ | G:14 – G:18 | Flat along strip G, lying over the cut at G:16 |
| R2 | 15 kΩ | G:11 – F:11 | Standing (one leg bent back over the body) |
| R3 | 330 Ω | K:5 – K:9 | Flat along strip K, over the cut at K:7 |
| R4 | 1 kΩ | S:4 – S:8 | Flat along strip S, over the cut at S:6 |
| R5 | 47 Ω | T:12 – T:16 | Flat along strip T, over the cut at T:14 |
| C1 | 100 nF | H:5 – I:5 | ADC supply decoupling |
| C2 | 100 nF | G:12 – F:12 | ADC input (CH0) filter |
| C3 | 100 nF | Q:14 – O:14 | **Only if the WS2812B is a bare chip.** Legs spread over strip P |
| C4 | 100 µF electrolytic, ≥ 10 V | **+ at P:5**, − at O:5 | The stripe on the body marks the − leg |
| D1 | 1N4148 | **Anode P:7, cathode Q:7** | Standing. The black band (cathode) goes to Q:7 |
| Q1 | BC337 | **E R:10, B S:10, C T:10** | Flat side faces right (toward hole 22). Spread the legs to 2.54 mm |

A resistor lying flat over a cut is how the circuit gets across the cut: its two legs connect the two parts of the strip.

The MCP3002 is turned upside down (notch down) compared with what you might expect. That puts its MISO and 3.3 V pins directly on the strips coming from the Pi; only SCLK and MOSI need the crossing links.

## 9. Off-board wires (17)

Solder each wire into its hole from the component side.

| Device | Wire | Hole |
|---|---|---|
| Gas sensor | A0 | G:20 |
| | GND | L:11 |
| | 5 V | P:9 |
| | EN | Not to the board: tie to GND at the sensor |
| PIR | VCC | H:3 |
| | GND | L:5 |
| | SIG | J:5 |
| HX711 | VCC | H:4 |
| | GND | L:7 |
| | DOUT | B:5 |
| | SCK | A:5 |
| Push button | Contact 1 | M:5 |
| | Contact 2 | L:9 |
| WS2812B | DIN | K:12 |
| | 5 V | Q:12 |
| | GND | N:12 |
| IR LEDs | + (anode of the first LED) | P:11 |
| | − (cathode of the second LED) | T:18 |

The two IR LEDs are wired in series at the LED end: + → LED1 → LED2 → −.

## 10. What each strip carries

Useful when measuring or debugging.

| Strip | Holes | Carries |
|---|---|---|
| A | 1–22 | GPIO6 (HX711 SCK), Pi pin 31 |
| B | 1–22 | GPIO5 (HX711 DOUT), Pi pin 29 |
| C | 1–22 | Unused |
| D | 1–22 | CE1, Pi pin 26 |
| E | 1–3 / 5–6 / 8–22 | SCLK from Pi / ADC DIN (MOSI) / GND |
| F | 1–6 / 8–22 | MISO / GND |
| G | 1–3 / 5–6 / 8–15 / 17–22 | MOSI from Pi / ADC CLK (SCLK) / ADC CH0 / gas sensor A0 |
| H | 1–6 / 8–22 | 3.3 V / ADC CS (CE1) |
| I | 1–3 / 5–22 | GPIO22 / GND |
| J | 1–22 | GPIO27 (PIR), Pi pin 13 |
| K | 1–6 / 8–22 | GPIO18 / WS2812B data |
| L | 1–22 | GND, Pi pin 9 |
| M | 1–22 | GPIO4 (button), Pi pin 7 |
| N | 1–22 | GND, Pi pin 6 |
| O | 1–22 | GND |
| P | 1–22 | 5 V, Pi pin 2 |
| Q | 1–22 | 5 V for the WS2812B (after diode D1) |
| R | 1–22 | GND |
| S | 1–5 / 7–22 | GPIO22 / BC337 base |
| T | 1–13 / 15–22 | BC337 collector / IR LEDs − |

## 11. Build order

1. **Prepare the board.** Cut a piece at least 22 holes × 20 strips, ending right above strip A. Mark A:1 on both sides.
2. **Dry-fit the Pi** (section 2) to confirm the orientation.
3. **Cut the tracks** (section 6). Remember the copper side is mirrored. Check every cut with light and the multimeter.
4. **Fit the wire links** (section 7).
5. **Resistors and diode:** R1, R3, R4, R5 flat; R2 and D1 standing. Check D1's band is at Q:7.
6. **Ceramic capacitors:** C1, C2, and C3 if needed.
7. **DIP-8 socket**, notch toward strip I. Don't insert the chip yet.
8. **Q1**, flat side toward hole 22.
9. **C4**, + leg at P:5.
10. **Female headers:**
    1. Clip the unused legs (section 5).
    2. Plug both headers onto the Pi, set the Pi face-down on the board with the legs through holes A–P in columns 1–2, and solder one leg at each end of each header from below.
    3. Lift the Pi off and solder the remaining kept legs.
11. **Clean up:** run a hobby knife blade along the gaps between strips near every solder joint. Solder bridges between neighbouring strips are the most common stripboard fault.

## 12. Checks before power-up

With the multimeter in continuity mode, nothing connected, and the chip not inserted:

| Check | Expected |
|---|---|
| L:1, N:2, O:5, R:10, I:5, E:9 and F:9 against each other | **Beep** (all GND) |
| H:1 (3.3 V) against L:1 (GND) | No beep |
| P:2 (5 V) against L:1 (GND) | No beep |
| H:1 (3.3 V) against P:2 (5 V) | No beep |
| Each used header pin against the strips directly above and below it | No beep |
| E:1 (SCLK) to G:6 (ADC pin 7) | Beep |
| G:1 (MOSI) to E:6 (ADC pin 5) | Beep |
| E:1 (SCLK) against G:1 (MOSI) | No beep (the crossing links must not touch) |
| D:2 (CE1) to H:9 (ADC pin 1) | Beep |
| P:7 to Q:7 in diode mode | About 0.6 V one way, nothing the other way |

## 13. First power-up

1. Leave the MCP3002 out and connect no off-board devices.
2. Plug the Pi on face-down and power it.
3. Measure against GND (L:1):
   - socket pin 8 (H:6): 3.3 V
   - P:5: 5 V
   - Q:7: a little below 5 V (it settles at about 4.3 V once the WS2812B draws current)
4. Power off. Insert the MCP3002 with the notch toward strip I.
5. Connect the off-board devices **one at a time**, following the test order in [Hardware-plan.md, section 10](Hardware-plan.md#10-build-and-test-order).
