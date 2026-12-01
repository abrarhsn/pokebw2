#!/usr/bin/env python3
"""Gauntlet's reachability check: which zones the player cannot reach from where a new game starts, from the zones'
source data.

    reachability_check.py [--root ROOT] [--from ZONE] [--no-fly] [--why ZONE ...] [--stamp STAMP]

It builds the graph of zones from every way the player can go from one zone to another:
- each zone's warps (res/field/events/<zone>.json), but those into the Day Care, which Gauntlet's C skips;
- the borders of a matrix's grid of zones (res/field/matrices/), which the engine crosses without a warp, both ways,
  but a border with a cell of a filler map of trees, every tile of which is a wall;
- the map changes in each zone's Gauntlet script file (res/field/scripts/gauntlet_<zone>.s): a MapChange command to
  a ZONE_ constant, and the commands whose destination the engine fixes (MAP_COMMANDS);
- the kept global scripts that events run: a building elevator takes the player to every floor of its set, and a
  Hidden Grotto's entrance into the grotto (and its way out, a Gauntlet script's, back to every entrance);
- Dive, from Undella Bay's dive spots into the Abyssal Ruins;
- Fly, from any zone it can be used from (the header's fly_from) to each town map place marked for Fly
  (res/town_map/) whose arrival flag a new game sets (global_new_game.s) and that no unset flag hides.
It starts where a new game starts and lists, by place (the header's place), every zone it cannot reach that is not on
the out-of-reach list (res/gauntlet/out_of_reach.json); then every zone on that list that it can reach, with the way;
then every map change of a Gauntlet script whose destination it cannot read, and anything wrong with the list. It
exits with 1 when it lists anything, and prints one line and exits with 0 when it does not.

--why ZONE ... prints, for each zone, the way from the start to it, or that it is out of reach, and exits with 1 when
any is not reached. --from ZONE starts from that zone instead of a new game's start, and --no-fly leaves Fly out, so
that a way of travelling that Fly hides can be checked both ways (--from ZONE_CASTELIA_CITY_10 --no-fly --why
ZONE_VIRBANK_CITY_5). ROOT, the repository by default, is the tree it reads, so that the tests run it on made-up
trees. The build runs it with --stamp beside the stage check, before it builds the ROM (configure.py), so a zone that
drops out of reach stops the build: a pass then writes STAMP and prints nothing, and a failure removes STAMP.

It works on zones, not tiles, so it can overstate what is reachable: a warp, border or script counts wherever it is
in its zone, though its tile may be walled off, and a map change counts wherever it is in its script file, though no
event may run it. The tile-level flood fill stays a tool for a stage's own border check (docs/stages.md).
"""
import argparse
import json
import re
import sys
from collections import deque
from dataclasses import dataclass, field
from pathlib import Path

REPOSITORY = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY))
from tools.data.datajson import DataError, load, load_schema  # noqa: E402
from tools.data.event_data import NO_ZONE  # noqa: E402
from tools.gauntlet.zones import ZONES, every_zone, zone_stem  # noqa: E402

OUT_OF_REACH = Path("res/gauntlet/out_of_reach.json")
# The schema is the repository's, whichever tree is checked
OUT_OF_REACH_SCHEMA = REPOSITORY / "res/gauntlet/out_of_reach.schema.json"
EVENTS = Path("res/field/events")
MATRICES = Path("res/field/matrices")
SCRIPTS = Path("res/field/scripts")
# Where a new game starts, the player's house, in their bedroom (LoadAspertiaCitySpawnInfo, system/zone/zone_spawn.c)
START = "ZONE_ASPERTIA_CITY_2"

