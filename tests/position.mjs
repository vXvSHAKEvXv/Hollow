import { createBattle, runToEnd } from '../js/logic/combat.js';
import { generateEncounter } from '../js/logic/encounters.js';
const f=(defId,r,c,star=2)=>({defId,star,r,c});
const good=[f('boar',0,2),f('paladin',0,3),f('reaver',0,4),f('grovestalker',2,3),f('imp',3,2),f('flamecaller',3,4)]; // tanks front, ranged back beside guardians
const bad=[f('boar',3,2),f('paladin',3,3),f('reaver',3,4),f('grovestalker',0,3),f('imp',0,2),f('flamecaller',0,4)]; // ranged in front
const spread=[f('boar',0,0),f('paladin',0,6),f('reaver',1,3),f('grovestalker',3,0),f('imp',3,6),f('flamecaller',2,3)];
for (const [name,form] of [['good',good],['inverted',bad],['scattered',spread]]){
  let w=0,n=0; for(let r=+process.argv[2];r<=+process.argv[3];r++) for(let s=0;s<15;s++){ const e=generateEncounter(500+s,r); const b=runToEnd(createBattle({player:form,enemy:e.units,seed:s*13+r})); n++; if(b.winner==='player') w++; }
  console.log(name, Math.round(100*w/n)+'% wins');
}
