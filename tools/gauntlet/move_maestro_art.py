"""The art of the Move Maestro's screen, the bottom screen of his menu: its backgrounds, one per type, and its panels,
rows, cursor and Back button, as the build will pack them into a graphics archive.

    .venv/bin/python tools/gauntlet/move_maestro_art.py        # writes the art again

The art is drawn here, from shapes, so that a change of the look is a change of a number; the files it writes are what
the build packs and what move_maestro_mockup.py draws the mock-ups from. They are members of the field menu's graphics
archive, ARCID_FIELD_MENU (res/graphics/field_menu/), after the game's own, named gauntlet_move_maestro_* by
generated/narc_field_menu.txt, whose constants the screen's C loads them by. Each is in the form a new member of a
graphics archive takes (docs/data.md): an indexed PNG of 8 by 8 tiles, 4bpp, which becomes a character resource, a
JASC palette of 16 colors, which becomes a palette resource, and a screen (NSCR), which goes in as it is. The panels'
layout, which is no member, is res/gauntlet/move_maestro/panels.json.

- screen.pal, the screen's own palette: the panels, the cursor, and the text's colors, the red and the green among
  them (SCREEN names each index). The panels' layer and the text's layer both use it.
- panels.png, the tiles of the panels, the list rows, the cursor, the moves' cards and the Back button, tile 0 empty,
  and panels.json, which tile is which and where the Back button's plate is. The menu's code places them;
  panel_entries and the others below say how. The cards' tiles index a type's palette (CARD), the others the screen's.
- fire.png and fire.nscr, water.png and water.nscr: a type's background, its tiles and a whole 32 by 32 screen of them
  that repeats a 64 by 64 motif, so that the layer wraps without a seam as it scrolls; and fire.pal, water.pal, its
  colors, then its cards' (CARD_COLORS and CURSOR_COLORS). A background's indices go from dark (1) to light (4), and
  it uses no 0, so its layer is opaque. Its screen names palette 1; the layer that shows it may use another bank and
  load the type's palette there, as each card does.

Only the standard library.
"""
import json
import math
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from tools.data.nitro_2d import read_indexed_png, write_indexed_png, write_palette  # noqa: E402

# Where the archive's members go, each named PREFIX and the name this script gives it, and where the layout goes
ART = Path("res/graphics/field_menu")
PREFIX = "gauntlet_move_maestro_"
LAYOUT = Path("res/gauntlet/move_maestro/panels.json")
SHEET_COLUMNS = 16
SCREEN_SIZE = 256
BACKGROUND_BANK = 1

# The screen's palette, by what each color is for
SCREEN_COLORS = {
    "clear": (0, 0, 0),
    "border": (49, 49, 57),
    "inner": (255, 255, 255),
    "panel": (247, 247, 239),
    "row": (222, 222, 214),
    "cursor_border": (230, 123, 24),
    "cursor": (255, 230, 165),
    "text": (74, 74, 74),
    "text_shadow": (189, 189, 181),
    "red": (189, 24, 24),
    "red_shadow": (247, 173, 165),
    "green": (25, 156, 41),
    "green_shadow": (181, 230, 173),
    "white": (255, 255, 255),
    "dark_shadow": (33, 33, 41),
    "label": (82, 99, 140),
}
SCREEN = {name: index for index, name in enumerate(SCREEN_COLORS)}

# A type's background: its colors from dark to light, and the direction it drifts
BACKGROUND_COLORS = {
    "fire": [(115, 24, 16), (181, 41, 16), (230, 90, 24), (247, 156, 41)],
    "water": [(16, 41, 107), (24, 82, 165), (41, 132, 214), (148, 206, 247)],
}
DRIFT = {"fire": "vertical", "water": "horizontal"}
MOTIF = 64

