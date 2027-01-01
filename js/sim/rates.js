// Busy-hour prices, season passes and the club's own brand: three ways to earn more from the same crowd.
import { GM, fits } from './data.js';
const R = Math.random, rnd = (a, b) => a + R() * (b - a), clamp = (v, a, b) => v < a ? a : v > b ? b : v, $ = v => '$' + Math.round(v).toLocaleString('en-US'), lv = (u, k) => u[k] || 0;

// ---------- busy hours. Three parts to each day, Monday first: morning, afternoon, evening
export const PARTS = [['Morning', 'to noon'], ['Afternoon', 'noon to 4'], ['Evening', 'from 4']], RMIN = -50, RMAX = 60;
export const RUSH = { range: ['small', 'medium', 'large', 'tracer', 'games', 'mini', 'suite'], golf: ['green', 'greenwe', 'push', 'cart'] };
// what guests quietly expect, in per cent: this much more at busy times feels natural
export const NAT = { range: [-22, -10, 4, -20, -8, 6, -18, -6, 8, -15, -4, 10, -8, 4, 22, 18, 20, 18, 16, 18, 6], golf: [-8, -14, -30, -6, -12, -30, -4, -10, -28, -2, -8, -28, 6, -2, -22, 14, 4, -18, 12, 2, -22] };
const SET = {}; for (const k in RUSH) for (const g of RUSH[k]) SET[g] = k;

// ---------- season passes: paid up front, and you promise a number of events
export const PASSES = [
  { id: 'league', n: 'League pass', d: 'A place in every range contest and league night, all season.', what: 'range contests', w: [['lights', 1], ['targets', 2]], due: [3, 5, 8], step: 5, fair: u => 55 + 9 * lv(u, 'targets') + 14 * lv(u, 'tracer') + 9 * lv(u, 'games') + 6 * lv(u, 'permit') + 7 * lv(u, 'mini'), size: (p, m) => 24 + p * 2.6 + m * .1, in: c => c.where !== 'course' && !c.fit },
  { id: 'golf', n: 'Tournament pass', d: 'A place in every tournament you host on the course.', what: 'course tournaments', w: [['holes', 3]], due: [2, 4, 6], step: 10, fair: u => 60 + GM.green.fair(u) * 1.15, size: (p, m) => 14 + p * 1.7 + m * .12, in: c => c.where === 'course' },
  { id: 'champ', n: 'Championship pass', d: 'A seat at every championship, every day.', what: 'championships', w: [['stand', 1]], due: [1, 2, 4], step: 10, fair: (u, S) => 60 + 2.1 * ({ valley: 10, county: 30, state: 48, classic: 114, invite: 165, oceans: 225, national: 380, laurel: 480, crown: 600 }[['crown', 'laurel', 'national', 'oceans', 'invite', 'classic', 'state', 'county', 'valley'].find(k => S.tour?.d[k])] || 24), size: (p, m, u) => p * 7 + 60 * lv(u, 'stand') ** 1.7 }];

// ---------- the club's own brand
export const FIELDS = ['#12392b', '#1d3a5c', '#7a2b26', '#22262b', '#5a2344', '#2c5d7c', '#4f6b2f', '#8a5226', '#f7f0de', '#d9c9a0'], TRIMS = ['#c9a55c', '#f7f0de', '#b9bec2', '#b8764a', '#e0b23e', '#17281f'], SHAPES = ['round', 'shield', 'split', 'diamond', 'oval', 'pennant'], EMBLEMS = ['clubs', 'oak', 'heron', 'rose', 'fox', 'anchor', 'crown', 'letter'];
// unit cost, what people think it is worth, how much they want it, setting up the line, and the shop it needs
export const MERCH = [
  { id: 'ball', n: 'Golf balls', u: 'a dozen', c: 15, f: 44, a: 1, s: 3500, w: 1 }, { id: 'cap', n: 'Caps', u: 'each', c: 7, f: 34, a: 1.25, s: 4200, w: 1 }, { id: 'towel', n: 'Towels', u: 'each', c: 5, f: 24, a: .7, s: 2800, w: 1 }, { id: 'polo', n: 'Polos', u: 'each', c: 21, f: 82, a: .95, s: 9500, w: 2 }, { id: 'brolly', n: 'Umbrellas', u: 'each', c: 17, f: 62, a: .35, s: 7000, w: 2 }, { id: 'zip', n: 'Quarter-zips', u: 'each', c: 34, f: 128, a: .5, s: 18000, w: 2 }, { id: 'bag', n: 'Golf bags', u: 'each', c: 118, f: 345, a: .16, s: 46000, w: 3 }, { id: 'blazer', n: 'Club blazers', u: 'each', c: 165, f: 590, a: .09, s: 90000, w: 3 }];
