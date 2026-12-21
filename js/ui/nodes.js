// Screens for non-combat nodes: events, merchant, rest site, treasure and act rewards.
import { h, cx } from './h.js';
import { Portrait, RelicIcon, GoldIcon, HeartIcon } from './art.js';
import { Stars, hoverProps } from './components.js';
import { RelicPicker } from './screens.js';
import { NodeGlyph } from './map.js';
import { EVENTS } from '../logic/events.js';
import { restOptions } from '../logic/nodes.js';
import { RELIC_BY_ID } from '../data/relics.js';
import { UNIT_BY_ID, RARITY, BOSSES } from '../data/units.js';
import { TRAITS } from '../data/traits.js';
import { TraitIcon } from './art.js';

const GLYPH_COLOR = '#d9a94a';

function Stage({ kind, eyebrow, title, children, className }) {
  return h('section', { className: cx('node-stage', kind, className) },
    h('div', { className: 'stage-head' },
      h('div', { className: 'stage-icon' }, h(NodeGlyph, { type: kind, size: 34 })),
      h('div', null, h('div', { className: 'eyebrow' }, eyebrow), h('h2', null, title))),
    children);
}

export function EventScreen({ state, dispatch }) {
  const ev = EVENTS[state.event.id];
  const res = state.event.result;
  const choices = ev.choices(state, state.event.ctx);
  return h(Stage, { kind: 'event', eyebrow: `Act ${state.act} · Unknown`, title: ev.title },
    h('div', { className: 'event-body' },
      h('div', { className: 'event-art' }, h(RelicIcon, { relic: { glyph: ev.art, color: '#d9a94a' }, size: 96 })),
      h('p', { className: 'event-text' }, ev.text)),
    res
      ? h('div', { className: 'event-result' },
          h('div', { className: 'eyebrow' }, `You chose: ${res.choice}`),
          h('p', null, res.text),
          h('button', { className: cx('btn big', res.battle ? 'danger' : 'primary'), autoFocus: true, onClick: () => dispatch({ type: 'EVENT_DONE' }) }, res.battle ? 'To arms!' : 'Continue on the map'))
      : h('div', { className: 'choices' }, choices.map((c) =>
          h('button', { key: c.id, className: cx('choice', c.id === 'leave' && 'leave'), disabled: !!c.why, onClick: () => dispatch({ type: 'EVENT_CHOICE', choice: c.id }) },
            h('b', null, c.label), h('span', null, c.desc), c.why ? h('em', null, c.why) : null))),
  );
}

export function MerchantScreen({ state, dispatch, ui }) {
  const items = state.merchant.items;
  return h(Stage, { kind: 'merchant', eyebrow: `Act ${state.act} · Merchant`, title: 'The Wandering Merchant' },
    h('p', { className: 'muted' }, '"Everything has a price, friend. Most of it is fair." Units here come ready-made at 2★ \u2014 three copies for barely more than three copies cost.'),
    h('div', { className: 'merchant-grid' }, items.map((it) => {
      const afford = state.gold >= it.price;
      let body;
      if (it.kind === 'relic') {
        const r = RELIC_BY_ID[it.id];
        body = [h('div', { key: 'a', className: 'm-art' }, h(RelicIcon, { relic: r, size: 54 })), h('b', { key: 'n' }, r.name), h('span', { key: 'r', className: cx('m-rar', r.rarity) }, `${r.rarity} relic`), h('p', { key: 't' }, r.text)];
      } else if (it.kind === 'unit') {
        const d = UNIT_BY_ID[it.defId];
        body = [h('div', { key: 'a', className: 'm-art unit', style: { '--rar': RARITY[d.cost].color } }, h(Portrait, { defId: it.defId, size: 70 }), h(Stars, { star: 2 })),
          h('b', { key: 'n' }, d.name), h('span', { key: 'r', className: 'm-rar', style: { color: RARITY[d.cost].color } }, `${RARITY[d.cost].name} · ${d.job}`),
          h('div', { key: 't', className: 'card-traits' }, d.traits.map((t) => h('span', { key: t, className: 'chip', style: { '--tc': TRAITS[t].color } }, h(TraitIcon, { name: t, color: TRAITS[t].color, size: 12 }), t)))];
      } else {
        body = [h('div', { key: 'a', className: 'm-art' }, it.kind === 'heal' ? h(HeartIcon, { size: 44 }) : h(RelicIcon, { relic: { glyph: 'book', color: '#7fb2ff' }, size: 50 })), h('b', { key: 'n' }, it.label), h('p', { key: 't' }, it.text)];
      }
      return h('button', {
        key: it.idx, className: cx('m-item', it.sold && 'sold', !afford && 'poor'), disabled: it.sold || !afford,
        onClick: () => dispatch({ type: 'MERCHANT_BUY', idx: it.idx }),
        ...(it.kind === 'unit' ? hoverProps(ui, { defId: it.defId, star: 2 }) : {}),
      }, ...body, h('div', { className: 'm-price' }, it.sold ? 'Sold' : [h(GoldIcon, { key: 'g', size: 14 }), ` ${it.price}`]));
    })),
    h('div', { className: 'stage-actions' }, h('button', { className: 'btn primary big', onClick: () => dispatch({ type: 'MERCHANT_LEAVE' }) }, 'Leave the merchant')),
  );
}

