// Ability execution. Each ability receives the combat toolkit (`api`) from
// combat.js so the dependency only runs one way. Everything here is
// deterministic: no randomness except through the battle's seeded rng.
import { ABILITIES } from '../data/abilities.js';

const TELEGRAPH_MS = { starfall: 600, meteor: 800, gravetoll: 800 };

// Cells along the ray from `from` through `to`, to the edge of the board.
function rayCells(api, from, to, maxSteps = 16) {
  const dr = to.r - from.r, dc = to.c - from.c;
  const len = Math.max(Math.abs(dr), Math.abs(dc)) || 1;
  const sr = dr / len, sc = dc / len;
  const cells = [];
  for (let i = 1; i <= maxSteps; i++) {
    const r = Math.round(from.r + sr * i), c = Math.round(from.c + sc * i);
    if (!api.inBounds(r, c)) break;
    if (!cells.some((x) => x.r === r && x.c === c)) cells.push({ r, c });
  }
  return cells;
}

const area = (api, center, radius) => {
  const cells = [];
  for (let r = center.r - radius; r <= center.r + radius; r++)
    for (let c = center.c - radius; c <= center.c + radius; c++)
      if (api.inBounds(r, c)) cells.push({ r, c });
  return cells;
};

// Blink to a free tile beside `t`, preferring the one behind it (for flanks).
function behindCell(api, b, t) {
  const back = t.side === 0 ? 1 : -1;
  for (const dc of [0, -1, 1]) {
    const r = t.r + back, c = t.c + dc;
    if (api.inBounds(r, c) && !api.occupiedBy(b, r, c)) return { r, c };
  }
  return api.freeCellNear(b, t, { r: t.r + back, c: t.c });
}

