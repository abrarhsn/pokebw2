"""reachability_check.py on small made-up trees: a zone reached by each way alone, a zone reached by nothing, and the
out-of-reach list.

    .venv/bin/python -m unittest tools.gauntlet.test_reachability_check
"""
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from tools.gauntlet import reachability_check
from tools.gauntlet.zones import zone_stem

# A made-up game: a new game starts in Aspertia City, as the real one does. Each test adds the zones it needs; a zone
# that nothing leads to is out of reach.
START = "ZONE_ASPERTIA_CITY"


def warp(zone, number=0):
    return {"zone": zone, "warp": number}


class ReachabilityTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.zone(START, place="PLACE_ASPERTIA_CITY")
        self.write("res/gauntlet/out_of_reach.json", {"groups": []})
        self.script("global_new_game.s", "")

    def write(self, relative, data):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data))

    def script(self, name, text):
        path = self.root / "res/field/scripts" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def zone(self, zone, warps=(), place="PLACE_NOWHERE", fly_from=False, bg_events=()):
        """A zone's header and events, with its own empty Gauntlet script file"""
        stem = zone_stem(zone)
        self.write(f"res/field/zones/{stem}.json", {"place": place, "fly_from": fly_from})
        self.write(f"res/field/events/{stem}.json", {"bg_events": list(bg_events), "npcs": [], "warps": list(warps),
                                                     "triggers": [], "init_scripts": []})
        self.script(f"gauntlet_{stem}.s", "    ScriptEntriesEnd\n")

    def unreachable(self):
        return reachability_check.check(self.root).unreachable

    def test_a_zone_led_to_by_a_warp_is_reached(self):
        self.zone(START, [warp("ZONE_HOUSE")])
        self.zone("ZONE_HOUSE")
        self.assertEqual(self.unreachable(), [])

    def test_a_zone_across_a_border_of_the_matrix_is_reached(self):
        # Route 1's cell is beside Aspertia's; the cave's touches only a corner of Route 1's and Lake's is past a gap,
        # so the engine crosses into neither
        self.zone("ZONE_ROUTE_1")
        self.zone("ZONE_CAVE")
        self.zone("ZONE_LAKE")
        self.write("res/field/matrices/overworld.json", {
            "maps": [["MAP_A", "MAP_B", None], ["MAP_C", None, "MAP_D"]],
            "zones": [[START, "ZONE_ROUTE_1", None], [None, None, "ZONE_CAVE"], [None, None, None],
                      ["ZONE_LAKE", None, None]]})
        self.assertEqual(self.unreachable(), ["ZONE_CAVE", "ZONE_LAKE"])

    def test_a_border_into_the_filler_map_of_trees_is_not_crossed(self):
        # Route 10's cell is beside Aspertia's, but its map is the filler of trees, whose every tile is a wall
        self.zone("ZONE_ROUTE_10")
        self.write("res/field/matrices/overworld.json", {
            "maps": [["MAP_A", "MAP_MODEL_OVERWORLD_2_MAP_OUTTREE"]],
            "zones": [[START, "ZONE_ROUTE_10"]]})
        self.assertEqual(self.unreachable(), ["ZONE_ROUTE_10"])

    def test_the_day_cares_warp_is_not_followed_as_gauntlets_c_skips_it(self):
        # Route 3's door into the Day Care is closed in the game (IsWarpIntoDayCare), and the warp back out still leads
        self.zone(START, [warp("ZONE_ROUTE_3")])
        self.zone("ZONE_ROUTE_3", [warp(START), warp("ZONE_ROUTE_3_3")])
        self.zone("ZONE_ROUTE_3_3", [warp("ZONE_ROUTE_3", 1)])
        self.assertEqual(self.unreachable(), ["ZONE_ROUTE_3_3"])

    def test_a_zone_a_gauntlet_script_changes_the_map_to_is_reached(self):
        # The ferry's departure, in Aspertia's Gauntlet script file, takes the player to the dock. The vanilla script
        # file's map change to the island is out of play
        self.zone("ZONE_DOCK")
        self.zone("ZONE_ISLAND")
        self.script("gauntlet_aspertia_city.s", "    ScriptEntry GauntletAspertiaCity_Npc_Ferry\n"
                                                "    ScriptEntriesEnd\n"
                                                "GauntletAspertiaCity_Npc_Ferry:\n"
                                                "    RTReserveScript GauntletDock_Event_FadeIn\n"
                                                "    MapChangeCore ZONE_DOCK, 6, 0, 5, 0\n"
                                                "    VMHalt\n")
        self.script("aspertia_city.s", "    MapChangeCore ZONE_ISLAND, 6, 0, 5, 0\n")
        self.assertEqual(self.unreachable(), ["ZONE_ISLAND"])

    def fly_place(self, zone, flag, shown_by=None):
        self.write(f"res/town_map/{zone_stem(zone)}.json",
                   {"zone": zone, "fly": True, "arrival_flag": flag, "shown_by": shown_by})

    def test_a_fly_destination_that_a_new_game_unlocks_is_reached(self):
        # A new game arrives at the town, so it can be flown to from Aspertia. It does not arrive at the city, and the
        # tower's place is hidden until a flag the new game does not set
        self.zone(START, place="PLACE_ASPERTIA_CITY", fly_from=True)
        for zone in ("ZONE_TOWN", "ZONE_CITY", "ZONE_TOWER"):
            self.zone(zone)
        self.fly_place("ZONE_TOWN", "EVENT_FLAG_ARRIVED_TOWN")
        self.fly_place("ZONE_CITY", "EVENT_FLAG_ARRIVED_CITY")
        self.fly_place("ZONE_TOWER", "EVENT_FLAG_ARRIVED_TOWER", shown_by="TOWNMAP_FLAG_TOWER_VISITED")
        self.script("global_new_game.s", "    FlagSet EVENT_FLAG_ARRIVED_TOWN\n    FlagSet EVENT_FLAG_ARRIVED_TOWER\n")
        self.assertEqual(self.unreachable(), ["ZONE_CITY", "ZONE_TOWER"])

    def test_fly_needs_a_zone_it_can_be_used_from(self):
        self.zone("ZONE_TOWN")
        self.fly_place("ZONE_TOWN", "EVENT_FLAG_ARRIVED_TOWN")
        self.script("global_new_game.s", "    FlagSet EVENT_FLAG_ARRIVED_TOWN\n")
        self.assertEqual(self.unreachable(), ["ZONE_TOWN"])

    def gauntlet_script(self, zone, *lines):
        self.script(f"gauntlet_{zone_stem(zone)}.s",
                    "    ScriptEntriesEnd\n" + "".join(f"    {line}\n" for line in lines))

    def test_a_building_elevator_takes_the_player_to_every_floor_of_its_set(self):
        # The tower's floors share Castelia's elevator set 1, whose panels have two scripts; the office's is set 2
        self.zone(START, [warp("ZONE_TOWER")])
        self.zone("ZONE_TOWER", bg_events=[{"script": "Elevator_Global_CasteliaTable1"}])
        self.zone("ZONE_TOWER_2", bg_events=[{"script": "Elevator_Global_CasteliaMenu1"}])
        self.zone("ZONE_OFFICE", bg_events=[{"script": "Elevator_Global_CasteliaTable2"}])
        self.assertEqual(self.unreachable(), ["ZONE_OFFICE"])

    def test_a_hidden_grotto_entrance_leads_into_the_grotto(self):
        self.zone(START, bg_events=[{"script": "ExamineFlag_Global_Hollow01"}])
        self.zone("ZONE_HIDDEN_GROTTO")
        self.assertEqual(self.unreachable(), [])

    def test_dive_takes_the_player_from_undella_bay_to_the_abyssal_ruins(self):
        self.zone(START, [warp("ZONE_UNDELLA_BAY")])
        for zone in ("ZONE_UNDELLA_BAY", "ZONE_ABYSSAL_RUINS", "ZONE_ABYSSAL_RUINS_4"):
            self.zone(zone)
        self.assertEqual(self.unreachable(), [])

    def test_the_commands_whose_destination_the_engine_fixes_are_read(self):
        # The League's statue lift goes to the champion's room, a grotto's entrance into the grotto, and diving out
        # back to Undella Bay
        for zone in ("ZONE_POKEMON_LEAGUE_3", "ZONE_HIDDEN_GROTTO", "ZONE_UNDELLA_BAY"):
            self.zone(zone)
        self.gauntlet_script(START, "CallLeagueLiftWarp", "HiddenHollowCallWarpIn 1", "CallDiving 1")
        self.assertEqual(self.unreachable(), [])

    def test_a_map_change_the_check_cannot_follow_is_reported(self):
        self.gauntlet_script(START, "MapChangeWarp 0x8000, 15, 70, 0", "ElevatorChangeMap 0x8010",
                             "MapChangeCore ZONE_ASPERTIA_CITY, 1, 0, 1, 0")
        result = reachability_check.check(self.root)
        self.assertEqual(result.unread, [("res/field/scripts/gauntlet_aspertia_city.s", 2,
                                          "MapChangeWarp 0x8000, 15, 70, 0"),
                                         ("res/field/scripts/gauntlet_aspertia_city.s", 3,
                                          "ElevatorChangeMap 0x8010")])

    def test_a_trip_can_be_checked_from_another_zone_and_without_fly(self):
        # The ferry sails from Aspertia to the dock and back; the town can be flown to and has a warp to the dock. From
        # the dock without Fly, only the way back reaches Aspertia, and nothing reaches the town
        self.zone(START, fly_from=True)
        self.zone("ZONE_DOCK", fly_from=True)
        self.zone("ZONE_TOWN", [warp("ZONE_DOCK")])
        self.fly_place("ZONE_TOWN", "EVENT_FLAG_ARRIVED_TOWN")
        self.script("global_new_game.s", "    FlagSet EVENT_FLAG_ARRIVED_TOWN\n")
        self.gauntlet_script(START, "MapChangeCore ZONE_DOCK, 6, 0, 5, 0")
        self.gauntlet_script("ZONE_DOCK", "MapChangeCore ZONE_ASPERTIA_CITY, 6, 0, 5, 0")
        self.assertEqual(reachability_check.check(self.root, start="ZONE_DOCK", fly=False).unreachable, ["ZONE_TOWN"])
        self.assertEqual(reachability_check.check(self.root, start="ZONE_DOCK").unreachable, [])
        self.assertEqual(self.run_check(["ZONE_ASPERTIA_CITY"], start="ZONE_DOCK", fly=False), (0, (
            "ZONE_ASPERTIA_CITY: ZONE_DOCK --MapChangeCore in res/field/scripts/gauntlet_dock.s:2-> "
            "ZONE_ASPERTIA_CITY\n")))

    def test_a_hidden_grottos_way_out_leads_back_to_the_entrances(self):
        self.zone("ZONE_ROUTE_2", [warp(START)], bg_events=[{"script": "ExamineFlag_Global_Route2"}])
        self.zone("ZONE_HIDDEN_GROTTO")
        self.gauntlet_script("ZONE_HIDDEN_GROTTO", "HiddenHollowCallWarpOut")
        self.assertEqual(reachability_check.check(self.root, start="ZONE_HIDDEN_GROTTO").unreachable, [])

    def test_a_zone_led_to_by_nothing_is_out_of_reach(self):
        self.zone("ZONE_HOUSE", [warp(START)])
        self.assertEqual(self.unreachable(), ["ZONE_HOUSE"])

    def run_check(self, zones=None, **options):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = reachability_check.run(self.root, zones, **options)
        return code, output.getvalue()

    def test_the_zones_out_of_reach_are_printed_by_place_and_fail(self):
        self.zone("ZONE_TOWER", place="PLACE_TOWER")
        self.zone("ZONE_TOWER_2", place="PLACE_TOWER")
        self.zone("ZONE_CAVE", place="PLACE_CAVE")
        self.assertEqual(self.run_check(), (1, "Out of reach from ZONE_ASPERTIA_CITY, by place:\n"
                                         "PLACE_CAVE:\n"
                                         "    ZONE_CAVE\n"
                                         "PLACE_TOWER:\n"
                                         "    ZONE_TOWER\n"
                                         "    ZONE_TOWER_2\n"
                                         "3 zones out of reach in 2 places, 0 listed but reached, "
                                         "0 map changes not read\n"))

    def test_a_tree_with_every_zone_reached_or_listed_passes(self):
        self.zone(START, [warp("ZONE_HOUSE")])
        self.zone("ZONE_HOUSE")
        self.zone("ZONE_STAGE")
        self.out_of_reach("ZONE_STAGE")
        self.assertEqual(self.run_check(), (0, "Every zone can be reached or is on the out-of-reach list "
                                         "(3 zones: 2 reached, 1 listed)\n"))

    def test_a_tree_that_passes_in_the_build_writes_the_stamp_and_prints_nothing(self):
        self.zone(START, [warp("ZONE_HOUSE")])
        self.zone("ZONE_HOUSE")
        stamp = self.root / "build/reachability.ok"
        self.assertEqual(self.run_check(stamp=stamp), (0, ""))
        self.assertTrue(stamp.exists())

    def test_a_zone_out_of_reach_in_the_build_removes_the_stamp_and_is_printed(self):
        self.zone("ZONE_CAVE", place="PLACE_CAVE")
        stamp = self.root / "build/reachability.ok"
        stamp.parent.mkdir()
        stamp.touch()
        self.assertEqual(self.run_check(stamp=stamp), (1, "Out of reach from ZONE_ASPERTIA_CITY, by place:\n"
                                                         "PLACE_CAVE:\n"
                                                         "    ZONE_CAVE\n"
                                                         "1 zone out of reach in 1 place, 0 listed but reached, "
                                                         "0 map changes not read\n"))
        self.assertFalse(stamp.exists())

    def test_why_prints_the_way_to_each_zone(self):
        self.zone(START, [warp("ZONE_PORT")], fly_from=True)
        self.zone("ZONE_PORT")
        self.zone("ZONE_TOWN")
        self.zone("ZONE_ISLAND")
        self.zone("ZONE_STAGE")
        self.out_of_reach("ZONE_STAGE")
        self.fly_place("ZONE_TOWN", "EVENT_FLAG_ARRIVED_TOWN")
        self.script("global_new_game.s", "    FlagSet EVENT_FLAG_ARRIVED_TOWN\n")
        self.gauntlet_script("ZONE_TOWN", "MapChangeCore ZONE_ISLAND, 1, 0, 1, 0")
        self.assertEqual(self.run_check(["ZONE_ISLAND", "ZONE_PORT"]), (0, (
            "ZONE_ISLAND: ZONE_ASPERTIA_CITY --Fly-> ZONE_TOWN "
            "--MapChangeCore in res/field/scripts/gauntlet_town.s:2-> ZONE_ISLAND\n"
            "ZONE_PORT: ZONE_ASPERTIA_CITY --warps[0]-> ZONE_PORT\n")))
        self.assertEqual(self.run_check(["ZONE_STAGE"]),
                         (1, "ZONE_STAGE: out of reach, on the out-of-reach list: Rooms of one activity\n"))

    def out_of_reach(self, *zones):
        self.write("res/gauntlet/out_of_reach.json",
                   {"groups": [{"reason": "Rooms of one activity", "zones": list(zones)}]})

    def test_a_zone_on_the_out_of_reach_list_is_not_reported(self):
        self.zone("ZONE_HOUSE", [warp(START)])
        self.out_of_reach("ZONE_HOUSE")
        result = reachability_check.check(self.root)
        self.assertEqual((result.unreachable, result.listed_but_reached), ([], []))

    def test_a_name_on_the_out_of_reach_list_that_is_no_zone_or_is_there_twice_is_reported(self):
        self.zone("ZONE_HOUSE")
        self.write("res/gauntlet/out_of_reach.json", {"groups": [
            {"reason": "Rooms of one activity", "zones": ["ZONE_HOUSE", "ZONE_HOSUE"]},
            {"reason": "Unused", "zones": ["ZONE_HOUSE"]}]})
        code, output = self.run_check()
        self.assertEqual(code, 1)
        self.assertEqual(reachability_check.check(self.root).list_problems,
                         ["ZONE_HOSUE is not a zone (res/field/zones/hosue.json does not exist)",
                          "ZONE_HOUSE is listed twice"])

    def test_a_zone_on_the_out_of_reach_list_that_can_be_reached_is_reported(self):
        self.zone(START, [warp("ZONE_HOUSE")])
        self.zone("ZONE_HOUSE")
        self.out_of_reach("ZONE_HOUSE")
        result = reachability_check.check(self.root)
        self.assertEqual((result.unreachable, result.listed_but_reached), ([], ["ZONE_HOUSE"]))


if __name__ == "__main__":
    unittest.main()
