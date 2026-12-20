import { createBattle, runToEnd } from '../js/logic/combat.js';
import { generateEncounter, autoFormation } from '../js/logic/encounters.js';
const N = +process.argv[2] || 40;
const comp = (ids, star = 2) => autoFormation(ids.map((d) => ({ defId: d, star: ['huntress','ursoth','archlich','gorehorn','aurelia','dreadknight','treant','warlock','starcaller','roc','seraph','priestess'].includes(d) ? 1 : star })));
const BUILDS = {
  neutral:   comp(['bramble', 'reaver', 'paladin', 'imp', 'grovestalker', 'acolyte', 'shade', 'centaur']),
  berserk:   comp(['reaver', 'zealot', 'ghoul', 'ashwolf', 'badger', 'gorehorn', 'imp', 'hexweaver']),
  beast:     comp(['ashwolf', 'badger', 'boar', 'bloodfang', 'centaur', 'roc', 'fenwitch', 'thornspeaker']),
  celestial: comp(['acolyte', 'dawnarcher', 'lantern', 'oracle', 'paladin', 'seraph', 'ghoul', 'hexweaver']),
  wide:      comp(['bramble', 'imp', 'ashwolf', 'acolyte', 'shade', 'bonearcher', 'zealot', 'oracle']),
  vertical:  comp(['bramble', 'golem', 'boar', 'paladin', 'reaver', 'imp', 'grovestalker', 'acolyte']),
  misfits:   comp(['bramble', 'imp', 'ashwolf', 'acolyte', 'shade', 'dawnarcher', 'oracle', 'reaver']),
  caster:    comp(['warlock', 'starcaller', 'thornspeaker', 'hexweaver', 'oracle', 'imp', 'paladin', 'boar']),
  summoner:  comp(['archlich', 'plague', 'ghoul', 'banshee', 'dreadknight', 'boar', 'fenwitch', 'acolyte']),
  tanky:     comp(['treant', 'dreadknight', 'paladin', 'lantern', 'boar', 'fenwitch', 'acolyte', 'aurelia']),
  neutral4:  comp(['bramble', 'reaver', 'paladin', 'imp']),
  glass:     comp(['bloodfang', 'cinderknife', 'lynx', 'seraph', 'shade', 'flamecaller', 'centaur', 'grovestalker']),
};
const opp = []; for (let s = 0; s < N; s++) opp.push(generateEncounter(800 + s, `p${s}`, 11 + (s % 2), s % 4 === 0 ? 'elite' : 'battle'));
const rate = (build, relics) => { let w = 0; opp.forEach((e, i) => { const b = runToEnd(createBattle({ player: build, enemy: e.units, playerRelics: relics, enemyRelics: e.relics, seed: i * 13 + 1 })); if (b.winner === 'player') w++; }); return Math.round(100 * w / opp.length); };
const base = Object.fromEntries(Object.entries(BUILDS).map(([k, v]) => [k, rate(v, [])]));
console.log('baselines', JSON.stringify(base));
const ONLY = process.argv[3] ? process.argv[3].split(',') : null;
const TESTS0 = [
  ['motley', 'wide'], ['prismmany', 'wide'], ['bloodline', 'vertical'], ['bloodcodex', 'berserk'], ['feraltotem', 'beast'], ['gravelantern', 'celestial'], ['lonewolf', 'misfits'],
  ['echostone', 'caster'], ['siphon', 'caster'], ['spellblade', 'caster'], ['phylactery', 'caster'], ['grimoire', 'caster'],
  ['bell', 'neutral'], ['circle', 'neutral'], ['broodegg', 'summoner'], ['worldseed', 'neutral'], ['souljar', 'neutral'],
  ['bloodoath', 'glass'], ['bloodoath', 'tanky'], ['doomclock', 'glass'], ['doomclock', 'tanky'], ['laststand', 'berserk'], ['martyr', 'neutral'], ['solitary', 'neutral4'],
  ['warbanner', 'neutral'], ['chalice', 'neutral'], ['echostone', 'neutral'], ['grimoire', 'neutral'], ['broodegg', 'neutral'],
];
const TESTS = ONLY ? TESTS0.filter(([r]) => ONLY.includes(r)) : TESTS0;
const rows = TESTS.map(([r, b]) => { const v = rate(BUILDS[b], [r]); return `${r} on ${b}: ${base[b]}% -> ${v}% (${v - base[b] >= 0 ? '+' : ''}${v - base[b]})`; });
console.log(rows.join('\n'));
