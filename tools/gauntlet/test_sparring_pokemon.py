"""The Sparring Pokémon of the Debug island, read back from the built ROM's events and scripts, and the opponent that
Gauntlet's battle C builds for them (src/gauntlet/gauntlet_battle.c), compiled for this computer with clang and asked
with the Pokémon functions stubbed. The built part needs a build (`ninja`) and skips without one.

    .venv/bin/python -m unittest tools.gauntlet.test_sparring_pokemon

Each Sparring Pokémon's script is followed along every way it can go: a yes or no question both ways, a comparison
both ways unless the walk knows the variable, and a trainer battle both won and lost. Saved works start unknown, and a
script's own variables are unknown until it sets them. What the battle looks like, the opponent's play and the heal's
effect are the emulator's (.scratch/debug-mode/spec.md, testing decisions).
"""
import json
import shutil
import struct
import subprocess
import tempfile
import unittest
from dataclasses import dataclass, replace
from pathlib import Path

from tools.data.datajson import value
from tools.data.event_data import events_json
from tools.data.gen_constants import ordered_names
from tools.data.narc import read_narc
from tools.gauntlet.test_debug_mode import (BATTLE_C, GENERATED, ISLAND, SETS, SET_LEVEL, STUBS, Pokemon, defines,
                                            replay)
from tools.script.field_script import ScriptFile, load_commands, script_header

ROOT = Path(__file__).resolve().parents[2]
BUILD = ROOT / "build/b2_us"
ZONE_HEADERS = BUILD / "files/a/0/1/2"
SCRIPTS = BUILD / "files/a/0/5/6"
EVENTS = BUILD / "files/a/1/2/6"
# A zone header's size, and where it holds its script file and its events file
ZONE_SIZE = 48
ZONE_SCRIPTS = 6
ZONE_EVENTS = 0x16

# The Move Maestro's stand-in sprite, the island's one NPC that is no Sparring Pokémon
MAESTRO_MODEL = "OBJ_CODE_ALDER"
SPARRING = "TRAINER_GAUNTLET_SPARRING"
SPARRING_DATA = ROOT / "res/trainers/data/gauntlet_sparring.json"
# The trainer whose AI flags are the game's strongest trainers', the Champion's
CHAMPION_DATA = ROOT / "res/trainers/data/champion_iris.json"
# The saved work through which a Sparring Pokémon's script tells Gauntlet's C which set to fight
SET_WORK = "EVENT_WORK_GAUNTLET_SPARRING_SET"
# CallTrainerBattle's flag for a battle lost with no whiteout and no money lost (EventTrainerBattleCall_Create)
NO_BLACKOUT = 1
# The answers of a yes or no question (YesNoWindow)
YES = 0
NO = 1
LOCAL_VARS_START = 0x8000
# The comparisons of VMJumpIf (constants/field_script.h), by the result of a comparison they accept
COMPARISONS = {0: {"lt"}, 1: {"eq"}, 2: {"gt"}, 3: {"lt", "eq"}, 4: {"gt", "eq"}, 5: {"lt", "gt"}}
MAX_STEPS = 2000
# What a script may do before its question: get ready to ask, with nothing that changes the save or the map
BEFORE_THE_QUESTION = {"WorkSetConst", "VMJump", "VMCall", "VMReturn", "ActorsPauseAll", "ActorSetEyeToEye",
                       "SEPlay", "PVPlay", "PVWait", "WordSetPokemonSpecies", "ParentActorMessage", "ActorMessage"}
# What no script of the island does: a flag set (a trainer's defeated flag among them), a map change, a Pokémon given
FORBIDDEN_PREFIXES = ("FlagSet", "FlagReset", "TrainerFlag", "MapChange", "PokemonPartyAdd", "PokemonPartyAddEgg",
                      "ActorDelete", "ActorNew")


def species_of(code: str) -> str:
    return "SPECIES_" + code.removeprefix("OBJ_CODE_POKEMON_")


@dataclass(frozen=True)
class Way:
    """One way through a script: the commands it ran, with their arguments, and the variables it knows"""
    commands: tuple = ()
    works: tuple = ()

    def work(self, var: int) -> int | None:
        return dict(self.works).get(var)

    def with_work(self, var: int, number: int | None) -> "Way":
        works = dict(self.works)
        works[var] = number
        return replace(self, works=tuple(works.items()))

    def names(self) -> list[str]:
        return [name for name, _ in self.commands]

    def of(self, name: str) -> list[list[int]]:
        return [args for command, args in self.commands if command == name]


@dataclass
class Thread:
    pc: int
    stack: tuple = ()
    comparison: str | None = None
    steps: int = 0


