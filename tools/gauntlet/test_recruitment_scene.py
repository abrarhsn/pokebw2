"""The Recruitment scene, read back from the built ROM's scripts and events: a new game leaves the scene to be played,
the player's house starts it on that state and on no other, and every way through the scene's scripts, across both of
its map changes, ends back in the house with the scene played, its outcome recorded and none of its actors left. It
needs a build (`ninja`) and skips without one.

    .venv/bin/python -m unittest tools.gauntlet.test_recruitment_scene

The test plays a new game on the built data (`NewGame`): the new game's setup script, then the field of the zone
where a new game starts, which runs a reserved script first and otherwise the zone's map script condition that holds
(`CheckReserveEventScriptCall`, field/map/map_event.c), until the field is left to the player. A script is followed
along every way it can go: a yes or no question both ways, a list menu each of its items, and a comparison both ways
unless the walk knows the variable. A trainer battle is heard, and the script goes on past it. Saved works start at 0, as on a new save, and a script's own variables are unknown until it sets them.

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
# The answers of a yes or no question (YesNoWindow), the men's question
YES = 0
NO = 1
# The two men of the city, by the ids docs/scripts.md gives them: the first does the talking, the second watches the
# Musharna
FIRST_MAN = 225
SECOND_MAN = 226
# What the men's answer brings out: the sound of a Poké Ball opening, and the Pokémon whose cry follows it
POKE_BALL_OPENING = "SEQ_SE_BOWA2"
KROOKODILE = "SPECIES_KROOKODILE"
MUSHARNA = "SPECIES_MUSHARNA"
# The player, the Musharnas and the Krookodile, by their actor ids (docs/scripts.md)
PLAYER = 255
HOUSE_MUSHARNA = 2
CITY_MUSHARNA = 224
LEFT_KROOKODILE = 227
RIGHT_KROOKODILE = 228
BACK_KROOKODILE = 229
# The tense track, which starts when the men come on screen
TENSE_BGM = SCENE_CONSTANTS.get("TENSE_BGM")
# The battle the men's Krookodile win: its trainer, whose data is res/trainers/data/<name>.json, and CallTrainerBattle's
# flag for a battle lost with no whiteout and no money lost (EventTrainerBattleCall_Create)
TRAINERS = ROOT / "res/trainers/data"
CLASSES = ROOT / "res/trainers/classes"
NO_BLACKOUT = 1
# The gate to Route 19, where the Krookodile drag the player
GATE = "ZONE_ASPERTIA_GATE"

# The spec, whose dialogue the scene's words are, and the text banks of the zones the scene plays in, whose lines are
# numbered in their order
SPEC = ROOT / ".scratch/recruitment-scene/spec.md"
TEXT_BANKS = {HOUSE: ROOT / "res/text/script/gauntlet_aspertia_city_2.txt",
              CITY: ROOT / "res/text/script/gauntlet_aspertia_city.txt",
              "ZONE_STRIATON_CITY_4": ROOT / "res/text/script/gauntlet_striaton_city_4.txt"}
# Who says the spec's lines in the city, by actor id
SPEAKERS = {"Player": PLAYER, "First man": FIRST_MAN, "Second man": SECOND_MAN}
# The first of the dialogue's lines spoken in the city, the first of the player's three thoughts on the walk, and the
# tiles the walk goes from and to: outside the front door, a step aside, and the foot of the outlook's lower stair
FIRST_CITY_LINE = 12
THOUGHTS = 3
WALK_START = (46, 762)
WALK_END = (46, 725)
# The escort's single file behind the men, from its head
FILE = (RIGHT_KROOKODILE, PLAYER, LEFT_KROOKODILE, CITY_MUSHARNA, BACK_KROOKODILE)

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

# The script commands that fade the screen, by what the player sees: ("out" or "in", "black" or "white")
FADES = {"FadeOutBlackQ": ("out", "black"), "FadeOutBlack": ("out", "black"), "FadeInBlackQ": ("in", "black"),
         "FadeInBlack": ("in", "black"), "FadeOutWhiteQ": ("out", "white"), "FadeOutWhite": ("out", "white"),
         "FadeInWhiteQ": ("in", "white"), "FadeInWhite": ("in", "white"), "CallFieldFadeOut": ("out", "black"),
         "CallFieldFadeIn": ("in", "black")}
# FadeEx's screens that fade to white (FADE_ENGINE_A_WHITE and FADE_ENGINE_B_WHITE, gfl/graphics/graphics_fade.h)
FADE_EX_WHITE = 0x4 | 0x8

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
    words the box of the Musharna's cry shows. A number is (n, suffix), 13b being a line said after 13"""
    section = SPEC.read_text().split("The dialogue, as agreed", 1)[1].split("\n\n", 2)[1]
    lines, cry = {}, None
    for number, suffix, text in re.findall(r"^(\d+)(b?)\. (.*)$", section, re.MULTILINE):
        match = DIALOGUE_LINE.match(text)
        if match is None:
            cry = text.split(": ", 1)[1]
            continue
        answer, speaker, words = match.groups()
        lines[(int(number), suffix)] = ({"Yes": YES, "No": NO}.get(answer), speaker, words)
    return lines, cry


