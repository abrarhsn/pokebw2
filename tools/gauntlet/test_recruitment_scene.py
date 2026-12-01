"""The Recruitment scene, read back from the built ROM's scripts and events: a new game leaves the scene to be played,
the player's house starts it on that state and on no other, and every way through the scene's scripts, across both of
its map changes, ends back in the house with the scene played, its outcome recorded and none of its actors left. It
needs a build (`ninja`) and skips without one.

    .venv/bin/python -m unittest tools.gauntlet.test_recruitment_scene

The test plays a new game on the built data (`NewGame`): the new game's setup script, then the field of the zone
where a new game starts, which runs a reserved script first and otherwise the zone's map script condition that holds
(`CheckReserveEventScriptCall`, field/map/map_event.c), until the field is left to the player. A script is followed
along every way it can go: a yes or no question both ways, and a comparison both ways unless the walk knows the
variable. Saved works start at 0, as on a new save, and a script's own variables are unknown until it sets them.

A ROM built with the designer's switch (`configure.py --skip-recruitment-scene`) starts a new game past the scene, in
the state the scene leaves. The test tells which build it reads from the way the build was configured, which
build.ninja's rule that configures it again keeps. On that build the scene's scripts are still there, so the scene is
played from its start instead, and `PastTheScene` checks that the new game leaves what the scene leaves.
"""
import csv
import json
import re
import struct
import tempfile
import unittest
from dataclasses import dataclass, replace
from pathlib import Path

from tools.data.datajson import value
from tools.data.event_data import events_json
from tools.data.gen_constants import load, ordered_names
from tools.data.narc import read_narc
from tools.gauntlet.reachability_check import START
from tools.script.field_script import ScriptFile, load_commands, script_header

ROOT = Path(__file__).resolve().parents[2]
BUILD = ROOT / "build/b2_us"
NEW_GAME = BUILD / "res/field/scripts/global_new_game.bin"
ZONE_HEADERS = BUILD / "files/a/0/1/2"
SCRIPTS = BUILD / "files/a/0/5/6"
EVENTS = BUILD / "files/a/1/2/6"
# A zone header's size, and where it holds its script file and its events file
ZONE_SIZE = 48
ZONE_SCRIPTS = 6
ZONE_EVENTS = 0x16

HOUSE = "ZONE_ASPERTIA_CITY_2"
CITY = "ZONE_ASPERTIA_CITY"
SCENE = "EVENT_WORK_GAUNTLET_RECRUITMENT_SCENE"
# The scene's constants, which its scripts and Gauntlet's C share, and the directions they name
SCENE_HEADER = ROOT / "include/constants/gauntlet_recruitment_scene.h"
DIRECTIONS_HEADER = ROOT / "include/constants/directions.h"


def defines(header: Path, prefix: str, others: dict[str, int] | None = None) -> dict[str, int]:
    """The header's `#define PREFIXNAME value` lines, by NAME, a value being a number, a name of `others` or a
    generated constant's name"""
    found = {}
    for name, number in re.findall(rf"^#define {prefix}(\w+) (\w+)$", header.read_text(), re.MULTILINE):
        if number[0].isdigit():
            found[name] = int(number, 0)
        elif number in (others or {}):
            found[name] = others[number]
        else:
            found[name] = value(number, str(header))
    return found


DIRECTIONS = {f"DIR_{name}": number for name, number in defines(DIRECTIONS_HEADER, "DIR_").items()}
SCENE_CONSTANTS = defines(SCENE_HEADER, "RECRUITMENT_SCENE_", DIRECTIONS)
# The scene's four states. A save from before the scene existed has the work at 0
NOT_IN_PLAY = SCENE_CONSTANTS["NOT_IN_PLAY"]
TO_BE_PLAYED = SCENE_CONSTANTS["TO_BE_PLAYED"]
WENT_WILLINGLY = SCENE_CONSTANTS["WENT_WILLINGLY"]
TAKEN_BY_FORCE = SCENE_CONSTANTS["TAKEN_BY_FORCE"]
OUTCOMES = {WENT_WILLINGLY, TAKEN_BY_FORCE}
# The bedroom's tile and facing, where a new game starts and where the scene ends: (x, z, direction)
BEDROOM = (SCENE_CONSTANTS["BEDROOM_X"], SCENE_CONSTANTS["BEDROOM_Z"], SCENE_CONSTANTS["BEDROOM_DIRECTION"])
# The quiet track, which starts in the house when the view shows the parents and goes on into the city
QUIET_BGM = SCENE_CONSTANTS.get("QUIET_BGM")
# A door's animations (FieldPropHandle_CallAnimCommand's), which play its sound too
DOOR_OPENS = 0
DOOR_CLOSES = 1
# A warp's position in an events file, in sixteenths of a tile
WARP_GRID = 16
# YesNoWindow's answers, and the outcome each records
YES = 0
NO = 1
OUTCOME_OF_ANSWER = {YES: WENT_WILLINGLY, NO: TAKEN_BY_FORCE}
# The two men of the city, by the ids docs/scripts.md gives them: the first does the talking, the second watches the
# Musharna
FIRST_MAN = 225
SECOND_MAN = 226
# What a refusal brings out: the sound of a Poké Ball opening, and the Pokémon whose cry follows it
POKE_BALL_OPENING = "SEQ_SE_BOWA2"
MACHAMP = "SPECIES_MACHAMP"
MUSHARNA = "SPECIES_MUSHARNA"
# The player, the city's Musharna and the Machamp, by their actor ids (docs/scripts.md)
PLAYER = 255
CITY_MUSHARNA = 224
LEFT_MACHAMP = 227
RIGHT_MACHAMP = 228
# What the house's music fades into
SILENCE = "SEQ_BGM_SILENCE_FIELD"

