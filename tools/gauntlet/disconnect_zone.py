#!/usr/bin/env python3
"""Disconnects zones from their vanilla scripts and text, to make each a blank canvas for Gauntlet.

    disconnect_zone.py ZONE [ZONE...] [--root ROOT]
    disconnect_zone.py --all [--root ROOT]

For each zone (ZONE_ASPERTIA_CITY_2, or aspertia_city_2), or every zone with --all (each header of res/field/zones/),
with its files named as docs/scripts.md names them:
- it creates its Gauntlet script file, map script file and text bank where they are missing: an empty script file
  (res/field/scripts/gauntlet_<zone>.s), an empty map script file (init_gauntlet_<zone>.s) and a text bank with no
  line (res/text/script/gauntlet_<zone>.txt);
- it lists them where they are not listed, at the end of generated/field_scripts.txt and
  generated/script_text_banks.txt, with the map script file right after the script file, so that no file changes its
  number;
- it points the zone's header (res/field/zones/<zone>.json) at the Gauntlet script file and text bank, and sets its
  encounters to none;
- it empties the zone's events (res/field/events/<zone>.json) but for its warps and the NPCs and background events
  that run a global script res/gauntlet/global_scripts.json marks with keep: "as vanilla" keeps them exactly as they
  are, id included, as a Strength boulder's saved position needs; "with id 0" gives the NPC id 0 and changes nothing
  else, as the nurse needs. No other background event or NPC, and no trigger or map script, is left.
It never changes the vanilla script file, text bank or encounter table, which stay in the tree as reference. A zone
whose header names its Gauntlet files already is left alone, so that running it again keeps what Gauntlet put in the
zone. The zone's gimmick, which is not an event, is left too, and said.

It checks every zone before it changes anything, and stops with a message, changing nothing, at a zone that does not
exist, whose header or lists are half done, or whose kept NPCs would share an id. Given several zones, it ends with how
many it disconnected and left alone. ROOT, the repository by default, is the tree it changes, so that the tests run it
on a made-up one.
"""
import argparse
import json
import sys
from pathlib import Path

REPOSITORY = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY))
from tools.data.datajson import DataError, load, load_schema, write  # noqa: E402
from tools.gauntlet.stage_check import (EVENTS, GLOBAL_SCRIPTS, GLOBAL_SCRIPTS_SCHEMA, SCRIPTS, ZONES,  # noqa: E402
                                        gauntlet_names, zone_stem)

TEXT_BANKS = Path("res/text/script")
SCRIPT_LIST = Path("generated/field_scripts.txt")
TEXT_LIST = Path("generated/script_text_banks.txt")
GIMMICKS = Path("res/field/zone_gimmicks/zone_gimmicks.json")
# What a zone's events lose, everything but its warps, with what each is called in a message, one and several
WIPED = {"bg_events": ("background event", "background events"), "npcs": ("NPC", "NPCs"),
         "triggers": ("trigger", "triggers"), "init_scripts": ("map script", "map scripts")}
# The kinds of event that keep those of theirs that run a global script the allowed list marks as kept
KEPT = ("bg_events", "npcs")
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


def already_disconnected(root: Path, zone: str, kept: dict[str, str]) -> bool:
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
    npcs = json.loads((root / EVENTS / f"{stem}.json").read_text())["npcs"]
    owners: dict[int, int] = {}
    for i, npc in kept_events(npcs, kept):
        if npc["id"] in owners:
            raise DataError(f"{zone} would keep two NPCs with id {npc['id']}, npcs[{owners[npc['id']]}] and npcs[{i}]; "
                            f"change one's id by hand")
        owners[npc["id"]] = i
    return False


def kept_scripts(root: Path) -> dict[str, str]:
    """The global scripts whose events the command keeps, each with how: "as vanilla" or "with id 0\""""
    allowed = load(root / GLOBAL_SCRIPTS, load_schema(GLOBAL_SCRIPTS_SCHEMA))["scripts"]
    return {entry["script"]: entry["keep"] for entry in allowed if "keep" in entry}


def kept_events(events: list[dict], kept: dict[str, str]) -> list[tuple[int, dict]]:
    """The events of a list that run a kept script, each with its index, as the allowed list says to keep them"""
    result = []
    for i, event in enumerate(events):
        how = kept.get(event["script"]) if isinstance(event["script"], str) else None
        if how == "as vanilla":
            result.append((i, event))
        elif how == "with id 0":
            result.append((i, event | {"id": 0}))
    return result


def disconnect(root: Path, zone: str, kept: dict[str, str]) -> list[str]:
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
    if header["encounters"] is not None:
        done.append(f"set {header_path}'s encounters to none, from {header['encounters']}, "
                    f"whose table is left as it is")
        header["encounters"] = None
    write(root / header_path, header)

    events_path = EVENTS / f"{stem}.json"
    events = json.loads((root / events_path).read_text())
    removed = []
    left = []
    ids = []
    for key, words in WIPED.items():
        before = len(events[key])
        kept_here = kept_events(events[key], kept) if key in KEPT else []
        ids += [f"gave {key}[{i}], which runs {event['script']}, id 0, from {events[key][i]['id']}"
                for i, event in kept_here if event.get("id") != events[key][i].get("id")]
        events[key] = [event for _, event in kept_here]
        if events[key]:
            left.append(count(len(events[key]), *words))
        if before > len(events[key]):
            removed.append(count(before - len(events[key]), *words))
    # The zero bytes that one zone's file has after its map scripts go with them
    events.pop("extra_padding", None)
    write(root / events_path, events)
    kept_part = ""
    if left:
        verb = "runs" if sum(len(events[key]) for key in KEPT) == 1 else "run"
        kept_part = f" and the {joined(left)} that {verb} a kept global script"
    done.append(f"emptied {events_path} but for its {count(len(events['warps']), 'warp', 'warps')}{kept_part}, "
                f"removing {joined(removed) or 'nothing'}")
    done += ids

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
        kept = kept_scripts(root)
        left_alone = {zone: already_disconnected(root, zone, kept) for zone in zones}
    except DataError as error:
        print(f"error: {error}; nothing was changed", file=sys.stderr)
        return 1
    for zone in zones:
        lines = ["already disconnected, left alone"] if left_alone[zone] else disconnect(root, zone, kept)
        for line in lines:
            print(f"{zone}: {line}")
    if len(zones) > 1:
        alone = sum(left_alone.values())
        print(f"disconnected {count(len(zones) - alone, 'zone', 'zones')} and left {alone} alone")
    return 0


def every_zone(root: Path) -> list[str]:
    """Every zone of the tree, by its header's file"""
    return [zone_constant(path.name) for path in sorted((root / ZONES).glob("*.json"))
            if not path.name.endswith(".schema.json")]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("zones", nargs="*", metavar="ZONE", help="a zone's constant, or the name of its files")
    parser.add_argument("--all", action="store_true", help="every zone, each header of res/field/zones/")
    parser.add_argument("--root", type=Path, default=REPOSITORY, help="the tree to change, the repository by default")
    arguments = parser.parse_args(argv)
    if arguments.all == bool(arguments.zones):
        parser.error("name the zones, or give --all")
    return run(arguments.root, every_zone(arguments.root) if arguments.all else arguments.zones)


if __name__ == "__main__":
    sys.exit(main())
