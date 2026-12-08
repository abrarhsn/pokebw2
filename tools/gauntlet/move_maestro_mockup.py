"""Mock-ups of the Move Maestro's screen, the bottom screen of his menu, drawn as the DS would draw it from the art that
move_maestro_art.py writes (the gauntlet_move_maestro_* members of res/graphics/field_menu), the game's font and the game's type, category and item icons.

    .venv/bin/python tools/gauntlet/move_maestro_mockup.py OUT_DIRECTORY

writes each mock-up of MOCKUPS as OUT_DIRECTORY/<name>.png, 256 by 192, and <name>_3x.png, three times as large for
viewing. The screen is drawn by layers as the DS stacks them: the type's background (BG2, with BG3 for a cross-fade),
the panels (BG1), the icons (OBJ) and the text (BG0), in the DS's 5-bit colors. The Base moves are read from
res/moves/; the Move variants are the spec's seven placeholder examples, with placeholder descriptions.

Only the standard library.
"""
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from tools.data.datajson import value  # noqa: E402
from tools.data.nitro_2d import color5, read_indexed_png, read_palette, write_rgba_png  # noqa: E402
from tools.data.nitro_font import read_glyph_png  # noqa: E402
from tools.gauntlet import move_maestro_art as art  # noqa: E402

WIDTH, HEIGHT = 256, 192
FONT = ROOT / "res/fonts/font/00"
ICONS = ROOT / "res/graphics/app_menu_common"
ICON_PALETTES = ROOT / "src/system/ui/ui_app_menu_common.c"
# The members of the common menu archive, as ui_app_menu_common.c gives them
TYPE_ICON_PALETTE_FILE, TYPE_ICON_FILE, CATEGORY_ICON_FILE = 0x21, 0x22, 0x38
HEART_SCALE = ROOT / "res/items/heart_scale"

# The layout, in pixels or, for panels, in tiles (x, y, width, height). The header holds the title in step one and the
# move's name and icons in step two, and the Back button in both
NAME_X, NAME_Y = 8, 4
TITLE = "Choose a move."
TYPE_ICON_X, CATEGORY_ICON_X, ICON_Y = 140, 176, 4
BACK_TILE = (27, 0)
# Step one: a card a move, CARD_COLUMNS to a row under the header, the first at tile (CARD_X, CARD_Y), each CARD_WIDTH
# by CARD_HEIGHT tiles; inside it, in pixels from its corner, the move's name and below it its type and category icons
CARD_X, CARD_Y, CARD_WIDTH, CARD_HEIGHT, CARD_COLUMNS, MAX_CARDS = 1, 3, 15, 5, 2, 8
CARD_NAME_X, CARD_NAME_Y, CARD_TYPE_ICON_X, CARD_CATEGORY_ICON_X, CARD_ICON_Y = 10, 5, 10, 46, 19
CARD_TEXT_RIGHT = CARD_WIDTH * 8 - 8
# Step two: the list of the move's Move variants
LIST_PANEL = (0, 3, 15)
LIST_KIND_X = 12
PRICE_PANEL = (0, 13, 15, 4)
PRICE_LABEL_X, PRICE_TEXT_Y, PRICE_ICON_X, PRICE_ICON_Y, PRICE_X = 12, 112, 47, 107, 72
DATA_PANEL = (15, 3, 17, 14)
DATA_LABEL_X, DATA_BEFORE_RIGHT, DATA_ARROW_X, DATA_VALUE_RIGHT, DATA_Y, DATA_PITCH = 128, 214, 218, 247, 28, 14
DESCRIPTION_PANEL = (0, 17, 32, 7)
DESCRIPTION_X, DESCRIPTION_Y, DESCRIPTION_PITCH, DESCRIPTION_WIDTH = 8, 141, 16, 240

