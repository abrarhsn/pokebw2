#!/usr/bin/env python3
"""Disconnects zones from their vanilla scripts and text, to make each a blank canvas for Gauntlet.

    disconnect_zone.py ZONE [ZONE...] [--root ROOT]

For each zone (ZONE_ASPERTIA_CITY_2, or aspertia_city_2), with its files named as docs/scripts.md names them:
- it creates its Gauntlet script file, map script file and text bank where they are missing: an empty script file
  (res/field/scripts/gauntlet_<zone>.s), an empty map script file (init_gauntlet_<zone>.s) and a text bank with no
  line (res/text/script/gauntlet_<zone>.txt);
- it lists them where they are not listed, at the end of generated/field_scripts.txt and
  generated/script_text_banks.txt, with the map script file right after the script file, so that no file changes its
  number;
- it points the zone's header (res/field/zones/<zone>.json) at the Gauntlet script file and text bank;
- it empties the zone's events (res/field/events/<zone>.json) but for its warps: no background event, NPC, trigger or
  map script is left.
It never changes the vanilla script file or text bank, which stay in the tree as reference. A zone whose header names
its Gauntlet files already is left alone, so that running it again keeps what Gauntlet put in the zone. The zone's
gimmick, which is not an event, is left too, and said.

It checks every zone before it changes anything, and stops with a message, changing nothing, at a zone that does not
exist or whose header or lists are half done. ROOT, the repository by default, is the tree it changes, so that the
tests run it on a made-up one.
"""
import argparse
import json
import sys
from pathlib import Path

REPOSITORY = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY))
from tools.data.datajson import DataError, write  # noqa: E402
from tools.gauntlet.stage_check import EVENTS, SCRIPTS, ZONES, gauntlet_names, zone_stem  # noqa: E402

TEXT_BANKS = Path("res/text/script")
SCRIPT_LIST = Path("generated/field_scripts.txt")
TEXT_LIST = Path("generated/script_text_banks.txt")
GIMMICKS = Path("res/field/zone_gimmicks/zone_gimmicks.json")
# What a zone's events lose, everything but its warps, with what each is called in a message, one and several
WIPED = {"bg_events": ("background event", "background events"), "npcs": ("NPC", "NPCs"),
         "triggers": ("trigger", "triggers"), "init_scripts": ("map script", "map scripts")}
EMPTY_SCRIPT_FILE = '#include "asm/field_script.inc"\n\n    ScriptEntriesEnd\n    .balign 4, 0\n'
EMPTY_MAP_SCRIPT_FILE = '#include "asm/field_script.inc"\n\n    MapScriptsEnd\n    .balign 4, 0\n'


def zone_constant(argument: str) -> str:
    """A zone's constant, from the constant or the name of the zone's files"""
    return argument if argument.startswith("ZONE_") else "ZONE_" + argument.removesuffix(".json").upper()


def map_script_name(scripts: str) -> str:
    """The constant of the map script file listed after a script file: SCRIPTS_INIT_GAUNTLET_<ZONE>"""
    return f"SCRIPTS_INIT_{scripts.removeprefix('SCRIPTS_')}"


def count(number: int, one: str, several: str) -> str:
    return f"{number} {one if number == 1 else several}"


def joined(items: list[str]) -> str:
    """Items as a sentence lists them: a, b and c"""
    return " and ".join(item for item in (", ".join(items[:-1]), items[-1] if items else "") if item)


def listed(root: Path, path: Path) -> list[str]:
    return (root / path).read_text().splitlines()


