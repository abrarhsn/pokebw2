#!/usr/bin/env python3
"""A census of the built events archive: every zone's events read back from what the build packed, counted by kind and
by the script each runs, to check what the ROM holds rather than what res/field/events/ says.

    events_census.py [--files FILES] [--zones]

FILES is the built files/ directory, build/b2_us/files by default: the census reads the zones' events (a/1/2/6) and
the zone headers (a/0/1/2), which say which file of the events archive is each zone's and which script file its
events' numbers belong to. It prints how many zones it read, then the NPCs, background events, triggers and map scripts
of every zone together, each with how many zones have one and how many run each script, and the warps' count. A script
is named by its entry's label, from the zone's own script file below 2000 and the global ones from 2000, as
res/field/scripts/ has them; a trainer's by its trainer; any other by its number. --zones adds, zone by zone, every
event but the warps of each zone that has one.

tools/data/event_data.py decodes the archive, so the census reads exactly what the build packed.
"""
import argparse
import struct
import sys
from collections import Counter
from pathlib import Path

REPOSITORY = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY))
from tools.data.datajson import name, names  # noqa: E402
from tools.data.event_data import (PLACEHOLDER, TRAINER_PAIR_SCRIPTS, TRAINER_SCRIPTS,  # noqa: E402
                                   TRAINER_SCRIPTS_END, events_json)
from tools.data.gen_constants import ordered_names  # noqa: E402
from tools.data.narc import read_narc  # noqa: E402
from tools.script.script_ids import script_entries  # noqa: E402

FILES = Path("build/b2_us/files")
EVENTS_ARCHIVE = Path("a/1/2/6")
HEADERS_ARCHIVE = Path("a/0/1/2")
# A zone header's size, and where its script file's number and its events' file are (tools/data/zone_data.py)
HEADER_SIZE, HEADER_SCRIPTS, HEADER_EVENTS = 0x30, 6, 0x16
# The first ID of the global scripts; a smaller one is an entry of the zone's own script file (FieldScript_ResolveSCRID)
GLOBAL_SCRIPTS = 2000
# Each kind of event, as event_data.py names it and as the census prints it
KINDS = (("npcs", "NPCs"), ("bg_events", "Background events"), ("triggers", "Triggers"),
         ("init_scripts", "Map scripts"))
# The order of the kinds in a zone's file, which a zone's listing follows
FILE_ORDER = ("bg_events", "npcs", "triggers", "init_scripts")


class ScriptNames:
    """The labels of the field scripts by their numbers, as the repository's script files give them"""

    def __init__(self):
        self.labels = {(file, script_id): label for label, (file, script_id) in script_entries().items()}
        self.globals = {script_id: label for (file, script_id), label in self.labels.items()
                        if file.startswith("global_") and script_id >= GLOBAL_SCRIPTS}
        self.trainers = names("TRAINER_")

    def name(self, script: int, script_file: str) -> str:
        if TRAINER_SCRIPTS <= script < TRAINER_SCRIPTS_END:
            second = script >= TRAINER_PAIR_SCRIPTS
            trainer = script - (TRAINER_PAIR_SCRIPTS if second else TRAINER_SCRIPTS)
            trainer_name = self.trainers.get(trainer, f"trainer {trainer}")
            return f"the {'second ' if second else ''}battle script of {trainer_name}"
        if script >= GLOBAL_SCRIPTS:
            return self.globals.get(script, f"global script {script}")
        if script == 0:
            return "no script"
        return self.labels.get((script_file, script), f"script {script} of {script_file}")


def zones_events(files: Path) -> list[tuple[str, str, dict]]:
    """Each zone's events from the built archives, in the zones' order, with the zone and its script file's name"""
    (headers,) = read_narc((files / HEADERS_ARCHIVE).read_bytes())
    members = read_narc((files / EVENTS_ARCHIVE).read_bytes())
    zones = ordered_names("zones")
    result = []
    used = set()
    for i in range(len(headers) // HEADER_SIZE):
        scripts, = struct.unpack_from("<H", headers, HEADER_SIZE * i + HEADER_SCRIPTS)
        number, = struct.unpack_from("<H", headers, HEADER_SIZE * i + HEADER_EVENTS)
        used.add(number)
        script_file = str(name("SCRIPTS_", scripts)).removeprefix("SCRIPTS_").lower()
        result.append((zones[i], script_file, events_json(members[number])))
    for number, member in enumerate(members):
        if number not in used and member != PLACEHOLDER:
            sys.exit(f"events file {number} belongs to no zone and isn't the placeholder")
    return result


def scripts_of(key: str, events: dict):
    """Each event of a kind with what to call it and the script it runs; a map script table gives each condition's"""
    for i, event in enumerate(events[key]):
        what = f"{key}[{i}]"
        if key == "init_scripts":
            if "conditions" in event:
                for j, condition in enumerate(event["conditions"]):
                    yield f"{what}.conditions[{j}]", condition["script"]
                continue
            what += f" (type {event['type']})"
        if key == "npcs":
            what += f" id {event['id']}"
        if "grid" in event:
            what += f" at x {event['grid']['x']}, z {event['grid']['z']}"
        elif "rail" in event:
            what += " on a rail"
        yield what, event["script"]


def plural(number: int, word: str) -> str:
    return f"{number} {word}{'' if number == 1 else 's'}"


def census(files: Path, by_zone: bool) -> list[str]:
    zones = zones_events(files)
    script_names = ScriptNames()
    lines = [f"{len(zones)} zones' events in {files / EVENTS_ARCHIVE}"]
    listing = []
    totals = {key: Counter() for key, _ in KINDS}
    with_kind = Counter()
    for zone, script_file, events in zones:
        zone_lines = []
        for key in FILE_ORDER:
            found = [(what, script_names.name(script, script_file)) for what, script in scripts_of(key, events)]
            totals[key].update(label for _, label in found)
            with_kind[key] += bool(found)
            zone_lines += [f"    {what}: {label}" for what, label in found]
        if zone_lines:
            listing += [f"{zone}:", *zone_lines]
    for key, title in KINDS:
        total = sum(totals[key].values())
        lines.append(f"{title}: {total} in {plural(with_kind[key], 'zone')}" if total else f"{title}: 0")
        lines += [f"    {number} {label}" for label, number in sorted(totals[key].items())]
    warps = [len(events["warps"]) for _, _, events in zones]
    lines.append(f"Warps: {sum(warps)} in {plural(sum(1 for n in warps if n), 'zone')}")
    return lines + (listing if by_zone else [])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--files", type=Path, default=REPOSITORY / FILES, help="the built files/ directory")
    parser.add_argument("--zones", action="store_true", help="also list each zone's events, but the warps")
    arguments = parser.parse_args(argv)
    print("\n".join(census(arguments.files, arguments.zones)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
