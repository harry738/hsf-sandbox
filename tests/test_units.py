import subprocess
import sys
import unittest

import units
from units.__main__ import CONVERSIONS


class Conversions(unittest.TestCase):
    def test_distance_round_trip(self):
        self.assertAlmostEqual(units.miles_to_km(units.km_to_miles(42.195)), 42.195)
        self.assertAlmostEqual(units.miles_to_km(1), 1.609344)

    def test_temperature(self):
        self.assertEqual(units.celsius_to_fahrenheit(100), 212)
        self.assertEqual(units.fahrenheit_to_celsius(32), 0)

    def test_weight(self):
        self.assertAlmostEqual(units.kg_to_lb(1), 2.20462262185)
        self.assertAlmostEqual(units.lb_to_kg(2.20462262185), 1)

    def test_weight_round_trip(self):
        self.assertAlmostEqual(units.lb_to_kg(units.kg_to_lb(72.5)), 72.5)

    def test_length(self):
        self.assertAlmostEqual(units.inches_to_cm(1), 2.54)
        self.assertAlmostEqual(units.cm_to_inches(2.54), 1)

    def test_length_round_trip(self):
        self.assertAlmostEqual(units.cm_to_inches(units.inches_to_cm(13.37)), 13.37)

    def test_volume(self):
        self.assertAlmostEqual(units.gallons_to_litres(1), 3.785411784)
        self.assertAlmostEqual(units.litres_to_gallons(3.785411784), 1)

    def test_volume_round_trip(self):
        self.assertAlmostEqual(units.gallons_to_litres(units.litres_to_gallons(19.5)), 19.5)

    def test_speed(self):
        self.assertAlmostEqual(units.mph_to_kmh(1), 1.609344)
        self.assertAlmostEqual(units.kmh_to_mph(1.609344), 1)

    def test_speed_round_trip(self):
        self.assertAlmostEqual(units.kmh_to_mph(units.mph_to_kmh(55.5)), 55.5)

    def test_area(self):
        self.assertAlmostEqual(units.sqft_to_sqm(1), 0.09290304)
        self.assertAlmostEqual(units.sqm_to_sqft(0.09290304), 1)

    def test_area_round_trip(self):
        self.assertAlmostEqual(units.sqm_to_sqft(units.sqft_to_sqm(250.5)), 250.5)

    def test_stones(self):
        self.assertEqual(units.stones_to_lb(3), 42)
        self.assertAlmostEqual(units.lb_to_stones(42), 3)

    def test_stones_round_trip(self):
        self.assertAlmostEqual(units.lb_to_stones(units.stones_to_lb(11.3)), 11.3)

    def test_fluid_ounces(self):
        self.assertAlmostEqual(units.floz_to_ml(1), 29.5735295625)
        self.assertAlmostEqual(units.ml_to_floz(29.5735295625), 1)

    def test_fluid_ounces_round_trip(self):
        self.assertAlmostEqual(units.ml_to_floz(units.floz_to_ml(16.9)), 16.9)

    def test_psi_kpa(self):
        self.assertAlmostEqual(units.psi_to_kpa(1), 6.894757293168)
        self.assertAlmostEqual(units.kpa_to_psi(6.894757293168), 1)

    def test_psi_kpa_round_trip(self):
        self.assertAlmostEqual(units.kpa_to_psi(units.psi_to_kpa(32.5)), 32.5)

    def test_bar_psi(self):
        self.assertAlmostEqual(units.bar_to_psi(1), 14.503773773)
        self.assertAlmostEqual(units.psi_to_bar(14.503773773), 1)

    def test_bar_psi_round_trip(self):
        self.assertAlmostEqual(units.psi_to_bar(units.bar_to_psi(2.2)), 2.2)

    def test_energy(self):
        self.assertAlmostEqual(units.kcal_to_kj(1), 4.184)
        self.assertAlmostEqual(units.kj_to_kcal(4.184), 1)

    def test_energy_round_trip(self):
        self.assertAlmostEqual(units.kj_to_kcal(units.kcal_to_kj(2000)), 2000)

    def test_kwh_mj(self):
        self.assertAlmostEqual(units.kwh_to_mj(1), 3.6)
        self.assertAlmostEqual(units.mj_to_kwh(3.6), 1)

    def test_kwh_mj_round_trip(self):
        self.assertAlmostEqual(units.mj_to_kwh(units.kwh_to_mj(7.4)), 7.4)


