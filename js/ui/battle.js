// Battle view: plays back the real combat simulation tick by tick. Every
// visual is driven by an event the simulator emitted, timed in battle time,
// so what you see is what was calculated.
import { Terrain } from './terrain.js';
import { h, cx, useEffect, useRef, useState } from './h.js';
import { Portrait } from './art.js';
import { Stars, UnitTooltip } from './components.js';
import { makeBattle } from '../logic/run.js';
import { step, runToEnd, battleSummary, isGuarded, TICK_MS, MOVE_MS, GRID_ROWS, GRID_COLS } from '../logic/combat.js';
import { UNIT_BY_ID, RARITY } from '../data/units.js';
import { STATUS_INFO } from '../data/abilities.js';
import { projectCell, project } from './battle3d/camera.js';

const SPEEDS = [1, 2, 4];
const pctX = (c) => ((c + 0.5) / GRID_COLS) * 100;
const pctY = (r) => ((r + 0.5) / GRID_ROWS) * 100;
const STYLE_COLORS = {
  fire: '#ff7a2f', nature: '#8fe35a', holy: '#ffe9a0', shadow: '#c25bd6', charge: '#e8c79a', curse: '#b06bff',
  arrow: '#f1e6c8', slash: '#ff5a4a', star: '#fff4a0', poison: '#8fe35a', leap: '#ffb35c', death: '#9dff7a',
  lightning: '#9fd4ff', bolt: '#7fb2ff', fireball: '#ff7a2f', sunshot: '#fff0a8', heavy: '#c6ff8a',
};
const MOVE_DUR = { walk: MOVE_MS, kite: 300, dash: 140, leap: 220, charge: 200, blink: 0, pulled: 220, pushed: 200, flee: 380 };
// The 3D view is an optional preview. three.js and the models load only when it is switched on.
const VIEW_KEY = 'hollow-crown-view';
const savedView = () => { try { return localStorage.getItem(VIEW_KEY) === '3d'; } catch (e) { return false; } };
const keepView = (on) => { try { localStorage.setItem(VIEW_KEY, on ? '3d' : '2d'); } catch (e) { /* storage unavailable */ } };
const FX_DOM_3D = new Set(['num', 'banner']);   // in 3D, the rest of the effects are drawn by the 3D board
let webgl = null;
const webglOk = () => {
  if (webgl == null) { try { const c = document.createElement('canvas'); webgl = !!(c.getContext('webgl2') || c.getContext('webgl')); } catch (e) { webgl = false; } }
  return webgl;
};

const STATUS_GLYPH = { burn: '▲', poison: '●', bleed: '◆', weaken: '▼', taunt: '!', root: '#', empower: '✦', haste: '»', molten: '▲', blind: '◌', unstoppable: '■', stealth: '◐', ambush: '✧', protected: '◈', fear: '?', fury: '✹', marked: '⊕', spellblade: '✶' };

