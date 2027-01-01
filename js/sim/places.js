// Where things stand, and how people walk between them. Shared by the simulation and the 3D view. Metres; x right, z towards the camera.
export const bayX = i => -22.5 + 3 * (i % 16), UPY = 4;
export const ORDER = [7, 8, 6, 9, 5, 10, 4, 11, 3, 12, 2, 13, 1, 14, 0, 15], UPORDER = [15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0].map(i => i + 16);
export const WALK = [[-46, -13.9], [-51, -13.5], [-54.6, -10.6], [-55.2, -5], [-54.3, 1], [-50.3, 7.6], [-48.5, 17], [-49.3, 25], [-51.2, 31.5], [-51.3, 37.5], [-50.6, 45], [-51.2, 52]]; // the garden path past the practice greens
// The car park. A drive comes down the middle from the gate to one aisle, later two, with a drive at each side joining them. Cars keep to the right.
export const AISLE = [-61, -77.6], SIDE = 40.5, BAYZ = -55.6; // BAYZ: the lay-by where the valets work
export const LOT = []; // x, z, which way the parked car faces, aisle (2: along the side drives)
for (const [z, x0, h, a] of [[-55.2, 4.5, 0, 0], [-66.7, 7.5, Math.PI, 0], [-71.9, 7.5, 0, 1], [-83.3, 7.5, Math.PI, 1]]) for (let x = x0; x < 35; x += 3) for (const s of [-1, 1]) LOT.push([s * x, z, h, a]);
for (let k = 0; k < 6; k++) for (const s of [-1, 1]) LOT.push([s * 46, -65.5 - 3 * k, s * Math.PI / 2, 2]);
export const spaces = u => [42, 82, 94][u.park || 0], layby = (i, u) => !!u.valet && LOT[i][1] === -55.2 && Math.abs(LOT[i][0]) < 12; // the lay-by takes six spaces
const N = {
  lotL: [-28, -45], lotM: [0, -45], lotR: [28, -45], L1: [-28, -30], L2: [-28, -14], R1: [28, -30], R2: [28, -14], PL: [-31, -10.4], Pa: [-24, -10.4], Pb: [-12, -10.4], P0: [0, -10.4], Pc: [12, -10.4], Pd: [22, -10.4], PR: [31, -10.4],
  hut: [1.2, -13.6], kiosk: [22, -11.4], club: [0, -21], court: [0, -12.6], snack: [-20.5, -12.4], vend1: [-13, -12.2], vend2: [12.5, -12.2], X1: [-36, -13.8], grill: [-42, -14.6], bar: [-52.4, -13], putt: [-54.3, 1], chip: [-51.3, 37.5], W1: [-50.3, 7.6], W2: [-48.5, 17], W3: [-49.3, 25], X2: [-55, -6], shop: [34.5, -19], X3: [34.5, -13.9], barn: [54, -21], tee1: [58, -10], X4: [46, -13.9], acad: [36.5, -8.2], pit: [-50.5, -4], coffee: [-8.2, -12.9], fire: [-41.4, -9.6], Y1: [49.4, -8.6], clinic: [49.4, 4.4], mini: [61.4, 7.6], repair: [43.6, -21.4], S1: [-49.8, -16.6], spa: [-50.2, -23.4], R3: [28, -34.9], lounge: [43.5, -35], tee10: [-70, -20], stairs: [24.95, -9.6]
};
const E = 'lotL-lotM lotM-lotR lotL-L1 L1-L2 lotR-R3 R3-R1 R3-lounge R1-R2 L2-PL L2-Pa PL-Pa Pa-Pb Pb-P0 P0-Pc Pc-Pd Pd-PR R2-Pd R2-PR R2-X3 P0-court court-hut court-club court-Pb court-Pc Pd-kiosk Pc-vend2 Pb-vend1 Pa-snack L2-snack L2-X1 X1-grill grill-bar X1-PL bar-X2 X2-pit X2-putt putt-W1 W1-W2 W2-W3 W3-chip X3-shop X3-X4 X4-barn X4-tee1 barn-tee1 PR-acad X3-acad Pb-coffee court-coffee X1-fire PL-fire X4-Y1 Y1-tee1 Y1-clinic clinic-mini X4-repair grill-S1 bar-S1 S1-spa bar-tee10 X2-tee10 Pd-stairs PR-stairs'.split(' ').map(e => e.split('-'));
export const NODES = N;
const adj = {}; for (const k in N) adj[k] = []; for (const [a, b] of E) { const d = Math.hypot(N[a][0] - N[b][0], N[a][1] - N[b][1]); adj[a].push([b, d]); adj[b].push([a, d]); }
const memo = {};
export function route(a, b) { // shortest list of points between two named places
  const k = a + '>' + b; if (memo[k]) return memo[k]; const D = { [a]: 0 }, P = {}, open = new Set([a]);
  while (open.size) { let u = null; for (const x of open) if (u === null || D[x] < D[u]) u = x; open.delete(u); if (u === b) break; for (const [v, d] of adj[u]) if (D[v] === undefined || D[u] + d < D[v]) { D[v] = D[u] + d; P[v] = u; open.add(v); } }
  const o = [b]; let c = b; while (c !== a && P[c]) { c = P[c]; o.unshift(c); } return memo[k] = o.map(n => [N[n][0], 0, N[n][1]]);
}
export const nearLot = x => x < -14 ? 'lotL' : x > 14 ? 'lotR' : 'lotM';
export const nearProm = x => x < -18 ? 'Pa' : x < -6 ? 'Pb' : x < 6 ? 'P0' : x < 17 ? 'Pc' : 'Pd';
// from the promenade to the tee mat of a bay, by the stairs if it is upstairs
export function toBay(i) {
  const x = bayX(i); if (i < 16) return [[x + 1.45, 0, -10.2], [x + 1.45, 0, -6.6], [x + .75, 0, -3]];
  return [[24.95, 0, -9.4], [24.95, .1, -7.5], [24.95, UPY, -1.2], [24.2, UPY, -3], [23.7, UPY, -6.9], [x + 1.2, UPY, -6.9], [x + .75, UPY, -3]];
}
export const pathLen = P => { let L = 0; for (let i = 1; i < P.length; i++) L += Math.hypot(P[i][0] - P[i - 1][0], P[i][2] - P[i - 1][2]); return L; };
export function along(P, s, o) { // point and heading at distance s
  for (let i = 1; i < P.length; i++) { const a = P[i - 1], b = P[i], dx = b[0] - a[0], dz = b[2] - a[2], l = Math.hypot(dx, dz); if (s <= l || i === P.length - 1) { const t = l ? Math.min(1, s / l) : 1; o.x = a[0] + dx * t; o.y = a[1] + (b[1] - a[1]) * t; o.z = a[2] + dz * t; if (l > .01) o.r = Math.atan2(dx, dz); return o; } s -= l; } return o;
}
const lane = (a, dx) => AISLE[a] + (dx > 0 ? 1.6 : -1.6), GATE = -240;
function bend(P, r = 3.3) { // the same corners, driven rather than turned on the spot
  const o = [[P[0][0], 0, P[0][1]]]; for (let i = 1; i < P.length - 1; i++) { const [a, b, c] = [P[i - 1], P[i], P[i + 1]], la = Math.hypot(a[0] - b[0], a[1] - b[1]), lc = Math.hypot(c[0] - b[0], c[1] - b[1]), q = Math.min(r, la / 2, lc / 2); if (q < .05) { continue; } const p = [b[0] + (a[0] - b[0]) / la * q, b[1] + (a[1] - b[1]) / la * q], n = [b[0] + (c[0] - b[0]) / lc * q, b[1] + (c[1] - b[1]) / lc * q]; for (let k = 0; k <= 6; k++) { const t = k / 6, u = 1 - t; o.push([u * u * p[0] + 2 * u * t * b[0] + t * t * n[0], 0, u * u * p[1] + 2 * u * t * b[1] + t * t * n[1]]); } }
  const e = P[P.length - 1]; o.push([e[0], 0, e[1]]); return o;
}
// backing out: P.rev is how much of the way is driven in reverse
function back(i, way) { // way: the rest of the drive, from where the car has straightened up
  const [x, z, , a] = LOT[i], s = Math.sign(x); let B, F; if (a === 2) { const X = s * SIDE + 1.6; B = [[x, z], [X, z], [X, z + 4.6]]; F = [[X, z + 4.6], ...way(null)]; } else { const L = lane(a, -s); B = [[x, z], [x, L], [x + s * 4.6, L]]; F = [[x + s * 4.6, L], ...way(L)]; }
  const b = bend(B, 4), P = [...b, ...bend(F).slice(1)]; P.rev = pathLen(b); return P;
}
const once = f => { const m = {}; return (...k) => m[k] || (m[k] = f(...k)); };
export const CARIN = once(i => { const [x, z, , a] = LOT[i], s = Math.sign(x), L = lane(a === 2 ? 0 : a, s); if (a < 2) return bend([[-2, GATE], [-2, L], [x, L], [x, z]]); const X = s * SIDE + 1.6; return bend([[-2, GATE], [-2, L], [X, L], [X, z], [x, z]]); });
export const CAROUT = once(i => { const s = Math.sign(LOT[i][0]), X = s * SIDE + 1.6, T = lane(1, -s); return back(i, L => L === null ? [[X, T], [2, T], [2, GATE]] : [[2, L], [2, GATE]]); });
// the valets: guests stop in the lay-by, someone parks the car, and brings it back when they are done
export const STOP = [7, 1.5, -4], mayValet = i => LOT[i][3] < 2 && Math.abs(LOT[i][0]) > 13;
export const VALIN = once(k => bend([[-2, GATE], [-2, -62.6], [-12.2, -62.6], [-12.2, BAYZ], [STOP[k], BAYZ]])), VALOUT = once(k => bend([[STOP[k], BAYZ], [10.4, BAYZ], [10.4, -62.6], [2, -62.6], [2, GATE]]));
export const VALPARK = once((k, i) => { const [x, z, , a] = LOT[i], s = Math.sign(x), L = lane(a, s); return bend([[STOP[k], BAYZ], [10.4, BAYZ], ...(a ? [[10.4, -62.6], [2, -62.6], [2, L]] : [[10.4, L]]), [x, L], [x, z]]); });
export const VALGET = once((k, i) => { const [x, , , a] = LOT[i], s = Math.sign(x); return back(i, L => [...(a ? [[-2, L], [-2, -62.6]] : []), ...(!a && s < 0 ? [[-12.2, L], [-8, BAYZ]] : [[-12.2, -62.6], [-12.2, BAYZ]]), [STOP[k], BAYZ]]); });
// on foot from a parked car to the club's side of the car park, along the aisles and between the cars
export const ONFOOT = once(i => { const [x, z, , a] = LOT[i], s = Math.sign(x), n = nearLot(x), X = { lotL: -27, lotM: 0, lotR: 27 }[n]; if (a === 2) return [[x, 0, z + 1.5], [s * 43, 0, z + 1.5], [s * 43, 0, -61.4], [X, 0, -61], [X, 0, -45.4]]; const g = x + 1.5; if (z === -55.2) { const q = Math.abs(x) < 14 ? 0 : s * 27; return [[g, 0, z], [g, 0, -51.6], [q, 0, -51.6], [q, 0, -45.4]]; } if (!a || X) return [[g, 0, z], [g, 0, AISLE[a]], [X, 0, AISLE[a]], [X, 0, -45.4]]; return [[g, 0, z], [g, 0, AISLE[1]], [s * 4.7, 0, AISLE[1]], [s * 4.7, 0, -63.6], [0, 0, -59.6], [0, 0, -45.4]]; });
export const TABLES = [[-46.1, -22.7], [-37.9, -22.7], [-46.1, -19.5], [-37.9, -19.5], [-42, -19.3]];
export const PUTTS = [[-62, 12], [-58, 15], [-64, 17], [-59, 20], [-61, 24], [-57, 11], [-65, 22], [-62, 27]], CHIPS = [[-55, 45], [-56, 49], [-57, 53], [-54, 41], [-60, 56]];
// mini golf: tee x, tee z, cup x, cup z for each of the eighteen lanes, measured from the middle of the course
export const MINI = [57.5, 34], LANES = [[-5.4, -19.4, -5.4, -24.4], [-0.74, -19.22, 0.9, -23.9], [5.26, -19.0, 5.0, -24.3], [5.59, -10.4, 5.0, -15.8], [0.0, -10.8, 0.0, -15.8], [-4.66, -10.62, -6.3, -15.3], [-5.54, -1.8, -5.8, -7.1], [0.0, -2.2, 0.0, -7.2], [5.59, -1.8, 5.0, -7.2], [6.14, 6.58, 4.5, 1.9], [0.0, 6.4, 0.0, 1.4], [-5.54, 6.8, -5.8, 1.5], [-5.4, 15.0, -5.4, 10.0], [-0.19, 15.4, 0.4, 10.0], [6.14, 15.18, 4.5, 10.5], [5.4, 23.6, 5.4, 18.6], [0.14, 24.0, 0.4, 18.7], [-5.4, 23.6, -5.4, 18.6]];
export const CLINIC = [57.2, .3], FIRES = [[-43.4, -7.6], [-39.7, -4.7], [-43.4, -1.6]], COTTAGES = [[-60.5, 76, .5], [-61, 91, .35], [-61, 106, .5], [-61, 120, .35]], LODGE = [-60, 137.5];
