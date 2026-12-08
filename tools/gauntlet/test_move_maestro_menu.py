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
from dataclasses import dataclass
from pathlib import Path

from tools.data.datajson import value
from tools.data.gen_constants import ordered_names
from tools.gauntlet import move_maestro_art as art
from tools.gauntlet import move_maestro_mockup as mockup
from tools.gauntlet.test_debug_mode import GENERATED

ROOT = Path(__file__).resolve().parents[2]
MOVE_MAESTRO_C = ROOT / "src/gauntlet/gauntlet_move_maestro.c"
MOVE_MAESTRO_H = ROOT / "include/gauntlet/gauntlet_move_maestro.h"
SCREEN_C = ROOT / "src/gauntlet/gauntlet_move_maestro_screen.c"
PANELS = ROOT / "res/gauntlet/move_maestro/panels.json"
ISLAND_TEXT = ROOT / "res/text/script/gauntlet_debug_island.txt"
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

// The accuracies of the test of GauntletMoveMaestro_NeverMisses
static const u8 sAccuracies[] = { 0, 1, 85, 100, 101, 255 };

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
    GauntletMoveMaestroMoveData after;
    u8 verdicts[GAUNTLET_MOVE_MAESTRO_ROW_COUNT];
    u32 i;
    u32 j;
    u32 row;

    for (i = 0; i < GauntletMoveMaestro_GetOfferCount(); i++) {
        u16 move = GauntletMoveMaestro_GetOfferedMove(i);

        GauntletMoveMaestro_ReadBaseMove(move, &data);
        printf("%u %d %d %d %d %d %d %d %d %d\n", move, data.type, data.category, data.power, data.accuracy, data.pp,
               data.priority, data.target, data.condition, data.conditionChance);
    }
    // Then a line per Move variant: the offer, its kind, price and description, the values it gives the rows, and the
    // verdict of each row
    for (i = 0; i < GauntletMoveMaestro_GetOfferCount(); i++) {
        GauntletMoveMaestro_ReadBaseMove(GauntletMoveMaestro_GetOfferedMove(i), &data);
        for (j = 0; j < GauntletMoveMaestro_GetVariantCount(i); j++) {
            const GauntletMoveMaestroVariant *variant = GauntletMoveMaestro_GetVariant(i, j);

            GauntletMoveMaestro_CompareVariant(&data, variant, &after, verdicts);
            printf("variant %u %d %d %d %d %d %d %d %d %d %d", i, variant->kind, variant->price, variant->description,
                   after.power, after.accuracy, after.pp, after.priority, after.target, after.conditionChance,
                   after.userHp);
            for (row = 0; row < GAUNTLET_MOVE_MAESTRO_ROW_COUNT; row++) {
                printf(" %d", verdicts[row]);
            }
            printf("\n");
        }
    }
    // Then whether a move of each of these accuracies never misses
    printf("never-misses");
    for (i = 0; i < sizeof(sAccuracies) / sizeof(sAccuracies[0]); i++) {
        printf(" %d", GauntletMoveMaestro_NeverMisses(sAccuracies[i]));
    }
    printf("\n");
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


def stub_rows(changes: dict[tuple[str, str], int]) -> list[str]:
    """The stub's table of every move's FIELDS from res/moves, with changes {(MOVE_X, field): number} made to it"""
    rows = []
    for move in ordered_names("moves"):
        directory = MOVES / move.removeprefix("MOVE_").lower()
        data = move_data(directory) if directory.exists() else dict.fromkeys(FIELDS, 0)
        for (changed, field), number in changes.items():
            if changed == move:
                data[field] = number
        rows.append("    { " + ", ".join(str(data[field]) for field in FIELDS) + " },")
    return rows


def compile_and_run(build: Path) -> str:
    """Compiles build/driver.c with Gauntlet's menu C and returns what it prints"""
    includes = [arg for d in ("include", "lib/nitro/include", "lib/nnsys/include", GENERATED)
                for arg in ("-iquote", ROOT / d)]
    # __thumb takes nitro/math.h's C inline in place of its ARM asm block, which clang can't compile
    result = subprocess.run(["clang", "-std=c99", "-Wno-macro-redefined", "-D__thumb", *includes, "-o",
                             build / "driver", build / "driver.c", MOVE_MAESTRO_C], capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"compiling the Move Maestro's menu failed:\n{result.stderr}")
    return subprocess.run([str(build / "driver")], capture_output=True, text=True, check=True).stdout


