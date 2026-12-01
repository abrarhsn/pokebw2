#!/usr/bin/env python3
"""Gauntlet's stage check: whether every zone of the game is a blank canvas, and every stage closed but for its exit,
from the zones' source data and the stages' definitions (res/gauntlet/stages/).

    stage_check.py [--root ROOT] [--stamp STAMP]

Every zone (each header of res/field/zones/), in a stage or not, is a blank canvas when it meets these:
- its header (res/field/zones/<zone>.json) names its Gauntlet script file and text bank, SCRIPTS_GAUNTLET_<ZONE> and
  SCRIPT_TEXT_GAUNTLET_<ZONE>, and not the vanilla ones, and names no encounter table;
- it has no gimmick that shows vanilla content by itself (res/field/zone_gimmicks/zone_gimmicks.json): the gate's news
  board or Join Avenue's two;
- each of its events (res/field/events/<zone>.json: background events, NPCs, triggers and map scripts) runs no script,
  an entry of its Gauntlet script file (res/field/scripts/gauntlet_<zone>.s), or one of the global scripts that
  res/gauntlet/global_scripts.json allows;
- each script that its Gauntlet script file reserves (RTReserveScript SCRIPT_ID(label)) before a map change is an
  entry of the Gauntlet script file of the zone that the map change leads to, which runs it on arrival;
- where its gimmick's C starts its scripts by number (STARTED_BY_NUMBER), its Gauntlet script file has an entry at each
  of those numbers.
Each zone of a stage also meets these:
- each of its warps leads to a zone of the stage, or is the stage's exit;
- it belongs to no other stage.
The stage's exit must be one of its zones' warps and lead outside it.

The check prints what fails, by stage (or "Outside any stage"), zone and reason, and exits with 1; it prints one line
and exits with 0 when nothing does. ROOT, the repository by default, is the tree it reads, so that the tests run it on
made-up trees. The build runs it with --stamp before it builds the ROM (configure.py), so a zone or stage that fails
stops the build: a pass then writes STAMP and prints nothing, and a failure removes STAMP.
"""
import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

REPOSITORY = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY))
from tools.data.datajson import DataError, load, load_schema  # noqa: E402
from tools.data.event_data import NO_ZONE  # noqa: E402
from tools.script.script_ids import ENTRY  # noqa: E402

# What the check reads. The build's edge for it (configure.py, stage_check) lists the same files and this tool's
# imports as its inputs, so a file read here that is not listed there leaves the build's stamp stale
STAGES = Path("res/gauntlet/stages")
GLOBAL_SCRIPTS = Path("res/gauntlet/global_scripts.json")
ZONES = Path("res/field/zones")
EVENTS = Path("res/field/events")
SCRIPTS = Path("res/field/scripts")
GIMMICKS = Path("res/field/zone_gimmicks/zone_gimmicks.json")
# The schemas are the repository's, whichever tree is checked
STAGE_SCHEMA = REPOSITORY / STAGES / "stage.schema.json"
GLOBAL_SCRIPTS_SCHEMA = REPOSITORY / "res/gauntlet/global_scripts.schema.json"

# The gimmicks that show vanilla content with no script asking, by their number in GIMMICK_OVERLAY_INFO
# (field/gimmick/gimmick.c). Every other gimmick draws nothing unless a script asks, or is part of the map, and stays
VANILLA_GIMMICKS = {
    12: "the gate's news board, which scrolls vanilla news on entering",
    33: "Join Avenue's, which spawns its shops' NPCs and visitors with global scripts",
    34: "Join Avenue's second, which spawns its shops' NPCs and visitors with global scripts",
}

# The heading of a zone that no stage lists
OUTSIDE = "Outside any stage"
# The reasons, in the order that a zone's are listed
NOT_A_ZONE = "not a zone"
IN_TWO_STAGES = "in two stages"
SCRIPT_FILE = "vanilla script file"
TEXT_BANK = "vanilla text bank"
ENCOUNTERS = "encounter table"
GIMMICK = "vanilla gimmick"
EVENT_SCRIPT = "vanilla script"
RESERVED_SCRIPT = "reserved script missing"
STARTED_SCRIPT = "script the engine starts missing"
WARP_OUT = "warp out of the stage"
EXIT = "exit not a way out"
ALLOWED_SCRIPT = "allowed script not global"
REASONS = (NOT_A_ZONE, IN_TWO_STAGES, SCRIPT_FILE, TEXT_BANK, ENCOUNTERS, GIMMICK, EVENT_SCRIPT, RESERVED_SCRIPT,
           STARTED_SCRIPT, WARP_OUT, EXIT, ALLOWED_SCRIPT)