# The spec, whose dialogue the scene's words are, and the text banks of the zones the scene plays in, whose lines are
# numbered in their order
SPEC = ROOT / ".scratch/recruitment-scene/spec.md"
TEXT_BANKS = {HOUSE: ROOT / "res/text/script/gauntlet_aspertia_city_2.txt",
              CITY: ROOT / "res/text/script/gauntlet_aspertia_city.txt"}
# Who says the spec's lines in the city, by actor id
SPEAKERS = {"Player": PLAYER, "First man": FIRST_MAN, "Second man": SECOND_MAN}
# The first of the dialogue's lines spoken in the city: the player's thought at the foot of the outlook's stairs
FIRST_CITY_LINE = 12

# The field's camera areas, by the zone that has them (ZONE_CAMERA_ASSIGNMENTS, system/zone/zone_data.c): rectangles
# of tiles where the camera leaves the field's usual one (tools/data/camera_area_data.py)
ZONE_DATA_C = ROOT / "src/system/zone/zone_data.c"
CAMERA_AREAS = ROOT / "res/field/cameras/areas"
# The terrain: the zones' headers, their matrices of maps, the maps' terrain, and the flag of a tile no one walks on
ZONE_HEADERS_JSON = ROOT / "res/field/zones"
MATRICES = ROOT / "res/field/matrices"
MAP_MODELS = ROOT / "res/field/maps/models"
MAP_TILES = 32
TILE_FLAG_COLLISION = defines(ROOT / "include/field/map/map_attribute.h", "TILE_FLAG_")["COLLISION"]

# The movements a movement list holds (constants/movements.h): facing, walking and walking on the spot, each four in
# DIR_ order, and the flag that keeps the facing while walking
MOVEMENTS = defines(ROOT / "include/constants/movements.h", "MOVEMENT_")
MOVEMENT_END = 0xFE
FACES = range(MOVEMENTS["FACE_UP"], MOVEMENTS["FACE_RIGHT"] + 1)
WALKS = range(MOVEMENTS["WALK_UP_32F"], MOVEMENTS["WALK_RIGHT_2F"] + 1)
STAYS = range(MOVEMENTS["STAY_WALK_UP_32F"], MOVEMENTS["STAY_WALK_RIGHT_2F"] + 1)
STEPS = {DIRECTIONS["DIR_UP"]: (0, -1), DIRECTIONS["DIR_DOWN"]: (0, 1), DIRECTIONS["DIR_LEFT"]: (-1, 0),
         DIRECTIONS["DIR_RIGHT"]: (1, 0)}

# The variables from which a script's own begin, which the walk doesn't know until the script sets them
LOCAL_VARS_START = 0x8000
# The comparisons of VMJumpIf and VMCallIf (constants/field_script.h), by the result of a comparison they accept
COMPARISONS = {0: {"lt"}, 1: {"eq"}, 2: {"gt"}, 3: {"lt", "eq"}, 4: {"gt", "eq"}, 5: {"lt", "gt"}}
# How far one way through may go before the walk calls it endless
MAX_STEPS = 20000
MAX_SCRIPTS = 16

# The configure step's flag that starts a new game past the scene, the designer's switch
SWITCH = "--skip-recruitment-scene"


def built_past_the_scene(ninja: Path = ROOT / "build.ninja") -> bool:
    """Whether the build was configured with the designer's switch, as build.ninja's rule that configures it again
    keeps every flag the configure step was given"""
    if not ninja.exists():
        return False
    command = re.search(r"^rule configure\n  command = (.*)$", ninja.read_text(), re.MULTILINE)
    return command is not None and SWITCH in command.group(1).split()


PAST_THE_SCENE = built_past_the_scene()

# A line of the spec's dialogue: an answer it follows, if any, its speaker with what the spec says of them, and its
# words
DIALOGUE_LINE = re.compile(r"^(?:(Yes|No)[.,] (?:[^:]*: )?)?(Player|First man|Second man|Dad|Mom)[^:]*: (.*)$")


def dialogue() -> tuple[dict[int, tuple], str]:
    """The spec's dialogue: its spoken lines by number, each (the answer it follows or None, speaker, words), and the
    words the box of the Musharna's cry shows"""
    section = SPEC.read_text().split("The dialogue, as agreed", 1)[1].split("\n\n", 2)[1]
    lines, cry = {}, None
    for number, text in re.findall(r"^(\d+)\. (.*)$", section, re.MULTILINE):
        match = DIALOGUE_LINE.match(text)
        if match is None:
            cry = text.split(": ", 1)[1]
            continue
        answer, speaker, words = match.groups()
        lines[int(number)] = ({"Yes": YES, "No": NO}.get(answer), speaker, words)
    return lines, cry


def text_bank(zone: str) -> list[str]:
    """A zone's text bank, by text ID, each line as it reads: without its pauses and new lines, and with the player's
    name as the spec writes it"""
    return [re.sub(r"\{be0\d\}", "", line.split(" = ", 1)[1]).replace("\\n", " ").replace("{0100:0}", "{player}")
            for line in TEXT_BANKS[zone].read_text().splitlines() if " = " in line]


