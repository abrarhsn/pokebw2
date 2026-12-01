"""zones.py, the zone names that Gauntlet's tools share, on a made-up tree.

    .venv/bin/python -m unittest tools.gauntlet.test_zones
"""
import tempfile
import unittest
from pathlib import Path

from tools.gauntlet import zones


class ZonesTest(unittest.TestCase):
    def test_a_zone_files_are_named_by_its_constant_in_lower_case(self):
        self.assertEqual(zones.zone_stem("ZONE_ASPERTIA_GATE"), "aspertia_gate")

    def test_every_zone_is_each_header_but_the_schema_in_order(self):
        with tempfile.TemporaryDirectory() as directory:
            headers = Path(directory) / "res/field/zones"
            headers.mkdir(parents=True)
            for name in ("route_19.json", "aspertia_city.json", "zone.schema.json"):
                (headers / name).write_text("{}")
            self.assertEqual(zones.every_zone(Path(directory)), ["ZONE_ASPERTIA_CITY", "ZONE_ROUTE_19"])


if __name__ == "__main__":
    unittest.main()
