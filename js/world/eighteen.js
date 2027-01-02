// Everything that stands on the eighteen holes, at the valley club and in the city: signs, flags and rakes, the huts, and what an upgrade puts beside every hole that is open: lights, a stone seat by each green, and a bridge over each pond.
// Every place is chosen once, where the ground is free of fairways, sand, water, paths, tees and stands.
import { LAND, height, course, lakesAt, tourAt, inCity } from './ground.js'; import { roomy } from './cityland.js'; import { dress } from './champs.js';
import { homeOpen } from './plants.js';
import { U } from './models.js';
const WIDE = { gs1: 6.5, gs2: 14, gs3: 17, mq: 9, pav: 12, media: 9, cam: 1.5, led: 3 };
const far = (x, z, L, d) => L.reduce((m, [a, b]) => Math.min(m, Math.hypot(a - x, b - z) - d), 99);
export const HUT = [[305, 70], [241, -38], [-312, 45], [-226, 158]], huts = () => inCity() ? LAND.huts : HUT; // the snack huts, in the order they are built
const bare = (x, z) => inCity() ? roomy(x, z) : Math.min(homeOpen(x, z), Math.max(-80 - x, x - 66, z - 208)); // open ground, off the village
const clear = (x, z, trees) => { let m = bare(x, z); const T = tourAt(); if (T) { for (const [k, a, b] of T.pos) m = Math.min(m, Math.hypot(a - x, b - z) - (WIDE[k] || 6)); for (const f of T.ft) m = Math.min(m, far(x, z, f, 4.5)); } m = Math.min(m, far(x, z, huts(), 6), far(x, z, inCity() ? [[-127, 5]] : [[63, -13.5], [54, -28.4]], 6)); for (const t of inCity() ? LAND.cityTrees || [] : LAND.trees) { const d = Math.abs(t[1] - x) + Math.abs(t[2] - z); if (d < 9) m = Math.min(m, Math.hypot(t[1] - x, t[2] - z) - trees * (t[3] || 1)); } return m; };
const MEMO = {}, here = () => MEMO[inCity() ? 1 : 0] ||= places();
function places() {
  const Hs = course(), trees = inCity() ? LAND.cityTrees || [] : LAND.trees;
  const poles = Hs.map(h => { const ta = h.tee[2], nx = -Math.sin(ta), nz = Math.cos(ta), L = []; h.pts.forEach(([x, z], j) => { if (j % 5 !== 2) return; let best = null; for (const g of [0, 7, -7, 13, -13]) { for (const q of [15, -15, 18, -18, 12, -12, 21, -21, 24, -24]) { const X = x + nx * q - nz * -g, Z = z + nz * q - nx * g, m = clear(X, Z, 1.2); if (!best || m > best[4]) best = [X, Z, x, z, m]; if (m > .7) break; } if (best[4] > .7) break; } L.push(best); }); return L; });
  const nooks = Hs.map(h => { const [gx, gz, a, b] = h.green, q = h.pts[Math.max(0, h.pts.length - 4)], w = Math.atan2(q[0] - gx, q[1] - gz); let best = null; const near = poles.flat().filter(p => Math.hypot(p[0] - gx, p[1] - gz) < 50); for (const d of [7.5, 9, 10.5, 12, 14, 17, 20, 24, 27, 31, 36, 42]) { for (let i = 0; i < 30; i++) { const t = i * Math.PI / 15, x = gx + Math.sin(t) * (Math.max(a, b) + d), z = gz + Math.cos(t) * (Math.max(a, b) + d), off = Math.abs(Math.atan2(Math.sin(t - w), Math.cos(t - w))); if (off < .7) continue; const m = Math.min(4.4, clear(x, z, 1.5), ...near.map(p => Math.hypot(p[0] - x, p[1] - z) - 1)) - Math.cos(t) * .5 - (trees.some(q => q[2] > z && q[2] < z + 11 && Math.abs(q[1] - x) < 5) ? 2 : 0); if (!best || m > best[3]) best = [x, z, Math.atan2(gx - x, gz - z), m]; } if (best && best[3] > 4) break; } return best; });
  const spans = inCity() ? [] : LAND.lakes.map(([x, z, a, b, r], n) => {
    const c = Math.cos(r), s = Math.sin(r), isle = Hs.find(h => Math.hypot(h.green[0] - x, h.green[1] - z) < 3); let best = null;
    if (isle) { for (let i = 0; i < 24; i++) { const t = i * Math.PI / 12, e = [x + Math.sin(t) * (Math.max(a, b) + 1.4), z + Math.cos(t) * (Math.max(a, b) + 1.4)], o = [x + Math.sin(t) * 8.6, z + Math.cos(t) * 8.6], m = Math.min(3, clear(x + Math.sin(t) * (a + 4), z + Math.cos(t) * (a + 4), 4)) + Math.abs(Math.sin(t)) * .6; if (!best || m > best[2]) best = [o, e, m]; } return best; }
    for (const f of [.42, -.42, .3, -.3, .55, -.55, .68, -.68]) { const X = f * a, Z = b * Math.sqrt(1 - f * f) + 1.3, at = v => [x + X * c - v * s, z + X * s + v * c], m = Math.min(3, clear(...at(Z + 2.5), 4), clear(...at(-Z - 2.5), 4)); if (!best || m > best[2] + .2) best = [at(-Z), at(Z), m]; } return best;
  });
  for (const b of spans) for (const [i, j] of [[0, 1], [1, 0]]) { const [A, B] = [b[i], b[j]], L = Math.hypot(A[0] - B[0], A[1] - B[1]), dx = (A[0] - B[0]) / L, dz = (A[1] - B[1]) / L; if (Hs.some(h => Math.hypot(h.green[0] - A[0], h.green[1] - A[1]) < 10)) continue; for (let k = 0; k < 14 && homeOpen(...A) < .1; k++) { A[0] += dx * .5; A[1] += dz * .5; } } // right up to the bank, wherever the water really ends
  return { poles, nooks, spans };
}
export function eighteen(u, p, lamp) {
  const H = 3 * (u.holes || 0), box = U.uCou.value; box.setScalar(1e5); if (!H || (!u.night && !u.beauty)) return; const P = here(), Hs = course();
  if (u.night) { const up = []; P.poles.slice(0, H).forEach(L => L.forEach(([X, Z, x, z]) => { if (!inCity() || up.every(([a, b]) => Math.hypot(a - X, b - Z) > 10) && up.push([X, Z])) /* where two holes run side by side, one pole lights both */ p('flood', X, height(X, Z), Z, Math.atan2(x - X, z - Z)); lamp(x, z, 28); })); if (H > 9 || inCity()) { const A = Hs.slice(inCity() ? 0 : 9, H).flatMap(h => [...h.pts, h.tee, h.green]), X = A.map(a => a[0]), Z = A.map(a => a[1]); box.set(Math.min(...X) - 10, Math.max(...X) + 10, Math.min(...Z) - 10, Math.max(...Z) + 10); } }
  if (u.beauty > 1) {
    P.nooks.slice(0, H).forEach(([x, z, r]) => { p('stonenook', x, height(x, z) - .03, z, r); lamp(x, z, 4.5); });
    if (!inCity()) LAND.lakes.forEach(([x], i) => { if (!((x > 0 && H >= 3) || (x < 0 && H > 9))) return; const [[a, b], [c, d]] = P.spans[i], L = Math.hypot(c - a, d - b), r = Math.atan2(c - a, d - b), y = Math.max(height(a, b), height(c, d)) - .32, at = t => [a + (c - a) * t, b + (d - b) * t], mid = Math.min(9, L), side = (L - mid) / 2, n = Math.round(side / 3); { const [X, Z] = at(.5); p('bridge', X, y, Z, r, [1, 1, mid / 9]); } for (const s of [0, 1]) for (let k = 0; k < n; k++) { const q = (k + .5) / n * side / L, [X, Z] = at(s ? 1 - q : q); p('boardwalk', X, y, Z, r, [1, 1, side / n / 3]); } for (const t of [0, 1]) { const [X, Z] = at(t), ox = Math.cos(r) * 1.7, oz = -Math.sin(r) * 1.7; p('lamp', X + ox, height(X + ox, Z + oz), Z + oz); lamp(X + ox, Z + oz, 6); } });
  }
}
export const places18 = here;
// what differs from club to club: the starter's hut and its sign, the cart barn or the row of push carts
const AT = { home: { st: [63, -13.5, 'First Tee', '#143d2d'], barn: [54, -28.4], push: [47, -22.4], hw: '#7a2b26' }, city: { st: [-95.5, -2, 'The Old Course', '#1a1d22'], barn: [-127, 5], push: [-104.5, 3], hw: '#1a1d22' } };
export function course18(S, u, p, hit, lamp, L, V) {
  const H = 3 * (u.holes || 0), Hs = course(), K = AT[inCity() ? 'city' : 'home'], up = (k, x, z, ...o) => p(k, x, height(x, z), z, ...o); V.greens = Hs.map(h => h.green);
  if (u.holes) { const [x, z, t, bg] = K.st; p('starter', x, 0, z); hit('holes', x, z + .5, 2.5); if (L) L.quad(L.text('st', t, 250, 60, { size: .84, col: '#f0dfb0', bg }), x, 2.5, z + 1.14, 1.5, .36); }
  for (let i = 0; i < H; i++) {
    const h = Hs[i], [tx, tz, ta] = h.tee, nx = -Math.sin(ta), nz = Math.cos(ta), sx = tx + nx * 4.4 - Math.cos(ta) * 1, sz = tz + nz * 4.4 - Math.sin(ta) * 1, [gx, gz] = h.green; up('teemark', tx + Math.cos(ta) * 1.6, tz + Math.sin(ta) * 1.6, -ta + Math.PI / 2); up('holesign', sx, sz, 0, 1.7); if (L) L.quad(L.text('h' + i, [String(i + 1), `Par ${h.par} · ${h.yards}`], 128, 90, { size: .92, sub: .5 }), sx, height(sx, sz) + 1.68, sz + .19, 1.16, .82); up('ballwash', sx + 1.6, sz); up('flagstick', gx, gz, .3, 1.35, ['#e8433a', '#f4f1e6', '#f2b33a'][i % 3]); h.bunkers.slice(-2).forEach(([x, z, r]) => p('rake', x + r * .5, height(x + r, z) + .02, z + r * .7, x)); hit('hole' + i, gx, gz, 9);
    if (u.beauty) for (const s of [-1, 1]) up(s > 0 ? 'bed' : 'bed2', tx + nx * s * 5.6 - Math.cos(ta) * 2.4, tz + nz * s * 5.6 - Math.sin(ta) * 2.4, -ta, 1.3);
  }
  eighteen(u, p, lamp); if (inCity() && H) planks(u, H, p, lamp);
  if (u.beauty > 1) lakesAt().forEach(([x, z, a, b]) => { if (Hs.some(h => Math.hypot(h.green[0] - x, h.green[1] - z) < 3)) { x -= a * .74; z += b * .18; } if (inCity() ? x < 216 || u.land && H > 12 : (x > 0 && H >= 3) || (x < 0 && H > 9)) { const y = height(x, z) - .1; p('jet', x, y, z, 0, 1.3); if (L) V.jets.push([x, y, z]); } });
  const Q = huts(); for (let i = 0; i < (u.half || 0); i++) if (i !== 1) { const [x, z, r = 0] = Q[i]; up('snackhut', x, z, r, 1.15); hit('half', x, z, 4); lamp(x, z + 2, 5); }
  if (u.half > 1) { const [x, z] = Q[1]; up('halfway', x, z); hit('half', x, z, 4); lamp(x, z + 4, 5); if (L) L.quad(L.text('hw', 'Halfway House', 340, 60, { size: .84, col: '#f0dfb0', bg: K.hw }), x - .7, height(x, z) + 3.05, z + 1.4, 2.9, .5); }
  if (u.carts > 1) { const [x, z] = K.barn; p('cartbarn', x, 0, z); hit('carts', x, z - .6, 7); lamp(x, z + 3.4, 7); } else if (u.carts) { const [x, z] = K.push; for (let i = 0; i < 6; i++) p('pushcart', x + i * 1.1, 0, z, 0); hit('carts', x + 3, z, 3); }
  dress(S, u, p, hit, lamp, L, V);
}
// the city's brook is narrow enough for planks, and the island green has one bridge, on the far side from the tee
function planks(u, H, p, lamp) {
  for (const [x, z, r, road] of LAND.cross) p(u.beauty > 1 ? 'bridge' : 'boardwalk', x, -.02, z, r, u.beauty > 1 ? [1, 1, road ? .8 : .7] : [1, 1, 1.7]);
  if (H < 18) return; const [a, b, c, d] = [193.1, -75.2, 190.2, -84.4], L = Math.hypot(c - a, d - b), r = Math.atan2(c - a, d - b); p('bridge', (a + c) / 2, 0, (b + d) / 2, r, [1, 1, L / 9]); for (const s of [-1, 1]) { const x = c + Math.cos(r) * s * 1.8, z = d - Math.sin(r) * s * 1.8; p('lamp', x, 0, z); lamp(x, z, 6); }
}
