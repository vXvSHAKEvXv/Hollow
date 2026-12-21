import { generateMap, availableNodes as avail, FLOORS as FL } from '../js/logic/map.js';
import { newRun, reducer, makeBattle, battleSetup, victoryMod } from '../js/logic/run.js';
import { addUnit, moveUnit, boardCap } from '../js/logic/team.js';
import { rollShop } from '../js/logic/shop.js';
import { rerollCost } from '../js/logic/economy.js';
import { createBattle, runToEnd, step } from '../js/logic/combat.js';
let ok=0, fail=0; const t=(name,c)=>{ if(c) ok++; else { fail++; console.log('FAIL',name);} };
let s=newRun(7); s=s.relicChoices?reducer(s,{type:'PICK_RELIC',id:s.relicChoices[0]}):s;
// fill bench with 9 different-ish units, then combine with full bench
s={...s, gold:100};
for (const d of ['bramble','imp','acolyte','ashwolf','shade','boar','hexweaver','reaver','bramble']) s=addUnit(s,d).state;
t('bench full', s.bench.every(Boolean));
let r=addUnit(s,'imp'); t('full bench rejects non-combine', !!r.error);
r=addUnit(s,'bramble'); t('full bench combine', !r.error && Object.values(r.state.units).some(u=>u.defId==='bramble'&&u.star===2));
// 3* cascade
let s3={...s,units:{},bench:Array(9).fill(null),board:{}};
for(let i=0;i<9;i++) s3=addUnit(s3,'imp').state;
t('3 star', Object.values(s3.units).length===1 && Object.values(s3.units)[0].star===3);
// board cap
let sb={...s3,units:{},bench:Array(9).fill(null),board:{}};
for (const d of ['bramble','imp','acolyte','ashwolf']) sb=addUnit(sb,d).state;
let placed=0; for (const [i,uid] of sb.bench.entries()) { if(!uid) continue; const m=moveUnit(sb,uid,{zone:'board',r:0,c:placed}); if(m.state){sb=m.state;placed++;} else t('cap msg', m.error.includes('field only')); }
t('cap respected', placed===boardCap(sb));
// swap board<->bench when full board
const benchUid=sb.bench.find(Boolean); const m=moveUnit(sb,benchUid,{zone:'board',r:0,c:0}); t('swap at cap', !!m.state);
// helpers for the map flow
const win={winner:'player',survivors:[],units:[]};
function toBattle(s){ // walk the map until a battle node is entered
  for (let g=0; g<30 && s.phase!=='planning'; g++){
    if (s.phase==='map'){ const o=avail(s.map,s.position); const b=o.find(n=>n.type==='battle'||n.type==='elite')||o[0]; s=reducer(s,{type:'CHOOSE_NODE',id:b.id}); }
    else if (s.phase==='event'){ s = s.event.result ? reducer(s,{type:'EVENT_DONE'}) : reducer(s,{type:'EVENT_CHOICE',choice:'leave'}); if(s.phase==='event'&&!s.event.result) s=reducer(s,{type:'EVENT_CHOICE',choice:'survivors'}); }
    else if (s.phase==='merchant') s=reducer(s,{type:'MERCHANT_LEAVE'});
    else if (s.phase==='rest') s=reducer(s,{type:'REST_CHOICE',choice:'train'});
    else if (s.phase==='treasure') s=reducer(s,{type:'TREASURE_PICK',idx:1});
  }
  return s;
}
// lock persists between battles
let L=newRun(9); L=L.relicChoices?reducer(L,{type:'PICK_RELIC',id:L.relicChoices[0]}):L; L=toBattle(L);
L=reducer(L,{type:'TOGGLE_LOCK'}); L=reducer(L,{type:'BUY',slot:0}); const shopBefore=L.shop.slice();
L=reducer(L,{type:'AUTO_PLACE'}); L=reducer(L,{type:'START_BATTLE'}); L=reducer(L,{type:'BATTLE_DONE',summary:win}); L=reducer(L,{type:'CONTINUE'});
t('back to map', L.phase==='map'); L=toBattle(L);
t('locked shop kept', JSON.stringify(L.shop)===JSON.stringify(shopBefore));
L=reducer(L,{type:'TOGGLE_LOCK'}); L=reducer(L,{type:'START_BATTLE'}); L=reducer(L,{type:'BATTLE_DONE',summary:win}); L=reducer(L,{type:'CONTINUE'}); L=toBattle(L);
t('unlocked shop refreshed', L.shop.every(Boolean));
// contract relic adds shop slot + ledger reroll cost 1
let C=newRun(11); C={...C, relicChoices:['contract','ledger','tome'], relicReason:'start'}; C=reducer(C,{type:'PICK_RELIC',id:'contract'}); C=toBattle(C);
C={...C,gold:10}; C=reducer(C,{type:'REROLL'}); t('contract 6 slots', C.shop.length===6 && C.shop.every(Boolean)); t('reroll cost 2', C.gold===8);
C={...C, relics:[...C.relics,'ledger'], shopRerolls:0}; C=reducer(C,{type:'REROLL'}); t('ledger reroll 1', C.gold===7);
// crown gold at battle start
let G=newRun(12); G={...G, relicChoices:['goldcrown','ledger','tome']}; G=reducer(G,{type:'PICK_RELIC',id:'goldcrown'}); G=toBattle(G); G=reducer(G,{type:'BUY',slot:0}); const g0=G.gold; G=reducer(G,{type:'AUTO_PLACE'}); G=reducer(G,{type:'START_BATTLE'}); t('crown +2', G.gold===g0+2);
// cannot travel to unreachable nodes
let M=newRun(21); M=M.relicChoices?reducer(M,{type:'PICK_RELIC',id:M.relicChoices[0]}):M; const far=M.map.nodes.find(n=>n.floor===3); t('unreachable blocked', reducer(M,{type:'CHOOSE_NODE',id:far.id}).phase==='map');
// map invariants over many seeds
let mapOk=true; for(let i=0;i<200;i++) for(const a of [1,2,3]){ const mp=generateMap(i,a);
  const ids=new Set(mp.nodes.map(n=>n.id)); if(!mp.nodes.some(n=>n.type==='merchant')) mapOk=false; if(mp.nodes.filter(n=>n.type==='elite').length<2) mapOk=false;
  for(const n of mp.nodes){ if(n.type!=='boss'&&!n.next.length) mapOk=false; for(const x of n.next) if(!ids.has(x)) mapOk=false; if(n.floor===0&&n.type!=='battle') mapOk=false; if(n.floor===FL-1&&n.type!=='rest') mapOk=false; if(n.floor===4&&n.type!=='treasure') mapOk=false; }
  // every node reachable from floor 0
  const seen=new Set(mp.nodes.filter(n=>n.floor===0).map(n=>n.id)); for(const n of mp.nodes) if(seen.has(n.id)) n.next.forEach(x=>seen.add(x)); if(seen.size!==mp.nodes.length) mapOk=false; }
