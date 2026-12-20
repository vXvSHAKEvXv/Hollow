// Playable characters. Each brings a signature champion (never sold in shops,
// grows to 2★ in Act II and 3★ in Act III), a passive and a starting relic.
// Passives are stored as hidden 'passive' relics so every system reads them
// through the same relic effects.

export const CHARACTERS = [
  {
    id: 'aldric', name: 'Aldric', title: 'Warden of the Last Wall', color: '#f3e08a',
    style: 'Frontline & formation', difficulty: 1,
    pitch: 'Build an unbreakable front line and win long fights. Guardians and careful positioning shine.',
    signature: 'sig_aldric', passive: 'pas_aldric', relic: 'chr_aldric',
    startGold: 10, maxHp: 110,
  },
  {
    id: 'vexa', name: 'Vexa', title: 'The Ember Witch', color: '#ff7a2f',
    style: 'Spells & burn', difficulty: 2,
    pitch: 'Abilities come fast and set enemies ablaze. Stack Arcanists and mana and let the fire do the work.',
    signature: 'sig_vexa', passive: 'pas_vexa', relic: 'chr_vexa',
    startGold: 10, maxHp: 100,
  },
  {
    id: 'grimble', name: 'Grimble', title: 'Coin-Counter of the Crossroads', color: '#ffd76a',
    style: 'Economy & greed', difficulty: 3,
    pitch: 'Fragile, but rich. Bank gold, bargain at merchants and buy your way into a late-game army.',
    signature: 'sig_grimble', passive: 'pas_grimble', relic: 'chr_grimble',
    startGold: 18, maxHp: 80,
  },
  {
    id: 'morrow', name: 'Morrow', title: 'The Gravecaller', color: '#9dff7a',
    style: 'Summons & attrition', difficulty: 2,
    pitch: 'The dead outnumber the living. Every battle fills the board with skeletons that fight for you.',
    signature: 'sig_morrow', passive: 'pas_morrow', relic: 'chr_morrow',
    startGold: 10, maxHp: 100,
  },
  {
    id: 'kaela', name: 'Kaela', title: 'Swiftwind Duelist', color: '#7bd36a',
    style: 'Assassins & burst', difficulty: 3,
    pitch: 'Strike first, strike hard. Assassins open every fight with a crit and dive the enemy backline.',
    signature: 'sig_kaela', passive: 'pas_kaela', relic: 'chr_kaela',
    startGold: 12, maxHp: 90,
  },
  {
    id: 'osric', name: 'Brother Osric', title: 'Pilgrim of the Dawn Road', color: '#fff4c2',
    style: 'Healing & exploration', difficulty: 1,
    pitch: 'Mend everything. Your warband heals as it travels, so take the long road through events and elites.',
    signature: 'sig_osric', passive: 'pas_osric', relic: 'chr_osric',
    startGold: 10, maxHp: 100,
  },
];

export const CHARACTER_BY_ID = Object.fromEntries(CHARACTERS.map((c) => [c.id, c]));
