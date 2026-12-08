"""Debug mode's way in: the Debug island that a Debug mode game starts on, the setup that such a game gets in place of
the new game's, Gauntlet's C that chooses between the two (src/gauntlet/gauntlet_debug_mode.c), and the debug party
that Gauntlet's C builds from the table of sets (src/gauntlet/gauntlet_battle.c), compiled for this computer with clang
and asked with the save and the Pokémon functions stubbed. The built-script part needs a build (`ninja`) and skips
without one.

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
BATTLE_C = ROOT / "src/gauntlet/gauntlet_battle.c"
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

# The six sets, as the spec's table gives them (.scratch/debug-mode/spec.md), in the debug party's order: species,
# moves, item, ability, nature and EVs (HP, Atk, Def, SpA, SpD, Spe)
SETS = [
    ("ARCANINE", ["FLARE_BLITZ", "EXTREME_SPEED", "WILD_CHARGE", "CLOSE_COMBAT"], "LIFE_ORB", "INTIMIDATE", "ADAMANT",
     (72, 252, 0, 0, 8, 176)),
    ("NIDOKING", ["EARTH_POWER", "FIRE_BLAST", "ICE_BEAM", "SUBSTITUTE"], "LIFE_ORB", "SHEER_FORCE", "TIMID",
     (0, 0, 0, 252, 4, 252)),
    ("MILOTIC", ["SCALD", "RECOVER", "ICE_BEAM", "HAZE"], "LEFTOVERS", "MARVEL_SCALE", "BOLD", (248, 0, 252, 0, 0, 8)),
    ("FLYGON", ["OUTRAGE", "EARTHQUAKE", "U_TURN", "FIRE_PUNCH"], "CHOICE_SCARF", "LEVITATE", "JOLLY",
     (0, 252, 0, 0, 4, 252)),
    ("SNORLAX", ["CURSE", "BODY_SLAM", "EARTHQUAKE", "REST"], "LEFTOVERS", "THICK_FAT", "CAREFUL",
     (144, 0, 188, 0, 176, 0)),
    ("SABLEYE", ["RECOVER", "WILL_O_WISP", "TAUNT", "FOUL_PLAY"], "LEFTOVERS", "PRANKSTER", "CALM",
     (252, 0, 120, 0, 136, 0)),
]
SET_LEVEL = 50
EV_PARAMS = ["EV_HP", "EV_ATTACK", "EV_DEFENSE", "EV_SP_ATTACK", "EV_SP_DEFENSE", "EV_SPEED"]
# The moves used outside battle, of which the debug party knows Fly alone
FIELD_MOVES = ["CUT", "FLY", "SURF", "STRENGTH", "WATERFALL", "DIVE", "FLASH", "ROCK_SMASH", "ROCK_CLIMB", "DIG",
               "TELEPORT", "SWEET_SCENT", "MILK_DRINK", "SOFTBOILED"]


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

    def test_the_island_has_no_events_but_the_sparring_pokemon_and_the_move_maestro(self):
        # The six Sparring Pokémon and the Move Maestro are its NPCs, which test_sparring_pokemon and test_move_maestro
        # check
        events = read_json(EVENTS)
        for kind in ("bg_events", "warps", "triggers", "init_scripts"):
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


# The functions that Gauntlet's Debug mode and battle C call, stubbed: the save's flags in an array, and every change
# to a Pokémon printed, one line each, for the tests to replay
STUBS = r"""
#include <stdio.h>
#include <stdlib.h>
#include "constants/flags.h"
#include "constants/gauntlet_debug_mode.h"
#include "constants/vars.h"
#include "gauntlet/gauntlet_battle.h"
#include "gauntlet/gauntlet_debug_mode.h"
#include "pml/pml_met_data.h"
#include "pml/pml_pokemon_party.h"
#include "system/game/game_data.h"
#include "system/game/game_event_work.h"
#include "system/player/player_my_status.h"
#include "system/save_data/save_data_save_control.h"
#include "system/zone/zone_data.h"

// The player's trainer ID, which the debug party is given
#define PLAYER_ID 4321

static int flags[0x10000];

