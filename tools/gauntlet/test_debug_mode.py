"""Debug mode's way in: the Debug island that a Debug mode game starts on, the setup that such a game gets in place of
the new game's, and Gauntlet's C that chooses between the two (src/gauntlet/gauntlet_debug_mode.c), compiled for this
computer with clang and asked with the save stubbed. The built-script part needs a build (`ninja`) and skips without
one.

    .venv/bin/python -m unittest tools.gauntlet.test_debug_mode

The question itself, which the intro asks before the gender selector, is a table of the intro's commands in C, which
only the emulator shows. That the normal new game did not move is what test_new_game_start, test_recruitment_scene
and test_briefing_scene check, unedited.
"""
import csv
import json
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from tools.data.datajson import value
from tools.data.town_map_data import read_places
from tools.script.field_script import ScriptFile, load_commands, script_header

ROOT = Path(__file__).resolve().parents[2]
ISLAND = "ZONE_DEBUG_ISLAND"
HEADER = ROOT / "res/field/zones/debug_island.json"
EVENTS = ROOT / "res/field/events/debug_island.json"
OUT_OF_REACH = ROOT / "res/gauntlet/out_of_reach.json"
NEW_GAME_SCRIPT = ROOT / "build/b2_us/res/field/scripts/global_new_game.bin"
FILES = ROOT / "build/b2_us/files"
DEBUG_MODE_C = ROOT / "src/gauntlet/gauntlet_debug_mode.c"
GENERATED = ROOT / "build/include/generated"
CONSTANTS = ROOT / "include/constants"

# The game's zones, which the engine counts, 615 being its "no zone"
ZONE_COUNT = 615
# The island's ground: one map of 32 by 32 tiles, of which the middle 16 by 16 are the island and the rest blocks
MAP_TILES = 32
ISLAND_TILES = range(8, 24)
# The camera boundary of a zone with none (zone.schema.json)
NO_CAMERA_BOUND = 65535
# The tile class and flag that make a tile block the player (field/map/map_attribute.h)
TILE_CLASS_NONE = 0xFF
TILE_FLAG_COLLISION = 0x1
# The global new game scripts' first ID (script_system.c's table): a script ID less this is an entry of the file
NEW_GAME_SCRIPT_FIRST_ID = 9600
STARTERS = ["SPECIES_SNIVY", "SPECIES_TEPIG", "SPECIES_OSHAWOTT"]
MONEY = 3000


def read_json(path: Path) -> dict:
    return json.loads(path.read_text())


def defines(header: str) -> dict[str, str]:
    return dict(re.findall(r"^#define (\w+) (\S+)$", (CONSTANTS / header).read_text(), re.MULTILINE))


