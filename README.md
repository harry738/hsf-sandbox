# hsf-sandbox

A disposable project for trying [HyperSoftwareFactory](https://github.com/harry738/HyperSoftwareFactory) on real issues. It is a small unit converter, standard library only, so the factory's runs are quick and cheap.

```sh
python -m units c-to-f 100      # 212.0000
bash checks.sh                  # the tests CI and the factory's gate run
```

## Conversions

| Key | Converts | Factor |
| --- | --- | --- |
| `km-to-miles` | kilometres to miles | 1 mile = 1.609344 km |
| `miles-to-km` | miles to kilometres | 1 mile = 1.609344 km |
| `c-to-f` | degrees Celsius to degrees Fahrenheit | °F = °C × 9/5 + 32 |
| `f-to-c` | degrees Fahrenheit to degrees Celsius | °C = (°F − 32) × 5/9 |
| `kg-to-lb` | kilograms to pounds | 1 kg = 2.20462262185 lb |
| `lb-to-kg` | pounds to kilograms | 1 kg = 2.20462262185 lb |
| `in-to-cm` | inches to centimetres | 1 in = 2.54 cm |
| `cm-to-in` | centimetres to inches | 1 in = 2.54 cm |
| `l-to-gal` | litres to US gallons | 1 US gal = 3.785411784 l |
| `gal-to-l` | US gallons to litres | 1 US gal = 3.785411784 l |
| `mph-to-kmh` | miles per hour to kilometres per hour | 1 mph = 1.609344 km/h |
| `kmh-to-mph` | kilometres per hour to miles per hour | 1 mph = 1.609344 km/h |
| `sqft-to-sqm` | square feet to square metres | 1 sq ft = 0.09290304 m² |
| `sqm-to-sqft` | square metres to square feet | 1 sq ft = 0.09290304 m² |
| `st-to-lb` | stones to pounds | 1 st = 14 lb |
| `lb-to-st` | pounds to stones | 1 st = 14 lb |
| `floz-to-ml` | US fluid ounces to millilitres | 1 US fl oz = 29.5735295625 ml |
| `ml-to-floz` | millilitres to US fluid ounces | 1 US fl oz = 29.5735295625 ml |
| `psi-to-kpa` | pounds per square inch to kilopascals | 1 psi = 6.894757293168 kPa |
| `kpa-to-psi` | kilopascals to pounds per square inch | 1 psi = 6.894757293168 kPa |
| `bar-to-psi` | bar to pounds per square inch | 1 bar = 14.503773773 psi |
| `psi-to-bar` | pounds per square inch to bar | 1 bar = 14.503773773 psi |
| `kcal-to-kj` | kilocalories to kilojoules | 1 kcal = 4.184 kJ |
| `kj-to-kcal` | kilojoules to kilocalories | 1 kcal = 4.184 kJ |
| `kwh-to-mj` | kilowatt-hours to megajoules | 1 kWh = 3.6 MJ |
| `mj-to-kwh` | megajoules to kilowatt-hours | 1 kWh = 3.6 MJ |

Fluid ounces are US fluid ounces, not imperial (UK) ones.

Issues here are worked by the factory. Its pull requests carry the evidence of each run: the spec, the reviews and the check log.
