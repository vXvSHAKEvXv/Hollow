// Full-screen overlays: relic choice, battle rewards, run end and menu.
import { h, cx, useState } from './h.js';
import { RelicIcon, GoldIcon, HeartIcon, Portrait, TraitIcon } from './art.js';
import { UNITS, RARITY, JOB_INFO, abilityText, unitStats } from '../data/units.js';
import { TRAITS, TRAIT_ORDER } from '../data/traits.js';
import { Stars } from './components.js';
import { RELIC_BY_ID, PLAYER_RELICS } from '../data/relics.js';
import { CHARACTER_BY_ID } from '../data/characters.js';

export function RelicPicker({ state, dispatch, inline }) {
  const start = state.relicReason === 'start';
  const boss = state.relicReason === 'boss';
  const body = h('div', { className: 'relic-pick' },
    h('div', { className: 'eyebrow' }, start ? 'A new expedition' : boss ? 'Boss relic' : 'Spoils of the elite'),
    h('h2', null, start ? 'Choose a starting relic' : boss ? 'Claim a boss relic' : 'Claim a relic'),
    h('p', { className: 'muted' }, start
      ? 'Three acts lie ahead, each ruled by a boss. Choose your path on the map. Relics last for the whole run.'
      : 'Relics are permanent for the rest of this run.'),
    h('div', { className: 'relic-choices' }, state.relicChoices.map((id) => {
      const r = RELIC_BY_ID[id];
      return h('button', { key: id, className: cx('relic-card', r.rarity), style: { '--rc': r.color }, onClick: () => dispatch({ type: 'PICK_RELIC', id }) },
        h('div', { className: 'relic-art' }, h(RelicIcon, { relic: r, size: 64 })),
        h('div', { className: 'relic-name' }, r.name),
        h('div', { className: 'relic-rar' }, r.rarity, r.tag ? ` · ${r.tag}` : ''),
        h('p', null, r.text));
    })));
  return inline ? body : h('div', { className: 'overlay' }, h('div', { className: 'modal wide' }, body));
}

export function RewardScreen({ state, dispatch }) {
  const res = state.lastResult;
  const won = res.outcome === 'win';
  const leveled = state.level > res.levelBefore;
  return h('div', { className: 'overlay' },
    h('div', { className: cx('modal wide reward', won ? 'won' : 'lost') },
      h('div', { className: 'eyebrow' }, `Act ${state.act} · ${res.encounterName}`),
      h('h2', null, won ? 'Victory' : res.draw ? 'Stalemate' : 'Defeat'),
      h('div', { className: 'reward-grid' },
        h('div', { className: 'reward-col' },
          h('h4', null, 'Gold earned'),
          h('ul', { className: 'ledger' },
            res.battleGold ? h('li', null, h('span', null, 'Golden Crown (at battle start)'), h('b', null, `+${res.battleGold}`)) : null,
            res.income.lines.map((l, i) => h('li', { key: i }, h('span', null, l.label), h('b', null, `+${l.gold}`))),
            h('li', { className: 'total' }, h('span', null, 'Total'), h('b', null, h(GoldIcon, { size: 14 }), ` +${res.income.total}`))),
        ),
        h('div', { className: 'reward-col' },
          h('h4', null, 'Warband'),
          h('ul', { className: 'ledger' },
            h('li', null, h('span', null, 'Experience'), h('b', null, `+${res.xpGain} xp`)),
            leveled ? h('li', { className: 'good' }, h('span', null, 'Level up!'), h('b', null, `Level ${state.level}`)) : null,
            h('li', { className: res.damage ? 'bad' : '' }, h('span', null, 'Health lost'), h('b', null, res.damage ? `−${res.damage}` : 'None')),
            res.drain ? h('li', { className: 'bad' }, h('span', null, 'Ember Heart'), h('b', null, `−${res.drain}`)) : null,
            h('li', null, h('span', null, 'Health remaining'), h('b', null, h(HeartIcon, { size: 14 }), ` ${state.hp}`)),
            h('li', null, h('span', null, 'Streak'), h('b', null, `${state.streak.n} ${state.streak.type === 'win' ? 'win' : 'loss'}${state.streak.n > 1 ? 's' : ''}`)))),
      ),
      state.relicChoices ? h('div', null, h(RelicPicker, { state, dispatch, inline: true }), h('button', { className: 'btn ghost', style: { marginTop: 10 }, onClick: () => dispatch({ type: 'SKIP_RELIC' }) }, 'Take none (gain 10 gold)')) :
        h('div', { className: 'modal-actions' },
          h('p', { className: 'muted small' }, state.shopLocked ? 'Your shop is locked and will keep its offers.' : 'The shop restocks before your next battle.'),
          h('button', { className: 'btn primary big', autoFocus: true, onClick: () => dispatch({ type: 'CONTINUE' }) }, 'Return to the map')),
    ));
}

