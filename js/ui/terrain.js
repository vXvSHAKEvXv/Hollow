// The 2D battlefield drawn under the board's cells: ground, octagon tiles, a stream and pond, trees, rocks and
// small accents in the margin. It is pure decoration; the cells on top still take the clicks and drops.
import { h } from './h.js';
import { GRID_ROWS, GRID_COLS } from '../logic/combat.js';
import { MARGIN, octagon, WATER, TREES, ROCKS, ACCENTS, PALETTE as P } from '../data/terrain.js';

const W = GRID_COLS + MARGIN * 2, H = GRID_ROWS + MARGIN * 2;
const pts = (list) => list.map(([x, y]) => `${x.toFixed(3)},${y.toFixed(3)}`).join(' ');
const INK = { stroke: P.ink, strokeWidth: 0.025, strokeLinejoin: 'round' };

// a smooth path through points (Catmull-Rom as cubic Béziers)
function smooth(p) {
  let d = `M${p[0][0]},${p[0][1]}`;
  for (let i = 0; i < p.length - 1; i++) {
    const a = p[i - 1] || p[i], b = p[i], c = p[i + 1], e = p[i + 2] || c;
    d += ` C${b[0] + (c[0] - a[0]) / 6},${b[1] + (c[1] - a[1]) / 6} ${c[0] - (e[0] - b[0]) / 6},${c[1] - (e[1] - b[1]) / 6} ${c[0]},${c[1]}`;
  }
  return d;
}

function Tree({ x, y, s }) {
  const foe = y < GRID_ROWS / 2;
  const [dark, light] = foe ? P.leavesFoe : P.leavesYou;
  const r = 0.21 * s;
  return h('g', { transform: `translate(${x} ${y})` },
    h('ellipse', { cx: 0.03, cy: r * 0.95, rx: r * 1.05, ry: r * 0.38, fill: '#00000055' }),
    h('rect', { x: -0.035 * s, y: 0, width: 0.07 * s, height: r * 0.9, rx: 0.02, fill: P.trunk, ...INK }),
    h('circle', { cx: -r * 0.55, cy: -r * 0.05, r: r * 0.7, fill: dark, ...INK }),
    h('circle', { cx: r * 0.55, cy: -r * 0.1, r: r * 0.72, fill: dark, ...INK }),
    h('circle', { cx: 0, cy: -r * 0.55, r: r * 0.85, fill: light, ...INK }),
    h('circle', { cx: -r * 0.25, cy: -r * 0.8, r: r * 0.25, fill: '#ffffff26' }));
}

function Rock({ x, y, s, a }) {
  const r = 0.13 * s;
  const shape = [[-1, 0.35], [-0.75, -0.45], [-0.1, -0.8], [0.7, -0.55], [1, 0.25], [0.45, 0.6], [-0.5, 0.62]].map(([u, v]) => [u * r, v * r]);
  const top = [[-0.6, -0.35], [-0.05, -0.62], [0.55, -0.42], [0.2, -0.1], [-0.4, -0.05]].map(([u, v]) => [u * r, v * r]);
  return h('g', { transform: `translate(${x} ${y}) rotate(${a})` },
    h('ellipse', { cx: 0.02, cy: r * 0.62, rx: r * 1.05, ry: r * 0.3, fill: '#00000055' }),
    h('polygon', { points: pts(shape), fill: P.rock[0], ...INK }),
    h('polygon', { points: pts(top), fill: P.rock[1] }));
}

function Accent({ k, x, y, c }) {
  switch (k) {
    case 'grass': return h('path', { d: `M${x - 0.06},${y + 0.05} L${x - 0.04},${y - 0.07} L${x - 0.01},${y + 0.04} L${x + 0.02},${y - 0.1} L${x + 0.04},${y + 0.04} L${x + 0.07},${y - 0.05} L${x + 0.07},${y + 0.05} Z`, fill: P.grass, ...INK, strokeWidth: 0.015 });
    case 'flower': return h('g', null,
      [0, 72, 144, 216, 288].map((d) => h('circle', { key: d, cx: x + 0.035 * Math.cos(d * Math.PI / 180), cy: y + 0.035 * Math.sin(d * Math.PI / 180), r: 0.026, fill: c, stroke: P.ink, strokeWidth: 0.012 })),
      h('circle', { cx: x, cy: y, r: 0.018, fill: '#ffd25e' }));
    case 'mushroom': return h('g', null,
      h('rect', { x: x - 0.018, y: y - 0.02, width: 0.036, height: 0.07, rx: 0.01, fill: '#f7e4bd', ...INK, strokeWidth: 0.012 }),
      h('path', { d: `M${x - 0.07},${y - 0.01} Q${x},${y - 0.12} ${x + 0.07},${y - 0.01} Z`, fill: '#e0443c', ...INK, strokeWidth: 0.014 }),
      h('circle', { cx: x - 0.02, cy: y - 0.045, r: 0.012, fill: '#fff' }));
    case 'pebble': return h('ellipse', { cx: x, cy: y, rx: 0.05, ry: 0.035, fill: P.rock[1], stroke: P.ink, strokeWidth: 0.012 });
    case 'sprig': return h('path', { d: `M${x - 0.04},${y + 0.03} L${x - 0.02},${y - 0.05} L${x},${y + 0.02} L${x + 0.03},${y - 0.06} L${x + 0.04},${y + 0.03} Z`, fill: P.grass, stroke: P.ink, strokeWidth: 0.01 });
    default: return null;
  }
}