def blocked_tiles(zone: str) -> set[tuple[int, int]]:
    """The tiles of the zone's map that the terrain marks as not walkable (TILE_FLAG_COLLISION in the flags, the upper
    half of each tile_type of a map's terrain_0.csv), by the zone's matrix of maps, each a square of MAP_TILES tiles"""
    header = json.loads((ZONE_HEADERS_JSON / f"{zone.removeprefix('ZONE_').lower()}.json").read_text())
    matrix = json.loads((MATRICES / f"{header['matrix'].removeprefix('MAP_MATRIX_').lower()}.json").read_text())
    blocked = set()
    for row, names in enumerate(matrix["maps"]):
        for column, name in enumerate(names):
            if name is None:
                continue
            terrain = MAP_MODELS / name.removeprefix("MAP_MODEL_").lower() / "terrain_0.csv"
            with terrain.open(newline="") as rows:
                for tile in csv.DictReader(rows):
                    if (int(tile["tile_type"]) >> 16) & TILE_FLAG_COLLISION:
                        blocked.add((column * MAP_TILES + int(tile["x"]), row * MAP_TILES + int(tile["z"])))
    return blocked


def camera_rectangles(zone: str) -> list[tuple[int, int, int, int]]:
    """The rectangles of tiles where the zone's camera leaves the field's usual one: (x, z, width, height)"""
    match = re.search(rf"\{{ {zone}, (\d+) \}}", ZONE_DATA_C.read_text())
    if match is None:
        return []
    rectangles = []
    for area in json.loads((CAMERA_AREAS / f"{int(match.group(1)):03}.json").read_text())["areas"]:
        if area["shape"] != "rect":
            raise AssertionError(f"{zone}'s camera has a ring, which the test doesn't read")
        # A rectangle one tile wide gives its width and height in the next two fields (FieldCameraAreaCalculation_
        # RECT_CheckColl)
        width, height = ((area["grid_h"], area["unk06"]) if area["grid_w"] == 1
                         else (area["grid_w"], area["grid_h"]))
        rectangles.append((area["grid_x"], area["grid_z"], width, height))
    return rectangles


@dataclass(frozen=True)
class Play:
    """Where one way through a new game has got to"""
    zone: str
    works: tuple = ()  # (variable, value) pairs, the saved ones and the script's own
    flags: frozenset = frozenset()
    reserved: int | None = None
    # The zones the player has been in, the scripts the field has started, and the answers given, in order
    zones: tuple = ()
    scripts: tuple = ()
    answers: tuple = ()
    # What the player has seen and heard, in order: ("line", actor), ("message", text) for a box on no actor,
    # ("sound", sound effect), ("cry", species), ("answer", answer), ("arrive", (zone, x, z, direction)) on a map
    # change, ("prop", (prop, x, z, animation)) for a prop's animation, which plays its sound, ("scream", (zone,
    # text)) for a line in the box of a Pokémon's cry, ("bgm", music) when a script plays music, ("bgm fade", frames)
    # when it fades the music out, and ("camera", None) when the view moves
    heard: tuple = ()
    # Where each actor the walk has placed stands and faces: (actor, (x, z, direction)) pairs. A map change places the
    # player, ActorNew and ActorSetGPosition an actor, and a movement list moves it
    positions: tuple = ()
    # Each line shown, with where everyone stood: (zone, kind, actor or None, text, positions), the kind being
    # "balloon" on an actor, "box" on none, or "scream" in the box of a cry
    said: tuple = ()
    # Each tile an actor steps onto in a movement list, in order: (zone, actor, x, z)
    steps: tuple = ()

    def at(self, actor: int) -> tuple | None:
        return dict(self.positions).get(actor)

    def with_position(self, actor: int, position: tuple | None) -> "Play":
        positions = {**dict(self.positions), actor: position}
        return replace(self, positions=tuple(sorted((k, v) for k, v in positions.items() if v is not None)))

    def saying(self, kind: str, actor: int | None, text: int) -> "Play":
        return replace(self, said=(*self.said, (self.zone, kind, actor, text, self.positions)))

    def after_the_answer(self) -> tuple:
        """What the player has seen and heard since the last answer"""
        answers = [i for i, (kind, _) in enumerate(self.heard) if kind == "answer"]
        return self.heard[answers[-1] + 1:] if answers else ()

    def arrivals(self) -> list[tuple[int, tuple]]:
        """Each map change, with where it is in what the player has seen and heard: (index, (zone, x, z, direction))"""
        return [(i, arrival) for i, (kind, arrival) in enumerate(self.heard) if kind == "arrive"]

    def since_arriving(self, index: int) -> tuple:
        """What the player has seen and heard since the map change at that index, up to the next one"""
        later = [i for i, _ in self.arrivals() if i > index]
        return self.heard[index + 1:later[0] if later else len(self.heard)]

    def work(self, var: int) -> int | None:
        found = dict(self.works)
        if var in found:
            return found[var]
        return None if var >= LOCAL_VARS_START else 0

    def with_work(self, var: int, number: int | None) -> "Play":
        works = {**dict(self.works), var: number}
        return replace(self, works=tuple(sorted((k, v) for k, v in works.items() if v is not None)))


@dataclass
class Thread:
    """A script running: its file, where it is, its calls and the last comparison's result"""
    file: str
    pc: int
    stack: tuple = ()
    comparison: str | None = None
    steps: int = 0
    # The props it has a handle on, by the variable that holds the handle: (prop, x, z)
    handles: tuple = ()


