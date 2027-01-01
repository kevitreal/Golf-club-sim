// The club itself: time, weather, guests, money. Runs without a screen, so it can be tested and balanced on its own.
import { DAY, HOUR, OPEN, SEASON_DAYS, WD, UPM, costOf, needs, PRESTIGE, PMAX, upkeep, TIERS, holesOpen, GOODS, GM, STAFF, COACHES, MEDIA, PROMOS, SEG, bays, upBays, allBays, rangeQ, courseQ, MEMBERS, upkeepOf, TIERP } from './data.js';
import { blank, record, running, keep, fromHist, LINES } from './stats.js';
import { ORDER, UPORDER, bayX, route, toBay, pathLen, nearLot, nearProm, spaces, layby, LOT, CARIN, CAROUT, STOP, BAYZ, mayValet, VALIN, VALOUT, VALPARK, VALGET, ONFOOT, TABLES, PUTTS, CHIPS } from './places.js';
import { story } from './story.js';
const R = Math.random, rnd = (a, b) => a + R() * (b - a), pick = a => a[R() * a.length | 0], clamp = (v, a, b) => v < a ? a : v > b ? b : v;
const poisson = l => { let k = 0, p = Math.exp(-l), s = p, u = R(); while (u > s && k < 9) { k++; p *= l / k; s += p; } return k; };
export const SAVE = 3, RATE = .08, RATE2 = .19, PAY = .006, PAY2 = .010, HUTS = [2, 8, 11, 15]; // yearly rates at the bank and at Harrow Capital; the greens with a hut beside them
const AGE = [[.10, .34, .33, .15, .08], [.02, .18, .40, .27, .13], [.46, .06, .40, .06, .02], [.07, .25, .36, .23, .09], [0, .05, .42, .42, .11]]; // ages by kind of guest
const CROWD = { range: 3, putt: 3, lesson: 1.4, golf: 2, dine: 2, guest: 1 }; // a day passes in under three minutes, so each group you see stands for a few that you don't
export const CATS = { in: [['range', 'Buckets of balls'], ['tracer', 'Tracer fees'], ['rental', 'Rental clubs'], ['lesson', 'Lessons'], ['practice', 'Putting and chipping'], ['green', 'Green fees'], ['cart', 'Carts'], ['caddie', 'Caddies'], ['food', 'Food'], ['drink', 'Drinks'], ['shop', 'Pro shop'], ['members', 'Memberships'], ['events', 'Events'], ['comps', 'Tournaments'], ['service', 'Guest services'], ['other', 'Gifts and prizes']], out: [['wages', 'Wages'], ['coach', 'Coaches'], ['upkeep', 'Upkeep'], ['lease', 'Lease and utilities'], ['goods', 'Food, drink and stock'], ['mkt', 'Marketing'], ['interest', 'Loan interest'], ['purse', 'Prizes and event costs'], ['fix', 'Repairs and favours']], cap: [['build', 'Building work'], ['repay', 'Loan repayments'], ['gift', 'From the committee']] };