# The zones whose gimmick's C starts their scripts by number, each number with what the script is for. A number from 1
# to 1999 is that entry of the current zone's script file (FieldScript_ResolveSCRID), so the zone's Gauntlet script file
# must have an entry at each, or the gimmick runs nothing there
STARTED_BY_NUMBER = {
    # src/field/gimmick/gimmick_gym_insect.c: GymInsect_RideEvent starts 1 and then a ride's script + 2 (its script is
    # 0 or 1), and GymInsect_RideEventZone488 starts a ride's script + 1 in the second zone and, after that script's
    # map change, its script + 4 in the gym
    "ZONE_CASTELIA_CITY_GYM": {1: "the start of every ride", 2: "the end of a ride within the gym",
                               3: "the end of a ride to the second zone",
                               4: "the end of the ride back to the ground floor",
                               5: "the end of the ride back to the upper floor"},
    "ZONE_CASTELIA_CITY_GYM_2": {1: "the start of the ride back to the ground floor",
                                 2: "the start of the ride back to the upper floor"},
    # src/field/gimmick/gimmick_roller_coaster.c: SCRIPT_RIDE_START, SCRIPT_RIDE_END, SCRIPT_INTRO_START,
    # SCRIPT_INTRO_RIDE and SCRIPT_INTRO_END
    "ZONE_NIMBASA_CITY_17": {10: "the start of a ride", 11: "the end of a ride", 12: "the start of a car's first stop",
                             6: "a car's first stop", 7: "the end of a car's first stop"},
}

# A departure's lines: the start of a script, the reserve of the arrival's script, the map change to a zone that runs
# it, and the end of the script
SCRIPT_LABEL = re.compile(r"^(\w+):")
RESERVE = re.compile(r"^\s+RTReserveScript\s+(?:SCRIPT_ID\((\w+)\)|(\S+))")
MAP_CHANGE = re.compile(r"^\s+MapChange\w*\s+(ZONE_\w+)")
SCRIPT_END = re.compile(r"^\s+VMHalt\b")


@dataclass(frozen=True)
class Problem:
    stage: str
    zone: str
    reason: str
    detail: str


def zone_stem(zone: str) -> str:
    """The name of a zone's files without their extension: ZONE_ASPERTIA_GATE's are aspertia_gate.json"""
    return zone.removeprefix("ZONE_").lower()


def gauntlet_names(zone: str) -> tuple[str, str]:
    """The constants of a zone's Gauntlet script file and text bank, as docs/scripts.md names them"""
    return f"SCRIPTS_GAUNTLET_{zone.removeprefix('ZONE_')}", f"SCRIPT_TEXT_GAUNTLET_{zone.removeprefix('ZONE_')}"


def entries(path: Path) -> list[str]:
    """The labels of a script file's entries, none when the file does not exist"""
    return ENTRY.findall(path.read_text()) if path.exists() else []


def load_stages(root: Path) -> list[tuple[str, dict]]:
    """The stages' definitions, each with the name of its file"""
    schema = load_schema(STAGE_SCHEMA)
    return [(path.name, load(path, schema)) for path in sorted((root / STAGES).glob("*.json"))
            if not path.name.endswith(".schema.json")]


def allowed_scripts(root: Path) -> list[str]:
    return [entry["script"] for entry in load(root / GLOBAL_SCRIPTS, load_schema(GLOBAL_SCRIPTS_SCHEMA))["scripts"]]


def zone_gimmicks(root: Path) -> dict[str, list[int]]:
    """The gimmicks of each zone that has one, none in a tree without the file. The file's packer checks it against
    its schema"""
    gimmicks: dict[str, list[int]] = {}
    if not (root / GIMMICKS).exists():
        return gimmicks
    for entry in json.loads((root / GIMMICKS).read_text())["zones"]:
        gimmicks.setdefault(entry["zone"], []).append(entry["gimmick"])
    return gimmicks


def event_scripts(events: dict):
    """Each script that a zone's events run, with the event that runs it, for a message"""
    for key in ("bg_events", "npcs", "triggers"):
        for i, event in enumerate(events[key]):
            what = f"{key}[{i}]"
            if key == "npcs":
                what += f" ({event['model']})"
            if "grid" in event:
                what += f" at x {event['grid']['x']}, z {event['grid']['z']}"
            yield what, event["script"]
    for i, script in enumerate(events["init_scripts"]):
        if "conditions" in script:
            for j, condition in enumerate(script["conditions"]):
                yield f"init_scripts[{i}].conditions[{j}]", condition["script"]
        else:
            yield f"init_scripts[{i}] (type {script['type']})", script["script"]


