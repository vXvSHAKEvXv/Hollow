// Shared presentational components: unit tokens, shop cards, tooltips,
// synergy list, relic bar and the top bar.
import { h, cx, useLayoutEffect, useRef, useState } from './h.js';
import { Portrait, TraitIcon, RelicIcon, GoldIcon, HeartIcon } from './art.js';
import { UNIT_BY_ID, RARITY, unitStats, abilityText, unitRole, ROLE_INFO, manaRegen, JOB_INFO } from '../data/units.js';
import { TRAITS } from '../data/traits.js';
import { RELIC_BY_ID } from '../data/relics.js';
import { CHARACTER_BY_ID } from '../data/characters.js';
import { XP_TO_LEVEL, MAX_LEVEL } from '../logic/economy.js';

export const UIContext = React.createContext(null);

export function Stars({ star, size = 'sm' }) {
  return h('span', { className: cx('stars', 'stars-' + size, 'star' + star), 'aria-label': `${star} star` },
    Array.from({ length: star }, (_, i) => h('span', { key: i }, '★')));
}

export function hoverProps(ui, info) {
  return {
    onMouseEnter: (e) => ui.setHover({ ...info, rect: e.currentTarget.getBoundingClientRect() }),
    onMouseLeave: () => ui.setHover(null),
  };
}

// A unit on the bench or the board during planning.
export function UnitToken({ unit, selected, ui, warn }) {
  const def = UNIT_BY_ID[unit.defId];
  const rar = RARITY[def.cost];
  return h('div', {
    className: cx('token', selected && 'selected', 'star' + unit.star),
    style: { '--rar': rar.color },
    draggable: true,
    onDragStart: (e) => { e.dataTransfer.setData('text/uid', unit.uid); e.dataTransfer.effectAllowed = 'move'; ui.setDragging(unit.uid); ui.setHover(null); },
    onDragEnd: () => ui.setDragging(null),
    ...hoverProps(ui, { defId: unit.defId, star: unit.star, uid: unit.uid }),
  },
    h(Portrait, { defId: unit.defId, size: 100 }),
    h(Stars, { star: unit.star }),
    h('span', { className: 'token-cost' }, def.cost),
    warn ? h('span', { className: 'warn', title: warn }, '!') : null,
  );
}

export function ShopCard({ defId, slot, gold, ui, dispatch, owned, disabled, price }) {
  if (!defId) return h('div', { className: 'shop-card empty' }, h('span', null, 'Sold'));
  const def = UNIT_BY_ID[defId];
  const rar = RARITY[def.cost];
  price = price ?? def.cost;
  const afford = gold >= price;
  return h('button', {
    className: cx('shop-card', 'cost' + def.cost, !afford && 'poor', owned && 'owned'),
    style: { '--rar': rar.color },
    disabled,
    onClick: () => dispatch({ type: 'BUY', slot }),
    'aria-label': `Buy ${def.name} for ${price} gold`,
    ...hoverProps(ui, { defId, star: 1 }),
  },
    h('div', { className: 'card-art' },
      h(Portrait, { defId, size: 160 }),
      owned ? h('span', { className: 'owned-tag' }, `Owned ×${owned}`) : null,
      // name and role sit over the bottom third of the portrait only
      h('div', { className: 'card-body' },
        h('div', { className: 'card-name' }, def.name),
        h('div', { className: 'card-job' }, def.job))),
    h('div', { className: 'card-foot' },
      h('div', { className: 'card-traits' }, def.traits.map((t) =>
        h('span', { key: t, className: 'chip', style: { '--tc': TRAITS[t].color } }, h(TraitIcon, { name: t, color: TRAITS[t].color, size: 12 }), t))),
      h('div', { className: cx('card-cost', price < def.cost && 'discount') }, h(GoldIcon, { size: 14 }), price)),
  );
}

