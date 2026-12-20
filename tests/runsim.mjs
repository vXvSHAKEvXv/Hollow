// Bot plays complete three-act runs through the map, events, merchants, rests and treasure.
import { newRun, reducer, makeBattle, availableNodes } from '../js/logic/run.js';
import { runToEnd, battleSummary } from '../js/logic/combat.js';
import { EVENTS } from '../js/logic/events.js';
import { restOptions } from '../js/logic/nodes.js';
import { UNIT_BY_ID } from '../js/data/units.js';
import { makeRng } from '../js/core/rng.js';
import { boardCount, boardCap } from '../js/logic/team.js';

const strength = (u) => (UNIT_BY_ID[u.defId].signature ? 99 : UNIT_BY_ID[u.defId].cost) * Math.pow(3, u.star - 1);
function plan(s) {
  for (let g = 0; g < 40; g++) {
    if (s.gold >= 34 && s.level < 9 && !s.relics.includes('purse')) { s = reducer(s, { type: 'BUY_XP' }); continue; }
    const reserve = s.stats.floors >= 4 ? 20 : 0;
    const owned = new Set(Object.values(s.units).map((u) => u.defId));
    let idx = -1, best = -1;
    s.shop.forEach((d, i) => { if (!d) return; const c = UNIT_BY_ID[d].cost; if (c > s.gold) return; if (s.gold - c < reserve && !owned.has(d)) return; const sc = (owned.has(d) ? 10 : 0) + c; if (sc > best) { best = sc; idx = i; } });
    if (idx >= 0 && (s.bench.some((x) => x == null) || owned.has(s.shop[idx]))) { const ns = reducer(s, { type: 'BUY', slot: idx }); if (ns.shop[idx] === s.shop[idx]) break; s = ns; continue; }
    break;
  }
  while (s.bench.filter(Boolean).length >= Math.min(7, 9 - Math.max(0, boardCount(s) - boardCap(s)))) { const w = s.bench.filter(Boolean).map((uid) => s.units[uid]).sort((a, b) => strength(a) - strength(b))[0]; s = reducer(s, { type: 'SELL', uid: w.uid }); }
  s = reducer(s, { type: 'AUTO_PLACE' });
  for (let i = 0; i < 10; i++) {
    const bench = s.bench.filter(Boolean).map((uid) => s.units[uid]).sort((a, b) => strength(b) - strength(a));
    const board = Object.entries(s.board).map(([k, uid]) => ({ k, u: s.units[uid] })).sort((a, b) => strength(a.u) - strength(b.u));
    if (!bench.length || !board.length || strength(bench[0]) <= strength(board[0].u)) break;
    const [r, c] = board[0].k.split('-').map(Number);
    s = reducer(s, { type: 'MOVE_UNIT', uid: bench[0].uid, dest: { zone: 'board', r, c } });
  }
  while (s.bench.filter(Boolean).length >= 8) { const w = s.bench.filter(Boolean).map((uid) => s.units[uid]).sort((a, b) => strength(a) - strength(b))[0]; s = reducer(s, { type: 'SELL', uid: w.uid }); }
  return s;
}
const N = +process.argv[2] || 30;
const CHAR = process.argv[3] || 'aldric';
const out = { victory: 0, deathAct: {}, nodeTypes: {}, eventChoices: {}, bosses: {}, bossWins: {}, errors: 0, avgFloors: 0 };
for (let i = 0; i < N; i++) {
  const rng = makeRng(7000 + i);
  let s = newRun(5000 + i, CHAR);
  let guard = 0;
  while (s.phase !== 'victory' && s.phase !== 'defeat' && guard++ < 400) {
    if (s.relicChoices) { s = reducer(s, { type: 'PICK_RELIC', id: rng.pick(s.relicChoices) }); continue; }
    switch (s.phase) {
      case 'map': {
        const opts = availableNodes(s.map, s.position);
        if (!opts.length) throw new Error('dead end on map at ' + s.position);
        const n = rng.pick(opts);
        out.nodeTypes[n.type] = (out.nodeTypes[n.type] || 0) + 1;
        s = reducer(s, { type: 'CHOOSE_NODE', id: n.id });
        if (s.phase === 'map') throw new Error('node did not open');
        break;
      }
      case 'planning': {
        s = plan(s);
        s = reducer(s, { type: 'START_BATTLE' });
        if (s.phase !== 'battle') { (await import('fs')).writeFileSync('tests/stuck.json', JSON.stringify(s)); throw new Error('cannot start battle: ' + s.message?.text); }
        const b = runToEnd(makeBattle(s));
        if (s.encounter.type === 'boss') { out.bosses[s.encounter.bossId] = (out.bosses[s.encounter.bossId] || 0) + 1; if (b.winner === 'player') out.bossWins[s.encounter.bossId] = (out.bossWins[s.encounter.bossId] || 0) + 1; }
        s = reducer(s, { type: 'BATTLE_DONE', summary: battleSummary(b) });
        break;
      }
      case 'reward': s = reducer(s, { type: 'CONTINUE' }); break;
      case 'actReward': s = reducer(s, { type: 'NEXT_ACT' }); break;
      case 'event': {
        if (s.event.result) { s = reducer(s, { type: 'EVENT_DONE' }); break; }
        const ev = EVENTS[s.event.id];
        const ch = ev.choices(s, s.event.ctx).filter((c) => !c.why);
        const c = rng.pick(ch);
        const key = `${s.event.id}:${c.id}`; out.eventChoices[key] = (out.eventChoices[key] || 0) + 1;
        const before = JSON.stringify([s.gold, s.hp]);
        s = reducer(s, { type: 'EVENT_CHOICE', choice: c.id });
        if (!s.event.result) throw new Error('event choice failed ' + key + ' ' + s.message?.text);
        if (!Number.isFinite(s.gold) || !Number.isFinite(s.hp) || s.gold < 0) throw new Error('bad numbers after ' + key);
        break;
      }
      case 'merchant': {
        const it = s.merchant.items.filter((x) => !x.sold && x.price <= s.gold);
        if (it.length && rng.next() < 0.7) s = reducer(s, { type: 'MERCHANT_BUY', idx: rng.pick(it).idx });
        else s = reducer(s, { type: 'MERCHANT_LEAVE' });
        break;
      }
      case 'rest': {
        const o = restOptions(s).filter((x) => !x.why);
        s = reducer(s, { type: 'REST_CHOICE', choice: s.hp < s.maxHp * 0.6 ? 'heal' : rng.pick(o).id });
        break;
      }
      case 'treasure': s = reducer(s, { type: 'TREASURE_PICK', idx: rng.int(s.treasure.chests.length) }); break;
      default: throw new Error('stuck in phase ' + s.phase);
    }
    // invariants
    const seenUid = new Set();
    for (const uid of [...s.bench.filter(Boolean), ...Object.values(s.board)]) { if (seenUid.has(uid) || !s.units[uid]) out.errors++; seenUid.add(uid); }
    if (Object.keys(s.units).length !== seenUid.size) out.errors++;
    if (s.hp > s.maxHp || s.gold < 0) out.errors++;
  }
  out.avgFloors += s.stats.floors / N;
  if (s.phase === 'victory') out.victory++; else out.deathAct[s.act] = (out.deathAct[s.act] || 0) + 1;
}
out.avgFloors = out.avgFloors.toFixed(1);
console.log(JSON.stringify({ ...out, eventChoices: Object.keys(out.eventChoices).length + ' distinct choices used' }, null, 1));
