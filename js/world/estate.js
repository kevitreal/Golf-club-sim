// The two streets beyond the gate: signs on the empty lots, houses going up, homes with gardens, and the trees along the verge.
import * as THREE from '../three.js';
import { SETS, put, loadSet } from './models.js';
import { LAND, GU } from './ground.js';
import { along, bend, pathLen } from '../sim/places.js'; import { draw, person, frame } from './people.js';
import { LANES_H, LOTS, ZS, FRONT, ENDE, ENDW, LOTW, LOTM, phases } from '../sim/homes.js';
const PI = Math.PI, SKIN = { 1: ['cottA', 'cottB'], 2: ['villaA', 'villaB'], 3: ['manorA', 'manorB'] }, DRIVE = { cottA: 5.3, cottB: -5.6, villaA: -6.6, villaB: 7, manorA: 1.2, manorB: -10.2 }, PAINTC = ['#f2efe6', '#22282c', '#8a1f1b', '#27466b', '#b9bdbd', '#4d5a4a', '#d8cdb2', '#1d3d30'];
export const ROAD = { on: 0, e: ENDE, w: ENDW }; // read by the cars and the people out for a walk
export const HOUSES = new THREE.Group(); let key = '', asked = 0;
// the houses are a big download, so they come after the game has started. then(): called once they are here
export const arrive = { then: null }; export const homesReady = () => !!SETS.cottA;
export function fetchHomes() { if (asked) return; asked = 1; loadSet('homes').then(() => { key = ''; arrive.then?.(); }, e => { asked = 0; console.info('Homes will be fetched again', e?.message); setTimeout(fetchHomes, 20000); }); }
const model = (st, v) => SKIN[st][v], at = (l, x, z) => l.ry ? [l.x - x, 0, l.z - z] : [l.x + x, 0, l.z + z]; // a point in front of (z>0) or behind a house
export function estate(S, u, p, L, hit, lamp) {
  const n = phases(u), H = S.homes, bd = S.build.find(b => b.id === 'homes'); if (L) { const g = GU.uHome.value, lot = GU.uLot.value; g.set(n ? 1 : bd ? .5 : 0, n > 2 ? 1 : bd && n > 1 ? .5 : 0, n, 0); ROAD.on = n; for (const l of LOTS) { const h = H?.L[l.id]; lot[l.id] = l.ph >= n ? bd && l.ph === n ? 2 : 0 : !h ? H?.P[l.ph].on === 0 ? 4 : 1 : h.s < 2 ? 2 : 3; } } if (!n || !homesReady()) { if (L) HOUSES.visible = false; return; }
  for (const s of n > 2 ? [1, -1] : [1]) for (const t of [1, -1]) { const x = s * 12.4, z = ZS + t * 10.2; p('lanewall', x, 0, z, t > 0 ? 0 : 0); if (L) L.quad(L.text(s > 0 ? 'ln1' : 'ln2', s > 0 ? 'Fairway Lane' : 'Heron Lane', 420, 84, { size: .78, col: '#f0dfb0' }), x, .72, z + .31, 3.7, .72); }
  for (const s of n > 2 ? [1, -1] : [1]) { const e = s > 0 ? ENDE : ENDW; for (let a = 0; a < 8; a++) p('bed', s * e + Math.cos(a * PI / 4) * 1.9, 0, ZS + Math.sin(a * PI / 4) * 1.9, -a * PI / 4 + PI / 2, .8); p('topiary', s * e, 0, ZS, 0, .8); for (let x = 30; x < e - 6; x += 27) { const z = ZS + ((x / 27 | 0) % 2 ? 4.55 : -4.55); p('lamp', s * (x - .6), 0, z); lamp(s * (x - .6), z * .96 - 5.4, 7, .5); } }
  for (const l of LOTS) { // the small things, drawn many at a time
    if (l.ph >= n) continue; const h = H?.L[l.id], w = l.ph > 2 ? LOTM : LOTW; if (!L) { const k = model(l.ph > 2 ? 3 : l.ph === 1 ? 1 : 2, l.i % 2); p(k, l.x, 0, l.z, l.ry); continue; }
    if (!h || h.s < 2) { const [x, , z] = at(l, h ? 8.6 : -6.5, -1.1); p('lotsign', x, 0, z, 0, 1.25); L.quad(h ? L.text('hsS', 'Sold', 190, 110, { size: .8, col: '#8a1f1b' }) : L.text('hsF', ['For Sale', 'No. ' + l.no].slice(0, 1), 190, 110, { size: .62, col: '#143d2d' }), x + .175, 1.75, z + .06, 1.9, 1.15); if (!h) for (const [a, b] of [[-w / 2 + .8, -.5], [w / 2 - .8, -.5], [-w / 2 + .8, -25], [w / 2 - .8, -25]]) { const q = at(l, a, b); p('stake', q[0], 0, q[2], a); } }
    else { if ((l.id * 7 + S.day) % 5 < 3) { const k = model(h.st, h.v), q = at(l, DRIVE[k] + ((l.id % 2) && h.st > 1 ? 1.3 : 0), k === 'manorA' ? -4.2 : -3.4); p('car' + l.id % 4, q[0], 0, q[2], k === 'manorA' ? 1.2 : l.ry + (l.id % 3 ? PI : 0), 1, PAINTC[(l.id * 5 + 3) % 8]); } }
    if (h?.s === 1 && h.d > h.t * .72) { const q = at(l, -1, -12); p('digger', q[0], 0, q[2], l.id); const r = at(l, 7, -15); p('dirt', r[0], 0, r[2], l.id, 1.5); }
  }
  if (!L) return; HOUSES.visible = true; for (const l of LOTS) if (l.ph < n) hit('lot' + l.id, l.x, l.z + (l.ry ? 12 : -12), 11);
  const k = JSON.stringify([n, LOTS.map(l => { const h = H.L[l.id]; return !h ? 0 : h.s < 2 ? h.d > h.t * .72 ? 1 : 2 : 10 * h.st + h.v; })]); if (k === key) return; key = k; for (const c of HOUSES.children.slice()) { HOUSES.remove(c); c.dispose?.(); }
  const hedge = [[], [], [], []]; for (const l of LOTS) { const h = H.L[l.id]; if (l.ph >= n || !h) continue; const w = (l.ph > 2 ? LOTM : LOTW) / 2; if (h.s < 2) { if (h.d <= h.t * .72) HOUSES.add(put('hframe', [l.x, 0, l.z, l.ry, h.st > 2 ? 1.3 : h.st > 1 ? 1.12 : 1])); continue; } HOUSES.add(put(model(h.st, h.v), [l.x, 0, l.z, l.ry])); for (const s of [-1, 1]) { const nb = H.L[l.id + s]; if (s < 0 && nb?.s > 1 && LOTS[l.id - 1]?.ph === l.ph) continue; const q = at(l, (l.ry ? -s * LANES_H[l.ph].e : s * LANES_H[l.ph].e) * w, 0); hedge[l.ph].push([q[0], 0, q[2], l.ry]); } } for (const a of hedge) if (a.length) { const m = put('gardenhedge', a); m.computeBoundingSphere?.(); HOUSES.add(m); }
}
// trees along the verge and in the gardens: planted in the list before the woods are built, standing once their street is open
export function plant() {
  const T = LAND.trees, add = (k, x, z, s, lv) => { const t = [k, x, z, s, 0]; t.on = ['homes', lv]; T.push(t); }, j = (a, b) => { const q = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return q - Math.floor(q); }; T.forEach(t => { const [, x, z] = t; if (z < -97 && z > -171.5) { const lv = x > 2 && x < 231 ? z > ZS - 5 || x > 205 ? 1 : 2 : x < -3 && x > -270 ? z > ZS - 5 || x < -246 ? 3 : 4 : 0; if (lv && !t.cut) t.cut = ['homes', lv]; } });
  LANES_H.forEach((l, ph) => { for (let i = 0; i <= l.k; i++) { const x = l.e * (l.x0 + l.w * i); add(ph > 2 ? 7 : ph % 2 ? 1 : 0, x, ZS + l.side * 4.6, (ph > 2 ? .58 : .34) + .07 * j(i, ph), ph + 1); } });
  for (const l of LOTS) { const w = l.ph > 2 ? LOTM : LOTW; for (const s of [-1, 1]) { const q = at(l, s * (w / 2 - 2.4 - 1.5 * j(l.id, s)), -23.4 - 1.4 * j(s, l.id)); add(j(l.id + 3, s) < .5 ? 3 : 1, q[0], q[2], .42 + .16 * j(l.id, s + 5), l.ph + 1); } if (l.side < 0 || l.ph % 2) { add(j(l.id, 9) < .6 ? 5 : 2, l.x - 7 + 14 * j(l.id, 2), l.z - 29.5 - 2 * j(l.id, 4), .8 + .2 * j(l.id, 7), l.ph + 1); } }
}
// ---------- neighbours coming home and driving out, and a few people out for a walk
const TOURS = {}, o = {}, cars = []; let next = 0, folk = null;
function tour(e) { // from the main road, along the street, round the island at the end and back. e: 1 east, -1 west
  if (TOURS[e]) return TOURS[e]; const c = e > 0 ? ENDE : ENDW, q = (x, z) => [e * x, ZS + e * z], ring = []; for (let a = 156; a >= -156; a -= 12) ring.push(q(c + 6.3 * Math.cos(a * PI / 180), 6.3 * Math.sin(a * PI / 180)));
  const a = bend([[-2, -240], [-2, ZS + e * 1.8], q(c - 9, 1.8), ...ring.slice(0, 1)], 5), b = ring.map(([x, z]) => [x, 0, z]), d = bend([ring[ring.length - 1], q(c - 9, -1.8), q(10.6, -1.8)], 4), f = bend([q(10.6, -1.8), [2, ZS - e * 1.8], [2, -240]], 5); return TOURS[e] = { A: [...a, ...b, ...d], F: f, la: pathLen([...a, ...b, ...d]), lf: pathLen(f), ring: pathLen(a) };
}
export function traffic(sim, P, C, dt, vt, tgt, dist, sp) {
  const S = sim.S, u = S.up, n = phases(u), k = sim.hsHomes(); if ((next -= dt) < 0 && k && cars.length < 3 && !sim.night && (sim.carT || 0) < S.t + .4) { next = 9 + Math.random() * 26 / Math.min(2, .5 + k / 8); const e = n > 2 && Math.random() < .5 ? -1 : 1, ph = e > 0 ? 0 : 2; if (LOTS.some(l => (l.ph === ph || l.ph === ph + 1) && S.homes.L[l.id]?.s > 1)) { const g = sim.gap('carT', S.t); sim.carT += 1.5; cars.push({ T: tour(e), s: -24 * g, f: 0, w: -1, c: C[Math.random() * C.length | 0], m: Math.random() * 4 | 0, v: 24 }); } }
  for (const c of cars) { // slow into the corner, along the street and round the island; wait at the line for a gap
    const T = c.T; if (!c.f) { const to = T.la - c.s, main = 240 + ZS, v = c.s < main - 16 ? 24 : c.s < main + 6 ? 9 : Math.abs(c.s - T.ring - 18) < 24 ? 6.5 : to < 12 ? Math.max(2.5, to * .9) : 12; c.v += (v - c.v) * Math.min(1, dt * 3); c.s += c.v * dt; if (c.s >= T.la) { c.s = T.la; if (c.w < 0) { c.w = .5 + sim.gap('outT', S.t + 1.8); sim.outT += 1.3; } if ((c.w -= dt) <= 0) { c.f = 1; c.s = 0; c.v = 4; } } } else { c.v = Math.min(24, c.v + 9 * dt); c.s += c.v * dt; }
    if (c.s < 0) continue; along(c.f ? T.F : T.A, c.s, o); P['car' + c.m].add(o.x, 0, o.z, o.r, 1, c.c);
  } for (let i = cars.length; i--;) if (cars[i].f && cars[i].s > cars[i].T.lf) cars.splice(i, 1);
  if (dist > 190 || tgt.z > -70 || !k) return; folk ||= Array.from({ length: 10 }, (_, i) => person(4200 + i * 17, i % 5 === 2 ? { kid: 1 } : {})); // on the pavements, in ones and twos
  const walk = Math.min(5, Math.ceil(k / 3)); for (let i = 0; i < walk; i++) { const w = n > 2 && i % 2, e = w ? -1 : 1, end = (w ? ENDW : ENDE) - 24, L = end - 16, s = (vt * (1.15 + .1 * (i % 3)) + i * 97) % (2 * L), x = 16 + (s < L ? s : 2 * L - s), side = w || i % 4 === 0 || n < 2 ? 1 : -1, r = (s < L ? 1 : -1) * e * PI / 2; for (let j = 0; j < 1 + (i + 1) % 2; j++) draw(folk[i * 2 + j], e * x - j * .2 * e, 0, ZS + side * 5.9 + (j ? .36 : -.3), r, frame.walk(vt * .62 + folk[i * 2 + j].ph)); }
}
