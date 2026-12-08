"""move_maestro_mockup.py, the mock-ups of the Move Maestro's screen: what the panel says of a Base move and a Move
variant, that the text fits its windows, and the screens it draws from the art, the game's font and its icons.

    .venv/bin/python -m unittest tools.gauntlet.test_move_maestro_mockup
"""
import tempfile
import unittest
from pathlib import Path

from tools.data.nitro_2d import read_rgba_png
from tools.gauntlet import move_maestro_art as art
from tools.gauntlet import move_maestro_mockup as mockup


def verdicts(rows):
    return {row.label: row.verdict for row in rows}


class PanelTest(unittest.TestCase):
    def test_flamethrower_as_a_base_move_is_the_games_data(self):
        rows = mockup.panel_rows(mockup.base_move("flamethrower"), None)
        self.assertEqual([(row.label, row.before) for row in rows],
                         [("Power", "95"), ("Accuracy", "100"), ("PP", "15"), ("Priority", "0"),
                          ("Target", "One target"), ("Effect", "Burn 10%")])
        self.assertEqual(set(verdicts(rows).values()), {"same"})

    def test_surf_hits_all_adjacent_and_has_no_effect(self):
        rows = {row.label: row.before for row in mockup.panel_rows(mockup.base_move("surf"), None)}
        self.assertEqual((rows["Target"], rows["Effect"]), ("All adjacent", "None"))

    def test_flamethrowers_power_variant_gains_power_and_loses_accuracy(self):
        base = mockup.base_move("flamethrower")
        rows = mockup.panel_rows(base, mockup.variant("flamethrower", "Power"))
        self.assertEqual(verdicts(rows), {"Power": "better", "Accuracy": "worse", "PP": "same", "Priority": "same",
                                          "Target": "same", "Effect": "same"})
        power = rows[0]
        self.assertEqual((power.before, power.after), ("95", "115"))

    def test_a_raised_chance_of_a_burn_is_better(self):
        rows = mockup.panel_rows(mockup.base_move("flamethrower"), mockup.variant("flamethrower", "Effect"))
        effect = rows[5]
        self.assertEqual((effect.before, effect.after, effect.verdict), ("Burn 10%", "50%", "better"))

    def test_surfs_user_effect_is_a_green_line_of_its_own(self):
        rows = mockup.panel_rows(mockup.base_move("surf"), mockup.variant("surf", "User effect"))
        self.assertEqual(verdicts(rows)["Power"], "worse")
        self.assertEqual((rows[-1].label, rows[-1].before, rows[-1].verdict), ("", "User heals 10% HP", "better"))

    def test_flamethrower_has_four_move_variants_and_surf_three(self):
        self.assertEqual([v["kind"] for v in mockup.VARIANTS["flamethrower"]],
                         ["Power", "Effect", "Priority", "User effect"])
        self.assertEqual([v["kind"] for v in mockup.VARIANTS["surf"]], ["Power", "Priority", "User effect"])


