"""Command line: python -m tiledmapper --size 16 -o sheet.png"""

import argparse

from .layout import TERRAINS, build_tiles
from .render import render_sheet, write_png


def main():
    parser = argparse.ArgumentParser(prog="tiledmapper")
    parser.add_argument("--terrains", nargs="+", choices=TERRAINS, default=TERRAINS)
    parser.add_argument(
        "--pairs",
        nargs="+",
        metavar="A:B",
        help="only these transitions, e.g. grass:dirt (default: all pairs)",
    )
    parser.add_argument("--size", type=int, default=16, help="tile size in pixels")
    parser.add_argument("-o", "--output", default="sheet.png")
    args = parser.parse_args()

    try:
        pairs = None
        if args.pairs:
            pairs = [tuple(p.split(":")) for p in args.pairs]
        tiles = build_tiles(args.terrains, pairs)
        sheet = render_sheet(tiles, args.size)
    except ValueError as error:
        parser.error(str(error))
    write_png(args.output, sheet)
    print(f"{args.output}: {len(tiles)} tiles, {len(sheet[0])}x{len(sheet)}")


if __name__ == "__main__":
    main()