# A command that changes the map to the zone of its first argument (MapChangeCore, MapChangeWarp, MapChangeWarpPad,
# MapChangeQuicksand, MapChangeRail, ...). One whose first argument is not a ZONE_ constant cannot be followed
MAP_CHANGE = re.compile(r"MapChange\w*")
ZONE = re.compile(r"ZONE_[A-Z0-9_]+")
COMMAND = re.compile(r"\s*(?P<command>[A-Za-z]\w*)\b[ \t]*(?P<args>[^/;@]*)")
# Undella Bay's dive spots and the Abyssal Ruins zone each dives into (UNDELLA_BAY_DIVE_WARPS,
# field/weather/weather_billboard_color.c). The field move's prompt is a global script the engine starts on the spot
DIVE_SPOTS = ("ZONE_UNDELLA_BAY", ["ZONE_ABYSSAL_RUINS", "ZONE_ABYSSAL_RUINS_2", "ZONE_ABYSSAL_RUINS_3",
                                   "ZONE_ABYSSAL_RUINS_4"])
# Diving out goes back to where the player dove from (EventMapChangeDiveOut_Create, field/event/event_map_change.c)
DIVE_OUT = "ZONE_UNDELLA_BAY"
HIDDEN_GROTTO = "ZONE_HIDDEN_GROTTO"
# The filler maps of trees, every tile of which has the collision flag (TILE_FLAG_COLLISION, bit 16 of each tile_type
# of their terrain_0.csv), so a border into or out of a cell of one is never crossed. Route 10's three cells beside
# Opelucid City are of one
FILLER_MAPS = {"MAP_MODEL_OVERWORLD_2_MAP_OUTTREE", "MAP_MODEL_OVERWORLD_2_MAP_OUTTREE1"}
# The Day Care, whose warps Gauntlet's C skips, since it grows Pokémon by steps and Gauntlet has no EXP
# (IsWarpIntoDayCare, field/event/event_data_system.c)
DAY_CARE = "ZONE_ROUTE_3_3"
# The commands whose destination the engine fixes, by command, each a function of the arguments to the zones it may
# lead to, or None when the arguments do not say
MAP_COMMANDS = {
    # The League's statue lift (field/event/event_league_lift.c)
    "CallLeagueLiftWarp": lambda args: ["ZONE_POKEMON_LEAGUE_3"],
    # Into a Hidden Grotto (field/script/script_command_hidden_hollow.c), and out of it, back to the entrance the
    # player came in by, which the check takes as any zone with a grotto entrance
    "HiddenHollowCallWarpIn": lambda args: [HIDDEN_GROTTO],
    "HiddenHollowCallWarpOut": lambda args: [GROTTO_ENTRANCES],
    # Diving in (0) from a dive spot, or out (1 and 2) to Undella Bay (field/script/script_command_field_move.c)
    "CallDiving": lambda args: (None if not args or not args[0].isdigit()
                                else DIVE_SPOTS[1] if int(args[0]) == 0 else [DIVE_OUT]),
    # The commands that change the map to a place the check does not read: the elevator's floor from its table, and
    # the activity rooms' ways in and out
    "ElevatorChangeMap": lambda args: None,
    "CallEntralinkWarpOut": lambda args: None,
    "FunfestMissionStart": lambda args: None,
    "MusicalCall": lambda args: None,
    "CallGameClear": lambda args: None,
    "ChangeRoom": lambda args: None,
    "ChangeFloor": lambda args: None,
}
# The kept global scripts that change the map, by the events that run them (res/gauntlet/global_scripts.json). A
# building elevator's panels run one of its set's two scripts, and its floor table lists the zones whose panels run
# them, so the set's zones lead to each other; a grotto's entrance leads into the grotto
ELEVATOR = re.compile(r"Elevator_Global_(?P<city>[A-Za-z]+?)(?:Table|Menu)(?P<set>\d+)")
GROTTO_ENTRANCE = re.compile(r"ExamineFlag_Global_\w+")
# A node of the graph that a grotto's way out leads to, which leads to every zone with a grotto entrance
GROTTO_ENTRANCES = "Hidden Grotto entrances"

# Fly: the town map's places (res/town_map/), the flags that a new game's first script sets, and Fly itself, a node of
# the graph that every zone Fly can be used from leads to
TOWN_MAP = Path("res/town_map")
NEW_GAME = "global_new_game.s"
FLAG_SET = re.compile(r"^\s*FlagSet\s+(\w+)", re.MULTILINE)
FLY = "Fly"
# Join Avenue's place flies to Route 4 (app/town_map/town_map.c)
FLOWN_TO = {"ZONE_JOIN_AVENUE": "ZONE_ROUTE_4"}
# White Forest's place is shown only in Black City's stead, on a save whose city is White Forest, which a new Black 2
# save's is not (app/town_map/town_map.c)
NOT_FLOWN_TO = {"ZONE_WHITE_FOREST"}


