// Unit database. Pure data: base (1-star) stats, traits and ability parameters.
// `v` arrays hold ability values for 1★ / 2★ / 3★.

export const RARITY = {
  0: { name: 'Signature', color: '#f3d48a' },
  1: { name: 'Common', color: '#a9b1bb' },
  2: { name: 'Uncommon', color: '#43c871' },
  3: { name: 'Rare', color: '#3f93ff' },
  4: { name: 'Epic', color: '#b866ff' },
  5: { name: 'Legendary', color: '#ffb12e' },
};

// How many copies of each cost exist in the shared pool.
export const POOL_SIZE = { 1: 22, 2: 18, 3: 15, 4: 10, 5: 8 };

import { ABILITIES } from './abilities.js';
export { ABILITIES };

// job: the unit's tactical role. species/hue: portrait variation.
// `look` (optional) sets the palette faction for a unit whose traits hold no faction.
const U = (id, name, cost, faction, cls, s, ability, v, title, job, species, hue) => ({
  id, name, cost, traits: [faction, cls], title, job, species, hue,
  hp: s[0], ad: s[1], as: s[2], range: s[3], armor: s[4], mr: s[5], mana: s[6], startMana: s[7],
  ability, abilityValues: v,
});

// 40 units: 10 Common, 9 Uncommon, 9 Rare, 7 Epic, 5 Legendary.
//            id                name                  cost faction      class        [hp,  ad,  as,  rng,arm,mr, mana,start] ability        values              title                          job          species     hue
export const UNITS = [
  // ---- Common (1) ----
  U('bramble',   'Bramble Warden',      1, 'Sylvan',    'Guardian',  [650, 45, 0.60, 1, 35, 25, 70, 20], 'rootwall',     [280, 480, 850],   'Rootbound sentinel',          'Tank',       'treant',   0),
  U('golem',     'Brimstone Golem',     1, 'Infernal',  'Guardian',  [630, 42, 0.60, 1, 35, 20, 80, 30], 'moltenskin',   [220, 380, 650],   'Slag given a grudge',         'Tank',       'golem',    0),
  U('bonearcher','Bone Archer',         1, 'Undead',    'Ranger',    [430, 52, 0.75, 4, 15, 15, 60, 0],  'pierce',       [130, 210, 360],   'Crypt marksman',              'Marksman',   'skull',    0),
  U('dawnarcher','Dawnguard Archer',    1, 'Celestial', 'Ranger',    [440, 50, 0.75, 4, 15, 15, 60, 10], 'sunshot',      [140, 220, 360],   'First arrow of morning',      'Controller', 'human',    10),
  U('imp',       'Ember Imp',           1, 'Infernal',  'Arcanist',  [420, 38, 0.65, 3, 15, 20, 60, 20], 'fireball',     [170, 260, 420],   'Spark of the pit',            'Mage',       'demon',    0),
  U('ashwolf',   'Ashfang Wolf',        1, 'Beast',     'Berserker', [560, 55, 0.75, 1, 25, 15, 60, 0],  'pounce',       [120, 190, 320],   'Cinder-pelted hunter',        'Bruiser',    'wolf',     0),
  U('badger',    'Ironhide Badger',     1, 'Beast',     'Berserker', [600, 52, 0.75, 1, 30, 20, 60, 10], 'frenzy',       [0.6, 0.9, 1.4],   'Too angry to stop',           'Bruiser',    'bear',     -25),
  U('acolyte',   'Acolyte of Dawn',     1, 'Celestial', 'Mystic',    [450, 35, 0.60, 3, 15, 25, 80, 30], 'dawnlight',    [240, 380, 620],   'Keeper of the first light',   'Support',    'human',    0),
  U('sprite',    'Thistle Sprite',      1, 'Sylvan',    'Mystic',    [400, 30, 0.65, 3, 10, 20, 70, 30], 'pollen',       [30, 45, 70],      'Pollen on the wind',          'Support',    'fae',      40),
  U('shade',     'Shade Cutthroat',     1, 'Undead',    'Assassin',  [490, 61, 0.75, 1, 15, 15, 60, 0],  'shadowstep',   [110, 180, 300],   'Knife in the dark',           'Assassin',   'wraith',   0),

  // ---- Uncommon (2) ----
  U('boar',      'Thornback Boar',      2, 'Beast',     'Guardian',  [740, 55, 0.60, 1, 38, 25, 90, 30], 'gorecharge',   [220, 360, 620],   'Bristling bulwark',           'Tank',       'boar',     0),
  U('lantern',   'Lantern Warden',      2, 'Celestial', 'Guardian',  [820, 50, 0.60, 1, 45, 30, 90, 40], 'beacon',       [250, 420, 720],   'Light for the lost',          'Tank',       'human',    -30),
  U('hexweaver', 'Hexweaver',           2, 'Undead',    'Arcanist',  [500, 40, 0.65, 3, 15, 25, 70, 20], 'hex',          [200, 310, 500],   'Stitcher of curses',          'Controller', 'skull',    20),
  U('oracle',    'Starlit Oracle',      2, 'Celestial', 'Arcanist',  [480, 42, 0.65, 3, 15, 25, 80, 30], 'starfall',     [230, 350, 560],   'Reader of falling stars',     'Controller', 'angel',    0),
  U('grovestalker','Grove Stalker',     2, 'Sylvan',    'Ranger',    [520, 62, 0.75, 4, 20, 15, 60, 0],  'volley',       [110, 180, 300],   'Arrow of the old wood',       'Marksman',   'elf',      0),
  U('reaver',    'Cinder Reaver',       2, 'Infernal',  'Berserker', [700, 66, 0.70, 1, 30, 20, 60, 0],  'whirlwind',    [140, 220, 380],   'Axe of smoldering iron',      'Bruiser',    'demon',    0),
  U('zealot',    'Ashen Zealot',        2, 'Infernal',  'Berserker', [700, 62, 0.70, 1, 30, 20, 60, 0],  'bloodrite',    [150, 240, 400],   'Pays in blood, gladly',       'Bruiser',    'human',    30),
  U('fenwitch',  'Fen Witch',           2, 'Sylvan',    'Mystic',    [520, 40, 0.60, 3, 20, 25, 80, 30], 'bogmend',      [320, 500, 800],   'Brewer of bog remedies',      'Support',    'elf',      -20),
  U('lynx',      'Shadeleaf Lynx',      2, 'Sylvan',    'Assassin',  [580, 71, 0.85, 1, 20, 20, 60, 10], 'vanish',       [160, 260, 440],   'Gone between two leaves',     'Assassin',   'cat',      0),

  // ---- Rare (3) ----
  U('paladin',   'Ironbound Paladin',   3, 'Celestial', 'Guardian',  [900, 62, 0.65, 1, 42, 30, 90, 40], 'consecrate',   [180, 280, 480],   'Oath-sworn shield',           'Tank',       'human',    0),
  U('thornspeaker','Thornspeaker',      3, 'Sylvan',    'Arcanist',  [600, 45, 0.65, 3, 20, 30, 80, 30], 'snare',        [270, 410, 680],   'Voice of the briar',          'Controller', 'treant',   25),
  U('flamecaller','Flamecaller',        3, 'Infernal',  'Ranger',    [600, 78, 0.80, 4, 20, 20, 70, 10], 'flamevolley',  [60, 95, 160],     'Archer of the burning sky',   'Marksman',   'demon',    -15),
  U('centaur',   'Hornbow Centaur',     3, 'Beast',     'Ranger',    [680, 72, 0.80, 4, 25, 20, 70, 10], 'hitandrun',    [150, 240, 400],   'Never where you aimed',       'Marksman',   'horse',    0),
  U('plague',    'Plaguebringer',       3, 'Undead',    'Mystic',    [700, 50, 0.65, 2, 25, 30, 80, 30], 'miasma',       [290, 460, 800],   'Censer of rot',               'Controller', 'beak',     0),
  U('bloodfang', 'Bloodfang Stalker',   3, 'Beast',     'Assassin',  [670, 84, 0.85, 1, 25, 20, 70, 10], 'rend',         [220, 350, 600],   'Scent of the wounded',        'Assassin',   'wolf',     -30),
  { ...U('cinderknife','Cinderknife',        3, 'Berserker', 'Assassin',  [640, 86, 0.85, 1, 22, 20, 70, 10], 'emberdance',   [160, 250, 420],   'Blade quenched in magma',     'Assassin',   'demon',    20), look: 'Infernal' }, // Berserker/Assassin, drawn in Infernal colours
  U('banshee',   'Wailing Banshee',     3, 'Undead',    'Assassin',  [640, 70, 0.80, 1, 20, 30, 80, 20], 'wail',         [180, 280, 480],   'Her grief has a voice',       'Assassin',   'ghost',    0),
  U('ghoul',     'Barrow Ghoul',        3, 'Undead',    'Berserker', [800, 72, 0.75, 1, 32, 20, 70, 10], 'devour',       [200, 320, 550],   'Gnawer of tombs',             'Bruiser',    'ghoul',    0),

  // ---- Epic (4) ----
  U('dreadknight','Dread Knight',       4, 'Undead',    'Guardian',  [1180, 82, 0.70, 1, 52, 40, 100, 40], 'palemarch',  [500, 820, 1400],  'Rider of the pale march',     'Tank',       'skull',    -15),
  U('treant',    'Elder Treant',        4, 'Sylvan',    'Guardian',  [1300, 75, 0.60, 1, 50, 40, 100, 40], 'uproot',     [300, 480, 850],   'Older than the road',         'Tank',       'treant',   -35),
  U('warlock',   'Infernal Warlock',    4, 'Infernal',  'Arcanist',  [800, 55, 0.70, 3, 25, 35, 90, 30], 'meteor',       [380, 600, 1050],  'Contract-bound pyromancer',   'Mage',       'demon',    40),
  U('starcaller','Starcaller Ilun',     4, 'Celestial', 'Arcanist',  [780, 50, 0.70, 3, 25, 35, 90, 30], 'barrage',      [160, 240, 420],   'Speaks in constellations',    'Mage',       'angel',    35),
  U('roc',       'Stormwing Roc',       4, 'Beast',     'Ranger',    [850, 95, 0.85, 4, 25, 25, 70, 10], 'chainlightning',[240, 380, 650],  'Thunder over the peaks',      'Mage',       'bird',     0),
  U('seraph',    'Sunblade Seraph',     4, 'Celestial', 'Assassin',  [880, 110, 0.90, 1, 30, 30, 70, 20], 'judgment',    [380, 600, 1050],   'Judgment on wings',           'Assassin',   'angel',    -20),
  U('priestess', 'Pyre Priestess',      4, 'Infernal',  'Mystic',    [820, 50, 0.70, 3, 25, 35, 90, 30], 'kindle',       [0.3, 0.4, 0.7], 'Keeper of the funeral flame', 'Support',    'human',    -40),

  // ---- Legendary (5) ----
  U('archlich',  'Archlich Varkoth',    5, 'Undead',    'Arcanist',  [1050, 68, 0.75, 3, 30, 45, 100, 40], 'raisedead',  [480, 800, 2400],  'The Hollow Crown',            'Summoner',   'skull',    30),
  U('huntress',  'Ylvarra, Wild Huntress',5,'Sylvan',   'Ranger',    [1000, 110, 0.85, 4, 30, 30, 80, 20], 'markprey',   [400, 650, 2000],  'The forest keeps her promises','Marksman',  'elf',      15),
  U('gorehorn',  'Gorehorn the Untamed',5, 'Infernal',  'Guardian' , [1500, 120, 0.85, 1, 45, 35, 80, 20], 'stampede',   [300, 520, 1800],  'Lord of the red plains',      'Bruiser',    'bull',     0),
  U('ursoth',    'Ursoth, Mountain\u2019s Wrath',5,'Beast','Berserker',[1500, 105, 0.70, 1, 50, 40, 100, 40], 'earthshatter',[300, 520, 1800], 'The avalanche walks',         'Tank',       'bear',     20),
  U('aurelia',   'Aurelia, Dawn Queen', 5, 'Celestial', 'Mystic',    [1150, 75, 0.75, 3, 35, 45, 100, 50], 'sunrise',    [460, 720, 2200],  'Last light of the empire',    'Support',    'angel',    10),
];

