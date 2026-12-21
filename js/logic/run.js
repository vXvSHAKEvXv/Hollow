// Run progression: the single reducer that ties map, shop, team, economy,
// relics, events, encounters and combat together. UI dispatches actions.
//
// Phases: map → (planning → battle → reward) | event | merchant | rest | treasure
//         boss victory → actReward → next act's map … act 3 boss → victory
import { newSeed, makeRng, hashSeed } from '../core/rng.js';
import { START_GOLD, START_LEVEL, XP_PER_ROUND, addXp, battleIncome, interest } from './economy.js';
import { rollShop, buy, sell, reroll, toggleLock, buyXp, pruneShop } from './shop.js';
import { BENCH_SIZE, moveUnit, boardUnits, boardCount, boardCap, autoPlace } from './team.js';
import { relicFx, rollRelicChoices, rollBossRelics } from './relics.js';
import { generateEncounter, generateBoss, bossForAct } from './encounters.js';
import { generateMap, availableNodes, nodeById, depthOf, ACTS, FLOORS } from './map.js';
import { EVENTS, EVENT_IDS, giveRelic } from './events.js';
import { makeMerchant, merchantBuy, restChoose, makeTreasure, treasurePick } from './nodes.js';
import { createBattle } from './combat.js';
import { UNIT_BY_ID } from '../data/units.js';
import { CHARACTER_BY_ID } from '../data/characters.js';
import { addUnit } from './team.js';
import { RELIC_BY_ID } from '../data/relics.js';

export const START_HP = 100;
export const SAVE_VERSION = 2;

// Difficulty on the old 1..15 scale from overall map depth (1..27).
// Each battle won makes every later enemy 2% stronger in all stats (2% after the first win, 4% after the second, ...).
export const VICTORY_MOD = 0.02;
export const victoryMod = (state) => VICTORY_MOD * (state.stats?.wins || 0);

export const difficultyOf = (node) => 1 + ((depthOf(node) - 1) * 14) / 26;

// Before a run starts, the player picks a character.
export function selectState(seed = newSeed()) {
  return { version: SAVE_VERSION, phase: 'select', seed };
}

export function newRun(seed = newSeed(), charId = 'aldric') {
  const ch = CHARACTER_BY_ID[charId] || CHARACTER_BY_ID.aldric;
  let s = {
    version: SAVE_VERSION,
    seed, rngState: hashSeed(seed, 'shop'),
    phase: 'map',
    act: 1, map: generateMap(seed, 1), position: null, visited: [], node: null,
    bosses: [1, 2, 3].map((a) => bossForAct(seed, a)),
    character: ch.id,
    hp: ch.maxHp, maxHp: ch.maxHp, gold: ch.startGold, level: START_LEVEL, xp: 0,
    units: {}, bench: Array(BENCH_SIZE).fill(null), board: {}, nextUid: 1,
    shop: [], shopLocked: false,
    relics: [ch.passive, ch.relic],
    relicChoices: null, relicReason: null,
    encounter: null,
    event: null, merchant: null, treasure: null,
    seenEvents: [],
    mods: [],
    streak: { type: 'none', n: 0 },
    lastResult: null, message: null, battleGold: 0,
    stats: { bought: 0, rerolls: 0, wins: 0, losses: 0, damageDealt: 0, floors: 0, elites: 0, events: 0, bosses: 0 },
  };
  // The signature champion starts on the front line (or back row if ranged).
  s = addUnit(s, ch.signature).state;
  s = autoPlace(s);
  s = rollShop(s);
  return s;
}

const msg = (state, text, tone = 'warn') => ({ ...state, message: { text, tone, id: (state.message?.id || 0) + 1 } });

function apply(state, res, okText) {
  if (res.error) return msg(state, res.error);
  let s = res.state;
  if (res.upgrades?.length) {
    const u = s.units[res.upgrades[res.upgrades.length - 1].uid];
    s = msg(s, `${UNIT_BY_ID[u.defId].name} ascended to ${'★'.repeat(u.star)}!`, 'good');
  } else if (okText) s = msg(s, okText, 'info');
  return s;
}

// Active blessings and curses become modifiers on each side.
function modTotals(state) {
  let enemy = 0, player = 0;
  for (const m of state.mods || []) { if (m.side === 'enemy') enemy += m.value; else player += m.value; }
  return { enemy, player };
}

