// Root component: owns run state (via the logic reducer) and transient UI state.
import { h, cx, useEffect, useReducer, useRef, useState, useMemo } from './h.js';
import { reducer } from '../logic/run.js';
import { boardUnits, locate } from '../logic/team.js';
import { computeTraits } from '../logic/synergy.js';
import { relicFx, traitOptions } from '../logic/relics.js';
import { TopBar, SynergyPanel, UnitTooltip, RelicTooltip } from './components.js';
import { PlanningBoard, Bench, ShopPanel, EncounterPanel } from './planning.js';
import { BattleView } from './battle.js';
import { RelicPicker, RewardScreen, EndScreen, MenuModal, CodexModal } from './screens.js';
import { MapScreen, JourneyPanel, WarbandStrip } from './map.js';
import { EventScreen, MerchantScreen, RestScreen, TreasureScreen, ActRewardScreen } from './nodes.js';
import { SAVE_VERSION } from '../logic/run.js';
import { CharacterSelect } from './select.js';

const SAVE_KEY = 'hollow-crown-run-v2';

export function saveRun(state) {
  try { localStorage.setItem(SAVE_KEY, JSON.stringify(state)); } catch (e) { /* storage unavailable */ }
}
export function loadRun() {
  try { const s = JSON.parse(localStorage.getItem(SAVE_KEY)); return s && s.version === SAVE_VERSION ? s : null; } catch (e) { return null; }
}

export function App({ initial, onState }) {
  const [state, rawDispatch] = useReducer(reducer, initial);
  // Any game action can move or remove the hovered element, so drop its tooltip.
  const dispatch = (a) => { setHover(null); setRelicHover(null); rawDispatch(a); };
  const [selected, setSelected] = useState(null);
  const [hover, setHover] = useState(null);
  const [relicHover, setRelicHover] = useState(null);
  const [dragging, setDragging] = useState(null);
  const [menu, setMenu] = useState(false);
  const [codex, setCodex] = useState(false);

  useEffect(() => { onState(state); saveRun(state); }, [state]);
  useEffect(() => { if (selected && !state.units[selected]) setSelected(null); }, [state, selected]);
  useEffect(() => { if (state.phase !== 'planning') { setSelected(null); setHover(null); } }, [state.phase]);
  useEffect(() => {
    if (!state.message) return;
    const t = setTimeout(() => rawDispatch({ type: 'DISMISS_MESSAGE' }), 2800);
    return () => clearTimeout(t);
  }, [state.message?.id]);

  const ui = {
    selected, dragging, setHover, setRelicHover, setDragging,
    moveTo(uid, dest) {
      if (dest.zone === 'sell') { dispatch({ type: 'SELL', uid }); setHover(null); }
      else dispatch({ type: 'MOVE_UNIT', uid, dest });
      setSelected(null);
    },
    sell(uid) { dispatch({ type: 'SELL', uid }); setSelected(null); setHover(null); },
    slotClick(dest, occupant) {
      if (selected) {
        if (occupant === selected) { setSelected(null); return; }
        dispatch({ type: 'MOVE_UNIT', uid: selected, dest });
        setSelected(null);
      } else if (occupant) setSelected(occupant);
    },
  };

  useEffect(() => {
    const onKey = (e) => {
      if (e.ctrlKey || e.metaKey || e.altKey || menu || codex) return;
      const planning = state.phase === 'planning' && !state.relicChoices;
      if (planning) {
        if (e.key === 'd' || e.key === 'D') dispatch({ type: 'REROLL' });
        else if (e.key === 'f' || e.key === 'F') dispatch({ type: 'BUY_XP' });
        else if ((e.key === 'e' || e.key === 'E') && selected) ui.sell(selected);
        else if (e.key === 'Escape') setSelected(null);
        else if (e.code === 'Space') { e.preventDefault(); dispatch({ type: 'START_BATTLE' }); }
      } else if (state.phase === 'reward' && !state.relicChoices && e.code === 'Space') {
        e.preventDefault(); dispatch({ type: 'CONTINUE' });
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  });

  const traits = useMemo(() => (state.board ? computeTraits(boardUnits(state), traitOptions(state.relics)) : []), [state.board, state.units, state.relics]);
  const enemyTraits = useMemo(() => (state.encounter ? computeTraits(state.encounter.units) : []), [state.encounter]);
  const inBattle = state.phase === 'battle';
  const showEnd = state.phase === 'victory' || state.phase === 'defeat';
  const atBoard = ['planning', 'battle', 'reward'].includes(state.phase);
  const STAGES = { map: MapScreen, event: EventScreen, merchant: MerchantScreen, rest: RestScreen, treasure: TreasureScreen, actReward: MapScreen, victory: MapScreen, defeat: MapScreen };
  const Stage = STAGES[state.phase];

  if (state.phase === 'select') return h('div', { className: 'app phase-select' }, h(CharacterSelect, { dispatch, ui }));

  return h('div', { className: cx('app', `phase-${state.phase}`, dragging && 'is-dragging') },
    h(TopBar, { state, ui, onMenu: () => setMenu(true), onCodex: () => setCodex(true) }),
    h('main', { className: 'layout' },
      h('aside', { className: 'left' },
        h(SynergyPanel, { traits, title: 'Your synergies' }),
        inBattle ? h(SynergyPanel, { traits: enemyTraits.filter((t) => t.tierIndex >= 0), title: 'Enemy synergies', compact: true, empty: 'No enemy synergies are active.' }) : null),
      h('div', { className: 'center' },
        inBattle ? h(BattleView, { key: `battle-${state.node?.id}-${state.stats.wins + state.stats.losses}`, state, dispatch })
          : atBoard ? h(PlanningBoard, { state, ui }) : h(Stage, { state, dispatch, ui })),
      h('aside', { className: 'right' },
        atBoard ? h(EncounterPanel, { state, dispatch, ui }) : h(JourneyPanel, { state, ui }))),
    inBattle ? null : atBoard ? h('footer', { className: 'dock' },
      h(Bench, { state, ui }),
      h(ShopPanel, { state, ui, dispatch })) : h('footer', { className: 'dock' }, h(WarbandStrip, { state, ui })),
    state.message ? h('div', { key: state.message.id, className: cx('toast', state.message.tone), role: 'status' }, state.message.text) : null,
    h(UnitTooltip, { hover: dragging ? null : hover }),
    h(RelicTooltip, { hover: relicHover }),
    (state.phase === 'planning' || state.phase === 'map') && state.relicChoices ? h(RelicPicker, { state, dispatch }) : null,
    state.phase === 'actReward' ? h(ActRewardScreen, { state, dispatch }) : null,
    state.phase === 'reward' ? h(RewardScreen, { state, dispatch }) : null,
    showEnd ? h(EndScreen, { state, dispatch }) : null,
    menu ? h(MenuModal, { state, dispatch, onClose: () => setMenu(false) }) : null,
    codex ? h(CodexModal, { onClose: () => setCodex(false), owned: state.relics }) : null,
  );
}