class CommandLine(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run([sys.executable, "-m", "units", *args], capture_output=True, text=True)

    def test_converts(self):
        res = self.run_cli("c-to-f", "100")
        self.assertEqual((res.returncode, res.stdout.strip()), (0, "212.0000"))

    def test_converts_weight(self):
        res = self.run_cli("kg-to-lb", "1")
        self.assertEqual((res.returncode, res.stdout.strip()), (0, "2.2046"))
        res = self.run_cli("lb-to-kg", "2.20462262185")
        self.assertEqual((res.returncode, res.stdout.strip()), (0, "1.0000"))

    def test_converts_length(self):
        res = self.run_cli("in-to-cm", "1")
        self.assertEqual((res.returncode, res.stdout.strip()), (0, "2.5400"))
        res = self.run_cli("cm-to-in", "2.54")
        self.assertEqual((res.returncode, res.stdout.strip()), (0, "1.0000"))
        self.assertEqual(self.run_cli("in-to-cm", "long").returncode, 2)

    def test_converts_volume(self):
        res = self.run_cli("l-to-gal", "10")
        self.assertEqual((res.returncode, res.stdout.strip()), (0, "2.6417"))
        res = self.run_cli("gal-to-l", "1")
        self.assertEqual((res.returncode, res.stdout.strip()), (0, "3.7854"))

    def test_converts_speed(self):
        res = self.run_cli("mph-to-kmh", "60")
        self.assertEqual((res.returncode, res.stdout.strip()), (0, "96.5606"))
        res = self.run_cli("kmh-to-mph", "1.609344")
        self.assertEqual((res.returncode, res.stdout.strip()), (0, "1.0000"))

    def test_converts_area(self):
        res = self.run_cli("sqft-to-sqm", "100")
        self.assertEqual((res.returncode, res.stdout.strip()), (0, "9.2903"))
        res = self.run_cli("sqm-to-sqft", "0.09290304")
        self.assertEqual((res.returncode, res.stdout.strip()), (0, "1.0000"))

    def test_converts_new_units(self):
        cases = [
            ("st-to-lb", "3", "42.0000"), ("lb-to-st", "42", "3.0000"),
            ("floz-to-ml", "1", "29.5735"), ("ml-to-floz", "29.5735295625", "1.0000"),
            ("psi-to-kpa", "1", "6.8948"), ("kpa-to-psi", "6.894757293168", "1.0000"),
            ("bar-to-psi", "1", "14.5038"), ("psi-to-bar", "14.503773773", "1.0000"),
            ("kcal-to-kj", "1", "4.1840"), ("kj-to-kcal", "4.184", "1.0000"),
            ("kwh-to-mj", "1", "3.6000"), ("mj-to-kwh", "3.6", "1.0000"),
        ]
        for conversion, value, expected in cases:
            with self.subTest(conversion=conversion, value=value):
                res = self.run_cli(conversion, value)
                self.assertEqual((res.returncode, res.stdout.strip()), (0, expected))

    def test_rejects_unknown_conversion_and_bad_number(self):
        self.assertEqual(self.run_cli("parsecs", "1").returncode, 2)
        self.assertEqual(self.run_cli("c-to-f", "hot").returncode, 2)

    def test_unknown_conversion_lists_valid_ones_sorted(self):
        res = self.run_cli("furlongs", "1")
        self.assertEqual(res.returncode, 2)
        self.assertEqual(res.stdout, "")
        self.assertIn("furlongs", res.stderr)
        self.assertIn(", ".join(sorted(CONVERSIONS)), res.stderr)

    def test_unknown_conversion_second_line_lists_every_key(self):
        res = self.run_cli("furlongs", "1")
        self.assertEqual(res.returncode, 2)
        line = res.stderr.splitlines()[1]
        self.assertTrue(line.startswith("valid: "))
        for name in CONVERSIONS:
            with self.subTest(name=name):
                self.assertIn(name, line.removeprefix("valid: ").split(", "))

    def test_rejects_non_finite_numbers(self):
        cases = [
            ("c-to-f", "nan"), ("km-to-miles", "inf"), ("km-to-miles", "-inf"),
            ("f-to-c", "NaN"), ("kg-to-lb", "INF"), ("lb-to-kg", "-Inf"),
            ("in-to-cm", "infinity"), ("cm-to-in", "+inf"), ("c-to-f", "1e999"),
            ("l-to-gal", "nan"), ("gal-to-l", "inf"), ("gal-to-l", "-inf"),
            ("mph-to-kmh", "nan"), ("kmh-to-mph", "inf"),
            ("sqft-to-sqm", "inf"), ("sqm-to-sqft", "nan"),
            ("st-to-lb", "nan"), ("lb-to-st", "inf"), ("floz-to-ml", "-inf"),
            ("ml-to-floz", "1e999"), ("psi-to-kpa", "NaN"), ("kpa-to-psi", "INF"),
            ("bar-to-psi", "-Inf"), ("psi-to-bar", "infinity"), ("kcal-to-kj", "+inf"),
            ("kj-to-kcal", "1e999"), ("kwh-to-mj", "nan"), ("mj-to-kwh", "inf"),
        ]
        for conversion, value in cases:
            with self.subTest(conversion=conversion, value=value):
                res = self.run_cli(conversion, value)
                self.assertEqual(res.returncode, 2)
                self.assertEqual(res.stderr.strip(), f"not a finite number: {value}")
                self.assertEqual(res.stdout, "")


if __name__ == "__main__":
    unittest.main()