t('map invariants (600 maps)', mapOk);
// boss win -> act reward; act 3 boss -> victory; boss loss -> defeat
let V=newRun(13); V={...V, relicChoices:null}; V=toBattle(V); V=reducer(V,{type:'BUY',slot:0}); V=reducer(V,{type:'AUTO_PLACE'});
V={...V, encounter:{...V.encounter,type:'boss'}}; V=reducer(V,{type:'START_BATTLE'});
const A1=reducer(V,{type:'BATTLE_DONE',summary:win}); t('act reward', A1.phase==='actReward' && A1.relicChoices.length===3);
let A2=reducer(A1,{type:'PICK_RELIC',id:A1.relicChoices[0]}); A2=reducer(A2,{type:'NEXT_ACT'}); t('act 2 map', A2.act===2 && A2.phase==='map' && A2.position===null);
t('act3 victory', reducer({...V,act:3},{type:'BATTLE_DONE',summary:win}).phase==='victory');
t('boss loss defeat', reducer(V,{type:'BATTLE_DONE',summary:{winner:'enemy',survivors:[{side:1,defId:'hollowking',star:1}],units:[]}}).phase==='defeat');
// cannot start with empty board
let E=newRun(14); E=E.relicChoices?reducer(E,{type:'PICK_RELIC',id:E.relicChoices[0]}):E; E=toBattle(E); E={...E,board:{}}; t('empty board blocked', reducer(E,{type:'START_BATTLE'}).phase==='planning');
// phoenix revive happens
const f=(defId,r,c,star=1)=>({defId,star,r,c});
let B=createBattle({player:[f('acolyte',3,3)], enemy:[f('gorehorn',0,3,2)], playerRelics:['phoenix'], seed:5});
let revived=false; while(!B.over){ for(const e of step(B)) if(e.type==='revive') revived=true; }
t('phoenix revive', revived);
// assassin leap with 2 assassins
B=createBattle({player:[f('shade',0,1),f('bloodfang',0,2)], enemy:[f('imp',3,3),f('bramble',0,3)], seed:3});
let leaps=0; for (const e of step(B)) if(e.type==='move'&&e.kind==='leap') leaps++; t('assassins leap', leaps===2);
// sell value
let S=newRun(15); S={...S,relicChoices:null,gold:50,phase:'planning'}; for(let i=0;i<3;i++) S=addUnit(S,'boar').state; const uid=Object.keys(S.units).find(k=>S.units[k].defId==='boar'); const g=S.gold; S=reducer(S,{type:'SELL',uid}); t('sell 2* 2-cost =5', S.gold===g+5);
// determinism across many seeds
let det=true; for (let i=0;i<20;i++){ const mk=()=>createBattle({player:[f('imp',3,1),f('boar',0,3),f('shade',0,2),f('grovestalker',3,5)], enemy:[f('reaver',0,2),f('oracle',3,3),f('plague',2,4)], seed:i*77}); if(JSON.stringify(runToEnd(mk()))!==JSON.stringify(runToEnd(mk()))) det=false; } t('deterministic', det);
// a 3-star unit stops appearing in the shop until it is gone
{ let M=newRun(21); M={...M,relicChoices:null,gold:200,phase:'planning',level:1};
  for(let i=0;i<9;i++) M=addUnit(M,'imp').state;
  const star3=Object.values(M.units).some(u=>u.defId==='imp'&&u.star===3);
  let seen=0; for(let i=0;i<300;i++){ M=rollShop(M); seen+=M.shop.filter(x=>x==='imp').length; }
  t('3* unit leaves the shop', star3 && seen===0);
  M={...M, shop:['imp','imp','boar',null,'imp']}; M=reducer(M,{type:'DISMISS_MESSAGE'}); t('3* offers cleared from a kept shop', !M.shop.includes('imp'));
  const uid=Object.keys(M.units).find(k=>M.units[k].defId==='imp'); M=reducer(M,{type:'SELL',uid});
  let back=0; for(let i=0;i<300;i++){ M=rollShop(M); back+=M.shop.filter(x=>x==='imp').length; }
  t('returns after the 3* is sold', back>0); }
