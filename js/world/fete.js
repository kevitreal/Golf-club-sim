// Paved walks between the stands, the tents and the television trucks of the valley club, laid over the grass so they follow the ground.
import * as THREE from '../three.js';
import { height, tourAt, inCity } from './ground.js';
import { PM } from './models.js';
// when it is there, how wide, along which points
const HOME = [
  [u => u.stand || u.tent, 2.1, [[-54.6, 61.4], [-60, 62.4], [-67, 62.5], [-74, 62.3], [-78.6, 60.6], [-81.5, 57.2], [-86, 55.3], [-93, 54.6], [-100, 53.2], [-106, 52.5], [-110.5, 52.6]]],
  [u => u.tent, 2, [[-110.5, 42.5], [-110.5, 48], [-110.5, 54], [-110.5, 60], [-110.7, 65], [-113, 67], [-118, 67.1], [-123.5, 67.1]]], [u => u.tent, 1.7, [[-110.5, 52.6], [-117, 52.6], [-123.5, 52.6]]],
  [u => u.stand || u.tent > 2 || u.tv, 2.1, [[-66.6, -7.6], [-69.5, -11.5], [-74, -16.4], [-80.5, -20.4], [-90, -19.8], [-99.5, -17.9], [-104.6, -14.6], [-106, -10.6], [-109.5, -8.4], [-117, -8.1]]], [u => u.stand || u.tent > 2 || u.tv, 2, [[-117, -8.1], [-118.6, -3], [-118.2, 2], [-117.6, 6.6]]],
  [u => u.tv, 2.4, [[-117, -8.1], [-125, -8.6], [-134, -8.9], [-144, -8.8], [-151, -9.2], [-156, -11.4], [-158, -14.6], [-158, -17.8]]],
], CITY = [ // the tents by the lake over the avenue, and the television yard
  [u => u.land && u.tent, 2.1, [[314.6, 88.6], [307, 89], [304.3, 92.5], [304.2, 98], [304.6, 105], [303.2, 113], [299, 120], [293, 125], [286, 127.2], [279, 129], [272.5, 132.4], [265.5, 133], [257.4, 131.8]]], [u => u.land && u.tent, 1.7, [[295.4, 123.4], [296.4, 128], [296.6, 133], [296.1, 138.6]]], [u => u.land && u.tent > 2, 1.7, [[269.9, 108.6], [270, 113.3], [270.8, 119], [272.8, 125], [275.6, 130.6]]],
  [u => u.land && u.tent > 1, 1.9, [[267.4, 166], [271, 164.4], [276, 163], [282.6, 162.8]]], [u => u.land && u.tv > 2, 2.4, [[284, -42.2], [290, -42.4], [297, -42.4], [304, -42.2], [315, -41.2]]],
], PAD = { gs1: [5.3, -2.5, -4.6], gs2: [9, -4.7, -7], gs3: [12, -6.7, -9.3] }, PAVE = 12, CONC = 5, on = u => (u.holes || 0) >= 6, WAYS = () => inCity() ? CITY : HOME;
const near = (x, z, L) => { let m = 1e9; for (let i = 1; i < L.length; i++) { const [a, b] = L[i - 1], dx = L[i][0] - a, dz = L[i][1] - b, t = Math.max(0, Math.min(1, ((x - a) * dx + (z - b) * dz) / (dx * dx + dz * dz))); m = Math.min(m, Math.hypot(x - a - t * dx, z - b - t * dz)); } return m; };
export const fair = (x, z, r) => x > 255 && CITY.some(([, w, L]) => near(x, z, L) < w / 2 + r);
export const fete = (x, z, r = 1) => x < -52 && x > -162 && z > -24 && z < 72 && HOME.some(([, w, L]) => near(x, z, L) < w / 2 + r);
const round = (L, step = .8) => { const P = [], n = L.length, c = (a, b, d, e, t) => .5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t * t + (3 * b - a - 3 * d + e) * t * t * t); for (let i = 0; i < n - 1; i++) { const a = L[Math.max(0, i - 1)], b = L[i], d = L[i + 1], e = L[Math.min(n - 1, i + 2)], m = Math.ceil(Math.hypot(d[0] - b[0], d[1] - b[1]) / step); for (let j = 0; j < m; j++) P.push([c(a[0], b[0], d[0], e[0], j / m), c(a[1], b[1], d[1], e[1], j / m)]); } P.push(L[n - 1]); return P; };
const COL = ['#a8634d', '#e6dcc4'].map(h => { const c = new THREE.Color(h); return [c.r, c.g, c.b].map(v => Math.round(Math.sqrt(v) * 255)); });
let mesh = null, key = '';
export function lay(u, group) { // one mesh for all of it
  const W = on(u) ? WAYS().filter(([f]) => f(u)) : [], S = on(u) ? tourAt().pos.filter(([m, , , , lo, hi, tr]) => PAD[m] && (u[tr] || 0) >= lo && (u[tr] || 0) <= hi) : []; const k = W.length + '|' + S.map(a => a.slice(0, 3)).join(); if (k === key && (mesh?.parent === group || !mesh)) return; key = k; if (mesh) { mesh.parent?.remove(mesh); mesh.geometry.dispose(); mesh = null; } if (!W.length && !S.length) return;
  // the grass is drawn in flat pieces that cut across hollows, so look a little way around as well
  const top = (x, z) => { let h = height(x, z); for (const [a, b] of [[1.6, 0], [0, 1.6], [1.2, 1.2], [1.2, -1.2]]) h = Math.max(h, (height(x + a, z + b) + height(x - a, z - b)) / 2); return h; };
  const P = [], C = [], A = [], U = [], I = [], v = (x, z, lift, k, s, t) => { P.push(x, top(x, z) + lift, z); C.push(...COL[k], 235); A.push(k ? CONC : PAVE, 0, 0, 255); U.push(s / 1.5, t / 1.5); return P.length / 3 - 1; };
  let mine = null; const inside = (p, q) => W.some(([, w, L]) => L !== mine && near((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, L) < w / 2 - .05);
  const strip = (A0, B0, lift, k, w) => { let a = -1, b = -1, t = 0; A0.forEach((p, i) => { const q = B0[i]; if (i) t += Math.hypot((p[0] + q[0] - A0[i - 1][0] - B0[i - 1][0]) / 2, (p[1] + q[1] - A0[i - 1][1] - B0[i - 1][1]) / 2); const c = v(p[0], p[1], lift, k, 0, t), d = v(q[0], q[1], lift, k, w, t); if (i && !(k && inside(p, q))) I.push(a, b, c, b, d, c); a = c; b = d; }); };
  const ribbon = (L, w, lift) => { const N = L.map((p, i) => { const a = L[Math.max(0, i - 1)], b = L[Math.min(L.length - 1, i + 1)], dx = b[0] - a[0], dz = b[1] - a[1], l = Math.hypot(dx, dz) || 1; return [dz / l, -dx / l]; }), off = d => L.map((p, i) => [p[0] + N[i][0] * d, p[1] + N[i][1] * d]), h = w / 2, e = .17, n = Math.max(1, Math.round((w - 2 * e) / .9)); for (let j = 0; j < n; j++) strip(off(-h + e + (w - 2 * e) * (j + 1) / n), off(-h + e + (w - 2 * e) * j / n), lift, 0, (w - 2 * e) / n); strip(off(-h + e), off(-h), lift + .025, 1, e); strip(off(h), off(h - e), lift + .025, 1, e); };
  for (const [m, x, z, r] of S) { const [w, a, b] = PAD[m], c = Math.cos(r), s = Math.sin(r), n = Math.ceil(w * 2 / .9), L = []; for (let i = 0; i <= n; i++) { const X = -w + 2 * w * i / n, Z = (a + b) / 2; L.push([x + c * X + s * Z, z - s * X + c * Z]); } mine = null; ribbon(L, a - b, .09); }
  W.forEach(([, w, L], i) => { mine = L; ribbon(round(L), w, .11 + i * .012); });
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('pu', new THREE.Float32BufferAttribute(U, 2)); g.setAttribute('pc', new THREE.BufferAttribute(new Uint8Array(C), 4, true)); g.setAttribute('pl', new THREE.BufferAttribute(new Uint8Array(A), 4, true)); g.setIndex(I); g.computeVertexNormals(); mesh = new THREE.Mesh(g, PM); mesh.receiveShadow = true; mesh.name = 'fete'; group.add(mesh);
}
// lamps along the walks, and where people stroll
export const lamps = u => on(u) ? WAYS().filter(([f]) => f(u)).flatMap(([, w, L], k) => { const P = round(L), O = []; for (let i = 9; i < P.length - 6; i += 17) { const [x, z] = P[i], [a, b] = P[i + 1], l = Math.hypot(a - x, b - z) || 1, s = (i + k) % 2 ? 1 : -1; O.push([x + (b - z) / l * s * (w / 2 + .55), z - (a - x) / l * s * (w / 2 + .55)]); } return O; }) : [];
export const strolls = u => on(u) ? WAYS().filter(([f]) => f(u)).map(([, w, L]) => [w, round(L)]) : [];
