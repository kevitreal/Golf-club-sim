// The books: one compact record a day. Every number in a record adds up, so a week or a year is just its days summed.
import { GOODS, EVENTS, COMPS, SPECIALS, MEMBERS, UP, STAFF } from './data.js';
export const HRS = 17, AGES = ['Under 18', '18 to 29', '30 to 49', '50 to 64', '65 and over'];
// who works for which part of the club, and what each part sells
export const DEPTS = [['range', 'The range'], ['lesson', 'Lessons'], ['course', 'The course'], ['food', 'Food'], ['bar', 'Bar'], ['shop', 'Pro shop'], ['member', 'Memberships'], ['event', 'Events'], ['service', 'Guest services'], ['games', 'Games and mini golf'], ['spa', 'Spa and lounge'], ['stay', 'Cottages'], ['house', 'Running the club']];
export const LINES = [['sball', 'Balls and tees', 6.5], ['sglove', 'Gloves and caps', 14], ['swear', 'Polos and shoes', 34], ['sclub', 'Clubs and putters', 118], ['slim', 'Limited editions', 165], ['sfit', 'Custom-fitted sets', 270]]; // average cost price
const G = { suite: 'range', small: 'range', medium: 'range', large: 'range', tracer: 'range', rental: 'range', putt: 'range', chip: 'range', lesson: 'lesson', vend: 'food', snack: 'food', meal: 'food', oncourse: 'food', beer: 'bar', cocktail: 'bar', green: 'course', push: 'course', cart: 'course', caddie: 'course', valet: 'service', repair: 'service', games: 'games', mini: 'games', junior: 'lesson', coffee: 'food', spa: 'spa', whisky: 'spa', lockers: 'spa', stay: 'stay', m0: 'member', m1: 'member', m2: 'member', m3: 'member' };
export const ITEMS = {}; for (const g of GOODS) if (G[g.id]) ITEMS[g.id] = [G[g.id], g.group === 'Memberships' ? g.name + 's' : g.id === 'green' ? 'Green fees' : ({ stay: 'Cottage rooms', lockers: 'Private lockers', spa: 'Spa treatments', junior: 'Junior clinics' })[g.id] || g.name];
for (const [k, n] of LINES) ITEMS[k] = ['shop', n]; for (const e of EVENTS) ITEMS['e_' + e.id] = ['event', e.name]; for (const c of COMPS) ITEMS['c_' + c.id] = ['event', c.name]; for (const c of SPECIALS) ITEMS['s_' + c.id] = ['event', c.name]; ITEMS.evfood = ['event', 'Food and shop at tournaments']; ITEMS.other = ['house', 'Gifts and prizes'];
const UPD = { skybar: 'bar', lesson: 'lesson', vend: 'food', snack: 'food', grill: 'food', half: 'food', roam: 'food', permit: 'bar', bar: 'bar', shop: 'shop', stock: 'shop', club: 'house', park: 'house', valet: 'service', garden: 'house', gate: 'house', locker: 'member', games: 'games', mini: 'games', junior: 'lesson', punch: 'range', coffee: 'food', fire: 'food', repair: 'service', spa: 'spa', lounge: 'spa', stay: 'stay' };
export const zero = () => new Array(HRS).fill(0);
export const blank = d => ({ d, e: d, k: 1, i: 0, o: 0, n: 0, b: {}, t: {}, x: {}, g: 0, s: [0, 0, 0, 0, 0], p: [0, 0, 0, 0, 0], f: [0, 0, 0, 0, 0], fn: [0, 0, 0, 0, 0], a: [0, 0, 0, 0, 0], nw: 0, mb: 0, v: {}, hg: zero(), ho: zero(), hc: zero(), co: 0, cc: 0, to: 0, tc: 0, lo: 0, lc: 0, l: [0, 0, 0], ev: [0, 0, 0, 0, 0], r: 0, me: 0 });
const r1 = v => Math.round(v * 10) / 10;
// what each part of the club costs before it sells a thing: people and upkeep
export function running(S, upk) {
  const x = {}, u = S.up, add = (k, v) => { if (v) x[k] = Math.round((x[k] || 0) + v); }, st = S.staff, W = Object.fromEntries(STAFF.map(s => [s.id, s.wage * (st[s.id] || 0)])), c = (u.holes || 0) / ((u.holes || 0) + ((u.field || 0) ? .5 : 0) + (u.putt ? .5 : 0) + (u.chip ? .3 : 0) || 1);
  add('range', W.desk + W.hand + W.grounds * (1 - c)); add('course', W.marshal + W.caddie + W.grounds * c); add('food', W.cook + W.server * (u.grill ? .5 : 0)); add('bar', W.server * (u.grill ? .5 : 1)); add('shop', W.clerk); add('house', W.manager);
  for (const y of UP) { const l = u[y.id] || 0; if (l) add(UPD[y.id] || (y.tab === 'course' ? 'course' : y.tab === 'range' ? 'range' : 'house'), upk(y.id, l, u)); } return x;
}
// close the books for the day (or look at them half way through)
export function record(S, now, inc, T) {
  const r = { ...now, d: S.day, e: S.day, k: 1, i: Math.round(inc.i), o: Math.round(inc.o), n: Math.round(inc.net), b: {}, t: {}, r: +S.rating.toFixed(2), me: Math.round(S.mem.reduce((a, b) => a + b, 0)), l: [Math.round(T.price * 3), Math.round((T.lost + (T.tee || 0)) * 3), Math.round(T.noBalls * 3)] }; for (const k in S.book) if (Math.round(S.book[k])) r.b[k] = Math.round(S.book[k]); for (const k in now.t) r.t[k] = [Math.round(now.t[k][0]), Math.round(now.t[k][1]), Math.round(now.t[k][2])];
  for (const k of ['p', 'f', 'ho', 'hc', 'a']) r[k] = now[k].map(r1); r.hg = now.hg.map(Math.round); for (const k of ['co', 'cc', 'to', 'tc', 'lo', 'lc']) r[k] = r1(now[k]); return r;
}
export function sum(L) { // days -> one record
  const o = blank(L[0]?.d || 0); o.k = 0; for (const r of L) { o.d = Math.min(o.d, r.d); o.e = Math.max(o.e, r.e ?? r.d); o.k += r.k; for (const k in r) { const v = r[k]; if (k === 'd' || k === 'e' || k === 'k') continue; if (typeof v === 'number') o[k] = (o[k] || 0) + v; else if (Array.isArray(v)) { const q = o[k] || (o[k] = []); for (let i = 0; i < v.length; i++) q[i] = (q[i] || 0) + v[i]; } else if (v) { const q = o[k] || (o[k] = {}); for (const j in v) if (Array.isArray(v[j])) { const w = q[j] || (q[j] = [0, 0, 0]); v[j].forEach((z, i) => w[i] += z); } else q[j] = (q[j] || 0) + v[j]; } } } return o;
}
// two years day by day, then older weeks folded together
export function keep(L) { while (L.filter(r => r.k === 1).length > 224) { const i = L.findIndex(r => r.k === 1), w = L.slice(i, i + 7), m = sum(w); for (const k of ['ho', 'hc', 'a', 'p', 'f']) m[k] = m[k].map(r1); L.splice(i, w.length, m); } if (L.length > 420) L.splice(0, L.length - 420); return L; }
export const fromHist = h => ({ ...blank(h.day), i: h.in, n: h.net, o: h.in - h.net, r: h.r, old: 1 }); // a day from before the books were kept
export const inDept = (r, k) => { let rev = 0, cost = r.x[k] || 0; for (const t in r.t) if ((ITEMS[t] || ITEMS.other)[0] === k) { rev += r.t[t][1]; cost += r.t[t][2]; } return { rev, cost, net: rev - cost }; };