function TerrainSvg() {
  const tiles = [];
  for (let r = 0; r < GRID_ROWS; r++) {
    for (let c = 0; c < GRID_COLS; c++) {
      const foe = r < GRID_ROWS / 2, alt = (r + c) % 2;
      const o = octagon(r, c);
      tiles.push(h('g', { key: `${r}-${c}` },
        h('polygon', { points: pts(o.map(([x, y]) => [x, y + 0.045])), fill: P.tileShade }),
        h('polygon', { points: pts(o), fill: (foe ? P.tileFoe : P.tileYou)[alt], stroke: '#00000080', strokeWidth: 0.015 }),
        h('polyline', { points: pts([o[6], o[7], o[0], o[1], o[2]].map(([x, y], i) => [x + (i < 2 ? 0.02 : 0), y + 0.02])), fill: 'none', stroke: P.tileLight, strokeWidth: 0.03, strokeLinecap: 'round' })));
    }
  }
  return h('svg', { className: 'terrain', viewBox: `${-MARGIN} ${-MARGIN} ${W} ${H}`, preserveAspectRatio: 'none', 'aria-hidden': true },
    h('defs', null,
      h('linearGradient', { id: 'tr-ground', x1: 0, y1: 0, x2: 0, y2: 1 },
        h('stop', { offset: '0%', stopColor: P.groundFoe }), h('stop', { offset: '48%', stopColor: P.groundFoe }),
        h('stop', { offset: '52%', stopColor: P.groundYou }), h('stop', { offset: '100%', stopColor: P.groundYou })),
      h('radialGradient', { id: 'tr-vignette', cx: '50%', cy: '50%', r: '70%' },
        h('stop', { offset: '60%', stopColor: '#000', stopOpacity: 0 }), h('stop', { offset: '100%', stopColor: '#000', stopOpacity: 0.55 }))),
    h('rect', { x: -MARGIN, y: -MARGIN, width: W, height: H, fill: 'url(#tr-ground)' }),
    // water under everything else
    h('path', { d: smooth(WATER.stream), fill: 'none', stroke: P.ink, strokeWidth: WATER.streamWidth + 0.05, strokeLinecap: 'round' }),
    h('path', { d: smooth(WATER.stream), fill: 'none', stroke: P.water, strokeWidth: WATER.streamWidth, strokeLinecap: 'round' }),
    h('path', { d: smooth(WATER.stream.map(([x, y]) => [x + 0.02, y])), fill: 'none', stroke: P.ripple, strokeWidth: 0.018, strokeDasharray: '0.12 0.35', strokeLinecap: 'round', opacity: 0.75 }),
    WATER.ponds.map((p, i) => h('g', { key: i },
      h('ellipse', { cx: p.x, cy: p.y, rx: p.rx, ry: p.ry, fill: P.waterDeep, ...INK, strokeWidth: 0.03 }),
      h('ellipse', { cx: p.x - p.rx * 0.08, cy: p.y - p.ry * 0.1, rx: p.rx * 0.78, ry: p.ry * 0.7, fill: P.water }),
      h('path', { d: `M${p.x - p.rx * 0.45},${p.y + p.ry * 0.1} q${p.rx * 0.2},-0.04 ${p.rx * 0.4},0`, fill: 'none', stroke: P.ripple, strokeWidth: 0.018, strokeLinecap: 'round' }))),
    WATER.lilies.map(([x, y], i) => h('path', { key: `l${i}`, d: `M${x},${y} m0.06,0 a0.06,0.045 0 1 1 -0.02,-0.04 Z`, fill: P.lily, stroke: P.ink, strokeWidth: 0.012 })),
    tiles,
    ACCENTS.map((a, i) => h(Accent, { key: `a${i}`, ...a })),
    ROCKS.map((r, i) => h(Rock, { key: `r${i}`, ...r })),
    TREES.slice().sort((a, b) => a.y - b.y).map((t, i) => h(Tree, { key: `t${i}`, ...t })),
    h('rect', { x: -MARGIN, y: -MARGIN, width: W, height: H, fill: 'url(#tr-vignette)', pointerEvents: 'none' }));
}

// The SVG never changes, so it is built once and reused by every board.
let cached = null;
export function Terrain() {
  if (!cached) cached = h(TerrainSvg);
  return cached;
}
