// Random relic loadouts on both sides: no crashes, no NaN, no overlapping units.
import { createBattle, step } from '../js/logic/combat.js';
import { UNITS } from '../js/data/units.js';
import { PLAYER_RELICS } from '../js/data/relics.js';
import { autoFormation } from '../js/logic/encounters.js';
import { makeRng } from '../js/core/rng.js';
const rng = makeRng(321); let bad = 0, n = 0;
for (let i = 0; i < 400; i++) {
  const pick = () => autoFormation(Array.from({ length: 3 + rng.int(6) }, () => ({ defId: rng.pick(UNITS).id, star: 1 + rng.int(3) })));
  const rel = () => rng.shuffle(PLAYER_RELICS).slice(0, 2 + rng.int(6)).map((r) => r.id);
  const b = createBattle({ player: pick(), enemy: pick(), playerRelics: rel(), enemyRelics: rel(), seed: i });
  while (!b.over) { for (const e of step(b)) if (e.type === 'damage' && !Number.isFinite(e.amount)) bad++;
    const cells = new Set(); for (const u of b.units) if (u.alive) { const k = u.r * 7 + u.c; if (cells.has(k) || !Number.isFinite(u.hp) || !Number.isFinite(u.mana)) bad++; cells.add(k); } }
  n++;
}
console.log('relic stress battles', n, 'bad', bad);
