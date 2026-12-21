// Deterministic auto-battle simulator.
//
// createBattle() builds plain battle state from two formations and a seed;
// step() advances it by one fixed 100 ms tick and returns the events that
// happened. Identical inputs always produce the identical battle.
//
// Positioning rules (all applied in dealDamage / chooseTarget / AI):
//   • Frontline units engage the nearest enemy, preferring foes already in reach.
//   • Backline (ranged) units shoot the nearest enemy in range; with an enemy
//     adjacent they deal 25% less attack damage and try to step away.
//   • Assassins dive the enemy backline, preferring ranged units.
//   • Guardians peel: they go after enemies threatening allied backliners.
//   • A unit adjacent to an allied Guardian is Guarded: −15% damage taken.
//   • Melee hits from behind the target are Flanks: +25% damage.
//   • Ranged attacks and many abilities are projectiles with real travel time;
//     telegraphed abilities hit tiles, so units can walk out of them.
import { UNIT_BY_ID, unitStats, unitRole, manaRegen, ABILITIES } from '../data/units.js';
import { makeRng } from '../core/rng.js';
import { activeTierMap } from './synergy.js';
import { relicFx, traitOptions } from './relics.js';
import { castAbility, resolvePending } from './abilities.js';

export const GRID_ROWS = 8;
export const GRID_COLS = 7;
export const TICK_MS = 100;
export const MAX_TIME_MS = 60000;
export const MOVE_MS = 450;
export const PROJECTILE_MS_PER_TILE = 90;
const BASE_CRIT = 0.05;
const CRIT_MULT = 1.5;
const MANA_PER_ATTACK = 10;
const MANA_LOCK_MS = 1000;
const DOT_TICK_MS = 500;
const KITE_CD_MS = 2500;
export const FLANK_BONUS = 0.3;
export const GUARD_REDUCTION = 0.2;
export const PRESSURE_PENALTY = 0.35;
export const OVERTIME_MS = 40000; // after this, all damage ramps up to force a result

export const DIRS = [[-1, 0], [1, 0], [0, -1], [0, 1], [-1, -1], [-1, 1], [1, -1], [1, 1]];
export const dist = (a, b) => Math.max(Math.abs(a.r - b.r), Math.abs(a.c - b.c));
export const inBounds = (r, c) => r >= 0 && r < GRID_ROWS && c >= 0 && c < GRID_COLS;

// side 0 = player (bottom half), side 1 = enemy (top half). Formation rows
// use 0 as the front line for both sides.
export function toGrid(side, r, c) {
  return side === 0 ? { r: 4 + r, c } : { r: 3 - r, c };
}

function buildSide(formation, relicIds) {
  const fx = relicFx(relicIds);
  const opts = traitOptions(relicIds);
  const tiers = activeTierMap(formation, opts);
  return { tiers, fx, aliases: opts.aliases, activeCount: Object.keys(tiers).length };
}