# The spec's seven examples of Move variants, placeholders all: what each changes, and its description and price
VARIANTS = {
    "flamethrower": [
        {"kind": "Power", "power": 115, "accuracy": 85, "price": 3,
         "description": "The flames burn hotter, but a blast this\nfierce is harder to aim."},
        {"kind": "Effect", "power": 70, "chance": 50, "price": 3,
         "description": "Weaker flames that cling to the target,\nleaving a burn far more often."},
        {"kind": "Priority", "power": 60, "priority": 1, "price": 4,
         "description": "A quick burst of fire that strikes first,\nwith less power behind it."},
        {"kind": "User effect", "power": 110, "user": -10, "price": 4,
         "description": "Fiercer flames that scorch the user too,\ncosting it some of its HP."},
    ],
    "surf": [
        {"kind": "Power", "power": 115, "accuracy": 85, "price": 3,
         "description": "A towering wave that hits harder, but\nis harder to aim."},
        {"kind": "Priority", "power": 60, "priority": 1, "price": 4,
         "description": "A sudden wave that strikes first, with\nless power behind it."},
        {"kind": "User effect", "power": 80, "user": 10, "price": 4,
         "description": "A gentler wave that washes back over\nthe user and restores some of its HP."},
    ],
}
TARGETS = {"MOVE_TARGET_SELECTED": "One target", "MOVE_TARGET_ALL_ADJACENT": "All adjacent"}
CONDITIONS = {"CONDITION_BURN": "Burn"}

TEXT_COLORS = {"same": ("text", "text_shadow"), "better": ("green", "green_shadow"),
               "worse": ("red", "red_shadow"), "label": ("label", "text_shadow"),
               "header": ("white", "dark_shadow")}


def base_move(move):
    """A Base move, as the game's data has it."""
    return json.loads((ROOT / "res/moves" / move / "data.json").read_text())


def variant(move, kind):
    return next(v for v in VARIANTS[move] if v["kind"] == kind)


def card_tile(index):
    """The tile (x, y) of the corner of the card of the index-th move"""
    return CARD_X + index % CARD_COLUMNS * CARD_WIDTH, CARD_Y + index // CARD_COLUMNS * CARD_HEIGHT


def card_rectangle(index):
    """The pixels (x, y, width, height) of the card of the index-th move, its tiles"""
    x, y = card_tile(index)
    return x * 8, y * 8, CARD_WIDTH * 8, CARD_HEIGHT * 8


@dataclass
class Row:
    label: str
    before: str
    after: str | None = None
    verdict: str = "same"


def signed(number):
    return f"+{number}" if number > 0 else str(number)


def panel_rows(base, changes):
    """The panel's rows for a Base move, and with changes, a Move variant, against it: each row's label, the Base
    move's value, the Move variant's where it differs, and whether that is better or worse for the player."""
    inflicts = base["inflicts"]
    condition = CONDITIONS.get(inflicts["condition"]) if inflicts["condition"] != "CONDITION_NONE" else None
    numbers = [("Power", "power", str), ("Accuracy", "accuracy", str), ("PP", "pp", str),
               ("Priority", "priority", signed)]
    changes = changes or {}
    rows = []
    for label, key, text in numbers:
        row = Row(label, text(base[key]))
        if key in changes and changes[key] != base[key]:
            row.after = text(changes[key])
            row.verdict = "better" if changes[key] > base[key] else "worse"
        rows.append(row)
    rows.append(Row("Target", TARGETS[base["target"]]))
    effect = Row("Effect", f"{condition} {inflicts['chance']}%" if condition else "None")
    if condition and changes.get("chance", inflicts["chance"]) != inflicts["chance"]:
        effect.after = f"{changes['chance']}%"
        effect.verdict = "better" if changes["chance"] > inflicts["chance"] else "worse"
    rows.append(effect)
    if changes.get("user"):
        amount = changes["user"]
        rows.append(Row("", f"User {'heals' if amount > 0 else 'loses'} {abs(amount)}% HP",
                        verdict="better" if amount > 0 else "worse"))
    return rows


# The DS's colors

def shown(color):
    """A color as the DS shows it, from its 5 bits an axis."""
    return tuple(round(axis * 255 / 31) for axis in color5(color))


