// Act map: a climbing, branching path. Pick the next node; each type has a purpose.
import { h, cx, useState } from './h.js';
import { Portrait, RelicIcon } from './art.js';
import { Stars } from './components.js';
import { NODE_INFO, FLOORS, COLS, availableNodes } from '../logic/map.js';
import { difficultyOf } from '../logic/run.js';
import { BOSSES, UNIT_BY_ID, RARITY } from '../data/units.js';

const ROMAN = ['', 'I', 'II', 'III'];
const NODE_COLORS = { battle: '#d9c6a8', elite: '#d16bff', event: '#7fb2ff', merchant: '#f2c14e', rest: '#ff9a3d', treasure: '#ffd76a', boss: '#ff5a4a' };
// 24×24 glyphs for each node type.
const NODE_GLYPH = {
  battle: 'M5 19 L15 9 M13 5 L19 5 L19 11 M5 15 L9 19 M4 20 L6 18',
  elite: 'M12 3 L14.5 9 L21 9 L16 13 L18 20 L12 16 L6 20 L8 13 L3 9 L9.5 9 Z',
  event: 'M8.5 8 C8.5 4 15.5 4 15.5 8.5 C15.5 11 12 11.5 12 14.5 M12 18.5 L12 19',
  merchant: 'M5 8 L19 8 L18 20 L6 20 Z M9 8 C9 3 15 3 15 8',
  rest: 'M5 20 L19 20 M8 20 L12 9 L16 20 M12 9 C10 6 11 4 12 2 C13 4 14 6 12 9',
  treasure: 'M4 10 L20 10 L20 20 L4 20 Z M4 10 C4 5 20 5 20 10 M12 13 L12 16',
  boss: 'M4 18 L5 7 L9 11 L12 5 L15 11 L19 7 L20 18 Z',
};

export function NodeGlyph({ type, size = 22, color }) {
  const filled = type === 'elite' || type === 'boss';
  return h('svg', { viewBox: '0 0 24 24', width: size, height: size, 'aria-hidden': true },
    h('path', { d: NODE_GLYPH[type], fill: filled ? color || NODE_COLORS[type] : 'none', stroke: color || NODE_COLORS[type], strokeWidth: 2, strokeLinecap: 'round', strokeLinejoin: 'round' }));
}

export function MapScreen({ state, dispatch }) {
  const [hover, setHover] = useState(null);
  const map = state.map;
  const avail = new Set(availableNodes(map, state.position).map((n) => n.id));
  const W = 700, rowH = 78, H = (FLOORS + 1) * rowH + 40;
  const jitter = (n) => ((parseInt(n.id.replace(/\D/g, ''), 10) * 37) % 23) - 11;
  const pos = (n) => n.type === 'boss'
    ? { x: W / 2, y: 46 }
    : { x: ((n.col + 0.5) / COLS) * W + jitter(n), y: H - 30 - n.floor * rowH - (jitter(n) % 7) };
  const visited = new Set(state.visited);
  const boss = BOSSES[state.bosses[state.act - 1]];
  const hoverNode = hover && map.nodes.find((n) => n.id === hover);

  return h('div', { className: 'mapview' },
    h('div', { className: 'map-head' },
      h('div', null, h('div', { className: 'eyebrow' }, `Act ${ROMAN[state.act]} of III`), h('h2', null, ['', 'The Strangling Wood', 'The Burning March', 'The Barrow Throne'][state.act])),
      h('p', { className: 'muted small' }, avail.size ? 'Choose your next destination. Paths only lead upward.' : '')),
    h('div', { className: 'map-scroll' },
      h('svg', { className: 'map-svg', viewBox: `0 0 ${W} ${H}`, role: 'group', 'aria-label': 'Act map' },
        h('defs', null,
          h('radialGradient', { id: 'nodeglow' }, h('stop', { offset: '0%', stopColor: '#f3d48a', stopOpacity: 0.55 }), h('stop', { offset: '100%', stopColor: '#f3d48a', stopOpacity: 0 }))),
        // Paths
        map.nodes.flatMap((n) => n.next.map((t) => {
          const m = map.nodes.find((x) => x.id === t);
          const a = pos(n), b = pos(m);
          const walked = visited.has(n.id) && visited.has(t);
          const open = n.id === state.position && avail.has(t);
          return h('line', { key: `${n.id}>${t}`, x1: a.x, y1: a.y, x2: b.x, y2: b.y, className: cx('map-edge', walked && 'walked', open && 'open') });
        })),
        // Nodes
        map.nodes.map((n) => {
          const p = pos(n);
          const isAvail = avail.has(n.id);
          const isHere = n.id === state.position;
          const done = visited.has(n.id);
          const r = n.type === 'boss' ? 34 : 20;
          return h('g', {
            key: n.id, transform: `translate(${p.x} ${p.y})`,
            className: cx('map-node', n.type, isAvail && 'avail', done && 'done', isHere && 'here', !isAvail && !done && 'locked'),
            onClick: isAvail ? () => dispatch({ type: 'CHOOSE_NODE', id: n.id }) : undefined,
            onMouseEnter: () => setHover(n.id), onMouseLeave: () => setHover(null),
            tabIndex: isAvail ? 0 : -1, role: isAvail ? 'button' : undefined,
            'aria-label': `${NODE_INFO[n.type].label}${isAvail ? ' — available' : ''}`,
            onKeyDown: isAvail ? (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); dispatch({ type: 'CHOOSE_NODE', id: n.id }); } } : undefined,
          },
            isAvail ? h('circle', { r: r + 16, fill: 'url(#nodeglow)', className: 'pulse' }) : null,
            h('circle', { r, className: 'node-disc', style: { stroke: NODE_COLORS[n.type] } }),
            n.type === 'boss'
              ? h('foreignObject', { x: -30, y: -30, width: 60, height: 60 }, h('div', { className: 'boss-node' }, h(Portrait, { defId: boss.id, size: 60 })))
              : h('g', { transform: 'translate(-11 -11)' }, h(NodeGlyph, { type: n.type })),
            done && !isHere ? h('path', { d: 'M-7 0 L-2 5 L8 -6', className: 'node-check' }) : null,
          );
        }),
      ),
      hoverNode ? h(NodeTip, { node: hoverNode, state, boss }) : null,
    ),
  );
}

