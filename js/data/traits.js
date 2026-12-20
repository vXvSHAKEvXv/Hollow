// Trait (synergy) definitions. Each tier lists the unit count needed and the
// effect values; synergy.js turns active tiers into combat modifiers.

export const TRAITS = {
  // ---- Classes ----
  Guardian: {
    kind: 'class', color: '#c9a24a',
    desc: 'All allies gain bonus armor and magic resist.',
    tiers: [
      { count: 2, armor: 15, text: '+15 armor & MR to all allies' },
      { count: 4, armor: 22, text: '+22 armor & MR to all allies' },
      { count: 6, armor: 32, text: '+32 armor & MR to all allies' },
    ],
  },
  Arcanist: {
    kind: 'class', color: '#6aa8ff',
    desc: 'All allies deal increased ability damage.',
    tiers: [
      { count: 2, abilityDmg: 0.25, text: '+25% ability damage for the team' },
      { count: 4, abilityDmg: 0.4, text: '+40% ability damage for the team' },
      { count: 6, abilityDmg: 0.7, text: '+70% ability damage for the team' },
    ],
  },
  Assassin: {
    kind: 'class', color: '#c25bd6',
    desc: 'Assassins leap to the enemy backline at the start of combat, target backliners and gain critical strike chance.',
    tiers: [
      { count: 2, crit: 0.35, critDmg: 0, text: 'Assassins: +35% crit, leap to the backline' },
      { count: 4, crit: 0.55, critDmg: 0.3, text: 'Assassins: +55% crit, +30% crit damage, leap' },
      { count: 6, crit: 0.7, critDmg: 0.45, text: 'Assassins: +70% crit, +45% crit damage, leap' },
    ],
  },
  Ranger: {
    kind: 'class', color: '#69c46d',
    desc: 'Rangers gain attack speed.',
    tiers: [
      { count: 2, as: 0.3, text: 'Rangers: +30% attack speed' },
      { count: 4, as: 0.6, text: 'Rangers: +60% attack speed' },
      { count: 6, as: 0.7, text: 'Rangers: +70% attack speed' },
    ],
  },
  Mystic: {
    kind: 'class', color: '#5fd6c8',
    desc: 'All allies regenerate a share of their maximum health every second; larger circles also restore mana.',
    tiers: [
      { count: 2, regen: 0.025, mana: 0, text: 'Team regenerates 2.5% max HP per second' },
      { count: 4, regen: 0.05, mana: 2, text: 'Team regenerates 5% max HP and 2 mana per second' },
      { count: 6, regen: 0.07, mana: 4, text: 'Team regenerates 7% max HP and 4 mana per second' },
    ],
  },
  Berserker: {
    kind: 'class', color: '#e0623f',
    desc: 'Berserkers gain attack damage and lifesteal.',
    tiers: [
      { count: 2, ad: 0.3, lifesteal: 0.15, text: 'Berserkers: +30% AD, 15% lifesteal' },
      { count: 4, ad: 0.5, lifesteal: 0.25, text: 'Berserkers: +50% AD, 25% lifesteal' },
      { count: 6, ad: 0.8, lifesteal: 0.4, text: 'Berserkers: +80% AD, 40% lifesteal' },
    ],
  },
  // ---- Factions ----
  Beast: {
    kind: 'faction', color: '#d9934a',
    desc: 'Beasts gain attack speed.',
    tiers: [
      { count: 2, as: 0.2, text: 'Beasts: +20% attack speed' },
      { count: 4, as: 0.4, text: 'Beasts: +40% attack speed' },
      { count: 6, as: 0.7, text: 'Beasts: +70% attack speed' },
    ],
  },
  Undead: {
    kind: 'faction', color: '#8fa37a',
    desc: 'Enemies lose armor and magic resist.',
    tiers: [
      { count: 2, shred: 12, text: 'Enemies: −12 armor & MR' },
      { count: 4, shred: 25, text: 'Enemies: −25 armor & MR' },
      { count: 6, shred: 40, text: 'Enemies: −40 armor & MR' },
    ],
  },
  Infernal: {
    kind: 'faction', color: '#ff6a3d',
    desc: 'Infernal units deal increased damage.',
    tiers: [
      { count: 2, dmg: 0.25, text: 'Infernals: +25% damage' },
      { count: 4, dmg: 0.45, text: 'Infernals: +45% damage' },
      { count: 6, dmg: 0.8, text: 'Infernals: +80% damage' },
    ],
  },
  Sylvan: {
    kind: 'faction', color: '#7bd36a',
    desc: 'Sylvan units gain bonus maximum health and keep growing stronger the longer a fight lasts (up to 10 times).',
    tiers: [
      { count: 2, hp: 0.3, growth: 0.02, text: 'Sylvans: +30% max HP; +2% AD every 2s' },
      { count: 4, hp: 0.5, growth: 0.035, text: 'Sylvans: +50% max HP; +3.5% AD every 2s' },
      { count: 6, hp: 0.8, growth: 0.05, text: 'Sylvans: +80% max HP; +5% AD every 2s' },
    ],
  },
  Celestial: {
    kind: 'faction', color: '#f3e08a',
    desc: 'All allies begin combat with a shield based on their max health, and deal bonus damage while any shield holds.',
    tiers: [
      { count: 2, shield: 0.2, dmg: 0.25, text: '20% max HP shield; shielded allies deal +25% damage' },
      { count: 4, shield: 0.35, dmg: 0.4, text: '35% max HP shield; shielded allies deal +40% damage' },
      { count: 6, shield: 0.5, dmg: 0.6, text: '50% max HP shield; shielded allies deal +60% damage' },
    ],
  },
};

export const TRAIT_ORDER = Object.keys(TRAITS);
