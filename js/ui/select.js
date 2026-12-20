// Character select: shown at the start of every run.
import { h, cx, useState } from './h.js';
import { Portrait, RelicIcon, TraitIcon, GoldIcon, HeartIcon } from './art.js';
import { CHARACTERS } from '../data/characters.js';
import { UNIT_BY_ID, abilityText, unitStats } from '../data/units.js';
import { RELIC_BY_ID } from '../data/relics.js';
import { TRAITS } from '../data/traits.js';

export function CharacterSelect({ dispatch, ui }) {
  const [pick, setPick] = useState(CHARACTERS[0].id);
  const ch = CHARACTERS.find((c) => c.id === pick);
  const sig = UNIT_BY_ID[ch.signature];
  const ab = abilityText(ch.signature, 1);
  const st = unitStats(ch.signature, 1);
  const passive = RELIC_BY_ID[ch.passive];
  const relic = RELIC_BY_ID[ch.relic];
  return h('div', { className: 'select-screen' },
    h('header', { className: 'select-head' },
      h('div', { className: 'brand big' }, h('span', { className: 'brand-mark' }), h('div', null, h('b', null, 'Hollow Crown'), h('span', null, 'A roguelike auto-battler'))),
      h('h1', null, 'Choose your commander'),
      h('p', { className: 'muted' }, 'Each commander brings a signature champion who fights beside you and grows stronger every act, a passive that bends the rules, and a relic of their own.')),
    h('div', { className: 'select-roster', role: 'radiogroup', 'aria-label': 'Commanders' }, CHARACTERS.map((c) =>
      h('button', {
        key: c.id, role: 'radio', 'aria-checked': pick === c.id, className: cx('roster-card', pick === c.id && 'on'), style: { '--cc': c.color },
        onClick: () => setPick(c.id), onDoubleClick: () => dispatch({ type: 'START_RUN', charId: c.id }),
      },
        h('div', { className: 'roster-art' }, h(Portrait, { defId: c.signature, size: 96 })),
        h('b', null, c.name), h('span', { className: 'roster-style' }, c.style),
        h('span', { className: 'roster-diff', 'aria-label': `Difficulty ${c.difficulty} of 3` }, [1, 2, 3].map((i) => h('i', { key: i, className: cx(i <= c.difficulty && 'on') })))))),
    h('section', { className: 'select-detail', style: { '--cc': ch.color } },
      h('div', { className: 'sd-hero' },
        h('div', { className: 'sd-portrait' }, h(Portrait, { defId: ch.signature, size: 180 })),
        h('div', { className: 'sd-intro' },
          h('div', { className: 'eyebrow' }, ch.style),
          h('h2', null, ch.name), h('div', { className: 'sd-title' }, ch.title),
          h('p', null, ch.pitch),
          h('div', { className: 'sd-stats' },
            h('span', null, h(HeartIcon, { size: 16 }), ` ${ch.maxHp} health`),
            h('span', null, h(GoldIcon, { size: 16 }), ` ${ch.startGold} gold`),
            h('span', null, `Difficulty: ${['', 'Gentle', 'Moderate', 'Demanding'][ch.difficulty]}`)),
          h('button', { className: 'btn primary big', autoFocus: true, onClick: () => dispatch({ type: 'START_RUN', charId: ch.id }) }, `Begin as ${ch.name}`))),
      h('div', { className: 'sd-grid' },
        h('article', { className: 'sd-card' },
          h('div', { className: 'eyebrow' }, 'Signature champion'),
          h('div', { className: 'sd-row' }, h(Portrait, { defId: ch.signature, size: 52 }),
            h('div', null, h('b', null, sig.name), h('div', { className: 'card-traits' }, sig.traits.map((t) => h('span', { key: t, className: 'chip', style: { '--tc': TRAITS[t].color } }, h(TraitIcon, { name: t, color: TRAITS[t].color, size: 12 }), t))))),
          h('p', null, h('b', { className: 'gold' }, ab.name), ' — ', ab.text),
          h('p', { className: 'muted small' }, `${sig.job} · ${st.hp} HP · ${st.ad} AD · ${st.range === 1 ? 'melee' : `range ${st.range}`}. Cannot be sold. Becomes 2★ in Act II and 3★ in Act III.`)),
        h('article', { className: 'sd-card' },
          h('div', { className: 'eyebrow' }, 'Passive'),
          h('div', { className: 'sd-row' }, h('div', { className: 'relic-mini' }, h(RelicIcon, { relic: passive, size: 30 })), h('b', null, passive.name)),
          h('p', null, passive.text)),
        h('article', { className: 'sd-card' },
          h('div', { className: 'eyebrow' }, 'Starting relic'),
          h('div', { className: 'sd-row' }, h('div', { className: 'relic-mini' }, h(RelicIcon, { relic, size: 30 })), h('b', null, relic.name)),
          h('p', null, relic.text)),
      )),
  );
}