def walk(script: ScriptFile, start: int) -> list[Way]:
    """Every way a script can end, from its entry. A trainer battle goes on as won and as lost, and records the set
    that the saved work holds then as its third argument"""
    ends = []
    pending = [(Way(), Thread(start))]
    while pending:
        way, thread = pending.pop()
        while True:
            thread.steps += 1
            if thread.steps > MAX_STEPS:
                raise AssertionError("a script of the island runs without end")
            decoded = script.decode(thread.pc)
            if decoded is None:
                raise AssertionError(f"the island's scripts have no command at {thread.pc:#x}")
            command, args, end = decoded
            name = command.name
            thread.pc = end
            way = replace(way, commands=(*way.commands, (name, list(args))))
            if name in ("VMHalt", "RTEndGlobal"):
                ends.append(way)
                break
            if name == "VMReturn":
                thread.pc, thread.stack = thread.stack[-1], thread.stack[:-1]
            elif name == "VMCall":
                thread.pc, thread.stack = args[0], (*thread.stack, end)
            elif name == "VMJump":
                thread.pc = args[0]
            elif name in ("VMJumpIf", "VMCallIf"):
                known = thread.comparison
                taken = None if known is None or args[0] not in COMPARISONS else known in COMPARISONS[args[0]]
                if taken is None:
                    pending.append((way, replace(thread)))
                    taken = True
                if taken:
                    if name == "VMCallIf":
                        thread.stack = (*thread.stack, end)
                    thread.pc = args[1]
            elif name == "WorkSetConst":
                way = way.with_work(args[0], args[1])
            elif name == "WorkSet":
                way = way.with_work(args[0], way.work(args[1]) if args[1] >= LOCAL_VARS_START else args[1])
            elif name == "WorkCmpConst":
                known = way.work(args[0])
                thread.comparison = None if known is None else (
                    "lt" if known < args[1] else "eq" if known == args[1] else "gt")
            elif name == "YesNoWindow":
                pending.append((way.with_work(args[0], NO), replace(thread)))
                way = way.with_work(args[0], YES)
            elif name == "CallTrainerBattle":
                fought = way.work(value(SET_WORK, "the test"))
                battle = ("battle", [*args, fought])
                way = replace(way, commands=(*way.commands[:-1], battle))
                pending.append((replace(way, commands=(*way.commands, ("lost", []))), replace(thread)))
                way = replace(way, commands=(*way.commands, ("won", [])))
    return ends


