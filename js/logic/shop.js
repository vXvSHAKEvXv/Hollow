// Shop: rolling offers from the shared pool, buying, selling, rerolling,
// locking and buying experience. Pure functions over run state.
import { UNITS, UNIT_BY_ID, POOL_SIZE } from '../data/units.js';
import { makeRng } from '../core/rng.js';
import { relicFx } from './relics.js';
import { addUnit, canAddUnit, removeUnit, ownedCopies, COPIES } from './team.js';
import { rerollCost, addXp, XP_COST, XP_PER_BUY, MAX_LEVEL } from './economy.js';

// Chance (%) of each cost tier per player level.
export const SHOP_ODDS = {
  1: [100, 0, 0, 0, 0], 2: [100, 0, 0, 0, 0],
  3: [75, 25, 0, 0, 0],
  4: [55, 30, 15, 0, 0],
  5: [45, 33, 20, 2, 0],
  6: [30, 40, 25, 5, 0],
  7: [19, 30, 35, 15, 1],
  8: [15, 20, 35, 25, 5],
  9: [10, 15, 30, 30, 15],
};

export function shopSize(state) {
  return Math.max(3, 5 + (relicFx(state.relics).shopSlots || 0));
}

export function poolRemaining(state, defId) {
  const d = UNIT_BY_ID[defId];
  return Math.max(0, POOL_SIZE[d.cost] - ownedCopies(state, defId));
}

// Units the player already has at 3★ (on the board or the bench). They stop appearing in the shop
// until that 3★ unit is gone.
export function maxedUnits(state) {
  const set = new Set();
  for (const u of Object.values(state.units || {})) if (u.star >= 3) set.add(u.defId);
  return set;
}

// Clears shop offers for units the player has at 3★ (after a combine, an event, or a locked shop).
export function pruneShop(state) {
  if (!state?.shop?.length) return state;
  const maxed = maxedUnits(state);
  if (!maxed.size || !state.shop.some((id) => id && maxed.has(id))) return state;
  return { ...state, shop: state.shop.map((id) => (id && maxed.has(id) ? null : id)) };
}

function rollOne(state, rng, maxed) {
  const odds = SHOP_ODDS[state.level];
  const weight = (u) => (maxed.has(u.id) ? 0 : poolRemaining(state, u.id));
  for (let attempt = 0; attempt < 6; attempt++) {
    const cost = rng.weighted([1, 2, 3, 4, 5], (c) => odds[c - 1]);
    const choice = rng.weighted(UNITS.filter((u) => u.cost === cost), weight);
    if (choice) return choice.id;
  }
  return rng.weighted(UNITS, weight)?.id ?? null;
}

export function rollShop(state) {
  const rng = makeRng(state.rngState);
  const shop = [];
  const maxed = maxedUnits(state);
  for (let i = 0; i < shopSize(state); i++) shop.push(rollOne(state, rng, maxed));
  return { ...state, shop, rngState: rng.state };
}

// Price of a unit in the rotating shop.
export function unitPrice(state, defId) {
  const cost = UNIT_BY_ID[defId].cost;
  if (state?.freeBuys > 0 && cost <= 3) return 0; // Silver Tongue
  return Math.max(1, cost - (relicFx(state?.relics).costDiscount || 0));
}

export function sellValue(unit, state) {
  const cost = UNIT_BY_ID[unit.defId].cost;
  const base = unit.star === 1 ? cost : cost * COPIES[unit.star] - 1;
  return Math.max(0, base - (state ? relicFx(state.relics).costDiscount || 0 : 0));
}

export function buy(state, slot) {
  const defId = state.shop[slot];
  if (!defId) return { error: 'That slot is empty.' };
  const cost = unitPrice(state, defId);
  if (state.gold < cost) return { error: 'Not enough gold.' };
  if (!canAddUnit(state, defId)) return { error: 'Your bench is full. Sell or deploy a unit first.' };
  const shop = state.shop.slice(); shop[slot] = null;
  const freeBuys = cost === 0 && state.freeBuys > 0 ? state.freeBuys - 1 : state.freeBuys || 0;
  const res = addUnit({ ...state, gold: state.gold - cost, shop, freeBuys }, defId);
  if (res.error) return res;
  return { state: { ...res.state, stats: { ...res.state.stats, bought: res.state.stats.bought + 1 } }, upgrades: res.upgrades, uid: res.uid };
}

export function sell(state, uid) {
  const unit = state.units[uid];
  if (!unit) return { error: 'Unit not found.' };
  if (UNIT_BY_ID[unit.defId].signature) return { error: 'Your signature champion cannot be sold.' };
  const value = sellValue(unit, state);
  const fx = relicFx(state.relics);
  let s = { ...removeUnit(state, uid), gold: state.gold + value };
  if (fx.sellXp && !fx.noXp) s = addXp(s, fx.sellXp);
  return { state: s, value };
}

export function reroll(state) {
  const free = (state.freeRerolls || 0) > 0;
  const cost = free ? 0 : rerollCost(state);
  if (state.gold < cost) return { error: 'Not enough gold to reroll.' };
  const s = rollShop({ ...state, gold: state.gold - cost, freeRerolls: free ? state.freeRerolls - 1 : state.freeRerolls || 0, shopRerolls: (state.shopRerolls || 0) + (free ? 0 : 1) });
  return { state: { ...s, stats: { ...s.stats, rerolls: s.stats.rerolls + 1 } } };
}

export function toggleLock(state) {
  return { state: { ...state, shopLocked: !state.shopLocked } };
}

export function buyXp(state) {
  if (relicFx(state.relics).noXp) return { error: 'The Bottomless Purse forbids buying experience.' };
  if (state.level >= MAX_LEVEL) return { error: 'Already at maximum level.' };
  if (state.gold < XP_COST) return { error: 'Not enough gold.' };
  return { state: addXp({ ...state, gold: state.gold - XP_COST }, XP_PER_BUY) };
}
