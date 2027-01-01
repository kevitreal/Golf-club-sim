// Lighter to draw from far off. Big sets of copies are split by place so what is out of sight is skipped, and as the camera climbs every model hands over to a plainer one: the same points, with the detail smaller than a pixel or so left out.
import * as THREE from '../three.js';
const CELL = [0, .15, .3, .52], DONE = new WeakMap(), WAIT = [];
// plainer: points that share a small cube, a side and a colour become one, and the triangles that close up are dropped
function plain(g, c) {
  const P = g.attributes.position, N = g.attributes.normal, L = g.attributes.pl, K = g.attributes.pc || g.attributes.col, I = g.index.array, n = P.count, to = new Uint32Array(n), M = new Map(), q = L ? 1 : .6, k = 1 / (c * q), u = g.userData.unit || 1;
  for (let i = 0; i < n; i++) {
    const x = N.getX(i), y = N.getY(i), z = N.getZ(i), a = Math.abs(x), b = Math.abs(y), d = Math.abs(z), s = a > b && a > d ? x > 0 ? 0 : 1 : b > d ? y > 0 ? 2 : 3 : z > 0 ? 4 : 5;
    const f = (v) => Math.floor(v * u * k + 512.5) & 1023, h = ((((f(P.getX(i)) * 1024 + f(P.getY(i))) * 1024 + f(P.getZ(i))) * 8 + s) * 16 + (L ? L.getX(i) * 255 + .5 & 15 : 0)) * 64 + (K ? (K.getX(i) * 3.99 | 0) * 16 + (K.getY(i) * 3.99 | 0) * 4 + (K.getZ(i) * 3.99 | 0) : 0), w = M.get(h); if (w === undefined) M.set(h, to[i] = i); else to[i] = w;
  }
  const O = new I.constructor(I.length); let m = 0; for (let i = 0; i < I.length; i += 3) { const a = to[I[i]], b = to[I[i + 1]], e = to[I[i + 2]]; if (a === b || b === e || a === e) continue; O[m++] = a; O[m++] = b; O[m++] = e; }
  if (m > I.length * .86 || !m) return g; const r = new THREE.BufferGeometry(); for (const a in g.attributes) r.setAttribute(a, g.attributes[a]); r.setIndex(new THREE.BufferAttribute(O.slice(0, m), 1)); g.boundingSphere || g.computeBoundingSphere(); g.boundingBox || g.computeBoundingBox(); r.boundingSphere = g.boundingSphere; r.boundingBox = g.boundingBox; return r;
}
const fit = m => m.isMesh && !m.userData.own && !m.userData.low && m.geometry.index && m.geometry.attributes.normal && !m.geometry.attributes.normal.isInterleavedBufferAttribute && m.material.type === 'MeshStandardMaterial';
let level = 0, todo = 1;
export const restless = () => { todo = 1; };
export function ready(ms) { const t = performance.now(); while (WAIT.length && performance.now() - t < ms) { const g = WAIT.pop(), D = DONE.get(g); for (let i = 1; i < 4; i++) D[i] = plain(g, CELL[i]); } todo = 1; return WAIT.length; }
// once a frame: pick the level, and get a few plain models ready while there is time
export function sift(view, groups) {
  const ppm = view.h * 2.166 / view.d, L = ppm > 9.8 ? 0 : ppm > 5.3 ? 1 : ppm > 3.1 ? 2 : 3; if (L !== level) { level = L; todo = 1; }
  if (WAIT.length) ready(2.5);
  if (!todo) return 0; todo = 0; const big = [0, .55, 1.1, 2][L];
  for (const G of groups) G.traverse(m => {
    if (!fit(m)) return; const g = m.userData.g || (m.userData.g = m.geometry); let D = DONE.get(g); if (!D) { DONE.set(g, D = [g]); g.boundingSphere || g.computeBoundingSphere(); if (g.index.count > 240) WAIT.push(g); }
    m.geometry = D[L] || g; m.userData.cs ??= m.castShadow; m.castShadow = m.userData.cs && (!L || g.boundingSphere.radius * (g.userData.unit || 1) > big);
  }); return 1;
}
// many copies over a wide place: one list for each square of the map
export function squares(L, tris, at = a => a, size = 130) {
  if (L.length < 6 || L.length * tris < 9000) return [L]; const M = {}; for (const a of L) { const p = at(a); (M[Math.floor((p[0] + 65) / size) + ',' + Math.floor((p[1] + 65) / size)] ||= []).push(a); } return Object.values(M);
}
