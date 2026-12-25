#!/usr/bin/env python3
"""wattup: minutes a battery pack runs a device."""
import sys
from math import ceil


def calc(a, b):
    """Arguments: battery_wh, device_watts."""
    return round(a*0.85/b*60)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: wattup.py battery_wh device_watts")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "minutes")
