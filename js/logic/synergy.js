// Synergy calculations: counts unique units per trait and resolves active tiers.
import { TRAITS, TRAIT_ORDER } from '../data/traits.js';
import { UNIT_BY_ID } from '../data/units.js';

// units: array of { defId }
// opts: a flat bonus (number) or { bonus, aliases, singleton, vertical } from relics.
export function computeTraits(units, opts = 0) {
  const o = typeof opts === 'number' ? { bonus: opts } : opts || {};
  const bonus = o.bonus || 0;
  const seen = {};
  const add = (t, id) => { seen[t] = seen[t] || new Set(); seen[t].add(id); };
  const borrowed = {}; // trait -> set of units counting toward it through a relic
  for (const u of units) {
    const def = UNIT_BY_ID[u.defId];
    if (!def || def.summon) continue;
    for (const t of def.traits) {
      add(t, u.defId);
      const to = o.aliases && o.aliases[t];
      if (to && !def.traits.includes(to)) { borrowed[to] = borrowed[to] || new Set(); borrowed[to].add(u.defId); }
    }
  }
  // Borrowed units count half: every two make one.
  for (const [t, set] of Object.entries(borrowed)) {
    const real = seen[t] ? seen[t].size : 0;
    const extra = Math.floor([...set].filter((id) => !(seen[t] && seen[t].has(id))).length / 2);
    if (extra) { seen[t] = seen[t] || new Set(); for (let i = 0; i < extra; i++) seen[t].add(`~${t}${i}`); }
    if (!real && !extra) delete seen[t];
  }
  const raw = Object.fromEntries(Object.entries(seen).map(([t, s]) => [t, s.size]));
  const verticalTrait = o.vertical ? Object.keys(raw).sort((a, b) => raw[b] - raw[a] || a.localeCompare(b)).find((t) => raw[t] >= 4) : null;
  const list = [];
  for (const name of TRAIT_ORDER) {
    let count = seen[name] ? seen[name].size + bonus : 0;
    if (count && o.singleton && seen[name].size === 1) count = Math.max(count, 2);
    if (name === verticalTrait) count += o.vertical;
    if (count && o.plus && o.plus[name]) count += o.plus[name];
    if (!count) continue;
    const tiers = TRAITS[name].tiers;
    let tierIndex = -1;
    tiers.forEach((t, i) => { if (count >= t.count) tierIndex = i; });
    const next = tiers.find((t) => t.count > count) || null;
    list.push({ name, count, tierIndex, tier: tierIndex >= 0 ? tiers[tierIndex] : null, next, def: TRAITS[name] });
  }
  list.sort((a, b) => (b.tierIndex - a.tierIndex) || (b.count - a.count) || TRAIT_ORDER.indexOf(a.name) - TRAIT_ORDER.indexOf(b.name));
  return list;
}

// Map of trait name -> active tier object, for combat setup.
export function activeTierMap(units, opts = 0) {
  const map = {};
  for (const t of computeTraits(units, opts)) if (t.tier) map[t.name] = t.tier;
  return map;
}
