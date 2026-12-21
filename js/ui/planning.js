// Planning-phase views: battlefield formation, bench, shop and encounter scouting.
import { Terrain } from './terrain.js';
import { h, cx } from './h.js';
import { UnitToken, ShopCard, Stars, hoverProps } from './components.js';
import { Portrait, GoldIcon, TraitIcon } from './art.js';
import { UNIT_BY_ID, RARITY } from '../data/units.js';
import { TRAITS } from '../data/traits.js';
import { RELIC_BY_ID } from '../data/relics.js';
import { BOARD_ROWS, BOARD_COLS, BENCH_SIZE, cellKey, boardCount, boardCap, ownedCopies } from '../logic/team.js';
import { sellValue, SHOP_ODDS, unitPrice } from '../logic/shop.js';
import { rerollCost, XP_COST, MAX_LEVEL } from '../logic/economy.js';
import { computeTraits } from '../logic/synergy.js';
import { victoryMod } from '../logic/run.js';

function dropHandlers(ui, dest) {
  return {
    onDragOver: (e) => { e.preventDefault(); e.dataTransfer.dropEffect = 'move'; },
    onDrop: (e) => { e.preventDefault(); const uid = e.dataTransfer.getData('text/uid'); if (uid) ui.moveTo(uid, dest); ui.setDragging(null); },
  };
}

export function PlanningBoard({ state, ui }) {
  // Tiles beside one of your Guardians are Guarded (−20% damage taken).
  const guardedCells = new Set();
  for (const [k, uid] of Object.entries(state.board)) {
    if (!UNIT_BY_ID[state.units[uid].defId].traits.includes('Guardian')) continue;
    const [gr, gc] = k.split('-').map(Number);
    for (let dr = -1; dr <= 1; dr++) for (let dc = -1; dc <= 1; dc++) if (dr || dc) guardedCells.add(`${gr + dr}-${gc + dc}`);
  }
  const enemyAt = {};
  for (const u of state.encounter.units) enemyAt[`${3 - u.r}-${u.c}`] = u;
  const rows = [];
  for (let gr = 0; gr < 8; gr++) {
    for (let c = 0; c < BOARD_COLS; c++) {
      if (gr < 4) {
        const e = enemyAt[`${gr}-${c}`];
        rows.push(h('div', { key: `e${gr}-${c}`, className: cx('cell enemy', (gr + c) % 2 && 'alt') },
          e ? h('div', { className: 'scout', style: { '--rar': RARITY[UNIT_BY_ID[e.defId].cost].color }, ...hoverProps(ui, { defId: e.defId, star: e.star }) },
            h(Portrait, { defId: e.defId, size: 100 }), h(Stars, { star: e.star })) : null));
      } else {
        const r = gr - 4;
        const uid = state.board[cellKey(r, c)];
        const dest = { zone: 'board', r, c };
        rows.push(h('div', {
          key: `p${r}-${c}`,
          className: cx('cell player', (gr + c) % 2 && 'alt', ui.selected && !uid && 'target', r === 0 && 'front', guardedCells.has(cellKey(r, c)) && 'guarded'),
          onClick: () => ui.slotClick(dest, uid ?? null),
          ...dropHandlers(ui, dest),
        }, uid ? h(UnitToken, { unit: state.units[uid], selected: ui.selected === uid, ui,
          warn: r === 0 && UNIT_BY_ID[state.units[uid].defId].range > 1 ? 'Ranged unit on the front line: it deals 35% less attack damage while enemies are adjacent.' : null }) : null));
      }
    }
  }
  return h('div', { className: 'board-wrap' },
    h('div', { className: 'board-label enemy-label' }, 'Enemy formation — scouted'),
    h('div', { className: 'board' }, h(Terrain), rows, h('div', { className: 'midline' })),
    h('div', { className: 'board-label' }, 'Your formation — front line faces the enemy'),
    h('div', { className: 'pos-legend' },
      h('span', null, h('b', { className: 'g' }, '◈ Guarded'), ' beside a Guardian: −20% damage taken'),
      h('span', null, h('b', { className: 'f' }, 'Flank'), ' melee hits from behind: +30%'),
      h('span', null, h('b', { className: 'p' }, 'Pressured'), ' ranged units in melee: −35% attack damage')),
  );
}

export function Bench({ state, ui }) {
  return h('section', { className: 'bench', 'aria-label': 'Bench' },
    h('div', { className: 'bench-head' }, h('h3', null, 'Bench'), h('span', { className: 'muted small' }, 'Drag units onto the battlefield, or click a unit then a tile.')),
    h('div', { className: 'bench-slots' },
      Array.from({ length: BENCH_SIZE }, (_, i) => {
        const uid = state.bench[i];
        const dest = { zone: 'bench', slot: i };
        return h('div', {
          key: i, className: cx('slot', ui.selected && !uid && 'target'),
          onClick: () => ui.slotClick(dest, uid ?? null),
          ...dropHandlers(ui, dest),
        }, uid ? h(UnitToken, { unit: state.units[uid], selected: ui.selected === uid, ui }) : null);
      })),
  );
}

