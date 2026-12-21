// Gold and experience rules.
import { relicFx } from './relics.js';

export const START_GOLD = 10;
export const START_LEVEL = 3;
export const MAX_LEVEL = 9;
export const XP_COST = 4;      // gold
export const XP_PER_BUY = 4;
export const XP_PER_ROUND = 4;
export const XP_TO_LEVEL = { 3: 4, 4: 8, 5: 14, 6: 22, 7: 32, 8: 44 };

// Rerolls start at 2 gold at each new shop and cost 1 more for every paid reroll there.
export const REROLL_BASE = 2;
export function rerollCost(state) {
  return Math.max(0, REROLL_BASE + (state.shopRerolls || 0) - (relicFx(state.relics).rerollDiscount || 0));
}

export function addXp(state, amount) {
  let { level, xp } = state;
  xp += amount;
  while (level < MAX_LEVEL && xp >= XP_TO_LEVEL[level]) {
    xp -= XP_TO_LEVEL[level];
    level += 1;
  }
  if (level >= MAX_LEVEL) xp = 0;
  return { ...state, level, xp };
}

export function interest(gold, cap = 5) {
  return Math.min(cap, Math.floor(gold / 10));
}

export function streakBonus(n) {
  if (n >= 5) return 3;
  if (n >= 4) return 2;
  if (n >= 2) return 1;
  return 0;
}

// Returns the gold breakdown awarded after a battle.
export function battleIncome(state, outcome, encounterType, streak) {
  const fx = relicFx(state.relics);
  const lines = [];
  lines.push({ label: 'Battle stipend', gold: 5 });
  if (outcome === 'win') lines.push({ label: 'Victory', gold: 1 });
  if (outcome === 'win' && encounterType === 'elite') lines.push({ label: 'Elite bounty', gold: 3 });
  const i = interest(state.gold, 5 + (fx.interestCap || 0));
  if (i) lines.push({ label: `Interest (${state.gold} banked)`, gold: i });
  let sb = streakBonus(streak.n);
  if (fx.streakTriple) sb = streak.type === 'win' ? sb * 3 : 0;
  if (sb) lines.push({ label: `${streak.type === 'win' ? 'Win' : 'Loss'} streak ×${streak.n}${fx.streakTriple ? ' (Conqueror\u2019s Tally)' : ''}`, gold: sb });
  if (outcome === 'win' && fx.winGold) lines.push({ label: 'Lucky Coin', gold: fx.winGold });
  if (fx.flatGold) lines.push({ label: 'Shrewd Dealer', gold: fx.flatGold });
  if (fx.emptyBenchGold) {
    const empty = state.bench.filter((x) => x == null).length;
    const g = Math.floor(empty / 2) * fx.emptyBenchGold;
    if (g) lines.push({ label: `Golden Goose (${empty} empty slots)`, gold: g });
  }
  let total = lines.reduce((a, l) => a + l.gold, 0);
  if (fx.doubleStakes && outcome === 'win') { lines.push({ label: 'Double or Nothing', gold: total }); total *= 2; }
  return { lines, total };
}