export const JOB_INFO = {
  Tank:       'Soaks damage at the front and protects allies.',
  Bruiser:    'Durable melee damage that wins drawn-out brawls.',
  Assassin:   'Dives past the front line to kill fragile backliners.',
  Marksman:   'Sustained ranged damage from the back row.',
  Mage:       'Burst and area damage through abilities.',
  Controller: 'Disrupts enemies with stuns, roots, blinds and debuffs.',
  Support:    'Heals, shields, mana and buffs for the team.',
  Summoner:   'Fills the board with extra bodies.',
};

// Boss units never appear in the shop. Two candidates per act; the run's
// seed picks one, and it is shown at the top of the map from the start.
const B = (id, act, name, traits, title, stats, ability, v, species, hue, intro) => ({
  id, act, name, cost: 5, traits, title, boss: true, job: 'Boss', species, hue, intro,
  hp: stats[0], ad: stats[1], as: stats[2], range: stats[3], armor: stats[4], mr: stats[5], mana: stats[6], startMana: stats[7],
  ability, abilityValues: [v, v, v],
});
export const BOSSES = {
  thornmother: B('thornmother', 1, 'Mother Thornroot', ['Sylvan', 'Guardian'], 'Heart of the strangling wood',
    [2100, 68, 0.6, 1, 32, 25, 100, 20], 'seedstorm', 150, 'treant', -20,
    'Roots grasp everything within reach and thornlings sprout around her. Spread out and kill her seedlings fast.'),
  grimmaw: B('grimmaw', 1, 'Grimmaw, the Pack Alpha', ['Beast', 'Berserker'], 'First of the hunt',
    [1900, 84, 0.8, 1, 28, 22, 100, 20], 'packcall', 0, 'wolf', 15,
    'Calls fresh wolves and whips the pack into a frenzy. Tanks and area damage keep the pack in check.'),
  azkar: B('azkar', 2, 'Azkar the Pyrelord', ['Infernal', 'Arcanist'], 'He burned the old kingdom twice',
    [4300, 90, 0.7, 3, 35, 50, 100, 30], 'cinderfall', 320, 'demon', 0,
    'Meteors rain on three of your units and leave the ground burning. Units that move off marked tiles survive.'),
  matron: B('matron', 2, 'The Pale Matron', ['Undead', 'Mystic'], 'She keeps the barrow\u2019s children',
    [4500, 80, 0.7, 2, 35, 45, 90, 30], 'lament', 280, 'ghost', 0,
    'Her lament drains everything around her, terrifies your front line and mends her court. Burst her down.'),
  hollowking: B('hollowking', 3, 'The Hollow King', ['Undead', 'Guardian'], 'Sovereign of the barrow',
    [5600, 140, 0.7, 1, 55, 45, 100, 30], 'gravetoll', 400, 'skull', 0,
    'The grave bell tolls over your formation and the dead rise to serve him. Do not stand clustered.'),
  seraphine: B('seraphine', 3, 'Seraphine, the Fallen Sun', ['Celestial', 'Assassin'], 'Light that learned to cut',
    [5200, 160, 0.85, 1, 45, 45, 80, 20], 'eclipse', 420, 'angel', 180,
    'She descends on your three weakest units in turn. Guard your backline and keep them healthy.'),
};
export const BOSS_POOL = { 1: ['thornmother', 'grimmaw'], 2: ['azkar', 'matron'], 3: ['hollowking', 'seraphine'] };

