// Where things stand, and how people walk between them. Shared by the simulation and the 3D view. Metres; x right, z towards the camera.
export const bayX = i => -22.5 + 3 * (i % 16), UPY = 4;
export const ORDER = [7, 8, 6, 9, 5, 10, 4, 11, 3, 12, 2, 13, 1, 14, 0, 15], UPORDER = [15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0].map(i => i + 16);
export const LOT = []; for (const z of [-49.2, -60.7, -65.7]) for (let i = 0; i < 20; i++) LOT.push([-28.5 + i * 3, z]);
export const spaces = u => [20, 40, 52][u.park || 0];
const N = {
  lotL: [-28, -45], lotM: [0, -45], lotR: [28, -45], L1: [-28, -30], L2: [-28, -14], R1: [28, -30], R2: [28, -14], PL: [-31, -10.4], Pa: [-24, -10.4], Pb: [-12, -10.4], P0: [0, -10.4], Pc: [12, -10.4], Pd: [22, -10.4], PR: [31, -10.4],
  hut: [1.2, -13.6], kiosk: [22, -11.4], club: [0, -21], court: [0, -12.6], snack: [-20.5, -12.4], vend1: [-13, -12.2], vend2: [12.5, -12.2], X1: [-36, -13.8], grill: [-42, -14.6], bar: [-52.4, -13], putt: [-55, 9], chip: [-53.4, 38], X2: [-55, -3], shop: [34.5, -19], X3: [34.5, -13.9], barn: [54, -21], tee1: [58, -10], X4: [46, -13.9], acad: [36.5, -8.2], pit: [-50.5, -4], tee10: [-70, -20], stairs: [24.95, -9.6]
};
const E = 'lotL-lotM lotM-lotR lotL-L1 L1-L2 lotR-R1 R1-R2 L2-PL L2-Pa PL-Pa Pa-Pb Pb-P0 P0-Pc Pc-Pd Pd-PR R2-Pd R2-PR R2-X3 P0-court court-hut court-club court-Pb court-Pc Pd-kiosk Pc-vend2 Pb-vend1 Pa-snack L2-snack L2-X1 X1-grill grill-bar X1-PL bar-X2 X2-pit X2-putt putt-chip X3-shop X3-X4 X4-barn X4-tee1 barn-tee1 PR-acad X3-acad bar-tee10 X2-tee10 Pd-stairs PR-stairs'.split(' ').map(e => e.split('-'));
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
export const CARIN = i => { const [x, z] = LOT[i], s = x < 0 ? -1 : 1, A = z > -55 || z > -61 ? -55 : -71.5; return A === -71.5 ? [[2, 0, -240], [2, 0, -76], [2 + s * 3, 0, -71.5], [x, 0, -71.5], [x, 0, z]] : [[2, 0, -240], [2, 0, -76], [2 + s * 3, 0, -71.5], [s * 27, 0, -71.5], [s * 30, 0, -68], [s * 30, 0, -57], [s * 28, 0, -55], [x, 0, -55], [x, 0, z]]; };
export const CAROUT = i => { const p = CARIN(i).slice().reverse().map(q => q.slice()); p.forEach(q => { if (q[2] < -74) q[0] = -2; }); return p; };
export const TABLES = [[-46.1, -22.7], [-37.9, -22.7], [-46.1, -19.5], [-37.9, -19.5], [-42, -19.3]];
export const PUTTS = [[-62, 12], [-58, 15], [-64, 17], [-59, 20], [-61, 24], [-57, 11], [-65, 22], [-62, 27]], CHIPS = [[-55, 45], [-56, 49], [-57, 53], [-54, 41], [-60, 56]];
