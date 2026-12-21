// The battlefield's scenery: octagon tiles plus trees, rocks, water and small accents around the board's edge.
// Shared by the 2D board (js/ui/terrain.js) and the 3D board, so both views show the same place.
//
// Coordinates are in tiles, measured from the top-left corner of the 7 x 8 grid: x = column, y = row.
// The grid covers 0..7 by 0..8; scenery lives in the margin around it (MARGIN tiles wide) and never
// covers a tile. Rows 0-3 are the enemy half, rows 4-7 yours.

export const MARGIN = 0.5;

// Octagon tiles: the corner cut, as a fraction of a tile, and the gap left around each tile.
export const OCT_CUT = 0.29;
export const OCT_INSET = 0.035;

// Octagon corner points for the tile at (row, col), in tile units.
export function octagon(r, c, inset = OCT_INSET, cut = OCT_CUT) {
  const x0 = c + inset, y0 = r + inset, x1 = c + 1 - inset, y1 = r + 1 - inset, k = cut - inset * 0.4;
  return [[x0 + k, y0], [x1 - k, y0], [x1, y0 + k], [x1, y1 - k], [x1 - k, y1], [x0 + k, y1], [x0, y1 - k], [x0, y0 + k]];
}

// A stream down the left edge that widens into a pond at the bottom-left corner, and a small pool top right.
export const WATER = {
  stream: [[-0.24, -0.5], [-0.3, 0.6], [-0.19, 1.6], [-0.28, 2.7], [-0.2, 3.8], [-0.29, 4.9], [-0.21, 6.0], [-0.27, 7.0], [-0.22, 7.7]],
  streamWidth: 0.17,
  ponds: [
    { x: -0.18, y: 8.2, rx: 0.36, ry: 0.27 },
    { x: 7.22, y: -0.2, rx: 0.3, ry: 0.22 },
  ],
  lilies: [[-0.3, 8.16], [7.14, -0.24]],
};

// Trees: x, y, size. The enemy half's trees are darker and cooler than the warm green on your side.
export const TREES = [
  { x: -0.2, y: -0.22, s: 1.15 },
  { x: 1.7, y: -0.26, s: 0.85 }, { x: 3.1, y: -0.28, s: 1.0 }, { x: 5.6, y: -0.26, s: 0.9 },
  { x: 7.26, y: 0.9, s: 0.85 }, { x: 7.25, y: 2.3, s: 1.0 }, { x: 7.27, y: 3.4, s: 0.8 },
  { x: 7.25, y: 4.8, s: 0.95 }, { x: 7.26, y: 6.1, s: 0.85 }, { x: 7.24, y: 7.3, s: 1.0 },
  { x: 7.22, y: 8.22, s: 1.15 },
  { x: 1.2, y: 8.27, s: 0.9 }, { x: 3.9, y: 8.28, s: 1.0 }, { x: 5.4, y: 8.26, s: 0.85 },
];

// Rocks: x, y, size, turn (degrees).
export const ROCKS = [
  { x: 0.55, y: -0.27, s: 0.8, a: 10 }, { x: 4.25, y: -0.3, s: 1.0, a: -15 }, { x: 6.5, y: -0.24, s: 0.7, a: 30 },
  { x: -0.33, y: 2.15, s: 0.55, a: 0 }, { x: -0.36, y: 5.45, s: 0.5, a: 20 },
  { x: 7.3, y: 1.65, s: 0.6, a: 5 }, { x: 7.3, y: 5.45, s: 0.75, a: -25 },
  { x: 2.55, y: 8.3, s: 0.85, a: 15 }, { x: 6.45, y: 8.28, s: 0.7, a: -10 },
];

// Small accents: grass tufts, flowers and mushrooms in the margin and in a few gaps between tiles.
export const ACCENTS = [
  { k: 'grass', x: 2.3, y: -0.12 }, { k: 'grass', x: 5.05, y: -0.14 }, { k: 'flower', x: 3.65, y: -0.12, c: '#b34fd8' },
  { k: 'mushroom', x: 6.0, y: -0.12 }, { k: 'grass', x: 7.14, y: 1.25 }, { k: 'flower', x: 7.15, y: 4.2, c: '#ffd25e' },
  { k: 'grass', x: 7.16, y: 6.7 }, { k: 'mushroom', x: 7.14, y: 2.9 }, { k: 'flower', x: 0.7, y: 8.15, c: '#ff8fa3' },
  { k: 'grass', x: 2.0, y: 8.13 }, { k: 'flower', x: 4.6, y: 8.14, c: '#ffd25e' }, { k: 'grass', x: 6.0, y: 8.14 },
  { k: 'grass', x: -0.1, y: 4.35 }, { k: 'flower', x: -0.08, y: 1.1, c: '#9fd4ff' },
  // in the gaps where four tiles meet
  { k: 'pebble', x: 2, y: 1 }, { k: 'sprig', x: 5, y: 2 }, { k: 'pebble', x: 1, y: 3 }, { k: 'sprig', x: 3, y: 5 },
  { k: 'pebble', x: 6, y: 5 }, { k: 'sprig', x: 1, y: 6 }, { k: 'pebble', x: 4, y: 7 }, { k: 'sprig', x: 6, y: 7 },
];

export const PALETTE = {
  ink: '#1c0f14',
  groundYou: '#233320', groundFoe: '#2a2230', groundEdge: '#141018',
  tileYou: ['#4a3b2a', '#54442f'], tileFoe: ['#3e2e3a', '#463443'],
  tileShade: '#0000006a', tileLight: '#ffffff17',
  water: '#2f7a96', waterDeep: '#22566e', ripple: '#9fd8ea',
  leavesYou: ['#3f9a4a', '#5bbf5a'], leavesFoe: ['#2e6b5a', '#3f8a6e'], trunk: '#6b4423',
  rock: ['#7d7f8c', '#9a9caa'], grass: '#5bbf5a', lily: '#3f9a4a',
};
