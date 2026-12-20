// Character checks: each start, each passive/relic hook, signature protections and growth.
import { newRun, reducer, selectState } from '../js/logic/run.js';
import { CHARACTERS } from '../js/data/characters.js';
import { UNIT_BY_ID } from '../js/data/units.js';
import { createBattle, step, runToEnd, battleSummary } from '../js/logic/combat.js';
import { computeTraits } from '../js/logic/synergy.js';
import { traitOptions } from '../js/logic/relics.js';
import { unitPrice } from '../js/logic/shop.js';
import { battleIncome } from '../js/logic/economy.js';
import { autoFormation, generateEncounter } from '../js/logic/encounters.js';
import { availableNodes } from '../js/logic/map.js';
let ok = 0, fail = 0; const t = (n, c) => { if (c) ok++; else { fail++; console.log('FAIL', n); } };
const sel = selectState(77); t('select phase', sel.phase === 'select');
for (const ch of CHARACTERS) {
  const s = reducer(sel, { type: 'START_RUN', charId: ch.id });
  const sig = Object.values(s.units).find((u) => UNIT_BY_ID[u.defId].signature);
  t(`${ch.id} start`, s.phase === 'map' && s.character === ch.id && s.maxHp === ch.maxHp && s.gold === ch.startGold && s.relics.includes(ch.relic) && s.relics.includes(ch.passive));
  t(`${ch.id} signature on board`, sig && sig.defId === ch.signature && Object.values(s.board).includes(sig.uid));
  const p = reducer({ ...s, phase: 'planning' }, { type: 'SELL', uid: sig.uid });
  t(`${ch.id} signature unsellable`, p.units[sig.uid]);
}
// signature growth at act transitions
let g = newRun(5, 'vexa'); g = { ...g, phase: 'actReward', relicChoices: null };
g = reducer(g, { type: 'NEXT_ACT' }); t('signature 2★ in act II', Object.values(g.units).find((u) => u.defId === 'sig_vexa').star === 2);
g = reducer({ ...g, phase: 'actReward', relicChoices: null }, { type: 'NEXT_ACT' }); t('signature 3★ in act III', Object.values(g.units).find((u) => u.defId === 'sig_vexa').star === 3);
// passive hooks
const tr = (units, rel) => Object.fromEntries(computeTraits(units, traitOptions(rel)).map((x) => [x.name, x.count]));
t('aldric +1 Guardian', tr([{ defId: 'bramble' }], ['pas_aldric']).Guardian === 2);
const foes = generateEncounter(3, 'x', 8, 'battle').units;
const mk = (rel, player) => createBattle({ player: player || autoFormation(['sig_aldric', 'imp', 'boar'].map((d) => ({ defId: d, star: 2 }))), enemy: foes, playerRelics: rel, seed: 4 });
const ab = mk(['chr_aldric']); t('aldric standard taunt', (ab.startEvents || []).some((e) => e.type === 'status' && e.kind === 'taunt'));
t('aldric standard hp', ab.units.find((u) => u.signature).maxHp > mk([]).units.find((u) => u.signature).maxHp);
const run = (b) => { const ev = [...(b.startEvents || [])]; while (!b.over) ev.push(...step(b)); return ev; };
const vx = run(mk(['chr_vexa'], autoFormation(['sig_vexa', 'imp', 'boar'].map((d) => ({ defId: d, star: 2 })))));
t('vexa kindling burns', vx.some((e) => e.type === 'status' && e.kind === 'burn'));
t('vexa start mana', mk(['pas_vexa']).units[1].mana >= 30);
let gr = { ...newRun(6, 'grimble'), phase: 'planning' };
gr = reducer({ ...gr, phase: 'map' }, { type: 'CHOOSE_NODE', id: availableNodes(gr.map, null)[0].id });
const cheap = gr.shop.findIndex((d) => d && UNIT_BY_ID[d].cost <= 3);
t('grimble free buy price', unitPrice(gr, gr.shop[cheap]) === 0);
const g0 = gr.gold; gr = reducer(gr, { type: 'BUY', slot: cheap }); t('grimble free buy', gr.gold === g0 && gr.freeBuys === 0);
t('grimble flat gold', battleIncome({ ...gr, gold: 0 }, 'win', 'battle', { type: 'win', n: 1 }).lines.some((l) => l.label === 'Shrewd Dealer'));
const gb = run(mk([], autoFormation(['sig_grimble', 'sig_grimble', 'sig_grimble'].map((d) => ({ defId: d, star: 3 })))));
t('grimble gilded bolts', gb.some((e) => e.type === 'relic' && e.name === 'Gilded Bolt'));
const mo = mk(['chr_morrow', 'pas_morrow'], autoFormation(['sig_morrow', 'boar'].map((d) => ({ defId: d, star: 2 }))));
t('morrow start skeletons', mo.units.filter((u) => u.side === 0 && u.defId === 'skeleton').length === 2);
const moe = run(mo); t('morrow summons', moe.filter((e) => e.type === 'summon').length >= 1);
const ka = mk(['pas_kaela', 'chr_kaela']); t('kaela crit stats', ka.units[0].crit >= 0.15 && ka.units[0].critMult >= 1.85 && ka.units[0].firstStrike);
const kae = run(ka); t('kaela first strike crits', kae.some((e) => e.type === 'damage' && e.crit));
let os = newRun(8, 'osric'); os = { ...os, hp: 50 }; const op = reducer(os, { type: 'CHOOSE_NODE', id: availableNodes(os.map, null)[0].id }); t('osric travel heal', op.hp === 54);
// determinism with characters
let same = true; for (const ch of CHARACTERS) { const f = () => runToEnd(createBattle({ player: autoFormation([ch.signature, 'boar', 'imp'].map((d) => ({ defId: d, star: 2 }))), enemy: foes, playerRelics: [ch.passive, ch.relic], seed: 9 })); if (JSON.stringify(f()) !== JSON.stringify(f())) same = false; }
t('deterministic per character', same);
console.log('character checks passed', ok, 'failed', fail);
