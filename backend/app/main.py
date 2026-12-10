"""
Main application for KissaPissa (KP) on the RaspberryPi Zero 2W
running python3.
By "main application" means this orchestrates the how the
KP's components work together. 
"""

from camera import Camera
from sensor_gas import GasSensor
from sensor_pir import PIRSensor
from led import LED


def main():
    camera = Camera()
    gas_sensor = GasSensor()
    pir_sensor = PIRSensor()

    while True:
        # do_stuff()
        pass

if __name__ == "__main__":
    main()