export function makeUnit(id, side, f, sideInfo, enemyInfo, extra = {}) {
  const def = UNIT_BY_ID[f.defId];
  const st = unitStats(f.defId, f.star);
  const mult = f.statMult || 1;
  const { tiers, fx } = sideInfo;
  // Trait-borrowing relics make a unit count as (and benefit as) another trait.
  const aliases = sideInfo.aliases || {};
  const has = (t) => def.traits.includes(t) || def.traits.some((x) => aliases[x] === t);

  let maxHp = st.hp * mult, ad = st.ad * mult, as = st.as, armor = st.armor, mr = st.mr;
  // Campaign victories: every enemy stat grows by the same factor.
  const all = f.allMult || 1;
  if (all !== 1) { maxHp *= all; ad *= all; as *= all; armor *= all; mr *= all; }
  let crit = BASE_CRIT, critMult = CRIT_MULT, dmgMul = 1, abilityMul = 1, lifesteal = 0, regen = 0, shieldPct = 0, leaper = false;

  if (tiers.Guardian) { armor += tiers.Guardian.armor; mr += tiers.Guardian.armor; }
  if (tiers.Arcanist) abilityMul += tiers.Arcanist.abilityDmg;
  if (tiers.Assassin && has('Assassin')) { crit += tiers.Assassin.crit; critMult += tiers.Assassin.critDmg || 0; leaper = true; }
  if (tiers.Ranger && has('Ranger')) as *= 1 + tiers.Ranger.as;
  let manaBonus = 0;
  if (tiers.Mystic) { regen += tiers.Mystic.regen; manaBonus += tiers.Mystic.mana || 0; }
  if (tiers.Berserker && has('Berserker')) { ad *= 1 + tiers.Berserker.ad; lifesteal += tiers.Berserker.lifesteal; }
  if (tiers.Beast && has('Beast')) as *= 1 + tiers.Beast.as;
  if (tiers.Infernal && has('Infernal')) dmgMul += tiers.Infernal.dmg;
  let growth = 0;
  if (tiers.Sylvan && has('Sylvan')) { maxHp *= 1 + tiers.Sylvan.hp; growth = tiers.Sylvan.growth || 0; }
  let shieldDmg = 0;
  if (tiers.Celestial) { shieldPct += tiers.Celestial.shield; shieldDmg = tiers.Celestial.dmg || 0; }
  if (enemyInfo.tiers.Undead) {
    armor = Math.max(0, armor - enemyInfo.tiers.Undead.shred);
    mr = Math.max(0, mr - enemyInfo.tiers.Undead.shred);
  }
  if (fx.as) as *= 1 + fx.as;
  if (fx.dmg) dmgMul += fx.dmg;
  if (fx.hp) maxHp *= 1 + fx.hp;
  if (fx.armor) { armor += fx.armor; mr += fx.armor; }
  if (fx.lifesteal) lifesteal += fx.lifesteal;
  if (fx.abilityDmg) abilityMul += fx.abilityDmg;
  if (fx.perTraitDmg) dmgMul += fx.perTraitDmg * (sideInfo.activeCount || 0);
  // Lone Wolf: units whose traits are all inactive.
  if (fx.loner && !def.traits.some((t) => tiers[t])) { dmgMul += 0.4; maxHp *= 1.3; }
  if (def.signature && fx.sigHp) maxHp *= 1 + fx.sigHp;
  if (fx.critAll) crit += fx.critAll;
  if (fx.critDmgAll) critMult += fx.critDmgAll;
  if (def.summon && fx.summonBuff) { maxHp *= 1 + fx.summonBuff; ad *= 1 + fx.summonBuff; }
  if (fx.noHeal) { regen = 0; shieldPct = 0; }
  const maxMana = st.mana >= 500 ? st.mana : Math.round(st.mana * (1 - (fx.manaCost || 0)));

  maxHp = Math.round(maxHp);
  const pos = extra.pos || toGrid(side, f.r, f.c);
  return {
    id, side, defId: f.defId, name: def.name, star: f.star, boss: !!def.boss, summon: !!def.summon,
    traits: def.traits, role: unitRole(f.defId), isGuardian: has('Guardian'),
    ability: def.ability, abilityValue: st.abilityValue * mult,
    r: pos.r, c: pos.c,
    maxHp, hp: maxHp, ad: Math.round(ad), baseAs: Math.min(3, as), range: st.range,
    armor, mr, crit, critMult, dmgMul, abilityMul, lifesteal, regen,
    shieldDmg, growth, growthStacks: 0, executeBonus: fx.execute || 0, thorns: fx.thorns || 0, manaGainMul: 1 + (fx.manaGain || 0),
    manaRegen: manaRegen(f.defId) + manaBonus + (st.mana < 500 ? fx.manaRegenAll || 0 : 0),
    attackMul: 1 - (fx.attackPenalty || 0), firstStrike: !!fx.firstStrike, signature: !!def.signature, spellblade: fx.spellblade || 0, lastStand: fx.lastStand || 0, noHeal: !!fx.noHeal,
    mana: Math.min(maxMana, st.startMana + (fx.startMana || 0)), maxMana,
    shield: Math.round(maxHp * shieldPct),
    leaper, leapt: false,
    alive: true, targetId: null,
    atkCd: 300 + (id % 4) * 60, moveCd: 0, kiteCd: 0, castCd: 0, manaLock: 0, stun: 0,
    casting: null, effects: [],
    dmgDealt: 0, dmgTaken: 0, healed: 0, casts: 0,
    ...extra.fields,
  };
}

export function createBattle({ player, enemy, playerRelics = [], enemyRelics = [], seed }) {
  const sides = [buildSide(player, playerRelics), buildSide(enemy, enemyRelics)];
  const units = [];
  let id = 0;
  for (const f of player) units.push(makeUnit(id++, 0, f, sides[0], sides[1]));
  for (const f of enemy) units.push(makeUnit(id++, 1, f, sides[1], sides[0]));
  const battle = {
    seed, rngState: seed >>> 0, time: 0, tick: 0,
    units, sides, projectiles: [], pending: [], zones: [], nextFx: 1,
    over: false, winner: null,
    phoenix: [sides[0].fx.phoenix ? 1 : 0, sides[1].fx.phoenix ? 1 : 0],
    killRise: [sides[0].fx.killRise || 0, sides[1].fx.killRise || 0],
    kills: [0, 0], bonusGold: [0, 0],
    doom: [sides[0].fx.doomClock || 0, sides[1].fx.doomClock || 0],
  };
  battle.startEvents = applyBattleStart(battle);
  return battle;
}

// The free tile nearest the middle of a side's own front line.
function ownFrontCell(b, side) {
  const rows = side === 0 ? [4, 5, 6, 7] : [3, 2, 1, 0];
  for (const r of rows) for (const c of [3, 2, 4, 1, 5, 0, 6]) if (!occupiedBy(b, r, c)) return { r, c };
  return null;
}

