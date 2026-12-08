"""move_maestro_art.py, the Move Maestro's screen's art: tiles of 8 by 8, palettes of 16 colors, screens the DS reads,
and backgrounds that repeat without a seam in the direction they drift.

    .venv/bin/python -m unittest tools.gauntlet.test_move_maestro_art
"""
import tempfile
import unittest
from pathlib import Path

from tools.data.graphics_archive import member_names
from tools.data.nitro_2d import read_indexed_png, read_palette
from tools.gauntlet import move_maestro_art as art

ROOT = Path(__file__).resolve().parents[2]


def mirrored(tile):
    return bytes(tile[y * 8 + 7 - x] for y in range(8) for x in range(8))


class TilesTest(unittest.TestCase):
    def test_a_tile_and_its_mirror_are_one_tile_flipped(self):
        left = bytes(range(64))
        image = bytearray(16 * 8)
        for y in range(8):
            image[y * 16:y * 16 + 8] = left[y * 8:y * 8 + 8]
            image[y * 16 + 8:y * 16 + 16] = mirrored(left)[y * 8:y * 8 + 8]
        tiles, entries = art.unique_tiles(16, 8, bytes(image))
        self.assertEqual(tiles, [left])
        self.assertEqual(entries, [(0, False, False), (0, True, False)])

    def test_a_tile_upside_down_is_one_tile_flipped_vertically(self):
        top = bytes(range(64))
        flipped = b"".join(top[y * 8:y * 8 + 8] for y in reversed(range(8)))
        tiles, entries = art.unique_tiles(8, 16, top + flipped)
        self.assertEqual(len(tiles), 1)
        self.assertEqual(entries[1], (0, False, True))

    def test_the_sheet_and_the_screen_draw_the_image_again(self):
        image = bytes((x * 3 + y * 5 + (x * y) % 7) % 16 for y in range(24) for x in range(32))
        tiles, entries = art.unique_tiles(32, 24, image)
        self.assertEqual(art.draw_screen(tiles, entries, 32, 24), image)

    def test_an_image_not_cut_into_whole_tiles_is_refused(self):
        with self.assertRaises(ValueError):
            art.unique_tiles(12, 8, bytes(96))

    def test_a_screen_file_holds_each_entry_with_its_flips_and_palette(self):
        data = art.screen_resource([(5, True, False), (1, False, True)], 2, 2, 1)
        self.assertEqual(data[:4], b"RCSN")
        self.assertEqual(data[0x10:0x14], b"NRCS")
        self.assertEqual(int.from_bytes(data[0x18:0x1A], "little"), 16)
        self.assertEqual(int.from_bytes(data[0x24:0x26], "little"), 5 | 1 << 10 | 2 << 12)
        self.assertEqual(int.from_bytes(data[0x26:0x28], "little"), 1 | 1 << 11 | 2 << 12)
        self.assertEqual(art.read_screen(data), ([(5, True, False), (1, False, True)], 2))


class SeamTest(unittest.TestCase):
    def test_a_gradient_has_a_seam_where_it_wraps(self):
        image = bytes(y // 4 for y in range(64) for _ in range(64))
        self.assertFalse(art.wraps_without_seam(64, 64, image, "vertical"))

    def test_stripes_that_repeat_have_no_seam(self):
        image = bytes((y // 4) % 4 for y in range(64) for _ in range(64))
        self.assertTrue(art.wraps_without_seam(64, 64, image, "vertical"))


class CommittedArtTest(unittest.TestCase):
    """The art in res/graphics/field_menu, as the build packs it."""

    directory = ROOT / art.ART

    def test_every_image_is_whole_tiles_of_16_colors(self):
        for path in sorted(self.directory.glob(art.PREFIX + "*.png")):
            with self.subTest(path.name):
                width, height, pixels, _ = read_indexed_png(path)
                self.assertEqual((width % 8, height % 8), (0, 0))
                self.assertLess(max(pixels), 16)

    def test_every_palette_has_16_colors(self):
        for path in sorted(self.directory.glob(art.PREFIX + "*.pal")):
            with self.subTest(path.name):
                self.assertEqual(len(read_palette(path)), 16)

    def test_each_background_repeats_without_a_seam_where_it_drifts(self):
        for name, axis in art.DRIFT.items():
            with self.subTest(name):
                width, height, layer = art.background_layer(self.directory, name)
                self.assertEqual((width, height), (256, 256))
                self.assertTrue(art.wraps_without_seam(width, height, layer, axis))

    def test_each_background_fills_its_layer(self):
        for name in art.DRIFT:
            with self.subTest(name):
                _, _, layer = art.background_layer(self.directory, name)
                self.assertNotIn(0, layer)

    def test_the_red_and_the_green_differ_in_brightness_and_read_on_the_panel(self):
        colors = read_palette(art.art_file(self.directory, "screen.pal"))
        red, green, panel = (colors[art.SCREEN[name]] for name in ("red", "green", "panel"))
        self.assertGreater(abs(art.luminance(green) - art.luminance(red)), 0.1)
        self.assertGreaterEqual(art.contrast(red, panel), 3)
        self.assertGreaterEqual(art.contrast(green, panel), 3)

    def test_the_committed_art_is_what_the_generator_writes(self):
        with tempfile.TemporaryDirectory() as directory:
            layout = Path(directory) / "layout" / art.LAYOUT.name
            art.write_art(Path(directory), layout)
            written = sorted(path.name for path in Path(directory).glob(art.PREFIX + "*"))
            self.assertEqual(written, sorted(path.name for path in self.directory.glob(art.PREFIX + "*")))
            for name in written:
                with self.subTest(name):
                    self.assertEqual((Path(directory) / name).read_bytes(), (self.directory / name).read_bytes())
            self.assertEqual(layout.read_bytes(), (ROOT / art.LAYOUT).read_bytes())

    def test_every_member_is_named_in_the_archive_s_constants(self):
        names = {name for name in member_names(self.directory).values() if name.startswith(art.PREFIX)}
        self.assertEqual(names, {path.name for path in self.directory.glob(art.PREFIX + "*")})
        self.assertTrue(names)


if __name__ == "__main__":
    unittest.main()