class Font:
    """The game's main font, ARCID_FONT's member 0, drawn as the game draws it: each glyph's cell at its left offset,
    then on by its advance, its letter pixels in one color and its shadow's in another."""

    def __init__(self):
        self.font = json.loads((FONT / "font.json").read_text())
        cells = read_glyph_png(FONT / "glyphs.png", self.font)
        self.glyphs = {glyph["char"]: (glyph, cell) for glyph, cell in zip(self.font["glyphs"], cells)}

    def width(self, text):
        return sum(self.glyphs[c][0]["advance"] for c in text)

    def draw(self, layer, x, y, text, letter, shadow):
        cell_width, cell_height = self.font["cellWidth"], self.font["cellHeight"]
        for c in text:
            glyph, cell = self.glyphs[c]
            for cy in range(cell_height):
                for cx in range(cell_width):
                    pixel = cell[cy * cell_width + cx]
                    px, py = x + glyph["left"] + cx, y + cy
                    if pixel in (1, 2) and 0 <= px < WIDTH and 0 <= py < HEIGHT:
                        layer[py * WIDTH + px] = letter if pixel == 1 else shadow
            x += glyph["advance"]


def icon_palette_banks():
    """sTypeIconPalettes and sIconPalettes of ui_app_menu_common.c: each type's and each category's palette."""
    source = ICON_PALETTES.read_text()

    def table(name):
        return [int(n) for n in re.search(name + r"\[\] = \{([^}]*)\}", source).group(1).replace(",", " ").split()]

    return table("sTypeIconPalettes"), table("sIconPalettes")


@dataclass
class Sprite:
    x: int
    y: int
    width: int
    pixels: bytes
    colors: list


def icon(path, colors, bank, x, y):
    width, _, pixels, _ = read_indexed_png(path)
    return Sprite(x, y, width, pixels, colors[bank * 16:bank * 16 + 16])


@dataclass
class State:
    """What the screen shows: the move under the cursor, the Move variant under it in step two, how far the background
    has drifted, a cross-fade from the move it came from, fade sixteenths of the way through, see-through panels, and
    the moves on offer, the prototype's two unless it names others."""
    move: str
    kind: str | None = None
    drift: int = 0
    fade_from: str | None = None
    fade: int = 0
    see_through: bool = False
    moves: tuple[str, ...] = tuple(VARIANTS)


def type_name(move):
    return base_move(move)["type"].removeprefix("TYPE_").lower()


