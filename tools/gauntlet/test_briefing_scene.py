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
BRIEFING_HEADER = ROOT / "include/constants/gauntlet_briefing_scene.h"
BRIEFING_CONSTANTS = defines(BRIEFING_HEADER, "BRIEFING_SCENE_", DIRECTIONS)
# The same, each as the header writes it, for the music named by its sequence
BRIEFING_CONSTANTS_NAMES = dict(re.findall(r"^#define BRIEFING_SCENE_(\w+) (\w+)$", BRIEFING_HEADER.read_text(),
                                           re.MULTILINE))
NOT_IN_PLAY = BRIEFING_CONSTANTS["NOT_IN_PLAY"]
TO_BE_PLAYED = BRIEFING_CONSTANTS["TO_BE_PLAYED"]
PLAYED = BRIEFING_CONSTANTS["PLAYED"]
SILENCE = "SEQ_BGM_SILENCE_FIELD"
# The spec, whose numbered dialogue the lab's lines follow
SPEC = ROOT / ".scratch/briefing-scene/spec.md"
ZONES_JSON = ROOT / "res/field/zones"


def spec_line(number: int) -> str:
    """The words of a numbered line of the spec's dialogue"""
    section = SPEC.read_text().split("The dialogue, as agreed", 1)[1]
    match = re.search(rf"^{number}\. [^:]*: (.*)$", section, re.MULTILINE)
    if match is None:
        raise AssertionError(f"the spec has no line {number}")
    return match.group(1)


def spec_dialogue() -> dict[int, tuple]:
    """The spec's spoken lines by number, each (F, W or None for both ways, speaker, words); a line wrapped in the
    spec is joined up"""
    section = SPEC.read_text().split("The dialogue, as agreed", 1)[1].split("The designer's switch", 1)[0]
    section = re.sub(r"\n {4}(?=\S)", " ", section)
    lines = {}
    for number, only, speaker, words in re.findall(
            rf"^(\d+)\. (?:([FW])\. )?({'|'.join(SPEAKERS)})[^:]*: (.*)$", section, re.MULTILINE):
        lines[int(number)] = (only or None, speaker, words)
    return lines


# Who says the spec's lines, by the actor ids that the lab's script gives its actors (docs/scripts.md)
PLAYER_ID = PLAYER
MUSHARNA_ACTOR = 224
FIRST_MAN = 225
SECOND_MAN = 226
ALDER = 227
BURGH = 228
FENNEL = 229
SPEAKERS = {"First man": FIRST_MAN, "Second man": SECOND_MAN, "Player": PLAYER_ID, "Alder": ALDER, "Burgh": BURGH,
            "Fennel": FENNEL, "Musharna": MUSHARNA_ACTOR}
# The object codes of the cast but the men, whose two are the male clerk's: Fennel's is the scene's single value
CAST = {ALDER: "OBJ_CODE_ALDER", BURGH: "OBJ_CODE_BURGH", FENNEL: "BRIEFING_SCENE_FENNEL_OBJ_CODE",
        MUSHARNA_ACTOR: "OBJ_CODE_MUSHARNA"}
# The sound vanilla plays for stairs
STAIRS_SOUND = "SEQ_SE_KAIDAN"
# The last line of the arrival and the apology, the first of the explanation, of the slip and of the agreement, and
# the scene's last
LAST_LINE = 17
EXPLANATION = 18
SLIP = 41
AGREEMENT = 53
LAST = 64
DIALOGUE = spec_dialogue()
# The room's furniture that the scene stages round, from the spec's room grid: the bed, whose head is its north row,
# the machine at its head and the console beside it
BED = {(5, 6), (6, 6), (5, 7), (6, 7)}
MACHINE = {(5, 4), (6, 4), (7, 4), (8, 4), (4, 5), (5, 5), (6, 5), (7, 5)}
CONSOLE = (7, 6)