@dataclass
class Result:
    # The zones out of reach that the list does not name, in the order of their headers' files
    unreachable: list[str] = field(default_factory=list)
    # Where the check started
    start: str = START
    # The zones on the list that can be reached
    listed_but_reached: list[str] = field(default_factory=list)
    # The map changes of Gauntlet scripts that the check cannot follow, as (file, line number, command)
    unread: list[tuple[str, int, str]] = field(default_factory=list)
    # What is wrong with the out-of-reach list itself
    list_problems: list[str] = field(default_factory=list)
    # Each zone reached, with the zone or node it was reached from and the way, for --why
    reached: dict[str, tuple[str, str] | None] = field(default_factory=dict)
    # Each zone's place, and the out-of-reach list's reason for each zone it names
    places: dict[str, str] = field(default_factory=dict)
    listed: dict[str, str] = field(default_factory=dict)


def data_files(directory: Path) -> list[Path]:
    """A directory's data files, without its schema and the list of the files' order that some directories have"""
    return [path for path in sorted(directory.glob("*.json"))
            if not path.name.endswith(".schema.json") and path.name != "order.json"]


def borders(root: Path):
    """Each pair of zones whose cells touch by a side in a matrix's grid of zones, which the engine crosses without a
    warp, both ways, unless either cell's map is a filler"""
    for path in data_files(root / MATRICES):
        matrix = json.loads(path.read_text())
        grid = matrix.get("zones", [])
        maps = matrix.get("maps", [])

        def cell(z: int, x: int) -> str | None:
            """The zone of a cell, or None where it has none or its map is a filler"""
            if z >= len(grid) or x >= len(grid[z]):
                return None
            if z < len(maps) and x < len(maps[z]) and maps[z][x] in FILLER_MAPS:
                return None
            return grid[z][x]

        for z, row in enumerate(grid):
            for x in range(len(row)):
                zone = cell(z, x)
                for neighbour in (cell(z, x + 1), cell(z + 1, x)):
                    if zone and neighbour and neighbour != zone:
                        yield zone, neighbour, f"the border in {path.name}"
                        yield neighbour, zone, f"the border in {path.name}"


def map_changes(root: Path, zone: str, unread: list):
    """Each zone that a map-changing command of a zone's Gauntlet script file leads to, with the way. A command whose
    destination cannot be read goes to unread"""
    relative = SCRIPTS / f"gauntlet_{zone_stem(zone)}.s"
    if not (root / relative).exists():
        return
    for number, line in enumerate((root / relative).read_text().splitlines(), 1):
        match = COMMAND.match(line)
        if not match:
            continue
        command = match["command"]
        args = [arg.strip() for arg in match["args"].split(",") if arg.strip()]
        if MAP_CHANGE.fullmatch(command):
            targets = [args[0]] if args and ZONE.fullmatch(args[0]) else None
        elif command in MAP_COMMANDS:
            targets = MAP_COMMANDS[command](args)
        else:
            continue
        if targets is None:
            unread.append((str(relative), number, line.strip()))
            continue
        for target in targets:
            yield target, f"{command} in {relative}:{number}"


def fly_destinations(root: Path) -> list[str]:
    """The zones that Fly can take the player to from a new game's first step: each town map place marked for Fly
    whose arrival flag the new game sets, and that no unset flag hides"""
    path = root / SCRIPTS / NEW_GAME
    flags = set(FLAG_SET.findall(path.read_text())) if path.exists() else set()
    zones = []
    for path in data_files(root / TOWN_MAP):
        place = json.loads(path.read_text())
        if (place["fly"] and place["zone"] not in NOT_FLOWN_TO and place["arrival_flag"] in flags
                and place["shown_by"] in flags | {None}):
            zones.append(FLOWN_TO.get(place["zone"], place["zone"]))
    return zones


