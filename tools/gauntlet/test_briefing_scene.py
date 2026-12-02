"""The Briefing scene, read back from the built ROM's scripts and events: the Recruitment scene's fade to black leads
to the lab, on either answer, with the Briefing scene to be played; the lab's arrival is the scene, and every way
through it ends in the bedroom with the scene played and the Recruitment scene's outcome kept; nothing starts it again.
It plays a new game on the built data with the Recruitment scene's walk (test_recruitment_scene's `NewGame`), needs a
build (`ninja`) and skips without one.

    .venv/bin/python -m unittest tools.gauntlet.test_briefing_scene

The lab's music, which Gauntlet's C gives it (src/gauntlet/gauntlet_music.c), is checked by compiling that file for this
computer with clang and asking it, with the saved works stubbed.
"""
import json
import re
import shutil
import subprocess
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

from tools.data.datajson import value
from tools.gauntlet.test_recruitment_scene import (
    BEDROOM, CITY, DIRECTIONS, EVENTS, HOUSE, NEW_GAME, NO, OUTCOMES, PAST_THE_SCENE, PLAYER, SCENE, SCRIPTS, SWITCH,
    TAKEN_BY_FORCE, TO_BE_PLAYED as RECRUITMENT_TO_BE_PLAYED, WARP_GRID, WENT_WILLINGLY, YES, NewGame, Play,
    blocked_tiles, defines, text_bank)

ROOT = Path(__file__).resolve().parents[2]
LAB = "ZONE_STRIATON_CITY_4"
TOWN = "ZONE_STRIATON_CITY"
BRIEFING = "EVENT_WORK_GAUNTLET_BRIEFING_SCENE"
# The scene's constants, which its scripts and Gauntlet's C share
BRIEFING_CONSTANTS = defines(ROOT / "include/constants/gauntlet_briefing_scene.h", "BRIEFING_SCENE_", DIRECTIONS)
NOT_IN_PLAY = BRIEFING_CONSTANTS["NOT_IN_PLAY"]
TO_BE_PLAYED = BRIEFING_CONSTANTS["TO_BE_PLAYED"]
PLAYED = BRIEFING_CONSTANTS["PLAYED"]
SILENCE = "SEQ_BGM_SILENCE_FIELD"
# The spec, whose line 0 is a box over the black screen before the lab appears
SPEC = ROOT / ".scratch/briefing-scene/spec.md"
ZONES_JSON = ROOT / "res/field/zones"


def spec_line(number: int) -> str:
    """The words of a numbered line of the spec's dialogue"""
    section = SPEC.read_text().split("The dialogue, as agreed", 1)[1]
    match = re.search(rf"^{number}\. [^:]*: (.*)$", section, re.MULTILINE)
    if match is None:
        raise AssertionError(f"the spec has no line {number}")
    return match.group(1)


def zone_bgm(zone: str) -> str:
    return json.loads((ZONES_JSON / f"{zone.removeprefix('ZONE_').lower()}.json").read_text())["bgm"]