PartyPkm *PokemonParty_NewPkm(u16 species, u16 level, u64 trainerId, s32 ivs, u64 pid, HeapID heapId) {
    (void)heapId;
    printf("new %u %u %llu %d %d\n", species, level, (unsigned long long)trainerId, ivs, pid == PKM_PID_RANDOM);
    return malloc(1);
}

PartyPkm *PokemonParty_NewTempPkm(u16 species, u16 level, u64 trainerId, HeapID heapId) {
    return PokemonParty_NewPkm(species, level, trainerId, PKM_IVS_RANDOM, PKM_PID_RANDOM, heapId);
}

void PokemonParty_SetMove(PartyPkm *pkm, u16 move, u8 slot) {
    (void)pkm;
    printf("move %u %u\n", slot, move);
}

void PokemonParty_SetParam(PartyPkm *pkm, PkmField param, u32 value) {
    (void)pkm;
    printf("param %d %u\n", (int)param, (unsigned)value);
}

void PokemonParty_RecalcStats(PartyPkm *pkm) {
    (void)pkm;
    printf("recalc\n");
}

void PokemonParty_SetupMetData(PartyPkm *pkm, u32 kind, PlayerInfo *playerInfo, u32 placeName, HeapID heapId) {
    (void)pkm;
    (void)kind;
    (void)playerInfo;
    (void)placeName;
    (void)heapId;
    printf("met\n");
}

// The party that a battle's setup gives the opponent, which the stubs name apart (test_sparring_pokemon)
static PokemonParty *opponentParty;

void PokemonParty_Init(PokemonParty *party) {
    printf(party != NULL && party == opponentParty ? "party init opponent\n" : "party init\n");
}

BOOL PokemonParty_AddPkm(PokemonParty *party, PartyPkm *pkm) {
    (void)party;
    (void)pkm;
    printf("add\n");
    return TRUE;
}

void GFL_HeapFree(void *ptr) {
    free(ptr);
}

PlayerInfo *GetGameDataPlayerInfo(GameData *gameData) {
    (void)gameData;
    return NULL;
}

PokemonParty *GameData_GetParty(GameData *gameData) {
    (void)gameData;
    return NULL;
}

u32 getIDAsUInt(PlayerInfo *playerInfo) {
    (void)playerInfo;
    return PLAYER_ID;
}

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

// The set that a Sparring Pokémon's script leaves in its work for a battle's setup (test_sparring_pokemon)
static u16 sparringSet;

EventWork *GameData_GetEventWork(GameData *gameData) {
    (void)gameData;
    return NULL;
}