def run_menu(changes: dict[tuple[str, str], int] | None = None) -> list[list[int]]:
    """Compiles Gauntlet's menu C against the move data of res/moves, with changes {(MOVE_X, field): number} made to
    it, and returns a line per move on offer: the move and FIELDS as the menu read them."""
    with tempfile.TemporaryDirectory() as directory:
        build = Path(directory)
        (build / "driver.c").write_text(DRIVER.replace("@MOVES@", "\n".join(stub_rows(changes or {}))))
        output = compile_and_run(build)
    return [[int(number) for number in line.split()] for line in output.splitlines()
            if not line.startswith(("variant", "never-misses"))]


# The rows of the panel that a comparison judges, and its verdicts, as the header names them
ROWS = ("power", "accuracy", "pp", "priority", "target", "effect", "user_effect")
VERDICTS = ("unchanged", "better", "worse")


@dataclass
class Variant:
    """A Move variant as the menu has it: the move on offer, its kind, price and description, the values it gives
    the panel's rows, and each row's verdict against the Base move"""
    offer: int
    kind: int
    price: int
    description: int
    after: dict[str, int]
    verdicts: dict[str, str]


def run_variants() -> list[Variant]:
    """Compiles Gauntlet's menu C as run_menu does and returns its Move variants, compared with their Base moves"""
    with tempfile.TemporaryDirectory() as directory:
        build = Path(directory)
        (build / "driver.c").write_text(DRIVER.replace("@MOVES@", "\n".join(stub_rows({}))))
        output = compile_and_run(build)
    variants = []
    for line in output.splitlines():
        if not line.startswith("variant"):
            continue
        numbers = [int(number) for number in line.split()[1:]]
        offer, kind, price, description = numbers[:4]
        after = dict(zip(("power", "accuracy", "pp", "priority", "target", "chance", "user_hp"), numbers[4:11]))
        rows = [name.lower() for name in header_enum("GAUNTLET_MOVE_MAESTRO_ROW_") if name != "COUNT"]
        names = [name.lower() for name in header_enum("GAUNTLET_MOVE_MAESTRO_VERDICT_")]
        if sorted(rows) != sorted(ROWS) or sorted(names) != sorted(VERDICTS):
            raise RuntimeError(f"the header's rows {rows} or verdicts {names} are not the test's")
        verdicts = {row: names[verdict] for row, verdict in zip(rows, numbers[11:])}
        variants.append(Variant(offer, kind, price, description, after, verdicts))
    return variants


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


def header_enum(prefix: str) -> list[str]:
    """The names of an enum of the menu's header that start with prefix, in order, which are its values from 0"""
    return re.findall(r"^\s+" + prefix + r"(\w+),$", MOVE_MAESTRO_H.read_text(), re.MULTILINE)


def kind(name: str) -> int:
    return header_enum("GAUNTLET_MOVE_MAESTRO_KIND_").index(name)


