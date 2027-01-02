// Homes round the club: winding lanes, a hundred and ten lots, a housing market, dues, and the people who move in.
import { LOTS as PLAN } from './lanes.js';
const R = Math.random, rnd = (a, b) => a + R() * (b - a), clamp = (v, a, b) => v < a ? a : v > b ? b : v, $ = v => '$' + Math.round(v).toLocaleString('en-US'), lv = (u, k) => u[k] || 0, pick = a => a[R() * a.length | 0];
// ---------- the streets, in the order they are opened. Where they run is in lanes.js; see: what the view does to the price, by lot
const arc = (k, a, b) => Array.from({ length: k }, (_, i) => a + (b - a) * Math.sin((i + .5) / k * Math.PI));
export const PHASES = [
  { n: 'Fairway Lane', s: 'golf side', d: 'Gardens that run down to the first hole.', see: [1, 1.02, 1.08, 1.16, 1.22, 1.24, 1.2] },
  { n: 'Fairway Lane', s: 'wood side', even: 1, d: 'Quiet lots under the trees, facing the lane.', see: [.96, .96, .98, 1, 1, 1.02, 1.04] },
  { n: 'Heron Lane', s: 'golf side', d: 'The tenth fairway at the bottom of every garden.', see: [1.02, 1.06, 1.16, 1.24, 1.26, 1.24, 1.18] },
  { n: 'Heron Lane', s: 'the manor lots', even: 1, big: 1, d: 'An acre each, for people who arrive by helicopter.', see: [1.05, 1.08, 1.1, 1.12, 1.15, 1.2] },
  { n: 'Kingfisher Way', s: 'the north-east corner', d: 'The bend in the lane looks out over the second green and its pond.', see: [...arc(5, 1.06, 1.18), ...arc(5, .96, 1.02)] },
  { n: 'Larch Drive', s: 'the east side', d: 'One side has the long third hole at the end of the garden.', see: [...arc(6, 1.1, 1.24), ...arc(5, .96, 1.02)] },
  { n: 'Orchard Bend', s: 'the south-east corner', d: 'The lane swings through an old orchard behind the fourth green.', see: [...arc(6, 1.08, 1.2), ...arc(4, .97, 1.02)] },
  { n: 'Long Meadow', s: 'the south side', d: 'The longest lane on the estate, along the back of the fifth.', see: [...arc(8, 1.06, 1.16), ...arc(7, .96, 1.04)] },
  { n: 'Curlew Lane', s: 'the south-west', d: 'Behind the island green. People hear the splash and then the sigh.', see: [...arc(8, 1.1, 1.26), ...arc(7, .97, 1.04)] },
  { n: 'Partridge Way', s: 'the west side', d: 'Morning sun over the thirteenth, evening sun on the porch.', see: [...arc(6, 1.1, 1.22), ...arc(5, .97, 1.03)] },
  { n: 'Mill Lane', s: 'the north-west corner', big: 1, d: 'The largest lots of all, round a quiet corner above the eleventh.', see: [...arc(6, 1.12, 1.28), ...arc(5, 1.02, 1.1)] }];
export const LOTS = PLAN.map(l => { const q = PHASES[l.ph], k = l.ph < 4 ? q.even ? 2 * l.i + 2 : 2 * l.i + 1 : l.g > 0 ? 2 * l.j + 1 : 2 * l.j + 2; return { ...l, no: k, see: q.see[l.i], street: q.n, big: q.big }; });
export const lotsOf = ph => LOTS.filter(l => l.ph === ph), phases = u => Math.min(PHASES.length, lv(u, 'homes'));
// what may be built: building cost, value on an average lot, how easily it sells, days to build
export const HST = [
  { id: 'lot', n: 'Bare lot', d: 'They build it themselves', c: 9000, v: 138000, a: 1.5, b: 9 }, { id: 'cott', n: 'Cottage', d: 'Two bedrooms and a porch', c: 336000, v: 432000, a: 1.15, b: 5 },
  { id: 'villa', n: 'Villa', d: 'Four bedrooms, double garage', c: 634000, v: 785000, a: .85, b: 7 }, { id: 'manor', n: 'Manor', d: 'A country house with a pool', c: 1620000, v: 1880000, a: .55, b: 10 }];
