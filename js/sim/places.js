// Where things stand, and how people walk between them. Shared by the simulation and the 3D view. Metres; x right, z towards the camera.
// Bays are numbered floor by floor: 16 in the middle of each floor, then three in the east wing and two in the west. The 4 m gaps at x 24 and -24 hold the towers.
export const COLS = 21, CX = [...Array(16)].map((_, c) => -22.5 + 3 * c).concat(29.5, 32.5, 35.5, -29.5, -32.5), bayX = i => CX[i % COLS], bayF = i => i / COLS | 0, FH = 3.93, floorY = f => f * FH, UPY = floorY(1) + .07;
const MID = [7, 8, 6, 9, 5, 10, 4, 11, 3, 12, 2, 13, 1, 14, 0, 15], FAR = [15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0];
export const wings = u => [...((u.bays || 0) > 5 ? [16, 17, 18] : []), ...((u.bays || 0) > 6 ? [19, 20] : [])], SUITES = [0, 2, 12, 14]; // first bay of each suite, two bays wide, on the top floor
export const suites = u => (u.floor || 0) > 2 ? SUITES.slice(0, [0, 2, 4, 4][u.suite || 0]) : [], suiteX = k => CX[SUITES[k]] + 1.5;
export const cols = (u, f) => { const l = u.floor || 0; return f > 2 ? [] : !f ? [...MID.slice(0, Math.min(16, 6 + 2 * (u.bays || 0))), ...wings(u)] : l < (f > 1 ? 3 : 1) ? [] : l === 1 ? FAR.slice(0, 8) : [...FAR, ...wings(u)]; }; // what is built on each floor
export const openBays = u => { const o = [], S = suites(u).flatMap(c => [c, c + 1]); for (let f = 0; f < 3; f++) for (const c of cols(u, f)) if (f < 2 || !S.includes(c)) o.push(f * COLS + c); return o; };
export const WALK = [[-46, -13.9], [-51, -13.5], [-54.6, -10.6], [-55.2, -5], [-54.3, 1], [-50.3, 7.6], [-48.5, 17], [-49.3, 25], [-51.2, 31.5], [-51.3, 37.5], [-50.6, 45], [-51.2, 52]]; // the garden path past the practice greens
// The car park. A drive comes down the middle from the gate to one aisle, later two, with a drive at each side joining them. Cars keep to the right.
export const AISLE = [-61, -77.6], SIDE = 40.5, BAYZ = -55.6; // BAYZ: the lay-by where the valets work
export const LOT = []; // x, z, which way the parked car faces, aisle (2: along the side drives, 3 and 4: the outer car parks off each aisle, 5: the garage, 6: underground), level in the garage
for (const [z, x0, h, a] of [[-55.2, 4.5, 0, 0], [-66.7, 7.5, Math.PI, 0], [-71.9, 7.5, 0, 1], [-83.3, 7.5, Math.PI, 1]]) for (let x = x0; x < 35; x += 3) for (const s of [-1, 1]) LOT.push([s * x, z, h, a]);
for (let k = 0; k < 6; k++) for (const s of [-1, 1]) LOT.push([s * 46, -65.5 - 3 * k, s * Math.PI / 2, 2]);
const OUT = 51.4; for (const s of [-1, 1]) for (const [z, h, a] of [[-55.2, 0, 3], [-66.7, Math.PI, 3], [-71.9, 0, 4], [-83.3, Math.PI, 4]]) for (let k = 0; k < 10; k++) LOT.push([s * (55.5 + 3 * k), z, h, a]); // 94 to 133 west, 134 to 173 east
export const GAR = [68.5, -69.5], GLV = 3.1, PORTAL = [-14, -105.5], PAVIL = [-10.5, -44.6], tiers = u => [0, 0, 0, 0, 0, 4, 5, 5][u.park || 0];
for (let l = 0; l < 5; l++) for (const [z, h] of [[-11.2, 0], [-2.75, Math.PI], [2.75, 0], [11.2, Math.PI]]) for (let k = 0; k < 10; k++) LOT.push([GAR[0] - 13.5 + 3 * k, GAR[1] + z, h, 5, l]); // 174 to 373
for (let k = 0; k < 120; k++) LOT.push([PORTAL[0] - 6, PORTAL[1], 0, 6]); // 374 to 493
const seq = (a, b) => Array.from({ length: b - a }, (_, i) => a + i), LISTS = {};
export const slots = u => { const p = u.park || 0; return LISTS[p] || (LISTS[p] = [...seq(0, [42, 82, 94][Math.min(p, 2)]), ...(p > 2 ? seq(94, 134) : []), ...(p > 3 && p < 5 ? seq(134, 174) : []), ...(p > 4 ? seq(174, 174 + 40 * tiers(u)) : []), ...(p > 6 ? seq(374, 494) : [])]); }; // the spaces you own
export const spaces = u => slots(u).length, layby = (i, u) => !!u.valet && LOT[i][1] === -55.2 && Math.abs(LOT[i][0]) < 12; // the lay-by takes six spaces
const NH = {
  lotL: [-28, -45], lotM: [0, -45], lotR: [28, -45], L1: [-28, -30], L2: [-28, -14], R1: [28, -30], R2: [28, -14], PL: [-31, -10.4], Pa: [-24, -10.4], Pb: [-12, -10.4], P0: [0, -10.4], Pc: [12, -10.4], Pd: [22, -10.4], PR: [31, -10.4],
  hut: [1.2, -13.6], kiosk: [22, -11.4], club: [0, -21], court: [0, -12.6], snack: [-20.5, -12.4], vend1: [-13, -12.2], vend2: [12.5, -12.2], X1: [-36, -13.8], grill: [-42, -14.6], bar: [-52.4, -13], putt: [-54.3, 1], chip: [-51.3, 37.5], W1: [-50.3, 7.6], W2: [-48.5, 17], W3: [-49.3, 25], X2: [-55, -6], shop: [34.5, -19], X3: [34.5, -13.9], barn: [54, -21], tee1: [58, -10], X4: [46, -13.9], acad: [41.3, -8.4], pit: [-50.5, -4], coffee: [-8.2, -12.9], fire: [-41.4, -9.6], Y1: [49.4, -8.6], clinic: [49.4, 4.4], mini: [61.4, 7.6], repair: [43.6, -21.4], S1: [-49.8, -16.6], spa: [-50.2, -23.4], R3: [28, -34.9], lounge: [43.5, -35], tee10: [-70, -20], stairs: [24.95, -10.2]
};
const E = 'lotL-lotM lotM-lotR lotL-L1 L1-L2 lotR-R3 R3-R1 R3-lounge R1-R2 L2-PL L2-Pa PL-Pa Pa-Pb Pb-P0 P0-Pc Pc-Pd Pd-PR R2-Pd R2-PR R2-X3 P0-court court-hut court-club court-Pb court-Pc Pd-kiosk Pc-vend2 Pb-vend1 Pa-snack L2-snack L2-X1 X1-grill grill-bar X1-PL bar-X2 X2-pit X2-putt putt-W1 W1-W2 W2-W3 W3-chip X3-shop X3-X4 X4-barn X4-tee1 barn-tee1 PR-acad X3-acad Pb-coffee court-coffee X1-fire PL-fire X4-Y1 Y1-tee1 Y1-clinic clinic-mini X4-repair grill-S1 bar-S1 S1-spa bar-tee10 X2-tee10 Pd-stairs PR-stairs'.split(' ').map(e => e.split('-'));
let N = NH; export const NODES = { ...N };
let adj = {}, memo = {}; const link = E => { adj = {}; memo = {}; for (const k in N) adj[k] = []; for (const [a, b] of E) { const d = Math.hypot(N[a][0] - N[b][0], N[a][1] - N[b][1]); adj[a].push([b, d]); adj[b].push([a, d]); } }; link(E);
export const trails = () => { const o = []; for (const k in adj) for (const [b] of adj[k]) if (k < b) o.push([...N[k], ...N[b]]); return o; }; // every way people walk, as straight lines
export function route(a, b) { // shortest list of points between two named places
  const k = a + '>' + b; if (memo[k]) return memo[k]; const D = { [a]: 0 }, P = {}, open = new Set([a]);
  while (open.size) { let u = null; for (const x of open) if (u === null || D[x] < D[u]) u = x; open.delete(u); if (u === b) break; for (const [v, d] of adj[u]) if (D[v] === undefined || D[u] + d < D[v]) { D[v] = D[u] + d; P[v] = u; open.add(v); } }
  const o = [b]; let c = b; while (c !== a && P[c]) { c = P[c]; o.unshift(c); } return memo[k] = o.map(n => [N[n][0], 0, N[n][1]]);
}
export const lotNode = i => { const [x, , , a] = LOT[i]; return a === 6 ? 'lotM' : nearLot(x); };
export const nearLot = x => x < -14 ? 'lotL' : x > 14 ? 'lotR' : 'lotM';
export const nearProm = x => x < -26 ? 'PL' : x > 26 ? 'PR' : x < -18 ? 'Pa' : x < -6 ? 'Pb' : x < 6 ? 'P0' : x < 17 ? 'Pc' : 'Pd';
// from the promenade to the tee mat of a bay. Upstairs by the east tower: way 0 the stairs, 1 the escalator, 2 the lift
export const nearBay = i => bayF(i) ? 'stairs' : nearProm(bayX(i));
export function climb(f, way, down) { // from the promenade to the landing on floor f
  const Y = k => k ? floorY(k) + .07 : 0; if (way === 2) return [[26.9, 0, -9.9], [26.9, 0, -3.2], [26.9, 0, -1.4], [26.9, Y(f), -1.4], [26.9, Y(f), -3]];
  const x = way ? down ? 25.4 : 24.52 : 24.97, o = []; for (let k = 0; k < f; k++) { if (k) o.push([26.7, Y(k), -3], [26.7, Y(k), -7.2]); o.push([x, Y(k), k ? -7.6 : -9.5], [x, Y(k) + .1, -8.6], [x, Y(k + 1), -3.2]); } return [...o, [x, Y(f), -2.9]];
}
export function toBay(i, way = 0, down) {
  const x = bayX(i), f = bayF(i), y = f ? floorY(f) + .07 : 0; if (!f) return bow([[x + 1.45, 0, -10.2], [x + 1.45, 0, -6.6], [x + .75, 0, -3]]);
  const a = x > 26 ? 26.9 : 23.6, o = [...climb(f, way, down), ...(x > 26 ? [[26.9, y, -3]] : [[23.9, y, -3.1]]), [a, y, -6.9]]; if (SITE.id === 'city') for (let k = 1, n = Math.ceil(Math.abs(x - a) / 6); k < n; k++) o.push([a + (x + 1.2 - a) * k / n, y, -6.9]); // along the back of an upper floor: following the curve
  return bow([...o, [x + 1.2, y, -6.9], [x + .75, y, -3]]);
}
export const pathLen = P => { let L = 0; for (let i = 1; i < P.length; i++) L += Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1], P[i][2] - P[i - 1][2]); return L; };
export function along(P, s, o) { // point and heading at distance s
  for (let i = 1; i < P.length; i++) { const a = P[i - 1], b = P[i], dx = b[0] - a[0], dy = b[1] - a[1], dz = b[2] - a[2], l = Math.hypot(dx, dy, dz); if (s <= l || i === P.length - 1) { const t = l ? Math.min(1, s / l) : 1; o.x = a[0] + dx * t; o.y = a[1] + (b[1] - a[1]) * t; o.z = a[2] + dz * t; if (Math.abs(dx) + Math.abs(dz) > .01) o.r = Math.atan2(dx, dz); o.v = l ? Math.abs(dy) / l : 0; return o; } s -= l; } return o;
}
const lane = (a, dx) => AISLE[a > 2 ? a - 3 : a] + (dx > 0 ? 1.6 : -1.6), GATE = -240;
export function bend(P, r = 3.3) { // the same corners, driven rather than turned on the spot
  const o = [[P[0][0], 0, P[0][1]]]; for (let i = 1; i < P.length - 1; i++) { const [a, b, c] = [P[i - 1], P[i], P[i + 1]], la = Math.hypot(a[0] - b[0], a[1] - b[1]), lc = Math.hypot(c[0] - b[0], c[1] - b[1]), q = Math.min(r, la / 2, lc / 2); if (q < .05) { continue; } const p = [b[0] + (a[0] - b[0]) / la * q, b[1] + (a[1] - b[1]) / la * q], n = [b[0] + (c[0] - b[0]) / lc * q, b[1] + (c[1] - b[1]) / lc * q]; for (let k = 0; k <= 6; k++) { const t = k / 6, u = 1 - t; o.push([u * u * p[0] + 2 * u * t * b[0] + t * t * n[0], 0, u * u * p[1] + 2 * u * t * b[1] + t * t * n[1]]); } }
  const e = P[P.length - 1]; o.push([e[0], 0, e[1]]); return o;
}
// backing out: P.rev is how much of the way is driven in reverse
function back(i, way) { // way: the rest of the drive, from where the car has straightened up
  const [x, z, , a] = LOT[i], s = Math.sign(x); let B, F; if (a === 2) { const X = s * SIDE + 1.6; B = [[x, z], [X, z], [X, z + 4.6]]; F = [[X, z + 4.6], ...way(null)]; } else { const L = lane(a, -s); B = [[x, z], [x, L], [x + s * 4.6, L]]; F = [[x + s * 4.6, L], ...way(L)]; }
  const b = bend(B, 4), P = [...b, ...bend(F).slice(1)]; P.rev = pathLen(b); return P;
}
// how cars reach the club's own drive: straight down it at home, by way of the coast road at the other place
let IN = [[-2, GATE]], OUT_ = [[2, GATE]], CP = [0, 0], caches = []; const moved = P => { if (!CP[0] && !CP[1]) return P; const o = P.map(p => [p[0] + CP[0], p[1], p[2] + CP[1]]); o.rev = P.rev; return o; };
export const parkAt = (x, z) => [x + CP[0], z + CP[1]], parkOff = () => CP;
const once = f => { let m = {}; caches.push(() => m = {}); return (...k) => m[k] || (m[k] = moved(f(...k))); };
export const CARIN = once(i => { const [x, z, , a] = LOT[i], s = Math.sign(x); if (a === 6) { const Z = PORTAL[1] - 2.25; return bend([...IN, [-2, Z], [PORTAL[0] + 1, Z], [PORTAL[0] - 5, Z]]); } if (a === 5) { const Z = lane(0, 1); return bend([...IN, [-2, Z], [GAR[0] - 19, Z], [GAR[0] - 13, Z]]); } if (a === 4) { const Z = lane(0, s), Y = lane(1, s), X = s * OUT - 1.5; return bend([...IN, [-2, Z], [X, Z], [X, Y], [x, Y], [x, z]]); } const L = lane(a === 2 ? 0 : a, s); if (a < 2) return bend([...IN, [-2, L], [x, L], [x, z]]); const X = s * SIDE + 1.6; return bend([...IN, [-2, L], [X, L], [X, z], [x, z]]); });
export const CAROUT = once(i => { const s = Math.sign(LOT[i][0]), X = s * SIDE + 1.6, T = lane(1, -s), A = LOT[i][3]; if (A === 6) { const Z = PORTAL[1] + 2.25; return bend([[PORTAL[0] - 5, Z], [PORTAL[0] + 1, Z], [2, Z], ...OUT_]); } if (A === 5) { const Z = lane(0, -1); return bend([[GAR[0] - 13, Z], [GAR[0] - 19, Z], [2, Z], ...OUT_]); } if (A === 4) { const Z = lane(0, -s), W = s * OUT + 1.5; return back(i, L => [[W, L], [W, Z], [2, Z], ...OUT_]); } return back(i, L => L === null ? [[X, T], [2, T], ...OUT_] : [[2, L], ...OUT_]); });
// the valets: guests stop in the lay-by, someone parks the car, and brings it back when they are done
export const STOP = [7, 1.5, -4], mayValet = i => LOT[i][3] < 2 && Math.abs(LOT[i][0]) > 13;
export const VALIN = once(k => bend([...IN, [-2, -62.6], [-12.2, -62.6], [-12.2, BAYZ], [STOP[k], BAYZ]])), VALOUT = once(k => bend([[STOP[k], BAYZ], [10.4, BAYZ], [10.4, -62.6], [2, -62.6], ...OUT_]));
export const VALPARK = once((k, i) => { const [x, z, , a] = LOT[i], s = Math.sign(x), L = lane(a, s); return bend([[STOP[k], BAYZ], [10.4, BAYZ], ...(a ? [[10.4, -62.6], [2, -62.6], [2, L]] : [[10.4, L]]), [x, L], [x, z]]); });
export const VALGET = once((k, i) => { const [x, , , a] = LOT[i], s = Math.sign(x); return back(i, L => [...(a ? [[-2, L], [-2, -62.6]] : []), ...(!a && s < 0 ? [[-12.2, L], [-8, BAYZ]] : [[-12.2, -62.6], [-12.2, BAYZ]]), [STOP[k], BAYZ]]); });
// on foot from a parked car to the club's side of the car park, along the aisles and between the cars
export const ONFOOT = once(i => { const [x, z, , a] = LOT[i], s = Math.sign(x), n = nearLot(x), X = { lotL: -27, lotM: 0, lotR: 27 }[n]; if (a === 6) return [[PAVIL[0], 0, PAVIL[1] + .6], [PAVIL[0], 0, PAVIL[1] + 3.4], [0, 0, -43.4]]; if (a > 2) { const E = [[s * 50, 0, -50], [s * 44, 0, -48.4], [s * 38, 0, -45.7], [s * 28, 0, -45.2]]; if (a === 5) return [[GAR[0] - 14.6, 0, GAR[1] + 17.3], [GAR[0] - 15, 0, GAR[1] + 19.6], ...E]; const g = x + 1.5, A = AISLE[a - 3]; return [[g, 0, z], [g, 0, A], [s * OUT, 0, A], ...E]; } if (a === 2) return [[x, 0, z + 1.5], [s * 43, 0, z + 1.5], [s * 43, 0, -61.4], [X, 0, -61], [X, 0, -45.4]]; const g = x + 1.5; if (z === -55.2) { const q = Math.abs(x) < 14 ? 0 : s * 27; return [[g, 0, z], [g, 0, -51.6], [q, 0, -51.6], [q, 0, -45.4]]; } if (!a || X) return [[g, 0, z], [g, 0, AISLE[a]], [X, 0, AISLE[a]], [X, 0, -45.4]]; return [[g, 0, z], [g, 0, AISLE[1]], [s * 4.7, 0, AISLE[1]], [s * 4.7, 0, -63.6], [0, 0, -59.6], [0, 0, -45.4]]; });
export const TABLES = [[-46.1, -22.7], [-37.9, -22.7], [-46.1, -19.5], [-37.9, -19.5], [-42, -19.3]];
export const PUTTS = [[-62, 12], [-58, 15], [-64, 17], [-59, 20], [-61, 24], [-57, 11], [-65, 22], [-62, 27]], CHIPS = [[-55, 45], [-56, 49], [-57, 53], [-54, 41], [-60, 56]];
// mini golf, from art/putt.py: tee, two points on the way and the cup of each winding lane, measured from the middle of the garden; lamp posts round its edge
export const MINI = [57.5, 34], LANES = [[-0.03,-25.42,-2.2,-26.0,-5.0,-25.1,-7.2,-22.9], [-8.3,-19.34,-8.6,-17.4,-8.6,-15.0,-8.4,-12.6], [-8.66,-9.38,-9.3,-7.6,-7.7,-5.2,-8.6,-2.5], [-3.74,-3.83,-4.1,-6.0,-3.3,-8.8,-3.9,-11.5], [-3.11,-14.93,-3.0,-17.4,-1.5,-20.0,1.2,-20.6], [7.37,-23.83,7.9,-21.9,7.9,-19.6,7.9,-17.0], [8.31,-13.49,8.6,-11.4,7.9,-9.0,8.3,-6.3], [3.74,-3.51,4.1,-5.6,3.5,-8.4,3.9,-11.0], [3.2,-13.82,2.8,-15.2,1.5,-16.5,-0.2,-16.9], [-8.55,1.54,-8.55,3.4,-8.55,5.6,-8.55,8.0], [-8.8,12.04,-9.3,13.9,-7.9,16.4,-8.7,18.9], [-7.47,22.76,-6.2,24.9,-3.0,26.5,0.3,26.2], [3.68,26.31,6.0,26.5,8.8,25.0,10.1,22.2], [10.63,18.41,10.7,16.4,10.6,14.2,10.6,11.8], [10.52,8.09,10.1,5.4,8.1,2.9,5.3,1.9], [4.56,7.37,5.3,9.0,4.7,11.2,5.2,13.5], [4.45,16.84,2.9,16.2,0.9,14.4,-0.6,12.3], [2.61,21.74,0.6,21.3,-2.0,22.0,-4.1,19.9]], LANTERNS = [[-9.75,-20.9],[-9.95,-11.1],[-9.7,-0.9],[-10.1,10.2],[-9.2,21.4],[1.6,27.9],[11.9,20.6],[11.7,10.2],[9.2,-4.6],[9.3,-15.4],[8.9,-24.6]];
export const CLINIC = [57.2, .3], FIRES = [[-43.4, -7.6], [-39.7, -4.7], [-43.4, -1.6]], COTTAGES = [[-60.5, 76, .5], [-61, 91, .35], [-61, 106, .5], [-61, 120, .35]], LODGE = [-60, 137.5];
// ---------- the second place: the same rooms and the same tee line, put somewhere else. Everything is still worked out as at home;
// shift() says how far a spot has moved, room by room, and the walks between the rooms are drawn up afresh
export const SITE = { id: 'home' }; const ZERO = [0, 0, 0]; let ROOMS = []; const HOME = { N: NH, E };
const COAST = {
  cp: [96, 20], IN: [[-252, -118.2], [-2, -118.2]], OUT: [[2, -118.2], [250, -118.2]],
  rooms: [ // x0, z0, x1, z1 at home, then the move
    [33, -50, 60, -33, -143.5, 10], [-28, -42, -20, -35, -12.6, 7], [-66, -52, -49, -20.5, -65, 12], [-50, -36, -34, -15.5, 102, 28], [-62, -20, -50, -8.5, 116, 48.5], [27, -31, 42.6, -17, -34.5, -2], [42.6, -31, 50, -20, -61, -2],
    [-24, -43.2, 24, -20.6, -66, 3], [-76, -7, -45, 34, -6, 6], [-76, 34, -45, 62, -32, -30], [46, 4.5, 72, 64, -181.5, -4], [48, -9, 68, 4.5, -151.2, -3.3],
    [-72, 68, -50, 83.5, -89.5, -84], [-72, 83.5, -50, 98.5, -105, -93], [-72, 98.5, -50, 113, -121, -104], [-72, 113, -50, 129, -137, -116], [-72, 129, -46, 150, -116, -165.5], [-400, -400, 400, -43.2, 96, 20]],
  N: { lotL: [68, -25], lotM: [96, -25], lotR: [124, -25], T1: [46, -23.5], T2: [44.6, -12], Q1: [10.5, -12.4], Q2: [10.5, -22.4], Q3: [-9.5, -12.4], Q4: [-9.5, -23.4], shop: [0, -21.8], repair: [-17.4, -23.4], X1: [-42, -14], K1: [-54, -13], K2: [-66, -9], K3: [-83, -8], club: [-66, -18], W0: [-54.5, -2], putt: [-57.5, 9], chip: [-83.3, 7.5], clinic: [-92, 5], Z1: [-104, -14], mini: [-119, -1], lounge: [-100, -24.4], spa: [-114.6, -12], D1: [48, -3], grill: [50.5, 8], D2: [52, 15.5], D3: [60, 17], bar: [60, 29], B1: [70, -20.6], beach: [84, -18.6], B2: [104, -18.6], marina: [134, -17], L1: [-110.2, -3], L2: [-110.2, 40], L3: [-106, 62], light: [-101, 71] },
  E: 'lotL-lotM lotM-lotR lotL-T1 T1-T2 T1-PR T2-PR T2-D1 PR-Pd Pd-Pc Pc-P0 P0-Pb Pb-Pa Pa-PL P0-court court-hut court-Pb court-Pc Pd-kiosk Pc-vend2 Pb-vend1 Pa-snack PL-snack PL-X1 PL-fire X1-fire X1-pit X1-K1 K1-club K1-W0 W0-putt K1-K2 K2-club K2-K3 K3-chip chip-clinic K3-Z1 Z1-mini Z1-lounge Z1-spa T2-acad PR-acad Pb-coffee court-coffee Pd-stairs PR-stairs D1-grill grill-D2 D2-D3 D3-bar Pc-Q1 Q1-Q2 Q2-shop shop-Q4 Q4-repair Pb-Q3 Q3-Q4 lotL-B1 B1-beach beach-B2 B2-lotR lotR-marina Z1-L1 L1-L2 L2-L3 L3-light'.split(' ').map(e => e.split('-'))
};
// the third place, in the city: the tee line is bent into an arch. Everything from the promenade to the mats is still worked out straight, as at home, and then
// laid round a circle whose middle is out on the grass, so that every bay looks in towards the targets
export const BOW = 57, bent = (x, z) => x >= -46.6 && x <= 46.6 && z >= -19.6 && z <= 4.4, arc = (x, z) => { const a = x / BOW, r = BOW - z; return [Math.sin(a) * r, BOW - Math.cos(a) * r, -a]; };
export const bow = P => SITE.id !== 'city' ? P : P.map(([x, y, z]) => { const q = arc(x, z); return [q[0], y, q[1]]; });
const CITY = {
  cp: [-104, 8], IN: [[-262, -115.4], [-2, -115.4]], OUT: [[2, -115.4], [410, -115.4]],
  rooms: [
    [60, -39, 88, -33, 32, 9], [33, -50, 60, -33, 4.5, -4], [-28, -42, -20, -35, -6.6, 2], [-66, -52, -49, -20.5, 129, -4], [-50, -36, -34, -15.5, -5, 4], [-62, -20, -50, -8.5, -7, 11.5], [-50, -14, -35.2, 3, -9.4, 14.6],
    [27, -31, 42.6, -17.2, 3.5, 4], [42.6, -31, 50, -20, 6, 5.6], [-76, -7, -45, 34, -66, 1], [-76, 34, -45, 62, -66, 3], [46.7, -9.5, 72, 4.5, -123.2, 29.7], [46, 4.5, 72, 64, -145.5, 2], [-400, -400, 400, -43.2, -104, 8]],
  N: { lotL: [-132, -37], lotM: [-104, -37], lotR: [-76, -37], K0: [-62, -36.4], K1: [-60, -30], trucks: [-80, -20], K2: [-58, -19], K3: [-55.6, -9.6], bar: [-59.4, -2.6], L1: [-28, -33], L2: [-29.6, -13.4], fire: [-50.8, 5.2], pit: [-56, -3], W0: [-76, -7], W1: [-103, -5], putt: [-120.3, 2], W2: [-106.6, 20], W3: [-107.4, 36], chip: [-117.3, 40.5], W4: [-74.6, 8], mini: [-84.1, 9.6], W5: [-74.8, 24], clinic: [-73.8, 34.1], W6: [-132, -10.6], screen: [-151, -9.4], grill: [-47, -11.6],
    R1: [28, -30], R3: [28, -41], X4: [51.6, 6.2], shop: [38, -15], repair: [49.6, -16], lounge: [47.5, -39], E1: [60, -11.6], spaA: [80.6, -16], spa: [80, -27], H1: [56.2, 13], H2: [58.4, 23.4], hall: [76, 24.6], E2: [88, -11], tee1: [101, -12], M1: [28.6, -62], M2: [28.6, -88], metro: [15.6, -97.6], stay: [72, -62.6] },
  E: 'lotL-lotM lotM-lotR lotR-K0 K0-K1 K0-L1 K1-K2 K1-trucks trucks-K2 trucks-W0 K2-K3 K2-W0 K3-X1 K3-pit pit-bar bar-fire pit-fire fire-X1 W0-bar W0-W1 W0-W4 W4-mini W4-W5 W5-clinic W1-putt W1-W2 W2-W3 W3-chip W1-W6 W6-screen K3-grill X1-PL L1-L2 L2-PL L2-Pa L2-snack L2-X1 Pa-snack PL-Pa Pa-Pb Pb-P0 P0-Pc Pc-Pd Pd-PR P0-court court-hut court-club court-Pb court-Pc Pd-kiosk Pc-vend2 Pb-vend1 Pb-coffee court-coffee Pd-stairs PR-stairs PR-acad X3-acad R3-R1 R3-lounge R1-R2 R2-Pd R2-PR R2-X3 X3-shop X3-X4 X4-H1 H1-H2 H2-hall X4-acad shop-repair repair-E1 X4-E1 E1-E2 E2-spaA spaA-spa E2-tee1 R3-M1 M1-M2 M2-metro M1-stay'.split(' ').map(e => e.split('-'))
};
for (const k in NH) if (!CITY.N[k] && bent(...NH[k])) { const q = arc(...NH[k]); CITY.N[k] = [q[0], q[1]]; }
const LANDS = { coast: COAST, city: CITY };
// how far a spot has moved, and how far it has turned
export function shift(x, z) { for (const r of ROOMS) if (x >= r[0] && x <= r[2] && z >= r[1] && z <= r[3]) return [r[4], r[5], 0]; if (SITE.id === 'city' && bent(x, z)) { const q = arc(x, z); return [q[0] - x, q[1] - z, q[2]]; } return ZERO; }
export function setSite(id = 'home') {
  if (SITE.id === id) return; SITE.id = id; const c = LANDS[id] || null; ROOMS = c ? c.rooms : []; CP = c ? c.cp : [0, 0]; IN = c ? c.IN : [[-2, GATE]]; OUT_ = c ? c.OUT : [[2, GATE]]; for (const f of caches) f();
  N = c ? { ...HOME.N, ...c.N } : HOME.N; for (const k in NODES) delete NODES[k]; Object.assign(NODES, N); link(c ? c.E : HOME.E);
}
// on the sand, and at the top of the lighthouse
export const SANDS = [...Array.from({ length: 12 }, (_, i) => [71.4 + i * 4, -9.4 + [0, 1.9, .7][i % 3]]), ...Array.from({ length: 6 }, (_, i) => [75 + i * 7.6, -2.4])], LIGHT = [-98, 78], DOCK = [88, -3];