// Relic effects that act when the battle begins.
export function applyBattleStart(b) {
  const ev = [];
  for (const side of [0, 1]) {
    const fx = b.sides[side].fx;
    if (fx.startWolves) {
      const anchor = alive(b, side)[0];
      for (let i = 0; i < fx.startWolves && anchor; i++) {
        const cell = ownFrontCell(b, side);
        if (cell) api.summon(b, anchor, 'packwolf', cell, ev, { relic: "Conjurer's Circle" });
      }
    }
    if (fx.startSkeletons) {
      const anchor = alive(b, side)[0];
      for (let i = 0; i < fx.startSkeletons && anchor; i++) {
        const cell = ownFrontCell(b, side);
        if (cell) api.summon(b, anchor, 'skeleton', cell, ev, { relic: "Gravecaller's Lantern", star: 1 });
      }
    }
    if (fx.sigTaunt) {
      const sig = alive(b, side).find((u) => u.signature);
      if (sig) {
        let n = 0;
        for (const f of alive(b, 1 - side)) if (dist(f, sig) <= 3) { addEffect(b, f, 'taunt', fx.sigTaunt, 0, sig.id, ev); n++; }
        if (n) ev.push({ type: 'relic', side, name: "Warden's Standard", text: `${sig.name} draws ${n} enem${n === 1 ? 'y' : 'ies'} to him` });
      }
    }
  }
  return ev;
}

// ---------- queries ----------
export const alive = (b, side) => b.units.filter((u) => u.alive && (side == null || u.side === side));
export const occupiedBy = (b, r, c) => b.units.find((u) => u.alive && u.r === r && u.c === c);
export const neighbours = (b, cell, side) => alive(b, side).filter((x) => dist(x, cell) === 1);
export const hasEffect = (u, kind) => u.effects.some((e) => e.kind === kind);
const effectSum = (u, kind) => u.effects.reduce((a, e) => a + (e.kind === kind ? e.value : 0), 0);
// "Depth" within its own half: higher = further back.
export const depth = (u) => (u.side === 0 ? u.r : GRID_ROWS - 1 - u.r);
// Is `a` standing behind `t` (from t's point of view)?
export const isBehind = (a, t) => (t.side === 0 ? a.r > t.r : a.r < t.r);
export const isGuarded = (b, u) => b.units.some((g) => g.alive && g.isGuardian && g.side === u.side && g !== u && dist(g, u) === 1);
const enemyAdjacent = (b, u) => b.units.some((e) => e.alive && e.side !== u.side && dist(e, u) === 1);

function currentAs(u) {
  return Math.min(3.5, u.baseAs * (1 + effectSum(u, 'haste')));
}

export function freeCellNear(b, cell, prefer) {
  const cands = [];
  for (const [dr, dc] of DIRS) {
    const r = cell.r + dr, c = cell.c + dc;
    if (inBounds(r, c) && !occupiedBy(b, r, c)) cands.push({ r, c });
  }
  if (!cands.length) return null;
  if (prefer) cands.sort((a, d) => dist(a, prefer) - dist(d, prefer) || a.r - d.r || a.c - d.c);
  return cands[0];
}

// ---------- targeting ----------
function chooseTarget(b, u) {
  const foes = alive(b, 1 - u.side).filter((f) => !hasEffect(f, 'stealth'));
  if (!foes.length) return null;
  const taunt = u.effects.find((e) => e.kind === 'taunt');
  if (taunt) {
    const t = b.units[taunt.src];
    if (t && t.alive) return t;
  }
  const cur = u.targetId != null ? b.units[u.targetId] : null;
  const near = (list) => list.slice().sort((a, c) => (dist(u, a) - dist(u, c)) || (a.hp / a.maxHp - c.hp / c.maxHp) || (a.id - c.id))[0];

  if (u.role === 'assassin') {
    if (cur && cur.alive && !hasEffect(cur, 'stealth')) return cur;
    // Deepest enemies first, ranged before melee, then nearest.
    return foes.slice().sort((a, c) => (depth(c) - depth(a)) || ((c.range > 1) - (a.range > 1)) || (dist(u, a) - dist(u, c)) || a.id - c.id)[0];
  }
  if (u.isGuardian) {
    // Peel for allied backliners within reach.
    const threats = foes.filter((f) => dist(u, f) <= 3 && b.units.some((a) => a.alive && a.side === u.side && a.role === 'back' && dist(a, f) === 1));
    if (threats.length) return near(threats);
  }
  const inRange = foes.filter((f) => dist(u, f) <= u.range);
  const curOk = cur && cur.alive && !hasEffect(cur, 'stealth');
  if (curOk && dist(u, cur) <= u.range) return cur;
  if (inRange.length) return near(inRange);
  if (curOk) return cur;
  return near(foes);
}