export const canBuild = ph => PHASES[ph].big ? [0, 2, 3] : [0, 1, 2], HMIN = 70, HMAX = 160;
export const KIN = ['Okafors', 'Hendersons', 'Nakamuras', 'Delacroix', 'Ferreiras', 'Lindqvists', 'Brennans', 'Castellanos', 'Abernathys', 'Kowalskis', 'Singhs', 'Whitfields', 'Moreaus', 'Adeyemis', 'Thornburys', 'Vasquezes', 'Chens', 'Galloways', 'Petrovs', 'Ashcrofts', 'Mendozas', 'Haddads', 'Fitzgeralds', 'Parks', 'Oyelarans', 'Carlisles', 'Rossis', 'Montagues', 'Tanakas', 'Blackwoods', 'Nguyens', 'Sinclairs', 'Dufresnes', 'Mbekis', 'Winslows', 'Andersons', 'Patels', 'Hawthornes', 'Youngs', 'Reyes', 'Marchettis', 'Ogunleyes', 'Lockwoods', 'Yamamotos', 'Caruanas', 'Pembertons', 'Osorios', 'Falkenbergs', 'Dhillons', 'Averys', 'Kowalczyks', 'Mwangis', 'Stantons', 'Bianchis', 'Larssons', 'Achterbergs', 'Quinns', 'Navarros', 'Holloways', 'Takahashis', 'Sorensens', 'Barreras', 'Egertons', 'Banerjees', 'Prescotts', 'Duartes', 'Kimuras', 'Radcliffes', 'Ivanovs', 'Penningtons', 'Salazars', 'Mercers', 'Okonkwos', 'Vandermeers', 'Hales', 'Morettis', 'Chowdhurys', 'Ellisons', 'Guerreros', 'Lindens', 'Farrells', 'Sugimotos', 'Baptistes', 'Crawleys', 'Nwosus', 'Harringtons', 'Delgados', 'Petersens', 'Wadsworths', 'Romeros', 'Kaplans', 'Trevinos', 'Ashworths', 'Liangs', 'Beaumonts', 'Oduyas', 'Gallaghers', 'Santanas', 'Wexlers', 'Kristensens', 'Bhatts', 'Colliers', 'Figueroas', 'Maddoxes', 'Novaks', 'Tremblays', 'Ibrahims', 'Waverlys', 'Espinozas', 'Hargreaves', 'Rinaldis', 'Sokolovs', 'Thackerays', 'Yangs', 'Bellamys', 'Kellers', 'Mirandas', 'Norwoods', 'Obis', 'Sterlings'];
const WHY = ['They want to walk to the first tee.', 'They came for a bucket of balls and stayed for lunch.', 'Two children, one dog, four sets of clubs.', 'They are leaving the city for good.', 'They have been members since the second week.', 'They asked about the kitchen twice and the golf nine times.', 'They saw the finish on television and rang the next morning.', 'Retired on Friday, moving in as soon as it has a roof.'];
const first = (q, i) => ({ st: q.big ? 3 : i < 2 ? 1 : 2, lv: 100, on: 1 }); export const blank = () => ({ mk: 1, mv: 0, h: [], dues: 0, hap: 72, L: {}, P: PHASES.map(first), sold: 0, rev: 0, log: [] });