class FitTest(unittest.TestCase):
    def test_every_description_fits_the_description_window(self):
        font = mockup.Font()
        descriptions = [mockup.base_move(move)["description"] for move in mockup.VARIANTS]
        descriptions += [v["description"] for variants in mockup.VARIANTS.values() for v in variants]
        for text in descriptions:
            with self.subTest(text):
                lines = text.split("\n")
                self.assertLessEqual(len(lines), 3)
                self.assertLessEqual(max(font.width(line) for line in lines), mockup.DESCRIPTION_WIDTH)

    def test_every_description_s_last_line_stays_above_the_panel_s_bottom_border(self):
        screen = mockup.Screen()
        top = mockup.DESCRIPTION_PANEL[1] * 8
        x = mockup.WIDTH // 2
        for name, state in mockup.MOCKUPS.items():
            if state.kind is None:
                continue
            with self.subTest(name):
                panels, rows = screen.panels(state)
                text = screen.text_layer(state, rows)
                fill = panels[(top + 8) * mockup.WIDTH + x]
                border = next(y for y in range(top + 8, mockup.HEIGHT) if panels[y * mockup.WIDTH + x] != fill)
                ink = max(i // mockup.WIDTH for i in range(top * mockup.WIDTH, len(text)) if text[i])
                self.assertLess(ink, border)

    def test_every_move_name_fits_its_card(self):
        font = mockup.Font()
        moves = set(mockup.VARIANTS) | set(mockup.MOCKUPS["alt_eight_moves"].moves)
        for move in sorted(moves):
            with self.subTest(move):
                self.assertLessEqual(mockup.CARD_NAME_X + font.width(mockup.base_move(move)["name"]),
                                     mockup.CARD_TEXT_RIGHT)

    def test_eight_cards_fit_the_screen_below_the_header(self):
        last = mockup.card_rectangle(mockup.MAX_CARDS - 1)
        self.assertLessEqual(last[1] + last[3], mockup.HEIGHT)
        self.assertGreaterEqual(mockup.card_rectangle(0)[1], art.HEADER_HEIGHT)


def inside(x, y, rectangle):
    left, top, width, height = rectangle
    return left <= x < left + width and top <= y < top + height


class StepOneTest(unittest.TestCase):
    """Step one is the moves alone, each a card of its name, its type icon and its category icon"""

    @classmethod
    def setUpClass(cls):
        cls.screen = mockup.Screen()
        cls.state = mockup.State("flamethrower")
        cls.panels, cls.rows = cls.screen.panels(cls.state)

    def test_its_text_is_the_title_and_the_cards_names_and_nothing_else(self):
        text = self.screen.text_layer(self.state, self.rows)
        cards = [mockup.card_rectangle(i) for i in range(len(self.rows))]
        for i, pixel in enumerate(text):
            if not pixel:
                continue
            x, y = i % mockup.WIDTH, i // mockup.WIDTH
            self.assertTrue(y < art.HEADER_HEIGHT or any(inside(x, y, card) for card in cards), (x, y))
        self.assertNotIn(art.SCREEN["label"], text)

    def test_each_card_holds_its_move_s_type_icon_and_category_icon_and_no_other_sprite_shows(self):
        sprites = self.screen.sprites(self.state, self.rows)
        self.assertEqual(len(sprites), 2 * len(self.rows))
        for i in range(len(self.rows)):
            with self.subTest(self.rows[i]):
                held = [s for s in sprites if inside(s.x, s.y, mockup.card_rectangle(i))
                        and inside(s.x + s.width - 1, s.y + len(s.pixels) // s.width - 1, mockup.card_rectangle(i))]
                self.assertEqual(len(held), 2)

    def test_no_panel_is_drawn_but_the_cards_and_the_back_button(self):
        cards = [mockup.card_rectangle(i) for i in range(len(self.rows))]
        for i, pixel in enumerate(self.panels):
            if pixel is None:
                continue
            x, y = i % mockup.WIDTH, i // mockup.WIDTH
            self.assertTrue(y < art.HEADER_HEIGHT or any(inside(x, y, card) for card in cards), (x, y))

    def test_each_card_takes_its_move_s_type_s_colors(self):
        colors = set(self.panels)
        for name in ("fire", "water"):
            with self.subTest(name):
                self.assertIn(mockup.color5(art.CARD_COLORS[name]["card_fill"]), colors)


class ScreenTest(unittest.TestCase):
    def colors(self, screen):
        width, height, pixels = screen
        return {tuple(pixels[i:i + 3]) for i in range(0, len(pixels), 4)}

    def test_a_screen_is_the_ds_bottom_screen(self):
        width, height, pixels = mockup.render(mockup.State("flamethrower"))
        self.assertEqual((width, height, len(pixels)), (256, 192, 256 * 192 * 4))

    def test_the_list_of_moves_shows_neither_red_nor_green(self):
        colors = self.colors(mockup.render(mockup.State("flamethrower")))
        self.assertNotIn(mockup.shown(art.SCREEN_COLORS["red"]), colors)
        self.assertNotIn(mockup.shown(art.SCREEN_COLORS["green"]), colors)

    def test_a_trade_shows_both_red_and_green(self):
        colors = self.colors(mockup.render(mockup.State("flamethrower", "Power")))
        self.assertIn(mockup.shown(art.SCREEN_COLORS["red"]), colors)
        self.assertIn(mockup.shown(art.SCREEN_COLORS["green"]), colors)

    def test_the_background_is_the_highlighted_moves_type(self):
        fire = self.colors(mockup.render(mockup.State("flamethrower")))
        water = self.colors(mockup.render(mockup.State("surf")))
        self.assertIn(mockup.shown(art.BACKGROUND_COLORS["fire"][0]), fire)
        self.assertNotIn(mockup.shown(art.BACKGROUND_COLORS["water"][0]), fire)
        self.assertIn(mockup.shown(art.BACKGROUND_COLORS["water"][0]), water)

    def test_each_mock_up_is_written_at_its_size_and_three_times_it(self):
        with tempfile.TemporaryDirectory() as directory:
            mockup.write_mockup(Path(directory), "list", mockup.State("surf"))
            self.assertEqual(read_rgba_png(Path(directory) / "list.png")[:2], (256, 192))
            self.assertEqual(read_rgba_png(Path(directory) / "list_3x.png")[:2], (768, 576))


if __name__ == "__main__":
    unittest.main()