class TheIsland(unittest.TestCase):
    """The Debug island's zone, from its header and events: a repurposed placeholder, so the game keeps its zones"""

    @classmethod
    def setUpClass(cls):
        cls.header = read_json(HEADER)

    def test_the_game_keeps_its_615_zones(self):
        zones = [line for line in (ROOT / "generated/zones.txt").read_text().splitlines()
                 if line and not line.startswith("#")]
        self.assertEqual(len(zones), ZONE_COUNT)
        self.assertIn(ISLAND, [line.split()[0] for line in zones])

    def test_the_ground_is_one_flat_plane_walkable_on_its_middle_16_by_16_tiles(self):
        matrix = read_json(ROOT / "res/field/matrices" / (self.header["matrix"].removeprefix("MAP_MATRIX_").lower()
                                                           + ".json"))
        self.assertEqual(len(matrix["maps"]), 1)
        self.assertEqual(len(matrix["maps"][0]), 1)
        model = ROOT / "res/field/maps/models" / matrix["maps"][0][0].removeprefix("MAP_MODEL_").lower()
        with (model / "terrain_0.csv").open() as file:
            tiles = list(csv.DictReader(file))
        self.assertEqual({(int(t["x"]), int(t["z"])) for t in tiles},
                         {(x, z) for x in range(MAP_TILES) for z in range(MAP_TILES)})
        self.assertEqual(len({(t["shape"], t["slope"], t["offset"]) for t in tiles}), 1, "the ground is flat")
        for tile in tiles:
            tile_type = int(tile["tile_type"])
            self.assertNotEqual(tile_type & 0xFFFF, TILE_CLASS_NONE)
            on_island = int(tile["x"]) in ISLAND_TILES and int(tile["z"]) in ISLAND_TILES
            self.assertEqual(not (tile_type >> 16) & TILE_FLAG_COLLISION, on_island,
                             "the middle 16 by 16 tiles are walkable and the rest blocks")
        # The plane's own texture set is the one the area draws with
        area = read_json(ROOT / "res/field/areas" / (self.header["area"].removeprefix("AREA_").lower() + ".json"))
        self.assertTrue(area["exterior"], "an outdoor area, lit by the time of day")
        self.assertEqual(area["texture_set"], read_json(model / "data.json")["texture_preview"])

    def test_the_header_lets_the_player_fly_with_no_camera_bounds(self):
        self.assertTrue(self.header["fly_from"])
        self.assertEqual(self.header["cam_bound"], NO_CAMERA_BOUND)
        self.assertIsNone(self.header["encounters"])
        self.assertEqual(self.header["parent"], ISLAND)
        self.assertEqual((self.header["scripts"], self.header["text"]),
                         ("SCRIPTS_GAUNTLET_DEBUG_ISLAND", "SCRIPT_TEXT_GAUNTLET_DEBUG_ISLAND"))

    def test_the_place_is_named_debug_island(self):
        self.assertEqual(self.header["place"], "PLACE_DEBUG_ISLAND")
        self.assertEqual(read_json(ROOT / "res/field/places/debug_island.json")["name"], "Debug Island")

    def test_the_music_is_a_calm_route_s(self):
        self.assertEqual(self.header["bgm"], read_json(ROOT / "res/field/zones/route_1.json")["bgm"])

    def test_the_island_has_no_events(self):
        events = read_json(EVENTS)
        for kind in ("bg_events", "npcs", "warps", "triggers", "init_scripts"):
            self.assertEqual(events[kind], [], kind)

    def test_the_start_is_on_the_island(self):
        start = defines("gauntlet_debug_mode.h")
        self.assertIn(int(start["DEBUG_ISLAND_START_X"]), ISLAND_TILES)
        self.assertIn(int(start["DEBUG_ISLAND_START_Z"]), ISLAND_TILES)

    def test_the_island_is_out_of_reach_in_a_group_of_its_own(self):
        groups = [group for group in read_json(OUT_OF_REACH)["groups"] if ISLAND in group["zones"]]
        self.assertEqual(len(groups), 1)
        self.assertEqual(groups[0]["zones"], [ISLAND])
        self.assertIn("Debug island", groups[0]["reason"])
        self.assertIn("Debug mode", groups[0]["reason"])

    def test_no_fly_destination_is_the_island(self):
        if not (FILES / "a/0/8/5").exists():
            self.skipTest("needs a build of the Black 2 ROM")
        self.assertNotIn(value(ISLAND, "the test"), [place[0] for place in read_places(FILES)])


# Prints, for each line of input `flag`, what Gauntlet's C chooses with the Debug mode flag so: the setup script and
# the spawn. Then prints the flag that GauntletDebugMode_Start sets
DEBUG_MODE_DRIVER = r"""
#include <stdio.h>
#include "constants/flags.h"
#include "gauntlet/gauntlet_debug_mode.h"
#include "system/game/game_event_work.h"
#include "system/save_data/save_data_save_control.h"
#include "system/zone/zone_data.h"

static int flags[0x10000];

BOOL EventWork_FlagGet(EventWork *eventWork, u16 flag) {
    (void)eventWork;
    return flags[flag];
}

void EventWork_FlagSet(EventWork *eventWork, u16 flag) {
    (void)eventWork;
    flags[flag] = 1;
}

SaveControl *SaveControl_GetInstance(void) {
    return NULL;
}

EventWork *getConstDataBlock(SaveControl *save) {
    (void)save;
    return NULL;
}

u16 ConvDirectionToWarpDirection(u16 direction) {
    return direction;
}

void CreateZoneChangeData(ZoneSpawnInfo *spawn, u32 zoneId, s16 warpDirection, s32 x, s32 y, s32 z) {
    printf("zone %u %d %d %d %d\n", zoneId, warpDirection, x / 0x10000, y, z / 0x10000);
    (void)spawn;
}

void LoadAspertiaCitySpawnInfo(ZoneSpawnInfo *spawn) {
    printf("bedroom\n");
    (void)spawn;
}

int main(void) {
    int flag;
    ZoneSpawnInfo spawn;
    int i;

    while (scanf("%d", &flag) == 1) {
        flags[EVENT_FLAG_GAUNTLET_DEBUG_MODE] = flag;
        printf("script %d\n", GauntletDebugMode_NewGameSetupScript());
        GauntletDebugMode_LoadNewGameSpawn(&spawn);
    }
    for (i = 0; i < 0x10000; i++) {
        flags[i] = 0;
    }
    GauntletDebugMode_Start(NULL);
    for (i = 0; i < 0x10000; i++) {
        if (flags[i]) {
            printf("set %d\n", i);
        }
    }
    return 0;
}
"""


