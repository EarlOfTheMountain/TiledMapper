"""Flat placeholder art and a small PNG writer."""

import struct
import zlib

from .layout import sheet_size

COLORS = {
    "grass": (117, 167, 67, 255),
    "dirt": (173, 119, 87, 255),
    "stone": (134, 134, 134, 255),
    "water": (80, 143, 186, 255),
}
EMPTY = (0, 0, 0, 0)


def render_tile(tile, size):
    """Return the tile as rows of RGBA tuples.

    Each pixel blends the four corners. The outermost row or column depends
    only on the two corners of that edge, so neighbors always match.
    """
    first = tile[0]
    rows = []
    for y in range(size):
        v = y / (size - 1)
        row = []
        for x in range(size):
            u = x / (size - 1)
            weights = ((1 - u) * (1 - v), u * (1 - v), (1 - u) * v, u * v)
            share = sum(w for w, name in zip(weights, tile) if name == first)
            name = first if share > 0.5 else next(
                (n for n in tile if n != first), first
            )
            row.append(COLORS[name])
        rows.append(row)
    return rows


def render_sheet(tiles, size):
    """Place tiles left to right, top to bottom, on a power-of-two sheet."""
    width, height = sheet_size(len(tiles), size)
    sheet = [[EMPTY] * width for _ in range(height)]
    columns = width // size
    for index, tile in enumerate(tiles):
        row, column = divmod(index, columns)
        for y, pixels in enumerate(render_tile(tile, size)):
            sheet[row * size + y][column * size:(column + 1) * size] = pixels
    return sheet


def write_png(path, pixels):
    """Write rows of RGBA tuples to a PNG file."""

    def chunk(kind, data):
        body = kind + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body))

    height, width = len(pixels), len(pixels[0])
    raw = b"".join(b"\x00" + bytes(c for p in row for c in p) for row in pixels)
    with open(path, "wb") as handle:
        handle.write(
            b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw))
            + chunk(b"IEND", b"")
        )