export function castAbility(b, rng, u, target, api, ev) {
  const def = ABILITIES[u.ability];
  const v = u.abilityValue;
  const out = { dmg: 0, heal: 0, hits: 0 };
  const hit = (t, amount, kind, extra = {}) => {
    const d = api.dealDamage(b, rng, u, t, amount, kind, { ability: true, ...extra }, ev);
    out.dmg += d; if (d) out.hits += 1;
    return d;
  };
  const mend = (t, amount) => { out.heal += api.heal(b, t, amount, ev); };
  const announce = (extra = {}) => ev.push({ type: 'ability', src: u.id, ability: u.ability, name: def.name, style: def.style, tgt: target?.id, ...extra });
  const finish = () => ev.push({ type: 'abilityResult', src: u.id, name: def.name, ...out });
  const foes = () => api.alive(b, 1 - u.side);
  const allies = () => api.alive(b, u.side);
  const mostWounded = () => allies().sort((a, c) => (a.hp / a.maxHp - c.hp / c.maxHp) || a.id - c.id)[0];

  switch (u.ability) {
    case 'rootwall':
    case 'palemarch': {
      announce({ radius: 2 });
      api.addShield(u, v, ev);
      if (u.ability === 'palemarch') for (const f of api.neighbours(b, u, 1 - u.side)) { api.stun(b, f, 1500, ev); out.hits++; }
      for (const f of foes()) if (api.dist(f, u) <= 2) { api.addEffect(b, f, 'taunt', 3000, 0, u.id, ev); out.hits += u.ability === 'rootwall' ? 1 : 0; }
      break;
    }
    case 'pierce': {
      const cells = rayCells(api, u, target);
      announce({ line: cells });
      for (const cell of cells) {
        const f = api.occupiedBy(b, cell.r, cell.c);
        if (f && f.side !== u.side) hit(f, v + u.ad * 0.6, 'phys');
      }
      break;
    }
    case 'fireball': case 'hex': case 'devour': {
      announce();
      api.launch(b, u, target, u.ability === 'fireball' ? 'fireball' : 'curse', { kind: 'ability', ability: u.ability, v }, ev);
      return; // resolves on impact
    }
    case 'volley': {
      announce();
      const ts = foes().sort((a, c) => (api.dist(u, a) - api.dist(u, c)) || a.id - c.id).slice(0, 3);
      for (const t of ts) api.launch(b, u, t, 'arrow', { kind: 'ability', ability: 'volleyHit', v: v + u.ad * 0.5 }, ev);
      return;
    }
    case 'pounce': {
      const ts = foes().filter((f) => api.dist(u, f) <= 3).sort((a, c) => (a.hp / a.maxHp - c.hp / c.maxHp) || a.id - c.id);
      const t = ts.find((f) => api.freeCellNear(b, f, u)) || target;
      const cell = t && api.dist(u, t) > 1 ? api.freeCellNear(b, t, u) : null;
      if (cell) api.moveTo(b, u, cell, 'leap', ev);
      announce({ tgt: t.id });
      if (api.dist(u, t) <= 1) {
        hit(t, v + u.ad, 'phys', { melee: true });
        api.addDot(b, t, 'bleed', v * 0.5, 4000, u, ev);
        u.targetId = t.id;
      }
      break;
    }
    case 'dawnlight': {
      const t = mostWounded();
      announce({ tgt: t.id });
      mend(t, v * u.abilityMul);
      api.addShield(t, v * 0.4, ev);
      break;
    }
    case 'shadowstep': {
      const cell = behindCell(api, b, target);
      if (cell) api.moveTo(b, u, cell, 'blink', ev);
      announce();
      if (api.dist(u, target) <= 1) hit(target, v + u.ad * 1.5, 'phys', { melee: true, forceCrit: true });
      u.targetId = target.id;
      break;
    }
    case 'gorecharge':
    case 'stampede': {
      const trample = u.ability === 'stampede';
      const cells = rayCells(api, u, target, trample ? 4 : 8);
      let land = null;
      const struck = [];
      for (const cell of cells) {
        const occ = api.occupiedBy(b, cell.r, cell.c);
        if (!occ) { land = cell; continue; }
        if (occ.side === u.side) { if (!trample) break; continue; }
        struck.push(occ);
        if (!trample) break;
      }
      if (land) api.moveTo(b, u, land, 'charge', ev);
      announce({ path: cells });
      for (const f of struck) {
        hit(f, trample ? v + u.ad : v, 'phys', { melee: true });
        api.stun(b, f, trample ? 1000 : 1500, ev);
      }
      if (!trample) api.addShield(u, v * 0.5, ev);
      break;
    }
    case 'whirlwind': {
      announce({ radius: 1 });
      for (const f of api.neighbours(b, u, 1 - u.side)) {
        const d = hit(f, v + u.ad * 0.6, 'phys', { melee: true });
        mend(u, d * 0.3);
      }
      break;
    }
    case 'cinderfallHit': {
      const inside = (x) => p.cells.some((c) => c.r === x.r && c.c === x.c);
      ev.push({ type: 'burst', at: p.cells[Math.floor(p.cells.length / 2)], cells: p.cells, style: 'fire', big: true });
      for (const v of api.alive(b, 1 - u.side).filter(inside)) hit(v, p.v, 'magic');
      b.zones.push({ kind: 'fire', side: u.side, src: u.id, cells: p.cells, ms: 3000, value: p.v * 0.08 });
      ev.push({ type: 'zone', cells: p.cells, kind: 'fire', ms: 3000 });
      break;
    }
    case 'starfall': case 'meteor': case 'gravetoll': {
      const radius = u.ability === 'starfall' ? 0 : u.ability === 'meteor' ? 1 : 2;
      const cells = area(api, target, radius);
      const ms = TELEGRAPH_MS[u.ability];
      b.pending.push({ time: b.time + ms, kind: 'ability', ability: u.ability, src: u.id, cells, v });
      announce({ telegraph: cells, ms });
      return;
    }
    case 'bogmend': {
      const t = mostWounded();
      const cells = area(api, t, 1);
      b.zones.push({ kind: 'heal', side: u.side, src: u.id, cells, ms: 4000, value: (v * u.abilityMul) / 8 });
      announce({ zone: cells, zoneKind: 'heal', ms: 4000, tgt: t.id });
      break;
    }
    case 'rend': {
      announce();
      const mult = target.hp / target.maxHp < 0.5 ? 2 : 1;
      hit(target, (v + u.ad) * mult, 'phys', { melee: true });
      api.addDot(b, target, 'bleed', v * 0.6, 4000, u, ev);
      break;
    }
    case 'consecrate': {
      announce({ radius: 1 });
      for (const a of allies()) if (api.dist(a, u) <= 1) { api.addShield(a, v, ev); api.addEffect(b, a, 'haste', 5000, 0.4, u.id, ev); }
      break;
    }
    case 'miasma': {
      const cells = area(api, target, 1);
      b.zones.push({ kind: 'poison', side: u.side, src: u.id, cells, ms: 4000, value: v / 8 });
      announce({ zone: cells, zoneKind: 'poison', ms: 4000 });
      break;
    }
    case 'flamevolley': {
      announce();
      api.addEffect(b, u, 'empower', 8000, v, u.id, ev);
      u.effects.find((e) => e.kind === 'empower').charges = 4;
      u.atkCd = 0;
      break;
    }
    case 'snare': {
      const ts = [target, ...api.neighbours(b, target, target.side)];
      announce({ zone: area(api, target, 1), zoneKind: 'vines', ms: 700 });
      for (const t of ts) { hit(t, v, 'magic'); api.addEffect(b, t, 'root', 2500, 0, u.id, ev); }
      break;
    }
    case 'emberdance': {
      const struck = [];
      let from = u;
      for (let i = 0; i < 3; i++) {
        const next = foes().filter((f) => !struck.includes(f) && api.dist(from, f) <= 3)
          .sort((a, c) => (api.dist(from, a) - api.dist(from, c)) || a.id - c.id)[0];
        if (!next) break;
        struck.push(next);
        const cell = api.dist(u, next) > 1 ? api.freeCellNear(b, next, u) : null;
        if (cell) api.moveTo(b, u, cell, 'dash', ev);
        from = next;
      }
      announce({ chain: struck.map((s) => ({ r: s.r, c: s.c })) });
      for (const t of struck) { hit(t, v + u.ad * 0.8, 'phys', { melee: true }); api.addDot(b, t, 'burn', v * 0.3, 3000, u, ev); }
      if (struck.length) u.targetId = struck[struck.length - 1].id;
      break;
    }
    case 'judgment': {
      const t = foes().sort((a, c) => (a.hp - c.hp) || a.id - c.id)[0];
      const cell = api.dist(u, t) > 1 ? api.freeCellNear(b, t, u) : null;
      if (cell) api.moveTo(b, u, cell, 'leap', ev);
      announce({ tgt: t.id });
      if (api.dist(u, t) <= 1) {
        hit(t, v + u.ad * 1.2, 'phys', { melee: true });
        if (!t.alive) u.mana = u.maxMana * 0.5;
        u.targetId = t.id;
      }
      break;
    }
    case 'chainlightning': {
      const struck = [target];
      while (struck.length < 5) {
        const last = struck[struck.length - 1];
        const next = foes().filter((f) => !struck.includes(f) && api.dist(last, f) <= 2)
          .sort((a, c) => (api.dist(last, a) - api.dist(last, c)) || a.id - c.id)[0];
        if (!next) break;
        struck.push(next);
      }
      announce({ chain: [{ r: u.r, c: u.c }, ...struck.map((s) => ({ r: s.r, c: s.c }))] });
      struck.forEach((t, i) => hit(t, v * Math.pow(0.85, i), 'magic'));
      break;
    }
    case 'raisedead': {
      announce({ radius: 2, at: { r: target.r, c: target.c } });
      for (const f of foes()) if (api.dist(f, target) <= 2) hit(f, v, 'magic');
      raise(b, api, u, u.star >= 3 ? 3 : 2, ev);
      break;
    }
    case 'sunrise': {
      announce({ radius: 99 });
      for (const a of allies()) {
        a.stun = 0;
        a.effects = a.effects.filter((e) => !['burn', 'poison', 'bleed', 'root', 'taunt', 'weaken'].includes(e.kind));
        mend(a, v * u.abilityMul);
      }
      break;
    }
    case 'moltenskin': {
      announce({ radius: 1 });
      api.addShield(u, v, ev);
      api.addEffect(b, u, 'molten', 5000, v * 0.3, u.id, ev);
      break;
    }
    case 'sunshot': {
      announce();
      api.launch(b, u, target, 'sunshot', { kind: 'ability', ability: 'sunshot', v: v + u.ad * 0.5 }, ev);
      return;
    }
    case 'frenzy': {
      announce();
      u.stun = 0;
      u.effects = u.effects.filter((e) => !['root', 'taunt', 'fear'].includes(e.kind));
      api.addEffect(b, u, 'haste', 4000, v, u.id, ev);
      api.addEffect(b, u, 'unstoppable', 4000, 0, u.id, ev);
      out.hits = 1;
      break;
    }
    case 'pollen': {
      const ts = allies().filter((a) => a !== u && a.maxMana < 500 && a.mana < a.maxMana)
        .sort((a, c) => (c.mana / c.maxMana - a.mana / a.maxMana) || a.id - c.id).slice(0, 2);
      announce({ targets: ts.map((t) => t.id) });
      for (const t of ts) { t.mana = Math.min(t.maxMana, t.mana + v); ev.push({ type: 'mana', id: t.id, amount: v }); out.hits++; }
      break;
    }
    case 'beacon': {
      announce({ radius: 1 });
      api.addShield(u, v, ev);
      for (const a of allies()) if (a !== u && api.dist(a, u) <= 1) { api.addEffect(b, a, 'protected', 5000, 0, u.id, ev); out.hits++; }
      break;
    }
    case 'bloodrite': {
      announce();
      const cost = Math.min(u.hp - 1, Math.round(u.maxHp * 0.08));
      u.hp -= cost;
      ev.push({ type: 'damage', id: u.id, src: u.id, amount: cost, kind: 'true', self: true });
      hit(target, v, 'true');
      u.ad = Math.round(u.ad * 1.15);
      break;
    }
    case 'vanish': {
      const prey = foes().sort((a, c) => (a.hp / a.maxHp - c.hp / c.maxHp) || a.id - c.id)[0];
      announce({ tgt: prey.id });
      api.addEffect(b, u, 'stealth', 1500, 0, u.id, ev);
      api.addEffect(b, u, 'ambush', 6000, v, u.id, ev);
      // Stalk the prey: slip in behind it if there is room.
      const cell = behindCell(api, b, prey);
      if (cell && api.dist(u, cell) <= 3) api.moveTo(b, u, cell, 'blink', ev);
      u.targetId = prey.id;
      u.atkCd = Math.min(u.atkCd, 200);
      out.hits = 1;
      break;
    }
    case 'hitandrun': {
      const nearest = foes().sort((a, c) => (api.dist(u, a) - api.dist(u, c)) || a.id - c.id)[0];
      let best = null, bestD = api.dist(u, nearest);
      for (let dr = -2; dr <= 2; dr++) for (let dc = -2; dc <= 2; dc++) {
        const cell = { r: u.r + dr, c: u.c + dc };
        if (!api.inBounds(cell.r, cell.c) || api.occupiedBy(b, cell.r, cell.c)) continue;
        if (api.dist(cell, target) > u.range) continue;
        const d = api.dist(cell, nearest);
        if (d > bestD) { best = cell; bestD = d; }
      }
      if (best) api.moveTo(b, u, best, 'leap', ev);
      announce();
      for (let i = 0; i < 2; i++) api.launch(b, u, target, 'arrow', { kind: 'ability', ability: 'volleyHit', v: v + u.ad * 0.5 }, ev);
      return;
    }
    case 'wail': {
      announce({ radius: 2 });
      for (const f of foes()) if (api.dist(f, u) <= 2) {
        hit(f, v, 'magic');
        api.addEffect(b, f, 'fear', 1200, 0, u.id, ev);
      }
      break;
    }
    case 'uproot': {
      const prey = foes().filter((f) => api.dist(f, u) <= 4 && api.dist(f, u) > 1)
        .sort((a, c) => (api.dist(u, c) - api.dist(u, a)) || a.id - c.id)[0] || target;
      if (api.dist(prey, u) > 1) {
        const cell = api.freeCellNear(b, u, prey);
        if (cell) {
          ev.push({ type: 'tether', src: u.id, tgt: prey.id, from: { r: prey.r, c: prey.c } });
          api.moveTo(b, prey, cell, 'pulled', ev);
        }
      }
      announce({ tgt: prey.id });
      hit(prey, v, 'phys');
      api.stun(b, prey, 1200, ev);
      api.addShield(u, v, ev);
      break;
    }
    case 'kindle': {
      announce({ radius: 2 });
      for (const a of allies()) if (api.dist(a, u) <= 2) {
        a.effects = a.effects.filter((e) => e.kind !== 'burn' && e.kind !== 'weaken');
        api.addEffect(b, a, 'fury', 5000, v, u.id, ev);
        mend(a, v * 600 * u.abilityMul);
        out.hits++;
      }
      break;
    }
    case 'barrage': {
      announce();
      const n = 3 + u.star;
      const pool = foes();
      for (let i = 0; i < n && pool.length; i++) {
        const t = pool[Math.floor(rng.next() * pool.length)];
        api.launch(b, u, t, 'curse', { kind: 'ability', ability: 'barrageHit', v }, ev);
      }
      return;
    }
    case 'markprey': {
      const prey = foes().sort((a, c) => (c.hp - a.hp) || a.id - c.id)[0];
      announce({ tgt: prey.id });
      api.addEffect(b, prey, 'marked', 5000, 0.3, u.id, ev);
      api.launch(b, u, prey, 'heavy', { kind: 'ability', ability: 'volleyHit', v: v + u.ad * 1.5 }, ev);
      u.targetId = prey.id;
      return;
    }
    case 'earthshatter': {
      announce({ radius: 1 });
      api.addShield(u, u.maxHp * 0.2, ev);
      for (const f of api.neighbours(b, u, 1 - u.side)) {
        hit(f, v + u.ad, 'phys', { melee: true });
        // Knock back up to 2 tiles directly away.
        const dr = Math.sign(f.r - u.r), dc = Math.sign(f.c - u.c);
        let dest = null;
        for (let k = 1; k <= 2; k++) {
          const cell = { r: f.r + dr * k, c: f.c + dc * k };
          if (!api.inBounds(cell.r, cell.c) || api.occupiedBy(b, cell.r, cell.c)) break;
          dest = cell;
        }
        if (dest && f.alive) api.moveTo(b, f, dest, 'pushed', ev);
        api.stun(b, f, 1000, ev);
      }
      break;
    }
    // ---- Signature abilities ----
    case 'bulwark': {
      announce({ radius: 1 });
      api.addShield(u, v, ev);
      for (const al of allies()) if (api.dist(al, u) <= 1) { api.addEffect(b, al, 'bulwark', 4000, 0.4, u.id, ev); out.hits++; }
      break;
    }
    case 'pyrestorm': {
      const fs = foes();
      const center = fs.map((f) => ({ f, n: fs.filter((g) => api.dist(g, f) <= 1).length }))
        .sort((a, c) => (c.n - a.n) || a.f.id - c.f.id)[0].f;
      const cells = area(api, center, 1);
      announce({ zone: cells, zoneKind: 'blast', ms: 500, at: { r: center.r, c: center.c } });
      ev.push({ type: 'burst', at: { r: center.r, c: center.c }, cells, style: 'fire', big: true });
      for (const f of fs.filter((g) => api.dist(g, center) <= 1)) { hit(f, v, 'magic', { tag: 'kindling' }); api.addDot(b, f, 'burn', v * 0.4, 3000, u, ev); }
      break;
    }
    case 'goldshot': {
      announce();
      api.launch(b, u, target, 'heavy', { kind: 'ability', ability: 'goldshotHit', v: v + u.ad }, ev);
      return;
    }
    case 'bonewall': {
      const threatened = allies().filter((al) => !al.summon).map((al) => ({ al, n: api.neighbours(b, al, 1 - u.side).length }))
        .sort((a, c) => (c.n - a.n) || (a.al.hp / a.al.maxHp - c.al.hp / c.al.maxHp) || a.al.id - c.al.id)[0]?.al || u;
      announce({ tgt: threatened.id });
      for (let i = 0; i < 2; i++) { const cell = api.freeCellNear(b, threatened, target || threatened); if (cell) { api.summon(b, u, 'skeleton', cell, ev); out.hits++; } }
      for (const s of allies().filter((x) => x.summon)) mend(s, s.maxHp * v);
      break;
    }
    case 'tempest': {
      const prey = foes().sort((a, c) => (a.hp - c.hp) || a.id - c.id).slice(0, 4);
      const path = [];
      for (const p of prey) {
        if (!p.alive) continue;
        const cell = api.dist(u, p) > 1 ? api.freeCellNear(b, p, u) : null;
        if (cell) api.moveTo(b, u, cell, 'dash', ev);
        path.push({ r: p.r, c: p.c });
        if (api.dist(u, p) <= 1) hit(p, v + u.ad * 0.6, 'phys', { melee: true });
      }
      announce({ chain: path });
      api.addEffect(b, u, 'haste', 3000, 0.4, u.id, ev);
      if (prey.length) u.targetId = prey[prey.length - 1].id;
      break;
    }
    case 'sanctuary': {
      const t = mostWounded();
      const cells = area(api, t, 1);
      const inside = (x) => cells.some((c) => c.r === x.r && c.c === x.c);
      b.zones.push({ kind: 'heal', side: u.side, src: u.id, cells, ms: 4000, value: (v * u.abilityMul) / 8 });
      announce({ zone: cells, zoneKind: 'heal', ms: 4000, tgt: t.id });
      for (const al of allies().filter(inside)) { al.stun = 0; al.effects = al.effects.filter((e) => !['burn', 'poison', 'bleed', 'root', 'fear', 'weaken', 'blind'].includes(e.kind)); }
      for (const f of foes().filter(inside)) hit(f, v * 0.4, 'magic');
      break;
    }
    // ---- Boss abilities ----
    case 'seedstorm': {
      announce({ radius: 2 });
      for (const f of foes()) if (api.dist(f, u) <= 2) { hit(f, v, 'magic'); api.addEffect(b, f, 'root', 2000, 0, u.id, ev); }
      for (let i = 0; i < 2; i++) { const cell = api.freeCellNear(b, u, target); if (cell) api.summon(b, u, 'thornling', cell, ev); }
      break;
    }
    case 'packcall': {
      announce({ radius: 99 });
      for (let i = 0; i < 2; i++) { const cell = api.freeCellNear(b, u, target); if (cell) api.summon(b, u, 'packwolf', cell, ev); }
      for (const a of allies()) { api.addEffect(b, a, 'haste', 5000, 0.35, u.id, ev); out.hits++; }
      break;
    }
    case 'cinderfall': {
      const marks = foes().sort((a, c) => (c.hp - a.hp) || a.id - c.id).slice(0, 3);
      const all = [];
      for (const m of marks) {
        const cells = area(api, m, 1);
        all.push(...cells);
        b.pending.push({ time: b.time + 1000, kind: 'ability', ability: 'cinderfallHit', src: u.id, cells, v });
      }
      announce({ telegraph: all, ms: 1000 });
      return;
    }
    case 'lament': {
      announce({ radius: 3 });
      let total = 0;
      for (const f of foes()) if (api.dist(f, u) <= 3) { total += hit(f, v, 'magic'); api.addEffect(b, f, 'fear', 1000, 0, u.id, ev); }
      for (const a of allies().sort((x, y) => (x.hp / x.maxHp - y.hp / y.maxHp) || x.id - y.id).slice(0, 3)) mend(a, (total * 0.5) / 3);
      break;
    }
    case 'eclipse': {
      const prey = foes().sort((a, c) => (a.hp - c.hp) || a.id - c.id).slice(0, 3);
      const path = [];
      for (const p of prey) {
        if (!p.alive) continue;
        const cell = api.dist(u, p) > 1 ? api.freeCellNear(b, p, u) : null;
        if (cell) api.moveTo(b, u, cell, 'blink', ev);
        path.push({ r: p.r, c: p.c });
        hit(p, v, 'true');
        if (!p.alive) api.addShield(u, u.maxHp * 0.08, ev);
      }
      announce({ chain: path });
      if (prey.length) u.targetId = prey[prey.length - 1].id;
      break;
    }
    default: break;
  }
  finish();
}

