import unittest
from itertools import product

from tiledmapper import TERRAINS, build_tiles, render_tile, sheet_size


class LayoutTests(unittest.TestCase):
    def test_pair_has_all_16_corner_combinations(self):
        tiles = build_tiles(["grass", "dirt"])
        self.assertEqual(len(tiles), 16)
        self.assertEqual(set(tiles), set(product(["grass", "dirt"], repeat=4)))

    def test_all_pairs_without_duplicates(self):
        tiles = build_tiles(TERRAINS)
        self.assertEqual(len(tiles), 88)
        self.assertEqual(len(set(tiles)), 88)

    def test_chosen_pairs_only(self):
        tiles = build_tiles(TERRAINS, [("grass", "dirt"), ("dirt", "grass")])
        self.assertEqual(len(tiles), 4 + 14)

    def test_bad_input(self):
        with self.assertRaises(ValueError):
            build_tiles(["grass"], [("grass", "water")])
        with self.assertRaises(ValueError):
            sheet_size(16, 24)

    def test_sheet_sizes(self):
        self.assertEqual(sheet_size(16, 16), (64, 64))
        self.assertEqual(sheet_size(88, 16), (256, 128))
        self.assertEqual(sheet_size(88, 32), (512, 256))


class EdgeTests(unittest.TestCase):
    def test_neighbors_match(self):
        """Tiles that share two corners must have identical edge pixels."""
        tiles = build_tiles(TERRAINS)
        for size in (8, 16, 32):
            art = {tile: render_tile(tile, size) for tile in tiles}
            for a, b in product(tiles, repeat=2):
                if (a.top_right, a.bottom_right) == (b.top_left, b.bottom_left):
                    right = [row[-1] for row in art[a]]
                    left = [row[0] for row in art[b]]
                    self.assertEqual(right, left, (size, a, b))
                if (a.bottom_left, a.bottom_right) == (b.top_left, b.top_right):
                    self.assertEqual(art[a][-1], art[b][0], (size, a, b))


if __name__ == "__main__":
    unittest.main()
