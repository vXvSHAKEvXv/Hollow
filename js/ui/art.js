// Procedural SVG art: unit portraits, trait glyphs and relic icons.
import { h } from './h.js';
import { UNIT_BY_ID } from '../data/units.js';

export const FACTION_PALETTE = {
  Beast:     { bg1: '#3a2412', bg2: '#120a05', body: '#6b4423', trim: '#c98a46', glow: '#ffb35c' },
  Undead:    { bg1: '#1f2a1d', bg2: '#070a07', body: '#3b4436', trim: '#8fa37a', glow: '#9dff7a' },
  Infernal:  { bg1: '#3d0f0b', bg2: '#0f0302', body: '#5a1a12', trim: '#ff6a3d', glow: '#ffb03a' },
  Sylvan:    { bg1: '#163220', bg2: '#050d07', body: '#2c4a2a', trim: '#7bd36a', glow: '#c6ff8a' },
  Celestial: { bg1: '#2b2a40', bg2: '#08080f', body: '#4b4868', trim: '#f3e08a', glow: '#fff4c2' },
};

function hashStr(s) { let x = 0; for (const ch of s) x = (x * 31 + ch.charCodeAt(0)) >>> 0; return x; }

const BUST = 'M12 100 C16 74 32 66 50 66 C68 66 84 74 88 100 Z';

