// The 3D board's fixed camera, as plain math (no three.js), so the 2D overlay can place damage numbers,
// health bars and banners over the 3D scene without loading the 3D code.
//
// Board space: one tile = 1 unit. Column c sits at x = c - 3, row r at z = r - 3.5 (enemy rows 0-3 are
// far from the camera, your rows 4-7 are near). y is up.
import { GRID_ROWS, GRID_COLS } from '../../logic/combat.js';
import { MARGIN } from '../../data/terrain.js';

export const ELEVATION = 54 * Math.PI / 180;            // camera angle above the board
// The canvas fills the whole board box: the 7 x 8 grid plus the scenery margin around it.
const FULL_W = GRID_COLS + MARGIN * 2, FULL_H = GRID_ROWS + MARGIN * 2;
export const HALF_W = FULL_W / 2;                        // half the view width, in tiles
export const HALF_H = FULL_H / 2;                        // same shape as the board box
export const TARGET = { x: 0, y: 0.6, z: 0.1 };           // nudged so back-row heads and the front edge both fit

const S = Math.sin(ELEVATION), C = Math.cos(ELEVATION);

export const cellWorld = (r, c) => ({ x: c - (GRID_COLS - 1) / 2, y: 0, z: r - (GRID_ROWS - 1) / 2 });

// A board-space point -> position in the grid area of the board box, in percent (0,0 = its top left).
export function project(p) {
  const dx = p.x - TARGET.x, dy = p.y - TARGET.y, dz = p.z - TARGET.z;
  const sx = dx / HALF_W;
  const sy = (dy * C - dz * S) / HALF_H;
  // percent of the whole board box, then of the grid area inside the margin (where the HTML overlay lives)
  const fx = (sx + 1) / 2 * FULL_W, fy = (1 - sy) / 2 * FULL_H;
  return { x: (fx - MARGIN) / GRID_COLS * 100, y: (fy - MARGIN) / GRID_ROWS * 100 };
}

export const projectCell = (r, c, height = 0) => { const w = cellWorld(r, c); w.y = height; return project(w); };

// Where the camera sits, for three.js.
export function cameraPose(distance = 30) {
  return { x: TARGET.x, y: TARGET.y + S * distance, z: TARGET.z + C * distance };
}