export function EndScreen({ state, dispatch }) {
  const won = state.phase === 'victory';
  const board = Object.values(state.board).map((uid) => state.units[uid]);
  return h('div', { className: 'overlay' },
    h('div', { className: cx('modal wide end', won ? 'won' : 'lost') },
      h('div', { className: 'eyebrow' }, won ? 'All three acts conquered' : `Fallen in Act ${state.act}${state.encounter ? ` to ${state.encounter.name}` : ''}`),
      h('h2', { className: 'end-title' }, won ? 'Your warband prevails' : 'Your warband is broken'),
      state.character ? h('p', { className: 'muted' }, `Commander: ${CHARACTER_BY_ID[state.character].name}, ${CHARACTER_BY_ID[state.character].title}`) : null,
      h('div', { className: 'end-team' }, board.map((u) => h('div', { key: u.uid, className: 'end-unit' }, h(Portrait, { defId: u.defId, size: 64 }), h(Stars, { star: u.star, size: 'xs' })))),
      h('div', { className: 'end-stats' },
        [['Battles won', state.stats.wins], ['Bosses slain', state.stats.bosses], ['Elites slain', state.stats.elites], ['Places visited', state.stats.floors], ['Events faced', state.stats.events], ['Damage dealt', state.stats.damageDealt.toLocaleString()]]
          .map(([k, v]) => h('div', { key: k }, h('b', null, v), h('span', null, k)))),
      h('div', { className: 'end-relics' }, state.relics.map((id) => h('span', { key: id, title: RELIC_BY_ID[id].name }, h(RelicIcon, { relic: RELIC_BY_ID[id], size: 30 })))),
      h('div', { className: 'modal-actions' },
        h('button', { className: 'btn primary big', autoFocus: true, onClick: () => dispatch({ type: 'NEW_RUN' }) }, 'Choose a commander for a new run')),
    ));
}

export function MenuModal({ state, dispatch, onClose }) {
  return h('div', { className: 'overlay', onClick: (e) => e.target === e.currentTarget && onClose() },
    h('div', { className: 'modal' },
      h('h2', null, 'Menu'),
      h('p', { className: 'muted' }, `Run seed ${state.seed.toString(16).toUpperCase()} · Act ${state.act} of 3`),
      h('div', { className: 'help' },
        h('h4', null, 'How to play'),
        h('ul', null,
          h('li', null, 'Buy units from the shop. Three copies of a unit merge into a 2★; three 2★ merge into a 3★. A unit you have at 3★ stops appearing in the shop until it leaves your warband.'),
          h('li', null, 'Rerolling the shop costs 2 gold, then 1 gold more for each reroll after that. The price goes back to 2 gold at the next battle’s shop.'),
          h('li', null, 'Renown: every battle you win makes all later enemies 2% stronger in every stat (+2% after the first win, +4% after the second, and so on). Events, shops and rests do not add to it.'),
          h('li', null, 'Drag units from the bench onto your half of the battlefield, or click a unit and then a tile. Your level sets how many you can field.'),
          h('li', null, 'Units sharing a trait unlock synergies — see the panel on the left. Each different unit counts once: extra copies of the same unit add no synergy.'),
          h('li', null, 'Each act is a branching map. Pick your path: battles, elites (relics), events (choices with costs), merchants, rest sites and treasure. Each act ends with a boss; losing to a boss ends the run.'),
          h('li', null, 'Battles play out on their own. Win to earn gold; lose and your warband takes damage.'),
          h('li', null, 'Every 10 gold you bank at the end of a battle earns 1 interest, up to 5.'),
          h('li', null, 'Shortcuts: D reroll, F buy experience, E sell selected, Space start or continue.'),
          h('li', null, 'The Codex (top bar) lists all 40 units with their abilities, roles and traits.'))),
      h('div', { className: 'modal-actions' },
        h('button', { className: 'btn ghost', onClick: onClose }, 'Back to the game'),
        h('button', { className: 'btn danger', onClick: () => { dispatch({ type: 'NEW_RUN' }); onClose(); } }, 'Abandon run & choose a commander')),
    ));
}

// Codex: browse every unit by rarity and trait.

const RELIC_TAGS = ['Synergy', 'Economy', 'Abilities', 'Summons', 'High risk', 'Combat', 'Character'];
const RELIC_RARITY_ORDER = { common: 0, rare: 1, legendary: 2, boss: 3, character: 4 };

