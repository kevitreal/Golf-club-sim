// The city round the third club: blocks of buildings, pavements, the railway, and the traffic. Nothing here is ever touched by the player; it is there to be looked at.
import * as THREE from '../three.js';
import { PM, TOWNMAT, OPEN, SETS, U } from './models.js';
import { along, bend, pathLen } from '../sim/places.js'; import { draw, person, frame } from './people.js';
const PI = Math.PI, cl = (v, a = 0, b = 1) => v < a ? a : v > b ? b : v, D = new THREE.Object3D(), C = new THREE.Color(), o1 = {};
// ---------- the street plan: avenues every 71 m one way and 81 m the other. The club fills six blocks by four
export const GX = 214 / 3, GZ = 80.75, OX = -212, OZ = -111, NSX = i => OX + GX * i, EWZ = j => OZ + GZ * j, HALF = [4.4, 5.4], BLOCK = [-204.8, -102.8, 208.8, 204.8];
export const SQUARES = [[-1, 1], [6, 2], [2, -2], [-2, -1], [8, 0]], RAIL = 241; // blocks left open, with a little park on them; the railway's middle line
const inClub = (i, j) => i >= 0 && i < 6 && j >= 0 && j < 4, half = j => j ? HALF[0] : HALF[1];
// ---------- things that stand still. Only what the camera can see is handed to the graphics card
const SETTLED = []; let seen = ''; const hash2 = (a, b) => { const v = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return v - Math.floor(v); };
function stand(G, k, L, o = {}) { // L: [x, y, z, turn, size, colour]
  if (!L.length || !SETS[k]) return; const g = SETS[k]; g.boundingSphere || g.computeBoundingSphere(); g.boundingBox || g.computeBoundingBox(); const s = g.boundingSphere, h = g.boundingBox.max.y, n = L.length, m = new THREE.InstancedMesh(g, o.mat || PM, n), M = new Float32Array(n * 16), P = new Float32Array(n * 4), c = L[0][5] !== undefined ? new Float32Array(n * 3) : null;
  L.forEach(([x, y, z, r = 0, q = 1, col], i) => { D.position.set(x, y, z); D.rotation.set(0, r, 0); Array.isArray(q) ? D.scale.set(...q) : D.scale.setScalar(q); D.updateMatrix(); D.matrix.toArray(M, i * 16); P.set([x, y + s.center.y, z, s.radius * (Array.isArray(q) ? Math.max(...q) : q) + h * (o.reach ?? .8)], i * 4); if (c) C.set(col).toArray(c, i * 3); });
  m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); m.instanceMatrix.array.set(M); if (c) { m.setColorAt(0, C); m.instanceColor.array.set(c); m.instanceColor.setUsage(THREE.DynamicDrawUsage); } m.frustumCulled = false; m.castShadow = o.cast !== false; m.receiveShadow = true; G.add(m); SETTLED.push({ m, M, P, c, n, far: o.far || 1e9, cast: o.cast !== false && o.far < 1e9 });
}
const fr = new THREE.Frustum(), pm = new THREE.Matrix4(), sp = new THREE.Sphere();
export function cull(cam, t, d) {
  pm.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse); const e = pm.elements, key = e[0].toFixed(3) + e[12].toFixed(1) + e[13].toFixed(1) + e[14].toFixed(1) + e[8].toFixed(3); if (key === seen) return; seen = key; fr.setFromProjectionMatrix(pm);
  for (const S of SETTLED) { let k = 0; if (S.cast) S.m.castShadow = d < 330; if (d < S.far) { const A = S.m.instanceMatrix.array, B = S.c && S.m.instanceColor.array; for (let i = 0; i < S.n; i++) { sp.center.fromArray(S.P, i * 4); sp.radius = S.P[i * 4 + 3]; if (!fr.intersectsSphere(sp)) continue; for (let j = 0; j < 16; j++) A[k * 16 + j] = S.M[i * 16 + j]; if (B) for (let j = 0; j < 3; j++) B[k * 3 + j] = S.c[i * 3 + j]; k++; } } S.m.count = k; S.m.visible = k > 0; if (k) { S.m.instanceMatrix.needsUpdate = true; if (S.c) S.m.instanceColor.needsUpdate = true; } }
}
// ---------- the blocks. Each has two rows of buildings back to back, one facing each street
const SIZE = { rowA: [17.2, 18], rowB: [20.6, 18.6], loft: [24.2, 24.2], beaux: [22.6, 22.6], prewar: [26.4, 26.4], theatre: [26.6, 26.6], shops: [28.4, 12], ware: [30.2, 24], church: [16.8, 30], deco: [30.4, 30.4], glass: [28.4, 28.4], slab: [38, 26], homes_: [26, 26], pencil: [17, 17], office: [34.2, 28.2] };
const TALL = [['deco', 'loft'], ['glass', 'prewar'], ['pencil', 'slab'], ['homes_', 'glass'], ['office', 'rowB'], ['prewar', 'deco'], ['slab', 'rowA'], ['beaux', 'homes_'], ['pencil', 'rowA', 'rowB']];
const MIDS = [['rowA', 'rowA', 'rowA'], ['beaux', 'loft'], ['rowB', 'rowA', 'rowA'], ['prewar', 'loft'], ['church', 'rowB', 'rowA'], ['theatre', 'rowB'], ['office', 'rowB'], ['loft', 'shops'], ['homes_', 'beaux'], ['rowA', 'prewar']];
const LOWS = [['shops', 'shops'], ['ware', 'rowB'], ['shops', 'loft'], ['ware', 'loft'], ['rowA', 'shops'], ['rowB', 'ware']], EDGE = [['glass', 'office'], ['slab', 'rowB'], ['ware', 'loft'], ['pencil', 'office'], ['rowB', 'ware'], ['loft', 'glass']];
// a wash over the walls, so that two of a kind side by side are not twins
const WASH = ['#ffffff', '#f2e6d6', '#e4dccd', '#d9d3cc', '#fff3e2', '#ead6c8', '#dfe2e2', '#f6eee6', '#cfc7bd'];
const YARDS = [], DEPTH = k => SIZE[k][1];
// the little parks: a square of stone tables in the middle, and something to do on each side of it
const PARKS = SQUARES.flatMap(([i, j], n) => { const x = OX + GX * (i + .5), z = OZ + GZ * (j + .5), K = ['playpark', 'dogrun', 'allot', 'yardC'], at = [[0, -19.5, 0], [0, 19.5, PI], [-18.5, 0, PI / 2], [18.5, 0, -PI / 2]], o = [[0, 1, 2, 3], [2, 0, 1, 3], [1, 2, 3, 0], [0, 2, 3, 1], [1, 0, 2, 3]][n]; return [['chess', x, z, n * 1.3, 7, 6], ...o.map((k, q) => { const [a, b, r] = at[q]; if (k === 3 && q < 2) return ['playpark', x + a, z + b, r, 8, 5.5]; const [w, h] = { playpark: [8, 5.5], dogrun: [8.4, 6], allot: [9.4, 5], yardC: [13.4, 4.8] }[K[k]]; return [K[k], x + a, z + b, r, q > 1 ? h : w, q > 1 ? w : h]; })]; });
export function blocks(G) {
  YARDS.length = 0; const deep = [], R = (() => { let s = 90211; return () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296; })(), B = {}, hoard = [], put = (k, x, z, r) => { (B[k] || (B[k] = [])).push([x, 0, z, r, 1, WASH[R() * WASH.length | 0]]); };
  const row = (x0, x1, zf, face, L) => { const W = L.reduce((a, k) => a + SIZE[k][0], 0), gap = L.length > 1 ? Math.min(3, (x1 - x0 - W) / (L.length - 1)) : 0; let x = (x0 + x1) / 2 - (W + gap * (L.length - 1)) / 2; for (const k of R() < .5 ? L : [...L].reverse()) { const [w, d] = SIZE[k]; deep.push([x, x + w, zf, face, d]); put(k, x + w / 2, zf - face * d / 2, face > 0 ? 0 : PI); if ((k === 'loft' || k === 'office' || k === 'ware') && R() < .34) hoard.push([x + w / 2, { loft: 26.2, office: 38.2, ware: 10.4 }[k], zf - face * d / 2 + 4]); x += w + gap; } };
  const yard = (i, j, x0, x1, z0, z1) => { const near = i > -3 && i < 8 && j > -3 && j < 6, D = deep.splice(0); if (!near) return; for (const s of [0, 1]) { const c = x0 + (x1 - x0) * (s ? .745 : .255), m = f => Math.max(0, ...D.filter(q => q[3] === f && q[0] < c + 12.5 && q[1] > c - 12.5).map(q => q[4])), a = z0 + m(-1), b = z1 - m(1), h = hash2(i * 2 + s, j), K = ['yardA', 'yardD', 'yardC', 'yardB', 'yardA']; if (b - a < 9.4) continue; const n = b - a > 19.4 ? 2 : 1; for (let q = 0; q < n; q++) { const k = K[Math.floor(h * 5 + q * 2 + i) % 5 < 0 ? 0 : Math.abs(Math.floor(h * 5 + q * 2 + i)) % 5]; YARDS.push([k, c, n > 1 ? (a + b) / 2 + (q ? 4.75 : -4.75) : (a + b) / 2, q ? PI : 0]); } } };
  let last = [], pick = T => { let q; do q = T[R() * T.length | 0]; while (last.includes(q)); last = [q, ...last].slice(0, 3); return q; };
  for (let j = -4; j < 6; j++) for (let i = -4; i < 10; i++) {
    if (inClub(i, j)) continue; const x0 = NSX(i) + 7.2, x1 = NSX(i + 1) - 7.2, z0 = EWZ(j) + half(j) + 2.8, z1 = EWZ(j + 1) - half(j + 1) - 2.8; if (SQUARES.some(s => s[0] === i && s[1] === j)) continue;
    if (j === 4) { // south of the club the houses are low, and the railway runs behind them
      row(x0, x1, z0, -1, pick([['shops', 'shops'], ['shops', 'shops'], ['shops', 'rowA']])); if (i % 2 === 0) row(x0, x1, z1, 1, pick([['ware', 'rowB'], ['ware', 'shops'], ['ware', 'loft']])); else row(x0, x1, z1, 1, pick(LOWS)); yard(i, j, x0, x1, z0, z1); continue;
    }
    const out = j < -3 || i < -3 || i > 8 || j > 4, T = out ? EDGE : j < 0 && i > -2 && i < 8 ? TALL : MIDS; row(x0, x1, z1, 1, j === -1 && i > -1 && i < 6 ? [TALL[0], TALL[7], TALL[2], ['theatre', 'prewar'], TALL[1], TALL[4]][i] : pick(T)); row(x0, x1, z0, -1, pick(T === TALL && R() < .4 ? MIDS : T)); yard(i, j, x0, x1, z0, z1);
  }
  const lowrise = new Set(['shops', 'rowA', 'ware']); for (const k in B) stand(G, k, B[k], { mat: TOWNMAT, reach: lowrise.has(k) ? .9 : .75 });
  const a = [], w = GX / 6; for (let x = NSX(-5); x < NSX(11); x += w) a.push([x, 0, RAIL, 0, [w / 12, 1, 1]]); stand(G, 'viaduct', a, { mat: TOWNMAT }); boards(G, hoard);
}
// rooftop advertisements, for things nobody can buy
const ADS = [['#7a2a28', '#f6e7c6', 'PELL & FITCH', 'Pianos. Delivered by crane.'], ['#1d2a3c', '#f2c86a', 'The Night Owl', 'Late trains, every twelve minutes'], ['#f1e6cf', '#23412f', 'Wrenfield', 'The country, forty minutes away'], ['#27504a', '#f3e9cf', 'LUMLEY TEA', 'Steeped since 1871'], ['#c98a2b', '#1b1f22', 'Marchetti Hats', 'Keep it on.'], ['#2b2f36', '#e6d9b8', 'Stagmoor', 'Reginald Pike is waiting']];
function boards(G, L) {
  if (!L.length) return; const W = 512, H = 216, c = document.createElement('canvas'); c.width = W; c.height = H * ADS.length; const g = c.getContext('2d'); ADS.forEach(([bg, ink, a, b], i) => { const y = i * H; g.fillStyle = bg; g.fillRect(0, y, W, H); g.strokeStyle = ink; g.globalAlpha = .5; g.lineWidth = 3; g.strokeRect(14, y + 14, W - 28, H - 28); g.globalAlpha = 1; g.fillStyle = ink; g.textAlign = 'center'; g.textBaseline = 'middle'; let s = 84; do g.font = `600 ${s -= 4}px "Cormorant Garamond", Georgia, serif`; while (g.measureText(a).width > W - 70); g.fillText(a, W / 2, y + 92); g.font = 'italic 500 32px "Cormorant Garamond", Georgia, serif'; g.fillText(b, W / 2, y + 160); });
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; const P = [], Q = [], I = []; L.forEach(([x, y, z], i) => { const n = P.length / 3, v1 = 1 - (i % ADS.length) / ADS.length, v0 = v1 - 1 / ADS.length; P.push(x - 4.5, y + 2.3, z + .22, x + 4.5, y + 2.3, z + .22, x + 4.5, y + 6.1, z + .22, x - 4.5, y + 6.1, z + .22); Q.push(0, v0, 1, v0, 1, v1, 0, v1); I.push(n, n + 1, n + 2, n, n + 2, n + 3); });
  const q = new THREE.BufferGeometry(); q.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); q.setAttribute('uv', new THREE.Float32BufferAttribute(Q, 2)); q.setIndex(I); q.computeVertexNormals(); const m = new THREE.Mesh(q, new THREE.MeshStandardMaterial({ map: t, roughness: .8, emissive: 0xffffff, emissiveMap: t, emissiveIntensity: 0 })); m.onBeforeRender = () => { m.material.emissiveIntensity = .05 + .6 * U.uNight.value; }; G.add(m); stand(G, 'billboard', L.map(([x, y, z]) => [x, y, z, 0]), { far: 600 });
}
// ---------- what stands on the pavements
export const LAMPS = [];
export function streets(G) {
  const R = (() => { let s = 417; return () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296; })(), lamp = [], sig = [], bits = { hydrant: [], mailbox: [], kiosk_: [], shelter: [], bike: [] }, E = [], N = [];
  for (let i = -2; i < 9; i++) for (let j = -3; j < 6; j++) {
    const X = NSX(i), Z = EWZ(j), h = half(j);
    for (const t of [.2, .5, .8]) { const x = X + GX * t, z = Z + GZ * t; if (!(j > 0 && j < 4 && i >= 0 && i < 6)) for (const s of [-1, 1]) lamp.push([x, 0, Z + s * (h + .75), 0]); if (!(i > 0 && i < 6 && j >= 0 && j < 4)) for (const s of [-1, 1]) lamp.push([X + s * (HALF[0] + .75), 0, z, PI / 2]); }
    const west = !(j > 0 && j < 4 && i > 0 && i < 7), east = !(j > 0 && j < 4 && i >= 0 && i < 6), north = !(i > 0 && i < 6 && j > 0 && j < 5), south = !(i > 0 && i < 6 && j >= 0 && j < 4); if (!west && !east || !north && !south) continue;
    if (i > -2 && i < 8 && j > -3 && j < 5) { const a = HALF[0] + .9, b = h + .9, put = (x, z, r, L) => { sig.push([x, 0, z, r]); const c = Math.cos(r), s = Math.sin(r); for (const q of [2.6, 4.3]) L.push([x + c * q + s * .18, 5.4, z - s * q + c * .18]); }; if (west) put(X + a, Z - b, -PI / 2, E); if (east && j) put(X - a, Z + b, PI / 2, E); if (north) put(X + a, Z + b, PI, N); if (south) put(X - a, Z - b, 0, N); }
    if (inClub(i, j)) continue; const k = R(); if (k < .5) bits.hydrant.push([X + GX * .36, 0, Z + h + .6, R() * 6]); if (k > .3 && k < .7) bits.mailbox.push([X + GX * .12, 0, Z + h + .8, PI]); if (k > .6 && k < .82) bits.kiosk_.push([X + GX * .72, 0, Z + h + 1.7, PI]); if (k > .7) bits.shelter.push([X + GX * .4, 0, Z - h - 1.5, 0]); if (k > .45) bits.bike.push([X + GX * .55, 0, Z + h + .8, PI / 2], [X + GX * .56, 0, Z + h + .8, PI / 2 + .1]);
  }
  for (let x = NSX(0) + 30; x < 200; x += GX) { bits.bike.push([x, 0, -104.9, PI / 2], [x + .7, 0, -104.9, PI / 2 - .1]); } bits.shelter.push([-60, 0, -104, PI], [150, 0, -104, PI]); bits.kiosk_.push([44, 0, -104.2, PI]);
  LAMPS.length = 0; LAMPS.push(...lamp); stand(G, 'stlamp', lamp, { far: 700 }); stand(G, 'signal', sig, { far: 520, cast: false }); for (const k in bits) stand(G, k, bits[k], { far: 420 });
  const g = new THREE.PlaneGeometry(.42, .42); [[E, 'ew'], [N, 'ns']].forEach(([L, k]) => { const m = new THREE.InstancedMesh(g, new THREE.MeshBasicMaterial({ side: THREE.DoubleSide, toneMapped: false }), L.length); L.forEach(([x, y, z], i) => { D.position.set(x, y + .4, z); D.rotation.set(-PI / 2, 0, 0); D.scale.setScalar(1); D.updateMatrix(); m.setMatrixAt(i, D.matrix); }); m.frustumCulled = false; G.add(m); LIGHTS[k] = m.material; m.userData.far = 1; BULBS.push(m); });
  // old railings round the whole of the ground, with a gate for cars and one by the metro
  const f = [], [x0, z0, x1, z1] = BLOCK, line = (ax, az, bx, bz, gaps = []) => { const L = Math.hypot(bx - ax, bz - az), n = Math.round(L / 6), r = Math.atan2(-(bz - az), bx - ax), s = L / n / 6; for (let i = 0; i < n; i++) { const t = (i + .5) / n, x = ax + (bx - ax) * t; if (gaps.some(([a, b]) => x > a && x < b)) continue; f.push([x, 0, az + (bz - az) * t, r, [s, 1, 1]]); } }; line(x0, z0 + .6, x1, z0 + .6, [[-113, -95], [8, 34]]); line(x1 - .5, z0, x1 - .5, z1); line(x1, z1 - .5, x0, z1 - .5); line(x0 + .5, z1, x0 + .5, z0); stand(G, 'ironfence', f, { far: 1100, reach: .5 });
}
const LIGHTS = {}, BULBS = [];
// ---------- traffic. The whole city keeps to one pair of signals: for half a minute's tick the cars going east and west move, then the others.
// On every green each car rolls exactly one block and stops behind the line again, so nobody ever meets.
const H = 9.5, FRONT = [0, 7.6, 20], LEN = { taxi: 4.7, bus: 11, van: 4.9, car0: 4.5, car1: 4.7, car2: 5.4, car3: 4.4 }, PAINT = ['#d9d6cc', '#22262a', '#8c9196', '#6f2a25', '#27405e', '#4c5a48', '#b9b2a2', '#f2f0ea', '#3a3d40'].map(h => new THREE.Color(h)), WHITE = new THREE.Color('#fff'); let fleet = null, folk = null;
const go = (t, late, slow = 0) => { t = cl((t - .5 - late) / (H - 3.4 - slow)); return t * t * (3 - 2 * t); };
function makeFleet(G) {
  const R = (() => { let s = 5511; return () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296; })(), L = [], kind = (slot, big) => { const k = R(); return big && slot === 1 && k < .2 ? 'bus' : k < .46 ? 'taxi' : k < .56 ? 'van' : 'car' + (R() * 4 | 0); }, car = (o, slot, big) => { const k = kind(slot, big); L.push({ ...o, slot, k, l: LEN[k], c: PAINT[R() * PAINT.length | 0], late: slot * .75 + R() * .25 }); };
  const I0 = -5, I1 = 11, J0 = -5, J1 = 7;
  const ew = (z, dir, fill, big) => { for (let b = 0; b < I1 - I0; b++) for (const s of [0, 1]) if (R() < fill * (s ? .6 : 1)) car({ ax: 0, line: z, dir, b, n: I1 - I0 }, s, big); }, ns = (i, dir, fill) => { for (let b = 0; b < J1 - J0; b++) for (const s of [0, 1]) if (R() < fill * (s ? .55 : 1)) car({ ax: 1, line: NSX(i) - dir * 2.2, dir, b, n: J1 - J0 }, s, 0); };
  ew(-111, 1, .6, 1); ew(-114.6, 1, .5); for (const j of [-3, -2, -1, 4, 5]) for (const d of [1, -1]) ew(EWZ(j) + d * 2.2, d, j === 4 ? .55 : .42, j === 4); for (const i of [-3, -2, -1, 0, 6, 7, 8, 9]) for (const d of [1, -1]) ns(i, d, i === 0 || i === 6 ? .55 : .4);
  // round and round a few blocks, for the streets that end at the club's railings
  const DIR = [[1, 0], [0, 1], [-1, 0], [0, -1]], at = (i, j, h) => h % 2 ? NSX(i) - DIR[h][1] * 2.2 : j === 0 ? -114.6 : EWZ(j) + DIR[h][0] * 2.2;
  for (const [i0, i1, j0, j1, cw] of [[1, 2, -2, 0, 0], [2, 3, -3, 0, 0], [3, 5, -1, 0, 0], [4, 5, -3, -1, 1], [-2, 0, 1, 2, 1], [-1, 0, 3, 4, 1], [6, 8, 1, 2, 1], [6, 7, 2, 3, 0], [1, 3, 4, 5, 1], [3, 4, 4, 5, 0], [4, 5, 4, 6, 1]]) {
    const P = [], T = cw ? [[i0, j0, 0, i1 - i0], [i1, j0, 1, j1 - j0], [i1, j1, 2, i1 - i0], [i0, j1, 3, j1 - j0]] : [[i0, j1, 0, i1 - i0], [i1, j1, 3, j1 - j0], [i1, j0, 2, i1 - i0], [i0, j0, 1, j1 - j0]]; for (const [i, j, h, n] of T) for (let q = 0; q < n; q++) P.push([i + DIR[h][0] * q, j + DIR[h][1] * q, h]);
    const M = P.length; for (let c = 0; c < 3; c++) { const k = kind(2), l = LEN[k], off = (i, j, h) => (h % 2 ? half(j) : HALF[0]) + 5.4 + FRONT[2] + l / 2, moves = P.map(([i, j, h], m) => { const h0 = P[(m + M - 1) % M][2], a = [i, j], b = [i + DIR[h][0], j + DIR[h][1]], A = at(a[0], a[1], h0), B = at(b[0], b[1], h), s = h0 % 2 ? [A, EWZ(a[1]) - DIR[h0][1] * off(...a, h0)] : [NSX(a[0]) - DIR[h0][0] * off(...a, h0), A], e = h % 2 ? [B, EWZ(b[1]) - DIR[h][1] * off(...b, h)] : [NSX(b[0]) - DIR[h][0] * off(...b, h), B], pts = h === h0 ? [s, e] : [s, h0 % 2 ? [A, B] : [B, A], e], path = h === h0 ? pts.map(p => [p[0], 0, p[1]]) : bend(pts, 7); return { ax: h0 % 2, path, L: pathLen(path) }; });
      const step = s => { for (const ax of [0, 1]) if (moves[s].ax === ax) s = (s + 1) % M; return s; }; let s = 0; for (let q = 0; q < 60; q++) s = step(s); const tab = [s]; for (let q = step(s); q !== s && tab.length < 60; q = step(q)) tab.push(q); L.push({ loop: moves, tab, off: Math.floor(c * tab.length / 3), slot: 2, k, l, c: PAINT[R() * PAINT.length | 0], late: 1.7 }); if (tab.length < 3) break; }
  }
  const P = {}; for (const c of L) { const q = P[c.k] || (P[c.k] = { n: 0 }); q.n++; } P.train = { n: 24 }; for (const k in P) { const m = P[k].m = new THREE.InstancedMesh(SETS[k], PM, P[k].n); m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); m.setColorAt(0, WHITE); m.frustumCulled = false; m.castShadow = true; m.receiveShadow = true; G.add(m); } fleet = { L, P };
}
export function traffic(G, vt, tgt, d, day) {
  if (!fleet) makeFleet(G); const { L, P } = fleet, cyc = vt / (2 * H), K = Math.floor(cyc), tp = (cyc - K) * 2 * H, far = d * 1.25 + 70, share = day ? 1 : .55; for (const k in P) P[k].i = 0;
  const add = (k, x, y, z, r, c) => { const q = P[k]; if (Math.abs(x - tgt.x) > far * 1.5 || z - tgt.z > far || tgt.z - z > far * 1.7 || q.i >= q.m.instanceMatrix.count) return; D.position.set(x, y, z); D.rotation.set(0, r, 0); D.scale.setScalar(1); D.updateMatrix(); D.matrix.toArray(q.m.instanceMatrix.array, q.i * 16); q.m.setColorAt(q.i++, c); };
  L.forEach((c, n) => {
    if (n % 20 >= share * 20) return; const col = /^car/.test(c.k) ? c.c : WHITE;
    if (c.loop) { let s = c.tab[(K + c.off) % c.tab.length], m = c.loop[s], f = 0; if (tp < H) { if (m.ax === 0) f = go(tp, c.late, .6); } else { if (m.ax === 0) m = c.loop[s = (s + 1) % c.loop.length]; if (m.ax === 1) f = go(tp - H, c.late, .6); } along(m.path, f * m.L, o1); return add(c.k, o1.x, 0, o1.z, o1.r, col); }
    const on = c.ax ? tp >= H : tp < H, f = on ? go(c.ax ? tp - H : tp, c.late) : c.ax ? 0 : 1, a = ((c.b + K) % c.n + c.n) % c.n, i = c.dir > 0 ? a : c.n - 1 - a, off = (q) => (c.ax ? half(q) : HALF[0]) + 5.4 + FRONT[c.slot] + c.l / 2, base = c.ax ? -5 : -5, p = c.ax ? EWZ : NSX, A = p(base + i) - c.dir * off(base + i), B = p(base + i + c.dir) - c.dir * off(base + i + c.dir), v = A + (B - A) * f; c.ax ? add(c.k, c.line, 0, v, c.dir > 0 ? 0 : PI, col) : add(c.k, v, 0, c.line, c.dir * PI / 2, col);
  });
  for (const s of [-1, 1]) for (let q = 0; q < 2; q++) { const h = ((vt * 15 + q * 760 + (s > 0 ? 300 : 0)) % 1520) - 760; for (let c = 0; c < 6; c++) add('train', s * (h - c * 17), 7.32, RAIL - s * 2.2, s * PI / 2, WHITE); }
  for (const k in P) { const { m, i } = P[k]; m.count = i; m.visible = i > 0; if (i) { m.instanceMatrix.needsUpdate = true; m.instanceColor.needsUpdate = true; } }
  const am = t => t > H - 1.6 ? '#ffb020' : '#35e07a'; LIGHTS.ew.color.set(tp < H ? am(tp) : '#ff3a28'); LIGHTS.ns.color.set(tp >= H ? am(tp - H) : '#ff3a28'); for (const m of BULBS) m.visible = d < 320;
  // people going by outside the railings
  if (d > 170) return; folk ||= Array.from({ length: 34 }, (_, i) => person(5200 + i * 13, i % 9 === 4 ? { kid: 1 } : {})); const walk = (i, x, z, r) => { if (Math.abs(x - tgt.x) > d * .9 || Math.abs(z - tgt.z) > d * .9) return; draw(folk[i], x, 0, z, r, frame.walk(vt * .66 + folk[i].ph)); };
  for (let i = 0; i < 34; i++) { if (i > 18 && !day) break; const s = i % 2 ? 1 : -1, v = vt * (1.1 + i % 5 * .09) + i * 61, q = i % 4; if (q < 2) { const x = ((v % 440) + 440) % 440 - 220; walk(i, s * x, -104.1 + (i % 3) * .55, s * PI / 2); } else if (q === 2) { const z = ((v % 318) + 318) % 318 - 106; walk(i, s * 0 + (i % 8 < 4 ? -206.2 : 210.2), s > 0 ? z : 106 - z, s > 0 ? 0 : PI); } else { const x = ((v % 440) + 440) % 440 - 220; walk(i, s * x, 206.4 + (i % 2) * .5, s * PI / 2); } }
}
// ---------- trees: [kind, x, z, size, height]. free(x, z, r) says whether the ground there is clear
export function groves(free) {
  const T = [], R = (() => { let s = 7741; return () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296; })(), ok = (x, z, r) => T.every(t => (t[1] - x) ** 2 + (t[2] - z) ** 2 > r * r);
  // along the pavements, where there is no lamp or shelter in the way
  for (let i = -2; i < 9; i++) for (let j = -2; j < 5; j++) { const X = NSX(i), Z = EWZ(j), k = (i * 3 + j * 5 + 40) % 4; for (const t of [.3, .42, .6, .7]) { if (!(j > 0 && j < 4 && i >= 0 && i < 6)) for (const s of [-1, 1]) { if (R() < .2 || j === 0 && s > 0) continue; T.push([k, X + GX * t, Z + s * (half(j) + 1.35), .36 + .10 * R(), 0]); } if (!(i > 0 && i < 6 && j >= 0 && j < 4)) for (const s of [-1, 1]) if (R() < .8) T.push([(k + 1) % 4, X + s * (HALF[0] + 1.35), Z + GZ * t, .36 + .10 * R(), 0]); } }
  for (const s of SCAFF) for (let q = T.length; q--;) if (Math.hypot(T[q][1] - s[0], T[q][2] - s[1]) < 7.6) T.splice(q, 1); PITS.length = 0; PITS.push(...T.map(t => [t[1], 0, t[2], 0]));
  for (const [i, j] of SQUARES) { const x = NSX(i) + GX / 2, z = EWZ(j) + GZ / 2; for (let q = 0; q < 26; q++) { const a = x + (R() - .5) * 52, b = z + (R() - .5) * 60; if (Math.hypot(a - x, b - z) > 9 && !PARKS.some(p => Math.abs(a - p[1]) < p[4] + 1 && Math.abs(b - p[2]) < p[5] + 1) && ok(a, b, 7)) T.push([R() * 4 | 0, a, b, .6 + .35 * R(), 0]); } }
  // the old course's own trees: a belt inside the railings, and clumps between the holes
  const n0 = T.length; for (let q = 0; q < 7000 && T.length - n0 < 430; q++) { const x = -200 + 404 * R(), z = -98 + 298 * R(), e = Math.min(x + 204, 208 - x, z + 102, 204 - z), belt = e < 14; if (!belt && R() < .72) continue; const r = belt ? 6.2 : 7.5; const f = free(x, z, belt ? 3.6 : 5); if (!f || !ok(x, z, r)) continue; const t = [[0, 1, 2, 0, 2, 3, 5][R() * 7 | 0], x, z, (.66 + .5 * R()) * (belt ? .9 : 1), 0]; if (f !== 1) t.cut = f; T.push(t); }
  return T;
}
// ---------- what fills the gaps: back yards, tables and flower beds on the pavements, guards round the trees, and a hedge behind the club's railings
const PITS = [], SCAFF = [[NSX(1) + GX * .40, EWZ(0) - HALF[1] - 1.5, 0], [NSX(5) + GX * .40, EWZ(4) + HALF[0] + 1.5, PI], [NSX(0) - HALF[0] - 1.5, EWZ(2) + GZ * .4, PI / 2], [NSX(7) - HALF[0] - 1.5, EWZ(0) + GZ * .4, PI / 2]];
export function fillers(G) {
  const B = {}, put = (k, x, z, r = 0, q = 1) => (B[k] ||= []).push([x, 0, z, r, q]), R = (() => { let s = 2203; return () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296; })();
  for (const [k, x, z, r] of YARDS) put(k, x, z, r); for (const [k, x, z, r] of PARKS) put(k, x, z, r); for (const [x, z, r] of SCAFF) put('scaffold', x, z, r);
  const clear = (x, z) => SCAFF.every(s => Math.hypot(s[0] - x, s[1] - z) > 11);
  for (let i = -2; i < 8; i++) for (let j = -2; j < 5; j++) { if (inClub(i, j)) continue; const X = NSX(i), Z = EWZ(j), sides = [[t => [X + GX * t, Z + half(j), 0, 1], PI, j], [t => [X + GX * t, EWZ(j + 1) - half(j + 1), 0, -1], 0, j + 1], [t => [X + HALF[0], Z + GZ * t, 1, 0], -PI / 2, 9], [t => [NSX(i + 1) - HALF[0], Z + GZ * t, -1, 0], PI / 2, 9]], park = SQUARES.some(s => s[0] === i && s[1] === j);
    sides.forEach(([at, r], n) => { for (const t of [.25, .65, .75, .36]) { const [x, z, a, b] = at(t), k = R(); if (!clear(x, z) || n < 2 && t === .36) continue; if (!park && k < .22 && t < .7 && t !== .36) put('cafe', x + a * 1.62, z + b * 1.62, r, [.84, 1, .9]); else if (k < .62 && !(n === 0 && t === .75)) put('kerbbed', x + a * .74, z + b * .74, r, [t === .36 || t === .65 ? .8 : .96, 1, 1]); else if (k > .86) put('newsbox', x + a * .75, z + b * .75, r); } }); }
  for (const t of [.25, .65, .75]) for (let i = 1; i < 6; i++) if (!(i === 1 && t > .5)) put('kerbbed', NSX(i) + GX * t, EWZ(0) + HALF[1] + .72, 0, [.9, 1, 1]);
  // behind the railings, all the way round, but for the two gates
  const [x0, z0, x1, z1] = BLOCK, bed = (x, z, r) => put('railbed', x, z, r, [1.01, .9 + .2 * R(), 1]); for (let x = x0 + 4.4; x < x1 - 3; x += 6) { if (!(x > -117 && x < -91) && !(x > 4 && x < 38)) bed(x, z0 + 2.1, 0); bed(x, z1 - 2.1, PI); } for (let z = z0 + 7; z < z1 - 5; z += 6) { bed(x0 + 2.1, z, PI / 2); bed(x1 - 2.1, z, -PI / 2); }
  stand(G, 'treepit', PITS, { far: 560, cast: false }); for (const k in B) stand(G, k, B[k], { far: { railbed: 1100, kerbbed: 640, cafe: 640, newsbox: 420, scaffold: 900 }[k] || 820, reach: .5, cast: k !== 'kerbbed' });
}
export const fitOpen = () => OPEN.uOpen.value.set(...BLOCK);
