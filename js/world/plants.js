// Planting for the open ground: islands with a small tree, shrubs, flower drifts, long grass. Every plant has one fixed place.
// After anything is built or opened, each place is checked again and a plant steps aside for paths, buildings, holes and the ways people walk.
import * as THREE from '../three.js';
import { fete } from './fete.js';
import { SETS, PM } from './models.js'; import { squares } from './far.js';
import { GU, LAND, PAVED, height } from './ground.js';
import { SITE, trails, shift } from '../sim/places.js'; import { claims } from '../sim/lanes.js';
export const PLANTS = { group: new THREE.Group(), by: {}, rules: {} };
const D = new THREE.Object3D(), C = new THREE.Color(), rng = s => () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296;
// a plan gives: tiers [[kinds, radius, apart, tries, [x0, z0, x1, z1], need]...], open(x, z) metres of free ground before anything is built, trees to keep off
// need: 'near' only beside a path, 'far' only well away from one
const inBox = (x, z, r, [a, b, c, d]) => x > a - r && x < c + r && z > b - r && z < d + r;
// ---------- home: what the land drawing says about holes, sand, water and cart paths
let PIX = null; const layer = t => { const i = t.image, c = document.createElement('canvas'); c.width = i.width; c.height = i.height; const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(i, 0, 0); return { w: i.width, h: i.height, d: x.getImageData(0, 0, i.width, i.height).data }; };
const HOMENO = [[-48, -14, 48, 205], [-77, 5, -47, 66], [-94, -116, 150, -46.5], [-8.5, -172, 8.5, -110]];
export function homeOpen(x, z, r = 0) {
  for (const b of HOMENO) if (inBox(x, z, r, b)) return -1; if (claims(x, z, 1) || fete(x, z, r + .9)) return -1; PIX ||= [layer(GU.uA.value), layer(GU.uB.value), layer(GU.uC.value)];
  let bt = 9; for (const [X, Z] of LAND.tour?.bt || []) bt = Math.min(bt, Math.hypot(X - x, Z - z) - 7); const u = (x + 360) / 720, v = (z + 170) / 400; if (u < 0 || v < 0 || u >= 1 || v >= 1) return 4; const g = (P, k) => (P.d[((v * P.h | 0) * P.w + (u * P.w | 0)) * 4 + k] / 255 - .5) * 16, [A, B, C] = PIX; return Math.min(bt, -Math.max(g(A, 0) + 2.2, g(A, 1) + 3.5, g(A, 2) + 1, g(B, 2) + 2.5, g(B, 0) + .8, g(B, 1) + 1, g(C, 0) + 1, g(C, 1) + 1, g(C, 2) + 2.5));
}
const hs = (i, j) => { const v = Math.sin(i * 127.1 + j * 311.7) * 43758.5453; return v - Math.floor(v); }, drift = (x, z) => { x /= 19; z /= 15; const i = Math.floor(x), j = Math.floor(z), u = x - i, v = z - j, a = u * u * (3 - 2 * u), b = v * v * (3 - 2 * v); return (hs(i, j) * (1 - a) + hs(i + 1, j) * a) * (1 - b) + (hs(i, j + 1) * (1 - a) + hs(i + 1, j + 1) * a) * b; }; // plants gather where this is high
const SMALL = { 0: .34, 2: .42, 3: .56, 4: .26, 6: .34, 7: .62, 8: .42 }; // full-grown trees, cut down to garden size
export const greens = () => [[-77, 5, -47, 34], [-77, 34, -47, 66]].map(([a, b, c, d]) => { const [x, z] = shift((a + c) / 2, (b + d) / 2); return [a + x, b + z, c + x, d + z]; }); // the practice greens, wherever this club has them
// a tier: [kinds, radius, smallest, largest, apart, only this near a path, only where the drifts are this high, or this low]
export const VILLAGE = [[['plIsleA', 'plIsleB'], 2.5, .95, 1.3, 8.2, 0, .46], [['plIsleB', 'plIsleA'], 2.5, .6, .8, 7.5, 3.9], [['plDrift'], 1.6, .85, 1.15, 7, 3.9], [['plBox', 'plPink', 'plWhite', 'plGrass', 'plBox'], 1.15, .8, 1.3, 3.1, 0, .48], [['plGrass', 'plRough', 'plRough'], 1.5, .7, 1.25, 3.3, 0, 0, .36], [['plIsleA', 'plIsleB'], 2.5, .7, 1.05, 10.2], [['plBox', 'plWhite', 'plGrass', 'plPink'], 1.15, .8, 1.15, 5.4]], WOODS = [[['plWild', 'plWild', 'plBox'], 1.25, 1, 1.9, 5, 0, .5], [['plWild', 'plRough'], 1.5, .8, 1.3, 11]];
PLANTS.rules.home = { seed: 11, trees: [3, 3, 7, 3, 2], open: homeOpen, grounds: [
  [[-78, -46, 78, 200], 1.25, VILLAGE],
  [[-345, -118, 345, 215], 3, [[['plRough', 'plRough', 'plWild'], 1.5, 1, 1.9, 4.2, 0, .60], [['plWild', 'plBox', 'plWild', 'plPink', 'plWhite'], 1.25, 1.1, 2, 5, 0, .66], [['plWild', 'plRough'], 1.5, .8, 1.3, 15]]]] };
