// The balls that never stop: down the clear column in the great hall, along the pipe over every floor, and down to the basket of each bay.
// Every ball runs along one straight piece for ever, and the pieces join, so nothing has to be worked out per frame.
import * as THREE from '../three.js';
import { U } from './models.js'; import { CX, PUB, cols, floorY, FH, storeys } from '../sim/places.js';
const PIPE = 2.98, BACK = -2.55, TOP = new THREE.IcosahedronGeometry(.062, 1), SMALL = new THREE.IcosahedronGeometry(.058, 1);
const MAT = new THREE.MeshStandardMaterial({ color: 0xfdfcf6, roughness: .38, emissive: 0xfff6e0, emissiveIntensity: .22 });
MAT.onBeforeCompile = s => { s.uniforms.uTime = U.uTime; s.vertexShader = 'uniform float uTime;attribute vec3 aA,aB;attribute vec2 aQ;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\ntransformed+=mix(aA,aB,fract(aQ.x+uTime*aQ.y));'); };
function mesh(base, L) { // L: [from, to, phase, turns a second]
  const g = new THREE.InstancedBufferGeometry(); g.index = base.index; g.setAttribute('position', base.attributes.position.clone()); g.setAttribute('normal', base.attributes.normal.clone()); const n = L.length, A = new Float32Array(n * 3), B = new Float32Array(n * 3), Q = new Float32Array(n * 2); L.forEach(([a, b, p, v], i) => { A.set(a, i * 3); B.set(b, i * 3); Q[i * 2] = p; Q[i * 2 + 1] = v; });
  g.setAttribute('aA', new THREE.InstancedBufferAttribute(A, 3)); g.setAttribute('aB', new THREE.InstancedBufferAttribute(B, 3)); g.setAttribute('aQ', new THREE.InstancedBufferAttribute(Q, 2)); g.instanceCount = n; const m = new THREE.Mesh(g, MAT); m.frustumCulled = false; m.userData.own = 1; return m;
}
export function pour(G, u, shift) { // one mesh for each floor, so that a floor can be lifted away
  if (!u.falls || !u.atrium) return; const at = (x, y, z) => { const [a, b] = shift(x, z); return [x + a, y, z + b]; }, hopper = (u.mats || 0) > 2, rd = (() => { let s = 5; return () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296; })();
  for (let f = 0; f < storeys(u); f++) {
    const y = floorY(f), L = [], run = (a, b, gap, v) => { const d = Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]), n = Math.max(1, Math.round(d / gap)); for (let i = 0; i < n; i++) L.push([a, b, i / n, v / d]); };
    const C = new Set(cols(u, f)); for (const s of [-1, 1]) { run(at(s * .7, y + PIPE, -2.5), at(s * 6, y + PIPE, BACK), .26, 1.5); const X = [...CX.keys()].filter(c => s * CX[c] > 6 && (C.has(c) || u.sports && f === 4 && PUB.includes(c))).sort((a, b) => s * (CX[a] - CX[b])), far = X[X.length - 1]; for (const c of X) { run(at(CX[c] - s * 1.5, y + PIPE, BACK), at(CX[c] + (c === far ? s * .9 : s * 1.5), y + PIPE, BACK), .26, 1.5); const g = X[X.indexOf(c) + 1]; if (g !== undefined && s * (CX[g] - CX[c]) > 3.1) run(at(CX[c] + s * 1.5, y + PIPE, BACK), at(CX[g] - s * 1.5, y + PIPE, BACK), .26, 1.5); } }
    for (const c of C) { const x = CX[c], P = hopper ? [[-.94, PIPE, BACK], [-.94, 2.6, -1.75], [-.94, 2.1, -1.5], [-.94, .55, -1.28]] : [[-1, PIPE, BACK], [-1, 2.75, -2.38], [-1, .72, -2.35]]; for (let i = 1; i < P.length; i++) run(at(x + P[i - 1][0], y + P[i - 1][1], P[i - 1][2]), at(x + P[i][0], y + P[i][1], P[i][2]), .3, 1.5); }
    const W = []; for (let i = 0; i < 90; i++) { const a = rd() * 6.283, r = .6 * Math.sqrt(rd()), x = Math.cos(a) * r, z = -2.15 + Math.sin(a) * r; W.push([at(x, y + FH + .02, z), at(x, y + (f ? .02 : .75), z), rd(), (1.5 + rd() * .35) * (f ? 1 : 1.2)]); }
    for (const m of [mesh(SMALL, L), mesh(TOP, W)]) { m.userData.fl = f; G.add(m); }
  }
}
