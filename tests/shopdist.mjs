import { newRun } from '../js/logic/run.js';
import { rollShop, SHOP_ODDS } from '../js/logic/shop.js';
import { UNITS, UNIT_BY_ID } from '../js/data/units.js';
for (const level of [3, 5, 7, 9]) {
  let s = { ...newRun(5), level }; const per = {}, cost = [0,0,0,0,0]; let n = 0;
  for (let i = 0; i < 4000; i++) { s = rollShop(s); for (const d of s.shop) { per[d] = (per[d] || 0) + 1; cost[UNIT_BY_ID[d].cost - 1]++; n++; } }
  const spread = [1,2,3,4,5].map((c) => { const xs = UNITS.filter((u) => u.cost === c).map((u) => per[u.id] || 0); if (!xs.some(Boolean)) return '-'; const mean = xs.reduce((a,b)=>a+b,0)/xs.length; return `${Math.round(100*Math.min(...xs)/mean)}-${Math.round(100*Math.max(...xs)/mean)}%`; });
  console.log(`L${level} odds ${SHOP_ODDS[level].join('/')} | seen ${cost.map((x) => Math.round(100*x/n)).join('/')} | per-unit spread vs tier mean ${spread.join(' ')}`);
}