export function battleSetup(state) {
  const { enemy: eMod, player: pMod } = modTotals(state);
  const player = boardUnits(state).map((u) => ({ defId: u.defId, star: u.star, r: u.r, c: u.c }));
  const vMod = victoryMod(state);
  const enemy = state.encounter.units.map((u) => ({ ...u, statMult: (u.statMult || 1) * (1 + eMod), allMult: 1 + vMod }));
  return {
    player, enemy,
    playerRelics: state.relics,
    playerModValue: pMod,
    enemyRelics: state.encounter.relics || [],
    seed: hashSeed(state.seed, 'battle', state.node?.id || 'x', state.stats.wins + state.stats.losses),
  };
}

export function makeBattle(state) {
  const setup = battleSetup(state);
  const b = createBattle(setup);
  // Blessings and curses scale the player's damage directly.
  if (setup.playerModValue) for (const u of b.units) if (u.side === 0) u.dmgMul += setup.playerModValue;
  return b;
}

function lossDamage(state, summary) {
  const survivors = summary.survivors.filter((u) => u.side === 1);
  const starSum = survivors.reduce((a, u) => a + u.star + (UNIT_BY_ID[u.defId].boss ? 6 : 0), 0);
  const base = 3 + Math.floor(difficultyOf(state.node) / 2);
  return summary.winner === 'draw' ? Math.ceil((base + starSum) / 2) : base + starSum;
}

function enterBattle(s, encounter) {
  const fx = relicFx(s.relics);
  let n = { ...s, phase: 'planning', encounter, message: null, freeRerolls: fx.freeRerolls || 0, shopRerolls: 0, freeBuys: fx.freeBuys || 0 };
  if (!n.shopLocked) n = rollShop(n);
  return n;
}

function enterNode(state, node) {
  let s = { ...state, position: node.id, node, visited: [...state.visited, node.id], stats: { ...state.stats, floors: state.stats.floors + 1 } };
  // Compound Ledger: interest on every non-combat stop.
  const fx = relicFx(s.relics);
  if (fx.travelHeal && s.hp < s.maxHp) s = { ...s, hp: Math.min(s.maxHp, s.hp + fx.travelHeal) };
  if (fx.nodeInterest && !['battle', 'elite', 'boss'].includes(node.type)) {
    const i = interest(s.gold, 5 + (fx.interestCap || 0));
    if (i) s = msg({ ...s, gold: s.gold + i }, `Compound Ledger: +${i} gold interest.`, 'good');
  }
  const d = difficultyOf(node);
  switch (node.type) {
    case 'battle': case 'elite':
      return enterBattle(s, generateEncounter(s.seed, node.id, d, node.type));
    case 'boss':
      return enterBattle(s, generateBoss(s.seed, node.act));
    case 'event': {
      const rng = makeRng(hashSeed(s.seed, 'event', node.id));
      const fresh = EVENT_IDS.filter((id) => !s.seenEvents.includes(id));
      const id = rng.pick(fresh.length ? fresh : EVENT_IDS);
      const ev = EVENTS[id];
      const ctx = ev.setup ? ev.setup(s, rng) : {};
      return { ...s, phase: 'event', event: { id, ctx, result: null }, seenEvents: [...s.seenEvents, id], stats: { ...s.stats, events: s.stats.events + 1 } };
    }
    case 'merchant':
      return { ...s, phase: 'merchant', merchant: makeMerchant(s, node.id) };
    case 'rest':
      return { ...s, phase: 'rest' };
    case 'treasure':
      return { ...s, phase: 'treasure', treasure: makeTreasure(s, node.id) };
    default:
      return s;
  }
}

function startAct(state, act) {
  return { ...state, act, map: generateMap(state.seed, act), position: null, node: null, phase: 'map', encounter: null, lastResult: null };
}

// Every action ends by clearing shop offers for units the player already has at 3★.
export function reducer(state, action) {
  return pruneShop(runReducer(state, action));
}

