"""The Move Maestro's prototype on the Debug island, read back from the built ROM's events and scripts: he is a seventh
NPC beside the six Sparring Pokémon, and his script opens his bottom screen between two lines and changes nothing. It
needs a build (`ninja`) and skips without one.

    .venv/bin/python -m unittest tools.gauntlet.test_move_maestro

His script is followed along every way it can go (tools.gauntlet.test_sparring_pokemon.walk). How the screen looks,
that it takes input and that it comes back clean are the emulator's (.scratch/move-maestro-prototype/spec.md, testing
decisions).
"""
import re
import struct
import unittest
from pathlib import Path

from tools.data.event_data import events_json
from tools.data.gen_constants import ordered_names
from tools.data.narc import read_narc
from tools.gauntlet.test_debug_mode import ISLAND, defines
from tools.gauntlet.test_sparring_pokemon import (EVENTS, MAESTRO_MODEL, SCRIPTS, ZONE_EVENTS, ZONE_HEADERS,
                                                  ZONE_SCRIPTS, ZONE_SIZE, walk)
from tools.script.field_script import ScriptFile, load_commands, script_header

ROOT = Path(__file__).resolve().parents[2]
SCRIPT_COMMANDS_C = ROOT / "src/field/script/script_command_field.c"
# Where the player starts on the island, and where the Move Maestro stands: two tiles to the left, facing the start
START = defines("gauntlet_debug_mode.h")
MAESTRO_X = int(START["DEBUG_ISLAND_START_X"]) - 2
MAESTRO_Z = int(START["DEBUG_ISLAND_START_Z"])
MESSAGES = {"ParentActorMessage", "ActorMessage"}
# Everything his script may do: talk, open his screen and give it back
ALLOWED = {"ActorsPauseAll", "SEPlay", "ActorSetEyeToEye", "ParentActorMessage", "ActorMessage", "LastKeyWait",
           "ActorMessageClose", "MessageWindowCloseAll", "FieldSubscreenChange", "FieldSubscreenReturn",
           "FinishAllEvents", "ActorsUnpauseAll", "VMHalt"}
# What it never does: a battle, an item, money or a Pokémon given, a flag or a work set, a map change
FORBIDDEN_PREFIXES = ("CallTrainer", "Wild", "Item", "Money", "PokemonParty", "Flag", "TrainerFlag", "Work", "MapChange",
                      "ActorNew", "ActorDelete")


def scripted_subscreens() -> list[str]:
    """The screens that FieldSubscreenChange's index chooses from, in order (SCRIPTED_SUBSCREEN_LUT)"""
    match = re.search(r"SCRIPTED_SUBSCREEN_LUT\[\w*\] = \{([^}]*)\}", SCRIPT_COMMANDS_C.read_text())
    return [name.strip() for name in match.group(1).split(",") if name.strip()]


@unittest.skipUnless(ZONE_HEADERS.exists() and EVENTS.exists() and SCRIPTS.exists(), "needs a build of the Black 2 ROM")
class TheMoveMaestro(unittest.TestCase):
    """The Move Maestro's NPC and script, from the island's built events and scripts"""

    @classmethod
    def setUpClass(cls):
        zones = ordered_names("zones")
        (headers,) = read_narc(ZONE_HEADERS.read_bytes())

        def header(offset: int) -> int:
            return struct.unpack_from("<H", headers, ZONE_SIZE * zones.index(ISLAND) + offset)[0]

        npcs = events_json(read_narc(EVENTS.read_bytes())[header(ZONE_EVENTS)])["npcs"]
        cls.maestros = [npc for npc in npcs if npc["model"] == MAESTRO_MODEL]
        cls.others = [npc for npc in npcs if npc["model"] != MAESTRO_MODEL]
        data = read_narc(SCRIPTS.read_bytes())[header(ZONE_SCRIPTS)]
        entries, _, _ = script_header(data)
        script = ScriptFile(data, load_commands()[0], None)
        cls.ways = [walk(script, entries[npc["script"] - 1]) for npc in cls.maestros]

    def test_a_seventh_npc_with_alder_s_sprite_beside_the_six_sparring_pokemon(self):
        self.assertEqual(len(self.maestros), 1)
        self.assertEqual(len(self.others), 6)
        self.assertTrue(all(npc["model"].startswith("OBJ_CODE_POKEMON_") for npc in self.others))

    def test_he_stands_still_two_tiles_left_of_the_start_facing_it(self):
        (npc,) = self.maestros
        self.assertEqual((npc["grid"]["x"], npc["grid"]["z"]), (MAESTRO_X, MAESTRO_Z))
        self.assertEqual(npc["direction"], "DIR_RIGHT")
        self.assertEqual(npc["movement"], "MOVE_CODE_NONE")
        self.assertEqual(npc["flag"], 0)
        self.assertNotIn((MAESTRO_X, MAESTRO_Z), [(o["grid"]["x"], o["grid"]["z"]) for o in self.others])

    def test_a_line_then_his_screen_then_the_screen_given_back_then_a_line(self):
        (ways,) = self.ways
        self.assertTrue(ways)
        maestro_index = scripted_subscreens().index("FIELD_SUBSCREEN_ID_GAUNTLET_MOVE_MAESTRO")
        for way in ways:
            steps = [("message" if name in MESSAGES else name, args) for name, args in way.commands
                     if name in MESSAGES | {"FieldSubscreenChange", "FieldSubscreenReturn"}]
            self.assertEqual([name for name, _ in steps],
                             ["message", "FieldSubscreenChange", "FieldSubscreenReturn", "message"])
            self.assertEqual(steps[1][1], [maestro_index])
            self.assertNotEqual(steps[0][1], steps[3][1], "two different lines")
            names = way.names()
            self.assertIn("ActorSetEyeToEye", names[:names.index("FieldSubscreenChange")], "he turns to the player")
            # The first line's box is closed before the screen opens
            between = names[names.index("FieldSubscreenChange") - 2:names.index("FieldSubscreenChange")]
            self.assertTrue({"ActorMessageClose", "MessageWindowCloseAll"} & set(between), between)

    def test_the_save_report_keeps_its_index(self):
        self.assertEqual(scripted_subscreens()[0], "FIELD_SUBSCREEN_ID_SAVE_REPORT")

    def test_it_starts_no_battle_gives_nothing_sets_nothing_and_changes_no_map(self):
        (ways,) = self.ways
        for way in ways:
            for name in way.names():
                self.assertFalse(name.startswith(FORBIDDEN_PREFIXES), name)
                self.assertIn(name, ALLOWED)


if __name__ == "__main__":
    unittest.main()