export function fresh(name = 'Wrenfield') {
  const p = {}; for (const g of GOODS) p[g.id] = g.def;
  return { v: SAVE, m2: 1, m3: 1, name, crest: 0, cash: 40000, day: 1, t: 0, up: {}, price: p, staff: { desk: 0, hand: 1, grounds: 0, cook: 0, server: 0, clerk: 0, marshal: 0, caddie: 0, manager: 0 }, mgr: { price: 0, desk: 1, auto: 0, golf: 0 }, coaches: [], media: {}, promo: null, promoCool: {}, rating: 3.1, reviews: 0, bonus: 0, buzz: 0, loan: 0, loan2: 0, stock: 2400, field: 0, mem: [0, 0, 0, 0], wait: 0, cond: 1, wx: null, fc: [], build: [], book: {}, last: null, hist: [], log: [], now: null, mail: [], cal: [], feed: [], reg: {}, vip: {}, rival: { p: 9, step: 0, mood: 0, war: 0, cup: 0 }, trophy: {}, goal: 0, stats: { guests: 0, events: 0, balls: 0, earned: 0, aces: 0, lostWait: 0 }, cool: {}, flags: {}, seen: {}, saved: 0 };
}
// a club saved by an earlier version of the game, brought up to date
export function upgrade(S) {
  if (S && !S.m3) { S.m3 = 1; if ((S.up?.park || 0) > 1) S.up = { ...S.up, valet: S.up.valet || 1 }; }
  if (!S || S.m2) return S; const u = S.up = { ...S.up }, L = u.shop || 0, H = u.half || 0; S.m2 = 1;
  if (L) { u.shop = L + 1; u.stock = [0, 1, 3, 4][L]; } if (H) { u.roam = 1; u.half = H > 1 ? 2 : 0; }
  S.build = (S.build || []).map(b => b.id === 'shop' ? { ...b, l: b.l + 1 } : b.id === 'half' && b.l === 1 ? { ...b, id: 'roam' } : b); if (S.build.some(b => b.id === 'shop' && b.l === 2) && !u.shop) u.shop = 1; if (S.build.some(b => b.id === 'half')) u.half = 1;
  S.log = (S.hist || []).map(fromHist); return S;
}
export class Sim {
  constructor(S, on = () => { }) { this.S = S; if (S.now?.d !== S.day) S.now = blank(S.day); this.oc = 0; this.on = on; this.G = []; this.bay = new Array(32).fill(null); this.lot = new Array(LOT.length).fill(null); this.queue = []; this.tables = new Array(16).fill(null); this.putts = new Array(8).fill(null); this.chips = new Array(5).fill(null); this.teeT = 0; this.acc = {}; this.ids = 1; this.night = 0; this.today = { lost: 0, price: 0, noBalls: 0, wait: 0, sat: 0, n: 0, golf: 0, dine: 0, heads: 0 }; this.tm = {}; this.shotT = 0; this.reserved = 0; this.recalc(); story(this); if (!S.wx) { S.fc = []; for (let i = 0; i < 6; i++) S.fc.push(this.forecast(S.day + i)); S.wx = S.fc.shift(); } }
  // ---------- derived numbers
  recalc() {
    const S = this.S, u = S.up; this.openB = [...ORDER.slice(0, bays(u)), ...UPORDER.slice(0, upBays(u))]; this.closeT = (u.lights ? 15.5 : 14) * HOUR; this.standing = clamp(100 * (PRESTIGE(u) + 26 * (1 - Math.exp(-S.bonus / 26))) / (PMAX * 1.05), 0, 100); this.tier = TIERS.filter(t => this.standing >= t[0]).length - 1; this.holes = holesOpen(u); this.q = rangeQ(u); this.cq = courseQ(u); S.coachStars = Math.max(0, ...S.coaches.map(c => COACHES.find(x => x.id === c).stars));
    const st = S.staff; this.pick = (st.hand ? 15 + 9 * (st.hand - 1) : 4) + [0, 38, 76, 112, 148, 230][u.picker || 0] * (st.hand || (u.picker || 0) > 2 ? 1 : .3); this.serveT = [2.6, 1.5, .8][u.kiosk || 0]; this.servers = 1 + st.desk;
    const needG = (u.field ? .5 : 0) + (u.putt ? .5 : 0) + (u.chip ? .3 : 0) + this.holes / 3; this.groundsOK = needG ? clamp((st.grounds + .35) / needG, 0, 1) : 1; const needF = (u.snack ? 1 : 0) + (u.grill ? 1.5 : 0) + (u.grill > 2 ? .5 : 0); this.cookOK = needF ? clamp((st.cook + .4) / needF, .25, 1) : 1; const needS = (u.permit ? .5 : 0) + (u.grill ? 1.5 : 0) + (u.bar ? 1 : 0) + (u.grill > 1 ? 1 : 0); this.serveOK = needS ? clamp((st.server + .4) / needS, .25, 1) : 1;
    let pull = 1, ask = 1; for (const m of MEDIA) { const l = S.media[m.id] || 0; pull += m.pull[l]; ask += m.ask[l]; } this.pull = pull; this.ask = ask;
  }
  has(w) { if (!w || !w.length) return true; const a = Array.isArray(w[0]) ? w : [w]; return a.every(([k, l]) => (this.S.up[k] || 0) >= l); }
  fair(id) { return GM[id].fair(this.S.up, this.S); }
  ratio(id) { const f = this.fair(id); return f ? this.S.price[id] / f : 1; }
  want(r, wtp = 1) { return 1 / (1 + Math.exp((r / wtp - 1.2) / .115)); } // chance a guest accepts a price
  hour(t = this.S.t) { return OPEN + t / HOUR; }
  wd(d = this.S.day) { return (d - 1) % 7; } season(d = this.S.day) { return Math.floor((d - 1) / SEASON_DAYS) % 4; } year(d = this.S.day) { return Math.floor((d - 1) / (SEASON_DAYS * 4)) + 1; }
  weekend(d = this.S.day) { return this.wd(d) > 4; }
  forecast(d) { const s = this.season(d), r = R(), rain = [.24, .05, .2, .36][s]; let k = r < rain ? 'rain' : r < rain + .22 ? 'cloud' : 'sun'; if (k === 'sun' && s === 1 && R() < .32) k = 'hot'; if (k !== 'rain' && s === 3 && R() < .5) k = 'cold'; const a = rnd(0, .45) * DAY, T = [66, 84, 68, 52][s] + (k === 'hot' ? 13 : k === 'cold' ? -9 : k === 'rain' ? -6 : 0) + Math.round(rnd(-4, 4)); return { d, k, a, b: a + rnd(.3, .75) * DAY, T }; }
  raining(t = this.S.t) { const w = this.S.wx; return w.k === 'rain' && t > w.a && t < w.b; }
  comfort() { const u = this.S.up, w = this.S.wx; if (this.raining()) return u.roof ? .92 : .30; if (w.k === 'hot') return u.roof > 1 ? 1 : u.roof ? .9 : .72; if (w.k === 'cold') return u.roof > 1 ? .95 : u.roof ? .74 : .6; return 1; }
  // ---------- money
  earn(cat, v, at) { if (!v) return; const S = this.S; S.cash += v; S.book[cat] = (S.book[cat] || 0) + v; S.stats.earned += v; if (at) this.on('cash', { v, at }); }
  spend(cat, v) { if (!v) return; this.S.cash -= v; this.S.book[cat] = (this.S.book[cat] || 0) - v; }
  income() { const b = this.S.book; let i = 0, o = 0; for (const [k] of CATS.in) i += b[k] || 0; for (const [k] of CATS.out) o -= b[k] || 0; return { i, o, net: i - o }; }
  value() { let v = 30000; for (const k in this.S.up) for (let l = 0; l < this.S.up[k]; l++) v += costOf(k, this.S.up, l) * .6; return v; }
  // the bank lends against what the club earns; Harrow lends against what it owns, and charges for it
  limit() { const v = 20000 + Math.max(0, this.avgNet()) * 30 + this.avgIn() * 5; return Math.round(Math.min(v, 9e6) / 5000) * 5000; } limit2() { return Math.round(Math.min(this.value() * .3 + 15000 + Math.max(0, this.avgNet()) * 12, 6e6) / 5000) * 5000; }
  credit(k = 1) { return Math.max(0, k > 1 ? this.limit2() - (this.S.loan2 || 0) : this.limit() - this.S.loan); } interest() { return (this.S.loan * RATE + (this.S.loan2 || 0) * RATE2) / 365; }
  due(k = 1) { const L = this.S[k > 1 ? 'loan2' : 'loan'] || 0; return L < 1500 ? L : Math.round(L * (k > 1 ? PAY2 : PAY)); } // what goes back each evening
  instalments() { for (const k of [1, 2]) { const v = this.due(k); if (v > 0 && this.S.cash > v) { this.S[k > 1 ? 'loan2' : 'loan'] -= v; this.S.cash -= v; this.S.book.repay = (this.S.book.repay || 0) - v; } } }
  avgIn() { const h = this.S.hist.slice(-7); return h.length ? h.reduce((a, x) => a + x.in, 0) / h.length : 0; }
  avgNet() { const h = this.S.hist.slice(-7); return h.length ? h.reduce((a, x) => a + x.net, 0) / h.length : 0; }
  borrow(v, k = 1) { const w = k > 1 ? 'loan2' : 'loan'; v = Math.min(v, this.credit(k)); if (v <= 0) return false; this.S[w] = (this.S[w] || 0) + v; this.S.cash += v; this.on('change'); return true; }
  repay(v, k = 1) { const w = k > 1 ? 'loan2' : 'loan'; v = Math.min(v, this.S[w] || 0, Math.max(0, this.S.cash)); if (v <= 0) return false; this.S[w] -= v; this.S.cash -= v; this.on('change'); return true; }
  // ---------- building
  buy(id) {
    const S = this.S, l = S.up[id] || 0, x = UPM[id].lv[l], c = costOf(id, S.up); if (!x || needs(id, S.up).length || S.build.some(b => b.id === id) || S.cash < c) return false;
    S.cash -= c; S.book.build = (S.book.build || 0) - c; if (x.days) { S.build.push({ id, l: l + 1, d: x.days, n: x.days }); this.on('build', { id }); } else this.finish(id); this.recalc(); this.on('change'); return true;
  }
  finish(id) { const S = this.S; S.up[id] = (S.up[id] || 0) + 1; const l = S.up[id]; if (id === 'balls') S.stock = [0, 5000, 9000, 16000][l] - S.field > 0 ? [0, 5000, 9000, 16000][l] : S.stock; if (id === 'shop' && l === 1) S.price.shop = this.nice('shop'); if ((id === 'half' || id === 'roam') && l === 1 && (this.S.up.half || 0) + (this.S.up.roam || 0) === 1) S.price.oncourse = this.nice('oncourse'); const g = GOODS.filter(q => ({ rental: 'rental', tracer: 'tracer', putt: 'putt', chip: 'chip', vend: 'vend', snack: 'snack', permit: l > 1 ? 'cocktail' : 'beer', grill: 'meal', valet: 'valet', holes: 'green', carts: l > 1 ? 'cart' : 'push' })[id] === q.id); for (const q of g) if (l === 1 || q.id === 'cocktail' || q.id === 'cart' && l === 2) S.price[q.id] = this.nice(q.id); if (id === 'holes') { const r = l === 1 ? 1 : S.price.green / GM.green.fair({ ...S.up, holes: l - 1 }); for (const k of ['green', 'greenwe']) S.price[k] = Math.round(GM[k].fair(S.up) * clamp(r, .7, 1.3)); } this.recalc(); if (this.mgr) this.priceAll(); this.on('built', { id, l }); this.check?.(); }
  // ---------- the general manager
  get mgr() { return this.S.staff.manager > 0; }
  priceAll(t = this.S.mgr.price) { const S = this.S, m = TIERP[t][1]; if (!m) return; for (const g of GOODS) if (g.need(S.up, S)) S.price[g.id] = this.nice(g.id, m); S.flags.priced = 1; }
  setMgr(k, v) { const S = this.S; S.mgr[k] = v; if (k === 'price') this.priceAll(); this.check?.(); this.on('change'); }
  nice(id, m = 1) { const g = GM[id], f = g.fair(this.S.up, this.S) * m; return Math.max(g.step, Math.round(f / g.step) * g.step); }
  hire(id, d) { const S = this.S, s = STAFF.find(x => x.id === id), n = clamp((S.staff[id] || 0) + d, 0, s.max); if (n === (S.staff[id] || 0)) return false; const had = S.staff[id] || 0; S.staff[id] = n; this.recalc(); if (id === 'caddie' && !had) S.price.caddie = this.nice('caddie', this.mgr && TIERP[S.mgr.price][1] || 1); if (id === 'manager' && n) this.priceAll(); this.on('change'); return true; }
  coach(id) { const S = this.S, i = S.coaches.indexOf(id); if (i >= 0) S.coaches.splice(i, 1); else { if (S.coaches.length >= 3 && !S.up.lesson) return false; S.coaches.push(id); if (S.coaches.length === 1) S.price.lesson = this.nice('lesson'); } this.recalc(); if (i < 0 && S.coaches.length === 1) S.price.lesson = this.nice('lesson'); this.on('change'); return true; }
  // ---------- guests
  seg() { const p = this.standing, w = SEG.map(s => s.w(p)); let r = R() * w.reduce((a, b) => a + b, 0); for (let i = 0; i < w.length; i++) if ((r -= w[i]) < 0) return SEG[i]; return SEG[0]; }
  repF() { return clamp(.35 + .95 * Math.pow(clamp((this.S.rating - 1) / 4, 0, 1), 1.25), .3, 1.3); }
  rivalF() { const d = this.standing - this.S.rival.p; return clamp(1 + d * .005, .84, 1.12) * (this.S.rival.war > 0 ? .86 : 1); }
  friends() { let n = 0; for (const k in this.S.reg) if (this.S.reg[k].h >= 5) n++; return n; }
  demand() { // groups a day, by activity, before price
    const S = this.S, u = S.up, p = this.standing, dow = [.76, .8, .86, .92, 1.08, 1.42, 1.32][this.wd()], sea = [1.05, 1.14, 1, u.roof > 1 ? .94 : u.roof ? .84 : .74][this.season()], base = dow * sea * this.repF() * this.rivalF() * this.pull * (1 + S.buzz / 100 * .35) * (1 + .03 * this.friends()) * (S.promo ? 1 + S.promo.pull : 1) * (u.gate ? 1.06 : 1) * ([1.55, 1.35, 1.15][S.day - 1] || 1); // the neighbours are curious in the first days
    return { base, range: 40 * (1 + p * .052) * base, lesson: S.coaches.length ? S.coaches.reduce((a, c) => a + 1.6 + COACHES.find(x => x.id === c).stars * .9, 0) * (1 + p * .012) * base : 0, putt: (u.putt ? 5 + 5 * u.putt : 0) * (1 + p * .015) * base, golf: this.holes ? (12 + 1.5 * this.holes) * (1 + p * .013) * base * (this.season() === 3 ? .8 : 1) : 0, dine: (u.grill ? 9 + 7 * u.grill : 0) * (.5 + p * .018) * base + (u.bar ? 6 * base : 0), member: S.mem.reduce((a, b) => a + b, 0) * .045 };
  }
  curve(h, k) { const g = (m, s) => Math.exp(-((h - m) * (h - m)) / (2 * s * s)); return k === 'dine' ? (.25 + 1.3 * g(12.7, 1.1) + 1.7 * g(18.5, 1.4)) * .13 : k === 'golf' ? (h < 7.2 ? 0 : h < 13 ? 1.35 : h < 16.5 ? .7 : .12) * .085 : (.45 + .75 * g(9.5, 1.6) + 1.05 * g(17.4, 1.9)) * .083; } // share of a day per hour
  spawn(dt) {
    const S = this.S, h = this.hour(); if (S.t > this.closeT - 22) return; const D = this.D || (this.D = this.demand()), c = this.comfort();
    for (const k of ['range', 'lesson', 'putt', 'golf', 'dine', 'member']) { if (!D[k]) continue; const wx = k === 'golf' ? (this.raining() ? .25 : 1) : k === 'dine' ? 1 : k === 'putt' ? (this.raining() ? .15 : 1) : c; this.acc[k] = (this.acc[k] || 0) + D[k] * this.curve(h, k) * dt / HOUR * wx; while (this.acc[k] > 1 || (this.acc[k] > .2 && R() < this.acc[k] * dt * .8)) { this.acc[k] -= 1; this.arrive(k); if (this.acc[k] < -1) break; } }
  }
  look() { return { s: R() * 1e9 | 0 }; }
  arrive(k, o = {}) {
    const S = this.S, u = S.up, sg = o.seg || this.seg(), w = sg.wtp * rnd(.86, 1.16) * (this.wd() > 4 ? 1.03 : 1), T = this.today, g = { id: this.ids++, k, seg: sg.id, w, sat: .5, why: null, best: null, n: 1, tasks: [], spent: 0, pos: { x: 0, y: 0, z: -90, r: 0 }, look: [], ...o, seg: sg.id }, promo = S.promo?.price || 1;
    if (k === 'range' || k === 'member') { g.n = g.name ? 1 : sg.id === 'family' ? 2 + (R() < .5) : R() < .6 ? 1 : R() < .75 ? 2 : 3; const b = sg.bucket, r = R(); g.b = r < b[0] ? 'small' : r < b[0] + b[1] ? 'medium' : 'large'; g.member = k === 'member'; if (!g.member && !g.name && R() > this.want(this.ratio(g.b) * promo * (u.tracer ? .55 + .45 * this.ratio('tracer') : 1), w)) { T.price++; return null; } g.k = 'range'; }
    if (k === 'lesson' && R() > this.want(this.ratio('lesson'), w)) { T.price++; return null; } if (k === 'putt' && R() > this.want(this.ratio('putt'), w)) { T.price++; return null; }
    if (k === 'golf') { if (this.G.filter(x => x.k === 'golf' && !(x.gp >= 0)).length > 10) { T.tee = (T.tee || 0) + 1; return null; } const f = this.weekend() ? 'greenwe' : 'green', mem = S.mem[2] + S.mem[3]; g.member = g.host || R() < mem / (mem + 480); if (!g.member && R() > this.want(this.ratio(f) * promo, w)) { T.price++; return null; } g.n = g.host ? 4 : R() < .16 ? 2 : R() < .3 ? 3 : 4; }
    if (k === 'dine') { if (u.grill && R() > this.want(this.ratio('meal'), w * 1.05)) { T.price++; return null; } g.n = R() < .5 ? 2 : R() < .6 ? 3 : 4; }
    // nobody parks to join a hopeless line: they see it from the road
    if (k === 'dine' && this.G.filter(x => x.k === 'dine' && x.tasks[0]?.t !== 'driveout').length > (u.grill ? [0, 6, 11, 15][u.grill] : 4) + 3 || (k === 'range' || k === 'member') && this.G.filter(x => x.k === 'range' && !x.had).length > 10 + this.openB.length * 1.1) { T.lost++; this.gripe(k === 'dine' ? 'table' : 'full'); return null; }
    const n = spaces(u), free = i => !this.lot[i] && !layby(i, u); let li = -1, tries = 0; while (tries++ < 12) { const i = R() * n | 0; if (free(i)) { li = i; break; } } for (let i = 0; li < 0 && i < n; i++) if (free(i)) li = i; if (li < 0 && (R() < .3 || this.G.filter(x => !(x.gp >= 0) && !x.had).length > 90 || this.G.length > 150)) { T.lost++; this.gripe('park'); return null; } // no space: some give up, the rest get dropped at the door
    g.m = CROWD[g.k] || 1; for (let i = 0; i < g.n; i++) g.look.push(this.look()); if (li >= 0) this.lot[li] = g; else { this.mood(g, -.07, 'park'); this.gripe('park'); } g.lot = li; if (li < 0) { g.car = { st: 'none' }; g.tasks.push({ t: 'walk', P: [[1.5, 0, -61], [0, 0, -56]], s: 0, L: 5 }); this.plan(g); this.G.push(g); this.came(g); return g; } g.car = { m: sg.id === 'exec' ? (R() < .5 ? 3 : 1) : sg.id === 'family' ? 1 : R() * 3 | 0, c: R() * 1e6 | 0, st: 'in' }; if (u.valet && mayValet(li) && R() < (sg.id === 'exec' || g.name ? .95 : .6) && R() < this.want(this.ratio('valet'), w)) { g.val = this.vs = ((this.vs || 0) + 1) % 3; } const P = g.val === undefined ? CARIN(li) : VALIN(g.val); g.tasks.push({ t: 'drive', P, L: pathLen(P), s: 0 }); if (g.val !== undefined) g.tasks.push({ t: 'keys', d: 1.1 }); this.plan(g); this.G.push(g); this.came(g); return g;
  }
  came(g) { // the gate count, and who they are
    const S = this.S, N = S.now, h = Math.round(g.n * g.m), i = SEG.findIndex(s => s.id === g.seg), k = { member: 'range', guest: 'event' }[g.k] || g.k; S.stats.guests += h; this.today.heads += h; N.g += h; N.s[i] += h; N.hg[clamp(Math.floor(this.hour()) - 6, 0, N.hg.length - 1)] += h; N.v[k] = (N.v[k] || 0) + h; if (g.member) N.mb += h; else if (!g.reg && R() < clamp(.62 - S.day * .004 - S.rating * .05 + this.pull * .06, .12, .7)) N.nw += h;
    const A = AGE[i]; for (let q = 0; q < g.n; q++) { let r = R(), j = 0; while (j < 4 && (r -= A[j]) > 0) j++; if (g.name && g.reg) j = { ollie: 0, priya: 2, tasha: 2, yuki: 2, marcus: 1 }[g.reg] ?? 4; N.a[j] += h / g.n; }
  }
  walk(g, from, to, extra) { const P = [...(typeof from === 'string' ? [] : from), ...(typeof from === 'string' && typeof to === 'string' ? route(from, to) : []), ...(extra || [])]; g.tasks.push({ t: 'walk', P: P.map(p => [p[0] + (extra ? 0 : 0), p[1], p[2]]), s: 0, L: pathLen(P) }); }
  plan(g) {
    const a = g.lot < 0 || g.val !== undefined ? 'lotM' : nearLot(LOT[g.lot][0]), dk = this.S.up.kiosk || this.S.up.club ? 'kiosk' : 'hut', out = this.curb(g); g.at = a;
    const go = (to, pre) => { const P = [...(pre || []), ...route(g.at, to)]; g.tasks.push({ t: 'walk', P, s: 0, L: pathLen(P) }); g.at = to; };
    if (g.k === 'range') { go(dk, out); g.tasks.push({ t: 'queue' }, { t: 'bay' }); } else if (g.k === 'lesson') { go('acad', out); g.tasks.push({ t: 'lesson' }); } else if (g.k === 'putt') { go('putt', out); g.tasks.push({ t: 'putt' }); }
    else if (g.k === 'golf') { go(this.S.up.club ? 'court' : dk, out); g.tasks.push({ t: 'queue' }); go('tee1'); g.tasks.push({ t: 'tee' }); } else if (g.k === 'dine') { go(this.S.up.grill && R() < .8 ? 'grill' : 'bar', out); if (!this.S.up.grill && !this.S.up.bar) g.tasks.length = 1; else g.tasks.push({ t: 'dine' }); } else if (g.k === 'guest') { go(g.to, out); g.tasks.push({ t: 'party' }); }
  }
  curb(g) { return g.lot < 0 ? [[0, 0, -56]] : g.val !== undefined ? [[STOP[g.val], 0, BAYZ + 2.4], [STOP[g.val] * .4, 0, -45.4]] : ONFOOT(g.lot); }
  home(g, pre) { const P = [...(pre || []), ...route(g.at, g.lot < 0 || g.val !== undefined ? 'lotM' : nearLot(LOT[g.lot][0])), ...this.curb(g).slice().reverse()]; g.had = 1; if (g.val !== undefined && g.car.st === 'park') g.car.mv = { P: VALGET(g.val, g.lot), s: 0, w: -Math.max(0, pathLen(P) / 4.2 - 7), back: 1 }; g.tasks = [{ t: 'walk', P, s: 0, L: pathLen(P) }, { t: 'leave' }]; }
  gripe(k) { this.tm[k] = (this.tm[k] || 0) + 1; }
  mood(g, d, why) { g.sat = clamp(g.sat + d, 0, 1); if (d < 0 && (!g.bad || d < g.bad[0])) g.bad = [d, why]; if (d > 0 && (!g.good || d > g.good[0])) g.good = [d, why]; }
  tally(k, u, v, c = 0) { const t = this.S.now.t, a = t[k] || (t[k] = [0, 0, 0]); a[0] += u; a[1] += v; a[2] += c; }
  spent(g, v) { g.spent += v; const i = SEG.findIndex(s => s.id === g.seg); this.S.now.p[i] += v; }
  refund(g) { if (!g.paid) return; this.earn('range', -g.paid); this.spent(g, -g.paid); this.tally(g.b, -Math.round(g.m || 1), -g.paid); g.paid = 0; }
  pay(g, cat, v, n = 1, cost = 0, item = cat) { v = Math.round(v * n * (g.m || 1) * 100) / 100; this.spent(g, v); this.tally(item, Math.round(n * (g.m || 1)), v, v * cost); const p = g.pos; this.earn(cat, v, [p.x, p.y + 2.4, p.z]); if (cost) this.spend('goods', v * cost); return v; }
  spot(arr, n, g) { for (let i = 0; i < n; i++) { const j = (i + (g.id % n)) % n; if (!arr[j]) { arr[j] = g; return j; } } return -1; }
  // after the main thing: a snack, a drink, a wander round the shop
  extras(g) {
    const S = this.S, u = S.up, w = g.w, n = g.n, rich = g.seg === 'exec' ? 1.5 : 1, L = [];
    if (u.vend && R() < (u.snack ? .16 : .34) && R() < this.want(this.ratio('vend'), w)) L.push(['vend1', () => this.pay(g, 'food', S.price.vend, Math.ceil(n * .8), .42, 'vend')]);
    if (u.snack && R() < .34 * this.cookOK && R() < this.want(this.ratio('snack'), w)) L.push(['snack', () => { this.pay(g, 'food', S.price.snack, n, .32, 'snack'); this.mood(g, .05, 'food'); }]);
    if (u.permit && g.seg !== 'family' && R() < (.26 + (u.bar ? .16 : 0) + (this.hour() > 16 ? .12 : 0)) * this.serveOK) { const c = u.permit > 1 && R() < .4 * rich, id = c ? 'cocktail' : 'beer'; if (R() < this.want(this.ratio(id), w)) L.push([u.bar ? 'bar' : 'snack', () => { this.pay(g, 'drink', S.price[id], n * (R() < .4 ? 2 : 1), .24, id); this.mood(g, .05, 'bar'); }, u.bar ? 9 : 4]); }
    if (u.shop && R() < (.05 + .05 * u.shop) * rich * (1 + .25 * S.staff.clerk) && R() < this.want(this.ratio('shop'), w * 1.05)) L.push(['shop', () => this.sell(g, rich), 6]);
    if (g.k === 'range' && u.putt && R() < .14 && R() < this.want(this.ratio('putt'), w)) L.push(['putt', () => { }, 0, 'putt']); if (g.k === 'range' && u.chip && R() < .13 && R() < this.want(this.ratio('chip'), w)) L.push(['chip', () => { }, 0, 'chip']);
    if (g.k === 'golf' && u.grill && R() < .4 && R() < this.want(this.ratio('meal'), w)) L.push(['grill', () => { }, 0, 'dine']); return L.slice(0, 2);
  }
  after(g, pre) {
    const L = this.S.t > this.closeT - 6 ? [] : this.extras(g); g.tasks = []; for (const [to, f, d = 4, t] of L) { const P = [...(pre || []), ...route(g.at, to)]; pre = null; g.tasks.push({ t: 'walk', P, s: 0, L: pathLen(P) }); g.at = to; g.tasks.push(t ? { t, side: 1 } : { t: 'buy', f, d: d * rnd(.8, 1.2), at: to }); } g.tasks.push({ t: 'home', pre });
  }
  enter(g, k) { // once, when a task begins
    const S = this.S, u = S.up, o = this;
    if (k.t === 'queue') { k.d = 0; this.queue.push(g); } if (k.t === 'bay') { k.d = 0; k.max = rnd(12, 26) * (g.name ? 2 : 1); }
    if (k.t === 'lesson') { const slots = u.lesson ? 2 : 1; k.i = this.les?.findIndex((x, i) => !x && i < Math.min(slots, S.coaches.length)) ?? 0; if (!this.les) this.les = [null, null]; if (k.i < 0 || this.les[k.i]) { k.skip = 1; this.mood(g, -.15, 'queue'); } else { this.les[k.i] = g; k.d = rnd(20, 26); this.pay(g, 'lesson', S.price.lesson); } }
    if (k.t === 'putt') { k.i = this.spot(this.putts, u.putt > 1 ? 8 : 5, g); if (k.i < 0) k.skip = 1; else { k.d = rnd(12, 20); this.pay(g, 'practice', S.price.putt, g.n, 0, 'putt'); this.mood(g, .08 * (.4 + .6 * S.cond), 'putt'); } }
    if (k.t === 'chip') { k.i = this.spot(this.chips, u.chip > 1 ? 5 : 3, g); if (k.i < 0) k.skip = 1; else { k.d = rnd(12, 20); this.pay(g, 'practice', S.price.chip, g.n, 0, 'chip'); this.mood(g, .08 * (.4 + .6 * S.cond), 'chip'); } }
    if (k.t === 'dine') { const cap = u.grill ? [0, 6, 11, 15][u.grill] : 4; k.i = this.spot(this.tables, cap, g); if (k.i < 0) { k.skip = 1; if (!k.side) this.mood(g, -.2, 'table'); } else { k.d = rnd(18, 26) / (.55 + .45 * this.cookOK); this.today.dine += g.n; } } if (k.t === 'tee') { k.d = 0; k.max = rnd(16, 34); } if (k.t === 'party') { k.d = Math.max(5, Math.min(g.dur, this.closeT + 6 - S.t)); if (k.bay !== undefined) { if (this.bay[k.bay]) k.bay = undefined; else { this.bay[k.bay] = g; g.bay = k.bay; } } }
    if (k.t === 'walk' && k.P.length === 0) k.L = 0;
  }
  step(g, dt) {
    const S = this.S, u = S.up, k = g.tasks[0], M = g.car?.mv; if (!k) return false; if (M && !M.done) { if (M.w < 0) M.w += dt; else { M.s += dt * (M.s < (M.P.rev || 0) + 2 ? 6 : 12); if (M.s >= (M.L || (M.L = pathLen(M.P)))) M.done = 1; } } if (!k.on) { k.on = 1; this.enter(g, k); } const next = () => { g.tasks.shift(); }; if (S.t > this.closeT + 1 && k.t !== 'golf') { if (k.t === 'queue' || k.t === 'bay') { if (k.t === 'queue') this.queue.splice(this.queue.indexOf(g), 1); else this.refund(g); this.home(g); return true; } dt *= k.t === 'walk' ? 1.5 : k.t.startsWith('drive') ? 1.3 : 2.6; } // last call
    switch (k.t) {
      case 'drive': k.s += dt * (k.L - k.s < 9 ? 8 : k.s < 145 ? 24 : 13); if (k.s >= k.L) { g.car.st = 'park'; next(); } break;
      case 'keys': if ((k.d -= dt) <= 0) { this.pay(g, 'service', S.price.valet, 1, 0, 'valet'); this.mood(g, .06 + .05 * S.up.valet, 'valet'); g.car.mv = { P: VALPARK(g.val, g.lot), s: 0, w: 0 }; next(); } break;
      case 'fetch': if (!g.car.mv || g.car.mv.done) next(); break;
      case 'walk': k.s += dt * (this.raining() ? 5 : 4.2); if (k.s >= k.L) next(); break;
      case 'queue': { k.d += dt; if (g.served) { this.queue.splice(this.queue.indexOf(g), 1); if (k.d > 9) this.mood(g, -clamp((k.d - 9) * .02, 0, .25), 'queue'); this.checkin(g); next(); } else if (k.d > 34) { this.queue.splice(this.queue.indexOf(g), 1); this.mood(g, -.4, 'queue'); this.today.lost++; this.gripe('queue'); this.home(g); } break; }
      case 'bay': { const i = this.freeBay(); if (i >= 0) { this.bay[i] = g; g.bay = i; g.had = 1; if (k.d > 6) this.mood(g, -clamp((k.d - 6) * .016, 0, .3), 'full'); const P = [...route(g.at, i < 16 ? nearProm(bayX(i)) : 'stairs'), ...toBay(i)]; g.tasks = [{ t: 'walk', P, s: 0, L: pathLen(P) }, { t: 'hit' }]; } else if ((k.d += dt) > k.max) { this.mood(g, -.45, 'full'); this.today.lost++; this.today.wait++; this.gripe('full'); this.refund(g); this.home(g); } break; }
      case 'hit': {
        if (k.d === undefined) { const n = { small: 35, medium: 70, large: 120 }[g.b] * (.8 + .2 * g.n) * .62; if (S.stock < n) { k.w = (k.w || 0) + dt; if (k.w > 14) { this.mood(g, -.4, 'balls'); this.gripe('balls'); this.today.noBalls++; k.d = 0; } break; } if (k.w > 3) this.mood(g, -.12, 'balls'); S.stock -= n; g.balls = n; S.stats.balls += n; k.d = k.D = { small: 10, medium: 14, large: 19 }[g.b] * (u.mats > 2 ? .86 : 1) * (g.n > 1 ? 1.12 : 1); }
        k.d -= dt; if (g.balls) { const f = Math.min(g.balls, g.balls * dt / Math.max(.1, k.d + dt)); g.balls -= f; S.field += f; } if (k.d <= 0) { S.field += g.balls || 0; g.balls = 0; this.judgeRange(g); const i = g.bay; this.bay[i] = null; g.bay = null; g.at = i < 16 ? nearProm(bayX(i)) : 'stairs'; this.after(g, toBay(i).slice().reverse()); g.tasks.push({ t: 'leave' }); } break;
      }
      case 'tee': if (this.S.t > this.closeT - 20 && !u.night) { this.mood(g, -.2, 'late'); this.home(g); break; } if (this.teeT <= 0) { this.teeT = Math.max(2.9, 4.4 - .45 * S.staff.marshal); const left = (u.night ? this.closeT + 26 : DAY + 14) - S.t, per = 7.4; g.nh = clamp(Math.floor(left / per), 1, this.holes); g.gp = 0; g.par = g.score = 0; if (g.lot >= 0 && u.park > 1 && this.lot.slice(0, spaces(u)).filter(x => x).length > spaces(u) * .7) { this.lot[g.lot] = null; g.lot = -1; g.car = { st: 'none' }; } this.greenfee(g); g.tasks = [{ t: 'golf' }]; this.today.golf += g.n; } else if ((k.d += dt) > k.max) { this.mood(g, -.4, 'tee'); this.gripe('tee'); this.today.lost++; this.home(g); } break;
      case 'golf': { const a = Math.floor(g.gp); g.gp += dt / (7.4 * (g.ride === 'cart' ? .92 : 1.04) * (g.cad ? .96 : 1)); const b = Math.floor(g.gp); if (b > a) { this.holeDone?.(g, a); const hut = u.half && HUTS.slice(0, u.half).includes(a); if ((hut ? R() < .5 : u.roam && R() < .34 * Math.min(1, u.roam * 3 / this.holes)) && R() < this.want(this.ratio('oncourse'), g.w * 1.06)) { this.pay(g, 'food', S.price.oncourse, Math.ceil(g.n * .75), .32, 'oncourse'); this.mood(g, .03, hut ? 'hut' : 'half'); } } if (g.gp >= g.nh) { g.cad = 0; this.judgeGolf(g); g.at = g.nh > 9 ? 'tee10' : 'tee1'; this.after(g); g.tasks.push({ t: 'leave' }); } break; }
      case 'lesson': case 'putt': case 'chip': case 'dine': case 'party': case 'buy':
        if (k.skip) { this.after0(g, k); break; } k.d -= dt; if (k.d <= 0) {
          if (k.t === 'buy') { k.f(); next(); } else if (k.t === 'dine') { this.tables[k.i] = null; this.bill(g); this.after0(g, k); } else if (k.t === 'putt') { this.putts[k.i] = null; this.after0(g, k); } else if (k.t === 'chip') { this.chips[k.i] = null; this.after0(g, k); } else if (k.t === 'lesson') { this.les[k.i] = null; this.mood(g, .12 + .06 * S.coachStars - .1 * (this.ratio('lesson') - 1), 'coach'); this.after0(g, k); } else if (k.t === 'party' && g.bay != null) { const i = g.bay; this.bay[i] = null; g.bay = null; g.at = i < 16 ? nearProm(bayX(i)) : 'stairs'; g.tasks = []; this.home(g, toBay(i).slice().reverse()); } else this.after0(g, k);
        } break;
      case 'home': this.home(g, k.pre); break;
      case 'leave': this.left(g); if (g.lot < 0) return false; g.car.st = 'out'; { const v = g.val !== undefined; if (v && g.car.mv && !g.car.mv.done) { g.car.st = 'park'; g.tasks = [{ t: 'fetch' }, { t: 'drove' }]; break; } const P = v ? VALOUT(g.val) : CAROUT(g.lot); g.tasks = [{ t: 'driveout', P, L: pathLen(P), s: 0 }]; } break;
      case 'drove': { const P = VALOUT(g.val); g.car.st = 'out'; g.tasks = [{ t: 'driveout', P, L: pathLen(P), s: 0 }]; } break;
      case 'driveout': k.s += dt * (k.s < (k.P.rev || 0) + 3 ? 6 : k.s < 70 ? 13 : 24); if (k.s > 24 && g.lot >= 0) { this.lot[g.lot] = null; g.lot = -1; } if (k.s >= k.L) return false; break;
    } return true;
  }
  after0(g, k) { g.tasks.shift(); if (!g.tasks.length) { if (k.side) g.tasks.push({ t: 'home' }); else { this.after(g); g.tasks.push({ t: 'leave' }); } } }
  freeBay() { const n = this.openB.length - (this.reserved || 0); for (let i = 0; i < n; i++) if (!this.bay[this.openB[i]]) return this.openB[i]; return -1; }
  checkin(g) {
    const S = this.S, u = S.up, pr = S.promo?.price || 1; if (g.k !== 'range') return; if (g.member) { this.mood(g, .05, 'member'); } else { const n = 1 + .55 * (g.n - 1); g.paid = this.pay(g, 'range', S.price[g.b] * pr, Math.round(n * 2) / 2, 0, g.b); if (u.tracer && R() < this.want(this.ratio('tracer'), g.w)) { this.pay(g, 'tracer', S.price.tracer); g.tr = 1; } } if (u.rental && R() < (g.seg === 'casual' || g.seg === 'family' ? .13 : .03) && R() < this.want(this.ratio('rental'), g.w)) this.pay(g, 'rental', S.price.rental);
  }
  greenfee(g) {
    const S = this.S, u = S.up, f = this.weekend() ? 'greenwe' : 'green', part = Math.pow(g.nh / this.holes, .8); if (!g.member) this.pay(g, 'green', Math.round(S.price[f] * part * (S.promo?.price || 1)), g.n);
    const half = holesOpen(u) > 9 ? Math.pow(part, .8) : 1; if (u.carts > 1 && R() < .66 && R() < this.want(this.ratio('cart'), g.w)) { g.ride = 'cart'; this.pay(g, 'cart', Math.round(S.price.cart * half), g.n); this.mood(g, .03 * u.carts, 'cart'); } else if (u.carts && R() < .55 && R() < this.want(this.ratio('push'), g.w)) { g.ride = 'push'; this.pay(g, 'cart', S.price.push, g.n, 0, 'push'); } else g.ride = 'walk'; if (S.staff.caddie && this.G.filter(x => x.cad).length < S.staff.caddie && R() < ({ exec: .85, serious: .6 }[g.seg] || .3) && R() < this.want(this.ratio('caddie'), g.w * 1.08)) { g.cad = 1; this.pay(g, 'caddie', Math.round(S.price.caddie * part)); this.mood(g, .09, 'caddie'); } if (u.rental && R() < .08) this.pay(g, 'rental', S.price.rental);
  }
  bill(g) { const S = this.S, u = S.up, late = this.hour() > 16 ? 1 : .72; if (u.grill) { this.pay(g, 'food', Math.round(S.price.meal * late), g.n, .36, 'meal'); this.mood(g, (.10 + .05 * u.grill) * (this.cookOK + this.serveOK - 1) - .12 * (this.ratio('meal') - 1), 'grill'); } if (u.permit && R() < .75) { const c = u.permit > 1 && R() < .5; this.pay(g, 'drink', c ? S.price.cocktail : S.price.beer, g.n, .24, c ? 'cocktail' : 'beer'); } }
  judgeRange(g) {
    const S = this.S, u = S.up, sg = SEG.find(s => s.id === g.seg), f = sg.fussy, r = this.ratio(g.b), t = this.today; let q = 0; const add = (d, w) => { q += d; this.mood(g, d, w); };
    add((([-.10, .04, .08, .12][u.mats || 0])) * (.6 + f), 'mats'); add([-.05, .05, .09, .12, .15][u.targets || 0] * (.6 + f * .8), 'targets'); add([-.06, .03, .07, .10][u.balls || 0] * (.5 + f), 'ballq'); add([-.04, .05, .13][u.comfort || 0] * (.6 + f), 'comfort'); add([-.05, .04, .08][u.field || 0] * (.3 + .7 * S.cond), 'turf'); if (g.tr) add(.12, 'tracer'); if (u.garden) add(.02 * u.garden, 'garden'); if (u.club) add(.02 * u.club, 'club');
    const c = this.comfort(); if (c < .85) add(-(1 - c) * .35, this.raining() ? 'rain' : S.wx.k === 'hot' ? 'heat' : 'cold'); else if (this.raining()) add(.08, 'dry'); if (!g.member) add(clamp((1.0 - r / g.w) * .38, -.3, .16), r > g.w ? 'dear' : 'value'); if (!u.club && sg.id === 'exec') add(-.1, 'club'); if (S.staff.hand < 1) add(-.06, 'tidy');
  }
  judgeGolf(g) { const S = this.S, u = S.up, r = this.ratio(this.weekend() ? 'greenwe' : 'green'); this.mood(g, .02 + .10 * (u.turf || 0) * S.cond + (S.cond < .6 ? -.25 : 0), S.cond < .6 ? 'rough' : 'course'); this.mood(g, .05 * (u.beauty || 0), 'beauty'); if (!g.member) this.mood(g, clamp((1 - r / g.w) * .4, -.32, .16), r > g.w ? 'dear' : 'value'); if (this.raining()) this.mood(g, -.1, 'rain'); if (g.gp && !S.staff.marshal && this.G.filter(x => x.gp >= 0).length > this.holes * 1.2) this.mood(g, -.08, 'slow'); }
  left(g) { const S = this.S; if (g.k === 'guest') return; const st = 1 + 4 * g.sat, t = this.today; t.sat += st; t.n++; { const i = SEG.findIndex(s => s.id === g.seg); S.now.f[i] += st; S.now.fn[i]++; } S.rating = clamp(S.rating + (clamp(st + .35, 1, 5) - S.rating) * .012, 1, 5); this.reviewed?.(g, st); }
  // ---------- the clock
  // what is on the shelves depends on the stock you have bought, wherever the shop is
  shelf() { const u = this.S.up, s = u.stock || 0, W = [1, s ? 1 : .35, s > 1 ? 1.3 : 0, s > 2 && u.shop > 1 ? .5 : 0, s > 3 && u.shop > 2 ? .35 : 0, u.shop > 3 ? .22 : 0]; return W.map((w, i) => [LINES[i], w]); }
  sell(g, rich = 1, n = 1) { const S = this.S, L = this.shelf(); let r = R() * L.reduce((a, x) => a + x[1] * (x[0][2] > 30 ? rich : 1), 0), l = L[0][0]; for (const [x, w] of L) if ((r -= w * (x[2] > 30 ? rich : 1)) < 0) { l = x; break; } const m = (g?.m || 1) * n, base = l[2] * rnd(.7, 1.35), v = Math.round(base * (1 + S.price.shop / 100) * m), c = Math.round(base * m); if (g) this.spent(g, v); this.tally(l[0], Math.round(m), v, c); this.earn('shop', v, g ? [g.pos.x, 2.6, g.pos.z] : undefined); this.spend('goods', c); return v; }
  sample(d) { // how full the place is, by the hour
    const S = this.S, u = S.up, N = S.now, h = clamp(Math.floor(this.hour()) - 6, 0, N.ho.length - 1), k = d / HOUR; let b = 0; for (const i of this.openB) if (this.bay[i]) b++; N.ho[h] += b * k; N.hc[h] += this.openB.length * k; if (this.holes) { N.co += Math.min(this.holes, this.G.filter(x => x.gp >= 0).length) * k; N.cc += this.holes * k; } const tb = u.grill ? [0, 6, 11, 15][u.grill] : u.bar ? 4 : 0; if (tb) { N.to += this.tables.filter(x => x).length * k; N.tc += tb * k; } const L = spaces(u); N.lo += Math.min(L, this.lot.filter(x => x).length) * k; N.lc += L * k;
  }
  update(dt) {
    const S = this.S; if (this.night > 0) { this.night -= dt; if (this.night <= 0) this.morning(); return; }
    while (dt > 0) { const d = Math.min(dt, .2); dt -= d; this.tick(d); if (this.night > 0) return; }
  }
  tick(d) {
    const S = this.S; S.t += d; if (S.t < this.closeT) { this.spawn(d); this.oc += d; if (this.oc >= .8) { this.sample(this.oc); this.oc = 0; } } this.teeT -= d; this.partyTick?.(d);
    this.sv = (this.sv || 0) + d * this.servers; let i = 0; while (this.sv >= this.serveT) { const g = this.queue.find(x => !x.served); if (!g) { this.sv = Math.min(this.sv, this.serveT); break; } g.served = 1; this.sv -= this.serveT; if (++i > 9) break; }
    const p = Math.min(S.field, this.pick * d * (this.raining() ? .8 : 1)); S.field -= p; S.stock += p;
    for (let j = this.G.length - 1; j >= 0; j--) if (!this.step(this.G[j], d)) this.G.splice(j, 1);
    if (!S.flags.full && this.openB.every(b => this.bay[b])) { S.flags.full = 1; this.check?.(); }
    if (S.t >= this.closeT + 4 && !this.G.some(g => g.lot >= 0 || g.car.st === 'none' || g.gp >= 0 && g.gp < g.nh) || S.t > this.closeT + 16 && !this.G.some(g => g.gp >= 0 && g.gp < g.nh || g.bay != null) || S.t > this.closeT + 36) this.close();
  }
  close() { // lights out: settle the day
    const S = this.S, u = S.up; for (const g of this.G) if (g.lot >= 0) this.lot[g.lot] = null; this.G.length = 0; this.bay.fill(null); this.lot.fill(null); this.tables.fill(null); this.putts.fill(null); this.chips.fill(null); this.les = [null, null]; this.queue.length = 0; this.acc = {}; this.reserved = 0;
    this.spend('wages', STAFF.reduce((a, s) => a + s.wage * (S.staff[s.id] || 0), 0)); this.spend('coach', S.coaches.reduce((a, c) => a + COACHES.find(x => x.id === c).wage, 0)); this.spend('upkeep', Math.round(upkeep(u))); this.spend('lease', 165 + (u.lights ? 20 : 0)); this.spend('interest', Math.round(this.interest())); this.spend('mkt', MEDIA.reduce((a, m) => a + m.cost[S.media[m.id] || 0], 0));
    S.cond = clamp(S.cond + (this.groundsOK - S.cond) * .2 - (S.wx.k === 'hot' && !(u.turf || u.field) ? .02 : 0), .15, 1); const all = S.stock + S.field, night = S.staff.hand || u.picker > 2 ? .97 : .6; S.stock += S.field * night; S.field *= 1 - night;
    this.members(); this.closeStory?.(); this.instalments(); S.now.x = running(S, upkeepOf); S.now.x.lesson = (S.now.x.lesson || 0) + S.coaches.reduce((a, c) => a + COACHES.find(x => x.id === c).wage, 0); S.now.x.house = (S.now.x.house || 0) + 165 + (u.lights ? 20 : 0) + Math.round(this.interest()) + MEDIA.reduce((a, m) => a + m.cost[S.media[m.id] || 0], 0) - Math.round(S.book.fix || 0); const { i, o, net } = this.income(), T = this.today, rep = { day: S.day, wd: this.wd(), in: Math.round(i), out: Math.round(o), net: Math.round(net), book: S.book, guests: T.heads, lost: T.lost * 3, price: T.price, noBalls: T.noBalls, rating: S.rating, sat: T.n ? T.sat / T.n : 0, wx: S.wx.k, golf: T.golf }; S.last = rep; S.hist.push({ day: S.day, net: rep.net, in: rep.in, cash: Math.round(S.cash), r: +S.rating.toFixed(2), p: +this.standing.toFixed(1) }); if (S.hist.length > 120) S.hist.shift(); S.log.push(record(S, S.now, { i, o, net }, T)); keep(S.log); this.week = this.week || []; this.week.push(rep); if (this.week.length > 7) this.week.shift();
    S.buzz *= .8; if (S.promo && --S.promo.left <= 0) S.promo = null; for (const k in S.cool) if (--S.cool[k] <= 0) delete S.cool[k]; if (S.rival.war > 0) S.rival.war--; this.night = 3.2; this.on('dayend', rep); this.check?.();
  }
  members() {
    const S = this.S, u = S.up, p = this.standing, cap = this.memberCap(), av = this.memberTiers(), rt = clamp((S.rating - 2.2) / 2.2, .05, 1.1); let want = 0; const goal = av.map((a, i) => { if (!a) return 0; const pool = [70 + p * 2, 50 + p * 2.4, 40 + p * 3.4, 30 + p * 6][i], up = av.slice(i + 1).some(x => x) ? .75 : 1; return pool * up * rt * this.want(this.ratio('m' + i) * .97, 1.02) * (S.promo?.members ? 1.4 : 1) * (1 + (u.locker || 0) * .12 * (i > 1 ? 1 : .3)); }); want = goal.reduce((a, b) => a + b, 0); const k = want > cap ? cap / want : 1; S.wait = Math.max(0, Math.round(want - cap));
    let due = 0; S.mem = S.mem.map((m, i) => { const g = goal[i] * k, d = g - m, n = m + (d > 0 ? Math.max(Math.min(d, .5), d * .06) : d * .10); return n < .5 && !g ? 0 : n; }); S.mem.forEach((m, i) => { const v = Math.floor(m) * S.price['m' + i] / 30; due += v; if (v) this.tally('m' + i, Math.floor(m), v); }); this.earn('members', Math.round(due));
  }
  memberTiers() { return [0, 1, 2, 3].map(i => !!GM['m' + i].need(this.S.up, this.S)); } memberCap() { return allBays(this.S.up) * 8 + this.holes * 22 + (this.S.up.locker || 0) * 60; }
  morning() { const S = this.S; S.day++; S.t = 0; this.night = 0; S.book = {}; S.now = blank(S.day); S.wx = S.fc.shift(); S.fc.push(this.forecast(S.day + 5)); this.today = { lost: 0, price: 0, noBalls: 0, wait: 0, sat: 0, n: 0, golf: 0, dine: 0, heads: 0 }; this.tm = {}; for (const b of S.build.slice()) if (--b.d <= 0) { S.build.splice(S.build.indexOf(b), 1); this.finish(b.id); } this.recalc(); this.D = null; if (this.mgr) this.priceAll(); this.dawn?.(); this.D = this.demand(); this.on('morning'); }
  // while the app is closed the general manager keeps the doors open: one real hour is about two trading days
  away(ms) { const S = this.S, h = Math.min(10, ms / 3.6e6); if (!S.staff.manager || h < .1) return null; const v = Math.round(Math.max(0, this.avgNet()) * h * 1.6); if (v < 50) return null; S.cash += v; return { h, v, full: ms / 3.6e6 > 10 }; }
}
