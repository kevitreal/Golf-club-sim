// A simple manager that plays the business without a screen, to check pacing. node tests/bot.mjs [days] [seed]
import { Sim, fresh } from '../js/sim/sim.js'; import { GOALS } from '../js/sim/story.js';
import { UP, UPM, costOf, needs, GOODS, STAFF, COACHES, MEDIA, COMPS, PRESTIGE, TIERS, allBays } from '../js/sim/data.js';
const days = +(process.argv[2] || 60); let seed = +(process.argv[3] || 7); Math.random = () => { seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 4294967296; };
const S = fresh('Test'); const ev = {}; let secs = 0; const s = new Sim(S, (k, d) => { ev[k] = (ev[k] || 0) + 1; if (k === 'built') log(`built ${UPM[d.id].lv[d.l - 1].n}`); if (k === 'goal') log(`   goal: ${d.g.t}`); if (k === 'tier') log(`   *** ${d.n}`); if (k === 'trophy') log(`   trophy ${d.name}`); });
const V = process.env.V; const log = t => { if (V) console.log(`d${S.day} ${(secs / 3600).toFixed(2)}h $${Math.round(S.cash)} | ${t}`); };
const margin = +(process.env.M || 1.03);
function manage() {
  for (const g of GOODS) if (g.need(S.up, S)) S.price[g.id] = Math.max(g.step, Math.round(g.fair(S.up, S) * margin / g.step) * g.step); S.flags.priced = 1;
  const u = S.up, gross = S.last ? S.last.in : 0, set = (id, n) => { while (S.staff[id] < n && s.hire(id, 1)); while (S.staff[id] > n && s.hire(id, -1)); };
  if (S.day > 2) set('desk', gross > 25000 ? 3 : gross > 6000 ? 2 : gross > 900 ? 1 : 0); set('hand', gross > 9000 ? 2 : 1); set('grounds', Math.min(8, Math.round((u.field ? .5 : 0) + (u.putt ? .5 : 0) + (u.chip ? .3 : 0) + s.holes / 3))); if (u.snack) set('cook', Math.min(4, Math.ceil((u.snack ? 1 : 0) + (u.grill ? 1.5 : 0) + (u.grill > 2 ? .5 : 0) - .4))); if (u.permit || u.grill) set('server', Math.min(5, Math.ceil((u.permit ? .5 : 0) + (u.grill ? 1.5 : 0) + (u.bar ? 1 : 0) + (u.grill > 1 ? 1 : 0) - .4))); if (u.shop) set('clerk', 1); if (u.holes) set('marshal', 1); if (u.club && gross > 5000) set('manager', 1);
  for (const c of COACHES) if (!S.coaches.includes(c.id) && s.standing >= (c.p || 0) && gross > c.wage * 6 && S.coaches.length < (u.lesson ? 4 : 2)) s.coach(c.id);
  for (const m of MEDIA) { const l = gross > m.cost[3] * 14 ? 3 : gross > m.cost[2] * 14 ? 2 : gross > m.cost[1] * 14 ? 1 : 0; if (s.standing >= (m.p || 0) && (S.media[m.id] || 0) !== l) s.media(m.id, l); }
  for (const m of S.mail.slice()) { if (m.kind === 'event') s.quote(m.id, Math.round(m.fair * 1.1)); else s.choose(m.id, 0); }
  for (const c of COMPS) if (s.compOpen(c) && !S.cool['c_' + c.id] && S.cash > (c.cost || 0) * 2) s.host(c.id, c.entry, S.day + 2);
  if (S.up.lights && S.promo === null && S.cash > 5000 && S.day % 9 === 0) s.promote('video');
  // buy: order by a rough appetite, keep a cushion
  const keep = Math.max(3000, s.income().o * 2), wish = { bays: 1.5, mats: 1.3, targets: 1.4, balls: 1.2, picker: .8, kiosk: 1, comfort: 1.1, roof: 1.5, field: 1.2, lights: 1.6, tracer: 1.4, floor: 1.2, lesson: .9, putt: 1, chip: .9, club: 2, vend: 1.2, snack: 1.4, permit: 1.4, grill: 1.2, bar: 1.1, shop: 1.1, rental: .8, park: s.today.lost > 6 ? 2 : .7, garden: 1, gate: 1, locker: .8, land: 2.5, holes: 4, carts: 1.5, turf: 1.2, beauty: .9, half: .9, night: .8 };
  for (let k = 0; k < 6; k++) { let best = null; for (const x of UP) { const c = costOf(x.id, u); if (!c || needs(x.id, u).length || S.build.some(b => b.id === x.id)) continue; const v = (GOALS[S.goal]?.f === x.id ? 4 : 1) * (wish[x.id] * (x.id === 'bays' || x.id === 'floor' ? .6 + Math.min(3, (S.last?.lost || 0) / 30) : 1) * (3 + x.lv[u[x.id] || 0].p)) / Math.pow(c, .55); if (!best || v > best[0]) best = [v, x.id, c]; } if (!best || S.cash - best[2] < keep) break; s.buy(best[1]); }
}
let lastP = 0; const speed = d => d < 6 ? 1.3 : 2.2, W = (a, n) => String(a).padStart(n);
for (let d = 0; d < days; d++) {
  manage(); const b0 = S.day; let n = 0, busy = 0, q = 0, mg = 0; while (S.day === b0) { s.update(.2); secs += .2 / speed(S.day); if (!(++n % 20)) { busy += s.openB.filter(i => s.bay[i]).length / s.openB.length; q = Math.max(q, s.queue.length); mg = Math.max(mg, s.G.length); } if (n > 4000) throw Error('stuck'); if (S.t > 30 && S.t < 30.2) manage(); }
  const L = S.last; if (d < 14 || d % (days > 120 ? 10 : 4) === 0 || d === days - 1) console.log(`d${W(L.day, 3)} ${(secs / 3600).toFixed(1)}h ${L.wx.padEnd(5)} g${W(L.guests, 3)} lost${W(L.lost, 2)} price${W(L.price, 2)} nb${L.noBalls} busy ${(busy / n * 20).toFixed(2)} q${W(q, 2)} ag${W(mg, 3)} in ${W(L.in, 6)} out ${W(L.out, 6)} net ${W(L.net, 6)} cash ${W(Math.round(S.cash), 7)} ★${S.rating.toFixed(2)} P${s.standing.toFixed(0)} R${S.rival.p.toFixed(0)} mem ${S.mem.map(x => Math.floor(x))} bays${s.openB.length} h${s.holes}`);
}
console.log(ev, 'goal', S.goal, GOALS[S.goal]?.t, Object.keys(S.trophy).length + ' trophies', 'friends', s.friends(), 'spent up', JSON.stringify(S.up)); console.log(S.feed.slice(0, 5).map(f => f.who + ': ' + f.txt).join('\n')); if (process.env.B) console.log(S.last.book);