// Summoned units never appear in the shop.
const S = (id, name, traits, title, stats, species, hue) => ({
  id, name, cost: 1, traits, title, summon: true, job: 'Summon', species, hue,
  hp: stats[0], ad: stats[1], as: stats[2], range: 1, armor: stats[3], mr: stats[4], mana: 999, startMana: 0,
  ability: 'none', abilityValues: [0, 0, 0],
});
export const SUMMONS = {
  skeleton:  S('skeleton', 'Risen Skeleton', ['Undead', 'Berserker'], 'Called from the barrow', [360, 36, 0.8, 10, 10], 'skull', 0),
  thornling: S('thornling', 'Thornling', ['Sylvan', 'Guardian'], 'A seedling with teeth', [420, 30, 0.7, 30, 20], 'treant', 30),
  packwolf:  S('packwolf', 'Pack Wolf', ['Beast', 'Berserker'], 'Hungry and loyal', [380, 45, 0.9, 15, 10], 'wolf', -10),
};


// Signature champions: one per character, never offered in shops.
const SIG = (id, name, faction, cls, stats, ability, v, title, job, species, hue) => ({
  ...U(id, name, 3, faction, cls, stats, ability, v, title, job, species, hue), signature: true,
});
export const SIGNATURES = {
  sig_aldric:  SIG('sig_aldric',  'Aldric, the Warden',   'Celestial', 'Guardian', [800, 50, 0.6, 1, 40, 30, 90, 40], 'bulwark',   [200, 340, 620], 'The wall that walks', 'Tank', 'human', 20),
  sig_vexa:    SIG('sig_vexa',    'Vexa, Ember Witch',    'Infernal',  'Arcanist', [500, 38, 0.65, 3, 15, 25, 80, 30],   'pyrestorm', [170, 260, 460], 'She smiles at fire', 'Mage', 'human', -25),
  sig_grimble: SIG('sig_grimble', 'Grimble',              'Beast',     'Ranger',   [480, 56, 0.75, 4, 15, 15, 60, 10],   'goldshot',  [170, 270, 460], 'Every bolt has a price', 'Marksman', 'cat', 35),
  sig_morrow:  SIG('sig_morrow',  'Morrow, Gravecaller',  'Undead',    'Mystic',   [540, 36, 0.6, 3, 20, 30, 90, 30],  'bonewall',  [0.25, 0.35, 0.6], 'Speaks for the buried', 'Summoner', 'skull', -40),
  sig_kaela:   SIG('sig_kaela',   'Kaela Swiftwind',      'Sylvan',    'Assassin', [520, 62, 0.85, 1, 15, 15, 70, 10],   'tempest',   [120, 190, 330], 'Gone before the leaves fall', 'Assassin', 'elf', -10),
  sig_osric:   SIG('sig_osric',   'Brother Osric',        'Celestial', 'Mystic',   [560, 32, 0.6, 2, 20, 30, 90, 40],  'sanctuary', [280, 440, 780], 'Walks so others may rest', 'Support', 'human', 40),
};