def ways(root: Path, zones: list[str], places: dict, unread: list) -> dict[str, list[tuple[str, str]]]:
    """The graph: each zone, Fly and the grotto entrances, with every (zone, way) it leads to"""
    graph = {zone: [] for zone in zones}
    graph[FLY] = [(zone, "Fly") for zone in fly_destinations(root)]
    graph[GROTTO_ENTRANCES] = []
    elevators: dict[tuple[str, str], list[str]] = {}
    for zone in zones:
        header = json.loads((root / ZONES / f"{zone_stem(zone)}.json").read_text())
        places[zone] = header["place"]
        if header["fly_from"]:
            graph[zone].append((FLY, "Fly"))
        events = json.loads((root / EVENTS / f"{zone_stem(zone)}.json").read_text())
        for i, warp in enumerate(events["warps"]):
            if warp["zone"] not in (NO_ZONE, DAY_CARE):
                graph[zone].append((warp["zone"], f"warps[{i}]"))
        for event in events["bg_events"] + events["npcs"]:
            if not isinstance(event["script"], str):
                continue
            if elevator := ELEVATOR.fullmatch(event["script"]):
                elevators.setdefault((elevator["city"], elevator["set"]), [])
                if zone not in elevators[elevator["city"], elevator["set"]]:
                    elevators[elevator["city"], elevator["set"]].append(zone)
            elif GROTTO_ENTRANCE.fullmatch(event["script"]):
                graph[zone].append((HIDDEN_GROTTO, f"the grotto entrance {event['script']}"))
                graph[GROTTO_ENTRANCES].append((zone, "the way out to its entrance"))
        graph[zone] += map_changes(root, zone, unread)
    for (city, number), floors in elevators.items():
        for zone in floors:
            graph[zone] += [(floor, f"{city}'s elevator set {number}") for floor in floors if floor != zone]
    if DIVE_SPOTS[0] in graph:
        graph[DIVE_SPOTS[0]] += [(zone, "Dive") for zone in DIVE_SPOTS[1]]
    for zone, neighbour, way in borders(root):
        graph.setdefault(zone, []).append((neighbour, way))
    return graph


def load_out_of_reach(root: Path, zones: list[str], problems: list[str]) -> dict[str, str]:
    """Each zone of the out-of-reach list with its reason. What is wrong with the list goes to problems"""
    listed = {}
    known = set(zones)
    for group in load(root / OUT_OF_REACH, load_schema(OUT_OF_REACH_SCHEMA))["groups"]:
        for zone in group["zones"]:
            if zone not in known:
                problems.append(f"{zone} is not a zone ({ZONES}/{zone_stem(zone)}.json does not exist)")
            elif zone in listed:
                problems.append(f"{zone} is listed twice")
            else:
                listed[zone] = group["reason"]
    return listed


def check(root: Path, start: str = START, fly: bool = True) -> Result:
    """Every zone of the tree at root that cannot be reached from start, a new game's start by default, and is not on
    the out-of-reach list, every zone on the list that can, and what the check cannot read. Without fly, Fly takes the
    player nowhere"""
    result = Result(start=start)
    zones = every_zone(root)
    graph = ways(root, zones, result.places, result.unread)
    result.listed = load_out_of_reach(root, zones, result.list_problems)
    result.reached = {start: None}
    queue = deque([start])
    while queue:
        zone = queue.popleft()
        for target, way in graph.get(zone, []):
            if target not in result.reached and (fly or target != FLY):
                result.reached[target] = (zone, way)
                queue.append(target)
    result.unreachable = [zone for zone in zones if zone not in result.reached and zone not in result.listed]
    result.listed_but_reached = [zone for zone in zones if zone in result.reached and zone in result.listed]
    return result


def path_to(result: Result, zone: str) -> str:
    """The way from the new game's start to a zone reached, as zone, way, zone, ..."""
    steps = []
    while result.reached[zone]:
        previous, way = result.reached[zone]
        # Fly and the grotto entrances are nodes of the graph, not zones: the way out of each says what it is, so the
        # way into it is left out
        if zone not in (FLY, GROTTO_ENTRANCES):
            steps[:0] = [f"--{way}->", zone]
        zone = previous
    return " ".join([zone] + steps)


