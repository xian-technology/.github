"""Checks the banner drawing and the files the organization page shows."""

import re
import sys
import unittest
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import banner

SQUARE = [(0, 0), (435, 0), (435, 440), (0, 440)]


class Drawing(unittest.TestCase):
    def test_a_point_is_inside_only_between_the_edges(self):
        self.assertTrue(banner.inside(SQUARE, 200, 200))
        self.assertFalse(banner.inside(SQUARE, 500, 200))
        self.assertFalse(banner.inside(SQUARE, 200, -1))

    def test_the_sun_is_round_and_leaves_the_mark_blank(self):
        cells = banner.sun_cells(SQUARE)
        self.assertNotIn((160, 32), cells)
        self.assertIn((160, 8), cells)
        self.assertNotIn((136, 8), cells)

    def test_mountains_leave_the_headline_free(self):
        tones = banner.landscape()
        self.assertFalse([cell for cell in tones if cell[0] < 111 and cell[1] < 49])
        self.assertTrue(all((column, banner.ROWS - 1) in tones for column in range(banner.COLUMNS)))

    def test_mountains_are_darkest_at_the_ridge(self):
        mountains, noise = banner.RANGES[2], banner.Noise(1)
        self.assertGreater(banner.slope(mountains, noise, 5, 0), 3 * banner.slope(mountains, noise, 5, 40))

    def test_blocks_grow_with_darkness_and_empty_cells_vanish(self):
        paths = banner.blocks({(1, 2): 1.0, (3, 4): 0.5, (5, 6): 0.0}, "red")
        self.assertEqual(
            paths,
            '<path stroke="red" stroke-width="0.45" d="M3 4h0"/><path stroke="red" stroke-width="0.9" d="M1 2h0"/>',
        )


class Page(unittest.TestCase):
    def test_every_picture_exists_and_brings_nothing_from_outside(self):
        address = r'(?:src|srcset)="https://raw.githubusercontent.com/xian-technology/.github/main/profile/([^"]+)"'
        names = re.findall(address, (ROOT / "profile/README.md").read_text())
        self.assertEqual(sorted(names), ["banner-dark.svg", "banner-light.svg"])
        for name in names:
            text = (ROOT / "profile" / name).read_text()
            ElementTree.fromstring(text)
            self.assertIsNone(re.search(r"href=|url\((?!#)", text))


if __name__ == "__main__":
    unittest.main()