class Screen:
    def __init__(self):
        self.directory = ROOT / art.ART
        self.font = Font()
        self.screen_colors = read_palette(art.art_file(self.directory, "screen.pal"))
        width, height, pixels, _ = read_indexed_png(art.art_file(self.directory, "panels.png"))
        self.panel_tiles = art.sheet_tiles(width, height, pixels)
        self.layout = json.loads((ROOT / art.LAYOUT).read_text())
        self.icon_colors = read_palette(ICONS / f"{TYPE_ICON_PALETTE_FILE:03}.pal")
        self.type_banks, self.category_banks = icon_palette_banks()

    def background(self, name, drift):
        """The type's background layer as the screen shows it, drifted as its type drifts."""
        _, _, layer = art.background_layer(self.directory, name)
        colors = read_palette(art.art_file(self.directory, f"{name}.pal"))
        dx, dy = (drift, 0) if art.DRIFT[name] == "horizontal" else (0, drift)
        return [colors[layer[((y + dy) % 256) * 256 + (x + dx) % 256]] for y in range(HEIGHT) for x in range(WIDTH)]

    def panels(self, state):
        """The panels' layer, each pixel its color or None where it is clear, and the rows of the step's list: the
        moves' cards in step one, each in its type's palette, and in step two the list of Move variants, the price,
        the data and the description, in the screen's palette."""
        names = self.layout["tiles"]
        entries = {}
        screen_colors = self.screen_colors
        if state.kind is None:
            rows = list(state.moves)
            for i, move in enumerate(rows):
                colors = read_palette(art.art_file(self.directory, f"{type_name(move)}.pal"))
                card = art.card_entries(names, *card_tile(i), CARD_WIDTH, CARD_HEIGHT, move == state.move)
                entries.update({tile: (entry, colors) for tile, entry in card.items()})
        else:
            rows = [v["kind"] for v in VARIANTS[state.move]]
            cursor = rows.index(state.kind)
            x, y, width = LIST_PANEL
            panels = art.panel_entries(names, x, y, width, 2 + 2 * len(rows))
            for i in range(len(rows)):
                panels.update(art.row_entries(names, x, y + 1 + 2 * i, width, i == cursor))
            for panel in (PRICE_PANEL, DATA_PANEL, DESCRIPTION_PANEL):
                panels.update(art.panel_entries(names, *panel))
            entries.update({tile: (entry, screen_colors) for tile, entry in panels.items()})
        button = self.layout["back_button"]
        for i, entry in enumerate(button["entries"]):
            tile = (BACK_TILE[0] + i % button["width"], BACK_TILE[1] + i // button["width"])
            entries[tile] = (tuple(entry), screen_colors)
        layer = [None] * (WIDTH * HEIGHT)
        for (tx, ty), ((index, hflip, vflip), colors) in entries.items():
            tile = art.flip(self.panel_tiles[index], hflip, vflip)
            for py in range(8):
                for px in range(8):
                    if tile[py * 8 + px]:
                        layer[(ty * 8 + py) * WIDTH + tx * 8 + px] = color5(colors[tile[py * 8 + px]])
        return layer, rows

    def text(self, layer, x, y, text, colors, right=False):
        letter, shadow = (art.SCREEN[name] for name in TEXT_COLORS[colors])
        if right:
            x -= self.font.width(text)
        self.font.draw(layer, x, y, text, letter, shadow)

    def move_icons(self, move, x, type_x, category_x, y):
        """A move's type icon and category icon, at type_x and category_x from x"""
        base = base_move(move)
        type_, category = value(base["type"], "type"), value(base["category"], "category")
        return [
            icon(ICONS / f"{TYPE_ICON_FILE + type_:03}.png", self.icon_colors, self.type_banks[type_], x + type_x, y),
            icon(ICONS / f"{CATEGORY_ICON_FILE + category:03}.png", self.icon_colors, self.category_banks[category],
                 x + category_x, y),
        ]

    def sprites(self, state, rows):
        """The icons: each card's in step one, and in step two the header's and the price's Heart Scale"""
        if state.kind is None:
            sprites = []
            for i, move in enumerate(rows):
                x, y, _, _ = card_rectangle(i)
                sprites += self.move_icons(move, x, CARD_TYPE_ICON_X, CARD_CATEGORY_ICON_X, y + CARD_ICON_Y)
            return sprites
        sprites = self.move_icons(state.move, 0, TYPE_ICON_X, CATEGORY_ICON_X, ICON_Y)
        sprites.append(icon(HEART_SCALE / "icon.png", read_palette(HEART_SCALE / "icon.pal"), 0, PRICE_ICON_X,
                            PRICE_ICON_Y))
        return sprites

    def text_layer(self, state, rows):
        layer = bytearray(WIDTH * HEIGHT)
        if state.kind is None:
            self.text(layer, NAME_X, NAME_Y, TITLE, "header")
            for i, move in enumerate(rows):
                x, y, _, _ = card_rectangle(i)
                self.text(layer, x + CARD_NAME_X, y + CARD_NAME_Y, base_move(move)["name"], "same")
            return layer
        base = base_move(state.move)
        self.text(layer, NAME_X, NAME_Y, base["name"], "header")
        for i, row in enumerate(rows):
            self.text(layer, LIST_KIND_X, (LIST_PANEL[1] + 1 + 2 * i) * 8, row, "same")
        changes = variant(state.move, state.kind)
        for i, row in enumerate(panel_rows(base, changes)):
            y = DATA_Y + DATA_PITCH * i
            if not row.label:
                self.text(layer, DATA_LABEL_X, y, row.before, row.verdict)
                continue
            self.text(layer, DATA_LABEL_X, y, row.label, "label")
            if row.after is None:
                self.text(layer, DATA_VALUE_RIGHT, y, row.before, "same", right=True)
            else:
                self.text(layer, DATA_BEFORE_RIGHT, y, row.before, "same", right=True)
                self.text(layer, DATA_ARROW_X, y, "→", "same")
                self.text(layer, DATA_VALUE_RIGHT, y, row.after, row.verdict, right=True)
        for i, line in enumerate(changes["description"].split("\n")):
            self.text(layer, DESCRIPTION_X, DESCRIPTION_Y + DESCRIPTION_PITCH * i, line, "same")
        self.text(layer, PRICE_LABEL_X, PRICE_TEXT_Y, "Price", "label")
        self.text(layer, PRICE_X, PRICE_TEXT_Y, f"×{changes['price']}", "same")
        return layer

    def render(self, state):
        background = [color5(c) for c in self.background(type_name(state.move), state.drift)]
        if state.fade_from:
            old = [color5(c) for c in self.background(type_name(state.fade_from), state.drift)]
            background = [blend(new, was, state.fade, 16 - state.fade) for new, was in zip(background, old)]
        panels, rows = self.panels(state)
        sprites = self.sprites(state, rows)
        text = self.text_layer(state, rows)
        colors = [color5(c) for c in self.screen_colors]
        out = bytearray()
        for i in range(WIDTH * HEIGHT):
            x, y = i % WIDTH, i // WIDTH
            pixel = background[i]
            if panels[i]:
                pixel = blend(panels[i], pixel, 11, 5) if state.see_through else panels[i]
            for sprite in sprites:
                sx, sy = x - sprite.x, y - sprite.y
                if 0 <= sx < sprite.width and 0 <= sy < len(sprite.pixels) // sprite.width:
                    index = sprite.pixels[sy * sprite.width + sx]
                    if index:
                        pixel = color5(sprite.colors[index])
            if text[i]:
                pixel = colors[text[i]]
            out += bytes(round(axis * 255 / 31) for axis in pixel) + b"\xff"
        return WIDTH, HEIGHT, bytes(out)


def blend(a, b, eva, evb):
    """The DS's alpha blend of a first target over a second, each weight out of 16."""
    return tuple(min(31, (p * eva + q * evb) >> 4) for p, q in zip(a, b))


_screen = None


def render(state):
    global _screen
    _screen = _screen or Screen()
    return _screen.render(state)


def scaled(width, height, pixels, factor):
    rows = []
    for y in range(height):
        row = b"".join(pixels[(y * width + x) * 4:(y * width + x) * 4 + 4] * factor for x in range(width))
        rows.extend([row] * factor)
    return width * factor, height * factor, b"".join(rows)


def write_mockup(directory, name, state):
    width, height, pixels = render(state)
    directory.mkdir(parents=True, exist_ok=True)
    (directory / f"{name}.png").write_bytes(write_rgba_png(width, height, pixels))
    (directory / f"{name}_3x.png").write_bytes(write_rgba_png(*scaled(width, height, pixels, 3)))


MOCKUPS = {
    "1_moves_flamethrower": State("flamethrower"),
    "2_moves_surf": State("surf"),
    "3_flamethrower_power": State("flamethrower", "Power"),
    "4_surf_user_effect": State("surf", "User effect"),
    "5_flamethrower_effect": State("flamethrower", "Effect"),
    "6_flamethrower_priority": State("flamethrower", "Priority"),
    "7_flamethrower_user_effect": State("flamethrower", "User effect"),
    "8_surf_power": State("surf", "Power"),
    "9_surf_priority": State("surf", "Priority"),
    "10_moves_fading_to_surf": State("surf", fade_from="flamethrower", fade=8),
    "11_moves_flamethrower_drifted": State("flamethrower", drift=40),
    "12_moves_surf_drifted": State("surf", drift=40),
    "alt_see_through_panels": State("flamethrower", "Power", see_through=True),
    # Room for more moves: eight cards, the most the screen holds, of moves of the two types drawn
    "alt_eight_moves": State("heat_wave", moves=("flamethrower", "surf", "fire_blast", "hydro_pump", "heat_wave",
                                                 "scald", "overheat", "waterfall")),
}


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    for name, state in MOCKUPS.items():
        write_mockup(Path(sys.argv[1]), name, state)
        print(name)


if __name__ == "__main__":
    main()
