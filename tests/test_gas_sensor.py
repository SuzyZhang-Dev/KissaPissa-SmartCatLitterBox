#!/usr/bin/env python3
"""Read the SEN0440 gas sensor through MCP3002 CH0 on a Raspberry Pi."""

from contextlib import closing
from datetime import datetime
from time import sleep


ADC_REFERENCE_VOLTS = 3.3
ADC_LEVELS = 1024
DIVIDER_RATIO = 150 / (100 + 150)  # 100 kΩ from A0 to CH0, 150 kΩ to ground.


def main():
    try:
        from spidev import SpiDev
    except ModuleNotFoundError as error:
        if error.name != "spidev":
            raise
        raise SystemExit(
            "Install SPI support with sudo apt install python3-spidev."
        ) from error

    try:
        with closing(SpiDev()) as spi:
            spi.open(0, 1)  # SPI0, CE1, /dev/spidev0.1.
            spi.mode = 0
            spi.max_speed_hz = 500_000

            print("Reading MCP3002 CH0 over /dev/spidev0.1. Press Ctrl+C to stop.")
            print("Allow about 3 minutes after sensor power-up for readings to settle.")
            while True:
                # MCP3002 datasheet, Figure 6-1: start, single-ended, CH0, MSB first.
                # https://ww1.microchip.com/downloads/en/devicedoc/21294e.pdf#page=17
                high_byte, low_byte = spi.xfer2([0x68, 0x00])
                raw = ((high_byte & 0x03) << 8) | low_byte
                adc_volts = raw * ADC_REFERENCE_VOLTS / ADC_LEVELS
                sensor_volts = adc_volts / DIVIDER_RATIO
                print(
                    f"[{datetime.now():%H:%M:%S}] raw={raw:4d}  "
                    f"CH0={adc_volts:.3f} V  SEN0440 A0={sensor_volts:.3f} V (estimated)",
                    flush=True,
                )
                sleep(1)
    except KeyboardInterrupt:
        print("\nGas sensor test stopped.")
    except FileNotFoundError as error:
        raise SystemExit(
            "/dev/spidev0.1 is missing. Enable SPI in raspi-config and reboot."
        ) from error
    except PermissionError as error:
        raise SystemExit("Permission denied accessing /dev/spidev0.1.") from error
    except OSError as error:
        raise SystemExit(f"SPI error on /dev/spidev0.1: {error}") from error


if __name__ == "__main__":
    main()