function runReducer(state, action) {
  const planning = state.phase === 'planning' && !state.relicChoices;
  switch (action.type) {
    case 'NEW_RUN':
      return selectState(action.seed);
    case 'START_RUN':
      if (state.phase !== 'select') return state;
      return newRun(state.seed, action.charId);
    case 'DISMISS_MESSAGE':
      return { ...state, message: null };

    // ---- map ----
    case 'CHOOSE_NODE': {
      if (state.phase !== 'map' || state.relicChoices) return state;
      const node = availableNodes(state.map, state.position).find((n) => n.id === action.id);
      if (!node) return msg(state, 'You cannot reach that place from here.');
      return enterNode(state, node);
    }

    // ---- planning (shop & formation) ----
    case 'BUY':
      if (!planning) return state;
      return apply(state, buy(state, action.slot));
    case 'SELL': {
      if (!planning) return state;
      const res = sell(state, action.uid);
      return apply(state, res, res.value != null ? `Sold for ${res.value} gold.` : null);
    }
    case 'REROLL':
      if (!planning) return state;
      return apply(state, reroll(state));
    case 'TOGGLE_LOCK':
      if (!planning) return state;
      return apply(state, toggleLock(state));
    case 'BUY_XP': {
      if (!planning) return state;
      const before = state.level;
      const res = buyXp(state);
      return apply(state, res, res.state && res.state.level > before ? `Reached level ${res.state.level} — you can field more units.` : null);
    }
    case 'MOVE_UNIT':
      if (!planning) return state;
      return apply(state, moveUnit(state, action.uid, action.dest));
    case 'AUTO_PLACE':
      if (!planning) return state;
      return { ...autoPlace(state), message: null };

    case 'PICK_RELIC': {
      if (!state.relicChoices || !state.relicChoices.includes(action.id)) return state;
      const r = giveRelic({ ...state, relicChoices: null, relicReason: null }, action.id);
      return msg(r.state, `Claimed ${RELIC_BY_ID[action.id].name}.`, 'good');
    }
    case 'SKIP_RELIC': {
      if (!state.relicChoices || state.relicReason === 'start') return state;
      return { ...state, relicChoices: null, relicReason: null, gold: state.gold + 10, message: { text: 'You leave the relics and take 10 gold.', tone: 'info', id: (state.message?.id || 0) + 1 } };
    }

    // ---- combat ----
    case 'START_BATTLE': {
      if (!planning) return state;
      if (boardCount(state) === 0) return msg(state, 'Deploy at least one unit to the battlefield first.');
      if (boardCount(state) > boardCap(state)) return msg(state, `Too many units deployed: you may field ${boardCap(state)}. Bench or sell the extras.`);
      const bonus = relicFx(state.relics).battleGold || 0;
      return { ...state, phase: 'battle', gold: state.gold + bonus, battleGold: bonus, message: null };
    }
    case 'BATTLE_DONE': {
      if (state.phase !== 'battle') return state;
      const summary = action.summary;
      const type = state.encounter.type;
      const outcome = summary.winner === 'player' ? 'win' : 'loss';
      const streak = state.streak.type === outcome ? { type: outcome, n: state.streak.n + 1 } : { type: outcome, n: 1 };
      const income = battleIncome(state, outcome, type, streak);
      if (summary.bonusGold) { income.lines.push({ label: 'Gilded Bolts', gold: summary.bonusGold }); income.total += summary.bonusGold; }
      const fx = relicFx(state.relics);
      const dmg = outcome === 'loss' ? lossDamage(state, summary) * (fx.doubleStakes ? 2 : 1) : 0;
      const drain = fx.hpDrain || 0;
      const hp = Math.max(0, state.hp - dmg - drain);
      const xpGain = XP_PER_ROUND + (fx.bonusXp || 0);
      let s = { ...state, gold: state.gold + income.total, hp, streak };
      if (!fx.noXp) s = addXp(s, xpGain);
      const dealt = summary.units.filter((u) => u.side === 0).reduce((a, u) => a + u.dmgDealt, 0);
      s.stats = {
        ...s.stats,
        wins: s.stats.wins + (outcome === 'win' ? 1 : 0),
        losses: s.stats.losses + (outcome === 'loss' ? 1 : 0),
        damageDealt: s.stats.damageDealt + dealt,
        elites: s.stats.elites + (outcome === 'win' && type === 'elite' ? 1 : 0),
        bosses: s.stats.bosses + (outcome === 'win' && type === 'boss' ? 1 : 0),
      };
      // Blessings and curses count down per battle.
      s.mods = (s.mods || []).map((m) => ({ ...m, battles: m.battles - 1 })).filter((m) => m.battles > 0);
      let relicChoices = null, relicReason = null, phase = 'reward';
      if (outcome === 'win' && type === 'elite') {
        relicChoices = rollRelicChoices(makeRng(hashSeed(state.seed, 'relic', state.node.id)), state.relics, 3);
        relicReason = 'elite';
      }
      if (hp <= 0 || (outcome === 'loss' && type === 'boss')) phase = 'defeat';
      else if (outcome === 'win' && type === 'boss') {
        if (state.act >= ACTS) phase = 'victory';
        else {
          phase = 'actReward';
          relicChoices = rollBossRelics(makeRng(hashSeed(state.seed, 'bossrelic', state.act)), state.relics, 3);
          relicReason = 'boss';
          const heal = Math.round(s.maxHp * 0.3);
          s.hp = Math.min(s.maxHp, s.hp + heal);
          s.actHeal = heal;
        }
      }
      return {
        ...s, phase, relicChoices, relicReason,
        lastResult: { outcome, draw: summary.winner === 'draw', income, damage: dmg, drain, xpGain: fx.noXp ? 0 : xpGain, levelBefore: state.level, summary, encounterName: state.encounter.name, type, battleGold: state.battleGold },
      };
    }
    case 'CONTINUE': {
      if (state.phase !== 'reward' || state.relicChoices) return state;
      return { ...state, phase: 'map', encounter: null, lastResult: null, message: null, battleGold: 0 };
    }
    case 'NEXT_ACT': {
      if (state.phase !== 'actReward' || state.relicChoices) return state;
      // Signature champions grow with the run: 2★ in Act II, 3★ in Act III.
      const act = state.act + 1;
      const units = Object.fromEntries(Object.entries(state.units).map(([k, u]) => [k, UNIT_BY_ID[u.defId].signature ? { ...u, star: Math.max(u.star, act) } : u]));
      const sig = Object.values(units).find((u) => UNIT_BY_ID[u.defId].signature);
      let s = startAct({ ...state, units, actHeal: 0 }, act);
      if (sig) s = msg(s, `${UNIT_BY_ID[sig.defId].name} grows stronger: now ${'★'.repeat(sig.star)}.`, 'good');
      return s;
    }

    // ---- events ----
    case 'EVENT_CHOICE': {
      if (state.phase !== 'event' || state.event.result) return state;
      const ev = EVENTS[state.event.id];
      const opt = ev.choices(state, state.event.ctx).find((c) => c.id === action.choice);
      if (!opt || opt.why) return msg(state, opt?.why || 'Not possible.');
      const rng = makeRng(hashSeed(state.seed, 'eventroll', state.node.id));
      const res = ev.resolve(state, state.event.ctx, action.choice, rng);
      return { ...res.state, phase: 'event', event: { ...state.event, result: { text: res.text, choice: opt.label, battle: !!res.battle } } };
    }
    case 'EVENT_DONE': {
      if (state.phase !== 'event' || !state.event.result) return state;
      if (state.event.result.battle) {
        const node = state.node;
        return enterBattle({ ...state, event: null }, { ...generateEncounter(state.seed, `${node.id}-ambush`, difficultyOf(node), 'battle'), name: 'Caravan Raiders', subtitle: 'They were waiting for you' });
      }
      return { ...state, phase: 'map', event: null };
    }

    // ---- merchant ----
    case 'MERCHANT_BUY': {
      if (state.phase !== 'merchant') return state;
      const res = merchantBuy(state, action.idx);
      if (res.error) return msg(state, res.error);
      return msg(res.state, res.text, 'good');
    }
    case 'MERCHANT_LEAVE':
      if (state.phase !== 'merchant') return state;
      return { ...state, phase: 'map', merchant: null };

    // ---- rest ----
    case 'REST_CHOICE': {
      if (state.phase !== 'rest') return state;
      const res = restChoose(state, action.choice);
      if (res.error) return msg(state, res.error);
      return msg({ ...res.state, phase: 'map' }, res.text, 'good');
    }

    // ---- treasure ----
    case 'TREASURE_PICK': {
      if (state.phase !== 'treasure') return state;
      const res = treasurePick(state, action.idx);
      if (res.error) return msg(state, res.error);
      return msg({ ...res.state, phase: 'map', treasure: null }, res.text, 'good');
    }
    default:
      return state;
  }
}

export { FLOORS, ACTS, nodeById, availableNodes };