function classLayer(cls, p, faction) {
  const glow = p.glow;
  switch (cls) {
    case 'Guardian': return [
      h('ellipse', { key: 'pl', cx: 24, cy: 74, rx: 15, ry: 9, fill: p.trim, opacity: 0.9 }),
      h('ellipse', { key: 'pr', cx: 76, cy: 74, rx: 15, ry: 9, fill: p.trim, opacity: 0.9 }),
      h('path', { key: 'helm', d: 'M32 48 C32 24 68 24 68 48 L68 60 L32 60 Z', fill: '#8b8f99', stroke: p.trim, strokeWidth: 1.5 }),
      h('path', { key: 'crest', d: 'M48 22 L52 22 L53 34 L47 34 Z', fill: p.trim }),
      h('rect', { key: 'visor', x: 37, y: 44, width: 26, height: 4, rx: 2, fill: glow }),
      h('path', { key: 'shield', d: 'M50 70 L67 76 L65 92 L50 100 L35 92 L33 76 Z', fill: p.body, stroke: p.trim, strokeWidth: 2 }),
      h('path', { key: 'boss', d: 'M50 76 L56 86 L50 94 L44 86 Z', fill: p.trim }),
    ];
    case 'Arcanist': return [
      h('circle', { key: 'head', cx: 50, cy: 48, r: 13, fill: '#1a1414' }),
      h('circle', { key: 'e1', cx: 45, cy: 49, r: 2, fill: glow }),
      h('circle', { key: 'e2', cx: 55, cy: 49, r: 2, fill: glow }),
      h('path', { key: 'hat', d: 'M28 40 L54 4 L58 20 L72 40 Z', fill: p.body, stroke: p.trim, strokeWidth: 1.5 }),
      h('ellipse', { key: 'brim', cx: 50, cy: 40, rx: 26, ry: 5, fill: p.body, stroke: p.trim, strokeWidth: 1.5 }),
      h('line', { key: 'staff', x1: 80, y1: 100, x2: 80, y2: 60, stroke: p.trim, strokeWidth: 3 }),
      h('circle', { key: 'orb', cx: 80, cy: 56, r: 8, fill: glow, filter: 'url(#glow)' }),
    ];
    case 'Assassin': return [
      h('path', { key: 'hood', d: 'M28 66 C24 30 40 20 50 20 C60 20 76 30 72 66 L62 62 C60 48 40 48 38 62 Z', fill: p.body, stroke: p.trim, strokeWidth: 1.2 }),
      h('ellipse', { key: 'face', cx: 50, cy: 50, rx: 11, ry: 13, fill: '#060405' }),
      h('path', { key: 'e1', d: 'M42 48 L48 50 L42 51 Z', fill: glow }),
      h('path', { key: 'e2', d: 'M58 48 L52 50 L58 51 Z', fill: glow }),
      h('line', { key: 'd1', x1: 20, y1: 98, x2: 44, y2: 72, stroke: '#d6dbe3', strokeWidth: 3, strokeLinecap: 'round' }),
      h('line', { key: 'd2', x1: 80, y1: 98, x2: 56, y2: 72, stroke: '#d6dbe3', strokeWidth: 3, strokeLinecap: 'round' }),
    ];
    case 'Ranger': return [
      h('circle', { key: 'head', cx: 50, cy: 46, r: 14, fill: '#2a1d14' }),
      h('path', { key: 'hood', d: 'M33 58 C30 30 42 26 50 26 C58 26 70 30 67 58 L62 50 C60 40 40 40 38 50 Z', fill: p.body, stroke: p.trim, strokeWidth: 1.2 }),
      h('circle', { key: 'e1', cx: 45, cy: 48, r: 1.8, fill: glow }),
      h('circle', { key: 'e2', cx: 55, cy: 48, r: 1.8, fill: glow }),
      h('path', { key: 'bow', d: 'M80 26 Q100 62 80 98', fill: 'none', stroke: p.trim, strokeWidth: 3 }),
      h('line', { key: 'str', x1: 80, y1: 26, x2: 80, y2: 98, stroke: '#e8e0c8', strokeWidth: 0.8 }),
      h('line', { key: 'arr', x1: 66, y1: 62, x2: 96, y2: 62, stroke: glow, strokeWidth: 1.6 }),
    ];
    case 'Mystic': return [
      h('ellipse', { key: 'halo', cx: 50, cy: 24, rx: 17, ry: 5, fill: 'none', stroke: glow, strokeWidth: 2.5, filter: 'url(#glow)' }),
      h('circle', { key: 'head', cx: 50, cy: 45, r: 13, fill: '#d9c6a8' }),
      h('path', { key: 'veil', d: 'M35 42 C36 28 64 28 65 42 L66 64 L58 56 L42 56 L34 64 Z', fill: p.body, opacity: 0.95 }),
      h('circle', { key: 'eye', cx: 50, cy: 40, r: 2.4, fill: glow, filter: 'url(#glow)' }),
      h('circle', { key: 'h1', cx: 24, cy: 82, r: 6, fill: glow, opacity: 0.85, filter: 'url(#glow)' }),
      h('circle', { key: 'h2', cx: 76, cy: 82, r: 6, fill: glow, opacity: 0.85, filter: 'url(#glow)' }),
    ];
    case 'Berserker': return [
      h('path', { key: 'horn1', d: 'M36 38 C24 36 16 26 18 12 C24 24 32 28 40 32 Z', fill: '#e6dcc4' }),
      h('path', { key: 'horn2', d: 'M64 38 C76 36 84 26 82 12 C76 24 68 28 60 32 Z', fill: '#e6dcc4' }),
      h('path', { key: 'helm', d: 'M34 50 C34 28 66 28 66 50 L64 62 L36 62 Z', fill: '#5d5650', stroke: p.trim, strokeWidth: 1.5 }),
      h('path', { key: 'nose', d: 'M48 42 L52 42 L51 58 L49 58 Z', fill: p.trim }),
      h('circle', { key: 'e1', cx: 43, cy: 49, r: 2.2, fill: glow }),
      h('circle', { key: 'e2', cx: 57, cy: 49, r: 2.2, fill: glow }),
      h('line', { key: 'haft', x1: 86, y1: 100, x2: 72, y2: 64, stroke: '#7a5532', strokeWidth: 3.5 }),
      h('path', { key: 'axe', d: 'M70 58 C82 52 92 62 88 76 L76 70 Z', fill: '#c9ccd2', stroke: p.trim, strokeWidth: 1 }),
    ];
    default: return [];
  }
}

function factionLayer(faction, p) {
  switch (faction) {
    case 'Infernal': return [
      h('path', { key: 'f1', d: 'M10 100 C14 86 8 80 14 70 C16 82 22 84 20 100 Z', fill: p.glow, opacity: 0.6 }),
      h('path', { key: 'f2', d: 'M90 100 C86 86 92 80 86 70 C84 82 78 84 80 100 Z', fill: p.glow, opacity: 0.6 }),
    ];
    case 'Celestial': return [
      h('path', { key: 's1', d: 'M16 18 L18 24 L24 26 L18 28 L16 34 L14 28 L8 26 L14 24 Z', fill: p.glow, opacity: 0.9 }),
      h('path', { key: 's2', d: 'M86 30 L87 33 L90 34 L87 35 L86 38 L85 35 L82 34 L85 33 Z', fill: p.glow, opacity: 0.7 }),
    ];
    case 'Sylvan': return [
      h('path', { key: 'l1', d: 'M10 60 C14 48 24 46 26 50 C22 56 16 60 10 60 Z', fill: p.trim, opacity: 0.8 }),
      h('path', { key: 'l2', d: 'M90 58 C86 46 76 44 74 48 C78 54 84 58 90 58 Z', fill: p.trim, opacity: 0.8 }),
    ];
    case 'Undead': return [
      h('path', { key: 'm1', d: 'M0 92 C20 84 30 96 50 90 C70 84 80 96 100 88 L100 100 L0 100 Z', fill: p.glow, opacity: 0.18 }),
    ];
    default: return [];
  }
}


