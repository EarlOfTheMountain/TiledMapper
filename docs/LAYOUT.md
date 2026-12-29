# Tile layout

## Corner sets

A tile is defined by the terrain in each of its four corners. This matches a
**corner** terrain set in Tiled. Two terrains give 16 combinations: 2 solid
tiles and 14 transitions.

| Group | Tiles |
|---|---|
| One corner of B | 4 |
| Straight edges | 4 |
| Three corners of B | 4 |
| Diagonals | 2 |

## Sheet

- Solid tiles come first, one per terrain, then 14 transitions for each chosen pair.
- Tiles fill the sheet left to right, top to bottom.
- Width and height are powers of two. Leftover cells are transparent.
- A solid tile is stored once and shared by every pair.

With four terrains and all six pairs there are 4 + 6 x 14 = 88 tiles:
256x128 at 16 px.

## Not covered

No tile holds three or four different terrains. A map needs a shared solid
area where three terrains would otherwise meet.