def report(result: Result) -> str:
    """The zones out of reach by place, the listed zones reached, the map changes not read, the list's problems, and a
    total; or one line when there are none"""
    zones = len(result.places)
    if not (result.unreachable or result.listed_but_reached or result.unread or result.list_problems):
        reached = len([zone for zone in result.places if zone in result.reached])
        return (f"Every zone can be reached or is on the out-of-reach list ({zones} zones: {reached} reached, "
                f"{len(result.listed)} listed)")
    lines = []
    by_place: dict[str, list[str]] = {}
    for zone in result.unreachable:
        by_place.setdefault(result.places[zone], []).append(zone)
    if by_place:
        lines.append(f"Out of reach from {result.start}, by place:")
        for place in sorted(by_place):
            lines.append(f"{place}:")
            lines += [f"    {zone}" for zone in by_place[place]]
    if result.listed_but_reached:
        lines.append(f"On {OUT_OF_REACH}, but reached:")
        lines += [f"    {zone}: {path_to(result, zone)}" for zone in result.listed_but_reached]
    if result.unread:
        lines.append("Map changes whose destination the check cannot read:")
        lines += [f"    {file}:{number}: {command}" for file, number, command in result.unread]
    if result.list_problems:
        lines.append(f"{OUT_OF_REACH}:")
        lines += [f"    {problem}" for problem in result.list_problems]
    lines.append(f"{len(result.unreachable)} zone{'s' if len(result.unreachable) != 1 else ''} out of reach in "
                 f"{len(by_place)} place{'s' if len(by_place) != 1 else ''}, "
                 f"{len(result.listed_but_reached)} listed but reached, {len(result.unread)} map change"
                 f"{'s' if len(result.unread) != 1 else ''} not read")
    return "\n".join(lines)


def why(result: Result, zones: list[str]) -> tuple[str, bool]:
    """For each zone, the way to it or why it is not reached, and whether every zone is reached"""
    lines = []
    for zone in zones:
        if zone not in result.places:
            lines.append(f"{zone}: not a zone")
        elif zone in result.reached:
            lines.append(f"{zone}: {path_to(result, zone)}")
        elif zone in result.listed:
            lines.append(f"{zone}: out of reach, on the out-of-reach list: {result.listed[zone]}")
        else:
            lines.append(f"{zone}: out of reach")
    return "\n".join(lines), all(zone in result.reached for zone in zones)


def run(root: Path, zones: list[str] | None = None, start: str = START, fly: bool = True,
        stamp: Path | None = None) -> int:
    """Checks the tree at root from start and prints the report, or with zones the way to each. With a stamp, as the
    build runs it, a pass writes the stamp and prints nothing, and a failure removes it, so that the ROM is not built
    until every zone is reached or listed again"""
    if stamp:
        stamp.unlink(missing_ok=True)
    try:
        result = check(root, start, fly)
    except DataError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    if zones:
        text, reached = why(result, zones)
        print(text)
        return 0 if reached else 1
    failed = bool(result.unreachable or result.listed_but_reached or result.unread or result.list_problems)
    if failed or not stamp:
        print(report(result))
    if failed:
        return 1
    if stamp:
        stamp.parent.mkdir(parents=True, exist_ok=True)
        stamp.touch()
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=REPOSITORY, help="the tree to check, the repository by default")
    parser.add_argument("--why", nargs="+", metavar="ZONE", help="print the way to each zone instead of the report")
    parser.add_argument("--from", dest="start", default=START, metavar="ZONE",
                        help=f"the zone to start from, {START}, where a new game starts, by default")
    parser.add_argument("--no-fly", dest="fly", action="store_false", help="leave Fly out, to check another way")
    parser.add_argument("--stamp", type=Path, help="the file to write when every zone is reached or listed, as the "
                                                   "build does, which prints nothing then")
    args = parser.parse_args()
    sys.exit(run(args.root, args.why, args.start, args.fly, args.stamp))


if __name__ == "__main__":
    main()