// Species features give each of the 40 units its own silhouette.
// 'back' layers sit behind the body, 'front' layers on top of the class gear.
function speciesLayer(species, p, phase) {
  const fur = p.trim, bone = '#e6dcc4';
  const back = {
    angel: [h('path', { key: 'w1', d: 'M30 70 C10 60 2 36 8 18 C16 34 24 44 38 54 Z', fill: '#f4efe0', opacity: 0.9 }),
            h('path', { key: 'w2', d: 'M70 70 C90 60 98 36 92 18 C84 34 76 44 62 54 Z', fill: '#f4efe0', opacity: 0.9 })],
    fae:   [h('ellipse', { key: 'w1', cx: 22, cy: 50, rx: 16, ry: 26, fill: p.glow, opacity: 0.35, transform: 'rotate(-25 22 50)' }),
            h('ellipse', { key: 'w2', cx: 78, cy: 50, rx: 16, ry: 26, fill: p.glow, opacity: 0.35, transform: 'rotate(25 78 50)' })],
    bird:  [h('path', { key: 'w1', d: 'M34 66 C14 64 0 50 2 30 C12 44 22 50 40 56 Z', fill: '#4a5a78' }),
            h('path', { key: 'w2', d: 'M66 66 C86 64 100 50 98 30 C88 44 78 50 60 56 Z', fill: '#4a5a78' })],
    ghost: [h('path', { key: 'g', d: 'M18 100 C20 80 30 72 50 72 C70 72 80 80 82 100 L74 92 L66 100 L58 92 L50 100 L42 92 L34 100 L26 92 Z', fill: p.glow, opacity: 0.25 })],
    golem: [h('path', { key: 'rk1', d: 'M8 100 L14 70 L30 62 L34 80 Z', fill: '#4a3a32' }),
            h('path', { key: 'rk2', d: 'M92 100 L86 70 L70 62 L66 80 Z', fill: '#4a3a32' })],
    treant:[h('path', { key: 'br1', d: 'M36 34 L26 10 M30 20 L20 16 M26 10 L24 2', stroke: '#6b4a2a', strokeWidth: 3, fill: 'none', strokeLinecap: 'round' }),
            h('path', { key: 'br2', d: 'M64 34 L74 10 M70 20 L80 16 M74 10 L76 2', stroke: '#6b4a2a', strokeWidth: 3, fill: 'none', strokeLinecap: 'round' }),
            h('circle', { key: 'lf1', cx: 22, cy: 14, r: 4, fill: p.trim }), h('circle', { key: 'lf2', cx: 80, cy: 14, r: 4, fill: p.trim })],
  };
  const front = {
    wolf:  [h('path', { key: 'e1', d: 'M32 36 L26 14 L42 28 Z', fill: fur }), h('path', { key: 'e2', d: 'M68 36 L74 14 L58 28 Z', fill: fur }),
            h('path', { key: 'sn', d: 'M42 56 L50 68 L58 56 Z', fill: fur }), h('circle', { key: 'no', cx: 50, cy: 64, r: 2.2, fill: '#111' })],
    cat:   [h('path', { key: 'e1', d: 'M34 34 L30 18 L42 28 Z', fill: fur }), h('path', { key: 'e2', d: 'M66 34 L70 18 L58 28 Z', fill: fur }),
            h('path', { key: 'wh', d: 'M36 58 L24 56 M36 61 L24 63 M64 58 L76 56 M64 61 L76 63', stroke: '#e6dcc4', strokeWidth: 0.8 })],
    bear:  [h('circle', { key: 'e1', cx: 32, cy: 30, r: 7, fill: fur }), h('circle', { key: 'e2', cx: 68, cy: 30, r: 7, fill: fur }),
            h('ellipse', { key: 'mz', cx: 50, cy: 60, rx: 8, ry: 6, fill: '#c9a27a' }), h('circle', { key: 'no', cx: 50, cy: 58, r: 2.4, fill: '#111' })],
    boar:  [h('path', { key: 't1', d: 'M40 60 C34 60 30 54 32 48 C36 54 38 56 42 56 Z', fill: bone }),
            h('path', { key: 't2', d: 'M60 60 C66 60 70 54 68 48 C64 54 62 56 58 56 Z', fill: bone }),
            h('ellipse', { key: 'sn', cx: 50, cy: 60, rx: 6, ry: 4, fill: '#c98a8a' })],
    bull:  [h('path', { key: 'h1', d: 'M36 36 C18 36 8 26 6 12 C16 22 26 26 40 28 Z', fill: bone }),
            h('path', { key: 'h2', d: 'M64 36 C82 36 92 26 94 12 C84 22 74 26 60 28 Z', fill: bone }),
            h('circle', { key: 'ring', cx: 50, cy: 64, r: 3, fill: 'none', stroke: '#f2c14e', strokeWidth: 1.5 })],
    horse: [h('path', { key: 'e1', d: 'M38 32 L34 12 L44 26 Z', fill: fur }), h('path', { key: 'e2', d: 'M62 32 L66 12 L56 26 Z', fill: fur }),
            h('path', { key: 'mn', d: 'M44 22 C50 16 58 20 62 30 L56 34 C54 28 50 26 46 28 Z', fill: '#3a2414' })],
    demon: [h('path', { key: 'h1', d: 'M38 32 C34 26 34 18 38 12 C38 20 42 24 44 28 Z', fill: '#2a0c08', stroke: p.glow, strokeWidth: 0.8 }),
            h('path', { key: 'h2', d: 'M62 32 C66 26 66 18 62 12 C62 20 58 24 56 28 Z', fill: '#2a0c08', stroke: p.glow, strokeWidth: 0.8 })],
    skull: [h('path', { key: 'jaw', d: 'M41 58 L59 58 L57 66 L43 66 Z', fill: bone }),
            h('path', { key: 'teeth', d: 'M44 58 L44 62 M48 58 L48 63 M52 58 L52 63 M56 58 L56 62', stroke: '#2b2620', strokeWidth: 1 })],
    ghoul: [h('path', { key: 'mouth', d: 'M40 58 L44 64 L47 58 L50 65 L53 58 L56 64 L60 58 Z', fill: '#d9d0b8' })],
    elf:   [h('path', { key: 'e1', d: 'M36 46 L18 38 L36 52 Z', fill: '#d9c6a8' }), h('path', { key: 'e2', d: 'M64 46 L82 38 L64 52 Z', fill: '#d9c6a8' })],
    beak:  [h('path', { key: 'bk', d: 'M44 52 L50 74 L56 52 Z', fill: '#2a2620', stroke: p.trim, strokeWidth: 1 }),
            h('circle', { key: 'g1', cx: 44, cy: 48, r: 3, fill: p.glow, opacity: 0.8 }), h('circle', { key: 'g2', cx: 56, cy: 48, r: 3, fill: p.glow, opacity: 0.8 })],
    bird:  [h('path', { key: 'bk', d: 'M44 54 L50 66 L56 54 Z', fill: '#f2c14e' })],
    golem: [h('path', { key: 'cr', d: 'M26 76 L32 84 L28 92 M74 76 L68 84 L72 92 M50 70 L48 80 L52 88', stroke: p.glow, strokeWidth: 1.6, fill: 'none' })],
    fae:   [h('circle', { key: 's1', cx: 18, cy: 26, r: 1.5, fill: p.glow }), h('circle', { key: 's2', cx: 84, cy: 70, r: 1.5, fill: p.glow }), h('circle', { key: 's3', cx: 76, cy: 20, r: 1, fill: p.glow })],
  };
  return ((phase === 'back' ? back : front)[species] || []);
}

