import { createBattle, step } from '../js/logic/combat.js';
import { UNITS } from '../js/data/units.js';
import { makeRng } from '../js/core/rng.js';
import { autoFormation } from '../js/logic/encounters.js';
const rng=makeRng(99); const casts={}, stats={flank:0,guarded:0,pressured:0,kite:0,dodged:0,taunt:0,summon:0,proj:0,draws:0}; let bad=0, battles=0, totalT=0;
for(let i=0;i<600;i++){
  const pick=()=>{const n=3+rng.int(6); return autoFormation(Array.from({length:n},()=>({defId:rng.pick(UNITS).id, star:1+rng.int(3)})));};
  const b=createBattle({player:pick(), enemy:pick(), seed:i});
  battles++;
  while(!b.over){ for(const e of step(b)){
    if(e.type==='castStart') casts[e.ability]=(casts[e.ability]||0)+1;
    if(e.type==='damage'){ if(e.flank)stats.flank++; if(e.guarded)stats.guarded++; if(e.pressured)stats.pressured++; if(!Number.isFinite(e.amount)) bad++; }
    if(e.type==='move'&&e.kind==='kite')stats.kite++; if(e.type==='dodged')stats.dodged++; if(e.type==='status'&&e.kind==='taunt')stats.taunt++; if(e.type==='summon')stats.summon++; if(e.type==='projectile')stats.proj++;
  }
  const cells=new Set(); for(const u of b.units) if(u.alive){ const k=u.r*7+u.c; if(cells.has(k)) bad++; cells.add(k); if(!Number.isFinite(u.hp)||!Number.isFinite(u.mana)) bad++; }
  }
  if(b.winner==='draw') stats.draws++; totalT+=b.time;
}
console.log('bad',bad,'battles',battles,'avg s',(totalT/battles/1000).toFixed(1)); console.log(stats); console.log(Object.keys(casts).length,'abilities seen', JSON.stringify(casts));