// Breadth-first search for the first step toward any tile within range of the target.
export function nextStep(b, u, target, range = u.range) {
  const key = (r, c) => r * GRID_COLS + c;
  const blocked = new Set(alive(b).filter((x) => x !== u).map((x) => key(x.r, x.c)));
  const start = key(u.r, u.c);
  const prev = new Map([[start, -1]]);
  const queue = [[u.r, u.c]];
  for (let qi = 0; qi < queue.length; qi++) {
    const [r, c] = queue[qi];
    if (Math.max(Math.abs(r - target.r), Math.abs(c - target.c)) <= range && key(r, c) !== start) {
      let k = key(r, c);
      while (prev.get(k) !== start) k = prev.get(k);
      return { r: Math.floor(k / GRID_COLS), c: k % GRID_COLS };
    }
    const dirs = DIRS.slice().sort((a, d) => dist({ r: r + a[0], c: c + a[1] }, target) - dist({ r: r + d[0], c: c + d[1] }, target));
    for (const [dr, dc] of dirs) {
      const nr = r + dr, nc = c + dc, k = key(nr, nc);
      if (!inBounds(nr, nc) || blocked.has(k) || prev.has(k)) continue;
      prev.set(k, key(r, c));
      queue.push([nr, nc]);
    }
  }
  return null;
}

// ---------- effects ----------
const CC = new Set(['root', 'taunt', 'fear']);
export function addEffect(b, u, kind, ms, value = 0, src = null, ev) {
  if (!u.alive) return;
  if (CC.has(kind) && hasEffect(u, 'unstoppable')) return;
  const ex = u.effects.find((e) => e.kind === kind && e.src === src);
  if (ex) { ex.ms = Math.max(ex.ms, ms); ex.value = Math.max(ex.value, value); ex.total = ms; }
  else u.effects.push({ kind, ms, total: ms, value, src });
  ev.push({ type: 'status', id: u.id, kind, ms });
}

// Damage over time: `amount` total spread over `ms`, ticking every 500 ms.
export function addDot(b, u, kind, amount, ms, src, ev) {
  addEffect(b, u, kind, ms, (amount * DOT_TICK_MS) / ms, src.id, ev);
}

export function heal(b, u, amount, ev) {
  if (!u.alive || amount <= 0 || u.noHeal) return 0;
  if (hasEffect(u, 'poison')) amount *= 0.5;
  const hb = b.sides?.[u.side]?.fx.healBoost;
  if (hb) amount *= 1 + hb;
  const real = Math.min(u.maxHp - u.hp, amount);
  if (real <= 0) return 0;
  u.hp += real;
  u.healed += real;
  if (ev && real >= 1) ev.push({ type: 'heal', id: u.id, amount: Math.round(real) });
  return real;
}

export function addShield(u, amount, ev) {
  if (!u.alive || u.noHeal) return;
  u.shield += Math.round(amount);
  ev.push({ type: 'shield', id: u.id, amount: Math.round(amount) });
}

export function stun(b, u, ms, ev) {
  if (!u.alive || hasEffect(u, 'unstoppable')) return;
  u.stun = Math.max(u.stun, ms);
  ev.push({ type: 'status', id: u.id, kind: 'stun', ms });
}