// Rendered artwork (see ART_DIRECTION.md). Units listed here use the image instead of the procedural bust.
export const UNIT_ART = {
  sig_aldric: 'assets/units/unit_aldric_portrait.webp',
  sig_grimble: 'assets/units/unit_grimble_portrait.webp',
  sig_vexa: 'assets/units/unit_vexa_portrait.webp',
  sig_morrow: 'assets/units/unit_morrow_portrait.webp',
  sig_kaela: 'assets/units/unit_kaela_portrait.webp',
  sig_osric: 'assets/units/unit_osric_portrait.webp',
  // the six act bosses (Blender models in art/blender/bosses/)
  thornmother: 'assets/units/unit_thornmother_portrait.webp',
  grimmaw: 'assets/units/unit_grimmaw_portrait.webp',
  azkar: 'assets/units/unit_azkar_portrait.webp',
  matron: 'assets/units/unit_matron_portrait.webp',
  hollowking: 'assets/units/unit_hollowking_portrait.webp',
  seraphine: 'assets/units/unit_seraphine_portrait.webp',
  // the 40 shop units (Blender models in art/blender/units/)
  bramble: 'assets/units/unit_bramble_portrait.webp',
  golem: 'assets/units/unit_golem_portrait.webp',
  bonearcher: 'assets/units/unit_bonearcher_portrait.webp',
  dawnarcher: 'assets/units/unit_dawnarcher_portrait.webp',
  imp: 'assets/units/unit_imp_portrait.webp',
  ashwolf: 'assets/units/unit_ashwolf_portrait.webp',
  badger: 'assets/units/unit_badger_portrait.webp',
  acolyte: 'assets/units/unit_acolyte_portrait.webp',
  sprite: 'assets/units/unit_sprite_portrait.webp',
  shade: 'assets/units/unit_shade_portrait.webp',
  boar: 'assets/units/unit_boar_portrait.webp',
  lantern: 'assets/units/unit_lantern_portrait.webp',
  hexweaver: 'assets/units/unit_hexweaver_portrait.webp',
  oracle: 'assets/units/unit_oracle_portrait.webp',
  grovestalker: 'assets/units/unit_grovestalker_portrait.webp',
  reaver: 'assets/units/unit_reaver_portrait.webp',
  zealot: 'assets/units/unit_zealot_portrait.webp',
  fenwitch: 'assets/units/unit_fenwitch_portrait.webp',
  lynx: 'assets/units/unit_lynx_portrait.webp',
  paladin: 'assets/units/unit_paladin_portrait.webp',
  thornspeaker: 'assets/units/unit_thornspeaker_portrait.webp',
  flamecaller: 'assets/units/unit_flamecaller_portrait.webp',
  centaur: 'assets/units/unit_centaur_portrait.webp',
  plague: 'assets/units/unit_plague_portrait.webp',
  bloodfang: 'assets/units/unit_bloodfang_portrait.webp',
  cinderknife: 'assets/units/unit_cinderknife_portrait.webp',
  banshee: 'assets/units/unit_banshee_portrait.webp',
  ghoul: 'assets/units/unit_ghoul_portrait.webp',
  dreadknight: 'assets/units/unit_dreadknight_portrait.webp',
  treant: 'assets/units/unit_treant_portrait.webp',
  warlock: 'assets/units/unit_warlock_portrait.webp',
  starcaller: 'assets/units/unit_starcaller_portrait.webp',
  roc: 'assets/units/unit_roc_portrait.webp',
  seraph: 'assets/units/unit_seraph_portrait.webp',
  priestess: 'assets/units/unit_priestess_portrait.webp',
  archlich: 'assets/units/unit_archlich_portrait.webp',
  huntress: 'assets/units/unit_huntress_portrait.webp',
  gorehorn: 'assets/units/unit_gorehorn_portrait.webp',
  ursoth: 'assets/units/unit_ursoth_portrait.webp',
  aurelia: 'assets/units/unit_aurelia_portrait.webp',
};

