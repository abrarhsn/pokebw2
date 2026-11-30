"""disconnect_zone.py on a small made-up tree: a town that is vanilla, a house whose Gauntlet files are reserved and
listed, a gate that is already disconnected, and a Pokémon Center, a cave and a tower whose events run global scripts
that the allowed list keeps; and the repository's allowed list.

    .venv/bin/python -m unittest tools.gauntlet.test_disconnect_zone
"""
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from tools.gauntlet import disconnect_zone, stage_check
from tools.script.script_ids import ENTRY

SCRIPT_LIST = "generated/field_scripts.txt"
TEXT_LIST = "generated/script_text_banks.txt"
EMPTY_SCRIPT_FILE = '#include "asm/field_script.inc"\n\n    ScriptEntriesEnd\n    .balign 4, 0\n'
EMPTY_MAP_SCRIPT_FILE = '#include "asm/field_script.inc"\n\n    MapScriptsEnd\n    .balign 4, 0\n'
VANILLA_SCRIPT_FILE = '#include "asm/field_script.inc"\n\n    ScriptEntry SmallTown_Npc_Mayor\n    ScriptEntriesEnd\n'
VANILLA_TEXT_BANK = "SmallTown_Text_Hello = Welcome to Small Town!\n"


def header(scripts, text, encounters=None):
    return {"$schema": "zone.schema.json", "map_type": 16, "scripts": scripts, "text": text, "bgm": "SEQ_BGM_SW_C_12",
            "encounters": encounters, "enc_slot": 2}


def warp(zone, number=0):
    return {"zone": zone, "warp": number, "unk4": 1, "transition": 1,
            "grid": {"x": 72, "y": 0, "z": 232, "width": 1, "height": 1, "unk0a": 0}}


def npc(script):
    return {"id": 0, "model": "OBJ_CODE_POLICEMAN", "script": script, "params": [0, 0, 0],
            "grid": {"x": 4, "z": 2, "y": 0}}


def events(npcs=(), warps=(), bg_events=(), triggers=(), init_scripts=()):
    return {"$schema": "events.schema.json", "bg_events": list(bg_events), "npcs": list(npcs), "warps": list(warps),
            "triggers": list(triggers), "init_scripts": list(init_scripts)}


def nurse():
    return {"id": 3, "model": "OBJ_CODE_POKEMON_CENTER_NURSE", "movement": "MOVE_CODE_NONE", "flag": 0,
            "script": "PokemonCenter_Global_Nurse", "direction": "DIR_DOWN", "grid": {"x": 7, "z": 10, "y": 0}}


def boulder(id, x, flag=0):
    return {"id": id, "model": "OBJ_CODE_STRENGTH_BOULDER", "movement": "MOVE_CODE_NONE", "flag": flag,
            "script": "FieldMove_Global_StrengthBoulder", "direction": "DIR_DOWN", "grid": {"x": x, "z": 20, "y": 0}}


def bg_event(script, x):
    return {"script": script, "condition": 0, "direction": 4, "grid": {"x": x, "y": 5, "z": 0}}


# The allowed list of the made-up tree: the nurse and an elevator are kept, the PC is allowed but no event runs it
ALLOWED = {"$schema": "global_scripts.schema.json", "scripts": [
    {"script": "PokemonCenter_Global_Nurse", "for": "The nurse", "keep": "with id 0"},
    {"script": "PcAccess_Global_UsePc", "for": "The PC"},
    {"script": "Elevator_Global_Menu1", "for": "An elevator", "keep": "as vanilla"},
    {"script": "FieldMove_Global_StrengthBoulder", "for": "A boulder", "keep": "as vanilla"},
]}


