// 3D model list. Pure data: which units have a Blender model, where its GLB is, and how to play it.
// The 3D battle view is the only reader; game logic never imports this file.
//
// Every model uses the shared `biped_large` rig and the seven standard clips (ART_DIRECTION.md).
// `file` is the path inside the repo. When the game runs in the claude.ai viewer, GLB files are uploaded
// assets with their own addresses; `model_assets.js` maps each file to that address.

export const CLIP_NAMES = ['Idle', 'Move', 'Attack', 'Special', 'Hit', 'Death', 'Victory'];

// How long each clip should take at 1x speed when nothing else sets it (ms). Attack, Special and Move
// are normally stretched to the exact length of the battle event that triggered them.
export const CLIP_DEFAULT_MS = { Attack: 400, Special: 900, Hit: 200, Death: 650, Move: 450 };

export const MODELS = {
  // Phase 2 pipeline test: a simple Iron Vanguard stand-in. Not linked to any unit.
  rigtest: { file: 'assets/models/units/unit_rigtest.glb', scale: 1, rig: 'biped_large', weapon: 'R' },
  // Phase 3 prototype: Iron Vanguard, the art for Ironbound Paladin. Linked to the unit in Phase 4.
  paladin: { file: 'assets/models/units/unit_paladin.glb', scale: 1, rig: 'biped_large', weapon: 'R' },
};

// Unit id -> model key. Empty until a finished model replaces a unit's card in the 3D view (Phase 4).
export const UNIT_MODEL = {};

export function modelFor(defId) {
  const key = UNIT_MODEL[defId];
  return key ? { key, ...MODELS[key] } : null;
}
