"""events_census.py on a small made-up built tree: a zone header archive and an events archive, packed as the build
packs them, with the repository's own script files naming the scripts.

    .venv/bin/python -m unittest tools.gauntlet.test_events_census
"""
import contextlib
import io
import struct
import tempfile
import unittest
from pathlib import Path

from tools.data.event_data import PLACEHOLDER, events_bytes
from tools.data.gen_constants import load, ordered_names
from tools.data.narc import write_narc
from tools.gauntlet import events_census
from tools.script.script_ids import script_entries

ZONES = ordered_names("zones")
SCRIPT_FILES = load("field_scripts")
SCRIPT_IDS = {label: script_id for label, (_, script_id) in script_entries().items()}


def header(scripts: str, events: int) -> bytes:
    """A zone's header of 0x30 bytes, with only what the census reads: its script file and its events' file"""
    data = bytearray(0x30)
    struct.pack_into("<H", data, 6, SCRIPT_FILES[scripts])
    struct.pack_into("<H", data, 0x16, events)
    return bytes(data)


def npc(uid, script, x=4, z=2):
    return {"id": uid, "model": "OBJ_CODE_POLICEMAN", "movement": 0, "type": 0, "flag": 0, "script": script,
            "direction": 0, "params": [0, 0, 0], "area": {"width": 0, "height": 0}, "grid": {"x": x, "z": z, "y": 0}}


def bg_event(script, x=1, z=1):
    return {"script": script, "condition": 0, "direction": 0, "grid": {"x": x, "y": 0, "z": z}}


def trigger(script, x=2, z=3):
    return {"script": script, "var": 0x4000, "value": 0, "type": 0,
            "grid": {"x": x, "z": z, "width": 1, "height": 1, "y": 0}, "unk14": 0}


def warp(x=6):
    return {"zone": 0, "warp": 0, "unk4": 1, "transition": 1,
            "grid": {"x": x, "y": 0, "z": 0, "width": 1, "height": 1, "unk0a": 0}}


def events(bg_events=(), npcs=(), warps=(), triggers=(), init_scripts=()):
    return {"bg_events": list(bg_events), "npcs": list(npcs), "warps": list(warps), "triggers": list(triggers),
            "init_scripts": list(init_scripts)}


NURSE = SCRIPT_IDS["PokemonCenter_Global_Nurse"]
BOULDER = SCRIPT_IDS["FieldMove_Global_StrengthBoulder"]
ELEVATOR = SCRIPT_IDS["Elevator_Global_CasteliaTable1"]
GUARD = SCRIPT_IDS["GauntletAspertiaGate_Npc_ExitGuard"]

# Three zones, the first three of generated/zones.txt, whose events are files 2, 0 and 1 of the archive: a Pokémon
# Center with its nurse and an elevator, a gate whose header names Gauntlet's file, with a guard, a boulder, a trigger
# and a map script, and a zone with warps only. File 3 is the game's placeholder.
HEADERS = [header("SCRIPTS_GAUNTLET_ASPERTIA_CITY", 2), header("SCRIPTS_GAUNTLET_ASPERTIA_GATE", 0),
           header("SCRIPTS_GAUNTLET_ASPERTIA_CITY", 1)]
MEMBERS = [
    events(npcs=[npc(0, GUARD), npc(5, BOULDER, 9, 10)], warps=[warp(), warp(7)], triggers=[trigger(GUARD)],
           init_scripts=[{"type": 3, "script": GUARD}]),
    events(warps=[warp()]),
    events(bg_events=[bg_event(ELEVATOR)], npcs=[npc(0, NURSE, 7, 10)], warps=[warp()]),
]


class EventsCensusTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.files = Path(temp.name)
        (self.files / "a/0/1").mkdir(parents=True)
        (self.files / "a/1/2").mkdir(parents=True)
        (self.files / "a/0/1/2").write_bytes(write_narc([b"".join(HEADERS)]))
        self.write_events(MEMBERS)

    def write_events(self, members):
        (self.files / "a/1/2/6").write_bytes(write_narc([events_bytes(m, "") for m in members] + [PLACEHOLDER]))

    def output(self, *arguments):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(events_census.main(["--files", str(self.files), *arguments]), 0)
        return output.getvalue().splitlines()

    def test_the_census_counts_each_kind_of_event_by_the_script_it_runs(self):
        self.assertEqual(self.output(), [
            f"3 zones' events in {self.files / 'a/1/2/6'}",
            "NPCs: 3 in 2 zones",
            "    1 FieldMove_Global_StrengthBoulder",
            "    1 GauntletAspertiaGate_Npc_ExitGuard",
            "    1 PokemonCenter_Global_Nurse",
            "Background events: 1 in 1 zone",
            "    1 Elevator_Global_CasteliaTable1",
            "Triggers: 1 in 1 zone",
            "    1 GauntletAspertiaGate_Npc_ExitGuard",
            "Map scripts: 1 in 1 zone",
            "    1 GauntletAspertiaGate_Npc_ExitGuard",
            "Warps: 4 in 3 zones",
        ])

    def test_by_zone_it_lists_every_event_but_the_warps_of_each_zone_that_has_one(self):
        self.assertEqual(self.output("--zones")[12:], [
            f"{ZONES[0]}:",
            "    bg_events[0] at x 1, z 1: Elevator_Global_CasteliaTable1",
            "    npcs[0] id 0 at x 7, z 10: PokemonCenter_Global_Nurse",
            f"{ZONES[1]}:",
            "    npcs[0] id 0 at x 4, z 2: GauntletAspertiaGate_Npc_ExitGuard",
            "    npcs[1] id 5 at x 9, z 10: FieldMove_Global_StrengthBoulder",
            "    triggers[0] at x 2, z 3: GauntletAspertiaGate_Npc_ExitGuard",
            "    init_scripts[0] (type 3): GauntletAspertiaGate_Npc_ExitGuard",
        ])

    def test_a_script_that_no_label_names_is_given_by_its_number_and_a_trainer_by_its_battle(self):
        self.write_events([events(npcs=[npc(0, 3001), npc(1, 1999)], bg_events=[bg_event(2)]), MEMBERS[1], MEMBERS[2]])
        lines = self.output()
        self.assertIn("    1 script 1999 of gauntlet_aspertia_gate", lines)
        self.assertIn("    1 script 2 of gauntlet_aspertia_gate", lines)
        self.assertIn("    1 the battle script of TRAINER_SMASHER_ELENA", lines)

    def test_a_condition_table_counts_each_of_its_scripts(self):
        conditions = [{"var": 0x4000, "value": 0, "script": GUARD}, {"var": 0x4001, "value": 1, "script": NURSE}]
        self.write_events([events(init_scripts=[{"type": 1, "conditions": conditions}]), MEMBERS[1], MEMBERS[2]])
        lines = self.output("--zones")
        self.assertIn("Map scripts: 2 in 1 zone", lines)
        self.assertIn("    init_scripts[0].conditions[1]: PokemonCenter_Global_Nurse", lines)


if __name__ == "__main__":
    unittest.main()