# The town is vanilla and has every kind of event; the house's Gauntlet files were reserved, as ticket 03 reserved
# Stage 1's; the gate is already disconnected and has a Gauntlet NPC
HEADERS = {
    "small_town": header("SCRIPTS_SMALL_TOWN", "SCRIPT_TEXT_SMALL_TOWN"),
    "small_town_house": header("SCRIPTS_SMALL_TOWN_HOUSE", "SCRIPT_TEXT_SMALL_TOWN_HOUSE"),
    "small_town_gate": header("SCRIPTS_GAUNTLET_SMALL_TOWN_GATE", "SCRIPT_TEXT_GAUNTLET_SMALL_TOWN_GATE"),
    "small_town_pokemon_center": header("SCRIPTS_SMALL_TOWN_POKEMON_CENTER", "SCRIPT_TEXT_SMALL_TOWN_POKEMON_CENTER"),
    "small_town_cave": header("SCRIPTS_SMALL_TOWN_CAVE", "SCRIPT_TEXT_SMALL_TOWN_CAVE", "ENCOUNTERS_SMALL_TOWN_CAVE"),
    "small_town_tower": header("SCRIPTS_SMALL_TOWN_TOWER", "SCRIPT_TEXT_SMALL_TOWN_TOWER"),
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
    "small_town_pokemon_center": events(npcs=[npc("SmallTownPokemonCenter_Npc_Clerk"), nurse()],
                                        bg_events=[bg_event("PokemonCenter_Global_Geonet", 12)],
                                        warps=[warp("ZONE_SMALL_TOWN", 2)]),
    "small_town_cave": events(npcs=[npc({"trainer": "TRAINER_HIKER_ROB"}), boulder(4, 10),
                                    npc("SmallTownCave_Npc_Item"), boulder(5, 12, flag="FLAG_HIDE_BOULDER")],
                              warps=[warp("ZONE_SMALL_TOWN", 3)]),
    "small_town_tower": events(bg_events=[bg_event("SmallTownTower_Sign_Floor", 2),
                                          bg_event("Elevator_Global_Menu1", 7), bg_event("PcAccess_Global_UsePc", 9),
                                          bg_event(3, 11)],
                               warps=[warp("ZONE_SMALL_TOWN", 4)]),
}
FILES = {
    "res/field/scripts/small_town.s": VANILLA_SCRIPT_FILE,
    "res/field/scripts/init_small_town.s": EMPTY_MAP_SCRIPT_FILE,
    "res/text/script/small_town.txt": VANILLA_TEXT_BANK,
    "res/field/scripts/gauntlet_small_town_house.s": EMPTY_SCRIPT_FILE,
    "res/field/scripts/init_gauntlet_small_town_house.s": EMPTY_MAP_SCRIPT_FILE,
    "res/text/script/gauntlet_small_town_house.txt": "",
    "res/field/scripts/gauntlet_small_town_gate.s": EMPTY_SCRIPT_FILE.replace(
        "    ScriptEntriesEnd", "    ScriptEntry GauntletSmallTownGate_Npc_Guard\n    ScriptEntriesEnd"),
    "res/field/scripts/init_gauntlet_small_town_gate.s": EMPTY_MAP_SCRIPT_FILE,
    "res/text/script/gauntlet_small_town_gate.txt": "GauntletSmallTownGate_Text_Closed = Closed.\n",
    SCRIPT_LIST: "SCRIPTS_SMALL_TOWN\nSCRIPTS_INIT_SMALL_TOWN\n"
                 "SCRIPTS_SMALL_TOWN_HOUSE\nSCRIPTS_INIT_SMALL_TOWN_HOUSE\n"
                 "# Gauntlet's script files\n"
                 "SCRIPTS_GAUNTLET_SMALL_TOWN_HOUSE\nSCRIPTS_INIT_GAUNTLET_SMALL_TOWN_HOUSE\n"
                 "SCRIPTS_GAUNTLET_SMALL_TOWN_GATE\nSCRIPTS_INIT_GAUNTLET_SMALL_TOWN_GATE\n",
    TEXT_LIST: "SCRIPT_TEXT_SMALL_TOWN\nSCRIPT_TEXT_SMALL_TOWN_HOUSE\n# Gauntlet's text banks\n"
               "SCRIPT_TEXT_GAUNTLET_SMALL_TOWN_HOUSE\nSCRIPT_TEXT_GAUNTLET_SMALL_TOWN_GATE\n",
    "res/gauntlet/global_scripts.json": json.dumps(ALLOWED, indent=4) + "\n",
    "res/field/encounters/small_town_cave.json": '{"seasons": [{"grass": [{"species": "SPECIES_ROGGENROLA"}]}]}\n',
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

    def test_a_nurse_is_kept_alone_with_id_0_at_her_tile(self):
        self.disconnect("ZONE_SMALL_TOWN_POKEMON_CENTER")
        self.assertEqual(self.json("res/field/events/small_town_pokemon_center.json"),
                         events(npcs=[nurse() | {"id": 0}], warps=[warp("ZONE_SMALL_TOWN", 2)]))

    def test_boulders_are_kept_with_their_ids_positions_and_flags(self):
        self.disconnect("ZONE_SMALL_TOWN_CAVE")
        self.assertEqual(self.json("res/field/events/small_town_cave.json"),
                         events(npcs=[boulder(4, 10), boulder(5, 12, flag="FLAG_HIDE_BOULDER")],
                                warps=[warp("ZONE_SMALL_TOWN", 3)]))

    def test_a_background_event_running_a_kept_global_script_is_kept_alone(self):
        self.disconnect("ZONE_SMALL_TOWN_TOWER")
        self.assertEqual(self.json("res/field/events/small_town_tower.json"),
                         events(bg_events=[bg_event("Elevator_Global_Menu1", 7)], warps=[warp("ZONE_SMALL_TOWN", 4)]))

    def test_the_header_names_no_encounter_table_and_the_table_is_unchanged(self):
        self.disconnect("ZONE_SMALL_TOWN_CAVE")
        self.assertEqual(self.json("res/field/zones/small_town_cave.json"),
                         header("SCRIPTS_GAUNTLET_SMALL_TOWN_CAVE", "SCRIPT_TEXT_GAUNTLET_SMALL_TOWN_CAVE"))
        self.assertEqual(self.read("res/field/encounters/small_town_cave.json"),
                         FILES["res/field/encounters/small_town_cave.json"])

    def test_the_stage_check_accepts_what_it_leaves(self):
        self.disconnect(*(f"ZONE_{stem.upper()}" for stem in HEADERS))
        self.write("res/gauntlet/stages/small_town.json", json.dumps(
            {"name": "Small Town", "zones": [f"ZONE_{stem.upper()}" for stem in HEADERS],
             "exit": {"zone": "ZONE_SMALL_TOWN_GATE", "warp": 1}}))
        for name, labels in (("global_pokemon_center.s", ["PokemonCenter_Global_Nurse"]),
                             ("global_pc_access.s", ["PcAccess_Global_UsePc"]),
                             ("global_elevator.s", ["Elevator_Global_Menu1"]),
                             ("global_field_move.s", ["FieldMove_Global_StrengthBoulder"])):
            self.write(f"res/field/scripts/{name}", "".join(f"    ScriptEntry {label}\n" for label in labels))
        self.assertEqual(stage_check.check(self.root), ([], 1))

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

    def test_it_says_what_it_kept_and_the_ids_it_changed(self):
        status, output = self.disconnect("ZONE_SMALL_TOWN_POKEMON_CENTER", "ZONE_SMALL_TOWN_CAVE")
        self.assertEqual(status, 0)
        lines = output.splitlines()
        self.assertIn("ZONE_SMALL_TOWN_POKEMON_CENTER: emptied res/field/events/small_town_pokemon_center.json but for "
                      "its 1 warp and the 1 NPC that runs a kept global script, removing 1 background event and 1 NPC",
                      lines)
        self.assertIn("ZONE_SMALL_TOWN_POKEMON_CENTER: gave npcs[1], which runs PokemonCenter_Global_Nurse, id 0, "
                      "from 3", lines)
        self.assertIn("ZONE_SMALL_TOWN_CAVE: emptied res/field/events/small_town_cave.json but for its 1 warp and "
                      "the 2 NPCs that run a kept global script, removing 2 NPCs", lines)
        self.assertIn("ZONE_SMALL_TOWN_CAVE: set res/field/zones/small_town_cave.json's encounters to none, from "
                      "ENCOUNTERS_SMALL_TOWN_CAVE, whose table is left as it is", lines)

    def run_command(self, *arguments):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            status = disconnect_zone.main(["--root", str(self.root), *arguments])
        return status, output.getvalue()

    def test_all_disconnects_every_zone_and_counts_them(self):
        status, output = self.run_command("--all")
        self.assertEqual(status, 0)
        for stem in HEADERS:
            self.assertEqual(self.json(f"res/field/zones/{stem}.json")["scripts"], f"SCRIPTS_GAUNTLET_{stem.upper()}")
        self.assertEqual(output.splitlines()[-1], "disconnected 5 zones and left 1 alone")

    def test_kept_npcs_that_would_share_an_id_stop_it(self):
        self.write("res/field/events/small_town_cave.json",
                   json.dumps(events(npcs=[boulder(0, 10), nurse()], warps=[warp("ZONE_SMALL_TOWN", 3)])))
        self.assert_refused(["ZONE_SMALL_TOWN", "ZONE_SMALL_TOWN_CAVE"],
                            "ZONE_SMALL_TOWN_CAVE would keep two NPCs with id 0, npcs[0] and npcs[1]; change one's id "
                            "by hand")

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
            "disconnected 1 zone and left 1 alone",
        ])