class NewGame:
    def __init__(self):
        base, _, _, _ = load_commands()
        self.commands = base
        self.zones = ordered_names("zones")
        (headers,) = read_narc(ZONE_HEADERS.read_bytes())
        self.headers = headers
        self.script_archive = read_narc(SCRIPTS.read_bytes())
        self.event_archive = read_narc(EVENTS.read_bytes())
        self.script_files = {number: name for name, number in load("field_scripts").items()}
        self.files: dict[str, tuple[ScriptFile, list[int]]] = {}
        self.add_file("SCRIPTS_GLOBAL_NEW_GAME", NEW_GAME.read_bytes())

    def add_file(self, name: str, data: bytes):
        entries, _, _ = script_header(data)
        self.files[name] = (ScriptFile(data, self.commands, None), entries)

    def header(self, zone: str, offset: int) -> int:
        return struct.unpack_from("<H", self.headers, ZONE_SIZE * self.zones.index(zone) + offset)[0]

    def zone_script_file(self, zone: str) -> str:
        number = self.header(zone, ZONE_SCRIPTS)
        name = self.script_files[number]
        if name not in self.files:
            self.add_file(name, self.script_archive[number])
        return name

    def events(self, zone: str) -> dict:
        return events_json(self.event_archive[self.header(zone, ZONE_EVENTS)])

    def conditions(self, zone: str) -> list[tuple[int, int, int]]:
        """The zone's map script conditions: (variable, value, script ID)"""
        return [(value(condition["var"], zone), condition["value"], condition["script"])
                for script in self.events(zone)["init_scripts"] if script["type"] == 1
                for condition in script["conditions"]]

    # Playing

    def setup(self) -> list[Play]:
        """Every way the new game's setup can leave the save, before the first field"""
        return self.run(Play(zone=START, zones=(START,)), Thread("SCRIPTS_GLOBAL_NEW_GAME",
                                                                 self.files["SCRIPTS_GLOBAL_NEW_GAME"][1][0]))

    def play(self) -> list[Play]:
        """Every way a new game can go, up to where the field is left to the player"""
        return [end for play in self.setup() for end in self.field(play)]

    def field(self, play: Play) -> list[Play]:
        """Every way the field can go from here, until no script starts"""
        if len(play.scripts) > MAX_SCRIPTS:
            raise AssertionError(f"scripts start one after another without end: {play.scripts}")
        file = self.zone_script_file(play.zone)
        if play.reserved is not None:
            script = play.reserved
            play = replace(play, reserved=None)
        else:
            script = next((script for var, number, script in self.conditions(play.zone)
                           if play.work(var) == number), None)
            if script is None:
                return [play]
        entries = self.files[file][1]
        if not 1 <= script <= len(entries):
            raise AssertionError(f"{play.zone} starts script {script}, which {file} doesn't have")
        play = replace(play, scripts=(*play.scripts, (play.zone, script)))
        return [end for ended in self.run(play, Thread(file, entries[script - 1])) for end in self.field(ended)]

    def run(self, play: Play, thread: Thread) -> list[Play]:
        """Every way a script can end, each with what it left"""
        ends = []
        pending = [(play, thread)]
        while pending:
            play, thread = pending.pop()
            script = self.files[thread.file][0]
            while True:
                thread.steps += 1
                if thread.steps > MAX_STEPS:
                    raise AssertionError(f"a script of {thread.file} runs without end")
                decoded = script.decode(thread.pc)
                if decoded is None:
                    raise AssertionError(f"{thread.file} has no command at {thread.pc:#x}")
                command, args, end = decoded
                name = command.name
                thread.pc = end
                if name in ("VMHalt", "RTEndGlobal"):
                    ends.append(play)
                    break
                if name == "VMReturn":
                    thread.pc, thread.stack = thread.stack[-1], thread.stack[:-1]
                elif name == "VMCall":
                    thread.pc, thread.stack = args[0], (*thread.stack, end)
                elif name == "VMJump":
                    thread.pc = args[0]
                elif name in ("VMJumpIf", "VMCallIf"):
                    taken = self.branch(thread.comparison, args[0])
                    if taken is None:
                        other = replace(thread)
                        pending.append((play, other))
                        taken = True
                    if taken:
                        if name == "VMCallIf":
                            thread.stack = (*thread.stack, end)
                        thread.pc = args[1]
                elif name == "WorkSetConst":
                    play = play.with_work(args[0], args[1])
                elif name == "WorkCmpConst":
                    known = play.work(args[0])
                    thread.comparison = None if known is None else (
                        "lt" if known < args[1] else "eq" if known == args[1] else "gt")
                elif name in ("WorkSet", "WorkAdd"):
                    if args[0] < LOCAL_VARS_START:
                        raise AssertionError(f"the walk doesn't follow {name} on a saved work, in {thread.file}")
                    play = play.with_work(args[0], None)
                elif name == "YesNoWindow":
                    pending.append((replace(play, answers=(*play.answers, NO), heard=(*play.heard, ("answer", NO)))
                                    .with_work(args[0], NO), replace(thread)))
                    play = replace(play, answers=(*play.answers, YES),
                                   heard=(*play.heard, ("answer", YES))).with_work(args[0], YES)
                elif name == "ActorMessage":
                    play = replace(play, heard=(*play.heard, ("line", args[2]))).saying("balloon", args[2], args[1])
                elif name == "InfoMessage":
                    play = replace(play, heard=(*play.heard, ("message", args[0]))).saying("box", None, args[0])
                elif name == "ScreamMessage":
                    play = replace(play, heard=(*play.heard, ("scream", (play.zone, args[0])))).saying(
                        "scream", None, args[0])
                elif name == "BGMPlay":
                    play = replace(play, heard=(*play.heard, ("bgm", args[0])))
                elif name == "BGMFadeOut":
                    play = replace(play, heard=(*play.heard, ("bgm fade", args[0])))
                elif name == "EvCameraMoveTo":
                    play = replace(play, heard=(*play.heard, ("camera", None)))
                elif name == "ActorNew":
                    x, z, direction, actor = args[:4]
                    play = play.with_position(actor, (x, z, direction))
                elif name == "ActorSetGPosition":
                    actor, x, _, z, direction = args
                    play = play.with_position(actor, (x, z, direction))
                elif name == "ActorCommandExec":
                    position, tiles = self.moved(thread.file, args[1], play.at(args[0]))
                    play = replace(play.with_position(args[0], position),
                                   steps=(*play.steps, *((play.zone, args[0], x, z) for x, z in tiles)))
                elif name == "BMCreateHandleByGPosition":
                    thread.handles = (*thread.handles, (args[0], tuple(args[1:4])))
                elif name == "BMHndAudioVisualAnimPlay":
                    prop = dict(thread.handles).get(args[0])
                    if prop is None:
                        raise AssertionError(f"{thread.file} animates a prop it has no handle on")
                    play = replace(play, heard=(*play.heard, ("prop", (*prop, args[1]))))
                elif name == "SEPlay":
                    play = replace(play, heard=(*play.heard, ("sound", args[0])))
                elif name == "PVPlay":
                    play = replace(play, heard=(*play.heard, ("cry", args[0])))
                elif name == "FlagSet":
                    play = replace(play, flags=play.flags | {args[0]})
                elif name == "FlagReset":
                    play = replace(play, flags=play.flags - {args[0]})
                elif name == "RTReserveScript":
                    play = replace(play, reserved=args[0])
                elif name.startswith("MapChange"):
                    if name != "MapChangeCore":
                        raise AssertionError(f"the walk doesn't follow {name}, in {thread.file}")
                    zone = self.zones[args[0]]
                    play = replace(play, zone=zone, zones=(*play.zones, zone), positions=(),
                                   heard=(*play.heard, ("arrive", (zone, args[1], args[3], args[4]))))
                    play = play.with_position(PLAYER, (args[1], args[3], args[4]))
                elif name in ("RTCallGlobal", "RTCall"):
                    raise AssertionError(f"the walk doesn't follow {name}, in {thread.file}")
        return ends

    def moved(self, file: str, movement: int, position: tuple | None) -> tuple[tuple | None, list[tuple[int, int]]]:
        """Where an actor stands after the movement list at that offset of the file, from where it stood, and each tile
        it steps onto on the way; an actor the walk hasn't placed stays unplaced. A scripted movement checks no
        collision, so it goes where it is drawn"""
        if position is None:
            return None, []
        data = self.files[file][0].data
        x, z, facing = position
        locked = False
        tiles = []
        while True:
            action, count = struct.unpack_from("<HH", data, movement)
            movement += 4
            if action == MOVEMENT_END:
                return (x, z, facing), tiles
            if action == MOVEMENTS["SET_FACE_DIRECTION_LOCK_FLAG"]:
                locked = True
            elif action == MOVEMENTS["CLEAR_FACE_DIRECTION_LOCK_FLAG"]:
                locked = False
            elif action in FACES:
                facing = action - FACES.start
            elif action in WALKS or action in STAYS:
                direction = (action - (WALKS.start if action in WALKS else STAYS.start)) % len(STEPS)
                if action in WALKS:
                    for _ in range(count):
                        x, z = x + STEPS[direction][0], z + STEPS[direction][1]
                        tiles.append((x, z))
                if not locked:
                    facing = direction

    @staticmethod
    def branch(comparison: str | None, condition: int) -> bool | None:
        if comparison is None or condition not in COMPARISONS:
            return None
        return comparison in COMPARISONS[condition]