def code_of(name: str) -> int:
    """An object code, by its name or the name of the scene's constant that holds it"""
    if name.startswith("BRIEFING_SCENE_"):
        return BRIEFING_CONSTANTS[name.removeprefix("BRIEFING_SCENE_")]
    return value(name, "the test")


def distance(a: tuple, b: tuple) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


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

    def test_the_lab_fades_in_from_black_before_anything_is_said(self):
        # Line 0, a box over black, was dropped after the user's emulator run: the screen stayed black at it. Nothing is
        # shown or said in the lab until the screen has faded in, which a key nobody can see would otherwise hold up
        for end in self.ends:
            with self.subTest(answers=end.answers):
                lab = self.lab(end)
                first_line = next(i for i, (kind, _) in enumerate(lab) if kind in ("line", "message"))
                fade_in = lab.index(("fade", ("in", "black")))
                self.assertLess(fade_in, first_line)
                self.assertNotIn(("fade", ("out", "black")), lab[:fade_in], "no second black before the fade in")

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
        # The stairs' own tile is the one exception, which only the men leaving step onto
        blocked = blocked_tiles(LAB) - {self.stairs()}
        for end in self.ends:
            with self.subTest(answers=end.answers):
                self.assertEqual({(actor, x, z) for zone, actor, x, z in end.steps
                                  if zone == LAB and (x, z) in blocked}, set())
                for zone, _, _, text, positions in end.said:
                    if zone == LAB:
                        self.assertEqual({who: tile[:2] for who, tile in positions if tile[:2] in blocked}, {},
                                         f"at text {text}")

    # The arrival and the apology, lines 1 to 17

    def stairs(self) -> tuple[int, int]:
        (stairs,) = [(warp["grid"]["x"] // WARP_GRID, warp["grid"]["z"] // WARP_GRID)
                     for warp in self.game.events(LAB)["warps"]]
        return stairs

    def balloons(self, end: Play) -> list[tuple]:
        """The lab's balloons, in order: (actor, words, where everyone in view stood)"""
        bank = text_bank(LAB)
        return [(actor, bank[text], dict(positions)) for zone, kind, actor, text, positions in end.said
                if zone == LAB and kind == "balloon"]

    def at_line(self, end: Play, number: int) -> dict:
        """Where everyone in view stood at the spec's line of that number, the first balloon with its words"""
        words = DIALOGUE[number][2]
        return next(positions for _, shown, positions in self.balloons(end) if shown == words)

    def moving_at_line(self, end: Play, number: int) -> frozenset:
        """The actors still moving at the spec's line of that number, the first balloon with its words"""
        bank, words = text_bank(LAB), DIALOGUE[number][2]
        return next(moving for (zone, kind, _, text, _), moving in zip(end.said, end.moving_at_said)
                    if zone == LAB and kind == "balloon" and bank[text] == words)

    def test_the_lines_are_the_spec_s_for_the_way_the_player_came(self):
        # Lines 1 to 17 open the lab's talk in order, each a balloon on its speaker with the spec's words: the F lines
        # on taken by force and none of the W lines, the W lines on went willingly and none of the F lines
        for end in self.ends:
            with self.subTest(answers=end.answers):
                branch = "F" if end.work(self.scene) == TAKEN_BY_FORCE else "W"
                expected = [(SPEAKERS[speaker], words) for number, (only, speaker, words) in sorted(DIALOGUE.items())
                            if 1 <= number <= LAST_LINE and only in (None, branch)]
                shown = [(actor, words) for actor, words, _ in self.balloons(end)]
                self.assertEqual(shown[:len(expected)], expected)
                other = {words for only, _, words in DIALOGUE.values() if only not in (None, branch)}
                self.assertEqual([words for _, words in shown if words in other], [])

    def test_a_work_that_is_neither_outcome_hears_the_willing_lines(self):
        (end, *_) = self.ends
        ((_, script),) = [(zone, script) for zone, script in end.scripts if zone == LAB]
        for outcome in (0, 255):
            with self.subTest(outcome=outcome):
                play = (Play(zone=LAB, reserved=script).with_work(self.briefing, TO_BE_PLAYED)
                        .with_work(self.scene, outcome).with_position(PLAYER, (BRIEFING_CONSTANTS["LAB_X"],
                                                                               BRIEFING_CONSTANTS["LAB_Z"],
                                                                               BRIEFING_CONSTANTS["LAB_DIRECTION"])))
                (heard,) = self.game.field(play)
                shown = {words for actor, words, _ in self.balloons(heard)}
                self.assertIn(DIALOGUE[5][2], shown)
                self.assertNotIn(DIALOGUE[4][2], shown)

    def test_the_lab_shows_no_box(self):
        # Every line is a balloon on its speaker; the skeleton's placeholder and line 0 are gone
        bank = text_bank(LAB)
        for end in self.ends:
            with self.subTest(answers=end.answers):
                boxes = [bank[text] for zone, kind, _, text, _ in end.said if zone == LAB and kind != "balloon"]
                self.assertEqual(boxes, [])

    def test_the_text_bank_says_nothing_of_the_player_s_gender(self):
        for words in text_bank(LAB):
            self.assertIsNone(re.search(r"\b(boy|girl|lad|lass|son|daughter|young man|young lady)\b", words, re.I),
                              words)

    def created(self, end: Play) -> dict:
        """The lab's actors that the scene creates, by id: (object code, x, z, direction)"""
        return {actor: rest for actor, *rest in (detail for kind, detail in self.lab(end) if kind == "actor")}

    def test_the_scene_creates_its_cast_and_not_the_player(self):
        expected = sorted(code_of(code) for code in (*CAST.values(), "OBJ_CODE_CLERK_M_67", "OBJ_CODE_CLERK_M_67"))
        for end in self.ends:
            with self.subTest(answers=end.answers):
                created = self.created(end)
                self.assertNotIn(PLAYER, created, "the player's own model is the one chosen")
                self.assertEqual(sorted(code for code, *_ in created.values()), expected)
                for actor, code in CAST.items():
                    self.assertEqual(created[actor][0], code_of(code), f"actor {actor}")

    def in_view_at_the_fade_in(self, end: Play) -> set:
        lab = self.lab(end)
        fade_in = lab.index(("fade", ("in", "black")))
        in_view = {PLAYER}
        for kind, detail in lab[:fade_in]:
            if kind in ("actor", "show"):
                in_view.add(detail[0])
            elif kind == "hide":
                in_view.discard(detail[0])
        return in_view

    def test_alder_burgh_and_fennel_are_in_place_when_the_lab_fades_in(self):
        # Created before the fade-in and in view; everyone else is out of view until they come up the stairs
        for end in self.ends:
            with self.subTest(answers=end.answers):
                self.assertEqual(self.in_view_at_the_fade_in(end), {ALDER, BURGH, FENNEL})

    def test_nobody_pops_into_view(self):
        # The player, the Musharna and the men come into view only on the stairs, as they come up them, once each
        stairs = self.stairs()
        for end in self.ends:
            with self.subTest(answers=end.answers):
                shown = [detail for kind, detail in self.lab(end) if kind == "show"]
                self.assertEqual(sorted(actor for actor, _, _ in shown),
                                 sorted((PLAYER, MUSHARNA_ACTOR, FIRST_MAN, SECOND_MAN)))
                for actor, x, z in shown:
                    self.assertEqual((x, z), stairs, f"actor {actor}")

    def test_the_men_bring_the_player_and_the_musharna_in_single_file(self):
        # At line 1: the first man ahead, the player, the Musharna and the second man behind, each a tile from the
        # next, in a straight line
        for end in self.ends:
            with self.subTest(answers=end.answers):
                positions = self.at_line(end, 1)
                tiles = [positions[actor][:2] for actor in (FIRST_MAN, PLAYER, MUSHARNA_ACTOR, SECOND_MAN)]
                for (ax, az), (bx, bz) in zip(tiles, tiles[1:]):
                    self.assertEqual(abs(ax - bx) + abs(az - bz), 1, tiles)
                self.assertTrue(len({x for x, _ in tiles}) == 1 or len({z for _, z in tiles}) == 1, tiles)

    def test_the_men_leave_by_the_stairs_with_the_stairs_sound(self):
        # Each is last seen stepping onto the stairs, with the stairs' sound, and is not in view after line 3
        stairs = self.stairs()
        kaidan = ("sound", value(STAIRS_SOUND, "the test"))
        for end in self.ends:
            with self.subTest(answers=end.answers):
                lab = self.lab(end)
                for man in (FIRST_MAN, SECOND_MAN):
                    hides = [i for i, (kind, detail) in enumerate(lab) if kind == "hide" and detail[0] == man]
                    self.assertEqual(lab[hides[-1]][1][1:], stairs)
                    self.assertEqual([event for event in lab[:hides[-1]] if event[0] == "sound"][-1:], [kaidan])
                self.assertEqual(lab.count(kaidan), 2)
                for _, words, positions in self.balloons(end):
                    if words == DIALOGUE[3][2]:
                        self.assertTrue({FIRST_MAN, SECOND_MAN} <= positions.keys())
                for number in (6, 14, 17):
                    self.assertFalse({FIRST_MAN, SECOND_MAN} & self.at_line(end, number).keys(), f"line {number}")

    def test_alder_does_not_turn_until_the_men_have_gone(self):
        # His back to the room (facing the east wall, whose window he stands at) through lines 1 to 3
        for end in self.ends:
            with self.subTest(answers=end.answers):
                (_, x, z, direction) = self.created(end)[ALDER]
                self.assertEqual(direction, DIRECTIONS["DIR_RIGHT"])
                self.assertIn((x + 1, z), blocked_tiles(LAB), "Alder stands against the east wall")
                for number in (1, 3):
                    self.assertEqual(self.at_line(end, number)[ALDER], (x, z, direction), f"line {number}")

    def test_alder_comes_up_and_the_musharna_shields_the_player(self):
        # By the player's first line after line 3: Alder is nearer the player than at the window, the player has
        # stepped away from him, and the Musharna is on the tile beside the player on Alder's side, facing him
        for end in self.ends:
            with self.subTest(answers=end.answers):
                before, after = self.at_line(end, 3), self.at_line(end, 4 if end.work(self.scene) == TAKEN_BY_FORCE
                                                                    else 5)
                px, pz, _ = after[PLAYER]
                ax, az, _ = after[ALDER]
                self.assertLess(distance(after[ALDER], before[PLAYER]), distance(before[ALDER], before[PLAYER]))
                self.assertGreater(distance(after[ALDER], after[PLAYER]), distance(after[ALDER], before[PLAYER]))
                self.assertEqual(pz, az, "Alder and the player face each other across a row")
                step = 1 if ax > px else -1
                self.assertEqual(after[MUSHARNA_ACTOR][:2], (px + step, pz))
                self.assertEqual(after[ALDER][2], DIRECTIONS["DIR_LEFT" if step > 0 else "DIR_RIGHT"])

    def test_on_taken_by_force_burgh_stands_between_and_fennel_turns_round(self):
        for end in self.ends:
            if end.work(self.scene) != TAKEN_BY_FORCE:
                continue
            with self.subTest(answers=end.answers):
                (_, *fennel) = self.created(end)[FENNEL]
                for number in (9, 10, 11, 14, 17):
                    positions = self.at_line(end, number)
                    (px, pz, _), (ax, az, _), (bx, bz, _) = positions[PLAYER], positions[ALDER], positions[BURGH]
                    self.assertTrue(pz == az == bz and min(px, ax) < bx < max(px, ax), f"line {number}")
                    self.assertEqual(positions[FENNEL][:2], tuple(fennel[:2]), "Fennel stays at the console")
                    self.assertNotEqual(positions[FENNEL][2], fennel[2], "Fennel has turned round")

    def test_on_went_willingly_burgh_and_fennel_stay_where_they_are(self):
        for end in self.ends:
            if end.work(self.scene) == TAKEN_BY_FORCE:
                continue
            with self.subTest(answers=end.answers):
                created = self.created(end)
                for number in range(1, LAST_LINE + 1):
                    if DIALOGUE[number][0] == "F":
                        continue
                    positions = self.at_line(end, number)
                    self.assertEqual(positions[FENNEL], tuple(created[FENNEL][1:]), f"line {number}")
                    self.assertEqual(positions[BURGH][:2], tuple(created[BURGH][1:3]), f"line {number}")
                # Through the arrival and the apology: they move only from the explanation on
                positions = self.at_line(end, EXPLANATION)
                self.assertEqual(positions[FENNEL][:2], tuple(created[FENNEL][1:3]))
                self.assertEqual(positions[BURGH][:2], tuple(created[BURGH][1:3]))

    def test_no_two_actors_stand_on_one_tile(self):
        # At each line in the lab and as the map changes, everyone in view stands on a tile of their own
        for end in self.ends:
            with self.subTest(answers=end.answers):
                moments = [positions for zone, _, _, _, positions in end.said if zone == LAB]
                moments += [positions for zone, positions in end.departures if zone == LAB]
                for positions in moments:
                    tiles = [tile[:2] for _, tile in positions]
                    self.assertEqual(len(tiles), len(set(tiles)), dict(positions))

    def test_only_those_leaving_step_onto_the_stairs(self):
        # The stairs' own tile is not walkable: the men step onto it to go down and are hidden there at once
        stairs = self.stairs()
        for end in self.ends:
            with self.subTest(answers=end.answers):
                onto = [actor for zone, actor, x, z in end.steps if zone == LAB and (x, z) == stairs]
                self.assertEqual(sorted(onto), [FIRST_MAN, SECOND_MAN])

    def test_the_lab_is_silent_through_the_arrival_and_the_apology(self):
        # No script plays music in the lab up to line 17; the zone's music is silence (LabMusic)
        for end in self.ends:
            with self.subTest(answers=end.answers):
                lab = self.lab(end)
                last = self.line_index(end, LAST_LINE)
                self.assertEqual([event for event in lab[:last] if event[0] in ("bgm", "bgm fade")], [])

    # The explanation, the slip and the dive, lines 18 to 64

    def line_index(self, end: Play, number: int) -> int:
        """Where the spec's line of that number is in what the player saw and heard in the lab, its first balloon"""
        lab = self.lab(end)
        lines = [i for i, (kind, _) in enumerate(lab) if kind == "line"]
        words = DIALOGUE[number][2]
        return lines[next(k for k, (_, shown, _) in enumerate(self.balloons(end)) if shown == words)]

    def between(self, end: Play, first: int, last: int | None, kinds: tuple) -> list:
        """What of those kinds the player saw or heard in the lab after line `first` and before line `last` (the end
        of the lab when None)"""
        lab = self.lab(end)
        stop = len(lab) if last is None else self.line_index(end, last)
        return [event for event in lab[self.line_index(end, first) + 1:stop] if event[0] in kinds]

    def test_lines_18_to_64_are_the_spec_s_for_the_way_the_player_came(self):
        # Every balloon of the lab is a line of 1 to 64 for the way the player came, on its speaker with the spec's
        # words, in order: 54 only on taken by force and 55 only on went willingly
        for end in self.ends:
            with self.subTest(answers=end.answers):
                branch = "F" if end.work(self.scene) == TAKEN_BY_FORCE else "W"
                expected = [(SPEAKERS[speaker], words) for number, (only, speaker, words) in sorted(DIALOGUE.items())
                            if 1 <= number <= LAST and only in (None, branch)]
                shown = [(actor, words) for actor, words, _ in self.balloons(end)]
                self.assertEqual(shown, expected)
                self.assertEqual(DIALOGUE[54][0], "F")
                self.assertEqual(DIALOGUE[55][0], "W")
                self.assertIn(DIALOGUE[54 if branch == "F" else 55][2], [words for _, words in shown])
                self.assertNotIn(DIALOGUE[55 if branch == "F" else 54][2], [words for _, words in shown])

    def test_the_scene_offers_no_choice(self):
        for end in self.ends:
            with self.subTest(answers=end.answers):
                self.assertEqual([event for event in self.lab(end) if event[0] in ("answer", "menu")], [])

    def test_the_music_changes_at_lines_18_41_and_53_and_nowhere_else(self):
        # The explanation's piece starts after line 17; the music is cut dead to silence after line 40; the last piece
        # starts after line 52; the only other change is the slow fade with the white
        music = ("bgm", "bgm fade")
        explanation = value(BRIEFING_CONSTANTS_NAMES["EXPLANATION_BGM"], "the test")
        dive = value(BRIEFING_CONSTANTS_NAMES["DIVE_BGM"], "the test")
        self.assertEqual(BRIEFING_CONSTANTS_NAMES["EXPLANATION_BGM"], "SEQ_BGM_E_N_SWAN")
        self.assertEqual(BRIEFING_CONSTANTS_NAMES["DIVE_BGM"], "SEQ_BGM_D_01")
        for end in self.ends:
            with self.subTest(answers=end.answers):
                self.assertEqual(self.between(end, LAST_LINE, EXPLANATION, music), [("bgm", explanation)])
                self.assertEqual(self.between(end, EXPLANATION, 40, music), [])
                self.assertEqual(self.between(end, 40, SLIP, music),
                                 [("bgm fade", 0), ("bgm", value(SILENCE, "the test"))])
                self.assertEqual(self.between(end, SLIP, 52, music), [])
                self.assertEqual(self.between(end, 52, AGREEMENT, music), [("bgm", dive)])
                self.assertEqual(self.between(end, AGREEMENT, LAST, music), [])

    def test_alder_walks_back_to_the_window_as_he_talks_and_turns_from_it_at_line_41(self):
        for end in self.ends:
            with self.subTest(answers=end.answers):
                (_, wx, wz, back) = self.created(end)[ALDER]
                before = self.at_line(end, LAST_LINE)[ALDER]
                self.assertIn(ALDER, self.moving_at_line(end, EXPLANATION), "he walks as he talks")
                self.assertLess(distance(self.at_line(end, 24)[ALDER], (wx, wz)), distance(before, (wx, wz)))
                at_40, at_41 = self.at_line(end, 40)[ALDER], self.at_line(end, SLIP)[ALDER]
                self.assertEqual(at_40[2], back, "his back to the room through the explanation")
                self.assertEqual(at_40[:2], at_41[:2])
                player = self.at_line(end, SLIP)[PLAYER]
                self.assertEqual(at_41[2], DIRECTIONS["DIR_LEFT" if player[0] < at_41[0] else "DIR_RIGHT"],
                                 "he turns to the room")

    def test_fennel_walks_to_the_musharna_which_backs_off_with_its_cry_and_stays(self):
        cry = ("cry", value("SPECIES_MUSHARNA", "the test"))
        for end in self.ends:
            with self.subTest(answers=end.answers):
                (_, *console) = self.created(end)[FENNEL]
                self.assertEqual(self.at_line(end, 27)[FENNEL][:2], tuple(console[:2]), "she speaks from the console")
                before, shying = self.at_line(end, 27), self.at_line(end, 28)
                self.assertEqual(distance(before[MUSHARNA_ACTOR], shying[MUSHARNA_ACTOR]), 1, "it backs off a tile")
                self.assertGreater(distance(shying[MUSHARNA_ACTOR], shying[FENNEL]),
                                   distance(before[MUSHARNA_ACTOR], shying[FENNEL]), "away from her")
                self.assertEqual(self.between(end, 27, 28, ("cry",)), [cry])
                self.assertEqual(distance(self.at_line(end, 30)[FENNEL], self.at_line(end, 30)[MUSHARNA_ACTOR]), 1)
                for number in range(29, AGREEMENT):
                    self.assertEqual(self.at_line(end, number)[MUSHARNA_ACTOR][:2], shying[MUSHARNA_ACTOR][:2],
                                     f"it stays, line {number}")

    def test_at_the_slip_burgh_goes_to_alder_s_side_and_fennel_back_to_the_console(self):
        for end in self.ends:
            with self.subTest(answers=end.answers):
                created = self.created(end)
                positions = self.at_line(end, 43)
                self.assertEqual(distance(positions[BURGH], positions[ALDER]), 1)
                for number in range(47, AGREEMENT):
                    self.assertEqual(self.at_line(end, number)[FENNEL], tuple(created[FENNEL][1:]),
                                     f"at the console and facing it, line {number}")

    def test_the_player_steps_forward_by_themselves_before_line_57(self):
        # The player has not moved since line 17, and is a tile further into the room at line 57
        for end in self.ends:
            with self.subTest(answers=end.answers):
                still = self.at_line(end, LAST_LINE)[PLAYER][:2]
                for number in range(EXPLANATION, 57):
                    if DIALOGUE[number][0] in (None, "F" if end.work(self.scene) == TAKEN_BY_FORCE else "W"):
                        self.assertEqual(self.at_line(end, number)[PLAYER][:2], still, f"line {number}")
                stepped = self.at_line(end, 57)[PLAYER]
                self.assertEqual(distance(stepped, still), 1)
                self.assertGreater(stepped[0], still[0], "toward the room")

    def test_the_dive_puts_everyone_in_place_and_nobody_on_the_bed(self):
        # From line 61 to the end: the player beside the bed, the Musharna beside the machine, Fennel beside the
        # console and facing it, Alder and Burgh further from the bed than the player
        blocked = blocked_tiles(LAB)
        self.assertTrue(BED | MACHINE | {CONSOLE} <= blocked, "the furniture is not walkable")
        console_side = {(CONSOLE[0] + dx, CONSOLE[1] + dz): direction for (dx, dz), direction in
                        (((1, 0), "DIR_LEFT"), ((-1, 0), "DIR_RIGHT"), ((0, 1), "DIR_UP"), ((0, -1), "DIR_DOWN"))}
        for end in self.ends:
            with self.subTest(answers=end.answers):
                for number in range(61, LAST + 1):
                    positions = self.at_line(end, number)
                    bedside = min(distance(positions[PLAYER], tile) for tile in BED)
                    self.assertEqual(bedside, 1, f"line {number}")
                    self.assertEqual(min(distance(positions[MUSHARNA_ACTOR], tile) for tile in MACHINE), 1)
                    self.assertEqual(DIRECTIONS[console_side[positions[FENNEL][:2]]], positions[FENNEL][2])
                    for actor in (ALDER, BURGH):
                        self.assertGreater(min(distance(positions[actor], tile) for tile in BED), bedside + 1)
                for zone, actor, x, z in end.steps:
                    if zone == LAB:
                        self.assertNotIn((x, z), BED, f"actor {actor}")

    def test_the_musharna_cries_the_room_shakes_once_and_all_fades_to_white(self):
        # After line 64, the Musharna's cry: one shake, then the screen fades to white with the music fading
        # alongside, before the map changes
        cry = ("cry", value("SPECIES_MUSHARNA", "the test"))
        for end in self.ends:
            with self.subTest(answers=end.answers):
                self.assertEqual(self.between(end, 63, LAST, ("cry",)), [cry])
                after = self.between(end, LAST, None, ("shake", "fade", "bgm fade", "bgm", "line"))
                self.assertEqual([kind for kind, _ in after], ["shake", "fade", "bgm fade"])
                (_, shake), (_, fade), (_, frames) = after
                self.assertEqual(shake[1], BRIEFING_CONSTANTS["SHAKE_STRENGTH"])
                self.assertEqual(fade, ("out", "white"))
                self.assertGreater(frames, 0)
                self.assertEqual(len([event for event in self.lab(end) if event[0] == "shake"]), 1)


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