export function BattleView({ state, dispatch }) {
  const battleRef = useRef(null);
  const fxRef = useRef([]);
  const visRef = useRef({});
  const logRef = useRef([]);
  const [, setFrame] = useState(0);
  const [speed, setSpeed] = useState(1);
  const [paused, setPaused] = useState(false);
  const [hoverId, setHoverId] = useState(null);
  const [hoverRect, setHoverRect] = useState(null);
  const [runId, setRunId] = useState(0);
  const [view3d, setView3d] = useState(() => savedView() && webglOk());
  const [ready3d, setReady3d] = useState(false);
  const [note3d, setNote3d] = useState(null);
  const canvasRef = useRef(null);
  const board3dRef = useRef(null);
  const speedRef = useRef(1); speedRef.current = speed;
  const pausedRef = useRef(false); pausedRef.current = paused;

  const fresh = !battleRef.current || battleRef.current._runId !== runId;
  if (fresh) {
    battleRef.current = makeBattle(state);
    battleRef.current._runId = runId;
    fxRef.current = [];
    visRef.current = { shakeAt: -9999 };
    logRef.current = [];
  }
  const b = battleRef.current;
  if (fresh && b.startEvents?.length) { handleEvents(b.startEvents); }

  function log(entry) {
    logRef.current.unshift({ t: b.time, key: `${b.time}-${logRef.current.length}`, ...entry });
    if (logRef.current.length > 60) logRef.current.length = 60;
  }

  function handleEvents(events) {
    const t = b.time;
    const fx = fxRef.current;
    const vis = visRef.current;
    const set = (id, patch) => { vis[id] = { ...(vis[id] || {}), ...patch }; };
    let n = fx.length;
    const add = (f) => fx.push({ id: `${f.kind}${t}-${n++}`, born: t, ...f });
    for (const e of events) {
      switch (e.type) {
        case 'move': {
          set(e.id, { moveAt: t, moveKind: e.kind });
          if (!['walk', 'kite', 'flee'].includes(e.kind)) add({ kind: 'afterimage', life: 350, r: e.from.r, c: e.from.c, defId: b.units[e.id].defId, ally: b.units[e.id].side === 0 });
          if (e.kind === 'blink') { add({ kind: 'puff', life: 400, r: e.from.r, c: e.from.c, color: '#c25bd6' }); add({ kind: 'puff', life: 400, r: e.to.r, c: e.to.c, color: '#c25bd6' }); }
          if (e.kind === 'leap' || e.kind === 'charge' || e.kind === 'pushed') add({ kind: 'puff', life: 450, r: e.to.r, c: e.to.c, color: '#e8c79a' });
          break;
        }
        case 'attack': {
          const s = b.units[e.src], g = b.units[e.tgt];
          set(e.src, { atk: t, dx: Math.sign(g.c - s.c), dy: Math.sign(g.r - s.r) });
          if (!e.ranged) add({ kind: 'slash', life: 220, r: g.r, c: g.c, angle: Math.atan2(g.r - s.r, g.c - s.c), color: s.side === 0 ? '#fff2c4' : '#ffb3a8' });
          break;
        }
        case 'projectile': {
          const g = b.units[e.tgt];
          add({ kind: 'proj', life: e.flight, from: e.from, to: { r: g.r, c: g.c }, style: e.style, ally: b.units[e.src].side === 0 });
          break;
        }
        case 'miss': {
          const g = b.units[e.id];
          add({ kind: 'num', life: 700, r: g.r, c: g.c, text: 'Miss', cls: 'missnum', jitter: 0, dy: 6 });
          break;
        }
        case 'mana': {
          const g = b.units[e.id];
          add({ kind: 'num', life: 900, r: g.r, c: g.c, text: `+${Math.round(e.amount)} mana`, cls: 'mananum', jitter: 0, dy: 18 });
          break;
        }
        case 'tether': {
          const s = b.units[e.src];
          add({ kind: 'beam', life: 450, points: [{ r: s.r, c: s.c }, e.from], color: '#7bd36a' });
          break;
        }
        case 'impact':
          if (e.style === 'fireball' || e.style === 'curse') add({ kind: 'puff', life: 350, r: e.at.r, c: e.at.c, color: STYLE_COLORS[e.style] });
          break;
        case 'damage': {
          const g = b.units[e.id];
          if (!e.dot) set(e.id, { hit: t });
          const tag = e.flank ? 'Flank' : e.guarded ? 'Guarded' : null;
          add({ kind: 'num', life: e.dot ? 700 : 900, r: g.r, c: g.c, text: e.amount, tag, cls: cx(e.kind, e.crit && 'crit', e.ability && 'ab', e.dot && 'dot', e.dot && e.tag), jitter: (n * 37) % 44 - 22, dy: (n % 3) * 11 });
          if (e.crit && e.amount > 200) vis.shakeAt = t;
          break;
        }
        case 'heal': {
          const g = b.units[e.id];
          if (e.amount >= 8) add({ kind: 'num', life: 900, r: g.r, c: g.c, text: `+${e.amount}`, cls: 'healnum', jitter: (n * 23) % 24 - 12, dy: 0 });
          break;
        }
        case 'shield': {
          const g = b.units[e.id];
          add({ kind: 'num', life: 900, r: g.r, c: g.c, text: `◈ ${e.amount}`, cls: 'shieldnum', jitter: 0, dy: 14 });
          break;
        }
        case 'castStart': {
          const s = b.units[e.src];
          set(e.src, { castAt: t, castMs: e.ms, castName: e.name, castStyle: e.style });
          add({ kind: 'banner', life: Math.max(900, e.ms + 500), r: s.r, c: s.c, text: e.name, color: STYLE_COLORS[e.style] || '#fff', follow: e.src });
          break;
        }
        case 'ability': {
          const s = b.units[e.src];
          const color = STYLE_COLORS[e.style] || '#fff';
          set(e.src, { castFire: t });
          if (e.telegraph) add({ kind: 'cells', life: e.ms, cells: e.telegraph, color, variant: 'telegraph' });
          if (e.zone) add({ kind: 'cells', life: e.ms, cells: e.zone, color, variant: e.zoneKind });
          if (e.line) add({ kind: 'beam', life: 350, points: [{ r: s.r, c: s.c }, e.line[e.line.length - 1]], color });
          if (e.chain) add({ kind: 'beam', life: 450, points: e.chain, color, zigzag: e.style === 'lightning' });
          if (e.path) add({ kind: 'cells', life: 400, cells: e.path, color, variant: 'path' });
          if (e.targets) for (const id of e.targets) { const g = b.units[id]; add({ kind: 'beam', life: 400, points: [{ r: s.r, c: s.c }, { r: g.r, c: g.c }], color }); }
          if (e.radius) add({ kind: 'ring', life: 600, r: (e.at || s).r, c: (e.at || s).c, color, big: Math.min(5, e.radius * 2 + 1) });
          break;
        }
        case 'burst': {
          const color = STYLE_COLORS[e.style] || '#fff';
          add({ kind: 'ring', life: 650, r: e.at.r, c: e.at.c, color, big: e.cells ? Math.sqrt(e.cells.length) + 0.4 : 1.6 });
          if (e.cells) add({ kind: 'cells', life: 450, cells: e.cells, color, variant: 'blast' });
          if (e.big) vis.shakeAt = t;
          break;
        }
        case 'status':
          if (e.kind === 'stun') { const g = b.units[e.id]; add({ kind: 'num', life: 800, r: g.r, c: g.c, text: 'Stunned', cls: 'statusnum', jitter: 0, dy: 26 }); }
          if (e.kind === 'root') { const g = b.units[e.id]; add({ kind: 'cells', life: 600, cells: [{ r: g.r, c: g.c }], color: '#7bd36a', variant: 'vines' }); }
          break;
        case 'summon': {
          const s = b.units[e.id];
          add({ kind: 'ring', life: 700, r: s.r, c: s.c, color: '#9dff7a', big: 1.2 });
          set(e.id, { born: t });
          if (e.relic) log({ kind: 'relicproc', side: s.side, unit: e.relic, name: '', text: `${s.name} joins the fight` });
          break;
        }
        case 'death': {
          const g = b.units[e.id];
          set(e.id, { died: t });
          add({ kind: 'shards', life: 700, r: g.r, c: g.c, color: g.side === 0 ? '#9ad4a2' : '#ff9a8a' });
          log({ kind: 'death', side: g.side, text: `${g.name} fell`, by: b.units[e.src]?.name });
          break;
        }
        case 'revive': {
          const g = b.units[e.id];
          set(e.id, { died: null });
          add({ kind: 'banner', life: 1400, r: g.r, c: g.c, text: 'Phoenix rebirth!', color: '#ff9a3d', follow: e.id });
          add({ kind: 'ring', life: 900, r: g.r, c: g.c, color: '#ff7a2f', big: 1.8 });
          log({ kind: 'revive', side: g.side, text: `${g.name} rose from the ashes` });
          break;
        }
        case 'relic':
          log({ kind: 'relicproc', side: e.side, unit: e.name, name: '', text: e.text });
          break;
        case 'enrage': {
          const g = b.units[e.id];
          vis.shakeAt = t;
          add({ kind: 'banner', life: 1600, r: g.r, c: g.c, text: 'Enraged!', color: '#ff5a4a', follow: e.id });
          add({ kind: 'ring', life: 900, r: g.r, c: g.c, color: '#ff3a2a', big: 2.6 });
          log({ kind: 'death', side: g.side, text: `${g.name} enters a second phase`, by: null });
          break;
        }
        case 'abilityResult': {
          const s = b.units[e.src];
          const parts = [];
          if (e.dmg) parts.push(`${Math.round(e.dmg)} damage${e.hits > 1 ? ` to ${e.hits}` : ''}`);
          if (e.heal >= 1) parts.push(`${Math.round(e.heal)} healed`);
          if (!parts.length && e.hits) parts.push(`${e.hits} affected`);
          log({ kind: 'cast', side: s.side, unit: s.name, defId: s.defId, name: e.name, text: parts.join(', ') || 'cast' });
          break;
        }
        case 'dodged':
          log({ kind: 'dodge', side: b.units[e.src].side, unit: b.units[e.src].name, defId: b.units[e.src].defId, name: e.name, text: 'missed — every target moved away' });
          break;
        default: break;
      }
    }
    fxRef.current = fx.filter((f) => b.time - f.born < f.life);
    board3dRef.current?.onEvents(events);
  }

  // Main loop: advance the fixed-tick simulation at the chosen speed.
  useEffect(() => {
    let raf, last = performance.now(), acc = 0;
    const loop = (now) => {
      const dt = Math.min(100, now - last);
      last = now;
      if (!pausedRef.current && !b.over) {
        acc += dt * speedRef.current;
        while (acc >= TICK_MS && !b.over) {
          handleEvents(step(b));
          acc -= TICK_MS;
        }
      }
      fxRef.current = fxRef.current.filter((f) => b.time - f.born < f.life);
      const board3d = board3dRef.current;
      if (board3d) {
        try { board3d.frame(pausedRef.current ? 0 : dt / 1000, speedRef.current, visRef.current, fxRef.current); }
        catch (err) { console.error('[3D] frame failed, back to 2D', err); drop3d('The 3D view hit an error, so the battle is back in 2D.'); }
      }
      setFrame((f) => (f + 1) % 1e9);
      raf = requestAnimationFrame(loop);
    };
    raf = requestAnimationFrame(loop);
    return () => cancelAnimationFrame(raf);
  }, [b]);

  // Start the 3D board when the switch is on; fall back to 2D if anything fails.
  useEffect(() => {
    if (!view3d) return undefined;
    let board = null, gone = false;
    import('./battle3d/board3d.js').then(({ Board3D }) => {
      if (gone || !canvasRef.current) return;
      board = new Board3D(canvasRef.current);
      board.reset(battleRef.current);
      board3dRef.current = board;
      setReady3d(true);
    }).catch((err) => { console.error('[3D] could not start', err); if (!gone) drop3d('The 3D view could not start here, so the battle is shown in 2D.'); });
    return () => { gone = true; board3dRef.current = null; setReady3d(false); board?.dispose(); };
  }, [view3d]);

  // Replay builds a new battle: the 3D board starts over with it.
  useEffect(() => { board3dRef.current?.reset(b); }, [b]);

  function drop3d(text) {
    board3dRef.current = null;
    setView3d(false); keepView(false); setNote3d(text);
  }
  function toggle3d() {
    const on = !view3d;
    setView3d(on); keepView(on); setNote3d(null);
  }

  useEffect(() => {
    const onKey = (e) => {
      if (e.code === 'Space') { e.preventDefault(); if (b.over) collect(); else setPaused((p) => !p); }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  });

  function skip() {
    while (!b.over) handleEvents(step(b));
    fxRef.current = [];
    setFrame((f) => f + 1);
  }
  function replay() { setPaused(false); setRunId((x) => x + 1); }
  function collect() { dispatch({ type: 'BATTLE_DONE', summary: battleSummary(b) }); }

  const dur = (ms) => `${ms / speed}ms`;
  const anim = (f) => ({ animationDuration: dur(f.life), animationDelay: `-${(b.time - f.born) / speed}ms` });
  const vis = visRef.current;
  const hovered = hoverId != null ? b.units[hoverId] : null;
  const shaking = b.time - vis.shakeAt < 300;
  const is3d = view3d && ready3d;
  // Where something sits in the board box, in percent: grid math in 2D, the 3D camera in 3D.
  const at = (r, c, height = 0.9) => (is3d ? projectCell(r, c, height) : { x: pctX(c), y: pctY(r) });
  const unitAt = (u, height) => {
    const w = is3d ? board3dRef.current?.unitWorld(u.id) : null;
    return w ? project({ x: w.x, y: height, z: w.z }) : at(u.r, u.c, height);
  };

  return h('div', { className: 'battle' },
    h('div', { className: 'battle-bar' },
      h('div', { className: 'vs' }, h('b', null, 'Your warband'), h('span', { className: 'muted' }, ' vs '), h('b', { className: 'foe' }, state.encounter.name)),
      h('div', { className: cx('clock', b.time > 40000 && 'overtime') }, `${(b.time / 1000).toFixed(1)}s`, b.time > 40000 ? h('small', null, ' overtime') : null),
      h('div', { className: 'controls' },
        h('button', { className: cx('btn small', paused && 'on'), onClick: () => setPaused((p) => !p), disabled: b.over, 'aria-pressed': paused }, paused ? 'Resume' : 'Pause'),
        SPEEDS.map((s) => h('button', { key: s, className: cx('btn small', speed === s && 'on'), onClick: () => setSpeed(s), 'aria-pressed': speed === s }, `${s}×`)),
        h('button', { className: 'btn small', onClick: skip, disabled: b.over }, 'Skip'),
        h('button', { className: 'btn small ghost', onClick: replay, title: 'Replays the identical battle from the same seed' }, 'Replay'),
        h('button', { className: cx('btn small', view3d && 'on'), onClick: toggle3d, disabled: !webglOk(), 'aria-pressed': view3d,
          title: webglOk() ? '3D battle view (preview). Units without a model yet appear as cards.' : 'This browser cannot show 3D' }, '3D'))),
    h('div', { className: 'battle-main' },
      h('div', { className: 'board-wrap' },
        h('div', { key: shaking ? `s${vis.shakeAt}` : 'still', className: cx('board battle-board', shaking && 'shake', is3d && 'board3d') },
          h(Terrain),
          Array.from({ length: GRID_ROWS * GRID_COLS }, (_, i) => {
            const r = Math.floor(i / GRID_COLS), c = i % GRID_COLS;
            return h('div', { key: i, className: cx('cell', r < 4 ? 'enemy' : 'player', (r + c) % 2 && 'alt') });
          }),
          h('div', { className: 'midline' }),
          view3d ? h('canvas', { ref: canvasRef, className: cx('board3d-canvas', !ready3d && 'loading'), 'aria-label': '3D battlefield' }) : null,
          h('div', { className: 'layer' },
            // Ground effects first so units stand on top of them.
            is3d ? null : fxRef.current.filter((f) => f.kind === 'cells').map((f) => f.cells.map((cell, i) =>
              h('div', { key: `${f.id}-${i}`, className: cx('fxcell', f.variant), style: { left: `${(cell.c / GRID_COLS) * 100}%`, top: `${(cell.r / GRID_ROWS) * 100}%`, '--pc': f.color, ...anim(f) } }))),
            is3d ? null : fxRef.current.filter((f) => f.kind === 'afterimage').map((f) =>
              h('div', { key: f.id, className: cx('afterimage', f.ally ? 'ally' : 'foe'), style: { left: `${pctX(f.c)}%`, top: `${pctY(f.r)}%`, ...anim(f) } }, h(Portrait, { defId: f.defId, size: 60 }))),
            b.units.map((u) => renderUnit(u)),
            is3d ? null : h('svg', { className: 'beams', viewBox: `0 0 ${GRID_COLS} ${GRID_ROWS}`, preserveAspectRatio: 'none' },
              fxRef.current.filter((f) => f.kind === 'beam').map((f) => h('polyline', {
                key: f.id, className: cx('beam', f.zigzag && 'zig'),
                points: beamPoints(f.points, f.zigzag, f.born),
                style: { '--pc': f.color, stroke: f.color, ...anim(f) },
              }))),
            (is3d ? fxRef.current.filter((f) => FX_DOM_3D.has(f.kind)) : fxRef.current).map((f) => renderFx(f)),
          ),
          paused && !b.over ? h('div', { className: 'paused-veil' }, h('span', null, 'Paused')) : null,
          b.over ? h(BattleResult, { b, onCollect: collect, onReplay: replay }) : null,
        ),
        note3d ? h('p', { className: 'note3d small', role: 'status' }, note3d) : null,
        h('p', { className: 'seed muted small' }, `Battle seed ${b.seed.toString(16).toUpperCase()} · deterministic — Replay re-runs the identical fight`),
      ),
      h(CombatLog, { entries: logRef.current }),
    ),
    hovered ? h(UnitTooltip, { hover: { defId: hovered.defId, star: hovered.star, rect: hoverRect }, live: hovered, guarded: isGuarded(b, hovered) }) : null,
  );

  function renderUnit(u) {
    if (is3d) return renderUnit3d(u);
    const v = vis[u.id] || {};
    const deadFor = !u.alive ? (v.died != null ? b.time - v.died : 9999) : -1;
    if (deadFor > 600) return null;
    const def = UNIT_BY_ID[u.defId];
    const hpPct = Math.max(0, (u.hp / u.maxHp) * 100);
    const shPct = Math.min(100, (u.shield / u.maxHp) * 100);
    const recentAtk = v.atk != null && b.time - v.atk < 250;
    const recentHit = v.hit != null && b.time - v.hit < 150;
    const moving = v.moveAt != null && b.time - v.moveAt < 500;
    const moveDur = moving ? MOVE_DUR[v.moveKind] ?? MOVE_MS : MOVE_MS;
    const casting = !!u.casting;
    const castPct = casting && v.castMs ? Math.min(100, ((b.time - v.castAt) / v.castMs) * 100) : 0;
    const guarded = u.alive && isGuarded(b, u);
    const statuses = [...new Set(u.effects.map((e) => e.kind))];
    return h('div', {
      key: u.id,
      className: cx('bunit', u.side === 0 ? 'ally' : 'foe', !u.alive && 'dying', u.boss && 'boss', u.enraged && 'enraged', u.summon && 'summon', u.stun > 0 && 'stunned', casting && 'casting', v.castFire != null && b.time - v.castFire < 300 && 'cast-fire', moving && v.moveKind !== 'walk' && 'dashing', u.effects.some((e) => e.kind === 'burn') && 'burning', u.effects.some((e) => e.kind === 'poison') && 'poisoned',
        u.effects.some((e) => e.kind === 'stealth') && 'stealthed', u.effects.some((e) => e.kind === 'unstoppable') && 'unstoppable',
        u.effects.some((e) => e.kind === 'marked') && 'marked', u.effects.some((e) => e.kind === 'fury') && 'kindled', u.effects.some((e) => e.kind === 'fear') && 'feared'),
      style: { left: `${pctX(u.c)}%`, top: `${pctY(u.r)}%`, transitionDuration: dur(moveDur), '--rar': RARITY[def.cost].color, '--cc': STYLE_COLORS[v.castStyle] || '#7fb2ff' },
      onMouseEnter: (e) => { setHoverId(u.id); setHoverRect(e.currentTarget.getBoundingClientRect()); },
      onMouseLeave: () => setHoverId(null),
    },
      h('div', { className: 'bars' },
        h('div', { className: 'hpbar' }, h('i', { style: { width: `${hpPct}%` } }), shPct > 0 ? h('s', { style: { width: `${shPct}%` } }) : null),
        h('div', { className: cx('manabar', (u.manaLock > 0 || u.castCd > 0) && 'locked') }, h('i', { style: { width: `${Math.min(100, (u.mana / u.maxMana) * 100)}%` } }))),
      h('div', {
        key: recentAtk ? `a${v.atk}` : 'idle',
        className: cx('bbody', recentAtk && u.range === 1 && 'lunge', recentAtk && u.range > 1 && 'recoil'),
        style: { '--dx': v.dx || 0, '--dy': v.dy || 0, animationDuration: dur(240) },
      },
        h(Portrait, { defId: u.defId, size: 100 }),
        recentHit ? h('div', { key: `h${v.hit}`, className: 'hitflash' }) : null),
      casting ? h('div', { className: 'castbar' }, h('i', { style: { width: `${castPct}%` } })) : null,
      h('div', { className: 'status-row' },
        guarded ? h('span', { className: 'st guard', title: 'Guarded: −20% damage taken' }, '◈') : null,
        statuses.map((k) => h('span', { key: k, className: 'st', style: { '--sc': STATUS_INFO[k]?.color }, title: STATUS_INFO[k]?.label }, STATUS_GLYPH[k] || '•'))),
      h(Stars, { star: u.star, size: 'xs' }),
      u.stun > 0 ? h('div', { className: 'stun-ico' }, '✦ ✦') : null,
    );
  }

  // In 3D the model or card is on the canvas; this is just its health and mana bars, statuses and stars.
  function renderUnit3d(u) {
    if (!u.alive) return null;
    const v = vis[u.id] || {};
    const def = UNIT_BY_ID[u.defId];
    const p = unitAt(u, board3dRef.current?.overlayHeight(u.id) ?? (u.boss ? 1.8 : 1.45));
    const casting = !!u.casting;
    const castPct = casting && v.castMs ? Math.min(100, ((b.time - v.castAt) / v.castMs) * 100) : 0;
    const guarded = isGuarded(b, u);
    const statuses = [...new Set(u.effects.map((e) => e.kind))];
    return h('div', {
      key: u.id,
      className: cx('bunit u3d', u.side === 0 ? 'ally' : 'foe', u.boss && 'boss', casting && 'casting', u.stun > 0 && 'stunned', u.effects.some((e) => e.kind === 'stealth') && 'stealthed'),
      style: { left: `${p.x}%`, top: `${p.y}%`, '--rar': RARITY[def.cost].color, '--cc': STYLE_COLORS[v.castStyle] || '#7fb2ff' },
      onMouseEnter: (e) => { setHoverId(u.id); setHoverRect(e.currentTarget.getBoundingClientRect()); },
      onMouseLeave: () => setHoverId(null),
    },
      h('div', { className: 'bars' },
        h('div', { className: 'hpbar' }, h('i', { style: { width: `${Math.max(0, (u.hp / u.maxHp) * 100)}%` } }), u.shield > 0 ? h('s', { style: { width: `${Math.min(100, (u.shield / u.maxHp) * 100)}%` } }) : null),
        h('div', { className: cx('manabar', (u.manaLock > 0 || u.castCd > 0) && 'locked') }, h('i', { style: { width: `${Math.min(100, (u.mana / u.maxMana) * 100)}%` } }))),
      casting ? h('div', { className: 'castbar' }, h('i', { style: { width: `${castPct}%` } })) : null,
      h('div', { className: 'status-row' },
        guarded ? h('span', { className: 'st guard', title: 'Guarded: −20% damage taken' }, '◈') : null,
        statuses.map((k) => h('span', { key: k, className: 'st', style: { '--sc': STATUS_INFO[k]?.color }, title: STATUS_INFO[k]?.label }, STATUS_GLYPH[k] || '•'))),
      h(Stars, { star: u.star, size: 'xs' }),
      u.stun > 0 ? h('div', { className: 'stun-ico' }, '✦ ✦') : null,
    );
  }

  function renderFx(f) {
    const a = anim(f);
    switch (f.kind) {
      case 'num': {
        const p = at(f.r, f.c, 0.85);
        return h('div', { key: f.id, className: cx('dmgnum', f.cls), style: { left: `calc(${p.x}% + ${f.jitter}px)`, top: `calc(${p.y}% - ${f.dy || 0}px)`, ...a } },
          f.text, f.tag ? h('small', { className: f.tag.toLowerCase() }, f.tag) : null);
      }
      case 'proj': {
        const angle = Math.atan2(f.to.r - f.from.r, f.to.c - f.from.c);
        return h('div', { key: f.id, className: cx('proj', f.style, f.ally ? 'ally' : 'foe'), style: {
          '--x0': `${pctX(f.from.c)}%`, '--y0': `${pctY(f.from.r)}%`, '--x1': `${pctX(f.to.c)}%`, '--y1': `${pctY(f.to.r)}%`,
          '--ang': `${angle}rad`, '--pc': STYLE_COLORS[f.style] || '#fff', ...a } }, h('i'));
      }
      case 'ring':
        return h('div', { key: f.id, className: 'ring', style: { left: `${pctX(f.c)}%`, top: `${pctY(f.r)}%`, '--pc': f.color, '--big': f.big, ...a } });
      case 'puff':
        return h('div', { key: f.id, className: 'puff', style: { left: `${pctX(f.c)}%`, top: `${pctY(f.r)}%`, '--pc': f.color, ...a } });
      case 'slash':
        return h('div', { key: f.id, className: 'slash', style: { left: `${pctX(f.c)}%`, top: `${pctY(f.r)}%`, '--ang': `${f.angle}rad`, '--pc': f.color, ...a } });
      case 'shards':
        return h('div', { key: f.id, className: 'shards', style: { left: `${pctX(f.c)}%`, top: `${pctY(f.r)}%`, '--pc': f.color, ...a } },
          Array.from({ length: 8 }, (_, i) => h('i', { key: i, style: { '--a': `${i * 45}deg` } })));
      case 'banner': {
        const u = f.follow != null ? b.units[f.follow] : null;
        const p = u ? unitAt(u, (board3dRef.current?.overlayHeight(u.id) ?? 1.45) + 0.45) : at(f.r, f.c, 1.9);
        return h('div', { key: f.id, className: 'ab-banner', style: { left: `${p.x}%`, top: `${p.y}%`, '--pc': f.color, ...a } }, f.text);
      }
      default: return null;
    }
  }
}

function beamPoints(points, zigzag, seed) {
  const pts = [];
  points.forEach((p, i) => {
    if (zigzag && i > 0) {
      const q = points[i - 1];
      for (let k = 1; k < 4; k++) {
        const t = k / 4;
        const off = (((seed / 100 + i * 7 + k * 13) % 5) - 2) * 0.09;
        pts.push(`${q.c + 0.5 + (p.c - q.c) * t + off},${q.r + 0.5 + (p.r - q.r) * t - off}`);
      }
    }
    pts.push(`${p.c + 0.5},${p.r + 0.5}`);
  });
  return pts.join(' ');
}

function CombatLog({ entries }) {
  return h('aside', { className: 'combat-log', 'aria-label': 'Combat log' },
    h('h3', null, 'Combat log'),
    !entries.length ? h('p', { className: 'muted small' }, 'Abilities, kills and revivals appear here as they happen.') : null,
    h('ol', null, entries.slice(0, 14).map((e) =>
      h('li', { key: e.key, className: cx(e.kind, e.side === 0 ? 'ally' : 'foe') },
        h('span', { className: 'lt' }, `${(e.t / 1000).toFixed(1)}s`),
        e.kind === 'cast' || e.kind === 'dodge' || e.kind === 'relicproc'
          ? h('span', null, h('b', null, e.unit), e.name ? [' — ', h('em', { key: 'n' }, e.name)] : null, h('span', { className: 'lr' }, e.text))
          : h('span', null, h('b', null, e.text), e.by ? h('span', { className: 'lr' }, `by ${e.by}`) : null)))),
  );
}

function BattleResult({ b, onCollect, onReplay }) {
  const sum = battleSummary(b);
  const mine = sum.units.filter((u) => u.side === 0 && !u.summon).sort((a, c) => c.dmgDealt - a.dmgDealt);
  const max = Math.max(1, ...mine.map((u) => u.dmgDealt));
  const won = sum.winner === 'player';
  return h('div', { className: cx('result', won ? 'won' : 'lost') },
    h('div', { className: 'result-card' },
      h('div', { className: 'result-title' }, won ? 'Victory' : sum.winner === 'draw' ? 'Stalemate' : 'Defeat'),
      h('p', { className: 'muted' }, won ? `The field is yours after ${(b.time / 1000).toFixed(1)} seconds.` : sum.winner === 'draw' ? 'Time ran out before either side broke.' : 'Your warband was broken.'),
      h('h4', null, 'Damage dealt'),
      h('div', { className: 'dmg-chart' }, mine.map((u) =>
        h('div', { key: u.id, className: cx('dmg-row', !u.alive && 'fallen') },
          h(Portrait, { defId: u.defId, size: 28 }),
          h('span', { className: 'dmg-name' }, u.name, ' ', h(Stars, { star: u.star, size: 'xs' })),
          h('div', { className: 'dmg-track' }, h('i', { style: { width: `${(u.dmgDealt / max) * 100}%` } })),
          h('b', null, u.dmgDealt),
          h('span', { className: 'dmg-sub' }, `${u.casts} cast${u.casts === 1 ? '' : 's'}${u.healed ? ` · ${u.healed} healed` : ''}`)))),
      h('div', { className: 'result-actions' },
        h('button', { className: 'btn ghost', onClick: onReplay }, 'Watch again'),
        h('button', { className: 'btn primary', onClick: onCollect, autoFocus: true }, 'Continue', h('kbd', null, 'Space'))),
    ));
}
