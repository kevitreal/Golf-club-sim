// Bunkers with real depth: a rolled lip of grass, a face under it and a floor of raked sand, built from the edge of each one (js/sim/bunkers.js).
// The ground's own picture is cut away inside the edge, so what you see is a hollow. A club gives a list: { p: [x, z, x, z, ...] the edge, h: its hole, l: the bunker level it comes with, d: [x, z] which way its high face looks out, k: its kind }
import * as THREE from '../three.js';
import { U, LIT } from './models.js'; import { GU, FRAG, setDrop, ground, TARGETS } from './ground.js'; import { inside } from '../sim/bunkers.js';
export const SAND = { group: new THREE.Group(), key: '' };
const sm = (a, b, v) => { v = Math.min(1, Math.max(0, (v - a) / (b - a))); return v * v * (3 - 2 * v); }, hs = (a, b = 0) => { const s = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return s - Math.floor(s); };
// what a bunker looks like at a place on its edge, and how deep the sand lies at a place inside it
function plan(b, lv) {
  if (b.pl && b.lv === lv) return b.pl; const P = []; for (let i = 0; i < b.p.length; i += 2) P.push([b.p[i], b.p[i + 1]]); let A = 0; P.forEach(([x, z], i) => { const [c, d] = P[(i + 1) % P.length]; A += x * d - c * z; }); if (A < 0) P.reverse(); A = Math.abs(A) / 2;
  const n = P.length, N = P.map((_, i) => { const [a, c] = P[(i + n - 1) % n], [d, e] = P[(i + 1) % n], l = Math.hypot(d - a, e - c) || 1; return [(e - c) / l, -(d - a) / l]; }), hi = [b.d[0], b.d[1] - (b.l ? .75 : .3)], dl = Math.hypot(...hi) || 1, D = [hi[0] / dl, hi[1] / dl], X = P.map(p => p[0]), Z = P.map(p => p[1]), box = [Math.min(...X), Math.min(...Z), Math.max(...X), Math.max(...Z)];
  const size = Math.sqrt(A), rev = lv > 3 && b.k !== 3 && (b.k === 1 || b.l === 0), deep = (b.k === 1 ? 1.05 : b.k === 3 ? 1.0 : rev ? 1.1 : .85) * Math.min(1, size / 4.6), side = N.map(([a, c]) => sm(-.45, .8, a * D[0] + c * D[1])), F = side.map((s, i) => deep * (rev ? .10 + .82 * s : .05 + .40 * s) * (.9 + .2 * hs(i >> 2, P[0][0]))), lip = side.map((s, i) => .07 + .17 * s + .03 * hs(i, 3)), back = F.map(f => rev ? .10 + .10 * f : .14 + .7 * f);
  const near = (x, z) => { let m = 1e9, k = 0, q = 0; for (let i = 0; i < n; i++) { const [a, c] = P[i], [d, e] = P[(i + 1) % n], X = d - a, Z = e - c, t = Math.min(1, Math.max(0, ((x - a) * X + (z - c) * Z) / (X * X + Z * Z || 1))), v = (a + X * t - x) ** 2 + (c + Z * t - z) ** 2; if (v < m) { m = v; k = i; q = t; } } const j = (k + 1) % n, L = R => R[k] + (R[j] - R[k]) * q; return [L(F), L(back), L(side), P[k][0] + (P[j][0] - P[k][0]) * q + N[k][0] * .1, P[k][1] + (P[j][1] - P[k][1]) * q + N[k][1] * .1]; };
  const floor = (x, z, d) => { const [f, w, s] = near(x, z); return [f - .07 + (deep - f + .07) * (1 - Math.exp(-Math.max(0, d - w) / 1.15)) - .05 * (hs(Math.round(x * 2), Math.round(z * 2)) - .5) * .5, s, w]; };
  b.lv = lv; return b.pl = { P, N, n, box, near, size, rev, deep, side, F, lip, back, floor };
}
const ROLL = [[1.25, -.05, 0], [.72, .30, .45], [.30, .86, .8], [.04, 1, 1], [-.09, .80, 1]]; // the lip, from the turf outside to its edge: metres out, how high, how much of it is there
function mesh(L, lv) {
  const pos = [], dat = [], I = [], v = (x, y, z, a, b, c, d) => { pos.push(x, y, z); dat.push(a, b, c, d); return pos.length / 3 - 1; };
  for (const b of L) {
    const { P, N, n, box, near, size, rev, deep, side, F, lip, back, floor } = plan(b, lv), g = P.map(([x, z]) => ground(x, z)), seed = P[0][0] + P[0][1];
    const ring = (cols) => { const k0 = cols[0][0], m = cols.length; for (let i = 0; i < n; i++) { const j = (i + 1) % n; for (let c = 0; c < m - 1; c++) { const a = cols[c][i], e = cols[c][j], p = cols[c + 1][i], q = cols[c + 1][j]; I.push(a, e, p, e, q, p); } } };
    ring(ROLL.map(([o, h, t]) => P.map(([x, z], i) => { const X = x + N[i][0] * o, Z = z + N[i][1] * o; return v(X, (o > .2 ? ground(X, Z) : g[i]) + (h < 0 ? h : h * lip[i]), Z, 0, t, side[i], hs(i, seed)); }))); // grass
    ring([[-.07, l => l * .78, 0], [-.10, () => -.10, .12], [null, 0, .5], [null, 1, 1], [null, 2, 1.1]].map(([o, h, t]) => P.map(([x, z], i) => { const f = F[i], q = o ?? (h === 0 ? -(.10 + (back[i] - .10) * .5) : h === 1 ? -back[i] : -back[i] - .12), y = typeof h === 'function' ? h(lip[i]) : h === 0 ? -f * (rev ? .55 : .62) : h === 1 ? -f : -f - .25; return v(x + N[i][0] * q, g[i] + y, z + N[i][1] * q, 1, rev ? 1 : 0, side[i], t * f); }))); // the face under it
    const st = b.k === 3 ? .62 : .5, W = Math.ceil((box[2] - box[0] + 1.2) / st), H = Math.ceil((box[3] - box[1] + 1.2) / st), G = new Int32Array((W + 1) * (H + 1)).fill(-1), S = new Float32Array((W + 1) * (H + 1)); // the sand
    for (let j = 0; j <= H; j++) for (let i = 0; i <= W; i++) S[j * (W + 1) + i] = inside(P, box[0] - .6 + i * st, box[1] - .6 + j * st);
    const at = (i, j) => { const k = j * (W + 1) + i; if (G[k] >= 0) return G[k]; let x = box[0] - .6 + i * st, z = box[1] - .6 + j * st, d = S[k]; if (d < .16) { const q = near(x, z); x = q[3]; z = q[4]; d = 0; } const [y, s, w] = floor(x, z, d); return G[k] = v(x, ground(x, z) - y, z, 2, d - w, s, hs(seed, 5)); }; // the outer dots sit on the edge itself, so the sand ends in a clean curve
    for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) { const k = j * (W + 1) + i; if (Math.max(S[k], S[k + 1], S[k + W + 1], S[k + W + 2]) < .02) continue; const a = at(i, j), e = at(i + 1, j), p = at(i, j + 1), q = at(i + 1, j + 1); I.push(a, p, e, e, p, q); }
    const isles = []; if (b.k === 3) for (let t = 0, m = 0; t < 60 && m < 1 + (size > 9 ? 1 : 0); t++) { const x = box[0] + hs(t, seed) * (box[2] - box[0]), z = box[1] + hs(t, seed + 9) * (box[3] - box[1]), d = inside(P, x, z); if (d < 2.1 || (m && Math.hypot(x - b.is[0], z - b.is[1]) < 5)) continue; b.is = [x, z]; m++; isles.push([x, z, ground(x, z), Math.min(1.8, d - .95)]); const r0 = Math.min(1.8, d - .95), y0 = ground(x, z), A = []; for (let i = 0; i < 18; i++) A.push(r0 * (1 + .24 * Math.sin(i / 18 * 12.57 + t) + .14 * Math.sin(i / 18 * 18.85 + seed))); // an island of turf
      const C = [[1.1, -deep - .1, .3], [1, -deep + .16, 1], [.84, -deep + .38, 1], [.45, -deep + .55, 1], [.02, -deep + .60, 1]].map(([k, y, e]) => A.map((r, i) => v(x + Math.cos(i / 18 * 6.2832) * r * k, y0 + y, z + Math.sin(i / 18 * 6.2832) * r * k, 0, e, .8, hs(i, t)))); for (let c = 0; c < 4; c++) for (let i = 0; i < 18; i++) { const j = (i + 1) % 18; I.push(C[c][i], C[c + 1][i], C[c][j], C[c][j], C[c + 1][i], C[c + 1][j]); } }
    // blades along the edge: short and green, and golden fescue once it has been let grow
    const tall = lv > 4, blade = (X, y, Z, nx, nz, gold, r, e) => { const h = gold ? .26 + .34 * hs(r, e) : .07 + .08 * hs(r, e), a = hs(e, r) * 6.28, w = gold ? .026 : .018, o = gold ? .1 : .05, lx = Math.cos(a) * h * .45 - nx * o, lz = Math.sin(a) * h * .45 - nz * o, cx = Math.cos(a + 1.57) * w, cz = Math.sin(a + 1.57) * w, k = gold ? 1 : 0, A = v(X - cx, y, Z - cz, 3, 0, k, r), B = v(X + cx, y, Z + cz, 3, 0, k, r), C = v(X + lx * .4 - cx * .7, y + h * .62, Z + lz * .4 - cz * .7, 3, .6, k, r), E = v(X + lx * .4 + cx * .7, y + h * .62, Z + lz * .4 + cz * .7, 3, .6, k, r), T = v(X + lx, y + h, Z + lz, 3, 1, k, r); I.push(A, B, C, B, E, C, C, E, T); };
    for (let i = 0; i < n; i++) { const [x, z] = P[i], [c, d] = P[(i + 1) % n], [nx, nz] = N[i], s = side[i], m = tall ? 4 + Math.round(13 * s * (hs(i >> 2, seed) > .35 ? 1 : .3)) : 4; for (let q = 0; q < m; q++) { const r = hs(i * 7.3 + q, seed), e = hs(q * 3.1 + i, seed + 4), gold = tall && s > .2 && q > 1, o = gold ? .05 + e * e * 1.5 : .02 + e * .16, X = x + (c - x) * r + nx * o, Z = z + (d - z) * r + nz * o; blade(X, (o > .2 ? ground(X, Z) : g[i]) + lip[i] * (o < .3 ? .85 : o < .8 ? .4 : .05), Z, nx, nz, gold, r, e); } }
    for (const [x, z, y0, r0] of isles) for (let q = 0; q < (tall ? 60 : 24); q++) { const a = q * 2.4, r = Math.sqrt((q + .5) / (tall ? 60 : 24)) * r0 * .92; blade(x + Math.cos(a) * r, y0 - deep + .55 - .42 * (r / r0) ** 2.4, z + Math.sin(a) * r, 0, 0, tall && q % 4 > 0, hs(q, seed), hs(seed, q)); }
  }
  const G = new THREE.BufferGeometry(); G.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); G.setAttribute('dat', new THREE.Float32BufferAttribute(dat, 4)); G.setIndex(I); G.computeVertexNormals(); G.computeBoundingSphere(); return G;
}
let MAT = null; function material() {
  if (MAT) return MAT; const m = MAT = new THREE.MeshStandardMaterial({ roughness: 1, metalness: 0, side: THREE.DoubleSide, shadowSide: THREE.DoubleSide });
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, U, GU); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 dat;varying vec4 vD;varying vec3 vWp;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvD=dat;vWp=(modelMatrix*vec4(position,1.)).xyz;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec4 vD;uniform vec4 uLit,uZv,uZp,uCou;uniform float uBow;' + FRAG).replace('#include <map_fragment>', `
vec2 P=vWp.xz;float fw=max(fwidth(P.x),fwidth(P.y)),l1=texture2D(uTurf,P*.31).g/.105,l2=texture2D(uTurf,P*.043+.3).g/.105,l4=texture2D(uTurf,P*1.1+vWp.y*.7).g/.105;float ds=mix(1.,.72,uWet);vec3 c;gR=.95;
if(vD.x<.5){ // turf: longer and darker than the cut beside it, thin at its outer edge so that it runs into the ground
if(vD.y<.62&&vD.y*1.75<l4*.62+hsh(floor(P*26.))*.30)discard;
float l3=texture2D(uTurf,P*.0091+.7).g/.105,tx=mix(1.,l1,.55)*mix(1.,l2,.5)*mix(1.,l3,.5);c=mix(vec3(.108,.152,.043),vec3(.078,.150,.040),vD.y*.8)*tx*mix(1.,l4,clamp(1.3-fw*7.,.12,.75));c=mix(c,mix(vec3(.17,.165,.058),vec3(.31,.25,.105),clamp(l4*1.1-.45,0.,1.))*mix(1.,l2,.4),step(4.5,uBk)*smoothstep(.3,.9,vD.z)*smoothstep(.55,1.25,l2*.6+l4*.5)*(.35+.4*vD.y));c*=mix(vec3(1.),vec3(1.32,1.10,.72),uDry*.5);
}else if(vD.x<1.5){ // the face: stacked turf, or soil under the lip and then grass
float h=vD.w;if(vD.y>.5){float y=h/.095+(l2-1.)*.35,f=fract(y),q=smoothstep(.0,.22+fw*6.,f)*smoothstep(1.,.80-fw*3.,f);vec3 a=mix(vec3(.100,.082,.042),vec3(.150,.168,.062),hsh(vec2(floor(y),floor(P.x*.8+P.y*.6)))*.7+.2);c=mix(vec3(.070,.052,.028),a,mix(q,.72,clamp(fw*14.-.3,0.,1.)))*mix(1.,l4,.55);}
else c=mix(vec3(.175,.125,.070),mix(vec3(.075,.128,.038),vec3(.125,.160,.052),l2*.6),smoothstep(.08,.22,h+(l4-1.)*.05))*mix(1.,l4,.6);
c*=mix(.58,1.,smoothstep(.0,.30,h));
}else if(vD.x<2.5){ // sand, raked along the edge
float sd=vD.y,rk=sin((sd+(l2-1.)*.35)*(uBk>.5?26.:14.)),near=clamp(1.15-fw*16.,0.,1.);vec3 a=mix(vec3(.46,.345,.205),vec3(.52,.405,.255),min(uBk,1.));if(uBk>1.5)a=vec3(.56,.450,.295);c=a*(.90+.12*l1)*(.955+.045*l2);c*=1.+rk*(uBk>.5?.10:.045)*near;c*=1.+.10*(l4-1.)*near;
c*=mix(mix(.80,.50,vD.z),1.,smoothstep(-.1,.95+.5*vD.z,sd));c=mix(c,c*vec3(.86,.82,.78),.35*smoothstep(1.,2.6,sd)*(1.-vD.z*.4));gR=.9;
}else{ // blades
c=mix(mix(vec3(.060,.125,.034),vec3(.125,.190,.055),vD.y),mix(vec3(.160,.150,.050),vec3(.52,.40,.185),vD.y*(.6+.5*vD.w)),vD.z)*(.75+.5*vD.w);}
c=mix(c,c*uWarm,.5);diffuseColor.rgb=c*ds;`).replace('#include <roughnessmap_fragment>', 'float roughnessFactor=gR;').replace('#include <lights_fragment_end>', LIT('vWp'));
  }; return MAT;
}
// the sand beside the chipping green, and round the flags of the valley's range. The ground's picture has the same shapes (bnk in ground.js)
const oval = (x, z, a, b, t, s, gx, gz) => { const P = [], C = Math.cos(t), S = Math.sin(t); for (let i = 0; i < 40; i++) { const q = i / 40 * 6.28318, r = 1 + .07 * Math.sin(2 * q + s) + .05 * Math.sin(3 * q + s * 2), u = a * r * Math.cos(q), v = b * r * Math.sin(q) + .42 * b * (u * u / (a * a) - .35); P.push(x + u * C - v * S, z + u * S + v * C); } const l = Math.hypot(gx - x, gz - z); return { p: P, h: -1, l: 0, k: 0, d: [(gx - x) / l, (gz - z) / l] }; };
export function practice(u, site) {
  const L = [], [x, z] = { coast: [-32, -30], city: [-1.5, -2] }[site] || [0, 0]; if (u.chip) { L.push([-54.9, 42, 2.8, 1.7, .8688, 1]); if (u.chip > 1) L.push([-70.6, 42.3, 3, 1.7, -.9828, 2], [-60, 57.6, 3.5, 1.7, 2.934, 3]); } const A = L.map(b => oval(b[0] + x, b[1] + z, b[2], b[3], b[4], b[5], -62 + x, 48 + z));
  if (site === 'home' && u.targets > 1) for (const [a, b, r] of TARGETS) { const o = r * 1.1 + 2.9; A.push(oval(a - .8915 * o, b - .4530 * o, 3.1, 1.8, -1.1007, a, a, b), oval(a + .8440 * o, b - .5364 * o, 2.6, 1.6, 1.0046, b, a, b)); } return A;
}
// where the ground gives way: for whoever stands, drives or plays from there
let CELLS = {}; const drop = (x, z) => { const L = CELLS[(x / 12 | 0) + ',' + (z / 12 | 0)]; if (!L) return 0; for (const b of L) { const B = b.pl.box; if (x < B[0] || x > B[2] || z < B[1] || z > B[3]) continue; const d = inside(b.pl.P, x, z); if (d > 0) return b.pl.floor(x, z, d)[0] * sm(0, .3, d); } return 0; };
export function sand(list, holes, lv, more = []) { // the bunkers of the holes that are open, and those of the practice ground
  const C = list ? list.filter(b => b.h < holes && b.l <= lv) : [], L = C.concat(more), key = C.length + '|' + lv + '|' + (L[0]?.p[0] || 0) + '|' + holes + '|' + more.length; GU.uCut.value = C.length ? 1 : 0; if (key === SAND.key) return; SAND.key = key;
  for (const m of [...SAND.group.children]) { SAND.group.remove(m); m.geometry.dispose(); } CELLS = {}; const by = {}; for (const b of L) { plan(b, lv); (by[b.h] ||= []).push(b); const B = b.pl.box; for (let i = B[0] / 12 | 0; i <= (B[2] / 12 | 0); i++) for (let j = B[1] / 12 | 0; j <= (B[3] / 12 | 0); j++) (CELLS[i + ',' + j] ||= []).push(b); for (const q of [[B[0], B[1]], [B[2], B[3]], [B[0], B[3]], [B[2], B[1]]]) { const k = (q[0] / 12 | 0) + ',' + (q[1] / 12 | 0); if (!(CELLS[k] ||= []).includes(b)) CELLS[k].push(b); } }
  for (const h in by) { const m = new THREE.Mesh(mesh(by[h], lv), material()); m.castShadow = m.receiveShadow = true; m.userData.own = 1; SAND.group.add(m); } setDrop(L.length ? drop : null);
}