@unittest.skipUnless(shutil.which("clang"), "needs clang")
@unittest.skipUnless((GENERATED / "constants/moves.h").exists(), "needs the generated headers of a build")
class ComparingMoveVariants(unittest.TestCase):
    """Step two of the menu: each move's Move variants, the spec's seven examples, and the verdict of each of the
    panel's rows against the Base move, read from the game's move data"""

    @classmethod
    def setUpClass(cls):
        cls.variants = run_variants()

    def of(self, offer: int) -> list[Variant]:
        return [variant for variant in self.variants if variant.offer == offer]

    def assert_variant(self, variant: Variant, changed: dict[str, int], better: set[str], worse: set[str]):
        """The variant gives the rows of changed their numbers, with the Base move's elsewhere, and its verdicts are
        better for better, worse for worse and unchanged for the rest"""
        self.assertEqual({row: variant.after[row] for row in changed}, changed)
        expected = {row: "better" if row in better else "worse" if row in worse else "unchanged" for row in ROWS}
        self.assertEqual(variant.verdicts, expected)

    def test_flamethrower_has_four_move_variants_power_effect_priority_and_user_effect(self):
        self.assertEqual([variant.kind for variant in self.of(0)],
                         [kind("POWER"), kind("EFFECT"), kind("PRIORITY"), kind("USER_EFFECT")])

    def test_surf_has_three_move_variants_and_no_effect_variant(self):
        self.assertEqual([variant.kind for variant in self.of(1)],
                         [kind("POWER"), kind("PRIORITY"), kind("USER_EFFECT")])

    def test_flamethrower_s_power_variant_trades_accuracy_for_power(self):
        self.assert_variant(self.of(0)[0], {"power": 115, "accuracy": 85, "pp": 15, "priority": 0, "chance": 10},
                            {"power"}, {"accuracy"})

    def test_flamethrower_s_effect_variant_trades_power_for_the_burn_s_chance(self):
        self.assert_variant(self.of(0)[1], {"power": 70, "accuracy": 100, "chance": 50}, {"effect"}, {"power"})

    def test_flamethrower_s_priority_variant_trades_power_for_priority(self):
        self.assert_variant(self.of(0)[2], {"power": 60, "priority": 1, "chance": 10}, {"priority"}, {"power"})

    def test_flamethrower_s_user_effect_variant_costs_the_user_10_percent_hp_for_power(self):
        self.assert_variant(self.of(0)[3], {"power": 110, "user_hp": -10}, {"power"}, {"user_effect"})

    def test_surf_s_power_variant_trades_accuracy_for_power(self):
        self.assert_variant(self.of(1)[0], {"power": 115, "accuracy": 85, "chance": 0}, {"power"}, {"accuracy"})

    def test_surf_s_priority_variant_trades_power_for_priority(self):
        self.assert_variant(self.of(1)[1], {"power": 60, "priority": 1}, {"priority"}, {"power"})

    def test_surf_s_user_effect_variant_heals_the_user_10_percent_hp_for_power(self):
        self.assert_variant(self.of(1)[2], {"power": 80, "user_hp": 10}, {"user_effect"}, {"power"})

    def test_the_prices_are_the_spec_s(self):
        self.assertEqual([variant.price for variant in self.variants], [3, 3, 4, 4, 3, 4, 4])

    def test_every_move_variant_changes_a_row_and_has_a_description_of_its_own(self):
        for variant in self.variants:
            self.assertNotEqual(set(variant.verdicts.values()), {"unchanged"})
        self.assertEqual(len({variant.description for variant in self.variants}), len(self.variants))

    def test_a_move_variant_compares_with_the_game_s_move_data_and_not_a_table_of_gauntlet_s(self):
        # With Flamethrower at 120 power in the move data, its Power variant's 115 is worse, not better
        with tempfile.TemporaryDirectory() as directory:
            build = Path(directory)
            (build / "driver.c").write_text(
                DRIVER.replace("@MOVES@", "\n".join(stub_rows({("MOVE_FLAMETHROWER", "power"): 120}))))
            line = next(line for line in compile_and_run(build).splitlines() if line.startswith("variant 0"))
        verdicts = [name.lower() for name in header_enum("GAUNTLET_MOVE_MAESTRO_VERDICT_")]
        self.assertEqual(verdicts[int(line.split()[12])], "worse")

    def test_a_move_of_accuracy_0_or_above_100_never_misses_and_one_of_1_to_100_can(self):
        with tempfile.TemporaryDirectory() as directory:
            build = Path(directory)
            (build / "driver.c").write_text(DRIVER.replace("@MOVES@", "\n".join(stub_rows({}))))
            line = next(line for line in compile_and_run(build).splitlines() if line.startswith("never-misses"))
        # For the accuracies 0, 1, 85, 100, 101 and 255
        self.assertEqual([int(number) for number in line.split()[1:]], [1, 0, 0, 0, 1, 1])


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
            "CARD_X": mockup.CARD_X, "CARD_Y": mockup.CARD_Y, "CARD_WIDTH": mockup.CARD_WIDTH,
            "CARD_HEIGHT": mockup.CARD_HEIGHT, "CARD_COLUMNS": mockup.CARD_COLUMNS, "MAX_CARDS": mockup.MAX_CARDS,
            "CARD_NAME_X": mockup.CARD_NAME_X, "CARD_NAME_Y": mockup.CARD_NAME_Y,
            "CARD_TYPE_ICON_X": mockup.CARD_TYPE_ICON_X, "CARD_CATEGORY_ICON_X": mockup.CARD_CATEGORY_ICON_X,
            "CARD_ICON_Y": mockup.CARD_ICON_Y,
            "LIST_X": mockup.LIST_PANEL[0], "LIST_Y": mockup.LIST_PANEL[1], "LIST_WIDTH": mockup.LIST_PANEL[2],
            "LIST_KIND_X": mockup.LIST_KIND_X,
            "DATA_X": mockup.DATA_PANEL[0], "DATA_Y": mockup.DATA_PANEL[1], "DATA_WIDTH": mockup.DATA_PANEL[2],
            "DATA_HEIGHT": mockup.DATA_PANEL[3], "DATA_LABEL_X": mockup.DATA_LABEL_X,
            "DATA_BEFORE_RIGHT": mockup.DATA_BEFORE_RIGHT, "DATA_ARROW_X": mockup.DATA_ARROW_X,
            "DATA_VALUE_RIGHT": mockup.DATA_VALUE_RIGHT, "DATA_TEXT_Y": mockup.DATA_Y,
            "DATA_PITCH": mockup.DATA_PITCH,
            "DESCRIPTION_X": mockup.DESCRIPTION_PANEL[0], "DESCRIPTION_Y": mockup.DESCRIPTION_PANEL[1],
            "DESCRIPTION_WIDTH": mockup.DESCRIPTION_PANEL[2], "DESCRIPTION_HEIGHT": mockup.DESCRIPTION_PANEL[3],
            "DESCRIPTION_TEXT_X": mockup.DESCRIPTION_X, "DESCRIPTION_TEXT_Y": mockup.DESCRIPTION_Y,
            "PRICE_X": mockup.PRICE_PANEL[0], "PRICE_Y": mockup.PRICE_PANEL[1], "PRICE_WIDTH": mockup.PRICE_PANEL[2],
            "PRICE_HEIGHT": mockup.PRICE_PANEL[3], "PRICE_LABEL_X": mockup.PRICE_LABEL_X,
            "PRICE_TEXT_Y": mockup.PRICE_TEXT_Y, "PRICE_ICON_X": mockup.PRICE_ICON_X,
            "PRICE_ICON_Y": mockup.PRICE_ICON_Y, "PRICE_VALUE_X": mockup.PRICE_X,
        }
        self.assertEqual({name: self.defines.get("MOVE_MAESTRO_" + name) for name in expected}, expected)

    def test_the_description_s_lines_are_as_far_apart_as_the_game_s_renderer_puts_them(self):
        # The screen prints a description in one call, so its lines are the renderer's newline apart
        renderer = (ROOT / "src/system/ui/ui_print_system.c").read_text()
        newline = re.search(r"case CHAR_NEWLINE:\s+str\+\+;\s+renderer->x = renderer->startX;\s+renderer->y \+= (\d+);",
                            renderer)
        self.assertEqual(mockup.DESCRIPTION_PITCH, int(newline.group(1)))

    def test_the_text_s_colors_are_the_approved_palette_s(self):
        names = ("text", "text_shadow", "red", "red_shadow", "green", "green_shadow", "white", "dark_shadow", "label")
        colors = {name: self.defines.get("MOVE_MAESTRO_COLOR_" + name.upper()) for name in names}
        self.assertEqual(colors, {name: art.SCREEN[name] for name in names})

    def test_the_move_variants_words_are_the_mock_ups(self):
        # The kinds' names, the arrow, the price's sign and the seven descriptions, as the approved mock-ups show them
        lines = dict(re.findall(r"^GauntletDebugIsland_Text_MoveMaestro(\w+) = (.*)$", ISLAND_TEXT.read_text(),
                                re.MULTILINE))
        kinds = [lines["Kind" + kind.title().replace(" ", "")] for kind in ("Power", "Effect", "Priority",
                                                                           "User effect")]
        self.assertEqual(kinds, ["Power", "Effect", "Priority", "User effect"])
        self.assertEqual(lines["Arrow"], "→")
        self.assertEqual(lines["ChooseMove"], mockup.TITLE)
        self.assertEqual(lines["PriceHeartScales"], "×{0202:0}")
        for move, variants in mockup.VARIANTS.items():
            for variant in variants:
                name = move.title() + variant["kind"].title().replace(" ", "")
                self.assertEqual(lines[name].replace("\\n", "\n"), variant["description"], name)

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

    def test_the_back_button_is_touched_on_its_drawn_plate(self):
        button = json.loads(PANELS.read_text())["back_button"]
        plate = [self.defines.get("MOVE_MAESTRO_BACK_PLATE_" + name) for name in ("X", "Y", "WIDTH", "HEIGHT")]
        self.assertEqual(plate, button["plate"])
        # The touch rectangle is the plate's pixels, from the button's tile
        self.assertIn("back->rect.left = MOVE_MAESTRO_BACK_X * 8 + MOVE_MAESTRO_BACK_PLATE_X;", self.source)
        self.assertIn("back->rect.top = MOVE_MAESTRO_BACK_Y * 8 + MOVE_MAESTRO_BACK_PLATE_Y;", self.source)
        self.assertIn("back->rect.right = back->rect.left + MOVE_MAESTRO_BACK_PLATE_WIDTH - 1;", self.source)
        self.assertIn("back->rect.bottom = back->rect.top + MOVE_MAESTRO_BACK_PLATE_HEIGHT - 1;", self.source)


if __name__ == "__main__":
    unittest.main()