export function Portrait({ defId, size = 64, className = '' }) {
  const d = UNIT_BY_ID[defId];
  const [first, cls] = d.traits;
  const faction = d.look || first;
  const p = FACTION_PALETTE[faction];
  const gid = `pg-${defId}`;
  if (UNIT_ART[defId]) {
    return h('svg', { viewBox: '0 0 100 100', width: size, height: size, className: 'portrait art ' + className, 'aria-hidden': true },
      h('defs', null,
        h('radialGradient', { id: gid, cx: '50%', cy: '38%', r: '70%' },
          h('stop', { offset: '0%', stopColor: p.bg1 }),
          h('stop', { offset: '100%', stopColor: p.bg2 }))),
      h('rect', { width: 100, height: 100, fill: `url(#${gid})` }),
      h('circle', { cx: 50, cy: 46, r: 34, fill: p.glow, opacity: 0.12 }),
      h('image', { href: UNIT_ART[defId], x: 0, y: 0, width: 100, height: 100, preserveAspectRatio: 'xMidYMid slice' }));
  }
  const hue = d.hue != null ? d.hue : (hashStr(defId) % 40) - 20;
  return h('svg', { viewBox: '0 0 100 100', width: size, height: size, className: 'portrait ' + className, 'aria-hidden': true, style: { filter: `hue-rotate(${hue}deg)` } },
    h('defs', null,
      h('radialGradient', { id: gid, cx: '50%', cy: '38%', r: '70%' },
        h('stop', { offset: '0%', stopColor: p.bg1 }),
        h('stop', { offset: '100%', stopColor: p.bg2 })),
      h('filter', { id: 'glow', x: '-50%', y: '-50%', width: '200%', height: '200%' },
        h('feGaussianBlur', { stdDeviation: 2.2, result: 'b' }),
        h('feMerge', null, h('feMergeNode', { in: 'b' }), h('feMergeNode', { in: 'SourceGraphic' })))),
    h('rect', { width: 100, height: 100, fill: `url(#${gid})` }),
    h('circle', { cx: 50, cy: 46, r: 30, fill: p.glow, opacity: 0.08 }),
    ...factionLayer(faction, p),
    ...speciesLayer(d.species, p, 'back'),
    h('path', { d: BUST, fill: p.body, stroke: p.trim, strokeWidth: 1, opacity: d.species === 'ghost' ? 0.55 : 1 }),
    ...classLayer(cls, p, faction),
    ...speciesLayer(d.species, p, 'front'),
    d.boss ? h('path', { d: 'M30 22 L36 6 L43 16 L50 2 L57 16 L64 6 L70 22 Z', fill: '#f2c14e', stroke: '#7a5a12', strokeWidth: 1 }) : null,
  );
}

