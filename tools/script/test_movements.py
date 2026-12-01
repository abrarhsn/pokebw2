#!/usr/bin/env python3
"""Check that every movement action's name (include/constants/movements.h) has the value of the engine's table entry it
describes, the index of that entry in ACTOR_ACTION_COMMAND_TABLES (src/field/actor/actor_move_data.c), and that every
entry of the table has a name.

    python3 -m unittest tools.script.test_movements

A name describes an entry when the two read the same without their underscores (MOVEMENT_WALK_UP_16F and
ACTION_COMMAND_WALK_UP16_F_TABLE), or by IRREGULAR_ENTRIES for the tables that swan named another way.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HEADER = ROOT / "include/constants/movements.h"
TABLES = ROOT / "src/field/actor/actor_move_data.c"

# The tables whose names don't spell their actions', with the action each one is: the first of a row of four (up) is
# named after the row, and the emotes after the bubble they show
IRREGULAR_ENTRIES = {
    "DIRECTION": "FACE_UP",
    "WALK32": "WALK_UP_32F",
    "WALK16": "WALK_UP_16F",
    "WALK8": "WALK_UP_8F",
    "WALK4": "WALK_UP_4F",
    "WALK2": "WALK_UP_2F",
    "TURN32": "STAY_WALK_UP_32F",
    "TURN16": "STAY_WALK_UP_16F",
    "TURN8": "STAY_WALK_UP_8F",
    "TURN4": "STAY_WALK_UP_4F",
    "TURN2": "STAY_WALK_UP_2F",
    "JUMP16F": "STAY_JUMP_UP_16F",
    "JUMP8F": "STAY_JUMP_UP_8F",
    "RUN4F": "DASH_UP_4F",
    "MARK_WAIT_EXCL": "EXCLAMATION_MARK",
    "MARK_WAIT_EXCL_DUPLICATE": "EXCLAMATION_MARK_2",
    "MARK_WAIT_EXCL_DUPLICATE2": "EXCLAMATION_MARK_3",
    "MARK_WAIT_EXCL_NO_SE": "EXCLAMATION_MARK_NO_SE",
    "MARK_WAIT_QUESTION": "QUESTION_MARK",
    "MARK_WAIT_NOTE": "MUSIC_NOTE",
    "MARK_WAIT_NOTE_NO_SE": "MUSIC_NOTE_NO_SE",
    "MARK_WAIT_ELLIPSIS": "ELLIPSIS",
    "SET_ANIM10_DUPLICATE": "SET_ANIM10_2",
    "SET_ANIM10_DUPLICATE2": "SET_ANIM10_3",
}


def read_movements():
    """The movement actions' names by value, without MOVEMENT_END."""
    names = {}
    for name, value in re.findall(r"^#define MOVEMENT_(\w+) (\w+)$", HEADER.read_text(), re.M):
        if name != "END":
            names[name] = int(value, 0)
    return names


def read_table():
    """The entries of ACTOR_ACTION_COMMAND_TABLES, in order, without ACTION_COMMAND_ and _TABLE."""
    body = re.search(r"ACTOR_ACTION_COMMAND_TABLES\[\] = \{(.*?)\};", TABLES.read_text(), re.S).group(1)
    entries = re.findall(r"ACTION_COMMAND_(\w+?)(?:_TABLE)?,", body)
    return entries


def spelling(name):
    return name.replace("_", "")


class MovementNameTests(unittest.TestCase):
    def test_every_name_has_the_value_of_the_entry_it_describes(self):
        entries = read_table()
        for name, value in read_movements().items():
            with self.subTest(name=name, value=value):
                self.assertLess(value, len(entries))
                entry = entries[value]
                self.assertEqual(spelling(IRREGULAR_ENTRIES.get(entry, entry)), spelling(name), entry)

    def test_every_entry_has_one_name(self):
        values = sorted(read_movements().values())
        self.assertEqual(values, list(range(len(read_table()))))

    def test_the_irregular_entries_are_in_the_table(self):
        self.assertLessEqual(set(IRREGULAR_ENTRIES), set(read_table()))


if __name__ == "__main__":
    unittest.main()
