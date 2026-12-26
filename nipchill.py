#!/usr/bin/env python3
"""nipchill: wind chill temperature on a cold day."""
import sys


def calc(temp_c, wind_kmh):
    """nipchill takes temp_c, wind_kmh."""
    return round(13.12+0.6215*temp_c-11.37*wind_kmh**0.16+0.3965*temp_c*wind_kmh**0.16, 1)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: nipchill.py temp_c wind_kmh")
    nipchill_in = [float(x) for x in sys.argv[1:]]
    print(calc(*nipchill_in), "degrees C felt")