@unittest.skipUnless(ZONE_HEADERS.exists() and EVENTS.exists() and SCRIPTS.exists(), "needs a build of the Black 2 ROM")
class TheSparringPokemon(unittest.TestCase):
    """The island's six Sparring Pokémon, from its built events and scripts. What a script of theirs may do is limited
    here; the Move Maestro's is test_move_maestro's"""

    @classmethod
    def setUpClass(cls):
        zones = ordered_names("zones")
        (headers,) = read_narc(ZONE_HEADERS.read_bytes())

        def header(offset: int) -> int:
            return struct.unpack_from("<H", headers, ZONE_SIZE * zones.index(ISLAND) + offset)[0]

        cls.events = events_json(read_narc(EVENTS.read_bytes())[header(ZONE_EVENTS)])
        data = read_narc(SCRIPTS.read_bytes())[header(ZONE_SCRIPTS)]
        entries, _, _ = script_header(data)
        script = ScriptFile(data, load_commands()[0], None)
        # The Move Maestro is the island's other NPC, whose script test_move_maestro checks
        cls.npcs = [npc for npc in cls.events["npcs"] if npc["model"] != MAESTRO_MODEL]
        cls.others = [npc for npc in cls.events["npcs"] if npc["model"] == MAESTRO_MODEL]
        cls.species = [species_of(npc["model"]) for npc in cls.npcs]
        cls.ways = [walk(script, entries[npc["script"] - 1]) for npc in cls.npcs]

    def test_six_sparring_pokemon_with_six_different_sprites_and_the_move_maestro_and_no_other_event(self):
        self.assertEqual(len(self.npcs), 6)
        models = [npc["model"] for npc in self.npcs]
        self.assertTrue(all(model.startswith("OBJ_CODE_POKEMON_") for model in models), models)
        self.assertEqual(len(set(models)), 6)
        self.assertEqual(len(self.others), 1)
        for kind in ("warps", "bg_events", "triggers"):
            self.assertEqual(self.events[kind], [], kind)

    def test_they_stand_still_with_no_hide_flag(self):
        for npc in self.npcs:
            self.assertEqual(npc["movement"], "MOVE_CODE_NONE")
            self.assertEqual(npc["flag"], 0)

    def test_each_one_asks_a_yes_or_no_question_before_anything_else_happens(self):
        for species, ways in zip(self.species, self.ways):
            with self.subTest(species=species):
                for way in ways:
                    names = way.names()
                    self.assertIn("YesNoWindow", names)
                    before = names[:names.index("YesNoWindow")]
                    self.assertLessEqual(set(before), BEFORE_THE_QUESTION)
                    # Its cry, then the question naming it
                    cries = way.of("PVPlay")
                    self.assertTrue(cries)
                    self.assertEqual(self.resolved(way, cries[0][0]), value(species, "the test"))
                    named = way.of("WordSetPokemonSpecies")
                    self.assertTrue(named)
                    self.assertEqual(self.resolved(way, named[0][1]), value(species, "the test"))

    @staticmethod
    def resolved(way: Way, number: int) -> int | None:
        """A command's argument, which is a variable's value if it names one of the script's own"""
        return way.work(number) if number >= LOCAL_VARS_START else number

    def answered(self, ways: list[Way], answer: int) -> list[Way]:
        return [way for way in ways if way.work(0x8010) == answer]

    def test_no_starts_no_battle(self):
        for species, ways in zip(self.species, self.ways):
            with self.subTest(species=species):
                refusals = self.answered(ways, NO)
                self.assertTrue(refusals)
                for way in refusals:
                    self.assertEqual(way.of("battle"), [])
                    self.assertEqual(way.of("PokemonPartyRecoverAll"), [])

    def test_yes_starts_exactly_one_no_whiteout_battle_against_the_sparring_slot(self):
        for species, ways in zip(self.species, self.ways):
            with self.subTest(species=species):
                acceptances = self.answered(ways, YES)
                self.assertTrue(acceptances)
                for way in acceptances:
                    battles = way.of("battle")
                    self.assertEqual(len(battles), 1)
                    trainer, partner, flags, _ = battles[0]
                    self.assertEqual((trainer, partner, flags), (value(SPARRING, "the test"), 0, NO_BLACKOUT))

    def test_the_party_is_healed_after_the_battle_won_or_lost(self):
        for species, ways in zip(self.species, self.ways):
            with self.subTest(species=species):
                outcomes = set()
                for way in self.answered(ways, YES):
                    names = way.names()
                    outcome = "won" if "won" in names else "lost"
                    outcomes.add(outcome)
                    after = names[names.index(outcome):]
                    self.assertIn("CallTrainerBattleEnd", after)
                    self.assertIn("PokemonPartyRecoverAll", after[after.index("CallTrainerBattleEnd"):])
                self.assertEqual(outcomes, {"won", "lost"})

    def test_no_script_sets_a_flag_changes_the_map_or_gives_a_pokemon(self):
        for species, ways in zip(self.species, self.ways):
            with self.subTest(species=species):
                for way in ways:
                    for name in way.names():
                        self.assertFalse(name.startswith(FORBIDDEN_PREFIXES), name)

    def test_each_one_leads_to_its_own_species_set(self):
        sets = defines("gauntlet_debug_mode.h")
        fought = []
        for species, ways in zip(self.species, self.ways):
            with self.subTest(species=species):
                numbers = {way.of("battle")[0][3] for way in self.answered(ways, YES)}
                self.assertEqual(len(numbers), 1)
                (number,) = numbers
                self.assertIsNotNone(number, "the set is known when the battle starts")
                self.assertEqual(number, int(sets[f"DEBUG_SET_{species.removeprefix('SPECIES_')}"]))
                fought.append(number)
        self.assertEqual(sorted(fought), list(range(len(SETS))))

    def test_the_set_s_work_is_saved_and_gauntlet_s(self):
        # Works below 0x4020 are cleared on a map change and above 0x8000 are a script's own, which Gauntlet's C can't
        # read from a battle's setup
        self.assertGreaterEqual(value(SET_WORK, "the test"), 0x4020)
        self.assertLess(value(SET_WORK, "the test"), LOCAL_VARS_START)


