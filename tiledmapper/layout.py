"""Which tiles a sheet needs, and how big the sheet is. See docs/LAYOUT.md."""

from itertools import combinations
from typing import NamedTuple

TERRAINS = ("grass", "dirt", "stone", "water")


class Tile(NamedTuple):
    """Terrain name at each corner of one tile."""

    top_left: str
    top_right: str
    bottom_left: str
    bottom_right: str


# 1 means the second terrain of the pair sits in that corner.
# Order: top-left, top-right, bottom-left, bottom-right.
TRANSITIONS = (
    # one corner
    (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1),
    # straight edges: top, bottom, left, right
    (1, 1, 0, 0), (0, 0, 1, 1), (1, 0, 1, 0), (0, 1, 0, 1),
    # three corners
    (0, 1, 1, 1), (1, 0, 1, 1), (1, 1, 0, 1), (1, 1, 1, 0),
    # diagonals
    (1, 0, 0, 1), (0, 1, 1, 0),
)


def build_tiles(terrains, pairs=None):
    """Return the tiles for a sheet: solid tiles first, then 14 per pair.

    terrains: names of the terrains to include.
    pairs: which pairs get transitions. None means every pair.
    """
    terrains = list(terrains)
    if not terrains:
        raise ValueError("choose at least one terrain")
    if len(set(terrains)) != len(terrains):
        raise ValueError("a terrain is listed twice")
    if pairs is None:
        pairs = combinations(terrains, 2)

    tiles = [Tile(t, t, t, t) for t in terrains]
    seen = set()
    for a, b in pairs:
        if a == b or a not in terrains or b not in terrains:
            raise ValueError(f"bad pair: {a}, {b}")
        if frozenset((a, b)) in seen:
            continue
        seen.add(frozenset((a, b)))
        tiles += [Tile(*(b if bit else a for bit in mask)) for mask in TRANSITIONS]
    return tiles


def sheet_size(tile_count, tile_size):
    """Smallest power-of-two sheet (width, height) in pixels, wide before tall."""
    if tile_size < 2 or tile_size & (tile_size - 1):
        raise ValueError("tile size must be a power of two, 2 or larger")
    columns, rows = 1, 1
    while columns * rows < tile_count:
        if columns <= rows:
            columns *= 2
        else:
            rows *= 2
    return columns * tile_size, rows * tile_size