@unittest.skipUnless(shutil.which("clang"), "needs clang")
@unittest.skipUnless((GENERATED / "constants/flags.h").exists(), "needs the generated headers of a build")
class TheChoice(unittest.TestCase):
    """Gauntlet's C chooses a Debug mode game's setup and spawn by the saved Debug mode flag, which it sets once"""

    @classmethod
    def setUpClass(cls):
        cls.directory = tempfile.TemporaryDirectory()
        build = Path(cls.directory.name)
        (build / "driver.c").write_text(DEBUG_MODE_DRIVER)
        program = build / "driver"
        includes = [arg for d in ("include", "lib/nitro/include", "lib/nnsys/include", GENERATED)
                    for arg in ("-iquote", ROOT / d)]
        result = subprocess.run(["clang", "-std=c99", "-Wno-macro-redefined", *includes, "-o", program,
                                 build / "driver.c", DEBUG_MODE_C], capture_output=True, text=True)
        if result.returncode != 0:
            raise RuntimeError(f"compiling Debug mode failed:\n{result.stderr}")
        output = subprocess.run([str(program)], input="0\n1\n", capture_output=True, text=True, check=True)
        cls.lines = output.stdout.splitlines()

    @classmethod
    def tearDownClass(cls):
        cls.directory.cleanup()

    def test_a_normal_game_starts_in_the_bedroom_with_the_new_game_s_setup(self):
        self.assertEqual(self.lines[0], f"script {NEW_GAME_SCRIPT_FIRST_ID}")
        self.assertEqual(self.lines[1], "bedroom")

    def test_a_debug_mode_game_starts_on_the_island_with_a_setup_of_its_own(self):
        start = defines("gauntlet_debug_mode.h")
        directions = defines("directions.h")
        self.assertNotEqual(self.lines[2], f"script {NEW_GAME_SCRIPT_FIRST_ID}")
        self.assertTrue(self.lines[2].startswith("script "))
        zone, direction, x, y, z = map(int, self.lines[3].split()[1:])
        self.assertEqual(zone, value(ISLAND, "the test"))
        self.assertEqual(direction, int(directions[start["DEBUG_ISLAND_START_DIRECTION"]], 0))
        self.assertEqual((x, y, z), (int(start["DEBUG_ISLAND_START_X"]), 0, int(start["DEBUG_ISLAND_START_Z"])))

    def test_starting_debug_mode_sets_only_the_debug_mode_flag(self):
        self.assertEqual(self.lines[4:], [f"set {value('EVENT_FLAG_GAUNTLET_DEBUG_MODE', 'the test')}"])

    def test_the_debug_mode_flag_is_saved(self):
        # Flags below 0x64 are the zone's own, cleared on every map change (FieldScript_ResetMapLocalEvents)
        self.assertGreaterEqual(value("EVENT_FLAG_GAUNTLET_DEBUG_MODE", "the test"), 0x64)
        self.assertLess(value("EVENT_FLAG_GAUNTLET_DEBUG_MODE", "the test"), 0x4000)

    @unittest.skipUnless(NEW_GAME_SCRIPT.exists(), "needs a build of the Black 2 ROM")
    def test_the_debug_setup_is_an_entry_of_the_new_game_scripts(self):
        entries, _, _ = script_header(NEW_GAME_SCRIPT.read_bytes())
        self.assertIn(int(self.lines[2].split()[1]) - NEW_GAME_SCRIPT_FIRST_ID, range(len(entries)))


