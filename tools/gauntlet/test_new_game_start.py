"""The new game's placeholder starting state, read back from the built new-game setup script and town map: what a new
game gives the player from its first step. It needs a build (`ninja`) and skips without one.

    .venv/bin/python -m unittest tools.gauntlet.test_new_game_start
"""
import unittest
from pathlib import Path

from tools.data.datajson import value
from tools.data.town_map_data import NONE, read_places
from tools.script.field_script import ScriptFile, load_commands, script_header

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "build/b2_us/res/field/scripts/global_new_game.bin"
FILES = ROOT / "build/b2_us/files"
# A town map place's fields that say whether it can be flown to (TOWNMAP_PARAM_*)
PLACE_ZONE = 0
PLACE_FLY = 12
PLACE_ARRIVAL_FLAG = 15
PLACE_SHOWN_BY = 16

# The field moves the three starters know between them, which the blank canvas's spec gives them
FIELD_MOVES = ["MOVE_FLY", "MOVE_SURF", "MOVE_WATERFALL", "MOVE_STRENGTH", "MOVE_DIVE"]
STARTERS = ["SPECIES_SNIVY", "SPECIES_TEPIG", "SPECIES_OSHAWOTT"]
STARTER_LEVEL = 5
MONEY = 3000
# The level 5 starters know two moves each, so a field move goes in the third or fourth move slot
FREE_MOVE_SLOTS = {2, 3}


@unittest.skipUnless(SCRIPT.exists() and (FILES / "a/0/8/5").exists(), "needs a build of the Black 2 ROM")
class NewGameStart(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # The commands that a new game's first script, NewGame_Global_Start, runs, following its calls
        data = SCRIPT.read_bytes()
        base, _, _, _ = load_commands()
        entries, _, _ = script_header(data)
        script = ScriptFile(data, base, None)
        script.trace(entries[:1])
        cls.commands = [(command.name, args) for _, (command, args, _) in sorted(script.instructions.items())]

    def run_of(self, name: str) -> list[list[int]]:
        return [args for command, args in self.commands if command == name]

    def test_the_starters_know_every_field_move_between_them(self):
        taught = {}
        for party_index, slot, move in self.run_of("PokemonPartyLearnMove"):
            self.assertIn(party_index, range(len(STARTERS)), "a move goes to a starter")
            self.assertIn(slot, FREE_MOVE_SLOTS, "a field move keeps the starter's own moves")
            self.assertNotIn((party_index, slot), taught, "two moves go in one slot")
            taught[(party_index, slot)] = move
        self.assertEqual(sorted(taught.values()), sorted(value(move, "FIELD_MOVES") for move in FIELD_MOVES))

    def test_every_fly_destination_can_be_chosen(self):
        # The town map can fly to a place marked for Fly once its arrival flag is set, unless it is hidden: a place
        # with a flag that shows it stays off the map until that flag is set
        set_flags = {args[0] for args in self.run_of("FlagSet")}
        destinations = [place for place in read_places(FILES) if place[PLACE_FLY]]
        self.assertEqual(len({place[PLACE_ARRIVAL_FLAG] for place in destinations}), 24)
        for place in destinations:
            with self.subTest(zone=place[PLACE_ZONE]):
                self.assertIn(place[PLACE_ARRIVAL_FLAG], set_flags, "the place is arrived at")
                self.assertTrue(place[PLACE_SHOWN_BY] == NONE or place[PLACE_SHOWN_BY] in set_flags,
                                "the place is shown")

    def test_the_rest_of_the_new_game_is_unchanged(self):
        added = [(args[1], args[2], args[3]) for args in self.run_of("PokemonPartyAdd")]
        self.assertEqual(added, [(value(species, "STARTERS"), 0, STARTER_LEVEL) for species in STARTERS])
        self.assertEqual(self.run_of("MoneyAdd"), [[MONEY]])
        self.assertEqual(len(self.run_of("GiveRunningShoes")), 1)


if __name__ == "__main__":
    unittest.main()