// Floating detailed tooltip for whatever unit is hovered.
export function UnitTooltip({ hover, live, guarded }) {
  const ref = useRef(null);
  const [pos, setPos] = useState({ left: -9999, top: 0 });
  useLayoutEffect(() => {
    if (!hover || !ref.current) return;
    const r = hover.rect;
    const t = ref.current.getBoundingClientRect();
    const W = window.innerWidth, H = window.innerHeight;
    let left = r.right + 10;
    let top = r.top + r.height / 2 - t.height / 2;
    if (left + t.width > W - 8) left = r.left - t.width - 10;
    if (left < 8) {
      left = Math.max(8, Math.min(W - t.width - 8, r.left + r.width / 2 - t.width / 2));
      top = r.top - t.height - 10;
      if (top < 8) top = r.bottom + 10;
    }
    top = Math.max(8, Math.min(H - t.height - 8, top));
    setPos({ left, top });
  }, [hover]);
  if (!hover) return null;
  const def = UNIT_BY_ID[hover.defId];
  const base = unitStats(hover.defId, hover.star);
  // In battle, show the unit's effective stats after traits and relics.
  const st = live ? { ...base, hp: live.maxHp, ad: live.ad, as: live.baseAs, armor: live.armor, mr: live.mr } : base;
  const ab = abilityText(hover.defId, hover.star);
  const rar = RARITY[def.cost];
  const stat = (label, value) => h('div', { className: 'tt-stat' }, h('span', null, label), h('b', null, value));
  return h('div', { ref, className: 'tooltip', style: { left: pos.left, top: pos.top, '--rar': rar.color }, role: 'tooltip' },
    h('div', { className: 'tt-head' },
      h(Portrait, { defId: hover.defId, size: 64 }),
      h('div', null,
        h('div', { className: 'tt-name' }, def.name, ' ', h(Stars, { star: hover.star })),
        h('div', { className: 'tt-title' }, def.title, def.job ? h('span', { className: 'tt-job' }, ` · ${def.job}`) : null),
        h('div', { className: 'tt-rar' }, def.boss ? 'Boss' : `${rar.name} · `, def.boss ? null : h(GoldIcon, { size: 12 }), def.boss ? null : ` ${def.cost}`))),
    live ? h('div', { className: 'tt-live' }, `Health ${Math.ceil(live.hp)} / ${live.maxHp}`, live.shield > 0 ? ` · Shield ${Math.round(live.shield)}` : '', ` · Mana ${Math.floor(live.mana)} / ${live.maxMana}`) : null,
    h('div', { className: 'tt-stats' },
      stat('Health', st.hp), stat('Attack', st.ad), stat('Atk speed', st.as.toFixed(2)),
      stat('Range', st.range === 1 ? 'Melee' : st.range), stat('Armor', Math.round(st.armor)), stat('Magic res', Math.round(st.mr))),
    h('div', { className: 'tt-role' },
      JOB_INFO[def.job] ? h('div', { style: { marginBottom: 3 } }, h('b', null, def.job), ' — ', JOB_INFO[def.job]) : null,
      h('b', null, ROLE_INFO[unitRole(hover.defId)].label), ' — ', ROLE_INFO[unitRole(hover.defId)].text,
      def.traits.includes('Guardian') ? ' Allies beside it are Guarded (−20% damage taken) and it peels enemies off your backline.' : '',
      guarded ? h('div', { style: { color: '#9fc8ff', marginTop: 3 } }, '◈ Guarded right now') : null),
    h('div', { className: 'tt-traits' }, def.traits.map((t) =>
      h('div', { key: t, className: 'tt-trait' }, h(TraitIcon, { name: t, color: TRAITS[t].color, size: 16 }),
        h('div', null, h('b', { style: { color: TRAITS[t].color } }, t), h('span', null, TRAITS[t].desc))))),
    h('div', { className: 'tt-ability' },
      h('div', { className: 'tt-ab-name' }, ab.name, h('span', null, `${st.mana} mana`)),
      h('p', null, ab.text),
      def.ability !== 'none' ? h('div', { className: 'tt-ab-meta' }, `${(ab.cast / 1000).toFixed(1)}s cast · ${(ab.cd / 1000).toFixed(1)}s cooldown · mana from attacks (10) and damage taken${manaRegen(hover.defId) ? ` · +${manaRegen(hover.defId)} mana/s` : ''}`) : null),
  );
}

export function SynergyPanel({ traits, title = 'Synergies', compact, empty = 'Deploy units to awaken their traits.' }) {
  return h('section', { className: cx('panel synergies', compact && 'compact') },
    h('h3', null, title),
    !traits.length ? h('p', { className: 'muted small' }, empty) : null,
    h('ul', null, traits.map((t) => {
      const def = TRAITS[t.name];
      const active = t.tierIndex >= 0;
      return h('li', { key: t.name, className: cx('syn', active && 'active', active && 'tier' + t.tierIndex), style: { '--tc': def.color } },
        h('span', { className: 'syn-badge' }, h(TraitIcon, { name: t.name, color: active ? '#140f0a' : def.color, size: 18 })),
        h('div', { className: 'syn-main' },
          h('div', { className: 'syn-top' },
            h('b', null, t.name),
            h('span', { className: 'syn-steps' }, def.tiers.map((tier, i) =>
              h('span', { key: i, className: cx(t.count >= tier.count && 'on') }, tier.count)))),
          compact ? null : h('div', { className: 'syn-desc' }, active ? t.tier.text : `${t.count}/${t.next.count} — ${t.next.text}`)),
        h('span', { className: 'syn-count' }, t.count));
    })),
  );
}

