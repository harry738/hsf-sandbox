"""Usage: python -m units <conversion> <value>

Conversions: km-to-miles, miles-to-km, c-to-f, f-to-c, kg-to-lb, lb-to-kg, in-to-cm, cm-to-in, l-to-gal, gal-to-l, mph-to-kmh, kmh-to-mph, sqft-to-sqm, sqm-to-sqft
"""
import math
import sys

import units

CONVERSIONS = {
    "km-to-miles": units.km_to_miles,
    "miles-to-km": units.miles_to_km,
    "c-to-f": units.celsius_to_fahrenheit,
    "f-to-c": units.fahrenheit_to_celsius,
    "kg-to-lb": units.kg_to_lb,
    "lb-to-kg": units.lb_to_kg,
    "in-to-cm": units.inches_to_cm,
    "cm-to-in": units.cm_to_inches,
    "l-to-gal": units.litres_to_gallons,
    "gal-to-l": units.gallons_to_litres,
    "mph-to-kmh": units.mph_to_kmh,
    "kmh-to-mph": units.kmh_to_mph,
    "sqft-to-sqm": units.sqft_to_sqm,
    "sqm-to-sqft": units.sqm_to_sqft,
}


def main(argv):
    if len(argv) != 2:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    if argv[0] not in CONVERSIONS:
        print(f"unknown conversion: {argv[0]}", file=sys.stderr)
        print(f"valid: {', '.join(sorted(CONVERSIONS))}", file=sys.stderr)
        return 2
    try:
        value = float(argv[1])
    except ValueError:
        print(f"not a number: {argv[1]}", file=sys.stderr)
        return 2
    if not math.isfinite(value):
        print(f"not a finite number: {argv[1]}", file=sys.stderr)
        return 2
    print(f"{CONVERSIONS[argv[0]](value):.4f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