export function ShopPanel({ state, ui, dispatch }) {
  const sel = ui.selected ? state.units[ui.selected] : null;
  const odds = SHOP_ODDS[state.level];
  const rc = state.freeRerolls > 0 ? 0 : rerollCost(state);
  return h('section', { className: 'shop' },
    h('div', { className: 'shop-controls' },
      h('button', { className: 'btn action', disabled: state.gold < rc, onClick: () => dispatch({ type: 'REROLL' }) },
        h('span', null, 'Reroll'), h('small', null, state.freeRerolls > 0 ? `${state.freeRerolls} free` : [h(GoldIcon, { key: 'g', size: 12 }), rc], h('kbd', null, 'D'))),
      h('button', { className: 'btn action', disabled: state.gold < XP_COST || state.level >= MAX_LEVEL, onClick: () => dispatch({ type: 'BUY_XP' }) },
        h('span', null, 'Buy XP'), h('small', null, h(GoldIcon, { size: 12 }), XP_COST, h('kbd', null, 'F'))),
      h('button', { className: cx('btn action lock', state.shopLocked && 'on'), onClick: () => dispatch({ type: 'TOGGLE_LOCK' }), 'aria-pressed': state.shopLocked },
        h('span', null, state.shopLocked ? 'Locked' : 'Lock'), h('small', null, state.shopLocked ? 'Kept for next battle' : 'Keep offers')),
      h('div', { className: 'odds', title: 'Shop odds by cost at your level' },
        odds.map((o, i) => h('span', { key: i, style: { color: RARITY[i + 1].color }, className: cx(!o && 'zero') }, `${o}%`))),
    ),
    h('div', { className: 'shop-cards' },
      state.shop.map((defId, i) => h(ShopCard, { key: i, defId, slot: i, gold: state.gold, ui, dispatch, owned: defId ? ownedCopies(state, defId) : 0, price: defId ? unitPrice(state, defId) : 0 })),
      h('div', {
        className: cx('sell-zone', (sel || ui.dragging) && 'armed'),
        ...dropHandlers(ui, { zone: 'sell' }),
      }, sel
        ? h('button', { className: 'btn sell', onClick: () => ui.sell(sel.uid) },
            'Sell ', UNIT_BY_ID[sel.defId].name, h('small', null, h(GoldIcon, { size: 12 }), '+', sellValue(sel, state)))
        : h('span', null, ui.dragging ? 'Drop here to sell' : 'Select or drag a unit here to sell it')),
    ),
  );
}

export function EncounterPanel({ state, dispatch, ui }) {
  const enc = state.encounter;
  const traits = computeTraits(enc.units.filter((u) => !UNIT_BY_ID[u.defId].boss)).filter((t) => t.tierIndex >= 0);
  const count = boardCount(state);
  const cap = boardCap(state);
  return h('section', { className: cx('panel encounter', enc.type) },
    h('div', { className: 'enc-kind' }, enc.type === 'boss' ? 'Boss' : enc.type === 'elite' ? 'Elite battle' : 'Battle', ` · Act ${state.act} · floor ${state.node ? Math.min(9, state.node.floor + 1) : 1}`),
    h('h2', null, enc.name),
    h('p', { className: 'muted' }, enc.subtitle),
    enc.intro ? h('p', { className: 'small boss-intro' }, enc.intro) : null,
    enc.affix ? h('div', { className: 'affix' }, h('b', null, RELIC_BY_ID[enc.affix].name), ' — ', RELIC_BY_ID[enc.affix].text) : null,
    victoryMod(state) > 0 ? h('div', { className: 'affix renown' }, h('b', null, 'Renown'), ` — your ${state.stats.wins} ${state.stats.wins === 1 ? 'victory has' : 'victories have'} made enemies ${Math.round(victoryMod(state) * 100)}% stronger in all stats.`) : null,
    state.mods?.some((m) => m.side === 'enemy') ? h('div', { className: 'affix curse' }, `Cursed: enemies are ${Math.round(state.mods.filter((m) => m.side === 'enemy').reduce((a, m) => a + m.value, 0) * 100)}% stronger`) : null,
    h('div', { className: 'enc-units' }, enc.units.map((u, i) =>
      h('div', { key: i, className: 'mini', style: { '--rar': RARITY[UNIT_BY_ID[u.defId].cost].color }, ...hoverProps(ui, { defId: u.defId, star: u.star }) },
        h(Portrait, { defId: u.defId, size: 40 }), h(Stars, { star: u.star, size: 'xs' })))),
    traits.length ? h('div', { className: 'enc-traits' }, traits.map((t) =>
      h('span', { key: t.name, className: 'chip', style: { '--tc': TRAITS[t.name].color } }, h(TraitIcon, { name: t.name, color: TRAITS[t.name].color, size: 13 }), `${t.name} ${t.count}`))) : null,
    state.phase === 'battle' ? h('p', { className: 'muted small battle-note' }, 'Battle in progress — the shop reopens afterwards.') : h('div', { className: 'deploy' },
      h('div', { className: cx('cap', count > cap && 'over', count === cap && 'full') }, h('b', null, `${count}/${cap}`), count > cap ? ' — too many, bench some' : ' units deployed'),
      (count < cap && state.bench.some(Boolean)) || count > cap ? h('button', { className: 'btn ghost small', onClick: () => dispatch({ type: 'AUTO_PLACE' }) }, count > cap ? 'Bench extras' : 'Auto-deploy') : null),
    state.phase === 'battle' ? null : h('button', { className: 'btn primary big', disabled: count === 0, onClick: () => dispatch({ type: 'START_BATTLE' }) },
      enc.type === 'boss' ? `Face ${enc.name.split(',')[0]}` : 'Begin battle', h('kbd', null, 'Space')),
    enc.type === 'boss' ? h('p', { className: 'muted small', style: { marginTop: 6 } }, 'Losing to a boss ends the run.') : null,
  );
}