# A move's card in step one, a plate of its type's colors like the game's own move buttons, and the cursor's border on
# the highlighted one. They are the type's palette's colors after its background's (CARD names each index), so that
# each card is drawn in the palette of its move's type whatever the highlighted move's background is
CARD_COLORS = {
    "fire": {"card_border": (140, 33, 16), "card_light": (255, 239, 222), "card_fill": (255, 206, 165),
             "card_shade": (239, 165, 115)},
    "water": {"card_border": (24, 57, 132), "card_light": (231, 243, 255), "card_fill": (181, 214, 247),
              "card_shade": (123, 173, 230)},
}
CURSOR_COLORS = {"card_cursor": (247, 140, 24), "card_cursor_light": (255, 239, 132)}
CARD = {name: index for index, name in enumerate([*CARD_COLORS["fire"], *CURSOR_COLORS], start=5)}


# Tiles and screens

def unique_tiles(width, height, pixels):
    """Returns an image's tiles, each kept once even where the DS's flips would draw it, and an entry per tile of the
    image, left to right in rows: the unique tile's index and whether it is flipped across and up and down."""
    if width % 8 or height % 8 or len(pixels) != width * height:
        raise ValueError("an image of tiles is whole 8 by 8 tiles")
    tiles, found, entries = [], {}, []
    for ty in range(0, height, 8):
        for tx in range(0, width, 8):
            tile = b"".join(pixels[(ty + y) * width + tx:(ty + y) * width + tx + 8] for y in range(8))
            if tile not in found:
                found[tile] = (len(tiles), False, False)
                for hflip, vflip in ((True, False), (False, True), (True, True)):
                    found.setdefault(flip(tile, hflip, vflip), (len(tiles), hflip, vflip))
                tiles.append(tile)
            entries.append(found[tile])
    return tiles, entries


def flip(tile, hflip, vflip):
    rows = [tile[y * 8:y * 8 + 8] for y in range(8)]
    if vflip:
        rows.reverse()
    return b"".join(row[::-1] if hflip else row for row in rows)


def draw_screen(tiles, entries, width, height):
    """Returns the image that a screen of entries draws from tiles, width by height pixels."""
    pixels = bytearray(width * height)
    columns = width // 8
    for i, (index, hflip, vflip) in enumerate(entries):
        tile = flip(tiles[index], hflip, vflip)
        tx, ty = i % columns * 8, i // columns * 8
        for y in range(8):
            pixels[(ty + y) * width + tx:(ty + y) * width + tx + 8] = tile[y * 8:y * 8 + 8]
    return bytes(pixels)


def screen_resource(entries, bank, width_tiles, height_tiles):
    """Returns a Nitro screen (NSCR) of 4bpp text-mode entries in the palette bank."""
    if len(entries) != width_tiles * height_tiles:
        raise ValueError("a screen has an entry per tile")
    data = b"".join(struct.pack("<H", index | hflip << 10 | vflip << 11 | bank << 12)
                    for index, hflip, vflip in entries)
    section = struct.pack("<4sIHHHHI", b"NRCS", 0x14 + len(data), width_tiles * 8, height_tiles * 8, 0, 0,
                          len(data)) + data
    return struct.pack("<4sHHIHH", b"RCSN", 0xFEFF, 0x0100, 0x10 + len(section), 0x10, 1) + section


def read_screen(data):
    """Returns a screen's entries, as unique_tiles gives them, and their palette bank."""
    size = struct.unpack_from("<I", data, 0x20)[0]
    values = struct.unpack_from(f"<{size // 2}H", data, 0x24)
    return [(value & 0x3FF, bool(value & 0x400), bool(value & 0x800)) for value in values], values[0] >> 12