def script_name(script) -> str:
    if isinstance(script, dict):
        return f"the battle script of {script['trainer']}"
    if isinstance(script, int):
        return f"script {script}"
    return script


def check_zone(root: Path, zone: str, allowed: set[str], gimmicks: dict[str, list[int]]) -> list[tuple[str, str]]:
    """What keeps one zone, in a stage or not, from being a blank canvas, as (reason, detail)"""
    header = json.loads((root / ZONES / f"{zone_stem(zone)}.json").read_text())
    events = json.loads((root / EVENTS / f"{zone_stem(zone)}.json").read_text())
    problems = []
    scripts, text = gauntlet_names(zone)
    if header["scripts"] != scripts:
        problems.append((SCRIPT_FILE, f"the header names {header['scripts']}, not {scripts}"))
    if header["text"] != text:
        problems.append((TEXT_BANK, f"the header names {header['text']}, not {text}"))
    if header["encounters"] is not None:
        problems.append((ENCOUNTERS, f"the header names {header['encounters']}, whose wild Pokémon would appear"))
    for gimmick in gimmicks.get(zone, []):
        if gimmick in VANILLA_GIMMICKS:
            problems.append((GIMMICK, f"{GIMMICKS} gives it gimmick {gimmick}, {VANILLA_GIMMICKS[gimmick]}"))
    script_file = f"gauntlet_{zone_stem(zone)}.s"
    own = set(entries(root / SCRIPTS / script_file))
    for what, script in event_scripts(events):
        if script == 0 or (isinstance(script, str) and (script in own or script in allowed)):
            continue
        problems.append((EVENT_SCRIPT, f"{what} runs {script_name(script)}, which is neither an entry of "
                                       f"{script_file} nor an allowed global script"))
    problems += [(RESERVED_SCRIPT, detail) for detail in check_reserves(root, root / SCRIPTS / script_file)]
    count = len(entries(root / SCRIPTS / script_file))
    for number, what in sorted(STARTED_BY_NUMBER.get(zone, {}).items()):
        if number > count:
            have = "no entry" if count == 0 else f"{count} entr{'y' if count == 1 else 'ies'}"
            problems.append((STARTED_SCRIPT, f"the engine starts script {number} of {script_file} ({what}), which has "
                                             f"{have}"))
    return problems


def check_reserves(root: Path, path: Path) -> list[str]:
    """What is wrong with the departures of a Gauntlet script file: a departure reserves the arrival's script, which the
    zone that its map change leads to runs on arrival by its number in that zone's file, so it must be an entry of the
    target zone's Gauntlet script file, named by its label. A script that the target does not have runs nothing, and
    the screen that the departure faded out stays black"""
    if not path.exists():
        return []
    problems = []
    script = path.name
    reserved = None
    for line in path.read_text().splitlines():
        if match := SCRIPT_LABEL.match(line):
            script = match[1]
        elif match := RESERVE.match(line):
            if match[1] is None:
                problems.append(f"{script} reserves script {match[2]}, not a script by its label")
            else:
                reserved = match[1]
        elif reserved and (match := MAP_CHANGE.match(line)):
            target = f"gauntlet_{zone_stem(match[1])}.s"
            if reserved not in entries(root / SCRIPTS / target):
                problems.append(f"{script} reserves {reserved}, which is no entry of {target}, the file of {match[1]}, "
                                f"where its map change leads")
            reserved = None
        elif reserved and SCRIPT_END.match(line):
            problems.append(f"{script} reserves {reserved}, and no map change to a zone follows it")
            reserved = None
    return problems


def check_stage_zone(root: Path, stage: dict, zone: str) -> list[tuple[str, str]]:
    """What in one zone of a stage keeps the stage from closing at its exit, as (reason, detail)"""
    events = json.loads((root / EVENTS / f"{zone_stem(zone)}.json").read_text())
    problems = []
    exit_zone, exit_warp = stage["exit"]["zone"], stage["exit"]["warp"]
    for i, warp in enumerate(events["warps"]):
        if warp["zone"] in stage["zones"] or (zone == exit_zone and i == exit_warp):
            continue
        target = "no zone" if warp["zone"] == NO_ZONE else warp["zone"]
        problems.append((WARP_OUT, f"warps[{i}] leads to {target}, outside the stage, and is not its exit"))
    if zone == exit_zone:
        if exit_warp >= len(events["warps"]):
            problems.append((EXIT, f"the stage's exit is warp {exit_warp}, and the zone has {len(events['warps'])}"))
        elif events["warps"][exit_warp]["zone"] in stage["zones"]:
            problems.append((EXIT, f"the stage's exit, warps[{exit_warp}], leads to "
                                   f"{events['warps'][exit_warp]['zone']}, inside the stage"))
    return problems


