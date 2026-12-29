# ROADMAP

A free, MIT-licensed tilemap generator that makes tiles that actually connect. No tokens.

## Decisions

- **One core, thin wrappers.** Tile logic lives in plain Python with no dependencies. Each creation tool gets a small plugin around it.
- **First wrappers:** Krita and GIMP 3.
- **Map target:** Tiled first. Godot, Unity and others after.
- **Projection:** orthogonal until it is solid, then isometric.
- **Tile sizes:** powers of two (16x16, 32x32, ...).
- **Tile set:** corner sets (Tiled terrain sets), not the 47-tile blob. All 16 combinations per pair, diagonals included, with no repeated tiles. See docs/LAYOUT.md.
- **Pairs:** every pair of terrains can transition; the user chooses which ones to generate.
- **Sheet size:** power-of-two width and height. Leftover space can later hold ornaments.
- **Goal:** real terrain transitions first, ornaments afterwards.

## Terrains

Dirt, grass, path stone, water.

| Transition | Stage |
|---|---|
| Dirt / grass | 1 |
| Dirt / path stone, grass / path stone | 2 |
| Dirt / water, grass / water, path stone / water | 3 |

## Milestones

1. **Spec the tile layout** from the example: tile order, edge and corner rules, sheet arrangement.
2. **Core, one transition:** dirt / grass with flat placeholder colors. Automated test that neighboring edges match.
3. **Tiled export:** tileset file with terrain rules, checked by painting a map in Tiled.
4. **Krita and GIMP 3 plugins:** choose size and terrains, get a tile sheet.
5. **All ground transitions**, including water.
6. **Ornaments.**
7. **Isometric.**
8. **Godot, Unity and others.**

## Open questions

- Is a shared solid area enough where three or more terrains would meet? The current core assumes so.
- Where does the art come from: generated textures, textures the user paints, or both?