def tile_sheet(tiles):
    """Returns the tiles as one image, SHEET_COLUMNS tiles wide, the last row filled with empty tiles."""
    rows = -(-len(tiles) // SHEET_COLUMNS)
    tiles = tiles + [bytes(64)] * (rows * SHEET_COLUMNS - len(tiles))
    return draw_screen(tiles, [(i, False, False) for i in range(len(tiles))], SHEET_COLUMNS * 8, rows * 8)


def sheet_tiles(width, height, pixels):
    """Returns a tile sheet's tiles in order."""
    return [b"".join(pixels[(ty + y) * width + tx:(ty + y) * width + tx + 8] for y in range(8))
            for ty in range(0, height, 8) for tx in range(0, width, 8)]


def art_file(directory, name):
    """The path of one of the art's files in the archive's directory, by the name this script gives it."""
    return directory / (PREFIX + name)


def background_layer(directory, name):
    """Returns the 256 by 256 layer that a type's background fills, from its files."""
    width, height, pixels, _ = read_indexed_png(art_file(directory, f"{name}.png"))
    entries, _ = read_screen(art_file(directory, f"{name}.nscr").read_bytes())
    return SCREEN_SIZE, SCREEN_SIZE, draw_screen(sheet_tiles(width, height, pixels), entries, SCREEN_SIZE, SCREEN_SIZE)


def wraps_without_seam(width, height, pixels, axis):
    """Whether an image whose indices go from dark to light wraps on itself, across for "horizontal" and up and down
    for "vertical", with no greater a change where it wraps than between any two neighbouring lines inside it."""
    if axis == "vertical":
        lines = [pixels[y * width:(y + 1) * width] for y in range(height)]
    else:
        lines = [pixels[x::width] for x in range(width)]

    def change(a, b):
        return sum(abs(p - q) for p, q in zip(a, b))

    inside = max(change(lines[i], lines[i + 1]) for i in range(len(lines) - 1))
    return change(lines[-1], lines[0]) <= inside


# Colors

def luminance(color):
    """A color's relative luminance, 0 for black to 1 for white, as WCAG has it."""
    def linear(axis):
        axis /= 255
        return axis / 12.92 if axis <= 0.03928 else ((axis + 0.055) / 1.055) ** 2.4

    r, g, b = map(linear, color)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    """The WCAG contrast ratio of two colors, 1 to 21."""
    light, dark = sorted((luminance(a), luminance(b)), reverse=True)
    return (light + 0.05) / (dark + 0.05)


def palette16(colors):
    return list(colors) + [(0, 0, 0)] * (16 - len(colors))


# The backgrounds

def periodic_canvas(draw):
    """Draws a motif three times across and down with draw(canvas, size), and returns its middle MOTIF by MOTIF
    square, which repeats without a seam since every shape is drawn wherever it repeats."""
    size = MOTIF * 3
    canvas = bytearray([1]) * (size * size)
    draw(canvas, size)
    return b"".join(bytes(canvas[(MOTIF + y) * size + MOTIF:(MOTIF + y) * size + MOTIF * 2]) for y in range(MOTIF))


# Each tongue of a row of flames, two to a motif's width and two rows to its height: its height, half its width and
# how far its tip leans
FLAME_TONGUES = [(46, 12, 4), (38, 10, -3), (42, 11, -4), (36, 10, 3)]
FLAME_LAYERS = [(1.0, 1.0, 2), (0.66, 0.62, 3), (0.36, 0.34, 4)]


def draw_flames(canvas, size):
    tongues = []
    for row in range(-1, size // 32 + 2):
        for k in range(-1, size // 32 + 1):
            height, half, lean = FLAME_TONGUES[row % 2 * 2 + k % 2]
            tongues.append((row * 32 + 32, k * 32 + row % 2 * 16 + 16, height, half, lean))
    # Lower tongues are drawn later, in front, so each tip passes in front of the flames above it
    for base, centre, height, half, lean in sorted(tongues):
        for scale_h, scale_w, shade in FLAME_LAYERS:
            h, w = height * scale_h, half * scale_w
            for y in range(max(0, int(base - h)), min(size, base + 1)):
                t = (base - y) / h
                if not 0 <= t <= 1:
                    continue
                reach = w * math.sin(math.pi * math.sqrt(t))
                middle = centre + lean * t * t * scale_h
                for x in range(int(middle - reach - 1), int(middle + reach + 2)):
                    if 0 <= x < size and abs(x + 0.5 - middle) <= reach:
                        canvas[y * size + x] = shade


def fire_motif():
    return periodic_canvas(draw_flames)


# The wave crests: bands of water every WAVE_BAND pixels, each half a motif along from the one above, each a surface
# that rises slowly and breaks steeply to the right, shaded from its crest down by depth
WAVE_BAND = 16
WAVE_HEIGHT = 7
WAVE_SHADES = [(2, 4), (5, 3), (10, 2)]


def wave_surface(x, base, offset):
    u = ((x - offset) % MOTIF) / MOTIF
    rise = (u / 0.72) ** 1.6 if u < 0.72 else ((1 - u) / 0.28) ** 0.8
    return base - WAVE_HEIGHT * rise


def draw_waves(canvas, size):
    bands = [(row * WAVE_BAND, row % 2 * (MOTIF // 2)) for row in range(-1, size // WAVE_BAND + 2)]
    for x in range(size):
        for y in range(size):
            surfaces = [y - wave_surface(x, base, offset) for base, offset in bands]
            depth = min(d for d in surfaces if d >= 0)
            canvas[y * size + x] = next((shade for limit, shade in WAVE_SHADES if depth < limit), 1)


def water_motif():
    return periodic_canvas(draw_waves)


MOTIFS = {"fire": fire_motif, "water": water_motif}


def background(name):
    """A type's background: its unique tiles and the screen that repeats its motif over the whole layer."""
    tiles, entries = unique_tiles(MOTIF, MOTIF, MOTIFS[name]())
    per_row = MOTIF // 8
    screen = [entries[(ty % per_row) * per_row + tx % per_row]
              for ty in range(SCREEN_SIZE // 8) for tx in range(SCREEN_SIZE // 8)]
    return tiles, screen


# The panels

def pattern(rows):
    """A tile from eight lines of eight characters, each a hexadecimal index of the screen's palette or . for clear."""
    return bytes(0 if c == "." else int(c, 16) for row in rows for c in row)


# A panel is a frame of tiles, 2 pixels inside its tiles, a dark line, a white one and the panel's color inside; a list
# row is a pill of the row color inside a panel, 16 pixels high and as wide as the panel, and the cursor the same pill
# in the cursor's colors. Their right halves and lower halves are these, flipped.
PANEL_TILES = {
    "blank": pattern(["........"] * 8),
    "frame_corner": pattern(["........", "........", "....1111", "...12222", "..122333", "..123333", "..123333",
                             "..123333"]),
    "frame_top": pattern(["........", "........", "11111111", "22222222"] + ["33333333"] * 4),
    "frame_side": pattern(["..123333"] * 8),
    "fill": pattern(["33333333"] * 8),
    "row_end": pattern(["..123333", "..123444", "..123433", "..124333"] + ["..124333"] * 4),
    "row_middle": pattern(["33333333", "44444444"] + ["33333333"] * 6),
    "cursor_end": pattern(["..123333", "..123555", "..123566", "..125666"] + ["..125666"] * 4),
    "cursor_middle": pattern(["33333333", "55555555"] + ["66666666"] * 6),
}


# A move's card is a plate 2 pixels inside its tiles: a dark border, light at the top, its fill, and shaded at the
# bottom over a border twice as thick, so that it stands out like the game's own move buttons. Its right half is its
# left one flipped. The cursor's card has the cursor's border all round, a ring of its light color inside it
CARD_ROWS = {
    "corner": ["........", "........", "....5555", "...56666", "..566666", "..566666", "..566666", "..566666"],
    "top": ["........", "........", "55555555"] + ["66666666"] * 5,
    "side": ["..567777"] * 8,
    "bottom_corner": ["..567777", "..568888", "..568888", "..568888", "...55555", "....5555", "........",
                      "........"],
    "bottom": ["77777777", "88888888", "88888888", "88888888", "55555555", "55555555", "........", "........"],
}
CURSOR_ROWS = {
    "corner": ["........", "........", "....9999", "...9aaaa", "..9aaaaa", "..9aa666", "..9aa666", "..9aa666"],
    "top": ["........", "........", "99999999", "aaaaaaaa", "aaaaaaaa"] + ["66666666"] * 3,
    "side": ["..9aa777"] * 8,
    "bottom_corner": ["..9aa777", "..9aa888", "..9aaaaa", "..9aaaaa", "...99999", "....9999", "........",
                      "........"],
    "bottom": ["77777777", "88888888", "aaaaaaaa", "aaaaaaaa", "99999999", "99999999", "........", "........"],
}
CARD_TILES = {f"card_{name}": pattern(rows) for name, rows in CARD_ROWS.items()}
CARD_TILES["card_fill"] = pattern(["77777777"] * 8)
CARD_TILES.update({f"card_cursor_{name}": pattern(rows) for name, rows in CURSOR_ROWS.items()})
PANEL_TILES.update(CARD_TILES)
# The panels' tiles before the Back button's, which must fit before the backgrounds' (the screen's
# MOVE_MAESTRO_BACKGROUND_TILES)
PANEL_TILE_LIMIT = 32

# The header, the band of the screen's top three tiles that holds the title or the move's name, its icons and the Back
# button
HEADER_HEIGHT = 24

# The Back button: its tiles, BUTTON_WIDTH by BUTTON_HEIGHT pixels, and inside them its plate (x, y, width, height),
# as high as a type icon and level with the header's icons, which is what draws and what touch takes
BUTTON_WIDTH, BUTTON_HEIGHT = 32, HEADER_HEIGHT
BUTTON_PLATE = (2, 4, 28, 16)
# The arrow that turns back: the hook's centre and radius, its top and bottom lines' left ends and its head's tip
ARROW_CENTRE, ARROW_RADIUS, ARROW_TOP_LEFT, ARROW_BOTTOM_LEFT, ARROW_TIP = (18, 12), 3, 11, 13, 9


def back_button():
    """The Back button, BUTTON_WIDTH by BUTTON_HEIGHT pixels: a small raised plate of the label's color, BUTTON_PLATE,
    with a white arrow that turns back to the left."""
    border, fill, light, white, shade = SCREEN["border"], SCREEN["label"], SCREEN["inner"], SCREEN["white"], \
        SCREEN["dark_shadow"]
    w, h = BUTTON_WIDTH, BUTTON_HEIGHT
    pixels = bytearray(w * h)
    px, py, pw, ph = BUTTON_PLATE
    left, top, right, bottom = px, py, px + pw - 1, py + ph - 1
    for y in range(top, bottom + 1):
        for x in range(left, right + 1):
            corner = min(x - left, right - x) + min(y - top, bottom - y)
            if corner < 1:
                continue
            edge = x in (left, right) or y in (top, bottom) or corner == 1
            pixels[y * w + x] = border if edge else fill
    for x in range(left + 2, right - 1):
        pixels[(top + 1) * w + x] = light
    # The arrow: a hook from the bottom going right, up and over to the left, and its head pointing left
    arrow = set()
    cx, cy = ARROW_CENTRE
    radius = ARROW_RADIUS
    for y in range(h):
        for x in range(w):
            distance = math.hypot(x + 0.5 - cx, y + 0.5 - cy)
            if radius - 0.5 <= distance <= radius + 1 and x + 0.5 >= cx:
                arrow.add((x, y))
    for x in range(ARROW_TOP_LEFT, cx):
        arrow.add((x, cy - radius - 1))
        arrow.add((x, cy - radius))
    for x in range(ARROW_BOTTOM_LEFT, cx):
        arrow.add((x, cy + radius))
    for i in range(3):
        for y in range(cy - radius - 1 - i, cy - radius + 1 + i):
            arrow.add((ARROW_TIP + i, y))
    for x, y in arrow:
        if (x + 1, y + 1) not in arrow:
            pixels[(y + 1) * w + x + 1] = shade
    for x, y in arrow:
        pixels[y * w + x] = white
    return bytes(pixels)


def panel_sheet():
    """The panels' tiles, tile 0 empty, and what each is: the named tiles' indices and the Back button's entries."""
    tiles = list(PANEL_TILES.values())
    names = {name: i for i, name in enumerate(PANEL_TILES)}
    button_tiles, button_entries = unique_tiles(BUTTON_WIDTH, BUTTON_HEIGHT, back_button())
    known = {tile: i for i, tile in enumerate(tiles)}
    remap = []
    for tile in button_tiles:
        if tile not in known:
            known[tile] = len(tiles)
            tiles.append(tile)
        remap.append(known[tile])
    button = [[remap[index], hflip, vflip] for index, hflip, vflip in button_entries]
    return tiles, {"tiles": names, "back_button": {"width": BUTTON_WIDTH // 8, "height": BUTTON_HEIGHT // 8,
                                                   "plate": list(BUTTON_PLATE), "entries": button}}


# Where the menu's code puts the panels' tiles, as screen entries (index, hflip, vflip) by tile position

def panel_entries(names, x, y, width, height):
    """A frame of width by height tiles at tile (x, y), filled with the panel's color."""
    corner, top, side, fill = (names[n] for n in ("frame_corner", "frame_top", "frame_side", "fill"))
    entries = {}
    for ty in range(height):
        for tx in range(width):
            hflip, vflip = tx == width - 1, ty == height - 1
            edge_x, edge_y = tx in (0, width - 1), ty in (0, height - 1)
            index = corner if edge_x and edge_y else top if edge_y else side if edge_x else fill
            entries[(x + tx, y + ty)] = (index, hflip and edge_x, vflip and edge_y)
    return entries


def card_entries(names, x, y, width, height, cursor):
    """A move's card of width by height tiles at tile (x, y), the cursor's if cursor; its entries are drawn in the
    palette of the move's type."""
    prefix = "card_cursor_" if cursor else "card_"
    corner, top, side, bottom_corner, bottom = (names[prefix + n] for n in ("corner", "top", "side", "bottom_corner",
                                                                            "bottom"))
    fill = names["card_fill"]
    entries = {}
    for ty in range(height):
        for tx in range(width):
            edge_x = tx in (0, width - 1)
            if ty == 0:
                index = corner if edge_x else top
            elif ty == height - 1:
                index = bottom_corner if edge_x else bottom
            else:
                index = side if edge_x else fill
            entries[(x + tx, y + ty)] = (index, edge_x and tx == width - 1, False)
    return entries


def row_entries(names, x, y, width, cursor):
    """A list row of a panel at tile x, two tiles high from tile y, as wide as the panel, the cursor's if cursor."""
    end, middle = (names[n] for n in (("cursor_end", "cursor_middle") if cursor else ("row_end", "row_middle")))
    entries = {}
    for ty in range(2):
        for tx in range(width):
            edge = tx in (0, width - 1)
            entries[(x + tx, y + ty)] = (end if edge else middle, edge and tx == width - 1, ty == 1)
    return entries


# Writing the files

def write_art(directory, layout_path):
    """Writes the archive's members into directory and the panels' layout to layout_path."""
    directory.mkdir(parents=True, exist_ok=True)
    layout_path.parent.mkdir(parents=True, exist_ok=True)
    screen_colors = list(SCREEN_COLORS.values())
    art_file(directory, "screen.pal").write_text(write_palette(screen_colors))
    tiles, layout = panel_sheet()
    sheet = tile_sheet(tiles)
    art_file(directory, "panels.png").write_bytes(write_indexed_png(SHEET_COLUMNS * 8,
                                                                    len(sheet) // (SHEET_COLUMNS * 8), sheet,
                                                                    screen_colors))
    layout_path.write_text(json.dumps(layout, indent=4) + "\n")
    for name, colors in BACKGROUND_COLORS.items():
        colors = palette16([(0, 0, 0)] + colors + list(CARD_COLORS[name].values()) + list(CURSOR_COLORS.values()))
        tiles, screen = background(name)
        sheet = tile_sheet(tiles)
        art_file(directory, f"{name}.pal").write_text(write_palette(colors))
        art_file(directory, f"{name}.png").write_bytes(write_indexed_png(SHEET_COLUMNS * 8,
                                                                         len(sheet) // (SHEET_COLUMNS * 8), sheet,
                                                                         colors))
        art_file(directory, f"{name}.nscr").write_bytes(screen_resource(screen, BACKGROUND_BANK, 32, 32))


def main():
    write_art(ROOT / ART, ROOT / LAYOUT)
    for name in BACKGROUND_COLORS:
        tiles, _ = background(name)
        print(f"{name}: {len(tiles)} unique tiles")
    tiles, _ = panel_sheet()
    print(f"panels: {len(tiles)} tiles, the empty one included")


if __name__ == "__main__":
    main()
