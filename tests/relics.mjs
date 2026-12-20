import { createBattle, step, runToEnd } from '../js/logic/combat.js';
import { computeTraits } from '../js/logic/synergy.js';
import { traitOptions } from '../js/logic/relics.js';
import { newRun, reducer } from '../js/logic/run.js';
import { addUnit, boardCap } from '../js/logic/team.js';
import { unitPrice, sellValue } from '../js/logic/shop.js';
import { battleIncome } from '../js/logic/economy.js';
import { makeMerchant } from '../js/logic/nodes.js';
import { autoFormation } from '../js/logic/encounters.js';
let ok = 0, fail = 0; const t = (n, c) => { if (c) ok++; else { fail++; console.log('FAIL', n); } };
const f = (defId, r, c, star = 2) => ({ defId, star, r, c });
const team = autoFormation(['bramble', 'reaver', 'imp', 'grovestalker', 'acolyte', 'shade'].map((d) => ({ defId: d, star: 2 })));
const foes = autoFormation(['boar', 'ghoul', 'hexweaver', 'bonearcher', 'oracle', 'zealot'].map((d) => ({ defId: d, star: 2 })));
const battle = (relics, seed = 1, enemy = foes, player = team) => createBattle({ player, enemy, playerRelics: relics, seed });
const events = (b) => { const all = [...(b.startEvents || [])]; while (!b.over) all.push(...step(b)); return all; };
const mine = (b) => b.units.filter((u) => u.side === 0 && !u.summon);

// --- Synergy ---
const tr = (units, relics) => Object.fromEntries(computeTraits(units, traitOptions(relics)).map((x) => [x.name, x]));
t('motley singletons', tr([{ defId: 'imp' }], ['motley']).Arcanist.tierIndex === 0 && tr([{ defId: 'imp' }], []).Arcanist.tierIndex === -1);
t('prism of many', battle(['prismmany']).units[0].dmgMul > battle([]).units[0].dmgMul);
const five = ['bramble', 'golem', 'boar', 'lantern', 'paladin'].map((d) => ({ defId: d }));
t('pure bloodline +2', tr(five, ['bloodline']).Guardian.count === 7 && tr(five.slice(0,4), ['bloodline']).Guardian.count === 6);
t('blood codex alias (half)', tr([{ defId: 'reaver' }, { defId: 'ghoul' }], ['bloodcodex']).Arcanist?.count === 1 && tr([{ defId: 'reaver' }, { defId: 'ghoul' }, { defId: 'imp' }], ['bloodcodex']).Arcanist.count === 2);
t('feral totem alias (half)', tr([{ defId: 'ashwolf' }, { defId: 'boar' }, { defId: 'badger' }, { defId: 'roc' }], ['feraltotem']).Sylvan?.count === 2);
t('grave lantern alias (half)', tr([{ defId: 'acolyte' }, { defId: 'oracle' }], ['gravelantern']).Undead?.count === 1);
const lone = createBattle({ player: [f('imp', 3, 3)], enemy: [f('boar', 0, 3)], playerRelics: ['lonewolf'], seed: 1 });
t('lone wolf', lone.units[0].dmgMul >= 1.4 && lone.units[0].maxHp > createBattle({ player: [f('imp', 3, 3)], enemy: [f('boar', 0, 3)], seed: 1 }).units[0].maxHp);

// --- Economy ---
let s = { ...newRun(3), relicChoices: null, phase: 'planning', relics: ['princeseal'], gold: 50 };
t('prince seal price', unitPrice(s, 'paladin') === 2 && unitPrice(s, 'imp') === 1);
s = addUnit(s, 'paladin').state; const uid = Object.keys(s.units)[0];
t('prince seal sell', sellValue(s.units[uid], s) === 2);
let sx = { ...newRun(3), relicChoices: null, phase: 'planning', relics: ['satchel'] }; sx = addUnit(sx, 'imp').state; const xp0 = sx.xp; sx = reducer(sx, { type: 'SELL', uid: Object.keys(sx.units).find((k) => sx.units[k].defId === 'imp') });
t('satchel xp', sx.xp === xp0 + 2 || sx.level > 3);
const inc = battleIncome({ ...newRun(3), relics: ['goose'] }, 'win', 'battle', { type: 'win', n: 1 });
t('golden goose', inc.lines.some((l) => l.label.startsWith('Golden Goose') && l.gold === 4));
const tri = battleIncome({ ...newRun(3), relics: ['streaker'] }, 'win', 'battle', { type: 'win', n: 4 });
const triL = battleIncome({ ...newRun(3), relics: ['streaker'] }, 'loss', 'battle', { type: 'loss', n: 4 });
t('conqueror tally', tri.lines.some((l) => l.gold === 6) && !triL.lines.some((l) => l.label.includes('streak')));
const dbl = battleIncome({ ...newRun(3), relics: ['stakes'] }, 'win', 'battle', { type: 'win', n: 1 });
t('double or nothing gold', dbl.total === battleIncome({ ...newRun(3), relics: [] }, 'win', 'battle', { type: 'win', n: 1 }).total * 2);
const mNo = makeMerchant({ ...newRun(3), relics: [] }, 'x'), mYes = makeMerchant({ ...newRun(3), relics: ['favor'] }, 'x');
t('guild favor', mYes.items.filter((i) => i.kind === 'relic').length === mNo.items.filter((i) => i.kind === 'relic').length + 1 && mYes.items.find((i) => i.kind === 'heal').price < mNo.items.find((i) => i.kind === 'heal').price);
// free rerolls and node interest through the reducer
let r = newRun(44); r = { ...r, relicChoices: null, relics: ['loadeddice', 'compound'], gold: 30 };
const { availableNodes } = await import('../js/logic/map.js');
const first = availableNodes(r.map, null)[0]; r = reducer(r, { type: 'CHOOSE_NODE', id: first.id });
const g0 = r.gold; r = reducer(r, { type: 'REROLL' }); r = reducer(r, { type: 'REROLL' }); const g1 = r.gold; r = reducer(r, { type: 'REROLL' });
t('loaded dice', g1 === g0 && r.gold === g0 - 2);
// compound ledger on a non-combat node
let cl = { ...newRun(45), relicChoices: null, relics: ['compound'], gold: 40, phase: 'map' };
const nonCombat = cl.map.nodes.find((n) => n.type === 'treasure');
cl = reducer({ ...cl, position: cl.map.nodes.find((n) => n.next.includes(nonCombat.id)).id }, { type: 'CHOOSE_NODE', id: nonCombat.id });
t('compound ledger', cl.gold === 44);