// opts: attack, ability, dot, melee, reflect, forceCrit, tag
export function dealDamage(b, rng, src, tgt, raw, kind, opts, ev) {
  if (!tgt.alive) return 0;
  let amt = raw;
  if (!opts.dot) amt *= src.dmgMul;
  if (opts.ability) amt *= src.abilityMul;
  amt *= 1 - Math.min(0.9, effectSum(src, 'weaken'));
  amt *= 1 + effectSum(src, 'fury');
  if (src.shieldDmg && src.shield > 0) amt *= 1 + src.shieldDmg;
  if (src.lastStand && src.alive) amt *= 1 + src.lastStand * (1 - src.hp / src.maxHp);
  amt *= 1 + effectSum(tgt, 'marked');
  if (src.executeBonus && tgt.hp / tgt.maxHp < 0.3) amt *= 1 + src.executeBonus;
  let crit = false, flank = false, guarded = false, pressured = false;
  if ((opts.attack && rng.next() < src.crit) || opts.forceCrit) { amt *= src.critMult || CRIT_MULT; crit = true; }
  if (opts.melee && isBehind(src, tgt)) { amt *= 1 + FLANK_BONUS; flank = true; }
  if (opts.attack && src.range > 1 && src.alive && enemyAdjacent(b, src)) { amt *= 1 - PRESSURE_PENALTY; pressured = true; }
  if (!opts.dot && isGuarded(b, tgt)) { amt *= 1 - GUARD_REDUCTION; guarded = true; }
  const bw = effectSum(tgt, 'bulwark');
  if (bw) amt *= 1 - Math.min(0.6, bw);
  const frg = b.sides[tgt.side].fx.frontRowGuard;
  if (frg && tgt.r === (tgt.side === 0 ? 4 : 3)) amt *= 1 - frg;
  if (b.time > OVERTIME_MS) amt *= 1 + (b.time - OVERTIME_MS) / 10000;
  if (kind === 'phys') amt *= 100 / (100 + tgt.armor);
  else if (kind === 'magic') amt *= 100 / (100 + tgt.mr);
  amt = Math.max(1, Math.round(amt));

  // Lantern Warden's ward: half of the damage is redirected to the warden.
  const ward = !opts.redirect && tgt.effects.find((e) => e.kind === 'protected');
  if (ward) {
    const warden = b.units[ward.src];
    if (warden && warden.alive && warden !== tgt) {
      const share = Math.round(amt * 0.5);
      amt -= share;
      dealDamage(b, rng, src, warden, share, 'true', { redirect: true, tag: 'ward' }, ev);
      if (!tgt.alive) return 0;
    }
  }
  let rest = amt;
  if (tgt.shield > 0) {
    const absorbed = Math.min(tgt.shield, rest);
    tgt.shield -= absorbed;
    rest -= absorbed;
  }
  tgt.hp -= rest;
  tgt.dmgTaken += amt;
  src.dmgDealt += amt;
  // Mana from taking damage: half a point per 1% of max health lost, up to 15.
  if (tgt.manaLock <= 0 && !tgt.casting) tgt.mana = Math.min(tgt.maxMana, tgt.mana + Math.min(15, (amt / tgt.maxHp) * 50));
  ev.push({ type: 'damage', id: tgt.id, src: src.id, amount: amt, kind, crit, flank, guarded, pressured, ability: !!opts.ability, dot: !!opts.dot, tag: opts.tag });

  if (src.lifesteal && !opts.reflect && !opts.dot) heal(b, src, amt * src.lifesteal, ev);
  if (opts.attack && tgt.thorns && src.alive) dealDamage(b, rng, tgt, src, amt * tgt.thorns, 'true', { reflect: true }, ev);
  const burnFx = opts.ability && !opts.dot && b.sides[src.side].fx.abilityBurn;
  if (burnFx && tgt.alive && opts.tag !== 'kindling') addDot(b, tgt, 'burn', amt * burnFx, 3000, src, ev);
  const molten = opts.attack && opts.melee && src.alive && tgt.effects.find((e) => e.kind === 'molten');
  if (molten) addDot(b, src, 'burn', molten.value, 3000, tgt, ev);

  if (tgt.hp <= 0) {
    if (b.phoenix[tgt.side] === 1 && !tgt.summon) {
      b.phoenix[tgt.side] = 0;
      tgt.hp = Math.round(tgt.maxHp * 0.5);
      tgt.shield = 0; tgt.mana = 0; tgt.stun = 0; tgt.effects = []; tgt.casting = null;
      ev.push({ type: 'revive', id: tgt.id });
    } else {
      tgt.hp = 0;
      tgt.alive = false;
      tgt.casting = null;
      ev.push({ type: 'death', id: tgt.id, src: src.id });
      onDeath(b, tgt, src, ev);
    }
  }
  return amt;
}

// Relic reactions to a unit falling.
function onDeath(b, dead, killer, ev) {
  const own = b.sides[dead.side].fx;
  const foe = b.sides[1 - dead.side].fx;
  if (own.deathRise && !dead.summon) {
    if (!occupiedBy(b, dead.r, dead.c)) api.summon(b, dead, 'skeleton', { r: dead.r, c: dead.c }, ev, { relic: "Necromancer's Bell" });
  }
  if (foe.killRise && b.killRise[1 - dead.side] > 0 && !dead.summon) {
    const owner = killer && killer.side !== dead.side ? killer : alive(b, 1 - dead.side)[0];
    const cell = owner && (occupiedBy(b, dead.r, dead.c) ? freeCellNear(b, dead, owner) : { r: dead.r, c: dead.c });
    if (owner && cell) { b.killRise[1 - dead.side]--; api.summon(b, owner, 'skeleton', cell, ev, { relic: 'Soul Jar', side: owner.side }); }
  }
  if (foe.raiseEvery && !dead.summon) {
    b.kills[1 - dead.side] += 1;
    if (b.kills[1 - dead.side] % foe.raiseEvery === 0) {
      const owner = alive(b, 1 - dead.side)[0];
      const cell = owner && (occupiedBy(b, dead.r, dead.c) ? freeCellNear(b, dead, owner) : { r: dead.r, c: dead.c });
      if (owner && cell) api.summon(b, owner, 'skeleton', cell, ev, { relic: 'Grave Tithe', side: owner.side });
    }
  }
  if (own.martyr && !dead.summon) {
    const survivors = alive(b, dead.side);
    for (const a of survivors) { heal(b, a, a.maxHp * own.martyr, ev); a.dmgMul += own.martyr; }
    if (survivors.length) ev.push({ type: 'relic', side: dead.side, name: "Martyr's Covenant", text: `${survivors.length} allies empowered` });
  }
}

// ---------- projectiles ----------
export function flightMs(from, to) {
  const d = Math.max(1, Math.hypot(from.r - to.r, from.c - to.c));
  return Math.max(TICK_MS, Math.round((d * PROJECTILE_MS_PER_TILE) / TICK_MS) * TICK_MS);
}

// payload: { kind:'attack', crit } or { kind:'ability', ability, v, ... } resolved on arrival.
export function launch(b, src, tgt, style, payload, ev) {
  const flight = flightMs(src, tgt);
  const p = { id: b.nextFx++, src: src.id, tgt: tgt.id, arrive: b.time + flight, style, payload };
  b.projectiles.push(p);
  ev.push({ type: 'projectile', pid: p.id, src: src.id, tgt: tgt.id, from: { r: src.r, c: src.c }, flight, style });
  return p;
}

