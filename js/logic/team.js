// Team management: bench, board placement, board cap and star-up combining.
// All functions are pure: they return a new state (or an error string).
import { relicFx } from './relics.js';

export const BOARD_ROWS = 4;  // row 0 is the front line
export const BOARD_COLS = 7;
export const BENCH_SIZE = 9;

export const cellKey = (r, c) => `${r}-${c}`;
export const parseKey = (k) => k.split('-').map(Number);

export function boardCap(state) {
  const fx = relicFx(state.relics);
  const base = fx.halfCap ? Math.ceil(state.level / 2) : state.level;
  return base + (fx.boardSlots || 0);
}

export function boardUnits(state) {
  return Object.entries(state.board).map(([k, uid]) => {
    const [r, c] = parseKey(k);
    return { ...state.units[uid], r, c };
  });
}

export function boardCount(state) {
  return Object.keys(state.board).length;
}

export function locate(state, uid) {
  const slot = state.bench.indexOf(uid);
  if (slot >= 0) return { zone: 'bench', slot };
  for (const [k, id] of Object.entries(state.board)) {
    if (id === uid) { const [r, c] = parseKey(k); return { zone: 'board', r, c }; }
  }
  return null;
}

function occupant(state, dest) {
  return dest.zone === 'bench' ? state.bench[dest.slot] : state.board[cellKey(dest.r, dest.c)] ?? null;
}

function put(bench, board, dest, uid) {
  if (dest.zone === 'bench') bench[dest.slot] = uid;
  else if (uid == null) delete board[cellKey(dest.r, dest.c)];
  else board[cellKey(dest.r, dest.c)] = uid;
}

export function moveUnit(state, uid, dest) {
  const from = locate(state, uid);
  if (!from) return { error: 'Unit not found.' };
  if (dest.zone === 'bench' && (dest.slot < 0 || dest.slot >= BENCH_SIZE)) return { error: 'Invalid bench slot.' };
  if (dest.zone === 'board' && (dest.r < 0 || dest.r >= BOARD_ROWS || dest.c < 0 || dest.c >= BOARD_COLS)) return { error: 'Invalid cell.' };
  if (from.zone === dest.zone && (from.zone === 'bench' ? from.slot === dest.slot : from.r === dest.r && from.c === dest.c)) return { state };

  const other = occupant(state, dest);
  if (from.zone === 'bench' && dest.zone === 'board' && other == null && boardCount(state) >= boardCap(state)) {
    return { error: `Your warband can field only ${boardCap(state)} units. Level up to field more.` };
  }
  const bench = state.bench.slice();
  const board = { ...state.board };
  put(bench, board, from, other);
  put(bench, board, dest, uid);
  return { state: { ...state, bench, board } };
}

// Copies a unit instance represents (for pool and sell value).
export const COPIES = { 1: 1, 2: 3, 3: 9 };

export function ownedCopies(state, defId) {
  let n = 0;
  for (const u of Object.values(state.units)) if (u.defId === defId) n += COPIES[u.star];
  return n;
}

function instancesOf(state, defId, star) {
  // Board copies first (in a stable order) so upgrades keep board positions.
  const res = [];
  for (const k of Object.keys(state.board).sort()) {
    const u = state.units[state.board[k]];
    if (u.defId === defId && u.star === star) res.push(u.uid);
  }
  for (const uid of state.bench) {
    if (uid == null) continue;
    const u = state.units[uid];
    if (u.defId === defId && u.star === star) res.push(uid);
  }
  return res;
}

export function removeUnit(state, uid) {
  const units = { ...state.units };
  delete units[uid];
  const bench = state.bench.map((x) => (x === uid ? null : x));
  const board = { ...state.board };
  for (const k of Object.keys(board)) if (board[k] === uid) delete board[k];
  return { ...state, units, bench, board };
}

// Combine any group of three identical units (cascading 1★ -> 2★ -> 3★).
export function combineAll(state, defId) {
  let s = state;
  const upgrades = [];
  for (const star of [1, 2]) {
    let ids = instancesOf(s, defId, star);
    while (ids.length >= 3) {
      const [keep, a, b] = ids;
      s = removeUnit(removeUnit(s, a), b);
      s = { ...s, units: { ...s.units, [keep]: { ...s.units[keep], star: star + 1 } } };
      upgrades.push({ uid: keep, star: star + 1 });
      ids = instancesOf(s, defId, star);
    }
  }
  return { state: s, upgrades };
}

export function canAddUnit(state, defId) {
  if (state.bench.some((x) => x == null)) return true;
  // A full bench still accepts a unit that completes a 2★ combine.
  return instancesOf(state, defId, 1).length >= 2;
}

export function addUnit(state, defId) {
  if (!canAddUnit(state, defId)) return { error: 'Your bench is full.' };
  const uid = `u${state.nextUid}`;
  const unit = { uid, defId, star: 1 };
  let s = { ...state, nextUid: state.nextUid + 1, units: { ...state.units, [uid]: unit } };
  const slot = s.bench.indexOf(null);
  if (slot >= 0) {
    const bench = s.bench.slice(); bench[slot] = uid; s = { ...s, bench };
    return { ...combineAll(s, defId), uid };
  }
  // Bench full: merge straight into the existing copies.
  const [keep, other] = instancesOf(s, defId, 1);
  s = removeUnit(s, other);
  const units = { ...s.units };
  delete units[uid];
  units[keep] = { ...units[keep], star: 2 };
  s = { ...s, units };
  const res = combineAll(s, defId);
  return { state: res.state, upgrades: [{ uid: keep, star: 2 }, ...res.upgrades], uid: keep };
}

// Fill empty board slots from the bench (used by the "auto-place" helper).
export function autoPlace(state) {
  let s = state;
  // Over the limit (e.g. after Crown of Solitude): bench the cheapest fielded units.
  while (boardCount(s) > boardCap(s)) {
    const slot = s.bench.indexOf(null);
    if (slot < 0) break;
    const weakest = Object.values(s.board).map((uid) => s.units[uid])
      .sort((a, b) => UNIT_BY_ID[a.defId].cost * a.star - UNIT_BY_ID[b.defId].cost * b.star || a.uid.localeCompare(b.uid))[0];
    s = moveUnit(s, weakest.uid, { zone: 'bench', slot }).state;
  }
  const order = [3, 2, 4, 1, 5, 0, 6];
  for (const uid of state.bench) {
    if (uid == null || boardCount(s) >= boardCap(s)) continue;
    const ranged = isRangedUid(s, uid);
    const rows = ranged ? [3, 2, 1, 0] : [0, 1, 2, 3];
    let placed = false;
    for (const r of rows) {
      for (const c of order) {
        if (s.board[cellKey(r, c)] == null) {
          const res = moveUnit(s, uid, { zone: 'board', r, c });
          if (res.state) { s = res.state; placed = true; }
          break;
        }
      }
      if (placed) break;
    }
  }
  return s;
}

import { UNIT_BY_ID } from '../data/units.js';
function isRangedUid(s, uid) { return UNIT_BY_ID[s.units[uid].defId].range > 1; }
