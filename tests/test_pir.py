#!/usr/bin/env python3
"""Monitor a Seeed Grove mini PIR motion sensor on a Raspberry Pi Zero 2 W."""

import argparse
from datetime import datetime
from time import sleep


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--gpio",
        type=int,
        default=13,
        help="BCM GPIO number (default: 13, physical pin 33). "
        "Use 27 for physical pin 13.",
    )
    args = parser.parse_args()

    try:
        from gpiozero import DigitalInputDevice
    except ModuleNotFoundError as error:
        if error.name != "gpiozero":
            raise
        parser.exit(
            1,
            "GPIO Zero is required. Install it with sudo apt install python3-gpiozero.\n",
        )

    try:
        # A pull-down makes a disconnected input read LOW.
        # https://gpiozero.readthedocs.io/en/stable/api_input.html#gpiozero.InputDevice
        with DigitalInputDevice(args.gpio, pull_up=False) as pir:
            print(f"Monitoring BCM GPIO{args.gpio}. Press Ctrl+C to stop.", flush=True)
            print(
                "Let the sensor settle after power-up, then wave in front of it.",
                flush=True,
            )
            previous_motion = None
            while True:
                motion = pir.is_active
                if motion != previous_motion:
                    state = "HIGH - Motion detected" if motion else "LOW - No motion"
                    print(f"[{datetime.now():%H:%M:%S}] {state}", flush=True)
                    previous_motion = motion
                sleep(0.05)
    except KeyboardInterrupt:
        print("\nPIR test stopped.")


if __name__ == "__main__":
    main()