def traced(entry: int) -> list[tuple[str, list[int]]]:
    """The commands that an entry of the global new game scripts runs, following its calls"""
    data = NEW_GAME_SCRIPT.read_bytes()
    base, _, _, _ = load_commands()
    entries, _, _ = script_header(data)
    script = ScriptFile(data, base, None)
    script.trace([entries[entry]])
    return [(command.name, args) for _, (command, args, _) in sorted(script.instructions.items())]


def debug_setup_entry() -> int:
    """The entry of the global new game scripts that Gauntlet's C runs for a Debug mode game, by its label's position
    in the file's entry table"""
    source = (ROOT / "res/field/scripts/global_new_game.s").read_text()
    labels = re.findall(r"^\s*ScriptEntry (\w+)$", source, re.MULTILINE)
    return labels.index("NewGame_Global_DebugModeStart")


@unittest.skipUnless(NEW_GAME_SCRIPT.exists() and (FILES / "a/0/8/5").exists(), "needs a build of the Black 2 ROM")
class TheDebugSetup(unittest.TestCase):
    """What a Debug mode game's setup gives, read back from the built new-game scripts"""

    @classmethod
    def setUpClass(cls):
        cls.commands = traced(debug_setup_entry())
        cls.normal = traced(0)

    def run_of(self, name: str, commands=None) -> list[list[int]]:
        return [args for command, args in (commands or self.commands) if command == name]

    def works_set(self, commands=None) -> dict[int, int]:
        return {work: number for work, number in self.run_of("WorkSetConst", commands)}

    def test_both_scenes_are_left_in_their_end_state(self):
        recruitment, briefing = defines("gauntlet_recruitment_scene.h"), defines("gauntlet_briefing_scene.h")
        works = self.works_set()
        self.assertIn(works[value("EVENT_WORK_GAUNTLET_RECRUITMENT_SCENE", "the test")],
                      (int(recruitment["RECRUITMENT_SCENE_WENT_WILLINGLY"]),
                       int(recruitment["RECRUITMENT_SCENE_TAKEN_BY_FORCE"])))
        self.assertEqual(works[value("EVENT_WORK_GAUNTLET_BRIEFING_SCENE", "the test")],
                         int(briefing["BRIEFING_SCENE_PLAYED"]))
        set_flags = {args[0] for args in self.run_of("FlagSet")}
        for flag in ("MOM", "DAD", "HOUSE_MUSHARNA"):
            self.assertIn(value(f"EVENT_FLAG_GAUNTLET_HIDE_RECRUITMENT_SCENE_{flag}", "the test"), set_flags)

    def test_it_shares_the_new_game_s_money_shoes_menu_and_fly_destinations(self):
        self.assertEqual(self.run_of("MoneyAdd"), [[MONEY]])
        self.assertEqual(len(self.run_of("GiveRunningShoes")), 1)
        normal_flags = {args[0] for args in self.run_of("FlagSet", self.normal)}
        set_flags = {args[0] for args in self.run_of("FlagSet")}
        self.assertLessEqual(normal_flags, set_flags, "every flag the new game sets")
        self.assertIn(value("EVENT_FLAG_FIELD_MENU_HAS_POKEMON", "the test"), set_flags)

    def test_it_gives_the_placeholder_party_and_no_other_pokemon(self):
        # Until ticket 02 builds the debug party in C
        added = [(args[1], args[2], args[3]) for args in self.run_of("PokemonPartyAdd")]
        self.assertEqual(added, [(value(species, "the test"), 0, 5) for species in STARTERS])
        self.assertEqual(self.run_of("PokemonPartyLearnMove"), self.run_of("PokemonPartyLearnMove", self.normal))

    def test_no_script_sets_the_debug_mode_flag(self):
        # Only Gauntlet's C sets it, when a Debug mode game starts, so a normal game never has it
        flag = value("EVENT_FLAG_GAUNTLET_DEBUG_MODE", "the test")
        for commands in (self.commands, self.normal):
            for name in ("FlagSet", "FlagReset"):
                self.assertNotIn([flag], [args[:1] for args in self.run_of(name, commands)])


if __name__ == "__main__":
    unittest.main()