function NodeTip({ node, state, boss }) {
  const info = NODE_INFO[node.type];
  const d = difficultyOf(node);
  const danger = node.type === 'battle' || node.type === 'elite' ? Math.min(5, Math.max(1, Math.round(d / 3))) : 0;
  return h('div', { className: 'map-tip' },
    h('div', { className: 'map-tip-title', style: { color: NODE_COLORS[node.type] } }, node.type === 'boss' ? boss.name : info.label),
    h('p', null, node.type === 'boss' ? boss.intro : info.text),
    danger ? h('div', { className: 'danger' }, 'Threat ', Array.from({ length: 5 }, (_, i) => h('i', { key: i, className: cx(i < danger && 'on') }))) : null,
    h('div', { className: 'muted small' }, node.type === 'boss' ? 'Losing to a boss ends the run.' : `Floor ${node.floor + 1} of ${FLOORS}`));
}

// Right-hand panel shown with the map.
export function JourneyPanel({ state, ui }) {
  const boss = BOSSES[state.bosses[state.act - 1]];
  return h('section', { className: 'panel journey' },
    h('h3', null, 'This act\u2019s boss'),
    h('div', { className: 'boss-card' },
      h(Portrait, { defId: boss.id, size: 64 }),
      h('div', null, h('b', null, boss.name), h('div', { className: 'muted small' }, boss.title))),
    h('p', { className: 'small boss-intro' }, boss.intro),
    state.mods?.length ? h('div', { className: 'mods' },
      h('h3', null, 'Blessings & curses'),
      state.mods.map((m) => h('div', { key: m.id, className: cx('mod', m.side === 'enemy' || m.value < 0 ? 'curse' : 'bless') },
        h('b', null, m.label), h('span', null, `${m.side === 'enemy' ? `Enemies ${m.value > 0 ? '+' : ''}${Math.round(m.value * 100)}% stronger` : `Your damage ${m.value > 0 ? '+' : ''}${Math.round(m.value * 100)}%`} · ${m.battles} battle${m.battles > 1 ? 's' : ''} left`)))) : null,
    h('h3', null, 'Legend'),
    h('ul', { className: 'legend' }, ['battle', 'elite', 'event', 'merchant', 'rest', 'treasure'].map((t) =>
      h('li', { key: t }, h(NodeGlyph, { type: t, size: 18 }), h('span', null, h('b', null, NODE_INFO[t].label), ' — ', NODE_INFO[t].text)))),
  );
}

// Read-only roster strip shown under the map.
export function WarbandStrip({ state, ui }) {
  const list = [...Object.values(state.board), ...state.bench.filter(Boolean)].map((uid) => state.units[uid]);
  const fielded = new Set(Object.values(state.board));
  return h('section', { className: 'warband-strip' },
    h('div', { className: 'bench-head' }, h('h3', null, 'Your warband'), h('span', { className: 'muted small' }, `${fielded.size} fielded · ${list.length - fielded.size} on the bench · formation and shop open before each battle`)),
    h('div', { className: 'strip' }, list.length ? list.map((u) => h('div', {
      key: u.uid, className: cx('strip-unit', !fielded.has(u.uid) && 'benched'), style: { '--rar': RARITY[UNIT_BY_ID[u.defId].cost].color },
      onMouseEnter: (e) => ui.setHover({ defId: u.defId, star: u.star, rect: e.currentTarget.getBoundingClientRect() }), onMouseLeave: () => ui.setHover(null),
    }, h(Portrait, { defId: u.defId, size: 48 }), h(Stars, { star: u.star, size: 'xs' }))) : h('p', { className: 'muted small' }, 'No units yet. You will recruit before your first battle.')),
  );
}