function resolveProjectiles(b, rng, ev) {
  const due = b.projectiles.filter((p) => p.arrive <= b.time);
  if (!due.length) return;
  b.projectiles = b.projectiles.filter((p) => p.arrive > b.time);
  for (const p of due) {
    const src = b.units[p.src], tgt = b.units[p.tgt];
    ev.push({ type: 'impact', pid: p.id, at: { r: tgt.r, c: tgt.c }, style: p.style });
    if (!tgt.alive) continue;
    if (p.payload.kind === 'attack') attackHit(b, rng, src, tgt, ev, false);
    else resolvePending(b, rng, { ...p.payload, src: p.src, tgt: p.tgt }, api, ev);
  }
}

// An attack connecting: base damage plus on-hit empowerment.
function attackHit(b, rng, u, target, ev, melee) {
  if (hasEffect(u, 'blind')) { ev.push({ type: 'miss', src: u.id, id: target.id }); return; }
  const amb = u.effects.find((e) => e.kind === 'ambush');
  if (amb) {
    u.effects = u.effects.filter((e) => e !== amb);
    dealDamage(b, rng, u, target, u.ad + amb.value, 'phys', { melee, forceCrit: true, ability: true, tag: 'ambush' }, ev);
    return;
  }
  const first = u.firstStrike; u.firstStrike = false;
  dealDamage(b, rng, u, target, u.ad * (u.attackMul ?? 1), 'phys', { attack: true, melee, forceCrit: first }, ev);
  const sb = u.effects.find((e) => e.kind === 'spellblade');
  if (sb && target.alive) {
    dealDamage(b, rng, u, target, sb.value, 'magic', { ability: true, tag: 'spellblade' }, ev);
    sb.charges -= 1;
    if (sb.charges <= 0) u.effects = u.effects.filter((e) => e !== sb);
  }
  const emp = u.effects.find((e) => e.kind === 'empower');
  if (emp && target.alive !== undefined) {
    dealDamage(b, rng, u, target, emp.value, 'magic', { ability: true, tag: 'empower' }, ev);
    for (const n of neighbours(b, target, target.side)) dealDamage(b, rng, u, n, emp.value * 0.5, 'magic', { ability: true, tag: 'empower' }, ev);
    emp.charges -= 1;
    if (emp.charges <= 0) u.effects = u.effects.filter((e) => e !== emp);
  }
}

// ---------- per-tick upkeep ----------
function tickEffects(b, rng, u, ev) {
  const dotTick = b.time % DOT_TICK_MS === 0;
  for (const e of u.effects) {
    e.ms -= TICK_MS;
    if (dotTick && (e.kind === 'burn' || e.kind === 'poison' || e.kind === 'bleed') && u.alive) {
      const src = b.units[e.src] || u;
      dealDamage(b, rng, src, u, e.value, e.kind === 'bleed' ? 'true' : 'magic', { dot: true, tag: e.kind }, ev);
    }
  }
  u.effects = u.effects.filter((e) => e.ms > 0 && ((e.kind !== 'empower' && e.kind !== 'spellblade') || e.charges > 0));
}

function tickZones(b, rng, ev) {
  if (!b.zones.length) return;
  const dotTick = b.time % DOT_TICK_MS === 0;
  for (const z of b.zones) {
    z.ms -= TICK_MS;
    if (!dotTick) continue;
    const src = b.units[z.src];
    const inside = (x) => z.cells.some((c) => c.r === x.r && c.c === x.c);
    if (z.kind === 'heal') for (const a of alive(b, z.side)) { if (inside(a)) heal(b, a, z.value, ev); }
    if (z.kind === 'fire') for (const e of alive(b, 1 - z.side)) {
      if (inside(e)) dealDamage(b, rng, src, e, z.value, 'magic', { dot: true, ability: true, tag: 'burn' }, ev);
    }
    if (z.kind === 'poison') for (const e of alive(b, 1 - z.side)) {
      if (inside(e)) { dealDamage(b, rng, src, e, z.value, 'magic', { dot: true, ability: true, tag: 'miasma' }, ev); addEffect(b, e, 'poison', 1000, 0, z.src, []); }
    }
  }
  b.zones = b.zones.filter((z) => z.ms > 0);
}

// The toolkit abilities.js works with (keeps the dependency one-way).
export const api = {
  chooseTarget: (b, u) => chooseTarget(b, u),
  alive, occupiedBy, neighbours, dist, depth, inBounds, freeCellNear, hasEffect, isBehind,
  dealDamage, heal, addShield, addEffect, addDot, stun, launch, flightMs, attackHit,
  moveTo(b, u, cell, kind, ev) { ev.push({ type: 'move', id: u.id, from: { r: u.r, c: u.c }, to: cell, kind }); u.r = cell.r; u.c = cell.c; },
  summon(b, owner, defId, cell, ev, opt = {}) {
    const side = opt.side ?? owner.side;
    const f = { defId, star: opt.star || Math.min(3, owner.star || 1), statMult: 1 };
    const id = b.units.length;
    const s = makeUnit(id, side, f, b.sides[side], b.sides[1 - side], { pos: cell });
    s.atkCd = 400;
    b.units.push(s);
    ev.push({ type: 'summon', id, by: owner.id, relic: opt.relic });
    return s;
  },
  GRID_ROWS, GRID_COLS,
};

