"""The Move Maestro's menu, from Gauntlet's C compiled for this computer with clang, with the game's move data stubbed
by res/moves: which moves he offers, and that a Base move's panel is read from the game's move data each time. It also
checks that the screen's C draws what the approved mock-ups and art say (tools/gauntlet/move_maestro_mockup.py and
res/gauntlet/move_maestro/panels.json). It needs the generated headers of a build (`ninja`) and skips without them.

    .venv/bin/python -m unittest tools.gauntlet.test_move_maestro_menu

How the screen looks and how it takes input are the emulator's (.scratch/move-maestro-prototype/spec.md, testing
decisions).
"""
import json
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from tools.data.datajson import value
from tools.data.gen_constants import ordered_names
from tools.gauntlet import move_maestro_art as art
from tools.gauntlet import move_maestro_mockup as mockup
from tools.gauntlet.test_debug_mode import GENERATED

ROOT = Path(__file__).resolve().parents[2]
MOVE_MAESTRO_C = ROOT / "src/gauntlet/gauntlet_move_maestro.c"
SCREEN_C = ROOT / "src/gauntlet/gauntlet_move_maestro_screen.c"
PANELS = ROOT / "res/gauntlet/move_maestro/panels.json"
MOVES = ROOT / "res/moves"

# What the stub of PML_MoveGetParam knows of each move, in the order of its table's fields
FIELDS = ("type", "category", "power", "accuracy", "pp", "priority", "target", "condition", "chance")

DRIVER = r"""
#include <stdio.h>
#include "gauntlet/gauntlet_move_maestro.h"
#include "pml/pml_move_tool.h"

typedef struct {
    int type, category, power, accuracy, pp, priority, target, condition, chance;
} StubMove;

static const StubMove sMoves[] = {
@MOVES@
};

s32 PML_MoveGetParam(u16 move, u32 param) {
    const StubMove *data = &sMoves[move];

    switch (param) {
    case MOVE_PARAM_TYPE:
        return data->type;
    case MOVE_PARAM_CATEGORY:
        return data->category;
    case MOVE_PARAM_POWER:
        return data->power;
    case MOVE_PARAM_ACCURACY:
        return data->accuracy;
    case MOVE_PARAM_PP:
        return data->pp;
    case MOVE_PARAM_PRIORITY:
        return data->priority;
    case MOVE_PARAM_TARGET:
        return data->target;
    case MOVE_PARAM_CONDITION:
        return data->condition;
    case MOVE_PARAM_CONDITION_CHANCE:
        return data->chance;
    }
    return 0;
}

int main(void) {
    GauntletMoveMaestroMoveData data;
    u32 i;

    for (i = 0; i < GauntletMoveMaestro_GetOfferCount(); i++) {
        u16 move = GauntletMoveMaestro_GetOfferedMove(i);

        GauntletMoveMaestro_ReadBaseMove(move, &data);
        printf("%u %d %d %d %d %d %d %d %d %d\n", move, data.type, data.category, data.power, data.accuracy, data.pp,
               data.priority, data.target, data.condition, data.conditionChance);
    }
    return 0;
}
"""


def move_data(directory: Path) -> dict[str, int]:
    """A move's numbers as res/moves has them, by FIELDS"""
    data = json.loads((directory / "data.json").read_text())
    where = directory.name
    return {"type": value(data["type"], where), "category": value(data["category"], where), "power": data["power"],
            "accuracy": data["accuracy"], "pp": data["pp"], "priority": data["priority"],
            "target": value(data["target"], where), "condition": value(data["inflicts"]["condition"], where),
            "chance": data["inflicts"]["chance"]}


def run_menu(changes: dict[tuple[str, str], int] | None = None) -> list[list[int]]:
    """Compiles Gauntlet's menu C against the move data of res/moves, with changes {(MOVE_X, field): number} made to
    it, and returns a line per move on offer: the move and FIELDS as the menu read them."""
    changes = changes or {}
    rows = []
    for move in ordered_names("moves"):
        directory = MOVES / move.removeprefix("MOVE_").lower()
        data = move_data(directory) if directory.exists() else dict.fromkeys(FIELDS, 0)
        for (changed, field), number in changes.items():
            if changed == move:
                data[field] = number
        rows.append("    { " + ", ".join(str(data[field]) for field in FIELDS) + " },")
    with tempfile.TemporaryDirectory() as directory:
        build = Path(directory)
        (build / "driver.c").write_text(DRIVER.replace("@MOVES@", "\n".join(rows)))
        includes = [arg for d in ("include", "lib/nitro/include", "lib/nnsys/include", GENERATED)
                    for arg in ("-iquote", ROOT / d)]
        # __thumb takes nitro/math.h's C inline in place of its ARM asm block, which clang can't compile
        result = subprocess.run(["clang", "-std=c99", "-Wno-macro-redefined", "-D__thumb", *includes, "-o",
                                 build / "driver", build / "driver.c", MOVE_MAESTRO_C], capture_output=True, text=True)
        if result.returncode != 0:
            raise RuntimeError(f"compiling the Move Maestro's menu failed:\n{result.stderr}")
        output = subprocess.run([str(build / "driver")], capture_output=True, text=True, check=True).stdout
    return [[int(number) for number in line.split()] for line in output.splitlines()]


def constant(name: str) -> int:
    return value(name, "the test")