@unittest.skipUnless(NEW_GAME.exists() and EVENTS.exists() and SCRIPTS.exists(), "needs a build of the Black 2 ROM")
class RecruitmentScene(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.game = NewGame()
        cls.scene = value(SCENE, "the test")
        starts = cls.game.setup()
        if PAST_THE_SCENE:
            # The new game starts past the scene, whose scripts are still built: the scene is played from its start
            starts = [play.with_work(cls.scene, TO_BE_PLAYED) for play in starts]
        cls.ends = [end for play in starts for end in cls.game.field(play)]

    def test_a_new_game_starts_in_the_house(self):
        self.assertEqual(START, HOUSE)

    @unittest.skipIf(PAST_THE_SCENE, f"the build starts a new game past the scene ({SWITCH})")
    def test_a_new_game_leaves_the_scene_to_be_played(self):
        for play in self.game.setup():
            self.assertEqual(play.work(self.scene), TO_BE_PLAYED)

    def test_the_house_starts_the_scene_on_its_state_alone(self):
        on_scene = [(zone, number) for zone in (HOUSE, CITY)
                    for var, number, _ in self.game.conditions(zone) if var == self.scene]
        self.assertEqual(on_scene, [(HOUSE, TO_BE_PLAYED)])
        for state in (NOT_IN_PLAY, WENT_WILLINGLY, TAKEN_BY_FORCE):
            for zone in (HOUSE, CITY):
                with self.subTest(state=state, zone=zone):
                    play = Play(zone=zone).with_work(self.scene, state)
                    self.assertEqual(self.game.field(play), [play], "no script starts")

    @unittest.skipIf(PAST_THE_SCENE, f"the build starts a new game past the scene ({SWITCH})")
    def test_a_new_game_begins_with_the_scene(self):
        scene_script = next(script for var, number, script in self.game.conditions(HOUSE)
                            if var == self.scene and number == TO_BE_PLAYED)
        for end in self.ends:
            self.assertEqual(end.scripts[0], (HOUSE, scene_script))

    def test_every_way_through_the_scene_ends_in_the_house_with_it_played(self):
        self.assertTrue(self.ends)
        for end in self.ends:
            with self.subTest(answers=end.answers):
                self.assertEqual(end.zone, HOUSE, "the scene ends in the house")
                self.assertIn(CITY, end.zones, "the scene goes through the city")
                self.assertIn(end.work(self.scene), OUTCOMES)
                self.assertIsNone(end.reserved, "no script is left reserved")

    def test_the_scene_ends_on_the_tile_where_a_new_game_starts(self):
        # The bedroom's tile and facing are the ones a new game starts on, which the switch's build gives control on
        for end in self.ends:
            with self.subTest(answers=end.answers):
                self.assertEqual(end.arrivals()[-1][1], (HOUSE, *BEDROOM))

    def test_the_bedroom_only_fades_in_and_gives_control(self):
        # Nothing is said once the scene is over, as on a new game of the switch's build
        for end in self.ends:
            with self.subTest(answers=end.answers):
                index, _ = end.arrivals()[-1]
                shown = [event for event in end.since_arriving(index) if event[0] in ("line", "message")]
                self.assertEqual(shown, [])

    def test_the_player_steps_out_of_the_front_door(self):
        # The city's part starts on the house's door, which opens with its own animation and sound and closes behind
        # the player and the Musharna before anyone speaks
        (door,) = [(warp["grid"]["x"] // WARP_GRID, warp["grid"]["z"] // WARP_GRID)
                   for warp in self.game.events(CITY)["warps"] if warp["zone"] == HOUSE]
        for end in self.ends:
            with self.subTest(answers=end.answers):
                (index, (_, x, z, _)), = [(i, arrival) for i, arrival in end.arrivals() if arrival[0] == CITY]
                self.assertEqual((x, z), door, "the player arrives on the front door")
                since = end.since_arriving(index)
                first_line = next((i for i, (kind, _) in enumerate(since) if kind == "line"), len(since))
                door_animations = [event[1][3] for event in since[:first_line]
                                   if event[0] == "prop" and event[1][1:3] == door]
                self.assertEqual(door_animations, [DOOR_OPENS, DOOR_CLOSES])

    def test_an_answer_records_its_outcome(self):
        for end in self.ends:
            if end.answers:
                with self.subTest(answers=end.answers):
                    self.assertEqual(end.work(self.scene), OUTCOME_OF_ANSWER[end.answers[-1]])

    def test_the_player_answers_the_men_yes_or_no(self):
        self.assertEqual({end.answers[-1] for end in self.ends if end.answers}, {YES, NO},
                         "both answers are ways through the scene")
        for end in self.ends:
            with self.subTest(answers=end.answers):
                self.assertEqual(len(end.answers), 1, "the scene asks one question")

    def test_yes_goes_willingly_and_no_is_taken_by_force(self):
        outcomes = {answer: {end.work(self.scene) for end in self.ends if end.answers == (answer,)}
                    for answer in (YES, NO)}
        self.assertEqual(outcomes, {YES: {WENT_WILLINGLY}, NO: {TAKEN_BY_FORCE}})

    def test_the_men_answer_a_refusal_before_anything_else_happens(self):
        # The first man says it is a shame, the second that they weren't really asking, and only then a ball opens
        for end in self.ends:
            if end.answers == (NO,):
                with self.subTest(answers=end.answers):
                    after = end.after_the_answer()
                    first_sound = next((i for i, (kind, _) in enumerate(after) if kind != "line"), len(after))
                    self.assertEqual(after[:first_sound], (("line", FIRST_MAN), ("line", SECOND_MAN)))

    def test_a_refusal_brings_out_two_machamp_each_from_a_poke_ball(self):
        ball = ("sound", value(POKE_BALL_OPENING, "the test"))
        machamp = ("cry", value(MACHAMP, "the test"))
        for end in self.ends:
            if end.answers == (NO,):
                with self.subTest(answers=end.answers):
                    heard = [event for event in end.after_the_answer() if event in (ball, machamp)]
                    self.assertEqual(heard, [ball, machamp, ball, machamp])

    def test_going_willingly_brings_out_no_machamp(self):
        ball = ("sound", value(POKE_BALL_OPENING, "the test"))
        machamp = ("cry", value(MACHAMP, "the test"))
        for end in self.ends:
            if end.answers == (YES,):
                with self.subTest(answers=end.answers):
                    self.assertNotIn(ball, end.heard)
                    self.assertNotIn(machamp, end.heard)

    def test_the_scene_leaves_none_of_its_actors(self):
        for end in self.ends:
            for zone in (HOUSE, CITY):
                for npc in self.game.events(zone)["npcs"]:
                    with self.subTest(zone=zone, npc=npc["id"], answers=end.answers):
                        self.assertNotEqual(npc["flag"], 0, "the actor has a flag that hides it")
                        self.assertIn(value(npc["flag"], zone), end.flags, "the actor is hidden")

    @unittest.skipIf(PAST_THE_SCENE, f"the build starts a new game past the scene ({SWITCH})")
    def test_the_house_s_actors_stand_in_place_when_the_scene_starts(self):
        npcs = self.game.events(HOUSE)["npcs"]
        self.assertTrue({"OBJ_CODE_MOM", "OBJ_CODE_MUSHARNA"} <= {npc["model"] for npc in npcs},
                        "Mom and the player's Musharna are events of the house")
        for play in self.game.setup():
            for npc in npcs:
                with self.subTest(npc=npc["id"]):
                    self.assertNotIn(value(npc["flag"], HOUSE), play.flags, "the actor is there at the first fade-in")

    def test_the_scene_does_not_start_again(self):
        for end in self.ends:
            for zone in (HOUSE, CITY):
                with self.subTest(zone=zone, answers=end.answers):
                    play = replace(end, zone=zone)
                    self.assertEqual(self.game.field(play), [play], "no script starts")

    # What the city shows and the house plays, against the spec

    @staticmethod
    def balloons(end: Play, zone: str) -> list[tuple]:
        """The balloons shown in the zone, in order: (actor, text, where everyone stood)"""
        return [(actor, text, dict(positions)) for shown_zone, kind, actor, text, positions in end.said
                if shown_zone == zone and kind == "balloon"]

    def talk(self, end: Play) -> list[tuple]:
        """The city's balloons from the first man's first line on, the talk: (actor, text, where everyone stood)"""
        balloons = self.balloons(end, CITY)
        first = next(i for i, (actor, _, _) in enumerate(balloons) if actor == FIRST_MAN)
        return balloons[first:]

    def test_the_city_s_lines_are_the_spec_s_in_order_and_words(self):
        # The player's thought, the men's lines and the player's questions, each from a balloon on its speaker
        lines, _ = dialogue()
        bank = text_bank(CITY)
        for end in self.ends:
            with self.subTest(answers=end.answers):
                expected = [(SPEAKERS[speaker], words) for number, (answer, speaker, words) in sorted(lines.items())
                            if number >= FIRST_CITY_LINE and answer in (None, *end.answers)]
                shown = [(actor, bank[text]) for actor, text, _ in self.balloons(end, CITY)]
                self.assertEqual(shown, expected)

    def test_both_of_the_musharna_s_cries_show_its_line(self):
        # Each cry of the Musharna shows its line in the box of a cry before anything else is said: once in the house,
        # and again as it is carried off on a refusal
        _, cry = dialogue()
        musharna = ("cry", value(MUSHARNA, "the test"))
        shown = ("line", "message", "scream")
        for end in self.ends:
            with self.subTest(answers=end.answers):
                cries = [i for i, event in enumerate(end.heard) if event == musharna]
                self.assertEqual(len(cries), {YES: 1, NO: 2}[end.answers[-1]])
                for i in cries:
                    kind, detail = next(event for event in end.heard[i + 1:] if event[0] in shown)
                    self.assertEqual(kind, "scream")
                    zone, text = detail
                    self.assertEqual(text_bank(zone)[text], cry)

    def house(self, end: Play) -> tuple:
        """What the player saw and heard in the house, up to the map change into the city"""
        return end.heard[:end.arrivals()[0][0]]

    def test_the_house_s_music_plays_until_the_voices(self):
        # Nothing silences the house's own music before the first line through the wall, which it fades out at
        for end in self.ends:
            with self.subTest(answers=end.answers):
                house = self.house(end)
                first_line = next(i for i, (kind, _) in enumerate(house) if kind == "message")
                music = [event for event in house[:first_line] if event[0] in ("bgm", "bgm fade")]
                self.assertEqual([kind for kind, _ in music], ["bgm fade"])
                self.assertEqual(house[first_line - 1][0], "bgm fade", "the music fades out at the first line")

    def test_the_quiet_track_starts_when_the_view_shows_the_parents(self):
        for end in self.ends:
            with self.subTest(answers=end.answers):
                house = self.house(end)
                played = [i for i, (kind, _) in enumerate(house) if kind == "bgm"]
                self.assertEqual([house[i] for i in played], [("bgm", QUIET_BGM)])
                camera = next(i for i, (kind, _) in enumerate(house) if kind == "camera")
                parents = next(i for i, (kind, _) in enumerate(house) if kind == "line")
                self.assertTrue(camera < played[0] < parents, "between the view's move and the parents' first line")

    def test_the_city_s_part_goes_on_with_the_quiet_track(self):
        # The quiet track goes on into the city (gauntlet_music.c makes it the city's own while the scene is to be
        # played), so the city's part neither plays it again nor plays anything before the player's thought
        for end in self.ends:
            with self.subTest(answers=end.answers):
                (index, _), = [(i, arrival) for i, arrival in end.arrivals() if arrival[0] == CITY]
                city = end.since_arriving(index)
                self.assertNotIn(("bgm", QUIET_BGM), city)
                first_line = next(i for i, (kind, _) in enumerate(city) if kind == "line")
                self.assertEqual([event for event in city[:first_line] if event[0] in ("bgm", "bgm fade")], [])

    def test_the_musharna_stands_beside_the_player_through_the_talk(self):
        # Directly beside the player, on their right as the screen shows them, until the Machamp come out on a refusal
        for end in self.ends:
            with self.subTest(answers=end.answers):
                talk = self.talk(end)
                if end.answers == (NO,):
                    talk = talk[:-1]
                for actor, text, positions in talk:
                    x, z, _ = positions[PLAYER]
                    self.assertEqual(positions[CITY_MUSHARNA][:2], (x + 1, z), f"at text {text}")

    def test_the_talk_happens_where_the_camera_is_the_field_s_usual_one(self):
        # The first man calls from behind while the player looks out from the rail, where Aspertia's camera widens to
        # the view; the player walks back from it, and everything after happens with the field's usual camera
        rectangles = camera_rectangles(CITY)
        self.assertTrue(rectangles, "Aspertia's camera widens somewhere")
        for end in self.ends:
            with self.subTest(answers=end.answers):
                for actor, text, positions in self.talk(end)[1:]:
                    x, z, _ = positions[PLAYER]
                    for left, top, width, height in rectangles:
                        self.assertFalse(left <= x < left + width and top <= z < top + height,
                                         f"the player stands at ({x}, {z}) in a camera area at text {text}")

    def test_a_refusal_brings_the_machamp_either_side(self):
        # As the player cries out, the Musharna has backed away behind them, between them and the rail, and the
        # Machamp stand on the player's left and right
        for end in self.ends:
            if end.answers == (NO,):
                with self.subTest(answers=end.answers):
                    _, _, positions = [balloon for balloon in self.balloons(end, CITY) if balloon[0] == PLAYER][-1]
                    x, z, _ = positions[PLAYER]
                    self.assertEqual(positions[CITY_MUSHARNA][:2], (x, z - 1))
                    self.assertEqual(positions[LEFT_MACHAMP][:2], (x - 1, z))
                    self.assertEqual(positions[RIGHT_MACHAMP][:2], (x + 1, z))

    def test_everyone_in_the_city_stands_on_walkable_tiles(self):
        # Every tile an actor steps onto, and every actor's tile at each line, is one the terrain lets people walk on
        blocked = blocked_tiles(CITY)
        for end in self.ends:
            with self.subTest(answers=end.answers):
                stepped = {(actor, x, z) for zone, actor, x, z in end.steps if zone == CITY and (x, z) in blocked}
                self.assertEqual(stepped, set())
                for actor, text, positions in self.balloons(end, CITY):
                    standing = {who: tile[:2] for who, tile in positions.items() if tile[:2] in blocked}
                    self.assertEqual(standing, {}, f"at text {text}")


@unittest.skipUnless(NEW_GAME.exists() and EVENTS.exists() and SCRIPTS.exists(), "needs a build of the Black 2 ROM")
@unittest.skipUnless(PAST_THE_SCENE, f"the build plays the scene; configure.py {SWITCH} starts a new game past it")
class PastTheScene(unittest.TestCase):
    """A new game of a ROM built with the designer's switch"""

    @classmethod
    def setUpClass(cls):
        cls.game = NewGame()
        cls.scene = value(SCENE, "the test")
        cls.starts = cls.game.setup()

    def test_a_new_game_gives_control_in_the_house_at_once(self):
        for play in self.starts:
            self.assertEqual(play.zone, HOUSE)
            self.assertEqual(self.game.field(play), [play], "no script starts")

    def test_a_new_game_has_the_player_gone_willingly(self):
        for play in self.starts:
            self.assertEqual(play.work(self.scene), WENT_WILLINGLY)

    def test_a_new_game_leaves_what_the_scene_leaves_on_yes(self):
        # Playing the scene on top of the new game changes nothing that is saved: whatever the scene's end sets, the
        # switch has set too. An answer of no records another outcome, so only the ways through without one or with
        # yes are compared
        for play in self.starts:
            ends = [end for end in self.game.field(play.with_work(self.scene, TO_BE_PLAYED))
                    if not end.answers or end.answers[-1] == YES]
            self.assertTrue(ends)
            for end in ends:
                with self.subTest(answers=end.answers):
                    self.assertEqual(end.zone, play.zone)
                    self.assertEqual(saved(end.works), saved(play.works))
                    self.assertEqual(end.flags, play.flags)

    def test_a_new_game_shows_none_of_the_scenes_actors(self):
        for play in self.starts:
            for zone in (HOUSE, CITY):
                for npc in self.game.events(zone)["npcs"]:
                    with self.subTest(zone=zone, npc=npc["id"]):
                        self.assertNotEqual(npc["flag"], 0, "the actor has a flag that hides it")
                        self.assertIn(value(npc["flag"], zone), play.flags, "the actor is hidden")


class HowTheBuildWasConfigured(unittest.TestCase):
    """Telling the switch's build from build.ninja, on small made-up files"""

    def configured(self, command: str) -> bool:
        with tempfile.TemporaryDirectory() as directory:
            ninja = Path(directory) / "build.ninja"
            ninja.write_text(f"rule configure\n  command = $python configure.py {command}\n  generator = 1\n")
            return built_past_the_scene(ninja)

    def test_the_switch_is_read_from_the_rule_that_configures_again(self):
        self.assertTrue(self.configured(SWITCH))
        self.assertTrue(self.configured(f"--bugfix {SWITCH} --no-download"))

    def test_a_build_without_the_switch_plays_the_scene(self):
        self.assertFalse(self.configured(""))
        self.assertFalse(self.configured("--bugfix"))
        self.assertFalse(built_past_the_scene(Path("/nonexistent/build.ninja")))


def saved(works: tuple) -> tuple:
    """The saved works of a way through, without the scripts' own variables"""
    return tuple((var, number) for var, number in works if var < LOCAL_VARS_START)


if __name__ == "__main__":
    unittest.main()