export function RestScreen({ state, dispatch }) {
  const opts = restOptions(state);
  return h(Stage, { kind: 'rest', eyebrow: `Act ${state.act} · Rest site`, title: 'A Quiet Campfire' },
    h('p', { className: 'muted' }, `The fire crackles. There is time for one thing before you march on. Health ${state.hp} / ${state.maxHp}.`),
    h('div', { className: 'choices wide' }, opts.map((o) =>
      h('button', { key: o.id, className: 'choice', disabled: !!o.why, onClick: () => dispatch({ type: 'REST_CHOICE', choice: o.id }) },
        o.defId ? h(Portrait, { defId: o.defId, size: 44 }) : null,
        h('div', null, h('b', null, o.label), h('span', null, o.desc), o.why ? h('em', null, o.why) : null)))),
  );
}

export function TreasureScreen({ state, dispatch }) {
  return h(Stage, { kind: 'treasure', eyebrow: `Act ${state.act} · Treasure`, title: 'The Forgotten Vault' },
    h('p', { className: 'muted' }, 'Three chests, and the floor is already sinking. You can carry only one.'),
    h('div', { className: 'chests' }, state.treasure.chests.map((c, i) =>
      h('button', { key: i, className: cx('chest', 'chest-' + c.kind), onClick: () => dispatch({ type: 'TREASURE_PICK', idx: i }) },
        h('div', { className: 'chest-art' },
          c.kind === 'relic' ? h(RelicIcon, { relic: RELIC_BY_ID[c.id], size: 60 }) : c.kind === 'gold' ? h(GoldIcon, { size: 54 }) : h(Portrait, { defId: c.defId, size: 70 })),
        h('b', null, c.label), h('p', null, c.text)))),
  );
}

export function ActRewardScreen({ state, dispatch }) {
  const boss = BOSSES[state.bosses[state.act - 1]];
  return h('div', { className: 'overlay' },
    h('div', { className: 'modal wide act-reward' },
      h('div', { className: 'eyebrow' }, `Act ${state.act} complete`),
      h('h2', null, `${boss.name} has fallen`),
      h('p', { className: 'muted' }, `Your warband catches its breath and heals ${state.actHeal || 0} health. Boss relics are powerful, and each carries a price.`),
      state.relicChoices
        ? h('div', null, h(RelicPicker, { state, dispatch, inline: true }),
            h('button', { className: 'btn ghost', style: { marginTop: 10 }, onClick: () => dispatch({ type: 'SKIP_RELIC' }) }, 'Take none (gain 10 gold)'))
        : h('div', { className: 'modal-actions' }, h('button', { className: 'btn primary big', autoFocus: true, onClick: () => dispatch({ type: 'NEXT_ACT' }) }, `March into Act ${['', 'I', 'II', 'III'][state.act + 1]}`)),
    ));
}
