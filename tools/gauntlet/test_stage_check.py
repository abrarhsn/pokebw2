"""stage_check.py on small made-up stages: one that is a blank canvas, and one for each way of failing.

    .venv/bin/python -m unittest tools.gauntlet.test_stage_check
"""
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tools.gauntlet import stage_check

# A made-up stage, Small Town: the town, a house and a gate whose second warp, to Route 1, is the exit. It is a blank
# canvas: the town's NPC runs an entry of its Gauntlet script file and the house's the allowed nurse. Route 1, outside
# every stage, is a blank canvas too, and no zone names an encounter table. The vanilla script files are there too, as
# the game's stay in the tree.
SCRIPT_FILES = {
    "gauntlet_small_town.s": ["GauntletSmallTown_Npc_Guard", "GauntletSmallTown_Init_Empty"],
    "gauntlet_small_town_house.s": [],
    "gauntlet_small_town_gate.s": [],
    "gauntlet_route_1.s": ["GauntletRoute1_Npc_Ferry"],
    "small_town.s": ["SmallTown_Npc_Mayor"],
    "route_1.s": ["Route1_Npc_Hiker"],
    "global_pokemon_center.s": ["PokemonCenter_Global_Nurse", "PokemonCenter_Global_Breeder"],
}


def npc(script):
    return {"id": 0, "model": "OBJ_CODE_POLICEMAN", "script": script, "grid": {"x": 4, "z": 2, "y": 0}}


def warp(zone, number=0):
    return {"zone": zone, "warp": number}


def events(npcs=(), warps=()):
    return {"bg_events": [], "npcs": list(npcs), "warps": list(warps), "triggers": [], "init_scripts": []}


def header(zone):
    stem = zone.removeprefix("ZONE_")
    return {"scripts": f"SCRIPTS_GAUNTLET_{stem}", "text": f"SCRIPT_TEXT_GAUNTLET_{stem}", "encounters": None}


ZONES = {
    "ZONE_SMALL_TOWN": events([npc("GauntletSmallTown_Npc_Guard")],
                              [warp("ZONE_SMALL_TOWN_HOUSE"), warp("ZONE_SMALL_TOWN_GATE")]),
    "ZONE_SMALL_TOWN_HOUSE": events([npc("PokemonCenter_Global_Nurse")], [warp("ZONE_SMALL_TOWN")]),
    "ZONE_SMALL_TOWN_GATE": events([], [warp("ZONE_SMALL_TOWN", 1), warp("ZONE_ROUTE_1")]),
    # Outside every stage
    "ZONE_ROUTE_1": events([], [warp("ZONE_SMALL_TOWN_GATE", 1)]),
}

STAGE = {"name": "Small Town", "zones": ["ZONE_SMALL_TOWN", "ZONE_SMALL_TOWN_HOUSE", "ZONE_SMALL_TOWN_GATE"],
         "exit": {"zone": "ZONE_SMALL_TOWN_GATE", "warp": 1}}
ALLOWED = {"scripts": [{"script": "PokemonCenter_Global_Nurse", "for": "the nurse"}]}
# The town keeps a gimmick that draws nothing unless a script asks, as Aspertia City's seasonal models do
GIMMICKS = {"zones": [{"zone": "ZONE_SMALL_TOWN", "gimmick": 53}]}


class StageCheckTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for zone, zone_events in ZONES.items():
            stem = zone.removeprefix("ZONE_").lower()
            self.write(f"res/field/zones/{stem}.json", header(zone))
            self.write(f"res/field/events/{stem}.json", zone_events)
        for name, labels in SCRIPT_FILES.items():
            path = self.root / "res/field/scripts" / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("".join(f"    ScriptEntry {label}\n" for label in labels) + "    ScriptEntriesEnd\n")
        self.write("res/gauntlet/stages/small_town.json", STAGE)
        self.write("res/gauntlet/global_scripts.json", ALLOWED)
        self.write("res/field/zone_gimmicks/zone_gimmicks.json", GIMMICKS)

    def write(self, relative, data):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data))

    def edit(self, relative, change):
        path = self.root / relative
        data = json.loads(path.read_text())
        change(data)
        path.write_text(json.dumps(data))

    def problems(self):
        return [(problem.zone, problem.reason, problem.detail) for problem in stage_check.check(self.root)[0]]

    def assert_one_problem(self, zone, reason, detail):
        problems = self.problems()
        self.assertEqual(len(problems), 1, problems)
        self.assertEqual(problems[0][:2], (zone, reason))
        self.assertIn(detail, problems[0][2])

    def test_a_blank_canvas_passes(self):
        self.assertEqual(self.problems(), [])

    def test_a_blank_canvas_prints_one_line_and_exits_with_0(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(stage_check.run(self.root), 0)
        self.assertEqual(output.getvalue(), "Every zone is a blank canvas (4 zones, 1 stage)\n")

    def test_a_header_naming_a_vanilla_script_file_fails(self):
        self.edit("res/field/zones/small_town_house.json", lambda data: data.update(scripts="SCRIPTS_SMALL_TOWN_HOUSE"))
        self.assert_one_problem("ZONE_SMALL_TOWN_HOUSE", stage_check.SCRIPT_FILE,
                                "names SCRIPTS_SMALL_TOWN_HOUSE, not SCRIPTS_GAUNTLET_SMALL_TOWN_HOUSE")

    def test_a_header_naming_another_zones_gauntlet_script_file_fails(self):
        self.edit("res/field/zones/small_town_house.json",
                  lambda data: data.update(scripts="SCRIPTS_GAUNTLET_SMALL_TOWN"))
        self.assert_one_problem("ZONE_SMALL_TOWN_HOUSE", stage_check.SCRIPT_FILE, "SCRIPTS_GAUNTLET_SMALL_TOWN,")

    def test_a_header_naming_a_vanilla_text_bank_fails(self):
        self.edit("res/field/zones/small_town.json", lambda data: data.update(text="SCRIPT_TEXT_SMALL_TOWN"))
        self.assert_one_problem("ZONE_SMALL_TOWN", stage_check.TEXT_BANK,
                                "names SCRIPT_TEXT_SMALL_TOWN, not SCRIPT_TEXT_GAUNTLET_SMALL_TOWN")

    def test_an_npc_running_a_vanilla_script_fails(self):
        self.edit("res/field/events/small_town.json", lambda data: data["npcs"].append(npc("SmallTown_Npc_Mayor")))
        self.assert_one_problem("ZONE_SMALL_TOWN", stage_check.EVENT_SCRIPT, "npcs[1] (OBJ_CODE_POLICEMAN) at x 4, z 2 "
                                "runs SmallTown_Npc_Mayor, which is neither an entry of gauntlet_small_town.s")

    def test_an_npc_running_a_global_script_that_is_not_allowed_fails(self):
        self.edit("res/field/events/small_town_house.json",
                  lambda data: data["npcs"].append(npc("PokemonCenter_Global_Breeder")))
        self.assert_one_problem("ZONE_SMALL_TOWN_HOUSE", stage_check.EVENT_SCRIPT, "runs PokemonCenter_Global_Breeder")

    def test_an_npc_running_another_zones_gauntlet_script_fails(self):
        self.edit("res/field/events/small_town_house.json",
                  lambda data: data["npcs"].append(npc("GauntletSmallTown_Npc_Guard")))
        self.assert_one_problem("ZONE_SMALL_TOWN_HOUSE", stage_check.EVENT_SCRIPT, "runs GauntletSmallTown_Npc_Guard")

    def test_a_trainer_a_sign_a_trigger_and_a_map_script_are_checked_too(self):
        def add(data):
            data["npcs"].append(npc({"trainer": "TRAINER_YOUNGSTER_JOEY"}))
            data["bg_events"].append({"script": "SmallTown_Npc_Mayor", "grid": {"x": 1, "y": 0, "z": 1}})
            data["triggers"].append({"script": 7, "grid": {"x": 2, "z": 2}})
            condition = {"var": 0x4000, "value": 0, "script": "SmallTown_Npc_Mayor"}
            data["init_scripts"] += [{"type": 3, "script": "GauntletSmallTown_Init_Empty"},
                                     {"type": 1, "conditions": [condition]}]
        self.edit("res/field/events/small_town.json", add)
        details = [detail for _, reason, detail in self.problems() if reason == stage_check.EVENT_SCRIPT]
        self.assertEqual(len(details), 4, details)
        self.assertIn("bg_events[0] at x 1, z 1 runs SmallTown_Npc_Mayor", details[0])
        self.assertIn("npcs[1] (OBJ_CODE_POLICEMAN) at x 4, z 2 runs the battle script of TRAINER_YOUNGSTER_JOEY",
                      details[1])
        self.assertIn("triggers[0] at x 2, z 2 runs script 7", details[2])
        self.assertIn("init_scripts[1].conditions[0] runs SmallTown_Npc_Mayor", details[3])

    def test_a_warp_out_of_the_stage_that_is_not_the_exit_fails(self):
        self.edit("res/field/events/small_town_house.json", lambda data: data["warps"].append(warp("ZONE_ROUTE_1")))
        self.assert_one_problem("ZONE_SMALL_TOWN_HOUSE", stage_check.WARP_OUT,
                                "warps[1] leads to ZONE_ROUTE_1, outside the stage, and is not its exit")

    def test_an_exit_that_leads_into_the_stage_fails(self):
        self.edit("res/gauntlet/stages/small_town.json", lambda data: data["exit"].update(warp=0))
        problems = self.problems()
        self.assertEqual([problem[:2] for problem in problems],
                         [("ZONE_SMALL_TOWN_GATE", stage_check.WARP_OUT), ("ZONE_SMALL_TOWN_GATE", stage_check.EXIT)])
        self.assertIn("warps[1] leads to ZONE_ROUTE_1", problems[0][2])
        self.assertIn("the stage's exit, warps[0], leads to ZONE_SMALL_TOWN, inside the stage", problems[1][2])

    def test_an_exit_in_a_zone_outside_the_stage_fails(self):
        self.edit("res/gauntlet/stages/small_town.json", lambda data: data["exit"].update(zone="ZONE_ROUTE_1", warp=0))
        problems = self.problems()
        self.assertIn(("ZONE_ROUTE_1", stage_check.EXIT, "the stage's exit is in a zone that is not the stage's"),
                      problems)

    def test_a_zone_listed_in_two_stages_fails(self):
        self.write("res/gauntlet/stages/small_house.json", {"name": "Small House", "zones": ["ZONE_SMALL_TOWN_HOUSE"],
                                                            "exit": {"zone": "ZONE_SMALL_TOWN_HOUSE", "warp": 0}})
        problems = [problem for problem in stage_check.check(self.root)[0]
                    if problem.reason == stage_check.IN_TWO_STAGES]
        self.assertEqual(len(problems), 1, problems)
        self.assertEqual((problems[0].stage, problems[0].zone), ("Small Town", "ZONE_SMALL_TOWN_HOUSE"))
        self.assertEqual(problems[0].detail, "small_town.json lists it, and so does small_house.json")

    def test_a_zone_that_does_not_exist_fails(self):
        self.edit("res/gauntlet/stages/small_town.json", lambda data: data["zones"].append("ZONE_SMALL_TOWN_ATTIC"))
        self.assert_one_problem("ZONE_SMALL_TOWN_ATTIC", stage_check.NOT_A_ZONE, "small_town_attic.json does not exist")

    def test_an_allowed_global_script_that_is_no_global_entry_fails(self):
        self.edit("res/gauntlet/global_scripts.json",
                  lambda data: data["scripts"].append({"script": "Shop_Global_ClerkMenu", "for": "a clerk"}))
        self.assert_one_problem("", stage_check.ALLOWED_SCRIPT, "Shop_Global_ClerkMenu is no entry of a global script")

    def test_a_failing_stage_is_reported_by_zone_and_reason_and_exits_with_1(self):
        self.edit("res/field/zones/small_town.json", lambda data: data.update(text="SCRIPT_TEXT_SMALL_TOWN"))
        self.edit("res/field/events/small_town_house.json", lambda data: data["warps"].append(warp("ZONE_ROUTE_1")))
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(stage_check.run(self.root), 1)
        self.assertEqual(output.getvalue().splitlines(), [
            "Small Town, ZONE_SMALL_TOWN:",
            "    vanilla text bank: the header names SCRIPT_TEXT_SMALL_TOWN, not SCRIPT_TEXT_GAUNTLET_SMALL_TOWN",
            "Small Town, ZONE_SMALL_TOWN_HOUSE:",
            "    warp out of the stage: warps[1] leads to ZONE_ROUTE_1, outside the stage, and is not its exit",
            "2 problems in 2 zones",
        ])

    def test_a_blank_canvas_in_the_build_writes_the_stamp_and_prints_nothing(self):
        stamp = self.root / "build/stages.ok"
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(stage_check.run(self.root, stamp), 0)
        self.assertTrue(stamp.exists())
        self.assertEqual(output.getvalue(), "")

    def test_a_failing_stage_in_the_build_removes_the_stamp_and_lists_the_problems(self):
        stamp = self.root / "build/stages.ok"
        stamp.parent.mkdir()
        stamp.touch()
        self.edit("res/field/zones/small_town.json", lambda data: data.update(text="SCRIPT_TEXT_SMALL_TOWN"))
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(stage_check.run(self.root, stamp), 1)
        self.assertFalse(stamp.exists())
        self.assertIn("vanilla text bank", output.getvalue())

    def test_a_zone_outside_any_stage_naming_a_vanilla_script_file_fails(self):
        self.edit("res/field/zones/route_1.json", lambda data: data.update(scripts="SCRIPTS_ROUTE_1"))
        self.assert_one_problem("ZONE_ROUTE_1", stage_check.SCRIPT_FILE,
                                "names SCRIPTS_ROUTE_1, not SCRIPTS_GAUNTLET_ROUTE_1")

    def test_a_zone_outside_any_stage_naming_a_vanilla_text_bank_fails(self):
        self.edit("res/field/zones/route_1.json", lambda data: data.update(text="SCRIPT_TEXT_ROUTE_1"))
        self.assert_one_problem("ZONE_ROUTE_1", stage_check.TEXT_BANK,
                                "names SCRIPT_TEXT_ROUTE_1, not SCRIPT_TEXT_GAUNTLET_ROUTE_1")

    def test_a_zone_outside_any_stage_with_an_event_running_a_vanilla_script_fails(self):
        self.edit("res/field/events/route_1.json", lambda data: data["npcs"].append(npc("Route1_Npc_Hiker")))
        self.assert_one_problem("ZONE_ROUTE_1", stage_check.EVENT_SCRIPT, "npcs[0] (OBJ_CODE_POLICEMAN) at x 4, z 2 "
                                "runs Route1_Npc_Hiker, which is neither an entry of gauntlet_route_1.s")

    def test_a_zone_outside_any_stage_with_an_event_running_its_gauntlet_script_passes(self):
        self.edit("res/field/events/route_1.json", lambda data: data["npcs"].append(npc("GauntletRoute1_Npc_Ferry")))
        self.assertEqual(self.problems(), [])

    def test_a_zone_outside_any_stage_may_warp_anywhere(self):
        self.edit("res/field/events/route_1.json", lambda data: data["warps"].append(warp("ZONE_SMALL_TOWN_HOUSE")))
        self.assertEqual(self.problems(), [])

    def test_a_zone_outside_any_stage_naming_an_encounter_table_fails(self):
        self.edit("res/field/zones/route_1.json", lambda data: data.update(encounters="ENCOUNTERS_ROUTE_1"))
        self.assert_one_problem("ZONE_ROUTE_1", stage_check.ENCOUNTERS, "the header names ENCOUNTERS_ROUTE_1")

    def test_a_zone_of_a_stage_naming_an_encounter_table_fails(self):
        self.edit("res/field/zones/small_town.json", lambda data: data.update(encounters="ENCOUNTERS_SMALL_TOWN"))
        self.assert_one_problem("ZONE_SMALL_TOWN", stage_check.ENCOUNTERS, "the header names ENCOUNTERS_SMALL_TOWN")

    def test_a_zone_outside_any_stage_with_the_gates_news_board_fails(self):
        self.edit("res/field/zone_gimmicks/zone_gimmicks.json",
                  lambda data: data["zones"].append({"zone": "ZONE_ROUTE_1", "gimmick": 12}))
        self.assert_one_problem("ZONE_ROUTE_1", stage_check.GIMMICK,
                                "gimmick 12, the gate's news board, which scrolls vanilla news")

    def test_a_zone_of_a_stage_with_join_avenues_gimmicks_fails(self):
        self.edit("res/field/zone_gimmicks/zone_gimmicks.json",
                  lambda data: data["zones"].extend([{"zone": "ZONE_SMALL_TOWN_HOUSE", "gimmick": 33},
                                                     {"zone": "ZONE_SMALL_TOWN_GATE", "gimmick": 34}]))
        problems = self.problems()
        self.assertEqual([problem[:2] for problem in problems], [("ZONE_SMALL_TOWN_HOUSE", stage_check.GIMMICK),
                                                                 ("ZONE_SMALL_TOWN_GATE", stage_check.GIMMICK)])
        self.assertIn("gimmick 33, Join Avenue's", problems[0][2])
        self.assertIn("gimmick 34, Join Avenue's", problems[1][2])

    def test_zones_outside_any_stage_are_reported_after_the_stages_under_their_own_name(self):
        self.edit("res/field/zones/route_1.json", lambda data: data.update(encounters="ENCOUNTERS_ROUTE_1"))
        self.edit("res/field/zones/small_town.json", lambda data: data.update(text="SCRIPT_TEXT_SMALL_TOWN"))
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(stage_check.run(self.root), 1)
        self.assertEqual(output.getvalue().splitlines(), [
            "Small Town, ZONE_SMALL_TOWN:",
            "    vanilla text bank: the header names SCRIPT_TEXT_SMALL_TOWN, not SCRIPT_TEXT_GAUNTLET_SMALL_TOWN",
            "Outside any stage, ZONE_ROUTE_1:",
            "    encounter table: the header names ENCOUNTERS_ROUTE_1, whose wild Pokémon would appear",
            "2 problems in 2 zones",
        ])

    def write_departure(self, reserve, change="    MapChangeCore ZONE_SMALL_TOWN, 4, 0, 3, 1\n"):
        """Makes Route 1's ferry a departure for Small Town, which reserves the script reserve and then changes the map
        by the line change, and gives Small Town an arrival script"""
        path = self.root / "res/field/scripts/gauntlet_small_town.s"
        path.write_text(path.read_text().replace("    ScriptEntriesEnd",
                                                 "    ScriptEntry GauntletSmallTown_Event_Arrive\n    ScriptEntriesEnd"))
        (self.root / "res/field/scripts/gauntlet_route_1.s").write_text(
            "    ScriptEntry GauntletRoute1_Npc_Ferry\n    ScriptEntriesEnd\n\nGauntletRoute1_Npc_Ferry:\n"
            f"    FadeWait\n    RTReserveScript {reserve}\n{change}    FinishAllEvents\n    VMHalt\n")

    def test_a_departure_reserving_a_script_of_the_zone_it_changes_to_passes(self):
        self.write_departure("SCRIPT_ID(GauntletSmallTown_Event_Arrive)")
        self.assertEqual(self.problems(), [])

    def test_a_departure_reserving_a_script_that_the_zone_it_changes_to_does_not_have_fails(self):
        self.write_departure("SCRIPT_ID(GauntletRoute1_Npc_Ferry)")
        self.assert_one_problem("ZONE_ROUTE_1", stage_check.RESERVED_SCRIPT,
                                "GauntletRoute1_Npc_Ferry reserves GauntletRoute1_Npc_Ferry, which is no entry of "
                                "gauntlet_small_town.s, the file of ZONE_SMALL_TOWN, where its map change leads")

    def test_a_departure_reserving_a_script_by_number_fails(self):
        self.write_departure("1")
        self.assert_one_problem("ZONE_ROUTE_1", stage_check.RESERVED_SCRIPT,
                                "GauntletRoute1_Npc_Ferry reserves script 1, not a script by its label")

    def test_a_reserved_script_with_no_map_change_after_it_fails(self):
        self.write_departure("SCRIPT_ID(GauntletSmallTown_Event_Arrive)", change="")
        self.assert_one_problem("ZONE_ROUTE_1", stage_check.RESERVED_SCRIPT,
                                "GauntletRoute1_Npc_Ferry reserves GauntletSmallTown_Event_Arrive, and no map change "
                                "to a zone follows it")

    def start_by_number(self, numbers):
        """Makes the engine start Route 1's scripts by the numbers given, as a gimmick's C does"""
        patch = mock.patch.dict(stage_check.STARTED_BY_NUMBER,
                                {"ZONE_ROUTE_1": {number: f"ride {number}" for number in numbers}}, clear=True)
        patch.start()
        self.addCleanup(patch.stop)

    def test_a_zone_with_an_entry_at_every_number_the_engine_starts_passes(self):
        self.start_by_number([1])
        self.assertEqual(self.problems(), [])

    def test_a_zone_without_an_entry_at_a_number_the_engine_starts_fails(self):
        self.start_by_number([1, 3])
        self.assert_one_problem("ZONE_ROUTE_1", stage_check.STARTED_SCRIPT,
                                "the engine starts script 3 of gauntlet_route_1.s (ride 3), which has 1 entry")

    def test_a_zone_whose_gauntlet_script_file_is_missing_fails_at_every_number_the_engine_starts(self):
        self.start_by_number([1, 2])
        (self.root / "res/field/scripts/gauntlet_route_1.s").unlink()
        self.assertEqual([problem[1:] for problem in self.problems()], [
            (stage_check.STARTED_SCRIPT, "the engine starts script 1 of gauntlet_route_1.s (ride 1), which has no entry"),
            (stage_check.STARTED_SCRIPT, "the engine starts script 2 of gauntlet_route_1.s (ride 2), which has no entry"),
        ])

    def test_the_engine_starts_castelias_gym_and_nimbasas_roller_coaster_scripts_by_number(self):
        self.assertEqual({zone: sorted(numbers) for zone, numbers in stage_check.STARTED_BY_NUMBER.items()}, {
            "ZONE_CASTELIA_CITY_GYM": [1, 2, 3, 4, 5],
            "ZONE_CASTELIA_CITY_GYM_2": [1, 2],
            "ZONE_NIMBASA_CITY_17": [6, 7, 10, 11, 12],
        })

    def test_a_stage_definition_without_an_exit_is_refused(self):
        self.edit("res/gauntlet/stages/small_town.json", lambda data: data.pop("exit"))
        with self.assertRaisesRegex(stage_check.DataError, "small_town.json: exit is missing"):
            stage_check.check(self.root)[0]


if __name__ == "__main__":
    unittest.main()