def raw_text_bank(zone: str) -> list[str]:
    """A zone's text bank, by text ID, each line as written"""
    return [line.split(" = ", 1)[1] for line in TEXT_BANKS[zone].read_text().splitlines() if " = " in line]


def text_bank(zone: str) -> list[str]:
    """A zone's text bank, by text ID, each line as it reads: without its pauses and new lines, and with the player's
    name as the spec writes it"""
    return [re.sub(r"\{be0\d\}", "", line).replace("\\n", " ").replace("{0100:0}", "{player}")
            for line in raw_text_bank(zone)]


def trainer(number: int) -> dict:
    """A trainer's data, by its number in generated/trainers.txt"""
    name = ordered_names("trainers")[number]
    return json.loads((TRAINERS / f"{name.removeprefix('TRAINER_').lower()}.json").read_text())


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
    # when it fades the music out (then plays silence), ("bgm fade", frames) and ("bgm", music) for a script that fades
    # the music out over those frames into a piece (BGMPlayEx), ("camera", None) when the view moves, ("shake",
    # arguments) when the camera shakes, ("menu", texts) for a list menu's items, and
    # ("battle", (trainer, flags)) for a trainer battle, ("fade", (direction, colour)) when the screen fades, ("actor",
    # (actor, object code, x, z, direction)) when ActorNew creates an actor, and ("hide", (actor, x, z)) or ("show",
    # (actor, x, z)) when a movement list sets or clears an actor's hidden flag, on the tile where it stands
    heard: tuple = ()
    # Where each actor the walk has placed stands and faces: (actor, (x, z, direction)) pairs. A map change places the
    # player, ActorNew and ActorSetGPosition an actor, and a movement list moves it
    positions: tuple = ()
    # The actors whose hidden flag a movement list has set, until one clears it
    hidden: frozenset = frozenset()
    # The actors a movement list has been started on since the last ActorCommandWait, still moving
    moving: frozenset = frozenset()
    # Each line shown, and each battle, with where everyone in view stood (hidden actors left out): (zone, kind, actor
    # or None, text, positions), the kind being "balloon" on an actor, "box" on none, "scream" in the box of a cry, or
    # "battle" with the trainer for the text
    said: tuple = ()
    # Which actors were still moving as each line of `said` showed, in the same order: one frozenset per line
    moving_at_said: tuple = ()
    # Each tile an actor steps onto in a movement list, in order: (zone, actor, x, z)
    steps: tuple = ()
    # Where everyone in view stood as each map change left a zone: (zone, positions)
    departures: tuple = ()
    # The works as each map change reached a zone: (zone, works)
    landings: tuple = ()

    def at(self, actor: int) -> tuple | None:
        return dict(self.positions).get(actor)

    def with_position(self, actor: int, position: tuple | None) -> "Play":
        positions = {**dict(self.positions), actor: position}
        return replace(self, positions=tuple(sorted((k, v) for k, v in positions.items() if v is not None)))

    def in_view(self) -> tuple:
        """Where each actor that isn't hidden stands: (actor, (x, z, direction)) pairs"""
        return tuple((actor, position) for actor, position in self.positions if actor not in self.hidden)

    def saying(self, kind: str, actor: int | None, text: int) -> "Play":
        return replace(self, said=(*self.said, (self.zone, kind, actor, text, self.in_view())),
                       moving_at_said=(*self.moving_at_said, self.moving))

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
    # The list menu it is building: the variable that gets the choice, and each item's (text, value)
    menu_var: int | None = None
    menu: tuple = ()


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
                elif name in ("ListMenuInitCommon", "ListMenuAnchorTopLeft", "ListMenuAnchorTopRight"):
                    thread.menu_var, thread.menu = args[4], ()
                elif name == "ListMenuAdd":
                    thread.menu = (*thread.menu, (args[0], args[2]))
                elif name == "ListMenuShow":
                    # Every item is a way through; the menu's texts are what the player sees
                    shown = replace(play, heard=(*play.heard, ("menu", tuple(text for text, _ in thread.menu))))
                    for _, choice in thread.menu[1:]:
                        pending.append((replace(shown, answers=(*shown.answers, choice),
                                                heard=(*shown.heard, ("answer", choice)))
                                        .with_work(thread.menu_var, choice), replace(thread)))
                    choice = thread.menu[0][1]
                    play = replace(shown, answers=(*shown.answers, choice),
                                   heard=(*shown.heard, ("answer", choice))).with_work(thread.menu_var, choice)
                elif name == "CallTrainerBattle":
                    play = replace(play, heard=(*play.heard, ("battle", (args[0], args[2])))).saying(
                        "battle", None, args[0])
                elif name == "ActorMessage":
                    play = replace(play, heard=(*play.heard, ("line", args[2]))).saying("balloon", args[2], args[1])
                elif name == "InfoMessage":
                    play = replace(play, heard=(*play.heard, ("message", args[0]))).saying("box", None, args[0])
                elif name == "ScreamMessage":
                    play = replace(play, heard=(*play.heard, ("scream", (play.zone, args[0])))).saying(
                        "scream", None, args[0])
                elif name in ("LastKeyWait", "MessageWaitAdvance"):
                    play = replace(play, heard=(*play.heard, ("key wait", name)))
                elif name == "BGMPlay":
                    play = replace(play, heard=(*play.heard, ("bgm", args[0])))
                elif name == "BGMFadeOut":
                    play = replace(play, heard=(*play.heard, ("bgm fade", args[0])))
                elif name == "BGMPlayEx":
                    play = replace(play, heard=(*play.heard, ("bgm fade", args[1]), ("bgm", args[0])))
                elif name == "EvCameraMoveTo":
                    play = replace(play, heard=(*play.heard, ("camera", None)))
                elif name == "EvCameraShake":
                    play = replace(play, heard=(*play.heard, ("shake", tuple(args))))
                elif name == "FadeEx" and args[0] & FADE_EX_WHITE:
                    # FadeEx's fades of the master brightness to or from white; its black ones lift a black that
                    # another fade put down, which the walk leaves to that fade
                    play = replace(play, heard=(*play.heard, ("fade", ("out" if args[1] < args[2] else "in", "white"))))
                elif name == "ActorNew":
                    x, z, direction, actor, code = args[:5]
                    play = replace(play.with_position(actor, (x, z, direction)), hidden=play.hidden - {actor},
                                   heard=(*play.heard, ("actor", (actor, code, x, z, direction))))
                elif name == "ActorSetGPosition":
                    actor, x, _, z, direction = args
                    play = play.with_position(actor, (x, z, direction))
                elif name == "ActorCommandExec":
                    if args[0] in play.moving:
                        raise AssertionError(f"{thread.file} moves actor {args[0]} again before ActorCommandWait")
                    position, tiles, shown = self.moved(thread.file, args[1], play.at(args[0]))
                    play = replace(play.with_position(args[0], position), moving=play.moving | {args[0]},
                                   steps=(*play.steps, *((play.zone, args[0], x, z) for x, z in tiles)))
                    for hides, x, z in shown:
                        play = replace(play, hidden=play.hidden | {args[0]} if hides else play.hidden - {args[0]},
                                       heard=(*play.heard, ("hide" if hides else "show", (args[0], x, z))))
                elif name == "ActorCommandWait":
                    play = replace(play, moving=frozenset())
                elif name == "BMCreateHandleByGPosition":
                    thread.handles = (*thread.handles, (args[0], tuple(args[1:4])))
                elif name == "BMHndAudioVisualAnimPlay":
                    prop = dict(thread.handles).get(args[0])
                    if prop is None:
                        raise AssertionError(f"{thread.file} animates a prop it has no handle on")
                    play = replace(play, heard=(*play.heard, ("prop", (*prop, args[1]))))
                elif name in FADES:
                    direction, colour = FADES[name]
                    # CallFieldFadeOut and CallFieldFadeIn fade to or from black on 1, white otherwise
                    if name.startswith("CallFieldFade") and args[0] != 1:
                        colour = "white"
                    play = replace(play, heard=(*play.heard, ("fade", (direction, colour))))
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
                    play = replace(play, zone=zone, zones=(*play.zones, zone), positions=(), hidden=frozenset(),
                                   departures=(*play.departures, (play.zone, play.in_view())),
                                   landings=(*play.landings, (zone, play.works)),
                                   heard=(*play.heard, ("arrive", (zone, args[1], args[3], args[4]))))
                    play = play.with_position(PLAYER, (args[1], args[3], args[4]))
                elif name in ("RTCallGlobal", "RTCall"):
                    raise AssertionError(f"the walk doesn't follow {name}, in {thread.file}")
        return ends

    def moved(self, file: str, movement: int, position: tuple | None) -> tuple[tuple | None, list[tuple[int, int]],
                                                                               list[tuple[bool, int, int]]]:
        """Where an actor stands after the movement list at that offset of the file, from where it stood, each tile it
        steps onto on the way, and each time it sets or clears its hidden flag, with where: (hides, x, z). An actor the
        walk hasn't placed stays unplaced. A scripted movement checks no collision, so it goes where it is drawn"""
        if position is None:
            return None, [], []
        data = self.files[file][0].data
        x, z, facing = position
        locked = False
        tiles = []
        shown = []
        while True:
            action, count = struct.unpack_from("<HH", data, movement)
            movement += 4
            if action == MOVEMENT_END:
                return (x, z, facing), tiles, shown
            if action in (MOVEMENTS["SET_HIDDEN_FLAG"], MOVEMENTS["CLEAR_HIDDEN_FLAG"]):
                shown.append((action == MOVEMENTS["SET_HIDDEN_FLAG"], x, z))
            elif action == MOVEMENTS["SET_FACE_DIRECTION_LOCK_FLAG"]:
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

    def test_yes_goes_willingly_and_no_is_taken_by_force(self):
        outcomes = {answer: {end.work(self.scene) for end in self.ends if end.answers == (answer,)}
                    for answer in (YES, NO)}
        self.assertEqual(outcomes, {YES: {WENT_WILLINGLY}, NO: {TAKEN_BY_FORCE}})

    def test_the_player_answers_yes_or_no(self):
        # One yes or no question, the men's, and no menu; both answers are ways through
        for end in self.ends:
            with self.subTest(answers=end.answers):
                self.assertEqual(len(end.answers), 1, "the scene asks one question")
                self.assertEqual([kind for kind, _ in end.heard if kind == "menu"], [])
        self.assertEqual({end.answers for end in self.ends}, {(YES,), (NO,)})

    def refusals(self) -> list[Play]:
        return [end for end in self.ends if end.answers == (NO,)]

    def test_the_men_answer_before_anything_else_happens(self):
        # Their two lines for the answer given, the first man's then the second's, and only then a ball opens
        for end in self.ends:
            with self.subTest(answers=end.answers):
                after = end.after_the_answer()
                first_sound = next((i for i, (kind, _) in enumerate(after) if kind != "line"), len(after))
                self.assertEqual(after[:first_sound], (("line", FIRST_MAN), ("line", SECOND_MAN)))

    def test_one_poke_ball_sound_brings_the_krookodile_on_either_answer(self):
        # One ball sound, then one Krookodile cry, and the three walk up together; on no, before the battle
        ball = ("sound", value(POKE_BALL_OPENING, "the test"))
        krookodile = ("cry", value(KROOKODILE, "the test"))
        for end in self.ends:
            with self.subTest(answers=end.answers):
                after = end.after_the_answer()
                battle = next((i for i, (kind, _) in enumerate(after) if kind == "battle"), len(after))
                self.assertEqual([event for event in after[:battle] if event in (ball, krookodile)],
                                 [ball, krookodile])

    def battles(self, end: Play) -> list[tuple]:
        return [detail for kind, detail in end.heard if kind == "battle"]

    def test_one_battle_on_no_lost_without_whiting_out_and_none_on_yes(self):
        for end in self.ends:
            with self.subTest(answers=end.answers):
                if end.answers == (YES,):
                    self.assertEqual(self.battles(end), [])
                    continue
                (battle,) = self.battles(end)
                _, flags = battle
                self.assertTrue(flags & NO_BLACKOUT, "a loss neither whites out nor costs money")

    def test_the_battle_is_a_single_against_three_krookodile_of_a_stranger(self):
        # Level 30, Crunch, Earthquake, Taunt and Protect, each, in turn: the battle's triple screens assume three
        # Pokémon on the player's side, and the Musharna is alone. The class whose battle sprite is the suited man
        # with the briefcase (res/trainers/sprites/front/clerk_m_66), not named a clerk
        for end in self.refusals():
            with self.subTest(answers=end.answers):
                ((number, _),) = self.battles(end)
                data = trainer(number)
                self.assertEqual(data["battle_style"], "BTL_STYLE_SINGLE")
                self.assertEqual(data["class"], "TRAINER_CLASS_CLERK_M_66")
                self.assertEqual(json.loads((CLASSES / "clerk_m_66.json").read_text())["name"], "Mysterious")
                self.assertEqual(data["name"], "Stranger")
                self.assertEqual([(pokemon["species"], pokemon["level"], pokemon["moves"]) for pokemon in data["party"]],
                                 [(KROOKODILE, 30, ["MOVE_CRUNCH", "MOVE_EARTHQUAKE", "MOVE_TAUNT", "MOVE_PROTECT"])] * 3)

    def test_the_player_cries_out_after_the_battle(self):
        # On no, the battle comes between the second man's last line and the player's cry; on yes, nothing follows
        # the men's two lines, up to the map change into the lab
        expected = {YES: [FIRST_MAN, SECOND_MAN], NO: [FIRST_MAN, SECOND_MAN, "battle", PLAYER]}
        for end in self.ends:
            with self.subTest(answers=end.answers):
                after = end.after_the_answer()
                after = after[:next((i for i, (kind, _) in enumerate(after) if kind == "arrive"), len(after))]
                after = [event for event in after if event[0] in ("line", "battle")]
                self.assertEqual([kind if kind == "battle" else actor for kind, actor in after],
                                 expected[end.answers[0]])

    def test_the_escort_is_single_file_all_the_way(self):
        # A Krookodile in front of the player, one behind, the Musharna and one behind it: each steps onto the tile
        # the one ahead of it has just left, every step of the escort, the 35 tiles to the gate
        for end in self.ends:
            with self.subTest(answers=end.answers):
                tiles = {actor: [(x, z) for zone, who, x, z in end.steps if zone == CITY and who == actor]
                         for actor in FILE}
                for leader, follower in zip(FILE, FILE[1:]):
                    self.assertEqual(tiles[follower][-35:], tiles[leader][-36:-1], f"{follower} after {leader}")

    def test_the_krookodile_drag_the_player_to_the_gate(self):
        # When the screen goes black and the map changes, the first man, who leads, stands at the gate's door, and
        # the player and the Musharna are close behind with the Krookodile
        (door,) = [warp["grid"] for warp in self.game.events(CITY)["warps"] if warp["zone"] == GATE]
        doors = {(door["x"] // WARP_GRID + i, door["z"] // WARP_GRID) for i in range(door["width"])}
        for end in self.ends:
            with self.subTest(answers=end.answers):
                (positions,) = [dict(positions) for zone, positions in end.departures if zone == CITY]
                x, z, _ = positions[FIRST_MAN]
                self.assertIn((x, z - 1), doors)
                for actor in (PLAYER, CITY_MUSHARNA, LEFT_KROOKODILE, RIGHT_KROOKODILE, BACK_KROOKODILE, SECOND_MAN):
                    ax, az, _ = positions[actor]
                    self.assertLessEqual(abs(ax - x) + abs(az - z), 8, f"actor {actor} at ({ax}, {az})")

    def test_no_two_actors_end_a_movement_on_one_tile(self):
        # At each line, at the battle and when the map changes, everyone in the city stands on a tile of their own
        for end in self.ends:
            with self.subTest(answers=end.answers):
                moments = [positions for zone, _, _, _, positions in end.said if zone == CITY]
                moments += [positions for zone, positions in end.departures if zone == CITY]
                for positions in moments:
                    tiles = [tile[:2] for _, tile in positions]
                    self.assertEqual(len(tiles), len(set(tiles)), dict(positions))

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
        # The player's thoughts, the men's lines and the player's questions, each from a balloon on its speaker, and
        # the lines of the answer given
        lines, _ = dialogue()
        bank = text_bank(CITY)
        for end in self.ends:
            with self.subTest(answers=end.answers):
                expected = [(SPEAKERS[speaker], words) for number, (answer, speaker, words) in sorted(lines.items())
                            if number[0] >= FIRST_CITY_LINE and answer in (None, end.answers[0])]
                shown = [(actor, bank[text]) for actor, text, _ in self.balloons(end, CITY)]
                self.assertEqual(shown, expected)

    def test_the_musharna_s_cries_show_its_line(self):
        # In the house, its cry is a balloon on the Musharna with the cry's words; in the city, after the battle on
        # no, the cry's line in the box of a cry, and none on yes. Each is shown before anything else is said
        _, cry = dialogue()
        musharna = ("cry", value(MUSHARNA, "the test"))
        shown = ("line", "message", "scream")
        for end in self.ends:
            with self.subTest(answers=end.answers):
                # The scene's own, before the map change that leaves the city for the Briefing scene's lab
                left = next((i for i, (zone, *_) in end.arrivals() if zone not in (HOUSE, CITY)), len(end.heard))
                cries = [i for i, event in enumerate(end.heard[:left]) if event == musharna]
                self.assertEqual(len(cries), 2 if end.answers == (NO,) else 1)
                house_cry, *city_cries = [next(event for event in end.heard[i + 1:] if event[0] in shown)
                                          for i in cries]
                self.assertEqual(house_cry, ("line", HOUSE_MUSHARNA))
                (text,) = [text for zone, kind, actor, text, _ in end.said
                           if zone == HOUSE and kind == "balloon" and actor == HOUSE_MUSHARNA]
                self.assertEqual(text_bank(HOUSE)[text], cry.split(": ", 1)[1])
                if not city_cries:
                    continue
                (city_cry,) = city_cries
                self.assertEqual(city_cry[0], "scream")
                zone, text = city_cry[1]
                self.assertEqual((zone, text_bank(zone)[text]), (CITY, cry))

    def house(self, end: Play) -> tuple:
        """What the player saw and heard in the house, up to the map change into the city"""
        return end.heard[:end.arrivals()[0][0]]

    def test_the_house_s_music_plays_through_the_house(self):
        # The house's own theme plays from the first frame to the map change: the house's part plays no music and
        # fades none; the quiet track is the city's (gauntlet_music.c), which starts as the player steps outside
        for end in self.ends:
            with self.subTest(answers=end.answers):
                self.assertEqual([event for event in self.house(end) if event[0] in ("bgm", "bgm fade")], [])

    def test_the_tense_track_starts_after_the_first_man_s_call(self):
        # The quiet track plays on through line 14, called from off screen; the tense track starts as the player
        # turns back to the men and they come on screen, before the player's question
        for end in self.ends:
            with self.subTest(answers=end.answers):
                (index, _), = [(i, arrival) for i, arrival in end.arrivals() if arrival[0] == CITY]
                city = end.since_arriving(index)
                self.assertNotIn(("bgm", QUIET_BGM), city)
                music = [i for i, (kind, _) in enumerate(city) if kind in ("bgm", "bgm fade")]
                self.assertEqual(city[music[0]], ("bgm", TENSE_BGM))
                lines = [i for i, (kind, _) in enumerate(city) if kind == "line"]
                calls = [i for i in lines if city[i] == ("line", FIRST_MAN)]
                self.assertTrue(calls[0] < music[0] < next(i for i in lines if i > calls[0]))

    def test_every_box_makes_the_advance_sound(self):
        # Each line the scene shows waits for a key with the advance sound, as every box of the game does: it ends on
        # {be01}, or the script waits with MessageWaitAdvance; LastKeyWait waits silently. The question before the
        # question stays open over the yes or no
        shown = ("line", "message", "scream")
        for end in self.ends:
            with self.subTest(answers=end.answers):
                self.assertNotIn(("key wait", "LastKeyWait"), end.heard)
                lines = [i for i, (kind, _) in enumerate(end.heard) if kind in shown]
                # said holds one entry for each line heard, in order, and the battle's
                said = [(zone, text) for zone, kind, _, text, _ in end.said if kind != "battle"]
                for (zone, text), i in zip(said, lines):
                    following = next((kind for kind, _ in end.heard[i + 1:]
                                      if kind in (*shown, "key wait", "answer")), None)
                    if following == "answer":
                        continue
                    self.assertTrue(raw_text_bank(zone)[text].endswith("{be01}") or following == "key wait",
                                    f"{zone}'s text {text}: {raw_text_bank(zone)[text]}")

    def test_the_musharna_stands_beside_the_player_through_the_talk(self):
        # Directly beside the player, on their right as the screen shows them, until the Krookodile come out: the talk
        # up to the player's cry after the battle on no, and all of it on yes
        for end in self.ends:
            with self.subTest(answers=end.answers):
                talk = self.talk(end)
                for actor, text, positions in talk[:-1] if end.answers == (NO,) else talk:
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

    def test_the_krookodile_surround_the_player_for_the_battle(self):
        # The Musharna has backed away behind the player, and the Krookodile stand on the player's left and right
        # and behind the Musharna
        for end in self.refusals():
            with self.subTest(answers=end.answers):
                (positions,) = [dict(positions) for _, kind, _, _, positions in end.said if kind == "battle"]
                x, z, _ = positions[PLAYER]
                self.assertEqual(positions[CITY_MUSHARNA][:2], (x, z - 1))
                self.assertEqual(positions[LEFT_KROOKODILE][:2], (x - 1, z))
                self.assertEqual(positions[RIGHT_KROOKODILE][:2], (x + 1, z))
                self.assertEqual(positions[BACK_KROOKODILE][:2], (x, z - 2))

    def test_the_men_stand_aside_side_by_side_for_the_battle(self):
        # Next to each other on one column, both facing west, so neither stands behind the other; that they stand on
        # walkable tiles is test_everyone_in_the_city_stands_on_walkable_tiles's
        for end in self.refusals():
            with self.subTest(answers=end.answers):
                (positions,) = [dict(positions) for _, kind, _, _, positions in end.said if kind == "battle"]
                first, second = positions[FIRST_MAN], positions[SECOND_MAN]
                self.assertEqual(first[0], second[0])
                self.assertEqual(abs(first[1] - second[1]), 1)
                self.assertEqual({first[2], second[2]}, {DIRECTIONS["DIR_LEFT"]})

    def test_the_player_s_three_thoughts_spread_over_the_walk(self):
        # Three balloons on the player, each at a stop of its own, splitting the walk from the front door to the
        # outlook's stairs into four legs of about a quarter each
        for end in self.ends:
            with self.subTest(answers=end.answers):
                path = [(x, z) for zone, who, x, z in end.steps if zone == CITY and who == PLAYER]
                start, finish = path.index(WALK_START), path.index(WALK_END)
                stops = [path.index(positions[PLAYER][:2]) for actor, _, positions in self.balloons(end, CITY)
                         if actor == PLAYER][:THOUGHTS]
                self.assertEqual(len(set(stops)), THOUGHTS)
                legs = [b - a for a, b in zip([start, *stops], [*stops, finish])]
                for leg in legs:
                    self.assertLessEqual(abs(leg - (finish - start) / (THOUGHTS + 1)), 2, legs)

    def test_everyone_in_the_city_stands_on_walkable_tiles(self):
        # Every tile an actor steps onto, and every actor's tile at each line, at the battle and as the map changes,
        # is one the terrain lets people walk on
        blocked = blocked_tiles(CITY)
        for end in self.ends:
            with self.subTest(answers=end.answers):
                stepped = {(actor, x, z) for zone, actor, x, z in end.steps if zone == CITY and (x, z) in blocked}
                self.assertEqual(stepped, set())
                moments = [(text, positions) for zone, _, _, text, positions in end.said if zone == CITY]
                moments += [("the map change", positions) for zone, positions in end.departures if zone == CITY]
                for text, positions in moments:
                    standing = {who: tile[:2] for who, tile in positions if tile[:2] in blocked}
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
        # switch has set too. A no records another outcome, so only the ways through with yes are compared
        for play in self.starts:
            ends = [end for end in self.game.field(play.with_work(self.scene, TO_BE_PLAYED)) if end.answers == (YES,)]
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
