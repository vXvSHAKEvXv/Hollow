// Random events. Each event:
//   setup(state, rng)          -> ctx (which unit is involved, rolled odds...)
//   choices(state, ctx)        -> [{ id, label, desc, why? }] (why = disabled reason)
//   resolve(state, ctx, id, rng) -> { state, text, battle? }
// Every choice has a real cost or risk; "leave" is always possible.
import { UNITS, UNIT_BY_ID } from '../data/units.js';
import { RELIC_BY_ID } from '../data/relics.js';
import { addUnit, removeUnit, combineAll, boardUnits } from './team.js';
import { addXp } from './economy.js';
import { sellValue } from './shop.js';
import { rollRelicOfRarity } from './relics.js';

const name = (defId) => UNIT_BY_ID[defId].name;
const stars = (n) => '★'.repeat(n);

export function hurt(state, n) { return { ...state, hp: Math.max(1, state.hp - n) }; }
export function healHp(state, n) { return { ...state, hp: Math.min(state.maxHp, state.hp + n) }; }
export function giveRelic(state, id) {
  if (!id) return { state: { ...state, gold: state.gold + 20 }, text: 'There was nothing left to find, so you took 20 gold instead.' };
  let s = { ...state, relics: [...state.relics, id] };
  const fx = RELIC_BY_ID[id].fx;
  if (fx.shopSlots) s = { ...s, shop: fx.shopSlots > 0 ? [...s.shop, ...Array(fx.shopSlots).fill(null)] : s.shop.slice(0, s.shop.length + fx.shopSlots) };
  if (fx.maxHpLoss) s = { ...s, maxHp: s.maxHp - fx.maxHpLoss, hp: Math.min(s.hp, s.maxHp - fx.maxHpLoss) };
  return { state: s, text: `Gained ${RELIC_BY_ID[id].name}: ${RELIC_BY_ID[id].text}` };
}
// Add a unit at a star level; if the bench is full it is sold on the spot.
export function giveUnit(state, defId, star = 1) {
  const res = addUnit(state, defId);
  if (res.error) {
    const value = UNIT_BY_ID[defId].cost * (star === 2 ? 3 : 1);
    return { state: { ...state, gold: state.gold + value }, text: `Your bench was full, so ${name(defId)} was sold for ${value} gold.` };
  }
  let s = res.state;
  if (star > 1 && s.units[res.uid] && s.units[res.uid].star < star) {
    s = { ...s, units: { ...s.units, [res.uid]: { ...s.units[res.uid], star } } };
    s = combineAll(s, defId).state;
  }
  return { state: s, text: `${name(defId)} ${stars(star)} joined your warband.` };
}
export function addMod(state, mod) { return { ...state, mods: [...(state.mods || []), mod] }; }

const allUnits = (s) => Object.values(s.units).filter((u) => !UNIT_BY_ID[u.defId].signature);
const byValue = (s) => allUnits(s).sort((a, b) => sellValue(b) - sellValue(a) || a.uid.localeCompare(b.uid));
const leave = { id: 'leave', label: 'Leave', desc: 'Walk away. Nothing gained, nothing lost.' };