class TheSparringSlot(unittest.TestCase):
    """The trainer slot that the Sparring Pokémon's battles are fought against"""

    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(SPARRING_DATA.read_text())

    def test_it_is_named_sparring_with_a_neutral_class(self):
        self.assertEqual(self.data["name"], "Sparring")
        self.assertIn(self.data["class"], ("TRAINER_CLASS_ACE_TRAINER_M", "TRAINER_CLASS_ACE_TRAINER_F"))

    def test_a_single_battle_with_no_items_no_money_and_no_reward(self):
        self.assertEqual(self.data["battle_style"], "BTL_STYLE_SINGLE")
        self.assertEqual(self.data["items"], [])
        self.assertEqual(self.data["money"], 0)
        self.assertEqual(self.data["reward"], "ITEM_NONE")
        self.assertFalse(self.data["heals"])

    def test_its_ai_is_the_champion_s(self):
        self.assertEqual(self.data["ai_flags"], json.loads(CHAMPION_DATA.read_text())["ai_flags"])

    def test_its_stand_in_party_is_one_level_50_pokemon(self):
        self.assertEqual(len(self.data["party"]), 1)
        self.assertEqual(self.data["party"][0]["level"], SET_LEVEL)


# The battle setup, its parties and the event work, stubbed around Gauntlet's battle C. `driver parties` sets up, for
# each line of input `trainer set`, the battle against that trainer with the Sparring set's work so, and prints what
# Gauntlet's C did to either side's party
PARTIES_DRIVER = STUBS + r"""
#include "constants/trainers.h"

int main(void) {
    unsigned trainer;
    unsigned set;
    static char parties[2];
    BattleSetup setup = { 0 };
    BattleSetupTrainer opponent = { 0 };

    setup.party[0] = (PokemonParty *)&parties[0];
    setup.party[1] = (PokemonParty *)&parties[1];
    setup.trainers[1] = &opponent;
    opponentParty = setup.party[1];
    while (scanf("%u %u", &trainer, &set) == 2) {
        sparringSet = set;
        opponent.trainerId = trainer;
        printf("battle %u %u\n", trainer, set);
        GauntletBattle_SetParties(&setup, NULL, trainer, 0);
        printf("keeps %d\n", GauntletBattle_KeepsPlayerParty(&setup));
    }
    return 0;
}
"""


@unittest.skipUnless(shutil.which("clang"), "needs clang")
@unittest.skipUnless((GENERATED / "constants/flags.h").exists(), "needs the generated headers of a build")
class TheOpponent(unittest.TestCase):
    """The one Pokémon that Gauntlet's C gives the Sparring slot, by the set the script chose"""

    @classmethod
    def setUpClass(cls):
        directory = tempfile.TemporaryDirectory()
        cls.directory = directory
        build = Path(directory.name)
        (build / "driver.c").write_text(PARTIES_DRIVER)
        program = build / "driver"
        includes = [arg for d in ("include", "lib/nitro/include", "lib/nnsys/include", GENERATED)
                    for arg in ("-iquote", ROOT / d)]
        result = subprocess.run(["clang", "-std=c99", "-Wno-macro-redefined", "-D__thumb", *includes, "-o", program,
                                 build / "driver.c", BATTLE_C], capture_output=True, text=True)
        if result.returncode != 0:
            raise RuntimeError(f"compiling the battle C failed:\n{result.stderr}")
        sparring = value(SPARRING, "the test")
        other = value("TRAINER_NO_DATA_618", "the test")
        given = "".join(f"{sparring} {number}\n" for number in range(len(SETS))) + f"{other} 0\n"
        cls.lines = subprocess.run([str(program)], input=given, capture_output=True, text=True,
                                   check=True).stdout.splitlines()

    @classmethod
    def tearDownClass(cls):
        cls.directory.cleanup()

    def battles(self) -> list[list[str]]:
        starts = [i for i, line in enumerate(self.lines) if line.startswith("battle ")]
        return [self.lines[start:end] for start, end in zip(starts, [*starts[1:], len(self.lines)])]

    def test_each_set_is_the_opponent_s_one_pokemon(self):
        from tools.gauntlet.test_debug_mode import TheDebugParty

        battles = self.battles()[:len(SETS)]
        for number, (lines, row) in enumerate(zip(battles, SETS)):
            with self.subTest(species=row[0]):
                self.assertIn("party init opponent", lines, "the opponent's party is emptied")
                self.assertNotIn("party init", lines, "the player's party is left alone")
                made = replay(lines)
                self.assertEqual(len(made), 1)
                pkm: Pokemon = made[0]
                self.assertTrue(pkm.added)
                # The Sparring Flygon keeps Fire Punch
                TheDebugParty.check_set(self, pkm, row, row[1])

    def test_the_player_s_party_is_copied_back_as_after_any_battle(self):
        for lines in self.battles():
            self.assertIn("keeps 0", lines)

    def test_another_trainer_s_party_is_left_alone(self):
        lines = self.battles()[-1]
        self.assertEqual(replay(lines), [])
        self.assertFalse([line for line in lines if line.startswith("party init")])


if __name__ == "__main__":
    unittest.main()