u16 *EventWork_GetWorkPtr(EventWork *eventWork, u16 work) {
    (void)eventWork;
    return work == EVENT_WORK_GAUNTLET_SPARRING_SET ? &sparringSet : NULL;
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

"""

# `driver choice` prints, for each line of input `flag`, what Gauntlet's C chooses with the Debug mode flag so: the
# setup script and the spawn, then the flag that GauntletDebugMode_Start sets. `driver sets` makes a Pokémon of each
# of the six sets for a trainer of ID 1234, and `driver party` gives a new game's party with the flag clear, then set
DEBUG_MODE_DRIVER = STUBS + r"""
static void Choice(void) {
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
}

static void Sets(void) {
    u32 set;

    for (set = 0; set < DEBUG_SET_COUNT; set++) {
        printf("set %u\n", (unsigned)set);
        GFL_HeapFree(GauntletBattle_NewDebugSetPkm(set, 1234, 0));
    }
}

static void Party(void) {
    flags[EVENT_FLAG_GAUNTLET_DEBUG_MODE] = 0;
    GauntletDebugMode_GiveNewGameParty(NULL);
    printf("debug mode\n");
    flags[EVENT_FLAG_GAUNTLET_DEBUG_MODE] = 1;
    GauntletDebugMode_GiveNewGameParty(NULL);
}

int main(int argc, char **argv) {
    if (argc != 2) {
        return 1;
    }
    switch (argv[1][0]) {
    case 'c':
        Choice();
        break;
    case 's':
        Sets();
        break;
    case 'p':
        Party();
        break;
    }
    return 0;
}
"""


class Driver:
    """Gauntlet's Debug mode and battle C, compiled with DEBUG_MODE_DRIVER for this computer"""

    def __init__(self):
        self.directory = tempfile.TemporaryDirectory()
        build = Path(self.directory.name)
        (build / "driver.c").write_text(DEBUG_MODE_DRIVER)
        self.program = build / "driver"
        includes = [arg for d in ("include", "lib/nitro/include", "lib/nnsys/include", GENERATED)
                    for arg in ("-iquote", ROOT / d)]
        # __thumb takes nitro/math.h's C inline in place of its ARM asm block, which clang can't compile
        result = subprocess.run(["clang", "-std=c99", "-Wno-macro-redefined", "-D__thumb", *includes, "-o", self.program,
                                 build / "driver.c", DEBUG_MODE_C, BATTLE_C], capture_output=True, text=True)
        if result.returncode != 0:
            raise RuntimeError(f"compiling Debug mode failed:\n{result.stderr}")

    def run(self, mode: str, given: str = "") -> list[str]:
        output = subprocess.run([str(self.program), mode], input=given, capture_output=True, text=True, check=True)
        return output.stdout.splitlines()

    def cleanup(self):
        self.directory.cleanup()


@unittest.skipUnless(shutil.which("clang"), "needs clang")
@unittest.skipUnless((GENERATED / "constants/flags.h").exists(), "needs the generated headers of a build")
class TheChoice(unittest.TestCase):
    """Gauntlet's C chooses a Debug mode game's setup and spawn by the saved Debug mode flag, which it sets once"""

    @classmethod
    def setUpClass(cls):
        cls.driver = Driver()
        cls.lines = cls.driver.run("choice", "0\n1\n")

    @classmethod
    def tearDownClass(cls):
        cls.driver.cleanup()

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

    def test_it_gives_no_pokemon_and_teaches_no_move(self):
        # Gauntlet's C builds the debug party (TheDebugParty), so the placeholder party is the normal game's alone
        self.assertEqual(self.run_of("PokemonPartyAdd"), [])
        self.assertEqual(self.run_of("PokemonPartyLearnMove"), [])
        self.assertNotEqual(self.run_of("PokemonPartyAdd", self.normal), [])

    def test_no_script_sets_the_debug_mode_flag(self):
        # Only Gauntlet's C sets it, when a Debug mode game starts, so a normal game never has it
        flag = value("EVENT_FLAG_GAUNTLET_DEBUG_MODE", "the test")
        for commands in (self.commands, self.normal):
            for name in ("FlagSet", "FlagReset"):
                self.assertNotIn([flag], [args[:1] for args in self.run_of(name, commands)])


def pokemon_param(name: str) -> int:
    return int(dict(re.findall(r"^#define PKM_PARAM_(\w+) (\S+)", (CONSTANTS / "pokemon.h").read_text(),
                               re.MULTILINE))[name], 0)


class Pokemon:
    """A Pokémon replayed from the driver's lines: how it was made, its moves by slot, its fields by param, and
    whether its stats were calculated after the last field that changes them"""

    def __init__(self, line: str):
        species, level, trainer_id, ivs, random_pid = map(int, line.split()[1:])
        self.species, self.level, self.trainer_id, self.ivs = species, level, trainer_id, ivs
        self.random_pid = bool(random_pid)
        self.moves = {}
        self.params = {}
        self.stats_current = True
        self.met = False
        self.added = False

    def apply(self, line: str):
        kind, *args = line.split()
        if kind == "move":
            self.moves[int(args[0])] = int(args[1])
        elif kind == "param":
            self.params[int(args[0])] = int(args[1])
            self.stats_current = False
        elif kind == "recalc":
            self.stats_current = True
        elif kind == "met":
            self.met = True
        elif kind == "add":
            self.added = True

    def move_list(self) -> list[int]:
        return [self.moves.get(slot) for slot in range(4)]


def replay(lines: list[str]) -> list[Pokemon]:
    made = []
    for line in lines:
        if line.startswith("new "):
            made.append(Pokemon(line))
        elif made and line.split()[0] in ("move", "param", "recalc", "met", "add"):
            made[-1].apply(line)
    return made


def species_data(species: str) -> dict:
    return read_json(ROOT / f"res/pokemon/{species.lower()}/data.json")


@unittest.skipUnless(shutil.which("clang"), "needs clang")
@unittest.skipUnless((GENERATED / "constants/flags.h").exists(), "needs the generated headers of a build")
class TheDebugParty(unittest.TestCase):
    """The table of sets, read through the function that makes a Pokémon of one, and the party that a Debug mode game
    gets from it, as the spec's table gives them"""

    @classmethod
    def setUpClass(cls):
        cls.driver = Driver()
        cls.sets = replay(cls.driver.run("sets"))
        party = cls.driver.run("party")
        cls.normal_party = replay(party[:party.index("debug mode")])
        cls.debug_party = replay(party[party.index("debug mode"):])

    @classmethod
    def tearDownClass(cls):
        cls.driver.cleanup()

    def check_set(self, pkm: Pokemon, row: tuple, moves: list[str]):
        species, _, item, ability, nature, evs = row
        self.assertEqual(pkm.species, value(f"SPECIES_{species}", "the test"))
        self.assertEqual(pkm.level, SET_LEVEL)
        self.assertEqual([(pkm.ivs >> (5 * stat)) & 31 for stat in range(6)], [31] * 6, "every IV 31")
        self.assertEqual(pkm.ivs >> 30, 0)
        # Each move goes in with its full PP by PokemonParty_SetMove
        self.assertEqual(pkm.move_list(), [value(f"MOVE_{move}", "the test") for move in moves])
        self.assertEqual(pkm.params[pokemon_param("ITEM")], value(f"ITEM_{item}", "the test"))
        self.assertEqual(pkm.params[pokemon_param("ABILITY")], value(f"ABILITY_{ability}", "the test"))
        data = species_data(species)
        # An ability of neither of the species' two slots is its hidden one, and is marked as such
        hidden = f"ABILITY_{ability}" not in data["abilities"]
        if hidden:
            self.assertEqual(f"ABILITY_{ability}", data["hidden_ability"])
        self.assertEqual(pkm.params.get(pokemon_param("HIDDEN_ABILITY"), 0), int(hidden))
        self.assertEqual(pkm.params[pokemon_param("NATURE")], value(f"NATURE_{nature}", "the test"))
        self.assertEqual([pkm.params.get(pokemon_param(param), 0) for param in EV_PARAMS], list(evs))
        self.assertTrue(pkm.stats_current, "the stats are calculated after the set is given")

    def test_the_table_has_the_spec_s_six_sets(self):
        self.assertEqual(len(self.sets), len(SETS))
        for pkm, row in zip(self.sets, SETS):
            with self.subTest(species=row[0]):
                self.check_set(pkm, row, row[1])
                self.assertEqual(pkm.trainer_id, 1234)
                self.assertTrue(pkm.random_pid)

    def test_sheer_force_and_prankster_are_hidden_abilities(self):
        hidden = [row[0] for pkm, row in zip(self.sets, SETS) if pkm.params.get(pokemon_param("HIDDEN_ABILITY"))]
        self.assertEqual(hidden, ["NIDOKING", "SABLEYE"])

    def test_a_normal_game_gets_no_pokemon_from_gauntlet_s_c(self):
        self.assertEqual(self.normal_party, [])

    def test_a_debug_mode_game_gets_the_six_sets_with_fly_for_fire_punch(self):
        self.assertEqual(len(self.debug_party), len(SETS))
        for pkm, row in zip(self.debug_party, SETS):
            with self.subTest(species=row[0]):
                moves = ["FLY" if move == "FIRE_PUNCH" and row[0] == "FLYGON" else move for move in row[1]]
                self.check_set(pkm, row, moves)
                self.assertEqual(pkm.trainer_id, 4321, "the player's own, so that it obeys")
                self.assertTrue(pkm.met)
                self.assertTrue(pkm.added)

    def test_fly_is_the_only_field_move_the_debug_party_knows(self):
        field_moves = {value(f"MOVE_{move}", "the test"): move for move in FIELD_MOVES}
        known = [field_moves[move] for pkm in self.debug_party for move in pkm.move_list() if move in field_moves]
        self.assertEqual(known, ["FLY"])


if __name__ == "__main__":
    unittest.main()
