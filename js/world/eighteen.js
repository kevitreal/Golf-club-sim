// What an upgrade puts beside every hole that is open, front nine and back: lights, a stone seat by each green, and a bridge over each pond.
// Every place is chosen once, where the ground is free of fairways, sand, water, paths, tees and stands.
import { LAND, height } from './ground.js';
import { homeOpen } from './plants.js';
import { U } from './models.js';
const WIDE = { gs1: 6.5, gs2: 12.5, gs3: 15, mq: 7.5, pav: 12, media: 9, cam: 1.5, led: 3 };
const clear = (x, z, trees) => { let m = Math.min(homeOpen(x, z), Math.max(-80 - x, x - 66, z - 208)); const T = LAND.tour; if (T) { for (const [k, a, b] of T.pos) m = Math.min(m, Math.hypot(a - x, b - z) - (WIDE[k] || 6)); for (const f of T.ft) for (const [a, b] of f) m = Math.min(m, Math.hypot(a - x, b - z) - 4.5); } for (const [a, b] of [[279, 71.5], [214, -36], [-317.8, 51], [-199.2, 158.4], [63, -13.5], [54, -28.4]]) m = Math.min(m, Math.hypot(a - x, b - z) - 6); for (const t of LAND.trees) { const d = Math.abs(t[1] - x) + Math.abs(t[2] - z); if (d < 9) m = Math.min(m, Math.hypot(t[1] - x, t[2] - z) - trees * (t[3] || 1)); } return m; };
let P = null;
function places() {
  const poles = LAND.holes.map(h => { const ta = h.tee[2], nx = -Math.sin(ta), nz = Math.cos(ta), L = []; h.pts.forEach(([x, z], j) => { if (j % 5 !== 2) return; let best = null; for (const g of [0, 7, -7, 13, -13]) { for (const q of [15, -15, 18, -18, 12, -12, 21, -21, 24, -24]) { const X = x + nx * q - nz * -g, Z = z + nz * q - nx * g, m = clear(X, Z, 1.2); if (!best || m > best[4]) best = [X, Z, x, z, m]; if (m > .7) break; } if (best[4] > .7) break; } L.push(best); }); return L; });
  const nooks = LAND.holes.map(h => { const [gx, gz, a, b] = h.green, q = h.pts[Math.max(0, h.pts.length - 4)], w = Math.atan2(q[0] - gx, q[1] - gz); let best = null; const near = poles.flat().filter(p => Math.hypot(p[0] - gx, p[1] - gz) < 50); for (const d of [7.5, 9, 10.5, 12, 14, 17, 20, 24, 27, 31, 36, 42]) { for (let i = 0; i < 30; i++) { const t = i * Math.PI / 15, x = gx + Math.sin(t) * (Math.max(a, b) + d), z = gz + Math.cos(t) * (Math.max(a, b) + d), off = Math.abs(Math.atan2(Math.sin(t - w), Math.cos(t - w))); if (off < .7) continue; const m = Math.min(4.4, clear(x, z, 1.5), ...near.map(p => Math.hypot(p[0] - x, p[1] - z) - 1)) - Math.cos(t) * .5 - (LAND.trees.some(q => q[2] > z && q[2] < z + 11 && Math.abs(q[1] - x) < 5) ? 2 : 0); if (!best || m > best[3]) best = [x, z, Math.atan2(gx - x, gz - z), m]; } if (best && best[3] > 4) break; } return best; });
  const spans = LAND.lakes.map(([x, z, a, b, r], n) => {
    const c = Math.cos(r), s = Math.sin(r), isle = LAND.holes.find(h => Math.hypot(h.green[0] - x, h.green[1] - z) < 3); let best = null;
    if (isle) { for (let i = 0; i < 24; i++) { const t = i * Math.PI / 12, e = [x + Math.sin(t) * (Math.max(a, b) + 1.4), z + Math.cos(t) * (Math.max(a, b) + 1.4)], o = [x + Math.sin(t) * 8.6, z + Math.cos(t) * 8.6], m = Math.min(3, clear(x + Math.sin(t) * (a + 4), z + Math.cos(t) * (a + 4), 4)) + Math.abs(Math.sin(t)) * .6; if (!best || m > best[2]) best = [o, e, m]; } return best; }
    for (const f of [.42, -.42, .3, -.3, .55, -.55, .68, -.68]) { const X = f * a, Z = b * Math.sqrt(1 - f * f) + 1.3, at = v => [x + X * c - v * s, z + X * s + v * c], m = Math.min(3, clear(...at(Z + 2.5), 4), clear(...at(-Z - 2.5), 4)); if (!best || m > best[2] + .2) best = [at(-Z), at(Z), m]; } return best;
  });
  for (const b of spans) for (const [i, j] of [[0, 1], [1, 0]]) { const [A, B] = [b[i], b[j]], L = Math.hypot(A[0] - B[0], A[1] - B[1]), dx = (A[0] - B[0]) / L, dz = (A[1] - B[1]) / L; if (LAND.holes.some(h => Math.hypot(h.green[0] - A[0], h.green[1] - A[1]) < 10)) continue; for (let k = 0; k < 14 && homeOpen(...A) < .1; k++) { A[0] += dx * .5; A[1] += dz * .5; } } // right up to the bank, wherever the water really ends
  return { poles, nooks, spans };
}
export function eighteen(u, p, lamp) {
  const H = 3 * (u.holes || 0), box = U.uCou.value; box.setScalar(1e5); if (!H || (!u.night && !u.beauty)) return; P ||= places();
  if (u.night) { P.poles.slice(0, H).forEach(L => L.forEach(([X, Z, x, z]) => { p('flood', X, height(X, Z), Z, Math.atan2(x - X, z - Z)); lamp(x, z, 28); })); if (H > 9) { const A = LAND.holes.slice(9, H).flatMap(h => [...h.pts, h.tee, h.green]), X = A.map(a => a[0]), Z = A.map(a => a[1]); box.set(Math.min(...X) - 10, Math.max(...X) + 10, Math.min(...Z) - 10, Math.max(...Z) + 10); } }
  if (u.beauty > 1) {
    P.nooks.slice(0, H).forEach(([x, z, r]) => { p('stonenook', x, height(x, z) - .03, z, r); lamp(x, z, 4.5); });
    LAND.lakes.forEach(([x], i) => { if (!((x > 0 && H >= 3) || (x < 0 && H > 9))) return; const [[a, b], [c, d]] = P.spans[i], L = Math.hypot(c - a, d - b), r = Math.atan2(c - a, d - b), y = Math.max(height(a, b), height(c, d)) - .32, at = t => [a + (c - a) * t, b + (d - b) * t], mid = Math.min(9, L), side = (L - mid) / 2, n = Math.round(side / 3); { const [X, Z] = at(.5); p('bridge', X, y, Z, r, [1, 1, mid / 9]); } for (const s of [0, 1]) for (let k = 0; k < n; k++) { const q = (k + .5) / n * side / L, [X, Z] = at(s ? 1 - q : q); p('boardwalk', X, y, Z, r, [1, 1, side / n / 3]); } for (const t of [0, 1]) { const [X, Z] = at(t), ox = Math.cos(r) * 1.7, oz = -Math.sin(r) * 1.7; p('lamp', X + ox, height(X + ox, Z + oz), Z + oz); lamp(X + ox, Z + oz, 6); } });
  }
}
export const places18 = () => P ||= places();
