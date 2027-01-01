// More than one club: the land by the sea and in the city, what to build on it first, and who keeps the other places running while you are away.
import { DAY, costOf, tableOf, setData, GOODS, STAFF } from './data.js';
import { setSite } from './places.js';
import { setStory, GOALS } from './story.js';
import { sum, record, blank, keep, ownNet } from './stats.js';
import { fresh } from './sim.js';
const R = Math.random, rnd = (a, b) => a + R() * (b - a), clamp = (v, a, b) => v < a ? a : v > b ? b : v, $ = v => '$' + Math.round(v).toLocaleString('en-US');
export const PROPERTY = {
  home: { n: 'The valley', d: 'Where it all began.' },
  coast: { n: 'The coast', c: 2400000, def: 'Saltmarsh Cove', d: 'Eleven acres of headland and beach, an old pier and a lighthouse nobody has lit for forty years. No room for a course. But from the sea wall you could hit golf balls straight out over the water.' },
  city: { n: 'The city', c: 3600000, def: 'Tanner Street', d: 'An old nine-hole course that the city grew up around and never built on, with forty-storey neighbours and a metro station bricked up under the lawn. The rail yard next door comes with it, and it is just the right shape for a long, curved driving range.' }
};
// how big to start. Every one of them can still grow into the next
const U = { bays: 5, mats: 2, targets: 2, balls: 2, picker: 2, kiosk: 1, comfort: 1, roof: 2, field: 1, lights: 1, tracer: 1, club: 1, vend: 2, snack: 2, coffee: 1, permit: 1, shop: 2, stock: 2, rental: 2, park: 2, garden: 1, gate: 1, lesson: 1, putt: 1, punch: 1 };
export const STARTS = [ // by the sea, then in the city
  { id: 'shack', n: 'The beach shack', d: 'Six open bays on the sea wall, a hut and a gravel car park. You do the rest.', see: ['6 bays', 'Buoys to aim at'], days: 1, site: 'coast', up: { mats: 1, targets: 1, balls: 1, vend: 1 }, staff: { hand: 1 }, rate: 3.5, est: [4400, 900] },
  { id: 'boat', n: 'The boathouse', d: 'A proper range from the first morning: covered bays, floodlights, tracers, floating greens and a shingled clubhouse.', see: ['16 covered bays', 'Floating greens', 'Clubhouse, snack bar and shop'], days: 2, up: U, staff: { hand: 2, desk: 2, grounds: 1, cook: 1, server: 1, clerk: 1 }, rate: 3.8, est: [30000, 3000] },
  { id: 'pier', n: 'The pier club', d: 'Two floors over the water, a restaurant and a bar out on the pier, huts on the beach and a glass elevator.', see: ['32 bays on two floors', 'Pier Room and bar', 'Beach huts and fire pits'], days: 3, up: { ...U, mats: 3, targets: 3, balls: 3, picker: 3, kiosk: 2, comfort: 2, field: 2, tracer: 2, games: 1, floor: 2, lift: 2, skybar: 1, grill: 2, bar: 1, permit: 2, fire: 1, snack: 2, stock: 3, shop: 3, garden: 2, gate: 2, park: 4, valet: 1, locker: 1, chip: 1, lesson: 2, beach: 1 }, staff: { hand: 3, desk: 3, grounds: 2, cook: 2, server: 4, clerk: 1, manager: 1 }, rate: 4, est: [84000, 7600] },
  { id: 'flag', n: 'The flagship', d: 'Three floors over the sea, private suites, a grand pavilion, a marina and the lighthouse open again. The talk of the coast before the ribbon is cut.', see: ['59 bays and two suites', 'Grand pavilion', 'Marina, cruises and lighthouse'], days: 5, up: { ...U, bays: 7, mats: 3, targets: 4, balls: 3, picker: 5, kiosk: 2, comfort: 2, field: 2, tracer: 2, games: 1, floor: 3, lift: 2, skybar: 2, suite: 1, club: 3, grill: 2, bar: 1, permit: 2, fire: 1, coffee: 2, stock: 3, shop: 3, garden: 3, gate: 2, park: 5, valet: 2, locker: 1, chip: 1, putt: 2, lesson: 2, punch: 2, rental: 3, beach: 2, marina: 1, cruise: 1, light: 1 }, staff: { hand: 4, desk: 5, grounds: 3, cook: 4, server: 6, clerk: 2, manager: 1 }, rate: 4.2, est: [140000, 14000] },
  { id: 'corner', site: 'city', n: 'The pop-up', d: 'Six open bays on the curve, a hut, and an old taxi sixty yards out. The office towers can already see it.', see: ['6 bays on the curve', 'An old taxi to hit'], days: 1, up: { mats: 1, targets: 1, balls: 1, vend: 1, junk: 1 }, staff: { hand: 1 }, rate: 3.5, est: [3400, 800] },
  { id: 'yard', site: 'city', n: 'The neighbourhood range', d: 'Covered bays, tall lamps, tracers and the old clubhouse dusted off, with a taco truck and nine holes of Skyline Mini Golf.', see: ['16 covered bays', 'Skyline Mini Golf, nine holes', 'Food truck, taxi, van and ice-cream truck'], days: 2, up: { ...U, junk: 2, garden: 1, mini: 1, trucks: 1 }, staff: { hand: 2, desk: 2, grounds: 1, cook: 1, server: 1, clerk: 1 }, rate: 3.8, est: [22000, 2000] },
  { id: 'social', site: 'city', n: 'The social club', d: 'Two floors on the curve, dartboards to aim at, the food hall, a big screen on the lawn and the metro station open again.', see: ['32 bays on two floors', 'The Foundry food hall and the big screen', 'Full eighteen of mini golf, metro station'], days: 4, up: { ...U, mats: 3, targets: 3, balls: 3, picker: 3, kiosk: 2, comfort: 2, field: 2, tracer: 2, games: 1, floor: 2, lift: 2, skybar: 1, grill: 1, bar: 1, permit: 2, fire: 1, stock: 3, shop: 3, garden: 2, gate: 2, park: 3, valet: 1, locker: 1, lesson: 2, junk: 3, mini: 2, trucks: 2, screen: 1, hall: 1, metro: 1 }, staff: { hand: 3, desk: 3, grounds: 2, cook: 2, server: 5, clerk: 1, manager: 1 }, rate: 4, est: [90000, 5600] },
  { id: 'skyline', site: 'city', n: 'The skyline flagship', d: 'Three floors, private suites, a hotel by the gate, the brewery, all nine old holes, and a piano hanging from a crane. They will run special trains.', see: ['59 bays and two suites', 'Hotel, metro and brewery', 'Nine holes, a bus and a piano'], days: 6, up: { ...U, bays: 7, mats: 3, targets: 4, balls: 3, picker: 5, kiosk: 2, comfort: 2, field: 2, tracer: 2, games: 2, floor: 3, lift: 2, skybar: 2, suite: 1, club: 3, grill: 2, bar: 1, permit: 2, fire: 2, coffee: 2, stock: 3, shop: 3, garden: 3, gate: 2, park: 4, valet: 2, locker: 1, chip: 1, putt: 2, lesson: 2, punch: 2, rental: 3, junk: 4, mini: 3, trucks: 3, screen: 2, hall: 2, metro: 2, stay: 1, holes: 3, turf: 1 }, staff: { hand: 4, desk: 5, grounds: 5, cook: 4, server: 6, clerk: 2, marshal: 1, manager: 1 }, rate: 4.2, est: [215000, 9500] }
]; for (const v of STARTS) v.site ||= 'coast'; export const startsAt = id => STARTS.filter(v => v.site === id), TO_BUY = ['coast']; // the city joins this list when it is ready
const memo = {}; // what each start is worth, bought piece by piece, less a builder's discount
export function startCost(v) { if (memo[v.id]) return memo[v.id]; const M = tableOf(v.site).UPM, u = {}; let c = 0; for (const id of ['bays', 'floor', ...Object.keys(v.up).filter(k => k !== 'bays' && k !== 'floor')]) for (let l = 0; l < (v.up[id] || 0); l++) { c += costOf(id, u, l, M); u[id] = l + 1; } return memo[v.id] = Math.round((c * .9 + 60000) / 10000) * 10000; }
const others = S => Object.values(S.co?.o || {});
export const owns = (S, id) => (S.site || 'home') === id || !!S.co?.o[id] || S.co?.f?.site === id, forSale = S => TO_BUY.filter(id => !owns(S, id)); // what you have, and what is still on the market
// owners sell to an established club, and builders work on one place at a time
export const canBuyLand = (S, id = 'coast') => !owns(S, id) && !S.co?.f && ([S, ...others(S)].some(F => !F.site && (F.up.holes || 0) >= 3 || (F.up.floor || 0) >= 2) || S.cash >= (id === 'city' ? 4e6 : 2.5e6));
// read the right maps, price lists and people for the club you are standing in
export function useSite(S) { const s = S?.site || 'home'; setSite(s); setData(s); setStory(s); return s; }
const SHARED = ['cash', 'day', 't', 'loan', 'loan2', 'crest', 'brand', 'trophy', 'saved', 'src', 'co', 'wx', 'fc', 'ping'], siteOf = S => S.site || 'home', ICON = { coast: 'wave', city: 'city', home: 'land' }, WD = [.8, .84, .9, .96, 1.1, 1.24, 1.16];
// an ordinary day at a club, from its last week of books: nothing that only happens once, and no loan interest
function usual(S) {
  const L = (S.log || []).filter(r => r.k === 1 && !r.old && r.hg?.some(x => x)).slice(-7), n = L.length; if (!n) return null; const r = sum(L); for (const k in r) { const v = r[k]; if (k === 'd' || k === 'e') continue; if (typeof v === 'number') r[k] = v / n; else if (Array.isArray(v)) r[k] = v.map(x => x / n); else for (const j in v) v[j] = Array.isArray(v[j]) ? v[j].map(x => x / n) : v[j] / n; }
  for (const k in r.t) if (/^(t|ps|hs|co)_|^other$/.test(k)) delete r.t[k]; if (r.x.house) r.x.house = Math.max(0, r.x.house + (r.b.interest || 0)); const T = Object.values(r.t); r.i = T.reduce((a, v) => a + v[1], 0); r.o = T.reduce((a, v) => a + v[2], 0) + Object.values(r.x).reduce((a, v) => a + v, 0); for (const k of ['interest', 'tour', 'passes', 'homes', 'works', 'build', 'repay', 'co', 'other', 'purse']) delete r.b[k]; r.n = r.i - r.o; return r;
}
function guess(v, S) { const r = blank(S.day), [i, o] = v.est; r.i = i; r.t = { medium: [Math.round(i * .45 / 15), i * .45, 0], beer: [Math.round(i * .25 / 9), i * .25, i * .06], snack: [Math.round(i * .3 / 11), i * .3, i * .1] }; r.o = i * .16 + o; r.x = { range: o * .6, house: o * .4 }; r.n = r.i - r.o; r.g = Math.round(i / 34); return r; }
const part = (b, k, fixed = 1) => { // some share of a day: takings and goods shrink with it, wages do not
  const r = { ...b, t: {}, x: { ...b.x }, b: { ...b.b } }, goods = Object.values(b.t).reduce((a, v) => a + v[2], 0); for (const j in b.t) r.t[j] = b.t[j].map(v => v * k); for (const j of ['g', 'nw', 'co', 'to', 'lo']) r[j] = (b[j] || 0) * k; for (const j of ['s', 'p', 'hg', 'ho', 'f', 'fn', 'a', 'l', 'ev']) if (Array.isArray(b[j])) r[j] = b[j].map(v => v * k); for (const j in r.b) r.b[j] *= r.b[j] > 0 || j === 'goods' ? k : fixed; r.i = b.i * k; r.o = goods * k + Math.max(0, b.o - goods) * fixed; r.n = r.i - r.o; return r;
};
const whole = r => { const o = { ...r, i: Math.round(r.i), o: Math.round(r.o) }; o.n = o.i - o.o; for (const k of ['t', 'b', 'x']) { o[k] = {}; for (const j in r[k]) o[k][j] = Array.isArray(r[k][j]) ? r[k][j].map(Math.round) : Math.round(r[k][j]); } for (const k of ['s', 'p', 'hg', 'ho', 'f', 'fn', 'a', 'l', 'ev']) if (Array.isArray(r[k])) o[k] = r[k].map(v => Math.round(v * 10) / 10); o.g = Math.round(r.g); o.nw = Math.round(r.nw || 0); o.me = Math.round(r.me || 0); return o; };
// how well a place does without you
export const keeps = F => (F.staff?.manager ? .93 : .58) * (F.promo?.all ? 1 + F.promo.all : 1), baseNet = F => F.base ? F.base.i * keeps(F) - part(F.base, keeps(F)).o : 0;
export function company(sim) {
  const S = sim.S, note = (icon, title, txt, link) => sim.on('note', { icon, title, txt, link });
  Object.assign(sim, {
    site() { return siteOf(S); }, othersNet() { return others(S).reduce((a, F) => a + Math.max(0, baseNet(F)), 0); },
    // ---------- whose money is whose. The cash is one pot; what each club makes is counted for itself
    multi() { return !!S.co && Object.keys(S.co.o).length > 0; },
    so(F) { // what a club has made today without you, so far. The books there are only written up at night
      if (!F.base || S.day < (F.fd || 0)) return 0; const a = F.tz || 0, e = Math.max(a + 1, this.closeT); return part(F.base, keeps(F) * WD[this.wd()] * clamp(1 - a / DAY, 0, 1)).n * clamp((S.t - a) / (e - a), 0, 1);
    },
    today2() { // today so far: this club, and the whole company
      const b = S.book, own = this.income().net - (b.co || 0) - (b.interest || 0); if (!this.multi()) return { own: this.income().net, all: this.income().net }; let all = own + (b.interest || 0); if (this.night > 0) all += b.co || 0; for (const F of others(S)) { if (!(this.night > 0)) all += this.so(F); if (F.part?.d === S.day) all += ownNet(F.part); } return { own, all };
    },
    books(a, b) { // the same for a stretch of days: each club, the interest on the loans, and the sum
      const o = {}, me = siteOf(S); let int = 0, days = 0; for (const [id, F] of [[me, S], ...Object.entries(S.co?.o || {})]) { let n = 0, c = 0; for (const r of F.log || []) { const e = r.e ?? r.d, x = Math.min(b, e), y = Math.max(a, r.d); if (x < y || r.d >= S.day) continue; const k = (x - y + 1) / (e - r.d + 1); c += x - y + 1; n += ownNet(r) * k; int += (r.b?.interest || 0) * k; } o[id] = n; days = Math.max(days, c); }
      if (b >= S.day) { const q = this.night > 0; days++; o[me] += this.today2().own; int += S.book.interest || 0; for (const [id, F] of Object.entries(S.co?.o || {})) o[id] += (q ? S.now.t['co_' + id]?.[1] || 0 : this.so(F)) + (F.part?.d === S.day ? ownNet(F.part) : 0); } return { o, int, k: days, all: Object.values(o).reduce((a, v) => a + v, 0) + int };
    },
    // ---------- buying the land and the first buildings
    hurrySite(k = 1, pay) { const f = S.co?.f, n = f ? Math.min(k, f.d - 1) : 0; if (n < 1) return 0; const c = Math.round(startCost(STARTS.find(x => x.id === f.v)) / f.n * .5 * n / 1000) * 1000; if (!pay) return c; if (S.cash < c) return 0; S.cash -= c; S.book.build = (S.book.build || 0) - c; f.d -= n; this.on('change'); return c; },
    buySite(v, name) {
      const V = STARTS.find(x => x.id === v), P = PROPERTY[V.site], c = P.c + startCost(V); if (!canBuyLand(S, V.site) || S.cash < c) return false; S.cash -= c; S.book.build = (S.book.build || 0) - c; S.co ||= { o: {} }; S.co.f = { site: V.site, v, name: name || P.def, d: V.days, n: V.days }; this.on('change'); note(ICON[V.site], 'The deeds have arrived', `${S.co.f.name} opens in ${V.days} ${V.days > 1 ? 'days' : 'day'}.`, 'clubs'); return true;
    },
    found() { // the builders hand over the keys
      const f = S.co.f, V = STARTS.find(x => x.id === f.v), F = fresh(f.name); Object.assign(F, { site: f.site, up: { ...V.up }, rating: V.rate, buzz: 55, stock: [2400, 5000, 9000, 16000][V.up.balls || 0], field: 0, seen: { ...S.seen }, flags: { priced: 1, virgin: 1 }, rival: { p: 0, step: 99, mood: 0, war: 0, cup: 0 }, goal: 0, tz: 0, since: S.day }); const k = startsAt(f.site).indexOf(V); for (const s of STAFF) F.staff[s.id] = V.staff[s.id] || 0;
      F.coaches = V.up.lesson ? ['c1'] : []; F.media = !k ? {} : { social: k < 2 ? 1 : 2, search: k < 2 ? 1 : 2 }; for (const k of SHARED) delete F[k]; F.base = guess(V, S); F.fd = S.day; delete S.co.f; S.co.o[f.site] = F; this.win(f.site); this.on('founded', { site: f.site, name: f.name, v: f.v });
    },
    // ---------- each evening: what the other places made
    nightShift() {
      const told = k => [S, ...others(S)].some(F => F.flags?.[k]); if (canBuyLand(S, 'coast') && !told('sea')) { S.flags.sea = 1; note('wave', 'Land for sale by the sea', `Eleven acres, a beach and an old lighthouse. Room for ${S.co ? 'another' : 'a second'} club.`, 'clubs'); }
      else if (canBuyLand(S, 'city') && !told('town')) { S.flags.town = 1; note('city', 'An old course in the city', 'Nine forgotten holes among the towers, and a rail yard next door. They would like to sell.', 'clubs'); }
      if (!S.co) return; for (const [id, F] of Object.entries(S.co.o)) {
        const k = keeps(F) * WD[this.wd()] * rnd(.94, 1.06), fr = clamp(1 - (F.tz || 0) / DAY, 0, 1), open = S.day >= (F.fd || 0); if (!open || !F.base) continue; const r = part(F.base, k * fr), v = Math.round(r.n); this.earn('co', v); this.tally('co_' + id, 1, v);
        const p = F.part, w = p && p.d === S.day ? whole({ ...sum([p, r]), k: 1, r: F.rating, me: r.me }) : whole(r); w.d = w.e = S.day; w.r = F.rating; w.aw = 1; F.log = F.log || []; F.log.push(w); keep(F.log); F.hist.push({ day: S.day, net: w.n, in: w.i, cash: Math.round(S.cash), r: +F.rating.toFixed(2), p: F.std || 0, aw: 1 }); if (F.hist.length > 120) F.hist.shift(); F.last = { wd: this.wd(), day: S.day, net: w.n, in: w.i, out: w.o, guests: w.g, lost: 0, price: 0, noBalls: 0, rating: F.rating, sat: 0, golf: 0, wx: S.wx.k, book: {}, aw: 1 }; delete F.part; F.tz = 0; F.sum = (F.sum || 0) + v; if (F.promo?.all && --F.promo.left <= 0) F.promo = null; /* an idea that runs at every club */
        for (const b of F.build || []) if (b.d > 0 && --b.d === 0) note('build', `Finished at ${F.name}`, 'It will open when you are there to cut the ribbon.', 'clubs');
        const late = F.cal?.filter(c => c.day <= S.day + 1) || []; if (late.length) { const T = F.tour?.p; if (T && T.day <= S.day + 1) { T.day++; for (const c of F.cal) if (c.kind === 'tour') c.day++; } F.cal = F.cal.filter(c => c.kind !== 'event' || c.day > S.day); for (const c of F.cal) if (c.kind !== 'tour' && c.kind !== 'event' && c.day <= S.day + 1) c.day = S.day + 2; }
      }
      if (S.co.f && --S.co.f.d <= 0) this.found();
    },
    // ---------- going there
    cantGo(to) { const F = S.co?.o[to]; if (!F) return 'It is not open yet.'; if (this.night > 0) return 'The books are still open. Give it a moment.'; if (this.tourOn()) return 'You cannot leave in the middle of a championship.'; return ''; },
    leave(to) { // hand over the keys here, pick them up there. Returns the other club, ready to open
      if (this.cantGo(to)) return null; const from = siteOf(S), F = S.co.o[to], T = this.today; for (const e of this.runs || []) if (e.st < 2) { if (e.kind === 'event' || e.st === 1) { e.st = 2; this.finishParty(e); } else { e.st = 2; S.cal.push({ ...e, day: S.day + 2, st: 0, out: 0, bays: [] }); } } delete S.runs;
      const own = usual(S); S.part = S.t > 2 ? record(S, { ...S.now, x: {} }, this.income(), T) : null; if (S.part) for (const k in S.part.t) if (k.startsWith('co_')) { S.part.i -= S.part.t[k][1]; S.part.n = S.part.i - S.part.o; delete S.part.t[k]; } if (own) S.base = own; else if (!S.base) S.base = guess(STARTS[0], S); S.tz = S.t; S.std = +this.standing.toFixed(1); S.fd = 0; S.sum = 0; S.gone = S.day;
      const now = { d: S.day, t: S.t }, co = S.co; delete co.o[to]; const G = {}; for (const k in S) G[k] = S[k]; for (const k of SHARED) { F[k] = S[k]; delete G[k]; } delete G.now; G.book = {}; co.o[from] = G; F.co = co;
      // the part of today that has already happened there
      if (F.base && now.d >= (F.fd || 0) && !F.flags.virgin) { const k = keeps(F) * WD[this.wd()] * clamp((now.t - (F.tz || 0)) / DAY, 0, 1), r = part(F.base, k, 0); F.cash += r.n; F.now = blank(now.d); const p = F.part?.d === now.d ? sum([F.part, r]) : r, N = F.now; for (const j of ['t', 'hg', 'ho', 'hc', 's', 'p', 'f', 'fn', 'a', 'g', 'nw']) if (p[j] !== undefined) N[j] = p[j]; for (const j in N.t) N.t[j] = N.t[j].map(Math.round); N.g = Math.round(N.g || 0); N.nw = Math.round(N.nw || 0); N.hg = N.hg.map(Math.round); F.book = {}; for (const j in p.b) if (p.b[j]) F.book[j] = p.b[j]; }
      else { F.now = blank(now.d); F.book = {}; } F.back = { from, days: F.gone ? now.d - F.gone : 0, made: F.sum || 0 }; for (const k of ['part', 'tz', 'gone', 'sum', 'fd', 'std']) delete F[k]; return F;
    },
    arrive2() { // the first minute back at a club
      const b = S.back; delete S.back; if (!b) return null; const say = this.on; let homes = 0; if (S.flags.virgin) { delete S.flags.virgin; for (const g of GOODS) if (g.need(S.up, S)) S.price[g.id] = this.nice(g.id); this.recalc(); this.mgr && this.priceAll(); S.buzz = 85; S.gs = GOALS.map((g, i) => g.ok(S, this) ? i : -1).filter(i => i >= 0); while (S.gs.includes(S.goal)) S.goal++; return { ...b, first: 1 }; }
      this.opened((S.build || []).filter(x => x.d <= 0)); this.on = () => { }; const D = S.day, n0 = this.hsHomes?.() || 0; try { for (let d = Math.max(1, D - b.days); d < D; d++) { S.day = d; if (!S.site && S.homes) { this.hsNight(); S.day = d + 1; this.hsMorning(); S.day = d; } for (const P of Object.values(S.pass?.L || {})) if (this.passDay() === 27) P.h = Math.max(P.h || 0, 9); this.passes(); } } finally { S.day = D; this.on = say; } homes = (this.hsHomes?.() || 0) - n0; this.recalc(); return { ...b, homes };
    }
  });
}