@unittest.skipUnless(NEW_GAME.exists() and EVENTS.exists() and SCRIPTS.exists(), "needs a build of the Black 2 ROM")
class BriefingScene(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.game = NewGame()
        cls.scene = value(SCENE, "the test")
        cls.briefing = value(BRIEFING, "the test")
        starts = cls.game.setup()
        if PAST_THE_SCENE:
            # The new game starts past both scenes, whose scripts are still built: they are played from the start
            starts = [play.with_work(cls.scene, RECRUITMENT_TO_BE_PLAYED).with_work(cls.briefing, NOT_IN_PLAY)
                      for play in starts]
        cls.ends = [end for play in starts for end in cls.game.field(play)]

    @unittest.skipIf(PAST_THE_SCENE, f"the build starts a new game past the scenes ({SWITCH})")
    def test_a_new_game_leaves_the_scene_not_in_play(self):
        for play in self.game.setup():
            self.assertEqual(play.work(self.briefing), NOT_IN_PLAY)

    def test_both_answers_lead_from_the_city_to_the_lab(self):
        self.assertEqual({end.answers for end in self.ends}, {(YES,), (NO,)})
        for end in self.ends:
            with self.subTest(answers=end.answers):
                zones = [arrival[0] for _, arrival in end.arrivals()]
                self.assertEqual(zones[zones.index(CITY) + 1], LAB)

    def test_the_lab_loads_with_the_scene_to_be_played_and_the_outcome_written(self):
        # Both are written on the city's black screen, so the lab loads at night and the bedroom later on the clock
        for end in self.ends:
            with self.subTest(answers=end.answers):
                (works,) = [dict(works) for zone, works in end.landings if zone == LAB]
                self.assertEqual(works.get(self.briefing), TO_BE_PLAYED)
                self.assertIn(works.get(self.scene), OUTCOMES)

    def test_the_lab_s_arrival_is_the_scene(self):
        # The script that the lab runs on arrival is one the city reserved; the lab has no map script that starts it
        self.assertEqual([number for var, number, _ in self.game.conditions(LAB) if var == self.briefing], [])
        for end in self.ends:
            with self.subTest(answers=end.answers):
                self.assertEqual(len([zone for zone, _ in end.scripts if zone == LAB]), 1)

    def test_the_player_arrives_by_the_stairs(self):
        (stairs,) = [(warp["grid"]["x"] // WARP_GRID, warp["grid"]["z"] // WARP_GRID)
                     for warp in self.game.events(LAB)["warps"]]
        blocked = blocked_tiles(LAB)
        for end in self.ends:
            with self.subTest(answers=end.answers):
                ((_, x, z, _),) = [arrival for _, arrival in end.arrivals() if arrival[0] == LAB]
                self.assertNotIn((x, z), blocked)
                self.assertEqual(abs(x - stairs[0]) + abs(z - stairs[1]), 1, "the player stands by the stairs")

    def lab(self, end: Play) -> tuple:
        (index,) = [i for i, arrival in end.arrivals() if arrival[0] == LAB]
        return end.since_arriving(index)

    def test_line_0_shows_over_black_before_the_lab_fades_in(self):
        # A box on no actor, with the spec's words, before the screen fades in from black
        bank = text_bank(LAB)
        for end in self.ends:
            with self.subTest(answers=end.answers):
                lab = self.lab(end)
                first_line = next(i for i, (kind, _) in enumerate(lab) if kind in ("line", "message"))
                fade_in = lab.index(("fade", ("in", "black")))
                self.assertLess(first_line, fade_in)
                self.assertEqual(lab[first_line][0], "message")
                self.assertEqual(bank[lab[first_line][1]], spec_line(0))

    def test_the_lab_fades_to_white_and_the_bedroom_in_from_white(self):
        for end in self.ends:
            with self.subTest(answers=end.answers):
                fades = [detail for kind, detail in self.lab(end) if kind == "fade"]
                self.assertEqual(fades[-1], ("out", "white"))
                index, arrival = end.arrivals()[-1]
                bedroom = [detail for kind, detail in end.since_arriving(index) if kind == "fade"]
                self.assertEqual(bedroom, [("in", "white")])

    def test_every_way_through_ends_in_the_bedroom_with_the_scene_played(self):
        outcome = {(YES,): WENT_WILLINGLY, (NO,): TAKEN_BY_FORCE}
        for end in self.ends:
            with self.subTest(answers=end.answers):
                self.assertEqual(end.arrivals()[-1][1], (HOUSE, *BEDROOM))
                self.assertEqual(end.work(self.briefing), PLAYED)
                self.assertEqual(end.work(self.scene), outcome[end.answers], "the outcome is kept")
                self.assertIsNone(end.reserved, "no script is left reserved")

    def test_nothing_starts_the_scene_again(self):
        # Not from the end state, wherever the player goes, and not on a save in any state without the city's
        # reservation, a save from before the scene (not in play) included
        for end in self.ends:
            for zone in (HOUSE, CITY, LAB, TOWN):
                with self.subTest(zone=zone, answers=end.answers):
                    play = replace(end, zone=zone)
                    self.assertEqual(self.game.field(play), [play], "no script starts")
        for state in (NOT_IN_PLAY, TO_BE_PLAYED, PLAYED):
            for outcome in (0, WENT_WILLINGLY, TAKEN_BY_FORCE):
                with self.subTest(state=state, outcome=outcome):
                    play = Play(zone=LAB).with_work(self.briefing, state).with_work(self.scene, outcome)
                    self.assertEqual(self.game.field(play), [play], "no script starts")

    def test_the_lab_holds_none_of_the_scene_s_actors(self):
        for end in self.ends:
            for npc in self.game.events(LAB)["npcs"]:
                with self.subTest(npc=npc["id"], answers=end.answers):
                    self.assertNotEqual(npc["flag"], 0, "the actor has a flag that hides it")
                    self.assertIn(value(npc["flag"], LAB), end.flags, "the actor is hidden")

    def test_every_tile_an_actor_walks_in_the_lab_is_walkable(self):
        blocked = blocked_tiles(LAB)
        for end in self.ends:
            with self.subTest(answers=end.answers):
                self.assertEqual({(actor, x, z) for zone, actor, x, z in end.steps
                                  if zone == LAB and (x, z) in blocked}, set())
                for zone, _, _, text, positions in end.said:
                    if zone == LAB:
                        self.assertEqual({who: tile[:2] for who, tile in positions if tile[:2] in blocked}, {},
                                         f"at text {text}")

    def test_the_player_stays_where_they_arrived_in_the_skeleton(self):
        # Nothing moves the player in the lab yet, so they are where the map change put them when the screen whitens
        for end in self.ends:
            with self.subTest(answers=end.answers):
                ((_, x, z, direction),) = [arrival for _, arrival in end.arrivals() if arrival[0] == LAB]
                (positions,) = [dict(positions) for zone, positions in end.departures if zone == LAB]
                self.assertEqual(positions[PLAYER], (x, z, direction))


@unittest.skipUnless(NEW_GAME.exists() and EVENTS.exists() and SCRIPTS.exists(), "needs a build of the Black 2 ROM")
@unittest.skipUnless(PAST_THE_SCENE, f"the build plays the scenes; configure.py {SWITCH} starts a new game past them")
class PastTheScenes(unittest.TestCase):
    """A new game of a ROM built with the designer's switch, past both scenes"""

    def test_a_new_game_has_the_briefing_scene_played_and_the_player_gone_willingly(self):
        game = NewGame()
        for play in game.setup():
            self.assertEqual(play.zone, HOUSE)
            self.assertEqual(play.work(value(BRIEFING, "the test")), PLAYED)
            self.assertEqual(play.work(value(SCENE, "the test")), WENT_WILLINGLY)
            self.assertEqual(game.field(play), [play], "no script starts")


# Prints, for each line of input `zone recruitment briefing`, the music that Gauntlet's C gives the zone with the two
# scenes' works so, or -1 for the zone's own
MUSIC_DRIVER = r"""
#include <stdio.h>
#include "constants/vars.h"
#include "gauntlet/gauntlet_music.h"

static u16 works[0x10000];

u16 *EventWork_GetWorkPtr(EventWork *eventWork, u16 work) {
    (void)eventWork;
    return &works[work];
}

int main(void) {
    int zone, recruitment, briefing;

    while (scanf("%d %d %d", &zone, &recruitment, &briefing) == 3) {
        u32 bgm = 0;

        works[EVENT_WORK_GAUNTLET_RECRUITMENT_SCENE] = recruitment;
        works[EVENT_WORK_GAUNTLET_BRIEFING_SCENE] = briefing;
        printf("%ld\n", GauntletMusic_ZoneBGM(NULL, zone, &bgm) ? (long)bgm : -1L);
    }
    return 0;
}
"""
GENERATED = ROOT / "build/include/generated"


@unittest.skipUnless(shutil.which("clang"), "needs clang")
@unittest.skipUnless((GENERATED / "constants/vars.h").exists(), "needs the generated headers of a build")
class LabMusic(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.directory = tempfile.TemporaryDirectory()
        build = Path(cls.directory.name)
        (build / "driver.c").write_text(MUSIC_DRIVER)
        cls.program = build / "driver"
        includes = [arg for d in ("include", "lib/nitro/include", "lib/nnsys/include", GENERATED)
                    for arg in ("-iquote", ROOT / d)]
        result = subprocess.run(["clang", "-std=c99", "-Wno-macro-redefined", *includes, "-o", cls.program,
                                 build / "driver.c", ROOT / "src/gauntlet/gauntlet_music.c"],
                                capture_output=True, text=True)
        if result.returncode != 0:
            raise RuntimeError(f"compiling the music failed:\n{result.stderr}")

    @classmethod
    def tearDownClass(cls):
        cls.directory.cleanup()

    def music(self, zone: str, recruitment: int, briefing: int) -> int | None:
        line = f"{value(zone, 'the test')} {recruitment} {briefing}\n"
        number = int(subprocess.run([str(self.program)], input=line, capture_output=True, text=True,
                                    check=True).stdout)
        return None if number < 0 else number

    def test_the_lab_is_silent_while_the_scene_is_to_be_played(self):
        for outcome in OUTCOMES:
            self.assertEqual(self.music(LAB, outcome, TO_BE_PLAYED), value(SILENCE, "the test"))

    def test_the_lab_plays_the_town_s_music_otherwise(self):
        self.assertEqual(zone_bgm(LAB), zone_bgm(TOWN))
        for outcome in (0, *OUTCOMES):
            for state in (NOT_IN_PLAY, PLAYED):
                with self.subTest(outcome=outcome, state=state):
                    self.assertIsNone(self.music(LAB, outcome, state))

    def test_the_scene_gives_no_other_zone_music(self):
        for zone in (TOWN, HOUSE, CITY):
            with self.subTest(zone=zone):
                self.assertIsNone(self.music(zone, WENT_WILLINGLY, TO_BE_PLAYED))


if __name__ == "__main__":
    unittest.main()