class AllowedListTests(unittest.TestCase):
    """The repository's allowed list keeps what the spec keeps: the nurse with id 0, and the Strength boulder, every
    building elevator and every Hidden Grotto entrance as vanilla has them"""

    def test_it_keeps_the_nurse_the_boulder_the_elevators_and_the_grotto_entrances(self):
        scripts = disconnect_zone.REPOSITORY / "res/field/scripts"
        elevators = ENTRY.findall((scripts / "global_elevator.s").read_text())
        grottoes = ENTRY.findall((scripts / "global_examine_flag.s").read_text())
        self.assertEqual((len(elevators), len(grottoes)), (22, 20))
        expected = {"PokemonCenter_Global_Nurse": "with id 0", "FieldMove_Global_StrengthBoulder": "as vanilla"}
        expected |= {script: "as vanilla" for script in elevators + grottoes}
        self.assertEqual(disconnect_zone.kept_scripts(disconnect_zone.REPOSITORY), expected)

    def test_it_allows_the_pc_without_keeping_events(self):
        self.assertIn("PcAccess_Global_UsePc", stage_check.allowed_scripts(disconnect_zone.REPOSITORY))
        self.assertNotIn("PcAccess_Global_UsePc", disconnect_zone.kept_scripts(disconnect_zone.REPOSITORY))


if __name__ == "__main__":
    unittest.main()