function raise(b, api, u, n, ev) {
  for (let i = 0; i < n; i++) {
    const cell = api.freeCellNear(b, u, { r: u.side === 0 ? 0 : 7, c: u.c });
    if (!cell) break;
    api.summon(b, u, 'skeleton', cell, ev);
  }
}

// Effects that land later: projectiles carrying abilities and telegraphed strikes.
export function resolvePending(b, rng, p, api, ev) {
  const u = b.units[p.src];
  const def = ABILITIES[p.ability] || ABILITIES[{ cinderfallHit: 'cinderfall', volleyHit: 'volley', barrageHit: 'barrage', goldshotHit: 'goldshot' }[p.ability]] || { name: '' };
  const out = { dmg: 0, heal: 0, hits: 0 };
  const hit = (t, amount, kind, extra = {}) => {
    const d = api.dealDamage(b, rng, u, t, amount, kind, { ability: true, ...extra }, ev);
    out.dmg += d; if (d) out.hits += 1;
    return d;
  };
  const t = p.tgt != null ? b.units[p.tgt] : null;
  if (p.ability === 'echo') {
    // Echo Stone: recast the unit's ability at reduced power.
    if (!u.alive) return;
    let target = t && t.alive ? t : api.chooseTarget(b, u);
    if (!target) return;
    const saved = u.abilityValue;
    u.abilityValue = saved < 5 ? saved : saved * p.power;
    ev.push({ type: 'relic', side: u.side, name: 'Echo Stone', text: `${u.name}'s ability echoes` });
    castAbility(b, rng, u, target, api, ev);
    u.abilityValue = saved;
    return;
  }
  switch (p.ability) {
    case 'fireball': {
      hit(t, p.v, 'magic');
      api.addDot(b, t, 'burn', p.v * 0.4, 4000, u, ev);
      for (const n of api.neighbours(b, t, t.side)) { hit(n, p.v * 0.5, 'magic'); api.addDot(b, n, 'burn', p.v * 0.2, 4000, u, ev); }
      ev.push({ type: 'burst', at: { r: t.r, c: t.c }, style: 'fire', radius: 1 });
      break;
    }
    case 'hex': {
      const d = hit(t, p.v, 'magic');
      api.addEffect(b, t, 'weaken', 4000, 0.35, u.id, ev);
      if (u.alive) out.heal += api.heal(b, u, d * 0.5, ev);
      break;
    }
    case 'devour': {
      const d = hit(t, p.v, 'magic');
      if (u.alive) {
        out.heal += api.heal(b, u, d, ev);
        if (!t.alive) { const gain = Math.round(u.maxHp * 0.1); u.maxHp += gain; u.hp += gain; }
      }
      break;
    }
    case 'volleyHit':
      hit(t, p.v, 'phys');
      return; // one arrow of a volley: no separate log line
    case 'goldshotHit': {
      hit(t, p.v, 'phys');
      if (!t.alive && b.bonusGold && b.bonusGold[u.side] < 3) {
        b.bonusGold[u.side] += 1;
        ev.push({ type: 'relic', side: u.side, name: 'Gilded Bolt', text: `+1 gold (${b.bonusGold[u.side]}/3 this battle)` });
      }
      break;
    }
    case 'barrageHit':
      hit(t, p.v, 'magic');
      return;
    case 'sunshot': {
      hit(t, p.v, 'phys');
      api.addEffect(b, t, 'blind', 2500, 0, u.id, ev);
      break;
    }
    case 'cinderfallHit': {
      const inside = (x) => p.cells.some((c) => c.r === x.r && c.c === x.c);
      ev.push({ type: 'burst', at: p.cells[Math.floor(p.cells.length / 2)], cells: p.cells, style: 'fire', big: true });
      for (const v of api.alive(b, 1 - u.side).filter(inside)) hit(v, p.v, 'magic');
      b.zones.push({ kind: 'fire', side: u.side, src: u.id, cells: p.cells, ms: 3000, value: p.v * 0.08 });
      ev.push({ type: 'zone', cells: p.cells, kind: 'fire', ms: 3000 });
      break;
    }
    case 'starfall': case 'meteor': case 'gravetoll': {
      const inside = (x) => p.cells.some((c) => c.r === x.r && c.c === x.c);
      const victims = api.alive(b, 1 - u.side).filter(inside);
      ev.push({ type: 'burst', at: p.cells[Math.floor(p.cells.length / 2)], cells: p.cells, style: p.ability === 'gravetoll' ? 'death' : p.ability === 'starfall' ? 'star' : 'fire', big: p.ability !== 'starfall' });
      for (const v of victims) {
        hit(v, p.v, 'magic');
        if (p.ability === 'starfall') api.stun(b, v, 1800, ev);
        if (p.ability === 'meteor') api.stun(b, v, 1200, ev);
      }
      if (p.ability === 'gravetoll' && u.alive) {
        out.heal += api.heal(b, u, out.dmg * 0.25, ev);
        raise(b, api, u, 2, ev);
      }
      if (!victims.length) ev.push({ type: 'dodged', src: p.src, name: def.name });
      break;
    }
    default: return;
  }
  ev.push({ type: 'abilityResult', src: p.src, name: def.name, ...out });
}
