// Map generation: a seeded, Slay-the-Spire-style branching map per act.
// 8 floors of nodes connected by non-crossing paths, then the act boss.
import { makeRng, hashSeed } from '../core/rng.js';

export const ACTS = 3;
export const FLOORS = 8;        // floors 0..7, boss above
export const COLS = 7;
const PATHS = 6;

export const NODE_INFO = {
  battle:   { label: 'Battle',      text: 'Fight a roving warband. Earn gold and experience.' },
  elite:    { label: 'Elite',       text: 'A dangerous warband with a special affix. Win for a relic and a gold bounty.' },
  event:    { label: 'Unknown',     text: 'Something waits here. Every event offers a choice with a cost.' },
  merchant: { label: 'Merchant',    text: 'Buy relics, ready-made 2★ units, healing and services with gold.' },
  rest:     { label: 'Rest site',   text: 'Heal, train for experience, or recruit a copy of a unit you field.' },
  treasure: { label: 'Treasure',    text: 'Open one of three chests: a relic, a hoard of gold, or a rare recruit.' },
  boss:     { label: 'Boss',        text: 'The ruler of this act. Defeat it to move on.' },
};

const WEIGHTS = { battle: 44, event: 22, elite: 13, merchant: 9, rest: 12 };

export function generateMap(runSeed, act) {
  const rng = makeRng(hashSeed(runSeed, 'map', act));
  const edges = new Set();                 // "r,c>c2" edges from floor r to r+1
  const cells = new Set();                 // "r,c"
  const starts = [];
  for (let p = 0; p < PATHS; p++) {
    let c = p < 2 ? [1, 5][p] : rng.int(COLS);   // spread the first two paths
    if (p === 1 && starts[0] === c) c = (c + 3) % COLS;
    starts.push(c);
    cells.add(`0,${c}`);
    for (let r = 0; r < FLOORS - 1; r++) {
      let next = null;
      for (const dc of rng.shuffle([-1, 0, 1])) {
        const nc = c + dc;
        if (nc < 0 || nc >= COLS) continue;
        // Never cross an existing edge.
        if (dc === 1 && edges.has(`${r},${c + 1}>${c}`)) continue;
        if (dc === -1 && edges.has(`${r},${c - 1}>${c}`)) continue;
        next = nc; break;
      }
      if (next == null) next = c;
      edges.add(`${r},${c}>${next}`);
      cells.add(`${r + 1},${next}`);
      c = next;
    }
  }

  const nodes = [];
  const id = (r, c) => `${act}-${r}-${c}`;
  for (const key of [...cells].sort()) {
    const [r, c] = key.split(',').map(Number);
    nodes.push({ id: id(r, c), act, floor: r, col: c, type: null, next: [] });
  }
  const byId = Object.fromEntries(nodes.map((n) => [n.id, n]));
  for (const e of edges) {
    const [from, to] = e.split('>');
    const [r, c] = from.split(',').map(Number);
    const n = byId[id(r, c)];
    const t = id(r + 1, Number(to));
    if (!n.next.includes(t)) n.next.push(t);
  }
  const boss = { id: `${act}-boss`, act, floor: FLOORS, col: 3, type: 'boss', next: [] };
  for (const n of nodes) if (n.floor === FLOORS - 1) n.next.push(boss.id);

  // Assign node types. Fixed floors give every act the same rhythm.
  const parents = (n) => nodes.filter((p) => p.next.includes(n.id));
  for (const n of nodes.sort((a, b) => a.floor - b.floor || a.col - b.col)) {
    if (n.floor === 0) { n.type = 'battle'; continue; }
    if (n.floor === 4) { n.type = 'treasure'; continue; }
    if (n.floor === FLOORS - 1) { n.type = 'rest'; continue; }
    const banned = new Set(parents(n).map((p) => p.type).filter((t) => t === 'elite' || t === 'merchant' || t === 'rest'));
    if (n.floor < 2) banned.add('elite');
    if (n.floor < 2) banned.add('rest');
    if (n.floor === FLOORS - 2) banned.add('rest');
    const opts = Object.keys(WEIGHTS).filter((t) => !banned.has(t));
    n.type = rng.weighted(opts, (t) => WEIGHTS[t]);
  }
  // Guarantee at least one merchant and two elites per act.
  const ensure = (type, count, floors) => {
    let have = nodes.filter((n) => n.type === type).length;
    for (const n of rng.shuffle(nodes.filter((x) => (x.type === 'battle' || x.type === 'event') && floors.includes(x.floor)))) {
      if (have >= count) break;
      n.type = type; have++;
    }
  };
  ensure('merchant', 1, [2, 3, 5]);
  ensure('elite', 2, [3, 5, 6]);

  nodes.push(boss);
  return { act, nodes: nodes.sort((a, b) => a.floor - b.floor || a.col - b.col), bossNode: boss.id };
}

export function nodeById(map, id) {
  return map.nodes.find((n) => n.id === id);
}

// Nodes the player may travel to next.
export function availableNodes(map, position) {
  if (!position) return map.nodes.filter((n) => n.floor === 0);
  const cur = nodeById(map, position);
  return cur ? cur.next.map((id) => nodeById(map, id)) : [];
}

// Overall depth 1..27 used to scale difficulty across acts.
export function depthOf(node) {
  return (node.act - 1) * (FLOORS + 1) + node.floor + 1;
}