export function RelicBar({ relics, ui }) {
  relics = relics.filter((id) => RELIC_BY_ID[id] && RELIC_BY_ID[id].rarity !== 'passive');
  if (!relics.length) return h('div', { className: 'relic-bar empty muted small' }, 'No relics yet');
  return h('div', { className: 'relic-bar' }, relics.map((id) => {
    const r = RELIC_BY_ID[id];
    return h('div', {
      key: id, className: 'relic', tabIndex: 0, 'aria-label': `${r.name}: ${r.text}`,
      onMouseEnter: (e) => ui.setRelicHover({ relic: r, rect: e.currentTarget.getBoundingClientRect() }),
      onMouseLeave: () => ui.setRelicHover(null),
      onFocus: (e) => ui.setRelicHover({ relic: r, rect: e.currentTarget.getBoundingClientRect() }),
      onBlur: () => ui.setRelicHover(null),
    }, h(RelicIcon, { relic: r, size: 26 }));
  }));
}

export function RelicTooltip({ hover }) {
  if (!hover) return null;
  const { relic, rect } = hover;
  const left = Math.min(window.innerWidth - 260, Math.max(8, rect.left - 100));
  return h('div', { className: 'tooltip relic-tt', style: { left, top: rect.bottom + 8 } },
    h('div', { className: 'tt-name', style: { color: relic.color } }, relic.name),
    h('div', { className: 'tt-rar' }, hover.who ? `${hover.who}'s passive` : relic.rarity === 'character' ? 'Starting relic' : relic.rarity, relic.tag && !hover.who ? ` · ${relic.tag}` : ''),
    h('p', null, relic.text));
}

export function TopBar({ state, ui, onMenu, onCodex }) {
  const ch = CHARACTER_BY_ID[state.character];
  const xpNeed = XP_TO_LEVEL[state.level];
  return h('header', { className: 'topbar' },
    h('div', { className: 'brand' }, h('span', { className: 'brand-mark' }), h('div', null, h('b', null, 'Hollow Crown'), h('span', null, 'A roguelike auto-battler'))),
    ch ? h('div', {
      className: 'char-badge', tabIndex: 0, style: { '--cc': ch.color }, 'aria-label': `${ch.name}: ${RELIC_BY_ID[ch.passive].name} — ${RELIC_BY_ID[ch.passive].text}`,
      onMouseEnter: (e) => ui.setRelicHover({ relic: RELIC_BY_ID[ch.passive], rect: e.currentTarget.getBoundingClientRect(), who: ch.name }),
      onMouseLeave: () => ui.setRelicHover(null),
      onFocus: (e) => ui.setRelicHover({ relic: RELIC_BY_ID[ch.passive], rect: e.currentTarget.getBoundingClientRect(), who: ch.name }),
      onBlur: () => ui.setRelicHover(null),
    }, h(Portrait, { defId: ch.signature, size: 34 }), h('div', null, h('b', null, ch.name), h('span', null, RELIC_BY_ID[ch.passive].name))) : null,
    h('div', { className: 'track', 'aria-label': `Act ${state.act} of 3, floor ${state.node ? Math.min(8, state.node.floor + 1) : 0} of 8` },
      [1, 2, 3].map((a) => h('div', { key: a, className: cx('act-pip', a < state.act && 'done', a === state.act && 'now') },
        h('span', null, ['', 'I', 'II', 'III'][a]),
        a === state.act ? h('div', { className: 'floors' }, Array.from({ length: 9 }, (_, f) => h('i', { key: f, className: cx(state.node && (state.node.type === 'boss' ? 8 : state.node.floor) >= f && 'on', f === 8 && 'boss') }))) : null))),
    h('div', { className: 'resources' },
      h('div', { className: 'res hp', title: 'Warband health' }, h(HeartIcon, { size: 18 }), h('b', null, state.hp), h('small', { className: 'muted' }, `/${state.maxHp}`)),
      h('div', { className: 'res gold', title: 'Gold' }, h(GoldIcon, { size: 18 }), h('b', { key: state.gold, className: 'bump' }, state.gold)),
      h('div', { className: 'res lvl', title: 'Level and experience' },
        h('span', { className: 'lvl-badge' }, state.level),
        h('div', { className: 'xpbar' }, h('i', { style: { width: state.level >= MAX_LEVEL ? '100%' : `${(100 * state.xp) / xpNeed}%` } }),
          h('span', null, state.level >= MAX_LEVEL ? 'Max' : `${state.xp}/${xpNeed} xp`)))),
    h(RelicBar, { relics: state.relics, ui }),
    h('button', { className: 'btn ghost menu-btn', onClick: onCodex }, 'Codex'),
    h('button', { className: 'btn ghost', onClick: onMenu }, 'Menu'),
  );
}