def already_disconnected(root: Path, zone: str) -> bool:
    """Whether a zone's header names its Gauntlet files already; raises DataError when the zone cannot be
    disconnected"""
    stem = zone_stem(zone)
    for path in (ZONES / f"{stem}.json", EVENTS / f"{stem}.json"):
        if not (root / path).exists():
            raise DataError(f"{zone} is not a zone: {path} does not exist")
    header = json.loads((root / ZONES / f"{stem}.json").read_text())
    scripts, text = gauntlet_names(zone)
    gauntlet = (header["scripts"] == scripts, header["text"] == text)
    if all(gauntlet):
        return True
    if any(gauntlet):
        raise DataError(f"{zone}'s header names {header['scripts']} and {header['text']}, half of its Gauntlet files; "
                        f"point it at both or neither by hand")
    lines = listed(root, SCRIPT_LIST)
    map_scripts = map_script_name(scripts)
    if map_scripts in lines and (scripts not in lines or lines.index(map_scripts) != lines.index(scripts) + 1):
        raise DataError(f"{SCRIPT_LIST} lists {map_scripts} other than right after {scripts}; move it by hand")
    return False


def disconnect(root: Path, zone: str) -> list[str]:
    """Disconnects one zone that already_disconnected passed, and says what it did, a line each"""
    stem = zone_stem(zone)
    scripts, text = gauntlet_names(zone)
    done = []
    for path, contents in ((SCRIPTS / f"gauntlet_{stem}.s", EMPTY_SCRIPT_FILE),
                           (SCRIPTS / f"init_gauntlet_{stem}.s", EMPTY_MAP_SCRIPT_FILE),
                           (TEXT_BANKS / f"gauntlet_{stem}.txt", "")):
        if not (root / path).exists():
            (root / path).write_text(contents)
            done.append(f"created {path}")
    done += add_to_list(root, SCRIPT_LIST, scripts, map_script_name(scripts))
    done += add_to_list(root, TEXT_LIST, text)

    header_path = ZONES / f"{stem}.json"
    header = json.loads((root / header_path).read_text())
    done.append(f"pointed {header_path} at {scripts} and {text}, from {header['scripts']} and {header['text']}")
    header.update(scripts=scripts, text=text)
    write(root / header_path, header)

    events_path = EVENTS / f"{stem}.json"
    events = json.loads((root / events_path).read_text())
    removed = [count(len(events[key]), *words) for key, words in WIPED.items() if events[key]]
    for key in WIPED:
        events[key] = []
    # The zero bytes that one zone's file has after its map scripts go with them
    events.pop("extra_padding", None)
    write(root / events_path, events)
    done.append(f"emptied {events_path} but for its {count(len(events['warps']), 'warp', 'warps')}, removing "
                f"{joined(removed) or 'nothing'}")

    gimmicks = root / GIMMICKS
    if gimmicks.exists() and any(entry["zone"] == zone for entry in json.loads(gimmicks.read_text())["zones"]):
        done.append(f"has a gimmick in {GIMMICKS}, which is not an event and is left as it is")
    return done


def add_to_list(root: Path, path: Path, *constants: str) -> list[str]:
    """Lists the constants that a list does not list yet, each right after the one before it, or at the end"""
    lines = listed(root, path)
    done = []
    after = len(lines)
    for constant in constants:
        if constant in lines:
            after = lines.index(constant) + 1
            continue
        lines.insert(after, constant)
        after += 1
        done.append(f"listed {constant} in {path}")
    (root / path).write_text("\n".join(lines) + "\n")
    return done


def run(root: Path, arguments: list[str]) -> int:
    zones = list(dict.fromkeys(zone_constant(argument) for argument in arguments))
    try:
        left_alone = {zone: already_disconnected(root, zone) for zone in zones}
    except DataError as error:
        print(f"error: {error}; nothing was changed", file=sys.stderr)
        return 1
    for zone in zones:
        lines = ["already disconnected, left alone"] if left_alone[zone] else disconnect(root, zone)
        for line in lines:
            print(f"{zone}: {line}")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("zones", nargs="+", metavar="ZONE", help="a zone's constant, or the name of its files")
    parser.add_argument("--root", type=Path, default=REPOSITORY, help="the tree to change, the repository by default")
    arguments = parser.parse_args()
    sys.exit(run(arguments.root, arguments.zones))


if __name__ == "__main__":
    main()