def check(root: Path) -> tuple[list[Problem], int]:
    """Everything that keeps the zones of the tree at root from being blank canvases and its stages from being closed,
    the stages' zones first, and how many stages there are"""
    allowed = allowed_scripts(root)
    global_entries = set()
    for path in sorted((root / SCRIPTS).glob("global_*.s")):
        global_entries.update(entries(path))
    problems = [Problem("", "", ALLOWED_SCRIPT, f"{script} is no entry of a global script file "
                                                f"({SCRIPTS}/global_*.s)")
                for script in allowed if script not in global_entries]
    allowed = set(allowed)
    gimmicks = zone_gimmicks(root)
    stages = load_stages(root)
    owners: dict[str, str] = {}
    for file, stage in stages:
        name = stage["name"]
        stage_problems = []
        if stage["exit"]["zone"] not in stage["zones"]:
            stage_problems.append(Problem(name, stage["exit"]["zone"], EXIT,
                                          "the stage's exit is in a zone that is not the stage's"))
        for zone in stage["zones"]:
            if zone in owners:
                stage_problems.append(Problem(name, zone, IN_TWO_STAGES,
                                              f"{file} lists it, and so does {owners[zone]}"))
                continue
            owners[zone] = file
            if not (root / ZONES / f"{zone_stem(zone)}.json").exists():
                stage_problems.append(Problem(name, zone, NOT_A_ZONE, f"{ZONES}/{zone_stem(zone)}.json does not exist"))
                continue
            found = check_zone(root, zone, allowed, gimmicks) + check_stage_zone(root, stage, zone)
            stage_problems += [Problem(name, zone, reason, detail) for reason, detail in found]
        order = {zone: i for i, zone in enumerate(stage["zones"])}
        stage_problems.sort(key=lambda problem: (order.get(problem.zone, -1), REASONS.index(problem.reason)))
        problems += stage_problems
    for zone in every_zone(root):
        if zone not in owners:
            problems += [Problem("", zone, reason, detail)
                         for reason, detail in check_zone(root, zone, allowed, gimmicks)]
    return problems, len(stages)


def every_zone(root: Path) -> list[str]:
    """Every zone of the tree, by its header's file"""
    return ["ZONE_" + path.stem.upper() for path in sorted((root / ZONES).glob("*.json"))
            if not path.name.endswith(".schema.json")]


def report(problems: list[Problem], stages: int, zones: int) -> str:
    """The problems by stage and zone, one line each with its reason, and a total"""
    if not problems:
        return (f"Every zone is a blank canvas ({zones} zone{'s' if zones != 1 else ''}, "
                f"{stages} stage{'s' if stages != 1 else ''})")
    lines = []
    heading = None
    for problem in problems:
        if (problem.stage, problem.zone) != heading:
            heading = (problem.stage, problem.zone)
            if not problem.zone:
                lines.append(f"{GLOBAL_SCRIPTS}:")
            else:
                lines.append(f"{problem.stage or OUTSIDE}, {problem.zone}:")
        lines.append(f"    {problem.reason}: {problem.detail}")
    zones = len({(problem.stage, problem.zone) for problem in problems if problem.zone})
    lines.append(f"{len(problems)} problem{'s' if len(problems) != 1 else ''} in {zones} "
                 f"zone{'s' if zones != 1 else ''}")
    return "\n".join(lines)


def run(root: Path, stamp: Path | None = None) -> int:
    """Checks the tree at root and prints the report. With a stamp, as the build runs it, a pass writes the stamp and
    prints nothing, and a failure removes it, so that the ROM is not built until the stages pass again."""
    if stamp:
        stamp.unlink(missing_ok=True)
    try:
        problems, stages = check(root)
    except DataError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    if problems or not stamp:
        print(report(problems, stages, len(every_zone(root))))
    if problems:
        return 1
    if stamp:
        stamp.parent.mkdir(parents=True, exist_ok=True)
        stamp.touch()
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=REPOSITORY, help="the tree to check, the repository by default")
    parser.add_argument("--stamp", type=Path, help="the file to write when every stage passes, as the build does, "
                                                   "which prints nothing then")
    args = parser.parse_args()
    sys.exit(run(args.root, args.stamp))


if __name__ == "__main__":
    main()