function RelicCodex({ owned }) {
  const [tag, setTag] = useState(null);
  const list = PLAYER_RELICS.filter((r) => !tag || r.tag === tag || (tag === 'Boss' && r.rarity === 'boss'))
    .sort((a, b) => RELIC_RARITY_ORDER[a.rarity] - RELIC_RARITY_ORDER[b.rarity] || a.name.localeCompare(b.name));
  return h('div', null,
    h('div', { className: 'codex-filters' },
      h('button', { className: cx('btn small', !tag && 'on'), onClick: () => setTag(null) }, `All · ${PLAYER_RELICS.length}`),
      [...RELIC_TAGS, 'Boss'].map((t) => h('button', { key: t, className: cx('btn small', tag === t && 'on'), onClick: () => setTag(tag === t ? null : t) },
        `${t} · ${PLAYER_RELICS.filter((r) => r.tag === t || (t === 'Boss' && r.rarity === 'boss')).length}`))),
    h('div', { className: 'codex-grid' }, list.map((r) =>
      h('article', { key: r.id, className: cx('codex-card relic-entry', owned.includes(r.id) && 'owned'), style: { '--rar': r.color } },
        h('div', { className: 'codex-top' },
          h('div', { className: 'relic-mini' }, h(RelicIcon, { relic: r, size: 34 })),
          h('div', null, h('b', null, r.name), h('div', { className: 'codex-meta' }, h('span', { className: `rr ${r.rarity}` }, r.rarity), r.tag ? ` · ${r.tag}` : '', owned.includes(r.id) ? h('span', { className: 'job' }, ' · owned') : null))),
        h('div', { className: 'codex-ab' }, r.text)))));
}

export function CodexModal({ onClose, owned = [] }) {
  const [mode, setMode] = useState('units');
  const [cost, setCost] = useState(0);
  const [trait, setTrait] = useState(null);
  const list = UNITS.filter((u) => (!cost || u.cost === cost) && (!trait || u.traits.includes(trait)));
  const counts = [1, 2, 3, 4, 5].map((c) => UNITS.filter((u) => u.cost === c).length);
  return h('div', { className: 'overlay', onClick: (e) => e.target === e.currentTarget && onClose() },
    h('div', { className: 'modal codex', role: 'dialog', 'aria-label': 'Unit codex' },
      h('div', { className: 'codex-head' },
        h('div', null, h('div', { className: 'eyebrow' }, mode === 'units' ? `${UNITS.length} units` : `${PLAYER_RELICS.length} relics`), h('h2', null, 'Codex')),
        h('div', { className: 'codex-tabs' },
          h('button', { className: cx('btn small', mode === 'units' && 'on'), onClick: () => setMode('units') }, 'Units'),
          h('button', { className: cx('btn small', mode === 'relics' && 'on'), onClick: () => setMode('relics') }, 'Relics'),
          h('button', { className: 'btn ghost', onClick: onClose }, 'Close'))),
      mode === 'relics' ? h(RelicCodex, { owned }) : null,
      mode === 'relics' ? null : h('div', null,
      h('div', { className: 'codex-filters' },
        h('button', { className: cx('btn small', !cost && 'on'), onClick: () => setCost(0) }, 'All'),
        [1, 2, 3, 4, 5].map((c) => h('button', { key: c, className: cx('btn small rar-btn', cost === c && 'on'), style: { '--rar': RARITY[c].color }, onClick: () => setCost(cost === c ? 0 : c) },
          `${RARITY[c].name} · ${c}g · ${counts[c - 1]}`))),
      h('div', { className: 'codex-filters' }, TRAIT_ORDER.map((t) =>
        h('button', { key: t, className: cx('chip trait-btn', trait === t && 'on'), style: { '--tc': TRAITS[t].color }, onClick: () => setTrait(trait === t ? null : t), 'aria-pressed': trait === t },
          h(TraitIcon, { name: t, color: TRAITS[t].color, size: 13 }), t))),
      trait ? h('p', { className: 'muted small codex-trait' }, h('b', { style: { color: TRAITS[trait].color } }, trait), ' — ', TRAITS[trait].desc, ' ',
        TRAITS[trait].tiers.map((x) => `(${x.count}) ${x.text}`).join(' · ')) : null,
      h('div', { className: 'codex-grid' }, list.map((u) => {
        const ab = abilityText(u.id, 1);
        const st = unitStats(u.id, 1);
        return h('article', { key: u.id, className: 'codex-card', style: { '--rar': RARITY[u.cost].color } },
          h('div', { className: 'codex-top' },
            h(Portrait, { defId: u.id, size: 56 }),
            h('div', null,
              h('b', null, u.name),
              h('div', { className: 'codex-meta' }, h('span', { style: { color: RARITY[u.cost].color } }, RARITY[u.cost].name), ` · ${u.cost} gold · `, h('span', { className: 'job' }, u.job)),
              h('div', { className: 'card-traits' }, u.traits.map((t) => h('span', { key: t, className: 'chip', style: { '--tc': TRAITS[t].color } }, h(TraitIcon, { name: t, color: TRAITS[t].color, size: 12 }), t))))),
          h('div', { className: 'codex-ab' }, h('b', null, ab.name), ' — ', ab.text),
          h('div', { className: 'codex-stats muted' }, `${st.hp} HP · ${st.ad} AD · ${st.as.toFixed(2)} AS · ${st.range === 1 ? 'melee' : `range ${st.range}`} · ${st.mana} mana`),
          h('div', { className: 'codex-job muted' }, JOB_INFO[u.job]));
      }))),
    ));
}