export const EVENTS = {
  knight: {
    title: 'The Dying Knight', art: 'shield',
    text: 'An Ironbound Paladin lies in the mud beside a dead horse, armor split. "Take my oath," he rasps, "or take my purse. I won\u2019t need either."',
    choices: (s) => [
      { id: 'tend', label: 'Tend his wounds', desc: 'Lose 8 health. He joins you: Ironbound Paladin (Rare, 3 gold).', why: s.hp <= 8 ? 'Not enough health.' : null },
      { id: 'rob', label: 'Take his purse', desc: 'Gain 20 gold. His oath curses you: enemies are 12% stronger for the next 2 battles.' },
      leave,
    ],
    resolve(s, ctx, id) {
      if (id === 'tend') { const r = giveUnit(hurt(s, 8), 'paladin'); return { state: r.state, text: `You bind his wounds and he rises. ${r.text}` }; }
      if (id === 'rob') return { state: addMod({ ...s, gold: s.gold + 20 }, { id: 'oath', label: "Knight's Curse", side: 'enemy', value: 0.12, battles: 2 }), text: 'You take 20 gold. His last words follow you like a shadow.' };
      return { state: s, text: 'You leave him to the crows and the quiet.' };
    },
  },
  shrine: {
    title: 'Shrine of the Hungry God', art: 'chalice',
    text: 'A stone mouth gapes in the hillside, stained dark. Coins and older offerings glitter in its throat.',
    setup: (s, rng) => ({ rare: rollRelicOfRarity(rng, s.relics, ['rare']), common: rollRelicOfRarity(rng, s.relics, ['common']) }),
    choices: (s, c) => [
      { id: 'blood', label: 'Offer blood', desc: `Lose 12 health. Gain a rare relic${c.rare ? `: ${RELIC_BY_ID[c.rare].name}` : ''}.`, why: s.hp <= 12 ? 'Not enough health.' : null },
      { id: 'gold', label: 'Offer 25 gold', desc: `Gain a common relic${c.common ? `: ${RELIC_BY_ID[c.common].name}` : ''}.`, why: s.gold < 25 ? 'Not enough gold.' : null },
      { id: 'loot', label: 'Desecrate it', desc: 'Gain 20 gold. Enemies are 15% stronger for the next 3 battles.' },
      leave,
    ],
    resolve(s, c, id) {
      if (id === 'blood') { const r = giveRelic(hurt(s, 12), c.rare); return { state: r.state, text: `The mouth drinks. ${r.text}` }; }
      if (id === 'gold') { const r = giveRelic({ ...s, gold: s.gold - 25 }, c.common); return { state: r.state, text: `The coins vanish with a sigh. ${r.text}` }; }
      if (id === 'loot') return { state: addMod({ ...s, gold: s.gold + 20 }, { id: 'desecrated', label: 'Desecrated', side: 'enemy', value: 0.15, battles: 3 }), text: 'You pry 20 gold from its teeth. Something below begins to stir.' };
      return { state: s, text: 'You do not feed strange gods.' };
    },
  },
  broker: {
    title: 'The Soul Broker', art: 'scroll',
    text: 'A smiling figure in grey silk unrolls a contract. "I pay handsomely for talent. And I sell it too, sealed and unseen."',
    setup: (s, rng) => ({ uid: byValue(s)[0]?.uid ?? null, sealed: rng.pick(UNITS.filter((u) => u.cost === 3 || u.cost === 4)).id }),
    choices: (s, c) => {
      const u = c.uid && s.units[c.uid];
      return [
        { id: 'sell', label: u ? `Sell ${name(u.defId)} ${stars(u.star)}` : 'Sell your best unit', desc: u ? `Gain ${sellValue(u) * 3} gold (three times its value). It is gone for good.` : 'You have no units.', why: u ? null : 'No units to sell.' },
        { id: 'buy', label: 'Buy a sealed soul (7 gold)', desc: 'Gain a random Rare or Epic unit.', why: s.gold < 7 ? 'Not enough gold.' : null },
        leave,
      ];
    },
    resolve(s, c, id) {
      if (id === 'sell') { const u = s.units[c.uid]; const g = sellValue(u) * 3; return { state: { ...removeUnit(s, c.uid), gold: s.gold + g }, text: `The ink dries. ${name(u.defId)} walks away with the broker. You gain ${g} gold.` }; }
      if (id === 'buy') { const r = giveUnit({ ...s, gold: s.gold - 7 }, c.sealed); return { state: r.state, text: `The seal breaks. ${r.text}` }; }
      return { state: s, text: '"Another time, then."' };
    },
  },
  mirror: {
    title: 'The Mirror Pool', art: 'prism',
    text: 'Still water reflects your warband \u2014 but one reflection keeps moving after you stop.',
    setup: (s, rng) => { const b = boardUnits(s).filter((u) => !UNIT_BY_ID[u.defId].signature); return { uid: b.length ? rng.pick(b).uid : null }; },
    choices: (s, c) => {
      const u = c.uid && s.units[c.uid];
      return [
        { id: 'step', label: u ? `Pull ${name(u.defId)} through` : 'Pull a reflection through', desc: u ? `Lose 10 health. Gain a 1★ copy of ${name(u.defId)} (it may combine).` : 'Field a unit first.', why: !u ? 'No units deployed.' : s.hp <= 10 ? 'Not enough health.' : null },
        { id: 'gaze', label: 'Gaze into the depths', desc: 'Gain 8 experience.' },
        leave,
      ];
    },
    resolve(s, c, id) {
      if (id === 'step') { const u = s.units[c.uid]; const r = giveUnit(hurt(s, 10), u.defId); return { state: r.state, text: `The reflection steps out, dripping. ${r.text}` }; }
      if (id === 'gaze') return { state: addXp(s, 8), text: 'You see a thousand battles. Gained 8 experience.' };
      return { state: s, text: 'You do not trust still water.' };
    },
  },
  dice: {
    title: 'The Dice Hall', art: 'coin',
    text: 'A roadside tavern, loud with dice. A one-eyed dealer waves you to the table. "House pays double. Mostly."',
    setup: (s, rng) => ({ roll1: rng.next(), roll2: rng.next() }),
    choices: (s) => [
      { id: 'small', label: 'Bet 10 gold', desc: '50%: win 20 back. Otherwise lose the stake.', why: s.gold < 10 ? 'Not enough gold.' : null },
      { id: 'all', label: `Bet everything (${s.gold} gold)`, desc: '45%: double it. Otherwise lose it all.', why: s.gold < 10 ? 'Bring at least 10 gold.' : null },
      leave,
    ],
    resolve(s, c, id) {
      if (id === 'small') return c.roll1 < 0.5 ? { state: { ...s, gold: s.gold + 10 }, text: 'Sixes! You walk away 10 gold richer.' } : { state: { ...s, gold: s.gold - 10 }, text: 'Snake eyes. The dealer pockets your 10 gold.' };
      if (id === 'all') return c.roll2 < 0.45 ? { state: { ...s, gold: s.gold * 2 }, text: `The hall roars. You double your purse to ${s.gold * 2} gold.` } : { state: { ...s, gold: 0 }, text: 'The dice turn against you. You leave with empty pockets.' };
      return { state: s, text: 'You keep your gold and your dignity.' };
    },
  },
  yard: {
    title: "Veterans' Yard", art: 'blade',
    text: 'Old soldiers drill recruits behind a broken palisade. They eye your warband with professional interest.',
    setup: (s) => ({ uid: boardUnits(s).filter((u) => u.star === 1).sort((a, b) => UNIT_BY_ID[b.defId].cost - UNIT_BY_ID[a.defId].cost || a.uid.localeCompare(b.uid))[0]?.uid ?? null }),
    choices: (s, c) => {
      const u = c.uid && s.units[c.uid];
      return [
        { id: 'spar', label: u ? `Spar: ${name(u.defId)}` : 'Spar with them', desc: u ? `Lose 15 health. ${name(u.defId)} rises to 2★.` : 'Field a 1★ unit first.', why: !u ? 'No 1★ unit deployed.' : s.hp <= 15 ? 'Not enough health.' : null },
        { id: 'drill', label: 'Pay for drills (12 gold)', desc: 'Gain 10 experience.', why: s.gold < 12 ? 'Not enough gold.' : null },
        leave,
      ];
    },
    resolve(s, c, id) {
      if (id === 'spar') { const u = s.units[c.uid]; let n = hurt(s, 15); n = { ...n, units: { ...n.units, [u.uid]: { ...u, star: 2 } } }; n = combineAll(n, u.defId).state; return { state: n, text: `Bruised but wiser, ${name(u.defId)} is now 2★.` }; }
      if (id === 'drill') return { state: addXp({ ...s, gold: s.gold - 12 }, 10), text: 'Hours of drills. Gained 10 experience.' };
      return { state: s, text: 'You salute and move on.' };
    },
  },
  library: {
    title: 'The Drowned Library', art: 'book',
    text: 'Shelves rise out of black water. Most books are ruined; a few, sealed in wax, are not.',
    choices: (s) => [
      { id: 'study', label: 'Study through the night', desc: 'Lose 6 health to the cold. Gain 12 experience.', why: s.hp <= 6 ? 'Not enough health.' : null },
      { id: 'tome', label: 'Pay a scholar for a tome (15 gold)', desc: s.relics.includes('tome') ? 'You already own the Tome of Insight.' : 'Gain Tome of Insight: +2 experience after each battle.', why: s.relics.includes('tome') ? 'Already owned.' : s.gold < 15 ? 'Not enough gold.' : null },
      leave,
    ],
    resolve(s, c, id) {
      if (id === 'study') return { state: addXp(hurt(s, 6), 12), text: 'By dawn your hands are numb but your mind is sharp. Gained 12 experience.' };
      if (id === 'tome') { const r = giveRelic({ ...s, gold: s.gold - 15 }, 'tome'); return { state: r.state, text: r.text }; }
      return { state: s, text: 'You leave the books to the water.' };
    },
  },
  refugees: {
    title: 'Refugees on the Road', art: 'banner',
    text: 'A column of families flees the burning south. Some of the young ones carry spears and look at you with hope.',
    setup: (s, rng) => ({ recruits: [rng.pick(UNITS.filter((u) => u.cost === 1)).id, rng.pick(UNITS.filter((u) => u.cost === 1)).id] }),
    choices: (s, c) => [
      { id: 'share', label: 'Share your supplies (15 gold)', desc: 'Heal 20 health; their blessing grants +10% damage for the next 3 battles.', why: s.gold < 15 ? 'Not enough gold.' : null },
      { id: 'recruit', label: 'Recruit the able-bodied', desc: `Gain ${name(c.recruits[0])} and ${name(c.recruits[1])} (1★).` },
      { id: 'rob', label: 'Take their valuables', desc: 'Gain 20 gold. Guilt weighs on you: your units deal 10% less damage for the next 3 battles.' },
    ],
    resolve(s, c, id) {
      if (id === 'share') return { state: addMod(healHp({ ...s, gold: s.gold - 15 }, 20), { id: 'blessed', label: 'Refugees\u2019 Blessing', side: 'player', value: 0.1, battles: 3 }), text: 'They weep with thanks. You heal 20 health and fight with their blessing.' };
      if (id === 'recruit') { const a = giveUnit(s, c.recruits[0]); const b = giveUnit(a.state, c.recruits[1]); return { state: b.state, text: `${a.text} ${b.text}` }; }
      return { state: addMod({ ...s, gold: s.gold + 20 }, { id: 'guilt', label: 'Guilt', side: 'player', value: -0.1, battles: 3 }), text: 'You take 20 gold. Nobody in your warband meets your eye.' };
    },
  },
  bonfire: {
    title: 'Bonfire of Ash', art: 'chalice',
    text: 'A pale fire burns without wood. Pilgrims say it trades: give it something you love, and it gives back.',
    setup: (s, rng) => { const all = allUnits(s); const u = all.length ? rng.pick(all) : null; const cost = u ? UNIT_BY_ID[u.defId].cost * u.star : 0; return { uid: u?.uid ?? null, relic: rollRelicOfRarity(rng, s.relics, cost >= 6 ? ['legendary', 'rare'] : cost >= 3 ? ['rare'] : ['common']) }; },
    choices: (s, c) => {
      const u = c.uid && s.units[c.uid];
      return [
        { id: 'burn', label: u ? `Offer ${name(u.defId)} ${stars(u.star)}` : 'Offer a unit', desc: u ? `Lose the unit. Gain ${c.relic ? RELIC_BY_ID[c.relic].name : 'a relic'} \u2014 the more valuable the offering, the rarer the relic.` : 'You have no units.', why: u ? null : 'No units.' },
        { id: 'warm', label: 'Warm yourselves', desc: 'Heal 12 health.' },
        leave,
      ];
    },
    resolve(s, c, id) {
      if (id === 'burn') { const u = s.units[c.uid]; const r = giveRelic(removeUnit(s, c.uid), c.relic); return { state: r.state, text: `${name(u.defId)} walks into the flames without a word. ${r.text}` }; }
      if (id === 'warm') return { state: healHp(s, 12), text: 'The pale fire is warm after all. Healed 12 health.' };
      return { state: s, text: 'You give the fire a wide berth.' };
    },
  },
  caravan: {
    title: 'The Overturned Caravan', art: 'scroll',
    text: 'Wagons lie on their sides, cargo scattered. It is very quiet. Too quiet, perhaps.',
    setup: (s, rng) => ({ roll: rng.next() }),
    choices: () => [
      { id: 'search', label: 'Search the wreckage', desc: '55%: find 20 gold. 45%: the raiders return and you must fight them.' },
      { id: 'survivors', label: 'Look for survivors', desc: 'Gain 12 gold from a grateful driver. Safe.' },
      leave,
    ],
    resolve(s, c, id) {
      if (id === 'search') return c.roll < 0.55 ? { state: { ...s, gold: s.gold + 20 }, text: 'Under a tarp: a strongbox. You gain 20 gold.' } : { state: s, text: 'A horn sounds from the trees. Ambush!', battle: true };
      if (id === 'survivors') return { state: { ...s, gold: s.gold + 12 }, text: 'A shaken driver crawls out and presses 12 gold into your hand.' };
      return { state: s, text: 'You keep to the road.' };
    },
  },
  forge: {
    title: 'The Dwarven Forge', art: 'blade',
    text: 'A dwarf with soot to the elbows looks up from her anvil. "I can make a pair into a set. Or melt down your worst and pour you something better."',
    setup: (s, rng) => {
      const counts = {};
      for (const u of allUnits(s)) if (u.star === 1) counts[u.defId] = (counts[u.defId] || 0) + 1;
      const pair = Object.keys(counts).filter((d) => counts[d] === 2).sort((a, b) => UNIT_BY_ID[b].cost - UNIT_BY_ID[a].cost)[0] || null;
      const worst = allUnits(s).filter((u) => UNIT_BY_ID[u.defId].cost < 5).sort((a, b) => UNIT_BY_ID[a.defId].cost * a.star - UNIT_BY_ID[b.defId].cost * b.star || a.uid.localeCompare(b.uid))[0];
      const into = worst ? rng.pick(UNITS.filter((u) => u.cost === UNIT_BY_ID[worst.defId].cost + 1)).id : null;
      return { pair, worst: worst?.uid ?? null, into };
    },
    choices: (s, c) => {
      const w = c.worst && s.units[c.worst];
      return [
        { id: 'set', label: c.pair ? `Complete the set: ${name(c.pair)} (15 gold)` : 'Complete a set (15 gold)', desc: c.pair ? `Gain a third copy of ${name(c.pair)}, making it 2★.` : 'You need two 1★ copies of the same unit.', why: !c.pair ? 'No pair to complete.' : s.gold < 15 ? 'Not enough gold.' : null },
        { id: 'reforge', label: w ? `Reforge ${name(w.defId)} ${stars(w.star)}` : 'Reforge a unit', desc: w ? `It becomes ${name(c.into)} at the same star level (one rarity higher).` : 'You have no units.', why: w ? null : 'No units.' },
        leave,
      ];
    },
    resolve(s, c, id) {
      if (id === 'set') { const r = giveUnit({ ...s, gold: s.gold - 15 }, c.pair); return { state: r.state, text: `Sparks fly. ${r.text}` }; }
      if (id === 'reforge') { const w = s.units[c.worst]; let n = { ...s, units: { ...s.units, [w.uid]: { ...w, defId: c.into } } }; n = combineAll(n, c.into).state; return { state: n, text: `${name(w.defId)} goes into the crucible; ${name(c.into)} ${stars(w.star)} comes out.` }; }
      return { state: s, text: '"Suit yourself."' };
    },
  },
  seer: {
    title: 'The Blind Seer', art: 'prism',
    text: 'An old woman with bandaged eyes sits at a crossroads. "Everyone wants something. War or wealth?"',
    choices: (s) => [
      { id: 'war', label: 'Blessing of war (10 gold)', desc: 'Your units deal 15% more damage for the next 3 battles.', why: s.gold < 10 ? 'Not enough gold.' : null },
      { id: 'wealth', label: 'Blessing of wealth', desc: 'Gain 20 gold. Lose 8 maximum health permanently.', why: s.maxHp <= 20 ? 'Too frail.' : null },
      leave,
    ],
    resolve(s, c, id) {
      if (id === 'war') return { state: addMod({ ...s, gold: s.gold - 10 }, { id: 'warblessing', label: 'Blessing of War', side: 'player', value: 0.15, battles: 3 }), text: 'She touches each blade in turn. They feel lighter.' };
      if (id === 'wealth') return { state: { ...s, gold: s.gold + 20, maxHp: s.maxHp - 8, hp: Math.min(s.hp, s.maxHp - 8) }, text: 'Gold appears in your purse. You feel a little older.' };
      return { state: s, text: '"Wise, perhaps."' };
    },
  },
};

export const EVENT_IDS = Object.keys(EVENTS);