// ---- Trait glyphs ----
const TRAIT_PATHS = {
  Guardian: 'M12 2 L21 6 L20 14 C19 18 16 21 12 23 C8 21 5 18 4 14 L3 6 Z',
  Arcanist: 'M12 2 L14.5 9 L22 9.5 L16 14 L18 21.5 L12 17 L6 21.5 L8 14 L2 9.5 L9.5 9 Z',
  Assassin: 'M18 2 L22 6 L9 19 L11 21 L9 23 L6 20 L3 23 L1 21 L4 18 L1 15 L3 13 L5 15 Z',
  Ranger: 'M4 2 C14 6 18 10 22 20 L20 22 C16 14 10 10 2 4 Z M2 22 L22 2 M16 2 L22 2 L22 8',
  Mystic: 'M12 5 C18 5 22 12 22 12 C22 12 18 19 12 19 C6 19 2 12 2 12 C2 12 6 5 12 5 Z M12 9 A3 3 0 1 0 12.01 9 Z',
  Berserker: 'M7 22 L17 4 M14 2 C20 2 23 7 21 12 L15 8 Z M10 2 C4 2 1 7 3 12 L9 8 Z',
  Beast: 'M12 13 C16 13 19 17 18 20 C17 22 14 21 12 21 C10 21 7 22 6 20 C5 17 8 13 12 13 Z M5 6 A2.5 3 0 1 0 5.01 6 Z M19 6 A2.5 3 0 1 0 19.01 6 Z M9 3 A2.2 2.8 0 1 0 9.01 3 Z M15 3 A2.2 2.8 0 1 0 15.01 3 Z',
  Undead: 'M12 2 C18 2 21 6 21 11 C21 14 19 16 17 17 L17 21 L7 21 L7 17 C5 16 3 14 3 11 C3 6 6 2 12 2 Z M8 10 A2 2 0 1 0 8.01 10 Z M16 10 A2 2 0 1 0 16.01 10 Z',
  Infernal: 'M12 2 C14 7 19 9 19 15 C19 19 16 22 12 22 C8 22 5 19 5 15 C5 11 8 10 9 6 C10 9 11 10 12 10 C12 7 12 5 12 2 Z',
  Sylvan: 'M20 3 C20 13 15 20 6 20 C5 14 8 4 20 3 Z M4 22 C8 16 12 12 16 8',
  Celestial: 'M12 7 A5 5 0 1 0 12.01 7 Z M12 0 L12 4 M12 20 L12 24 M0 12 L4 12 M20 12 L24 12 M3.5 3.5 L6.3 6.3 M17.7 17.7 L20.5 20.5 M3.5 20.5 L6.3 17.7 M17.7 6.3 L20.5 3.5',
};