// ---------- every spot a plant could have, in a fixed order, with the ground that is free there before anything is built
function spots(id, trees) {
  const R = PLANTS.rules[id], rd = rng(R.seed), T = {}; for (const t of trees) (T[(t[1] / 8 | 0) + ',' + (t[2] / 8 | 0)] ||= []).push(t);
  return R.grounds.map(([[x0, z0, x1, z1], step, tiers]) => { const L = []; for (let z = z0; z < z1; z += step) for (let x = x0; x < x1; x += step) { const X = x + rd() * step, Z = z + rd() * step, a = rd(), b = rd(), c = rd(), o = Math.min(4, R.open(X, Z)); if (o < .9) continue; let t = 9; for (const i of [-1, 0, 1]) for (const j of [-1, 0, 1]) for (const q of T[((X / 8 | 0) + i) + ',' + ((Z / 8 | 0) + j)] || []) t = Math.min(t, Math.hypot(q[1] - X, q[2] - Z) - (q[3] || 1) * .5); if (t > .8) L.push([X, Z, a, b, c, o, t]); }
    for (let i = L.length - 1; i > 0; i--) { const j = rd() * (i + 1) | 0;[L[i], L[j]] = [L[j], L[i]]; } return { L, tiers }; });
}
// ---------- the ground that is taken: one box for every model that has been put down
const box = new THREE.Box3(), M4 = new THREE.Matrix4();
function taken(groups) {
  const B = {}, add = (x0, z0, x1, z1) => { for (let i = Math.floor((x0 - 4) / 12); i <= (x1 + 4) / 12; i++) for (let j = Math.floor((z0 - 4) / 12); j <= (z1 + 4) / 12; j++) (B[i + ',' + j] ||= []).push([x0, z0, x1, z1]); };
  for (const g of groups) g.traverse(m => { if (!m.isMesh || m.userData.own || m.userData.keep || m.userData.plants || m.userData.L) return; const b = m.geometry.boundingBox; if (!b) return; const n = m.isInstancedMesh ? m.count : 1; if (!m.isInstancedMesh) m.updateMatrixWorld(); for (let i = 0; i < n; i++) { if (m.isInstancedMesh) m.getMatrixAt(i, M4); else M4.copy(m.matrixWorld); box.copy(b).applyMatrix4(M4); if (box.min.y > 3 || box.max.y < -1 || box.max.x - box.min.x > 130) continue; add(box.min.x, box.min.z, box.max.x, box.max.z); } });
  return (x, z) => { let d = 4; for (const [a, b, c, e] of B[Math.floor(x / 12) + ',' + Math.floor(z / 12)] || []) { const q = Math.hypot(Math.max(a - x, 0, x - c), Math.max(b - z, 0, z - e)); if (q < d) d = q; } return d; };
}
export function replant(groups, trees, sites = [], u = {}) {
  const id = SITE.id, R = PLANTS.rules[id]; for (const k in PLANTS.by) PLANTS.by[k].group.visible = k === id; if (!R || !SETS.plBox) return null;
  const P = PLANTS.by[id] ||= { group: PLANTS.group.add(new THREE.Group()).children.at(-1), G: spots(id, trees), M: {}, trees: [] }, on = taken(groups), W = trails(u), put = {}, own = [];
  const walk = (x, z) => { let m = 16; for (const [a, b, c, d] of W) { const dx = c - a, dz = d - b, t = Math.min(1, Math.max(0, ((x - a) * dx + (z - b) * dz) / (dx * dx + dz * dz || 1))), q = (a + dx * t - x) ** 2 + (b + dz * t - z) ** 2; if (q < m) m = q; } return Math.sqrt(m) - .9; };
  for (const { L, tiers } of P.G) {
    const F = []; for (const [x, z, a, b, c, o, t] of L) { const q = -PAVED.at(x, z), f = Math.min(o, q - .35, on(x, z) - .3, walk(x, z), ...sites.map(([X, Z]) => Math.hypot(X - x, Z - z) - 7), R.shut ? R.shut(x, z) : 9); if (f > .8) F.push([x, z, a, b, c, f, t, q]); }
    const N = {}, near = (x, z, r, gap) => { for (let i = Math.floor(x / 16) - 1; i < Math.floor(x / 16) + 2; i++) for (let j = Math.floor(z / 16) - 1; j < Math.floor(z / 16) + 2; j++) for (const [X, Z, g, R] of N[i + ',' + j] || []) if ((X - x) ** 2 + (Z - z) ** 2 < (g === gap ? gap : Math.max(R + r + .5, gap * .62)) ** 2) return 1; return 0; };
    for (const [kinds, r0, s0, s1, gap, side, lim, low] of tiers) for (const q of F) { const [x, z, a, b, c, f, t, pv] = q, s = s0 + (s1 - s0) * b, r = r0 * s, isle = kinds[0].startsWith('plIsle'); if (f < r || (side && pv > side) || (lim && drift(x, z) < lim) || (low && drift(x, z) > low) || t < (isle ? r + .6 : r * .8) || near(x, z, r, gap)) continue;
      const k = kinds[a * kinds.length | 0]; (put[k + '@' + (x < -80 ? 0 : x < 80 ? 1 : 2)] ||= []).push([x, z, s, c * 6.28]); (N[Math.floor(x / 16) + ',' + Math.floor(z / 16)] ||= []).push([x, z, gap, r]); if (isle) { const T = R.trees || [3, 3, 7, 3, 2], k = T[c * T.length | 0]; own.push([k, x, z, (.8 + .45 * a) * (s < .9 ? .8 : 1) * (SMALL[k] || .5), 0]); } }
  }
  let n = 0; for (const k in P.M) { P.group.remove(P.M[k]); P.M[k].dispose(); } P.M = {};
  for (const k in put) for (const [nr, A] of squares(put[k], SETS[k.split('@')[0]].index.count / 3, a => a, 190).entries()) { const kind = k.split('@')[0], m = P.M[k + nr] = new THREE.InstancedMesh(SETS[kind], PM, A.length); n += A.length; A.forEach(([x, z, s, ry], i) => { D.position.set(x, height(x, z) - .03, z); D.rotation.set(0, ry, 0); D.scale.setScalar(s); D.updateMatrix(); m.setMatrixAt(i, D.matrix); const c = .88 + ((x * 7 + z * 13 | 0) & 31) / 140; m.setColorAt(i, C.setRGB(c, c, c * .97)); }); m.castShadow = !/plRough|plWild|plDrift/.test(kind); m.receiveShadow = true; m.userData.plants = 1; m.computeBoundingSphere(); P.group.add(m); }
  P.n = n; P.trees = own; return P;
}