// Renown: +2% to every enemy stat per battle won, only after battles
{ let R=newRun(31); R=R.relicChoices?reducer(R,{type:'PICK_RELIC',id:R.relicChoices[0]}):R; R=toBattle(R);
  t('no renown before any win', victoryMod(R)===0 && battleSetup(R).enemy.every(u=>u.allMult===1));
  const R1={...R, stats:{...R.stats, wins:1}}, R3={...R, stats:{...R.stats, wins:3}};
  t('renown 2% after 1 win, 6% after 3', Math.abs(battleSetup(R1).enemy[0].allMult-1.02)<1e-9 && Math.abs(battleSetup(R3).enemy[0].allMult-1.06)<1e-9);
  const u0=battleSetup(R).enemy[0], mk=(m)=>createBattle({player:[{defId:'imp',star:1,r:5,c:3}], enemy:[{...u0,allMult:m}], seed:1}).units.find(u=>u.side===1);
  const a=mk(1), b=mk(1.1); const near=(x,y)=>Math.abs(x/y-1.1)<0.02;
  t('renown scales hp, ad, as, armor, mr', near(b.maxHp,a.maxHp)&&near(b.ad,a.ad)&&near(b.baseAs,a.baseAs)&&(a.armor===0||near(b.armor,a.armor))&&(a.mr===0||near(b.mr,a.mr)));
  const W=reducer(reducer(R,{type:'START_BATTLE'}),{type:'BATTLE_DONE',summary:{winner:'player',survivors:[],units:[]}});
  const L=reducer(reducer(R,{type:'START_BATTLE'}),{type:'BATTLE_DONE',summary:{winner:'enemy',survivors:[],units:[]}});
  t('a win raises renown, a loss does not', victoryMod(W)===0.02 && victoryMod(L)===0); }
// Reroll price climbs by 1 per reroll and resets at the next shop
{ let Q=newRun(41); Q=Q.relicChoices?reducer(Q,{type:'PICK_RELIC',id:Q.relicChoices[0]}):Q; Q=toBattle(Q); Q={...Q,gold:100,relics:[],freeRerolls:0};
  const costs=[]; for(let i=0;i<4;i++){ const g=Q.gold; Q=reducer(Q,{type:'REROLL'}); costs.push(g-Q.gold); }
  t('reroll costs 2,3,4,5', costs.join()==='2,3,4,5');
  let F={...Q,shopRerolls:0,freeRerolls:2}; const fc=[]; for(let i=0;i<3;i++){ const g=F.gold; F=reducer(F,{type:'REROLL'}); fc.push(g-F.gold); }
  t('free rerolls do not raise the price', fc.join()==='0,0,2');
  let P=newRun(42); P=P.relicChoices?reducer(P,{type:'PICK_RELIC',id:P.relicChoices[0]}):P; P={...P,shopRerolls:6,relics:[]}; P=toBattle(P);
  t('price resets at the next shop', P.phase==='planning' && rerollCost(P)===2); }
console.log('passed',ok,'failed',fail);