// --- Abilities ---
const eb = battle(['echostone']); const ee = events(eb);
t('echo stone', ee.some((e) => e.type === 'relic' && e.name === 'Echo Stone'));
const sb = battle(['siphon']); t('mana siphon', sb.units[0].manaRegen >= 5 && sb.units[0].attackMul === 0.8);
const spe = events(battle(['spellblade'])); t('spellblade', spe.some((e) => e.type === 'damage' && e.tag === 'spellblade'));
const ph = battle(['phylactery']); t('phylactery', ph.units[0].maxMana < battle([]).units[0].maxMana);
const gr = battle(['grimoire']); t('glass grimoire', gr.units[0].abilityMul > battle([]).units[0].abilityMul + 0.5 && gr.units[0].maxHp < battle([]).units[0].maxHp);

// --- Summons ---
const be = events(battle(['bell'])); t("necromancer's bell", be.some((e) => e.type === 'summon' && e.relic === "Necromancer's Bell"));
const ci = battle(['circle']); t("conjurer's circle", ci.units.filter((u) => u.side === 0 && u.defId === 'packwolf').length === 2);
const br = battle(['circle', 'broodegg']), bn = battle(['circle']);
t('brood egg', br.units.find((u) => u.defId === 'packwolf').maxHp > bn.units.find((u) => u.defId === 'packwolf').maxHp * 1.6);
const ws = events(battle(['worldseed'])); t('world seed', ws.filter((e) => e.type === 'summon' && e.relic === 'Seed of the World Tree').length >= 1);
const sjB = battle(['souljar'], 2, autoFormation(['imp', 'acolyte', 'sprite', 'shade', 'bonearcher'].map((d) => ({ defId: d, star: 1 }))));
const sj = events(sjB); const jars = sj.filter((e) => e.type === 'summon' && e.relic === 'Soul Jar').length;
t('soul jar (max 3, player side)', jars >= 1 && jars <= 3 && sjB.units.filter((u) => u.defId === 'skeleton').every((u) => u.side === 0));

// --- High risk ---
const ob = battle(['bloodoath']); const oe = events(ob);
t("berserker's oath", ob.units[0].dmgMul >= 1.35 && !oe.some((e) => (e.type === 'heal' || e.type === 'shield') && ob.units[e.id].side === 0));
const slow = autoFormation(['dreadknight', 'treant', 'paladin', 'lantern', 'aurelia'].map((d) => ({ defId: d, star: 3 })));
const db = runToEnd(battle(['doomclock'], 1, slow)); t('doom clock', db.time <= 15000 && db.winner === 'enemy');
const ls = battle(['laststand']); t('last stand field', ls.units[0].lastStand === 1);
const me = events(battle(['martyr'])); t("martyr's covenant", me.some((e) => e.type === 'relic' && e.name === "Martyr's Covenant"));
let so = { ...newRun(5), relics: ['solitary'], level: 6 }; t('crown of solitude cap', boardCap(so) === 3);
so = { ...so, relicChoices: null, phase: 'planning', encounter: { units: [], type: 'battle' } };
for (const d of ['imp', 'boar', 'ghoul', 'reaver']) so = addUnit(so, d).state;
so.board = Object.fromEntries(Object.keys(so.units).map((u, i) => [`0-${i}`, u])); so.bench = so.bench.map(() => null);
t('over-cap start blocked', reducer(so, { type: 'START_BATTLE' }).phase === 'planning');
const sol = battle(['solitary']); t('solitude stats', sol.units[0].dmgMul >= 1.9);
console.log('relic hooks passed', ok, 'failed', fail);