export function TraitIcon({ name, color, size = 18 }) {
  const stroke = ['Ranger', 'Berserker', 'Sylvan', 'Celestial'].includes(name);
  return h('svg', { viewBox: '0 0 24 24', width: size, height: size, className: 'trait-icon', 'aria-hidden': true },
    h('path', { d: TRAIT_PATHS[name], fill: color, stroke: stroke ? color : 'none', strokeWidth: stroke ? 2 : 0, strokeLinecap: 'round', fillRule: 'evenodd' }));
}

// ---- Relic glyphs ----
const RELIC_GLYPHS = {
  banner: 'M6 2 L6 30 M6 4 L26 4 L22 11 L26 18 L6 18 Z',
  crown: 'M3 24 L5 9 L11 16 L16 5 L21 16 L27 9 L29 24 Z M4 27 L28 27',
  chalice: 'M7 4 L25 4 C25 13 21 17 16 17 C11 17 7 13 7 4 Z M16 17 L16 25 M10 28 L22 28',
  scroll: 'M8 5 L24 5 L24 25 C24 28 21 28 21 25 L21 8 M8 5 C5 5 5 9 8 9 L21 9 M11 13 L19 13 M11 17 L19 17 M11 21 L17 21',
  feather: 'M26 3 C14 5 7 13 6 26 L9 26 C11 17 17 10 26 3 Z M6 26 L4 30 M10 18 L16 17 M13 12 L19 12',
  shield: 'M16 3 L27 7 L26 17 C25 23 21 27 16 29 C11 27 7 23 6 17 L5 7 Z',
  prism: 'M16 3 L28 26 L4 26 Z M16 3 L16 26',
  fang: 'M6 5 L26 5 C26 9 23 11 21 11 L18 27 L15 11 C11 11 6 9 6 5 Z',
  ledger: 'M6 4 L24 4 L26 6 L26 28 L6 28 Z M10 10 L22 10 M10 15 L22 15 M10 20 L18 20',
  blade: 'M25 3 L29 7 L12 24 L8 20 Z M8 20 L4 24 L8 28 L12 24 M6 18 L14 26',
  thorn: 'M16 2 L19 12 L29 9 L21 16 L29 23 L19 20 L16 30 L13 20 L3 23 L11 16 L3 9 L13 12 Z',
  hourglass: 'M7 3 L25 3 M7 29 L25 29 M9 3 C9 12 16 13 16 16 C16 19 9 20 9 29 M23 3 C23 12 16 13 16 16 C16 19 23 20 23 29',
  book: 'M4 6 C9 4 13 5 16 8 C19 5 23 4 28 6 L28 26 C23 24 19 25 16 28 C13 25 9 24 4 26 Z M16 8 L16 28',
  belt: 'M2 12 L30 12 L30 20 L2 20 Z M12 9 L20 9 L20 23 L12 23 Z',
  coin: 'M16 3 A13 13 0 1 0 16.01 3 Z M16 9 L16 23 M12 12 C12 9 20 9 20 12 C20 15 12 16 12 19 C12 22 20 22 20 19',
  horn: 'M4 22 C10 22 20 18 26 6 L29 8 C26 20 18 28 6 28 Z M4 22 L4 28',
  gem: 'M9 4 L23 4 L29 12 L16 29 L3 12 Z M3 12 L29 12 M9 4 L13 12 L16 29 M23 4 L19 12 L16 29',
  totem: 'M10 3 L22 3 L22 11 L10 11 Z M8 11 L24 11 L24 19 L8 19 Z M11 19 L21 19 L21 29 L11 29 Z M13 7 L13 7.5 M19 7 L19 7.5 M12 15 L20 15',
  bell: 'M16 3 L16 6 M8 22 C8 10 10 6 16 6 C22 6 24 10 24 22 L27 25 L5 25 Z M13 25 C13 29 19 29 19 25',
  scale: 'M16 3 L16 28 M10 28 L22 28 M5 8 L27 8 M5 8 L1 17 L9 17 Z M27 8 L23 17 L31 17 Z',
  egg: 'M16 3 C9 3 5 14 5 20 C5 26 10 29 16 29 C22 29 27 26 27 20 C27 14 23 3 16 3 Z M9 18 L13 15 L17 19 L21 15 L24 18',
  dice: 'M5 5 L27 5 L27 27 L5 27 Z M11 11 L11 11.5 M21 11 L21 11.5 M16 16 L16 16.5 M11 21 L11 21.5 M21 21 L21 21.5',
  eye: 'M2 16 C8 6 24 6 30 16 C24 26 8 26 2 16 Z M16 11 A5 5 0 1 0 16.01 11 Z',
  skull: 'M16 3 C24 3 28 8 28 15 C28 19 25 21 23 22 L23 28 L9 28 L9 22 C7 21 4 19 4 15 C4 8 8 3 16 3 Z M11 14 A2.5 2.5 0 1 0 11.01 14 Z M21 14 A2.5 2.5 0 1 0 21.01 14 Z M14 28 L14 24 M18 28 L18 24',
  tree: 'M16 29 L16 16 M16 20 L10 14 M16 18 L22 12 M16 3 C8 3 4 9 7 14 C3 18 8 23 13 20 M16 3 C24 3 28 9 25 14 C29 18 24 23 19 20',
  heart: 'M16 28 C6 20 2 15 2 10 C2 5 6 3 9.5 3 C12.5 3 14.5 5 16 7 C17.5 5 19.5 3 22.5 3 C26 3 30 5 30 10 C30 15 26 20 16 28 Z',
};

