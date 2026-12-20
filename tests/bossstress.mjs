import { createBattle, step } from '../js/logic/combat.js';
import { generateBoss, autoFormation } from '../js/logic/encounters.js';
import { BOSSES, UNITS } from '../js/data/units.js';
import { makeRng } from '../js/core/rng.js';
const rng = makeRng(5); const seen = {}, enr = {}; let bad = 0;
for (const id of Object.keys(BOSSES)) for (let i = 0; i < 25; i++) {
  const act = BOSSES[id].act;
  const enc = { ...generateBoss(1, act), units: autoFormation([{ defId: id, star: 1 }, ...generateBoss(1, act).units.slice(1)]) };
  const team = autoFormation(Array.from({ length: 4 + act * 2 }, () => ({ defId: rng.pick(UNITS).id, star: Math.min(3, act + rng.int(2)) })));
  const b = createBattle({ player: team, enemy: enc.units.map((u, k) => k === 0 ? { ...u, defId: id } : u), seed: i });
  while (!b.over) for (const e of step(b)) {
    if (e.type === 'castStart' && b.units[e.src].boss) seen[e.ability] = (seen[e.ability] || 0) + 1;
    if (e.type === 'enrage') enr[id] = (enr[id] || 0) + 1;
    if (e.type === 'damage' && !Number.isFinite(e.amount)) bad++;
  }
}
console.log('bad', bad, 'boss casts', JSON.stringify(seen), 'enrages', JSON.stringify(enr));
