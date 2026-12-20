import { createBattle, runToEnd } from '../js/logic/combat.js';
import { UNITS, UNIT_BY_ID } from '../js/data/units.js';
import { TRAIT_ORDER } from '../js/data/traits.js';
import { autoFormation } from '../js/logic/encounters.js';
const SEEDS = +process.argv[3] || 12;
const mode = process.argv[2] || 'all';
const star = (d) => (d.cost >= 4 ? 1 : 2);
const fight = (A, B, s) => runToEnd(createBattle({ player: A, enemy: B, seed: s })).winner;

if (mode === 'units' || mode === 'all') {
  // Same-cost duels: three copies of a unit vs three copies of another (no synergies: traits count unique units).
  for (const cost of [1, 2, 3, 4, 5]) {
    const tier = UNITS.filter((u) => u.cost === cost);
    const res = tier.map((u) => {
      let w = 0, n = 0;
      for (const o of tier) if (o !== u) for (let s = 0; s < SEEDS; s++) {
        const A = autoFormation([0, 1, 2].map(() => ({ defId: u.id, star: 2 })));
        const B = autoFormation([0, 1, 2].map(() => ({ defId: o.id, star: 2 })));
        const r = fight(A, B, s * 31 + cost); n++; if (r === 'player') w++; else if (r === 'draw') w += 0.5;
      }
      return [u.id, Math.round((100 * w) / n)];
    }).sort((a, b) => b[1] - a[1]);
    console.log(`cost ${cost}:`, res.map(([id, p]) => `${id} ${p}`).join(' | '));
  }
}

// Build an 8-unit level-8 comp around a trait (6 of it where possible), then fill
// with the strongest units that cover missing roles.
export function buildComp(trait, extra = []) {
  const pool = UNITS.slice().sort((a, b) => b.cost - a.cost);
  // Same gold budget for every comp: at most one Legendary and two Epics.
  const chosen = [...extra.map((id) => UNIT_BY_ID[id])];
  const cap = () => ({ 5: chosen.filter((u) => u.cost === 5).length < 1, 4: chosen.filter((u) => u.cost === 4).length < 2 });
  for (const u of pool.filter((x) => x.traits.includes(trait))) {
    if (chosen.length >= 6) break;
    if (u.cost >= 4 && !cap()[u.cost]) continue;
    chosen.push(u);
  }
  const hasFront = () => chosen.filter((u) => u.range === 1 && !u.traits.includes('Assassin')).length;
  // Fillers: cost 2-4 units that pair up a second trait already in the comp.
  const count = (t) => chosen.filter((u) => u.traits.includes(t)).length;
  const fill = UNITS.filter((u) => u.cost >= 2 && u.cost <= 4).sort((a, b) =>
    (Math.max(...b.traits.map(count)) - Math.max(...a.traits.map(count))) || (b.cost - a.cost) || a.id.localeCompare(b.id));
  for (const u of fill) {
    if (chosen.length >= 8) break;
    if (chosen.includes(u)) continue;
    if (u.cost >= 4 && !cap()[u.cost]) continue;
    if (hasFront() < 3 && !(u.range === 1 && !u.traits.includes('Assassin'))) continue;
    chosen.push(u);
  }
  return autoFormation(chosen.slice(0, 8).map((u) => ({ defId: u.id, star: star(u) })));
}

if (mode === 'comps' || mode === 'all') {
  const comps = TRAIT_ORDER.map((t) => [t, buildComp(t)]);
  const score = Object.fromEntries(comps.map(([t]) => [t, [0, 0]]));
  for (let i = 0; i < comps.length; i++) for (let j = 0; j < comps.length; j++) {
    if (i === j) continue;
    for (let s = 0; s < SEEDS; s++) {
      const r = fight(comps[i][1], comps[j][1], s * 7 + i * 101 + j);
      score[comps[i][0]][1]++; score[comps[j][0]][1]++;
      if (r === 'player') score[comps[i][0]][0]++; else if (r === 'enemy') score[comps[j][0]][0]++;
      else { score[comps[i][0]][0] += 0.5; score[comps[j][0]][0] += 0.5; }
    }
  }
  const rows = Object.entries(score).map(([t, [w, n]]) => [t, Math.round((100 * w) / n)]).sort((a, b) => b[1] - a[1]);
  console.log('comp round robin:', rows.map(([t, p]) => `${t} ${p}%`).join(' | '));
  if (process.argv[4] === 'show') for (const [t, c] of comps) console.log(t, c.map((u) => u.defId).join(','));
}

if (mode === 'sub') {
  // Substitution test: a fixed neutral shell + the candidate, against standard opponents.
  const { generateEncounter } = await import('../js/logic/encounters.js');
  const shell = [{ defId: 'bramble', star: 2 }, { defId: 'ashwolf', star: 2 }, { defId: 'bonearcher', star: 2 }, { defId: 'imp', star: 2 }];
  const opp = [];
  for (let s = 0; s < SEEDS; s++) for (const r of [7, 8, 9]) opp.push(generateEncounter(900 + s, r).units);
  const out = [];
  for (const cost of [1, 2, 3, 4, 5]) {
    const tier = UNITS.filter((u) => u.cost === cost);
    const res = tier.map((u) => {
      let w = 0;
      opp.forEach((B, i) => {
        const A = autoFormation([...shell, { defId: u.id, star: cost >= 4 ? 1 : 2 }]);
        const r = fight(A, B, i * 17 + 3); if (r === 'player') w++; else if (r === 'draw') w += 0.5;
      });
      return [u.id, Math.round((100 * w) / opp.length)];
    }).sort((a, b) => b[1] - a[1]);
    console.log(`cost ${cost}:`, res.map(([id, p]) => `${id} ${p}`).join(' | '));
  }
}

if (mode === 'matrix') {
  const comps = TRAIT_ORDER.map((t) => [t, buildComp(t)]);
  console.log('row beats column (% of seeds)');
  console.log('          ' + comps.map(([t]) => t.slice(0, 5).padStart(6)).join(''));
  for (const [ta, A] of comps) {
    const row = comps.map(([tb, B]) => {
      if (ta === tb) return '     -';
      let w = 0; for (let s = 0; s < SEEDS; s++) { const r1 = fight(A, B, s * 3 + 1); const r2 = fight(B, A, s * 3 + 2); w += (r1 === 'player') + (r2 === 'enemy') + 0.5 * ((r1 === 'draw') + (r2 === 'draw')); }
      return String(Math.round((50 * w) / SEEDS)).padStart(6);
    });
    console.log(ta.padEnd(10) + row.join(''));
  }
}