// Rendered relic models (art/blender/relics). Character passives and enemy affixes keep their line glyphs.
const RELIC_ART = new Set([
  'warbanner',
  'goldcrown',
  'chalice',
  'contract',
  'phoenix',
  'aegis',
  'prism',
  'fang',
  'ledger',
  'edge',
  'thorns',
  'hourglass',
  'tome',
  'belt',
  'coin',
  'horn',
  'motley',
  'prismmany',
  'bloodline',
  'bloodcodex',
  'feraltotem',
  'gravelantern',
  'lonewolf',
  'compound',
  'princeseal',
  'satchel',
  'goose',
  'loadeddice',
  'favor',
  'streaker',
  'echostone',
  'siphon',
  'spellblade',
  'phylactery',
  'grimoire',
  'bell',
  'circle',
  'broodegg',
  'worldseed',
  'souljar',
  'bloodoath',
  'doomclock',
  'stakes',
  'laststand',
  'martyr',
  'solitary',
  'chr_aldric',
  'chr_vexa',
  'chr_grimble',
  'chr_morrow',
  'chr_kaela',
  'chr_osric',
  'tyrant',
  'emberheart',
  'agesglass',
  'purse',
  'warhost',
]);

export function RelicIcon({ relic, size = 34 }) {
  if (RELIC_ART.has(relic.id)) {
    const px = Math.round(size * 1.35);   // the models fill their square; line glyphs leave a margin
    return h('img', { src: `assets/relics/relic_${relic.id}.webp`, width: px, height: px, className: 'relic-icon art', alt: '', draggable: false, loading: 'lazy' });
  }
  return h('svg', { viewBox: '0 0 32 32', width: size, height: size, className: 'relic-icon', 'aria-hidden': true },
    h('path', { d: RELIC_GLYPHS[relic.glyph], fill: 'none', stroke: relic.color, strokeWidth: 2.2, strokeLinejoin: 'round', strokeLinecap: 'round' }));
}

export function GoldIcon({ size = 16 }) {
  return h('svg', { viewBox: '0 0 20 20', width: size, height: size, className: 'gold-icon', 'aria-hidden': true },
    h('circle', { cx: 10, cy: 10, r: 8.5, fill: '#f2c14e', stroke: '#8a6414', strokeWidth: 1.5 }),
    h('circle', { cx: 10, cy: 10, r: 5, fill: 'none', stroke: '#b8861f', strokeWidth: 1.2 }));
}

export function HeartIcon({ size = 16 }) {
  return h('svg', { viewBox: '0 0 20 20', width: size, height: size, 'aria-hidden': true },
    h('path', { d: 'M10 17 C4 12 1 9 1 6 C1 3 3.5 1.5 5.8 1.5 C7.6 1.5 9 2.6 10 4 C11 2.6 12.4 1.5 14.2 1.5 C16.5 1.5 19 3 19 6 C19 9 16 12 10 17 Z', fill: '#d33a3a', stroke: '#6e1515', strokeWidth: 1 }));
}