export function homes(sim) {
  const S = sim.S, u = () => S.up, H = () => S.homes, note = (icon, title, txt, link = 'homes') => sim.on('note', { icon, title, txt, link }); S.homes ||= blank(); PHASES.forEach((q, i) => { S.homes.P[i] ||= first(q, i); }); /* a club from before the new lanes */
  Object.assign(sim, {
    hsOpen(ph) { return lotsOf(ph).filter(l => !H().L[l.id]); }, hsHomes() { return Object.values(H().L).filter(h => h.s > 1).length; },
    hsDuesFair() { const q = u(); return Math.round((5200 + 150 * this.standing + 1500 * lv(q, 'beauty') + 1400 * lv(q, 'spa') + 1300 * lv(q, 'lounge') + 900 * lv(q, 'turf') + (q.night ? 1500 : 0)) / 100) * 100; },
    hsDues() { return H().dues || (H().dues = this.hsDuesFair()); },
    hsFair(l, st) { // what one home is worth this evening
      const q = this.std?.().v || 0, d = clamp((this.hsDues() / this.hsDuesFair() - 1) * .09, -.05, .2); return HST[st].v * l.see * (.72 + .56 * this.standing / 100) * (.88 + .26 * q / 100) * (.91 + .18 * H().hap / 100) * (1 - d) * H().mk;
    },
    hsAsk(l, ph = l.ph) { const P = H().P[ph]; return Math.round(this.hsFair(l, P.st) * P.lv / 100 / 500) * 500; },
    hsPace(ph) { // chance of a sale on any one evening. Only so many families are looking, so many lanes on sale at once share them
      let t = 0; const n = phases(u()); for (let i = 0; i < n; i++) t += this.hsKeen(i); return this.hsKeen(ph) * Math.min(1, 1.2 / (t || 1));
    },
    hsKeen(ph) {
      const P = H().P[ph], n = this.hsOpen(ph).length; if (!n || !P.on) return 0; const r = P.lv / 100; return clamp(.215 * Math.sqrt(lotsOf(ph).length / 7) * HST[P.st].a * (.5 + this.standing / 130) * H().mk ** 2 * this.want(r, 1) / this.want(1, 1) * (1 + S.buzz / 260) * (n < 3 ? .8 : 1), 0, .85);
    },
    hsSet(ph, o) { Object.assign(H().P[ph], o); H().P[ph].lv = clamp(Math.round(H().P[ph].lv), HMIN, HMAX); this.on('change'); },
    hsWord(m = H().mk) { return m > 1.15 ? 'A sellers’ market' : m > 1.05 ? 'Buyers are keen' : m > .95 ? 'A steady market' : m > .86 ? 'Buyers are careful' : 'A quiet market'; },
    hsSell(l, free) {
      const P = H().P[l.ph], st = P.st, T = HST[st], v = this.hsAsk(l), used = new Set(Object.values(H().L).map(h => h.n)), n = pick(KIN.filter(k => !used.has(k))) || 'Newcomers', bare = !st; const look = bare ? (l.big ? (R() < .5 ? 3 : 2) : R() < .6 ? 1 : 2) : st;
      H().L[l.id] = { s: 1, st: look, v: (l.i + l.ph) % 2, d: T.b + (R() < .4 ? 1 : 0), t: T.b + 1, n, p: v, day: S.day, bare: bare ? 1 : 0 }; H().sold++; H().rev += v; this.earn('homes', v, [l.x, 3, l.z]); this.spend('works', T.c); this.tally('hs_' + T.id, 1, v, T.c); H().log.unshift({ id: l.id, n, p: v, c: T.c, st, d: S.day }); H().log.length = Math.min(40, H().log.length);
      this.sfxHome = 1; note('homes', `${l.no} ${l.street} is sold`, `The ${n} paid ${$(v)}. ${pick(WHY)}`); if (R() < .4) this.post('The Valley Ledger', `${bare ? 'A lot' : 'A ' + T.n.toLowerCase()} beside the ${S.name} fairways has sold for ${$(v)}.`, 'news', 3); this.on('homes'); return v;
    },
    hsNight() {
      const q = H(), n = phases(u()); q.mv = clamp(q.mv * .88 + rnd(-.0085, .0085) + (1 - q.mk) * .006 + [.0012, .0005, -.0004, -.0013][this.season()], -.03, .03); q.mk = clamp(q.mk + q.mv, .74, 1.32); q.h.push(+q.mk.toFixed(3)); if (q.h.length > 84) q.h.shift(); if (!n) return;
      const go = Array.from({ length: n }, (_, ph) => this.hsPace(ph)); for (let ph = 0; ph < n; ph++) if (R() < go[ph]) { const o = this.hsOpen(ph); this.hsSell(o[Math.min(o.length - 1, R() * R() * o.length * 1.4 | 0)]); }
      const k = this.hsHomes(); if (k) { const t = clamp(74 + (S.rating - 4.2) * 26 + clamp((this.hsDuesFair() / this.hsDues() - 1) * 55, -48, 20) + (S.cond - .8) * 24, 4, 100); q.hap += (t - q.hap) * .09; if ((S.day - 1) % 28 === 27) { const v = Math.round(k * this.hsDues() / 4); this.earn('homes', v); this.tally('hs_dues', k, v); note('homes', 'Dues are in', `${k} ${k > 1 ? 'households' : 'household'} paid ${$(v)} for the season.`); }
        if (R() < k * .0016 * q.mk) { const L = Object.entries(q.L).filter(([, h]) => h.s > 1 && S.day - h.day > 40); if (L.length) { const [id, h] = pick(L), l = LOTS[id], v = Math.round(this.hsFair(l, h.st) / 500) * 500, f = Math.round(v * .03), was = h.n, used = new Set(Object.values(q.L).map(x => x.n)); h.n = pick(KIN.filter(x => !used.has(x))) || h.n; const up = v / h.p - 1; h.p = v; h.day = S.day; this.earn('homes', f); this.tally('hs_fee', 1, f); note('homes', `${l.no} ${l.street} has changed hands`, `The ${was} sold to the ${h.n} for ${$(v)}. Your three per cent is ${$(f)}.`); if (up > .1) this.post('The ' + was, `Sold our place at ${S.name} for ${Math.round(up * 100)} per cent more than we paid. We will miss the 7 AM mowers.`, 'good', 3); } }
        if (R() < .05 + k * .004) { const h = pick(Object.values(q.L).filter(x => x.s > 1)), w = 'The ' + h.n; if (q.hap < 42) this.post(w, pick(this.hsDues() > this.hsDuesFair() * 1.2 ? [`${$(this.hsDues())} a year in dues, and for what exactly?`, 'Residents’ meeting on Thursday. Subject: the dues. Bring a chair.'] : ['We bought a view of a fairway. Could somebody please mow it?', 'Thinking of selling. The club is not what we were promised.']), 'bad', 3); else if (q.hap > 74) this.post(w, pick(['Coffee on the terrace, mist on the fairway. We are never moving.', 'Found two balls in the roses this morning. We keep a jar.', 'Our youngest walks to the junior clinic in slippers.', 'The whole lane came over for supper. Somebody brought a putter.']), 'good', 2); } }
    },
    hsMorning() { let b = 0; for (const [id, h] of Object.entries(H().L)) if (h.s === 1) { const half = h.d > h.t / 2; if (--h.d <= 0) { h.s = 2; b = 1; const l = LOTS[id]; note('homes', `Welcome to ${l.no} ${l.street}`, `The ${h.n} have moved in.`); this.post('The ' + h.n, `Boxes everywhere, and a tee time at nine. Hello, ${S.name}!`, 'good', 4); } else if (half !== h.d > h.t / 2) b = 1; } if (b) { this.on('homes'); for (let ph = 0; ph < PHASES.length; ph++) if (lotsOf(ph).every(l => H().L[l.id]?.s > 1)) this.win('street'); } },
    homePull() { const k = this.hsHomes(); return 1 + Math.min(k, 27) * .003 + Math.max(0, k - 27) * .0008; }
  });
}
