"""disconnect_zone.py on a small made-up tree: a town that is vanilla, a house whose Gauntlet files are reserved and
listed, and a gate that is already disconnected.

    .venv/bin/python -m unittest tools.gauntlet.test_disconnect_zone
"""
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from tools.gauntlet import disconnect_zone

SCRIPT_LIST = "generated/field_scripts.txt"
TEXT_LIST = "generated/script_text_banks.txt"
EMPTY_SCRIPT_FILE = '#include "asm/field_script.inc"\n\n    ScriptEntriesEnd\n    .balign 4, 0\n'
EMPTY_MAP_SCRIPT_FILE = '#include "asm/field_script.inc"\n\n    MapScriptsEnd\n    .balign 4, 0\n'
VANILLA_SCRIPT_FILE = '#include "asm/field_script.inc"\n\n    ScriptEntry SmallTown_Npc_Mayor\n    ScriptEntriesEnd\n'
VANILLA_TEXT_BANK = "SmallTown_Text_Hello = Welcome to Small Town!\n"


def header(scripts, text):
    return {"$schema": "zone.schema.json", "map_type": 16, "scripts": scripts, "text": text, "bgm": "SEQ_BGM_SW_C_12"}


def warp(zone, number=0):
    return {"zone": zone, "warp": number, "unk4": 1, "transition": 1,
            "grid": {"x": 72, "y": 0, "z": 232, "width": 1, "height": 1, "unk0a": 0}}


def npc(script):
    return {"id": 0, "model": "OBJ_CODE_POLICEMAN", "script": script, "params": [0, 0, 0],
            "grid": {"x": 4, "z": 2, "y": 0}}


def events(npcs=(), warps=(), bg_events=(), triggers=(), init_scripts=()):
    return {"$schema": "events.schema.json", "bg_events": list(bg_events), "npcs": list(npcs), "warps": list(warps),
            "triggers": list(triggers), "init_scripts": list(init_scripts)}


# The town is vanilla and has every kind of event; the house's Gauntlet files were reserved, as ticket 03 reserved
# Stage 1's; the gate is already disconnected and has a Gauntlet NPC
HEADERS = {
    "small_town": header("SCRIPTS_SMALL_TOWN", "SCRIPT_TEXT_SMALL_TOWN"),
    "small_town_house": header("SCRIPTS_SMALL_TOWN_HOUSE", "SCRIPT_TEXT_SMALL_TOWN_HOUSE"),
    "small_town_gate": header("SCRIPTS_GAUNTLET_SMALL_TOWN_GATE", "SCRIPT_TEXT_GAUNTLET_SMALL_TOWN_GATE"),
}
EVENTS = {
    "small_town": events(npcs=[npc("SmallTown_Npc_Mayor"), npc({"trainer": "TRAINER_YOUNGSTER_JOEY"})],
                         warps=[warp("ZONE_SMALL_TOWN_HOUSE"), warp("ZONE_SMALL_TOWN_GATE")],
                         bg_events=[{"script": 1, "condition": 0, "direction": 6}],
                         triggers=[{"script": "SmallTown_Npc_Mayor", "var": "0x4000", "value": 0}],
                         init_scripts=[{"type": 3, "script": 2}]) | {"extra_padding": 4},
    "small_town_house": events(npcs=[npc("SmallTownHouse_Npc_Mother")], warps=[warp("ZONE_SMALL_TOWN")]),
    "small_town_gate": events(npcs=[npc("GauntletSmallTownGate_Npc_Guard")],
                              warps=[warp("ZONE_SMALL_TOWN", 1), warp("ZONE_ROUTE_1")]),
}
FILES = {
    "res/field/scripts/small_town.s": VANILLA_SCRIPT_FILE,
    "res/field/scripts/init_small_town.s": EMPTY_MAP_SCRIPT_FILE,
    "res/text/script/small_town.txt": VANILLA_TEXT_BANK,
    "res/field/scripts/gauntlet_small_town_house.s": EMPTY_SCRIPT_FILE,
    "res/field/scripts/init_gauntlet_small_town_house.s": EMPTY_MAP_SCRIPT_FILE,
    "res/text/script/gauntlet_small_town_house.txt": "",
    "res/field/scripts/gauntlet_small_town_gate.s": EMPTY_SCRIPT_FILE + "GauntletSmallTownGate_Npc_Guard:\n",
    "res/field/scripts/init_gauntlet_small_town_gate.s": EMPTY_MAP_SCRIPT_FILE,
    "res/text/script/gauntlet_small_town_gate.txt": "GauntletSmallTownGate_Text_Closed = Closed.\n",
    SCRIPT_LIST: "SCRIPTS_SMALL_TOWN\nSCRIPTS_INIT_SMALL_TOWN\n"
                 "SCRIPTS_SMALL_TOWN_HOUSE\nSCRIPTS_INIT_SMALL_TOWN_HOUSE\n"
                 "# Gauntlet's script files\n"
                 "SCRIPTS_GAUNTLET_SMALL_TOWN_HOUSE\nSCRIPTS_INIT_GAUNTLET_SMALL_TOWN_HOUSE\n"
                 "SCRIPTS_GAUNTLET_SMALL_TOWN_GATE\nSCRIPTS_INIT_GAUNTLET_SMALL_TOWN_GATE\n",
    TEXT_LIST: "SCRIPT_TEXT_SMALL_TOWN\nSCRIPT_TEXT_SMALL_TOWN_HOUSE\n# Gauntlet's text banks\n"
               "SCRIPT_TEXT_GAUNTLET_SMALL_TOWN_HOUSE\nSCRIPT_TEXT_GAUNTLET_SMALL_TOWN_GATE\n",
}


class DisconnectZoneTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for stem, data in HEADERS.items():
            self.write(f"res/field/zones/{stem}.json", json.dumps(data, indent=4) + "\n")
        for stem, data in EVENTS.items():
            self.write(f"res/field/events/{stem}.json", json.dumps(data, indent=4) + "\n")
        for relative, text in FILES.items():
            self.write(relative, text)

    def write(self, relative, text):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def read(self, relative):
        return (self.root / relative).read_text()

    def json(self, relative):
        return json.loads(self.read(relative))

    def disconnect(self, *zones):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            status = disconnect_zone.run(self.root, list(zones))
        return status, output.getvalue()

    def listed(self, relative):
        return [line for line in self.read(relative).splitlines() if line and not line.startswith("#")]

    def test_a_vanilla_zone_gets_its_gauntlet_files_created(self):
        self.assertEqual(self.disconnect("ZONE_SMALL_TOWN")[0], 0)
        self.assertEqual(self.read("res/field/scripts/gauntlet_small_town.s"), EMPTY_SCRIPT_FILE)
        self.assertEqual(self.read("res/field/scripts/init_gauntlet_small_town.s"), EMPTY_MAP_SCRIPT_FILE)
        self.assertEqual(self.read("res/text/script/gauntlet_small_town.txt"), "")

    def test_a_vanilla_zones_new_files_are_listed_after_the_others(self):
        self.disconnect("ZONE_SMALL_TOWN")
        self.assertEqual(self.listed(SCRIPT_LIST)[-2:],
                         ["SCRIPTS_GAUNTLET_SMALL_TOWN", "SCRIPTS_INIT_GAUNTLET_SMALL_TOWN"])
        self.assertEqual(self.listed(TEXT_LIST)[-1], "SCRIPT_TEXT_GAUNTLET_SMALL_TOWN")

    def test_files_that_exist_and_are_listed_are_used_as_they_are(self):
        self.write("res/text/script/gauntlet_small_town_house.txt", "GauntletSmallTownHouse_Text_Hi = Hi.\n")
        lists = self.read(SCRIPT_LIST), self.read(TEXT_LIST)
        self.assertEqual(self.disconnect("ZONE_SMALL_TOWN_HOUSE")[0], 0)
        self.assertEqual((self.read(SCRIPT_LIST), self.read(TEXT_LIST)), lists)
        self.assertEqual(self.read("res/text/script/gauntlet_small_town_house.txt"),
                         "GauntletSmallTownHouse_Text_Hi = Hi.\n")
        self.assertEqual(self.read("res/field/scripts/gauntlet_small_town_house.s"), EMPTY_SCRIPT_FILE)

    def test_a_listed_script_file_gets_its_map_script_file_listed_right_after_it(self):
        self.write(SCRIPT_LIST, self.read(SCRIPT_LIST).replace("SCRIPTS_INIT_GAUNTLET_SMALL_TOWN_HOUSE\n", ""))
        self.disconnect("ZONE_SMALL_TOWN_HOUSE")
        listed = self.listed(SCRIPT_LIST)
        self.assertEqual(listed[listed.index("SCRIPTS_GAUNTLET_SMALL_TOWN_HOUSE") + 1],
                         "SCRIPTS_INIT_GAUNTLET_SMALL_TOWN_HOUSE")
        self.assertEqual(listed.count("SCRIPTS_INIT_GAUNTLET_SMALL_TOWN_HOUSE"), 1)

    def test_the_header_names_the_gauntlet_script_file_and_text_bank(self):
        self.disconnect("ZONE_SMALL_TOWN")
        self.assertEqual(self.json("res/field/zones/small_town.json"),
                         header("SCRIPTS_GAUNTLET_SMALL_TOWN", "SCRIPT_TEXT_GAUNTLET_SMALL_TOWN"))

    def test_the_events_hold_only_the_warps(self):
        self.disconnect("ZONE_SMALL_TOWN")
        self.assertEqual(self.json("res/field/events/small_town.json"),
                         events(warps=[warp("ZONE_SMALL_TOWN_HOUSE"), warp("ZONE_SMALL_TOWN_GATE")]))

    def test_the_vanilla_script_file_and_text_bank_are_unchanged(self):
        self.disconnect("ZONE_SMALL_TOWN")
        for relative in ("res/field/scripts/small_town.s", "res/field/scripts/init_small_town.s",
                         "res/text/script/small_town.txt"):
            self.assertEqual(self.read(relative), FILES[relative])
        self.assertEqual(self.listed(SCRIPT_LIST)[:4], ["SCRIPTS_SMALL_TOWN", "SCRIPTS_INIT_SMALL_TOWN",
                                                        "SCRIPTS_SMALL_TOWN_HOUSE", "SCRIPTS_INIT_SMALL_TOWN_HOUSE"])

    def snapshot(self):
        return {path: path.read_text() for path in sorted(self.root.rglob("*")) if path.is_file()}

    def test_a_zone_already_disconnected_is_left_alone(self):
        before = self.snapshot()
        status, output = self.disconnect("ZONE_SMALL_TOWN_GATE")
        self.assertEqual(status, 0)
        self.assertEqual(self.snapshot(), before)
        self.assertEqual(output, "ZONE_SMALL_TOWN_GATE: already disconnected, left alone\n")

    def assert_refused(self, zones, message):
        before = self.snapshot()
        errors = io.StringIO()
        with contextlib.redirect_stderr(errors):
            status, output = self.disconnect(*zones)
        self.assertEqual(status, 1)
        self.assertEqual(output, "")
        self.assertEqual(errors.getvalue(), f"error: {message}; nothing was changed\n")
        self.assertEqual(self.snapshot(), before)

    def test_a_zone_that_does_not_exist_stops_it_before_anything_changes(self):
        self.assert_refused(["ZONE_SMALL_TOWN", "ZONE_SMALL_TOWN_ATTIC"],
                            "ZONE_SMALL_TOWN_ATTIC is not a zone: res/field/zones/small_town_attic.json does not exist")

    def test_a_header_naming_half_of_its_gauntlet_files_stops_it(self):
        self.write("res/field/zones/small_town.json",
                   json.dumps(header("SCRIPTS_GAUNTLET_SMALL_TOWN", "SCRIPT_TEXT_SMALL_TOWN")))
        self.assert_refused(["ZONE_SMALL_TOWN"], "ZONE_SMALL_TOWN's header names SCRIPTS_GAUNTLET_SMALL_TOWN and "
                            "SCRIPT_TEXT_SMALL_TOWN, half of its Gauntlet files; point it at both or neither by hand")

    def test_a_map_script_file_listed_apart_from_its_script_file_stops_it(self):
        self.write(SCRIPT_LIST, self.read(SCRIPT_LIST) + "SCRIPTS_INIT_GAUNTLET_SMALL_TOWN\n")
        self.assert_refused(["ZONE_SMALL_TOWN"], "generated/field_scripts.txt lists SCRIPTS_INIT_GAUNTLET_SMALL_TOWN "
                            "other than right after SCRIPTS_GAUNTLET_SMALL_TOWN; move it by hand")

    def test_a_zone_can_be_named_by_its_files(self):
        self.disconnect("small_town_house")
        self.assertEqual(self.json("res/field/zones/small_town_house.json")["scripts"],
                         "SCRIPTS_GAUNTLET_SMALL_TOWN_HOUSE")

    def test_it_says_what_it_did_and_that_the_gimmick_is_left(self):
        self.write("res/field/zone_gimmicks/zone_gimmicks.json",
                   json.dumps({"zones": [{"zone": "ZONE_SMALL_TOWN", "gimmick": 53}]}))
        status, output = self.disconnect("ZONE_SMALL_TOWN", "ZONE_SMALL_TOWN_GATE")
        self.assertEqual(status, 0)
        self.assertEqual(output.splitlines(), [
            "ZONE_SMALL_TOWN: created res/field/scripts/gauntlet_small_town.s",
            "ZONE_SMALL_TOWN: created res/field/scripts/init_gauntlet_small_town.s",
            "ZONE_SMALL_TOWN: created res/text/script/gauntlet_small_town.txt",
            "ZONE_SMALL_TOWN: listed SCRIPTS_GAUNTLET_SMALL_TOWN in generated/field_scripts.txt",
            "ZONE_SMALL_TOWN: listed SCRIPTS_INIT_GAUNTLET_SMALL_TOWN in generated/field_scripts.txt",
            "ZONE_SMALL_TOWN: listed SCRIPT_TEXT_GAUNTLET_SMALL_TOWN in generated/script_text_banks.txt",
            "ZONE_SMALL_TOWN: pointed res/field/zones/small_town.json at SCRIPTS_GAUNTLET_SMALL_TOWN and "
            "SCRIPT_TEXT_GAUNTLET_SMALL_TOWN, from SCRIPTS_SMALL_TOWN and SCRIPT_TEXT_SMALL_TOWN",
            "ZONE_SMALL_TOWN: emptied res/field/events/small_town.json but for its 2 warps, removing 1 background "
            "event, 2 NPCs, 1 trigger and 1 map script",
            "ZONE_SMALL_TOWN: has a gimmick in res/field/zone_gimmicks/zone_gimmicks.json, which is not an event and "
            "is left as it is",
            "ZONE_SMALL_TOWN_GATE: already disconnected, left alone",
        ])


if __name__ == "__main__":
    unittest.main()