export const QUAL = [['Plain', 1, 1, 0], ['Fine', 1.3, 1.28, 1.6], ['Finest', 1.75, 1.62, 4]]; // name, cost, worth, price of moving up (times the set-up)
export const MM = Object.fromEntries(MERCH.map(m => [m.id, m]));

export function rates(sim) {
  const S = sim.S, u = () => S.up, note = (icon, title, txt, link) => sim.on('note', { icon, title, txt, link });
  S.rush ||= { on: 0, auto: 0, range: NAT.range.map(() => 0), golf: NAT.golf.map(() => 0) }; S.pass ||= { L: {}, h: [] }; S.brand ||= null;
  Object.assign(sim, {
    // ---------- busy hours
    cell(h = this.hour(), d = this.wd()) { return d * 3 + (h < 12 ? 0 : h < 16 ? 1 : 2); },
    rushOpen() { return !!(u().kiosk || u().club); },
    adj(set, c = this.cell()) { return S.rush.on && set ? (S.rush[set][c] || 0) / 100 : 0; },
    nowp(id) { const a = this.adj(SET[id]), v = S.price[id]; return a ? Math.max(.5, Math.round(v * (1 + a) * (v < 30 ? 2 : 1)) / (v < 30 ? 2 : 1)) : v; },
    felt(set) { const a = this.adj(set); if (!a) return 1; if (a < 0) return 1 + a; const n = Math.max(0, NAT[set][this.cell()] / 100); return (1 + a) / (1 + .85 * Math.min(a, n)); }, // how dear it feels
    rnow(id) { return this.ratio(id) * this.felt(SET[id]); },
    deal(k) { const s = k === 'golf' ? 'golf' : k === 'range' || k === 'mini' || k === 'suite' ? 'range' : 0, a = s ? this.adj(s) : 0; return a < 0 ? 1 - 1.25 * a : 1; }, // a quiet-hour deal brings people who would not have come
    extra(id, v) { const a = this.adj(SET[id]); if (a) { const n = S.now.ru || (S.now.ru = [0, 0]); n[a > 0 ? 0 : 1] += v - v / (1 + a); } }, // what the busy hours added, and what the deals gave away
    fullness(days = 21) { // how full the bays, or the course, usually are in each part of the week
      const o = { range: [], golf: [] }, A = Array.from({ length: 21 }, () => [0, 0]), G = Array.from({ length: 7 }, () => [0, 0]); for (const r of (S.log || []).slice(-days)) if (r.k === 1 && !r.old && r.hc) { const d = (r.d - 1) % 7; r.hc.forEach((c, i) => { const q = A[d * 3 + (i < 6 ? 0 : i < 10 ? 1 : 2)]; q[0] += r.ho[i]; q[1] += c; }); G[d][0] += r.co || 0; G[d][1] += r.cc || 0; } o.range = A.map(q => q[1] ? q[0] / q[1] : null); o.golf = A.map((_, i) => { const g = G[i / 3 | 0]; return g[1] ? clamp(g[0] / g[1] * [1.35, 1, .45][i % 3], 0, 1) : null; }); return o;
    },
    suggestRush() { const F = this.fullness(), o = {}; for (const k of ['range', 'golf']) o[k] = NAT[k].map((n, i) => { const f = F[k][i]; return clamp(Math.round(n + (f === null ? 0 : f > .92 ? 7 : f > .8 ? 3 : f < .4 ? -7 : f < .6 ? -3 : 0)), RMIN, RMAX); }); return o; },
    rushMorning() { if (!S.rush.on || !S.rush.auto || !this.mgr) return; const o = this.suggestRush(); for (const k in o) S.rush[k] = S.rush[k].map((v, i) => v + clamp(o[k][i] - v, -4, 4)); },
    setRush(o) { Object.assign(S.rush, o); if (o.auto || o.on && !S.rush.seen) { S.rush.seen = 1; for (const k of ['range', 'golf']) if (o.auto || S.rush[k].every(v => !v)) S.rush[k] = NAT[k].slice(); } this.on('change'); },
    // ---------- passes
    passOpen(x) { return this.has(x.w); }, passFair(x, k = S.pass.L[x.id]?.k ?? 1) { return x.fair(u(), S) * [.68, 1, 1.38][k]; }, pass(x) { return S.pass.L[x.id] ||= { on: 0, p: Math.round(this.passFair(x, 1) / x.step) * x.step, n: 0, paid: 0, h: 0, r: 1, k: 1 }; },
    passDue(x) { return x.due[S.pass.L[x.id]?.k ?? 1]; }, setDue(x, k) { const P = this.pass(x); if (P.n) return; const r = P.p / this.passFair(x); P.k = k; P.p = Math.round(this.passFair(x) * r / x.step) * x.step; this.on('change'); },
    passSize(x) { const P = this.pass(x), m = S.mem.reduce((a, b) => a + b, 0), r = P.p / this.passFair(x); return Math.round(x.size(this.standing, m, u()) * P.r * (.75 + S.rating / 16) * this.want(r, 1.05) / this.want(1, 1.05)); },
    // the manager prices passes too, at the same level as everything else, until you set one yourself
    passMgr() { return !!(this.mgr && (S.mgr.pass ?? (S.mgr.price ? 1 : 0))); },
    passAll(l) { if (!this.passMgr()) return; l = (l || S.mgr.price || this.level()) / 100; for (const x of PASSES) if (fits(x.w) && this.passOpen(x)) { const P = this.pass(x), f = this.passFair(x), k = f >= 800 ? 20 : f >= 200 ? 10 : x.step; P.p = Math.max(x.step, Math.round(f * l / k) * k); } },
    passDay() { return (S.day - 1) % 28; },
    passes() { // each evening
      this.passAll();
      const t = this.passDay(); for (const x of PASSES) { const P = S.pass.L[x.id]; if (!P) continue; const due = this.passDue(x);
        if (P.on && t < 21) { const M = this.passSize(x), k = t < 3 ? .2 : t < 9 ? .1 : .05, n = Math.max(0, Math.round((M - P.n) * k * rnd(.7, 1.3))), v = Math.round(n * P.p * (1 - t / 34)); if (n) { P.n += n; P.paid += v; this.earn('passes', v); this.tally('ps_' + x.id, n, v); } }
        if (t === 20 && P.n && P.h < due - 1) note('events', 'Pass holders are waiting', `${due - P.h} more ${x.what} before the season ends, or some of the money goes back.`, 'passes');
        if (t === 27 && P.n) { const ok = P.h >= due, back = ok ? 0 : Math.round(P.paid * (1 - P.h / due) * .85); P.r = clamp(P.r + (ok ? .1 : -.3), .4, 1.4); if (back) { this.spend('purse', back); this.tally('ps_' + x.id, 0, 0, back); this.rate(-.08); note('no', `${x.n}: money back`, `You promised ${due} ${x.what} and held ${P.h}. ${$(back)} went back to ${P.n} people.`, 'passes'); this.post('A pass holder', `Paid for ${due}, got ${P.h}. I will think twice next season.`, 'bad', 2); } else { S.bonus += .25; note('star', `${x.n}: a promise kept`, `${P.n} people got their season. More will sign up for the next one.`, 'passes'); this.post('A pass holder', `Best money I spent all season. ${P.h} ${x.what}, and never a dull one.`, 'good', 5); } S.pass.h.unshift({ id: x.id, d: S.day, n: P.n, v: P.paid - back, ok: ok ? 1 : 0, h: P.h }); S.pass.h.length = Math.min(12, S.pass.h.length); P.n = P.paid = P.h = 0; }
      }
    },
    passHeld(c, tour) { for (const x of PASSES) { const P = S.pass.L[x.id]; if (P && (tour ? x.id === 'champ' : x.in?.(c))) P.h++; } },
    passCome(id, cap) { const P = S.pass.L[id]; return P ? Math.min(Math.round(P.n * .62), cap) : 0; }, // holders who turn up on the day
    // ---------- the brand
    brandOpen() { return !!u().shop; }, mfair(m) { const L = S.brand?.L[m.id]; return Math.round(m.f * QUAL[L?.q || 0][2] * (.86 + .26 * (S.brand?.str || 0) / 100) * (1 + .03 * lv(u(), 'club'))); }, mcost(m) { return m.c * QUAL[S.brand?.L[m.id]?.q || 0][1]; },
    brandStart() { S.brand = { str: 4, L: {}, web: 0, sold: 0, rev: 0 }; this.on('brand'); this.on('change'); },
    line(id) { const m = MM[id], B = S.brand; if (!B || lv(u(), 'shop') < m.w || B.L[id]) return false; if (S.cash < m.s) return false; this.spend('build', m.s); B.L[id] = { q: 0, p: 0, n: 0 }; B.L[id].p = Math.round(this.mfair(m)); this.on('change'); return true; },
    finer(id) { const m = MM[id], L = S.brand.L[id], q = QUAL[L.q + 1]; if (!q || S.cash < m.s * q[3]) return false; const r = L.p / this.mfair(m); this.spend('build', m.s * q[3]); L.q++; L.p = Math.round(this.mfair(m) * r); this.on('change'); return true; },
    webCost() { return [60000, 240000][S.brand?.web || 0]; }, web() { const c = this.webCost(); if (!c || S.cash < c) return false; this.spend('build', c); S.brand.web++; this.on('change'); return true; },
    merch(n, at, shop = 1) { // n people look at the shelf; some leave with your crest on
      const B = S.brand; if (!B) return 0; let v = 0, c = 0; for (const m of MERCH) { const L = B.L[m.id]; if (!L) continue; const q = n * .024 * m.a * (.45 + .9 * B.str / 100) * shop * this.want(L.p / this.mfair(m), 1.04) / .8, k = Math.floor(q) + (R() < q % 1 ? 1 : 0); if (!k) continue; const a = k * L.p, b = k * this.mcost(m); v += a; c += b; L.n += k; B.sold += k; this.tally('br_' + m.id, k, a, b); } if (v) { B.rev += v; this.earn('brand', Math.round(v), at); this.spend('goods', Math.round(c)); } return v;
    },
    brandNight() { // the name grows with every cap on a stranger's head
      const B = S.brand; if (!B) return; const k = Object.keys(B.L).length; if (B.web && k && !S.site) this.merch(Math.round((14 + this.standing * 3.2 + S.buzz * 1.4) * (B.web > 1 ? 2.6 : 1) * (.25 + B.str / 90) * rnd(.85, 1.15)), undefined, 1.1); const q = Object.values(B.L).reduce((a, L) => a + 4 + L.q * 2.4, 0), goal = clamp(q * .5 + this.standing * .24 + B.web * 6 + Math.min(14, (S.stats.tours || 0) * 1.6) + S.buzz * .06, 2, 100); B.str += clamp(goal - B.str, -1, 1.1) * .6; if (B.str > 50 && k >= 6) this.win('brand');
    },
    brandPull() { return S.brand ? 1 + S.brand.str * .0009 : 1; }
  });
}