export const UNIT_BY_ID = Object.fromEntries([...UNITS, ...Object.values(BOSSES), ...Object.values(SUMMONS), ...Object.values(SIGNATURES)].map((u) => [u.id, u]));

// Battlefield role, derived from class and range.
export function unitRole(defId) {
  const d = UNIT_BY_ID[defId];
  if (d.traits.includes('Assassin')) return 'assassin';
  return d.range > 1 ? 'back' : 'front';
}

export const ROLE_INFO = {
  front:    { label: 'Frontline', text: 'Melee. Engages the nearest enemy and prefers foes already in reach.' },
  back:     { label: 'Backline', text: 'Ranged. Shoots the nearest enemy in range, steps away from melee, and deals 35% less attack damage while an enemy is adjacent.' },
  assassin: { label: 'Assassin', text: 'Dives the enemy backline, preferring ranged units.' },
};

// Arcanists and Mystics channel mana passively.
export function manaRegen(defId) {
  const d = UNIT_BY_ID[defId];
  return d.traits.includes('Arcanist') || d.traits.includes('Mystic') ? 3 : 0;
}

export const STAR_MULT = { 1: 1, 2: 1.8, 3: 3.24 };

export function unitStats(defId, star) {
  const d = UNIT_BY_ID[defId];
  const m = STAR_MULT[star];
  return {
    hp: Math.round(d.hp * m),
    ad: Math.round(d.ad * m),
    as: d.as,
    range: d.range,
    armor: d.armor,
    mr: d.mr,
    mana: d.mana,
    startMana: d.startMana,
    abilityValue: d.abilityValues[star - 1],
  };
}

export function abilityText(defId, star) {
  const d = UNIT_BY_ID[defId];
  const a = ABILITIES[d.ability];
  return { name: a.name, text: a.text(d.abilityValues[star - 1]), cast: a.cast, cd: a.cd };
}
