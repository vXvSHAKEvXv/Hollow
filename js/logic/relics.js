// Relic system: aggregates the passive effects of owned relics and offers
// relic choices. Other systems ask this module rather than reading relic data.
import { RELICS, RELIC_BY_ID } from '../data/relics.js';

export function relicFx(relicIds) {
  const fx = {};
  for (const id of relicIds || []) {
    const r = RELIC_BY_ID[id];
    if (!r) continue;
    for (const [k, v] of Object.entries(r.fx)) fx[k] = typeof v === 'number' ? (fx[k] || 0) + v : v;
  }
  return fx;
}

export function rollRelicChoices(rng, owned, count = 3, { allowLegendary = true } = {}) {
  const pool = RELICS.filter((r) => !owned.includes(r.id) && !['boss', 'affix', 'passive', 'character'].includes(r.rarity) && (allowLegendary || r.rarity !== 'legendary'));
  return rng.shuffle(pool).slice(0, count).map((r) => r.id);
}

export function rollBossRelics(rng, owned, count = 3) {
  return rng.shuffle(RELICS.filter((r) => r.rarity === 'boss' && !owned.includes(r.id))).slice(0, count).map((r) => r.id);
}

export function rollRelicOfRarity(rng, owned, rarities) {
  const pool = RELICS.filter((r) => !owned.includes(r.id) && rarities.includes(r.rarity));
  return pool.length ? rng.pick(pool).id : null;
}

// Options that change how traits are counted.
export function traitOptions(relicIds) {
  const fx = relicFx(relicIds);
  const aliases = {};
  for (const id of relicIds || []) {
    const r = RELIC_BY_ID[id];
    if (!r) continue;
    for (const [k, v] of Object.entries(r.fx)) if (k.startsWith('alias_')) aliases[k.slice(6)] = v;
  }
  const plus = {};
  for (const [k, v] of Object.entries(fx)) if (k.startsWith('plus_')) plus[k.slice(5)] = v;
  return { bonus: fx.traitBonus || 0, aliases, singleton: !!fx.singleton, vertical: fx.vertical || 0, plus };
}
