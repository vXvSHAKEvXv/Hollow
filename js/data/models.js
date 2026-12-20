// 3D model list. Pure data: which units have a Blender model, where its GLB is, and how to play it.
// The 3D battle view is the only reader; game logic never imports this file.
//
// Every model uses the shared `biped_large` rig and the seven standard clips (ART_DIRECTION.md).
// `file` is the path inside the repo. When the game runs in the claude.ai viewer, GLB files are uploaded
// assets with their own addresses; `model_assets.js` maps each file to that address.

export const CLIP_NAMES = ['Idle', 'Move', 'Attack', 'Special', 'Hit', 'Death', 'Victory'];

// How long each clip should take at 1x speed when nothing else sets it (ms). Attack, Special and Move
// are normally stretched to the exact length of the battle event that triggered them.
// Models have no base. In Blender the feet rest at this height (z), so the loader lowers each model by it
// and its feet stand at y = 0, on whatever the game puts underneath.
export const FOOT_HEIGHT = 0.062;

export const CLIP_DEFAULT_MS = { Attack: 400, Special: 900, Hit: 200, Death: 650, Move: 450 };

export const MODELS = {
  // Phase 2 pipeline test: a simple Iron Vanguard stand-in. Not linked to any unit.
  rigtest: { file: 'assets/models/units/unit_rigtest.glb', scale: 1, rig: 'biped_large', weapon: 'R' },
  // Iron Vanguard: the art for Ironbound Paladin (Phase 3 prototype).
  paladin: { file: 'assets/models/units/unit_paladin.glb', scale: 1, rig: 'biped_large', weapon: 'R' },
};

// Unit id -> model key. Units not listed here stand in the 3D view as their portrait card.
export const UNIT_MODEL = {
  paladin: 'paladin',   // Ironbound Paladin -> Iron Vanguard
};

export function modelFor(defId) {
  const key = UNIT_MODEL[defId];
  return key ? { key, ...MODELS[key] } : null;
}