@unittest.skipUnless(shutil.which("clang"), "needs clang")
@unittest.skipUnless((GENERATED / "constants/moves.h").exists(), "needs the generated headers of a build")
class TheMovesOnOffer(unittest.TestCase):
    """Step one of the menu: the moves he offers, and each one's Base move as the panel shows it"""

    @classmethod
    def setUpClass(cls):
        cls.lines = run_menu()

    def test_he_offers_flamethrower_then_surf(self):
        self.assertEqual([line[0] for line in self.lines], [constant("MOVE_FLAMETHROWER"), constant("MOVE_SURF")])

    def test_flamethrower_is_a_special_fire_move_of_95_100_15_0_at_one_target_burning_10_percent(self):
        self.assertEqual(self.lines[0][1:], [constant("TYPE_FIRE"), constant("MOVE_CATEGORY_SPECIAL"), 95, 100, 15, 0,
                                             constant("MOVE_TARGET_SELECTED"), constant("CONDITION_BURN"), 10])

    def test_surf_is_a_special_water_move_of_95_100_15_0_at_all_adjacent_with_no_side_effect(self):
        self.assertEqual(self.lines[1][1:], [constant("TYPE_WATER"), constant("MOVE_CATEGORY_SPECIAL"), 95, 100, 15, 0,
                                             constant("MOVE_TARGET_ALL_ADJACENT"), constant("CONDITION_NONE"), 0])

    def test_a_base_move_follows_the_game_s_move_data_and_not_a_table_of_gauntlet_s(self):
        lines = run_menu({("MOVE_FLAMETHROWER", "power"): 42, ("MOVE_SURF", "priority"): -3,
                          ("MOVE_SURF", "condition"): constant("CONDITION_PARALYSIS"), ("MOVE_SURF", "chance"): 30})
        self.assertEqual(lines[0][3], 42)
        self.assertEqual(lines[1][6], -3)
        self.assertEqual(lines[1][8:], [constant("CONDITION_PARALYSIS"), 30])


def c_defines(path: Path) -> dict[str, int]:
    return {name: int(number, 0) for name, number in
            re.findall(r"^#define (MOVE_MAESTRO_\w+) (-?(?:0x[0-9a-fA-F]+|\d+))$", path.read_text(), re.MULTILINE)}


class TheScreenAsApproved(unittest.TestCase):
    """The screen's C places what the approved mock-ups place, with the approved art's tiles"""

    @classmethod
    def setUpClass(cls):
        cls.defines = c_defines(SCREEN_C)
        cls.source = SCREEN_C.read_text()

    def test_the_layout_is_the_mock_ups(self):
        expected = {
            "NAME_X": mockup.NAME_X, "NAME_Y": mockup.NAME_Y, "TYPE_ICON_X": mockup.TYPE_ICON_X,
            "CATEGORY_ICON_X": mockup.CATEGORY_ICON_X, "ICON_Y": mockup.ICON_Y,
            "BACK_X": mockup.BACK_TILE[0], "BACK_Y": mockup.BACK_TILE[1],
            "LIST_X": mockup.LIST_PANEL[0], "LIST_Y": mockup.LIST_PANEL[1], "LIST_WIDTH": mockup.LIST_PANEL[2],
            "LIST_ICON_X": mockup.LIST_ICON_X, "LIST_NAME_X": mockup.LIST_NAME_X, "LIST_KIND_X": mockup.LIST_KIND_X,
            "DATA_X": mockup.DATA_PANEL[0], "DATA_Y": mockup.DATA_PANEL[1], "DATA_WIDTH": mockup.DATA_PANEL[2],
            "DATA_HEIGHT": mockup.DATA_PANEL[3], "DATA_LABEL_X": mockup.DATA_LABEL_X,
            "DATA_BEFORE_RIGHT": mockup.DATA_BEFORE_RIGHT, "DATA_ARROW_X": mockup.DATA_ARROW_X,
            "DATA_VALUE_RIGHT": mockup.DATA_VALUE_RIGHT, "DATA_TEXT_Y": mockup.DATA_Y,
            "DATA_PITCH": mockup.DATA_PITCH,
            "DESCRIPTION_X": mockup.DESCRIPTION_PANEL[0], "DESCRIPTION_Y": mockup.DESCRIPTION_PANEL[1],
            "DESCRIPTION_WIDTH": mockup.DESCRIPTION_PANEL[2], "DESCRIPTION_HEIGHT": mockup.DESCRIPTION_PANEL[3],
            "DESCRIPTION_TEXT_X": mockup.DESCRIPTION_X, "DESCRIPTION_TEXT_Y": mockup.DESCRIPTION_Y,
        }
        self.assertEqual({name: self.defines.get("MOVE_MAESTRO_" + name) for name in expected}, expected)

    def test_the_text_s_colors_are_the_approved_palette_s(self):
        names = ("text", "text_shadow", "red", "red_shadow", "green", "green_shadow", "white", "dark_shadow", "label")
        colors = {name: self.defines.get("MOVE_MAESTRO_COLOR_" + name.upper()) for name in names}
        self.assertEqual(colors, {name: art.SCREEN[name] for name in names})

    def test_the_panels_tiles_are_the_approved_art_s(self):
        names = json.loads(PANELS.read_text())["tiles"]
        tiles = {name: self.defines.get("MOVE_MAESTRO_TILE_" + name.upper()) for name in names}
        self.assertEqual(tiles, names)

    def test_the_back_button_is_the_approved_art_s(self):
        button = json.loads(PANELS.read_text())["back_button"]
        self.assertEqual((self.defines.get("MOVE_MAESTRO_BACK_WIDTH"), self.defines.get("MOVE_MAESTRO_BACK_HEIGHT")),
                         (button["width"], button["height"]))
        table = re.search(r"sBackButton\[[^]]*\] = \{([^;]*)\};", self.source).group(1)
        entries = [(int(index), hflip == "TRUE", vflip == "TRUE") for index, hflip, vflip in
                   re.findall(r"\{ (\d+), (TRUE|FALSE), (TRUE|FALSE) \}", table)]
        self.assertEqual(entries, [tuple(entry) for entry in button["entries"]])


if __name__ == "__main__":
    unittest.main()
