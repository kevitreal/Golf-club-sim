// What stands at the cliff club, by what has been built. p puts a model down: p(name, x, y, z, turn, scale).
import * as THREE from '../three.js';
import { footing, grass, edge, surf, marks, DEEP, CU, lotLawns } from './cliffs.js'; import { distances, reader, curve, PAVED } from './ground.js';
import { RESORT as R, WALKS4 } from '../sim/cliffways.js'; import { PLOTS, VILLAS4 } from '../sim/cliffplan.js';
const PI = Math.PI, rnd = (a, b = 0) => { const s = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return s - Math.floor(s); };
const at = (q, x, z) => { const c = Math.cos(q[2]), s = Math.sin(q[2]); return [q[0] + x * c + z * s, q[1] - x * s + z * c]; };
// ---------- the paving: walks, the drive and the courts, drawn as distances into a picture
const PX = -112, PZ = -232, PW = 896, PH = 1376, PD = new Uint8Array(PW * PH), ptex = new THREE.DataTexture(PD, PW, PH, THREE.RedFormat); ptex.magFilter = ptex.minFilter = THREE.LinearFilter; ptex.unpackAlignment = 1; let pkey = '';
export function paveCliff(u) {
  const B = [[-9.8, 9.8, -97, -67, 1.5], [-31, 31, -2, 17.5, 1]], E = [[...R.court.slice(0, 2), 16.5, 16.5], [47, 63, 6, 4.5]], C = WALKS4.filter(w => !w[2] || u[w[2]]).map(w => [curve(w[0]), w[1]]);
  if (u.pool) B.push([-18, 18, 21, 39, 2]); if (u.star) E.push([-46, 62, 13, 12]); for (const [x, z] of R.fires) E.push([x, z, 4.6, 4.6]); if (u.oyster) E.push([R.oyster[0], R.oyster[1], 6, 6]);
  const k = JSON.stringify([B, E, C.length]); PAVED.at = reader(PD, PW, PH, PX, PZ); CU.uPav.value = ptex; CU.uPv.value.set(PX, PZ, PW / 4, PH / 4); if (k === pkey) return; pkey = k; distances(PD, PW, PH, PX, PZ, B, E, C); ptex.needsUpdate = true;
}
const paved = (x, z) => { const i = Math.round((x - PX) * 4 - .5), j = Math.round((z - PZ) * 4 - .5); return i < 0 || j < 0 || i >= PW || j >= PH ? -4 : (PD[j * PW + i] / 255 - .5) * 8; };
const SKIN = { 1: ['cxCotA', 'cxCotB'], 2: ['cxFairA', 'cxFairB'], 3: ['cxEstA', 'cxEstB'] };
export function resort(S, u, p, hit = () => 0, lamp = () => 0, L = null, V = {}) {
  const g = (k, x, z, r = 0, s = 1, y = 0, c) => p(k, x, footing(x, z) + y, z, r, s, c), one = (k, q, y = 0, s = 1) => g(k, q[0], q[1], q[2] || 0, s, y), lv = k => u[k] || 0, [hx, hz] = R.hotel, hy = grass(hx, hz), ho = lv('hotel') || 1; if (L) paveCliff(u);
  // the hotel: first an inn on the cliff, then the great house with its wings
  if (ho < 2) p('cxInn', hx, hy, hz); else { p('cxMain', hx, hy, hz); p('cxTerrace', hx, hy, hz + 11.3); } if (ho > 2) p('cxWingE', hx + 17.5, hy, hz - 1.5, -.30); if (ho > 3) p('cxWingW', hx - 17.5, hy, hz - 1.5, .30); if (ho > 4) { p('cxTower', hx, hy, hz); p('cxGarden', hx, hy, hz + 11.4); }
  hit('hotel', hx, hz, 20); if (lv('pool')) { one('cxPool', R.pool); hit('pool', ...R.pool, 14); }
  // the way in
  if (lv('court')) one('cxFount', R.court); else { g('bed', 0, -50, 0, 2); } if (lv('court') > 1) one('cxGate', R.gate); hit('court', R.court[0], R.court[1], 11);
  for (let z = -104; z > -226; z -= 9) { const x = z > -140 ? 0 : driveX(z); if (lv('gardens') > 1) for (const s of [-1, 1]) if (!(z < -126 && z > -146)) g('cxCol', x + s * 5.6, z, rnd(z, s) * 6, .82 + .2 * rnd(z, s + 4)); }
  for (const s of [-1, 1]) for (let i = 0; i < 4; i++) { g('cxCol', s * 11.4, -70 - i * 8.4, i, .9); } for (let i = 0; i < 8; i++) { const a = i * PI / 4 + PI / 8; g('topiary', R.court[0] + Math.sin(a) * 18, R.court[1] + Math.cos(a) * 18); }
  for (const s of [-1, 1]) for (let i = 0; i < 10; i++) if (rnd(i, s + S.day || 0) < .22 + .13 * ho) g('car' + (i * 7 + s + 1) % 4, s * 7.2, -69 - i * 2.9, s * PI / 2 + (rnd(i, 3) < .3 ? PI : 0), 1, 0, ['#f2efe6', '#22282c', '#8a1f1b', '#27466b', '#b9bdbd', '#1d3d30', '#d8cdb2', '#2b2a33'][(i * 5 + s + 3) % 8]);
  // gardens
  if (lv('gardens')) for (const [x, z] of R.beds) g('cxParterre', x, z); if (lv('gardens') > 1) { for (const s of [-1, 1]) { for (let i = 0; i < 5; i++) g('cxHedge', s * 24.6, 23 + i * 4.1, PI / 2); for (const [x, z] of [[5, 42.5], [5, 54], [12, 46.5]]) g('cxCol', s * x, z + 1, x, .55); g('bench', s * 2.4, 56, -s * PI / 2); } } if (lv('gardens') > 2) for (const [x, z, r] of [[-8, 70, 0], [10, 68, .3], [-60, 30, .4], [56, 30, -.3], [34, 48, 0], [-28, 48, .2], [-52, 20, 0], [50, 21, 0]]) for (let i = 0; i < 2; i++) g('cxBed', x + (i - .5) * 4.6, z + i * .9, r - i * .35, .95 + .1 * i);
  for (const [a, w, need] of WALKS4) if ((!need || u[need]) && lv('gardens') !== 0 | 1) { let s = 0; const q = curve(a); for (let i = 1; i < q.length; i++) { s += Math.hypot(q[i][0] - q[i - 1][0], q[i][1] - q[i - 1][1]); if (s > 13) { s = 0; const dx = q[i][0] - q[i - 1][0], dz = q[i][1] - q[i - 1][1], l = Math.hypot(dx, dz) || 1, f = i % 2 ? 1 : -1, x = q[i][0] - dz / l * (w + .55) * f, z = q[i][1] + dx / l * (w + .55) * f; if (edge(x, z) > 2 && paved(x, z) < .1) { g('lamp', x, z); lamp(x, z, 7, .5); } } } }
  // golf
  const c = lv('club') || 1; one(c > 1 ? 'cxClubB' : 'cxClubA', R.club); hit('club', ...R.club, 13); if (c > 2 || lv('den')) { one('cxClubC', R.den); hit('den', ...R.den, 8); } if (lv('putt')) { one('cxPrac', R.prac); hit('putt', ...R.prac, 9); } for (let i = 0; i < 4 + 2 * lv('fleet'); i++) g('cart' + Math.min(2, lv('fleet')), -75 + i * 1.9, -49.6, PI + .05 * (i % 3));
  if (lv('half') > 0) { one('cxHalf', R.halfW); hit('half', ...R.halfW, 8); } if (lv('half') > 1) { one('cxHalf', R.halfE); hit('half', ...R.halfE, 8); }
  // the star restaurant, and other good things to eat
  if (lv('star')) { one('cxStar1', R.star); hit('star', R.star[0], R.star[1] + 6, 14); } if (lv('star') > 1) one('cxStar2', R.round); if (lv('star') > 2) one('cxStar3', R.wine); if (lv('oyster')) { one('cxOyster', R.oyster); hit('oyster', ...R.oyster, 7); } if (lv('kgard')) { one('cxGreen', R.greenhouse); hit('kgard', ...R.greenhouse, 12); }
  // for the rest of the day
  if (lv('spa')) { one('cxSpa', R.spa); hit('spa', ...R.spa, 14); } if (lv('spa') > 1) { one('cxSpa2', R.baths); hit('spa', ...R.baths, 9); }
  if (lv('ocean')) { p('cxOcean', R.ocean[0], DEEP + 2.6, R.ocean[1], 0); hit('ocean', ...R.ocean, 13); } if (lv('ocean') || lv('boats')) { const q = R.stairs; p('cxStairs', q[0], grass(q[0] + 6, q[1] + 5) + .1, q[1], q[2]); }
  if (lv('beach')) { const [x, z] = R.beach; p('cxBeach', x, DEEP + 2.5, z, 0); p('cxStairs', R.steps[0], grass(R.steps[0] - 5, R.steps[1] - 8) + .1, R.steps[1], 0); hit('beach', x, z, 15); for (let r = 0; r < 2; r++) for (let i = 0; i < 14; i++) { const X = x + 20 + i * 5.1 + r * 2.4, Z = tide(X, 4.5 + r * 4.2); if (edge(X, Z) > -9) continue; r && lv('beach') > 1 && i % 2 ? g('cabana', X, Z, PI) : r && i % 2 ? 0 : g('loungeset', X, Z, PI); } }
  if (lv('boats')) { p('cxJetty', R.jetty[0], DEEP, R.jetty[1], 0); hit('boats', R.jetty[0], R.jetty[1] + 16, 14); p('launch', R.jetty[0] + 3.6, DEEP, R.jetty[1] + 24, 0); if (lv('boats') > 1) p('yacht', R.jetty[0] + 2, DEEP, R.jetty[1] + 41, PI / 2); }
  if (lv('tennis')) { one('cxCourts', R.tennis); hit('tennis', ...R.tennis, 20); } if (lv('horse')) { one('cxStable', R.stable); hit('horse', ...R.stable, 18); for (let i = 0; i < 2 + lv('horse'); i++) { const q = at(R.stable, -11 + i * 6.4 + 2 * rnd(i, 1), 12 + 7 * rnd(i, 2)); g(i % 2 ? 'cxHorseB' : 'cxHorseA', q[0], q[1], rnd(i, 3) * 6.3, .95 + .1 * rnd(i, 4)); } }
  if (lv('evening')) { one('cxPutt', R.evening); hit('evening', ...R.evening, 12); lamp(R.evening[0], R.evening[1], 16, .45); } if (lv('kids')) { one('cxKids', R.kids); hit('kids', ...R.kids, 9); }
  if (lv('heli')) { one('cxHeli', R.heli); hit('heli', ...R.heli, 9); if (!V.chop) { g('cxChop', R.heli[0], R.heli[1], .6); g('cxRotor', R.heli[0], R.heli[1], .9, 1, 3.72); } } if (lv('chapel')) { one('cxLawn', R.lawn); hit('chapel', ...R.lawn, 9); } if (lv('chapel') > 1) one('cxChapel', R.chapel);
  R.fires.slice(0, lv('fire') ? lv('fire') > 1 ? 3 : 2 : 0).forEach(([x, z]) => { g('cxFire', x, z, rnd(x) * 6, 1); lamp(x, z, 7, .8); hit('fire', x, z, 4); });
  // villas
  const G = VILLAS4.filter(v => v[3] === 'f'), K = VILLAS4.filter(v => v[3] === 'c'); G.forEach(([x, z, r], i) => { if (i < lv('gvil') * 10) { g('cxVillaA', x, z, r + PI * 0); hit('gvil', x, z, 8); } }); K.forEach(([x, z, r], i) => { if (i < lv('cvil') * 5) { g(i % 2 ? 'cxVillaB' : 'cxVillaC', x, z, r); hit('cvil', x, z, 11); } });
  lots(S, u, g, hit, L);
}
const tide = (x, d) => { let z = -20; while (z < 90 && surf(x, z) < -d) z += .5; return z; }; // how far down the beach the water is, less d
const driveX = z => { const P = [[0, -262], [-12, -225], [10, -185], [-6, -140], [0, -100]]; driveX.c ||= curve(P); let b = driveX.c[0]; for (const q of driveX.c) if (Math.abs(q[1] - z) < Math.abs(b[1] - z)) b = q; return b[0]; };
// ---------- lots and houses: a board on an empty lot, a frame, then a house somebody lives in
const SIDE = PLOTS.map(([, x, z, r, w, deep]) => [-1, 1].map(s => at([x, z, r], s * (w / 2 - .25), -deep / 2))), NEXT = PLOTS.map((_, i) => [0, 1].map(k => PLOTS.findIndex((_, j) => j !== i && SIDE[j].some(q => Math.hypot(q[0] - SIDE[i][k][0], q[1] - SIDE[i][k][1]) < 4.5)))); // whose hedge is whose
export function lots(S, u, g, hit, L) {
  const n = u.homes || 0, H = S.es?.L || {}, bd = (S.build || []).some(b => b.id === 'homes'); if (L) lotLawns(PLOTS.map(([ph], i) => ph > n || ph === n && !bd ? 0 : ph === n ? 2 : !H[i] ? H[i] === 0 ? 0 : 1 : H[i].s < 2 ? 2 : 3), [...VILLAS4.filter(v => v[3] === 'f').slice(0, 10 * (u.gvil || 0)), ...VILLAS4.filter(v => v[3] === 'c').slice(0, 5 * (u.cvil || 0))]);
  PLOTS.forEach(([ph, x, z, r, w, deep], i) => {
    if (ph >= n) return; const h = H[i], q = [x, z, r]; hit('plot' + i, ...at(q, 0, -12), 11); if (!h || h.s < 2) { const [a, b] = at(q, h ? w / 2 - 1.5 : -3.5, -1.2); g('lotsign', a, b, 0, 1.25); if (L) { const y = footing(a, b); L.quad(h ? L.text('hsS', 'Sold', 190, 110, { size: .8, col: '#8a1f1b' }) : S.es?.hold?.[i] ? L.text('hsR', 'Reserved', 190, 110, { size: .56, col: '#6a5a3a' }) : L.text('hsF', 'For Sale', 190, 110, { size: .62, col: '#143d2d' }), a + .175, y + 1.75, b + .06, 1.9, 1.15); } if (!h) for (const s of [-1, 1]) for (const d of [.9, -deep + .6]) { const e = at(q, s * (w / 2 - .6), d); g('stake', ...e, i); } }
    if (!h) return; if (h.s < 2) { const big = h.st > 2; h.d > h.t * .7 ? g('digger', ...at(q, 0, -12), i) : g('hframe', x, z, r, big ? 1.3 : h.st > 1 ? 1.1 : .95); return; } g(SKIN[h.st][h.v], x, z, r);
    for (const k of [0, 1]) { const o = NEXT[i][k]; if (o >= 0 && o < i && H[o]?.s > 1) continue; const m = Math.floor((deep - 2) / 4); for (let j = 0; j < m; j++) { const [a, b] = at(q, (k ? 1 : -1) * (w / 2 - .25), -2.6 - j * 4); g('cxHed', a, b, r + PI / 2); } } if ((i * 7 + (S.day || 0)) % 5 < 3) { const [a, b] = at(q, [[-8.2, 9], [9.4, 9.4], [-9.4, 7]][h.st - 1][h.v] + (h.st > 2 && !h.v ? 1.5 : 0), -3); g('car' + i % 4, a, b, r + (i % 3 ? PI : 0), 1, 0, ['#f2efe6', '#22282c', '#8a1f1b', '#27466b', '#b9bdbd', '#4d5a4a', '#d8cdb2', '#1d3d30'][(i * 5 + 3) % 8]); }
  });
}