// Relic hooks that follow a completed cast.
function afterCast(b, u, target) {
  const fx = b.sides[u.side].fx;
  if (u.spellblade && u.abilityValue > 1) {
    const value = (u.abilityValue < 5 ? u.ad * 2 : u.abilityValue) * u.spellblade;
    u.effects = u.effects.filter((e) => e.kind !== 'spellblade');
    u.effects.push({ kind: 'spellblade', ms: 8000, total: 8000, value, src: u.id, charges: 3 });
  }
  if (fx.echo && u.casts === 1 && !u.summon) {
    b.pending.push({ time: b.time + 500, kind: 'ability', ability: 'echo', src: u.id, tgt: target ? target.id : null, power: fx.echo });
  }
}

// ---------- main step ----------
export function step(b) {
  if (b.over) return [];
  const rng = makeRng(b.rngState);
  const ev = [];
  const dt = TICK_MS;

  // Delayed effects (telegraphs) and projectiles land first.
  const due = b.pending.filter((p) => p.time <= b.time);
  if (due.length) {
    b.pending = b.pending.filter((p) => p.time > b.time);
    for (const p of due) resolvePending(b, rng, p, api, ev);
  }
  resolveProjectiles(b, rng, ev);
  tickZones(b, rng, ev);
  if (b.time > 0) for (const side of [0, 1]) {
    const every = b.sides[side].fx.periodicThornling;
    if (every && b.time % every === 0) {
      const hurt = alive(b, side).sort((a, c) => (a.hp / a.maxHp - c.hp / c.maxHp) || a.id - c.id)[0];
      const cell = hurt && freeCellNear(b, hurt, hurt);
      if (cell) api.summon(b, hurt, 'thornling', cell, ev, { relic: 'Seed of the World Tree' });
    }
  }

  const count = b.units.length;
  for (let i = 0; i < count; i++) {
    const u = b.units[i];
    if (!u.alive) continue;
    if (!alive(b, 1 - u.side).length) break;

    tickEffects(b, rng, u, ev);
    if (!u.alive) continue;
    if (u.regen) heal(b, u, u.maxHp * u.regen * dt / 1000, null);
    if (u.growth && b.time > 0 && b.time % 2000 === 0 && u.growthStacks < 10) { u.growthStacks++; u.ad = Math.round(u.ad * (1 + u.growth)); }
    u.atkCd = Math.max(0, u.atkCd - dt);
    u.moveCd = Math.max(0, u.moveCd - dt);
    u.kiteCd = Math.max(0, u.kiteCd - dt);
    u.castCd = Math.max(0, u.castCd - dt);
    u.manaLock = Math.max(0, u.manaLock - dt);
    if (u.manaRegen && u.manaLock === 0 && !u.casting) u.mana = Math.min(u.maxMana, u.mana + u.manaRegen * dt / 1000);
    // Bosses enter a second phase at half health.
    if (u.boss && !u.enraged && u.hp < u.maxHp * 0.5) {
      u.enraged = true;
      u.baseAs = Math.min(3, u.baseAs * 1.4);
      u.stun = 0;
      u.effects = u.effects.filter((e) => !['burn', 'poison', 'bleed', 'root', 'taunt', 'fear', 'weaken', 'blind', 'marked'].includes(e.kind));
      u.mana = u.maxMana;
      u.castCd = 0;
      ev.push({ type: 'enrage', id: u.id });
    }
    if (u.stun > 0) { u.stun = Math.max(0, u.stun - dt); continue; }

    // Finish a cast in progress.
    if (u.casting) {
      if (b.time >= u.casting.ends) {
        const c = u.casting;
        u.casting = null;
        let target = b.units[c.targetId];
        if (!target || !target.alive) target = chooseTarget(b, u);
        // Everyone vanished: aim at the nearest enemy anyway (stealth only stops new targeting).
        if (!target) target = alive(b, 1 - u.side).sort((a, d) => (dist(u, a) - dist(u, d)) || a.id - d.id)[0] || null;
        if (target) { castAbility(b, rng, u, target, api, ev); afterCast(b, u, target); }
        u.atkCd = Math.max(u.atkCd, 250);
      }
      continue;
    }

    const fear = u.effects.find((e) => e.kind === 'fear');
    if (fear) {
      const from = b.units[fear.src];
      if (u.moveCd === 0 && from && !hasEffect(u, 'root')) {
        let best = null, bestD = dist(u, from);
        for (const [dr, dc] of DIRS) {
          const cell = { r: u.r + dr, c: u.c + dc };
          if (inBounds(cell.r, cell.c) && !occupiedBy(b, cell.r, cell.c) && dist(cell, from) > bestD) { best = cell; bestD = dist(cell, from); }
        }
        if (best) { api.moveTo(b, u, best, 'flee', ev); u.moveCd = MOVE_MS; }
      }
      continue;
    }

    if (u.leaper && !u.leapt) {
      u.leapt = true;
      const t = chooseTarget(b, u);
      const cell = t && freeCellNear(b, t, { r: t.side === 0 ? GRID_ROWS - 1 : 0, c: t.c });
      if (cell) { api.moveTo(b, u, cell, 'leap', ev); u.targetId = t.id; u.atkCd = Math.max(u.atkCd, 300); continue; }
    }

    const target = chooseTarget(b, u);
    if (!target) continue;
    u.targetId = target.id;
    const d = dist(u, target);
    const inRange = d <= u.range;
    const ab = ABILITIES[u.ability];

    // Begin casting when mana is full and the ability is off cooldown.
    if (u.mana >= u.maxMana && u.castCd === 0 && (inRange || ab.reach === 'any')) {
      u.mana = 0;
      u.manaLock = MANA_LOCK_MS + ab.cast;
      u.castCd = ab.cd;
      u.casts += 1;
      u.casting = { ends: b.time + ab.cast, targetId: target.id };
      ev.push({ type: 'castStart', src: u.id, tgt: target.id, ability: u.ability, name: ab.name, ms: ab.cast, style: ab.style });
      if (ab.cast === 0) { u.casting = null; castAbility(b, rng, u, target, api, ev); afterCast(b, u, target); }
      continue;
    }

    // Backliners step away from melee when they can keep their target in range.
    if (u.role === 'back' && u.kiteCd === 0 && u.moveCd === 0 && !hasEffect(u, 'root') && enemyAdjacent(b, u)) {
      const foes = alive(b, 1 - u.side);
      const minD = (cell) => Math.min(...foes.map((f) => dist(cell, f)));
      let best = null, bestScore = minD(u);
      for (const [dr, dc] of DIRS) {
        const cell = { r: u.r + dr, c: u.c + dc };
        if (!inBounds(cell.r, cell.c) || occupiedBy(b, cell.r, cell.c) || dist(cell, target) > u.range) continue;
        const s = minD(cell);
        if (s > bestScore) { best = cell; bestScore = s; }
      }
      u.kiteCd = KITE_CD_MS;
      if (best) { api.moveTo(b, u, best, 'kite', ev); u.moveCd = MOVE_MS; continue; }
    }

    if (inRange) {
      if (u.atkCd === 0) {
        const ranged = u.range > 1;
        ev.push({ type: 'attack', src: u.id, tgt: target.id, ranged });
        if (ranged) launch(b, u, target, u.traits.includes('Arcanist') || u.traits.includes('Mystic') ? 'bolt' : 'arrow', { kind: 'attack' }, ev);
        else attackHit(b, rng, u, target, ev, true);
        if (u.manaLock === 0) u.mana = Math.min(u.maxMana, u.mana + MANA_PER_ATTACK * u.manaGainMul);
        u.atkCd = Math.round(1000 / currentAs(u));
      }
    } else if (u.moveCd === 0 && !hasEffect(u, 'root')) {
      const s = nextStep(b, u, target);
      if (s) {
        api.moveTo(b, u, s, 'walk', ev);
        u.moveCd = MOVE_MS;
      } else {
        u.targetId = null; // blocked: look for another foe next tick
        u.moveCd = 200;
      }
    }
  }

  b.time += dt;
  b.tick += 1;
  b.rngState = rng.state;

  const p = alive(b, 0).length, e = alive(b, 1).length;
  const doomed = b.doom[0] && b.time >= b.doom[0] && p && e;
  if (!p || !e || b.time >= MAX_TIME_MS || doomed) {
    b.over = true;
    b.winner = doomed ? 'enemy' : !e && p ? 'player' : !p && e ? 'enemy' : 'draw';
    if (doomed) ev.push({ type: 'relic', side: 0, name: 'Doom Clock', text: 'time ran out — the battle is lost' });
    ev.push({ type: 'end', winner: b.winner });
  }
  return ev;
}

export function runToEnd(b) {
  let guard = 0;
  while (!b.over && guard++ < MAX_TIME_MS / TICK_MS + 5) step(b);
  return b;
}

export function battleSummary(b) {
  return {
    winner: b.winner,
    time: b.time,
    survivors: b.units.filter((u) => u.alive && !u.summon).map((u) => ({ side: u.side, defId: u.defId, star: u.star })),
    bonusGold: b.bonusGold ? b.bonusGold[0] : 0,
    units: b.units.map((u) => ({ id: u.id, side: u.side, defId: u.defId, star: u.star, name: u.name, summon: u.summon, dmgDealt: Math.round(u.dmgDealt), dmgTaken: Math.round(u.dmgTaken), healed: Math.round(u.healed), casts: u.casts, alive: u.alive })),
  };
}
