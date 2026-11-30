"""event_data.py's script lookup: an event runs a script of the file that its zone's header names, or a global one.

    .venv/bin/python -m unittest tools.data.test_event_data
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

# The packers it imports import each other by module name, as scripts run from tools/data do
sys.path.insert(0, str(Path(__file__).resolve().parent))
from tools.data import event_data  # noqa: E402
from tools.data.datajson import DataError  # noqa: E402

# A made-up script tree: a town whose header names a script file of another name, as a disconnected zone's does, the
# file named after the town, and a global file
ENTRIES = {
    "GauntletSmallTown_Npc_Guard": ("gauntlet_small_town", 1),
    "GauntletSmallTown_Npc_Sign": ("gauntlet_small_town", 2),
    "SmallTown_Npc_Mayor": ("small_town", 1),
    "System_Global_Heal": ("global_system", 2004),
}


class ScriptLookupTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.zones = Path(self.temp.name) / "zones"
        self.zones.mkdir()
        (self.zones / "small_town.json").write_text(json.dumps({"scripts": "SCRIPTS_GAUNTLET_SMALL_TOWN"}))
        patcher = patch.object(event_data, "SCRIPT_ENTRIES", ENTRIES)
        patcher.start()
        self.addCleanup(patcher.stop)

    def script_id(self, label):
        script_file = event_data.zone_script_file(self.zones, "ZONE_SMALL_TOWN")
        return event_data.script_value(label, script_file, "small_town.json")

    def test_an_entry_of_the_script_file_the_header_names_is_its_id(self):
        self.assertEqual(self.script_id("GauntletSmallTown_Npc_Sign"), 2)

    def test_an_entry_of_the_file_named_after_the_zone_is_refused_when_the_header_names_another(self):
        with self.assertRaisesRegex(DataError, "SmallTown_Npc_Mayor is a script of small_town.s"):
            self.script_id("SmallTown_Npc_Mayor")

    def test_a_global_entry_is_its_id(self):
        self.assertEqual(self.script_id("System_Global_Heal"), 2004)


if __name__ == "__main__":
    unittest.main()
