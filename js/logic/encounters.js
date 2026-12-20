// Enemy encounter generation. Deterministic from (run seed, node) so the
// scouting preview always matches the battle that follows.
//   difficulty: roughly 1 (first fight) .. 15 (final act)
import { UNITS, UNIT_BY_ID, BOSSES, BOSS_POOL } from '../data/units.js';
import { TRAITS } from '../data/traits.js';
import { makeRng, hashSeed } from '../core/rng.js';

const THEME_NAMES = {
  Guardian: 'Shieldwall', Arcanist: 'Coven', Assassin: 'Knives', Ranger: 'Hunting Party',
  Mystic: 'Circle', Berserker: 'Warband', Beast: 'Pack', Undead: 'Barrow Host',
  Infernal: 'Cinder Legion', Sylvan: 'Grove Wardens', Celestial: 'Dawn Choir',
};
const ELITE_TITLES = ['Ironwood', 'Blackmoor', 'Ashen', 'Gloamreach', 'Sunken', 'Thornfell', 'Hollowmere', 'Redcrest'];
export const ELITE_AFFIXES = ['affix_vampiric', 'affix_ironclad', 'affix_swift', 'affix_arcane', 'affix_undying'];

const COL_ORDER = [3, 2, 4, 1, 5, 0, 6];

// Place units into a sensible formation: melee in front, ranged at the back.
export function autoFormation(units) {
  const used = new Set();
  const melee = units.filter((u) => UNIT_BY_ID[u.defId].range <= 1);
  const ranged = units.filter((u) => UNIT_BY_ID[u.defId].range > 1);
  const placeAll = (list, rows) => list.map((u) => {
    for (const r of rows) for (const c of COL_ORDER) {
      const k = `${r}-${c}`;
      if (!used.has(k)) { used.add(k); return { ...u, r, c }; }
    }
    return u;
  });
  return [...placeAll(melee, [0, 1, 2, 3]), ...placeAll(ranged, [3, 2, 1, 0])];
}

export function bossForAct(runSeed, act) {
  return makeRng(hashSeed(runSeed, 'boss', act)).pick(BOSS_POOL[act]);
}

// Escort units of each boss, by act strength.
const BOSS_COURT = {
  thornmother: ['bramble', 'grovestalker', 'fenwitch', 'sprite'],
  grimmaw: ['ashwolf', 'badger', 'boar', 'centaur'],
  azkar: ['reaver', 'zealot', 'imp', 'flamecaller', 'cinderknife'],
  matron: ['ghoul', 'banshee', 'hexweaver', 'plague', 'bonearcher'],
  hollowking: ['dreadknight', 'plague', 'hexweaver', 'bonearcher', 'shade'],
  seraphine: ['paladin', 'lantern', 'oracle', 'starcaller', 'aurelia'],
};

export function generateBoss(runSeed, act) {
  const id = bossForAct(runSeed, act);
  const boss = BOSSES[id];
  const star = act === 1 ? 1 : 2;
  const mult = [0, 1.1, 1.3, 1.5][act];
  const court = BOSS_COURT[id].slice(0, act === 1 ? 3 : act === 2 ? 4 : 5);
  const units = [{ defId: id, star: 1, statMult: 1 }, ...court.map((defId) => ({ defId, star, statMult: mult }))];
  return { type: 'boss', name: boss.name, subtitle: boss.title, intro: boss.intro, bossId: id, units: autoFormation(units), relics: [] };
}

export function generateEncounter(runSeed, key, difficulty, type) {
  const rng = makeRng(hashSeed(runSeed, 'encounter', key));
  const d = difficulty;
  const elite = type === 'elite';
  let count = Math.min(8, 2 + Math.floor(d * 0.38));
  if (elite) count = Math.min(8, count + 1);
  const maxCost = Math.min(5, 1 + Math.floor((d - 1) / 2.75));
  const minCost = Math.max(1, maxCost - 2);
  const p3 = Math.max(0, (d - 11) * 0.08);
  const p2 = Math.min(0.75, Math.max(0, (d - 2) * 0.08) + (elite ? 0.25 : 0));
  const statMult = 1 + (d - 1) * 0.032 + (elite ? 0.08 : 0);

  const theme = rng.pick(Object.keys(TRAITS));
  const candidates = UNITS.filter((u) => u.cost >= minCost && u.cost <= maxCost);
  const themed = candidates.filter((u) => u.traits.includes(theme));
  const chosen = [];
  const seen = new Set();
  for (let i = 0; i < count; i++) {
    const pool = (rng.chance(0.6) && themed.some((u) => !seen.has(u.id)) ? themed : candidates).filter((u) => !seen.has(u.id) || seen.size >= candidates.length);
    const def = rng.pick(pool.length ? pool : candidates);
    seen.add(def.id);
    const roll = rng.next();
    let star = roll < p3 ? 3 : roll < p3 + p2 ? 2 : 1;
    if (star === 3 && def.cost >= 3) star = 2;
    if (def.cost === 5 || (def.cost === 4 && d < 12)) star = 1;
    chosen.push({ defId: def.id, star, statMult });
  }
  const affix = elite ? rng.pick(ELITE_AFFIXES) : null;
  const name = elite ? `${rng.pick(ELITE_TITLES)} ${THEME_NAMES[theme]}` : THEME_NAMES[theme];
  const subtitle = elite ? 'Elite warband' : `Roving ${theme.toLowerCase()} raiders`;
  return { type, name, subtitle, theme, affix, units: autoFormation(chosen), relics: affix ? [affix] : [] };
}
