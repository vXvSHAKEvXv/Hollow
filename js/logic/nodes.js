// Non-combat map nodes: merchant, rest site and treasure.
import { UNITS, UNIT_BY_ID } from '../data/units.js';
import { RELIC_BY_ID } from '../data/relics.js';
import { makeRng, hashSeed } from '../core/rng.js';
import { rollRelicOfRarity, relicFx } from './relics.js';
import { boardUnits } from './team.js';
import { addXp } from './economy.js';
import { giveRelic, giveUnit, healHp } from './events.js';

export const RELIC_PRICE = { common: 14, rare: 22, legendary: 34 };

// ---------- merchant ----------
export function makeMerchant(state, nodeId) {
  const rng = makeRng(hashSeed(state.seed, 'merchant', nodeId));
  const owned = [...state.relics];
  const relics = [];
  for (const rarities of [['common'], ['common', 'rare'], ['rare', 'legendary']]) {
    const id = rollRelicOfRarity(rng, [...owned, ...relics], rarities);
    if (id) relics.push(id);
  }
  const maxCost = Math.min(4, state.act + 1);
  const units = [];
  for (let i = 0; i < 3; i++) {
    const pool = UNITS.filter((u) => u.cost <= maxCost && u.cost >= Math.max(1, maxCost - 2) && !units.some((x) => x.defId === u.id));
    units.push(rng.pick(pool).id);
  }
  const fx = relicFx(state.relics);
  if (fx.merchantDiscount) { const extra = rollRelicOfRarity(rng, [...owned, ...relics], ['common', 'rare', 'legendary']); if (extra) relics.push(extra); }
  const price = (p) => Math.max(1, Math.round(p * (1 - (fx.merchantDiscount || 0))));
  const items = [
    ...relics.map((id) => ({ kind: 'relic', id, price: price(RELIC_PRICE[RELIC_BY_ID[id].rarity]) })),
    ...units.map((defId) => ({ kind: 'unit', defId, star: 2, price: price(UNIT_BY_ID[defId].cost * 3 + 1) })),
    { kind: 'heal', amount: 25, price: price(9), label: 'Healing draught', text: 'Restore 25 health.' },
    { kind: 'xp', amount: 8, price: price(7), label: 'Battle manual', text: 'Gain 8 experience.' },
  ];
  return { nodeId, items: items.map((it, i) => ({ ...it, idx: i, sold: false })) };
}

export function merchantBuy(state, idx) {
  const m = state.merchant;
  const it = m?.items[idx];
  if (!it || it.sold) return { error: 'Already sold.' };
  if (state.gold < it.price) return { error: 'Not enough gold.' };
  if (it.kind === 'xp' && state.relics.includes('purse')) return { error: 'The Bottomless Purse forbids buying experience.' };
  let s = { ...state, gold: state.gold - it.price };
  let text;
  if (it.kind === 'relic') ({ state: s, text } = giveRelic(s, it.id));
  else if (it.kind === 'unit') ({ state: s, text } = giveUnit(s, it.defId, it.star));
  else if (it.kind === 'heal') { s = healHp(s, it.amount); text = `Healed ${it.amount} health.`; }
  else if (it.kind === 'xp') { s = addXp(s, it.amount); text = `Gained ${it.amount} experience.`; }
  const items = m.items.map((x) => (x.idx === idx ? { ...x, sold: true } : x));
  return { state: { ...s, merchant: { ...m, items } }, text };
}

// ---------- rest site ----------
export function restOptions(state) {
  const board = boardUnits(state);
  const seen = new Set();
  const recruits = board.filter((u) => !UNIT_BY_ID[u.defId].signature).sort((a, b) => UNIT_BY_ID[b.defId].cost - UNIT_BY_ID[a.defId].cost || a.uid.localeCompare(b.uid))
    .filter((u) => u.star < 3 && !seen.has(u.defId) && seen.add(u.defId)).slice(0, 3);
  const heal = Math.round(state.maxHp * 0.3);
  return [
    { id: 'heal', label: 'Rest', desc: `Heal ${heal} health (30% of your maximum).`, why: state.hp >= state.maxHp ? 'Already at full health.' : null },
    { id: 'train', label: 'Train', desc: 'Gain 10 experience toward your next level.', why: state.relics.includes('purse') ? 'The Bottomless Purse forbids it.' : null },
    ...recruits.map((u) => ({ id: `recruit:${u.uid}`, label: `Recruit: ${UNIT_BY_ID[u.defId].name}`, desc: `Gain a free 1★ copy of ${UNIT_BY_ID[u.defId].name}. Three copies combine into a stronger unit.`, defId: u.defId })),
  ];
}

export function restChoose(state, id) {
  const opt = restOptions(state).find((o) => o.id === id);
  if (!opt || opt.why) return { error: opt?.why || 'Not available.' };
  if (id === 'heal') { const amt = Math.round(state.maxHp * 0.3); return { state: healHp(state, amt), text: `You rest by the fire and heal ${Math.min(amt, state.maxHp - state.hp)} health.` }; }
  if (id === 'train') return { state: addXp(state, 10), text: 'You drill until dusk. Gained 10 experience.' };
  const r = giveUnit(state, opt.defId);
  return { state: r.state, text: r.text };
}

// ---------- treasure ----------
export function makeTreasure(state, nodeId) {
  const rng = makeRng(hashSeed(state.seed, 'treasure', nodeId));
  const relic = rollRelicOfRarity(rng, state.relics, state.act >= 2 ? ['rare', 'legendary'] : ['common', 'rare']);
  const gold = Math.min(20, 14 + state.act * 2 + rng.int(3)); // strongbox: 16-18 in act 1, up to 20 later
  const recruitCost = Math.min(5, state.act + 2);
  const recruit = rng.pick(UNITS.filter((u) => u.cost === recruitCost)).id;
  return {
    nodeId,
    chests: [
      relic ? { kind: 'relic', id: relic, label: 'Reliquary', text: `${RELIC_BY_ID[relic].name}: ${RELIC_BY_ID[relic].text}` } : null,
      { kind: 'gold', amount: gold, label: 'Strongbox', text: `${gold} gold.` },
      { kind: 'unit', defId: recruit, label: 'Sealed contract', text: `${UNIT_BY_ID[recruit].name}, a ${['', 'Common', 'Uncommon', 'Rare', 'Epic', 'Legendary'][recruitCost]} unit, joins you.` },
    ].filter(Boolean),
  };
}

export function treasurePick(state, idx) {
  const c = state.treasure?.chests[idx];
  if (!c) return { error: 'No such chest.' };
  if (c.kind === 'relic') return giveRelic(state, c.id);
  if (c.kind === 'gold') return { state: { ...state, gold: state.gold + c.amount }, text: `You gain ${c.amount} gold.` };
  return giveUnit(state, c.defId);
}
