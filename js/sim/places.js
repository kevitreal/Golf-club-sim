// Where things stand, and how people walk between them. Shared by the simulation and the 3D view. Metres; x right, z towards the camera.
// Bays are numbered floor by floor: 16 in the middle of each floor, then three in the east wing and two in the west. The 4 m gaps at x 24 and -24 hold the towers.
import { WAYS, curve } from './ways.js';
export const COLS = 21, CX = [...Array(16)].map((_, c) => -22.5 + 3 * c).concat(29.5, 32.5, 35.5, -29.5, -32.5), bayX = i => CX[i % COLS], bayF = i => i / COLS | 0, FH = 3.93, floorY = f => f * FH, UPY = floorY(1) + .07;
const MID = [7, 8, 6, 9, 5, 10, 4, 11, 3, 12, 2, 13, 1, 14, 0, 15], FAR = [15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0];
export const wings = u => [...((u.bays || 0) > 5 ? [16, 17, 18] : []), ...((u.bays || 0) > 6 ? [19, 20] : [])], SUITES = [0, 2, 12, 14]; // first bay of each suite, two bays wide, on the top floor
export const suites = u => (u.floor || 0) > 2 ? SUITES.slice(0, [0, 2, 4, 4][u.suite || 0]) : [], suiteX = k => CX[SUITES[k]] + 1.5;
export const MAXF = 5, storeys = u => u.floor ? Math.max(2, Math.min(MAXF, u.floor)) : 1; // one level adds half of the second floor, the next the rest of it, then a whole floor each
export const HALL = [6, 7, 8, 9], PUB = [4, 5, ...HALL, 10, 11]; // bays that make way: for the great hall on every floor, and for the sports bar on the fifth
export const cols = (u, f) => { // what is built on each floor. The wings stop at the third, so the middle stands above them
  const n = storeys(u); if (f >= n) return []; const C = !f ? [...MID.slice(0, Math.min(16, 6 + 2 * (u.bays || 0))), ...wings(u)] : u.floor === 1 ? FAR.slice(0, 8) : [...FAR, ...(f < 3 ? wings(u) : [])];
  return u.sports && f === 4 ? C.filter(c => !PUB.includes(c)) : u.atrium ? C.filter(c => !HALL.includes(c)) : C; };
export const openBays = u => { const o = [], S = suites(u).flatMap(c => [c, c + 1]); for (let f = 0; f < storeys(u); f++) for (const c of cols(u, f)) if (f !== 2 || !S.includes(c)) o.push(f * COLS + c); return o; };
export const WALK = [[-46, -13.9], [-51, -13.5], [-54.6, -10.6], [-55.2, -5], [-54.3, 1], [-50.3, 7.6], [-48.5, 17], [-49.3, 25], [-51.2, 31.5], [-51.3, 37.5], [-50.6, 45], [-51.2, 52]]; // the garden path past the practice greens
// The car park. A drive comes down the middle from the gate to one aisle, later two, with a drive at each side joining them. Cars keep to the right.
export const AISLE = [-61, -77.6], SIDE = 40.5, BAYZ = -55.6; // BAYZ: the lay-by where the valets work
export const LOT = []; // x, z, which way the parked car faces, aisle (2: along the side drives, 3 and 4: the outer car parks off each aisle, 5: the garage, 6: underground), level in the garage
for (const [z, x0, h, a] of [[-55.2, 4.5, 0, 0], [-66.7, 7.5, Math.PI, 0], [-71.9, 7.5, 0, 1], [-83.3, 7.5, Math.PI, 1]]) for (let x = x0; x < 35; x += 3) for (const s of [-1, 1]) LOT.push([s * x, z, h, a]);
for (let k = 0; k < 6; k++) for (const s of [-1, 1]) LOT.push([s * 46, -65.5 - 3 * k, s * Math.PI / 2, 2]);
const OUT = 51.4; for (const s of [-1, 1]) for (const [z, h, a] of [[-55.2, 0, 3], [-66.7, Math.PI, 3], [-71.9, 0, 4], [-83.3, Math.PI, 4]]) for (let k = 0; k < 10; k++) LOT.push([s * (55.5 + 3 * k), z, h, a]); // 94 to 133 west, 134 to 173 east
export const GAR = [68.5, -69.5], GLV = 3.1, PORTAL = [-14, -105.5], PAVIL = [-14.5, -48.7], tiers = u => [0, 0, 0, 0, 0, 4, 5, 5][u.park || 0];
for (let l = 0; l < 5; l++) for (const [z, h] of [[-11.2, 0], [-2.75, Math.PI], [2.75, 0], [11.2, Math.PI]]) for (let k = 0; k < 10; k++) LOT.push([GAR[0] - 13.5 + 3 * k, GAR[1] + z, h, 5, l]); // 174 to 373
for (let k = 0; k < 120; k++) LOT.push([PORTAL[0] - 6, PORTAL[1], 0, 6]); // 374 to 493
// The road behind has a row of its own along its far side (7). Later it runs on past the garage, to a field with the same two aisles (8 and 9)
export const FIELD = 91, FX0 = 96, fieldN = () => SITE.id === 'home' ? 16 : 12; // its drive, where its rows begin, and how many spaces there are to a row
for (let k = 0; k < 12; k++) for (const s of [-1, 1]) LOT.push([s * (10.5 + 3 * k), -97.2, Math.PI, 7]); // 494 to 517
for (let k = 0; k < 14; k++) LOT.push([49.5 + 3 * k, -97.2, Math.PI, 7]); // 518 to 531
for (const [z, h, a] of [[-55.2, 0, 8], [-66.7, Math.PI, 8], [-71.9, 0, 9], [-83.3, Math.PI, 9]]) for (let k = 0; k < 16; k++) LOT.push([FX0 + 1.5 + 3 * k, z, h, a]); // 532 to 595
const seq = (a, b) => Array.from({ length: b - a }, (_, i) => a + i), LISTS = {};
export const slots = u => { const p = u.park || 0, K = SITE.id + p; return LISTS[K] || (LISTS[K] = [...seq(0, [42, 82, 94][Math.min(p, 2)]), ...(p > 2 ? seq(94, 134) : []), ...(p > 3 && p < 5 ? seq(134, 174) : []), ...(p > 4 ? seq(174, 174 + 40 * tiers(u)) : []), ...(p > 1 ? seq(494, p > 3 ? 532 : 518) : []), ...(p > 3 ? seq(532, 596).filter(i => (i - 532) % 16 < fieldN()) : []), ...(p > 6 ? seq(374, 494) : [])]); }; // the spaces you own
// the people who work here, and the guests who stay the night, leave their cars furthest from the door, so the guests of the day get the rest
export const people = (u, staff = {}) => { let n = Object.values(staff).reduce((a, b) => a + b, 0) * 1.2; for (const [k, w] of [['floor', 3], ['kiosk', 1], ['lesson', 2], ['club', 6], ['grill', 8], ['bar', 4], ['skybar', 3], ['sports', 8], ['store', 2], ['shop', 3], ['spa', 6], ['lounge', 5], ['stay', 14], ['hall', 12], ['metro', 2], ['marina', 7], ['cruise', 8], ['beach', 3], ['holes', 2], ['mini', 2], ['valet', 2], ['atrium', 6], ['light', 2], ['turf', 2]]) n += w * (u[k] || 0); return n; };
export const ours = (u, staff) => { const A = slots(u).filter(i => LOT[i][3] < 5 || LOT[i][3] > 6), n = Math.min(Math.round(people(u, staff)), Math.max(2, A.length - [40, 76, 94, 134, 174, 134, 134, 134][u.park || 0])), o = []; const far = i => Math.abs(LOT[i][0]) + 1.2 * (-50 - LOT[i][1]) + (i * 7919 % 31) * .9; A.sort((a, b) => far(b) - far(a)); for (const i of A) { if (o.length >= n) break; if (i * 2654435761 % 97 > 17) o.push(i); } return o; }; // a few gaps left between them
export const spaces = u => slots(u).length, layby = (i, u) => !!u.valet && LOT[i][1] === -55.2 && Math.abs(LOT[i][0]) < 12; // the lay-by takes six spaces
const NH = {
  lotL: [-28, -45], lotM: [0, -45], lotR: [28, -45], L1: [-28, -30], L2: [-28, -14], R1: [28, -30], R2: [28, -14], PL: [-31, -10.4], Pa: [-24, -10.4], Pb: [-12, -10.4], P0: [0, -10.4], Pc: [12, -10.4], Pd: [22, -10.4], PR: [31, -10.4],
  hut: [1.2, -13.6], kiosk: [22, -11.4], atrium: [0, -10.2], store: [-26, -9.7], club: [0, -21], court: [0, -12.6], snack: [-20.5, -12.4], vend1: [-13, -12.2], vend2: [12.5, -12.2], X1: [-36, -13.8], grill: [-42, -14.6], bar: [-52.4, -13], putt: [-54.3, 1], chip: [-51.3, 37.5], W1: [-50.3, 7.6], W2: [-48.5, 17], W3: [-49.3, 25], X2: [-55, -6], shop: [34.5, -19], X3: [34.5, -13.9], barn: [54, -18.3], tee1: [58, -10], X4: [46, -13.9], acad: [41.3, -8.4], coffee: [-8.2, -12.9], fire: [-39.2, -8.2], Y1: [49.4, -8.6], clinic: [49.4, 4.4], mini: [61.3, 6.8], repair: [43.6, -21.4], S1: [-49.8, -16.6], spa: [-49.3, -26.4], R3: [28, -34.9], lounge: [43.5, -35], tee10: [-67.9, -20.8], 'Y-': [-49.6, -51], 'Z-': [-50.4, -53], 'Y+': [44, -50.9], 'Z+': [53.9, -51], 'F+': [94.6, -51], pav: [-14.5, -45.2], stairs: [24.95, -10.2]
};
let N = NH; export const NODES = { ...N };
// the walks between them come from ways.js. A walk that has not been laid yet still counts, as a long way round, so nobody is ever stranded
let adj = {}, memo = {}, laid = {}; const sharp = (a, b, c) => { const x = b[0] - a[0], z = b[1] - a[1], X = c[0] - b[0], Z = c[1] - b[1]; return (x * X + z * Z) / (Math.hypot(x, z) * Math.hypot(X, Z) || 1); };
const nets = {}, net = id => nets[id] || (nets[id] = (() => { // every walk at one club, as a line of points
  const N = id === 'home' ? NH : { ...NH, ...LANDS[id].N }, W = WAYS[id].map(([a, b, w, when = () => true, via = []]) => ({ a, b, w, when, V: [N[a], ...via, N[b]] })), ahead = (n, V, me) => { let o = null, m = .55; for (const q of W) { if (q === me || !q.w !== !me.w || q.a !== n && q.b !== n) continue; const P = q.a === n ? q.V[1] : q.V[q.V.length - 2], c = sharp(V, N[n], P); if (c > m) { m = c; o = P; } } return o; }; // the walk that carries straight on, so that two pieces meet without a kink
  for (const q of W) { q.P = curve(q.V, q.w ? ahead(q.a, q.V[1], q) : null, q.w ? ahead(q.b, q.V[q.V.length - 2], q) : null); let d = 0; for (let i = 1; i < q.P.length; i++) d += Math.hypot(q.P[i][0] - q.P[i - 1][0], q.P[i][1] - q.P[i - 1][1]); q.d = d; } return W;
})());
function link() { adj = {}; memo = {}; laid = {}; for (const k in N) adj[k] = []; link.W = net(SITE.id); for (const q of link.W) { adj[q.a].push([q.b, q, 1]); adj[q.b].push([q.a, q, 0]); } }
export const walks = () => link.W, lay = u => { let k = ''; for (const q of link.W) { const o = q.when(u) ? 1 : 0; k += o; q.on = o; } if (k !== laid) { laid = k; memo = {}; } }; // what has been built by now
export const paved = u => link.W.filter(q => q.w && q.when(u)).map(q => [q.P, q.w]), trails = u => { const o = []; for (const q of link.W) if (q.when(u)) for (let i = 1; i < q.P.length; i++) o.push([...q.P[i - 1], ...q.P[i]]); return o; }; // as lines to pave; and every way people walk, in short straight pieces
export function nudge(u, x, z, r) { for (let n = 0; n < 2; n++) for (const q of link.W) { if (!q.w || !q.when(u)) continue; for (let i = 1; i < q.P.length; i++) { const [a, b] = q.P[i - 1], dx = q.P[i][0] - a, dz = q.P[i][1] - b, t = Math.min(1, Math.max(0, ((x - a) * dx + (z - b) * dz) / (dx * dx + dz * dz || 1))), X = x - a - dx * t, Z = z - b - dz * t, d = Math.hypot(X, Z); if (d < q.w + r) { const l = Math.hypot(dx, dz) || 1, [ux, uz] = d > .05 ? [X / d, Z / d] : [-dz / l, dx / l], m = q.w + r + .05 - d; x += ux * m; z += uz * m; } } } return [x, z]; } // a lamp or a flower bed put down on a walk steps to the edge of it
export const offWays = (x, z, id) => { let m = 1e9; for (const q of net(id)) for (let i = 1; i < q.P.length; i++) { const [a, b] = q.P[i - 1], dx = q.P[i][0] - a, dz = q.P[i][1] - b, t = Math.min(1, Math.max(0, ((x - a) * dx + (z - b) * dz) / (dx * dx + dz * dz || 1))), d = Math.hypot(a + dx * t - x, b + dz * t - z) - (q.w || 1.5); if (d < m) m = d; } return m; }; // how far a spot is from the edge of any walk there will ever be
// corners taken in a curve, as people do
export function soften(P, r = 1.5) { const o = [P[0]]; for (let i = 1; i < P.length - 1; i++) { const a = P[i - 1], b = P[i], c = P[i + 1]; if (a[1] !== b[1] || b[1] !== c[1] || sharp([a[0], a[2]], [b[0], b[2]], [c[0], c[2]]) > .93) { o.push(b); continue; } const la = Math.hypot(a[0] - b[0], a[2] - b[2]), lc = Math.hypot(c[0] - b[0], c[2] - b[2]), q = Math.min(r, la * .5, lc * .5); if (q < .15) { o.push(b); continue; } const f = (k, l) => [b[0] + (k[0] - b[0]) / l * q, b[2] + (k[2] - b[2]) / l * q], p = f(a, la), n = f(c, lc); for (let k = 0; k <= 4; k++) { const t = k / 4, u = 1 - t; o.push([u * u * p[0] + 2 * u * t * b[0] + t * t * n[0], b[1], u * u * p[1] + 2 * u * t * b[2] + t * t * n[1]]); } } o.push(P[P.length - 1]); return o; }
export function route(a, b) { // the way between two named places, along the walks
  const k = a + '>' + b; if (memo[k]) return memo[k]; if (a === b || !adj[a] || !adj[b]) return memo[k] = [[N[b][0], 0, N[b][1]]]; const D = { [a]: 0 }, P = {}, open = new Set([a]);
  while (open.size) { let u = null; for (const x of open) if (u === null || D[x] < D[u]) u = x; open.delete(u); if (u === b) break; for (const [v, q, f] of adj[u]) { const d = D[u] + q.d * (q.on === 0 ? 8 : 1); if (D[v] === undefined || d < D[v]) { D[v] = d; P[v] = [u, q, f]; open.add(v); } } }
  let c = b, o = [N[b]]; while (c !== a && P[c]) { const [u, q, f] = P[c], L = f ? q.P : [...q.P].reverse(); o = [...L, ...o.slice(1)]; c = u; } return memo[k] = soften(o.map(p => [p[0], 0, p[1]]));
}
export const lotNode = i => { const [x, , , a] = LOT[i]; return a === 6 ? 'pav' : a > 7 || a === 7 && x > 60 ? 'F+' : a === 7 ? x < 0 ? 'lotL' : 'lotR' : a > 2 ? x < 0 ? 'Z-' : 'Z+' : nearLot(x); };
export const nearLot = x => x < -14 ? 'lotL' : x > 14 ? 'lotR' : 'lotM';
export const nearProm = x => x < -26 ? 'PL' : x > 26 ? 'PR' : x < -18 ? 'Pa' : x < -6 ? 'Pb' : x < 6 ? 'P0' : x < 17 ? 'Pc' : 'Pd';
// from the promenade to the tee mat of a bay. Upstairs by the east tower: way 0 the stairs, 1 the escalator, 2 the lift
export const nearBay = (i, way = 0) => bayF(i) ? way > 2 ? 'atrium' : 'stairs' : nearProm(bayX(i));
// The great hall in the middle of the building: lifts either side of the glass, two lanes of escalators that cross, and a slide that winds round the balls falling from the roof
export const HX = 4.65, ESC = [-4.75, -5.6], SPIN = [-2.15, 1.6];
function hall(f, way, down) { // from the promenade to the gallery on floor f. way 3 the escalators, 4 and 5 the lifts, 6 the slide
  const Y = k => k ? floorY(k) + .07 : 0; if (way === 4 || way === 5) { const s = way === 4 ? -1 : 1, x = s * HX; return [[s * .7, 0, -10.2], [s * .7, 0, -7], [x, 0, -6.6], [x, 0, -3.2], [x, 0, -1.4], [x, Y(f), -1.4], [x, Y(f), -3.2], [x, Y(f), -6.9]]; }
  if (way === 6) { const [z, r] = SPIN, o = [[-.7, 0, -10.2], [-.7, 0, -7], [-3.8, 0, -6.4], [-3.5, 0, z - r], [-2.4, .12, z - r]]; for (let i = 0; i <= f * 18; i++) { const a = -Math.PI / 2 + i * Math.PI / 9; o.push([Math.cos(a) * r, .2 + FH * i / 18, z + Math.sin(a) * r]); } return [...o, [3.2, Y(f) + .3, z - r], [3.9, Y(f), z - r], [4.5, Y(f), -6.9]]; }
  const o = []; for (let k = 0; k < f; k++) { const b = (k + (down ? 1 : 0)) % 2, s = b ? 1 : -1, z = ESC[b]; if (!k) o.push([s * .7, 0, -10.2], [s * .7, 0, -7], [s * 3.8, 0, -6.5]); o.push([s * 3.8, Y(k), z], [s * 2.7, Y(k) + .05, z], [-s * 2.7, Y(k + 1), z], [-s * 3.8, Y(k + 1), z]); if (k === f - 1) o.push([-s * 4.4, Y(f), -6.9]); } return o;
}
export function climb(f, way, down) { // from the promenade to the landing on floor f
  if (way > 2) return hall(f, way, down);
  const Y = k => k ? floorY(k) + .07 : 0; if (way === 2) return [[26.9, 0, -9.9], [26.9, 0, -3.2], [26.9, 0, -1.4], [26.9, Y(f), -1.4], [26.9, Y(f), -3]];
  const x = way ? down ? 25.4 : 24.52 : 24.97, o = []; for (let k = 0; k < f; k++) { if (k) o.push([26.7, Y(k), -3], [26.7, Y(k), -7.2]); o.push([x, Y(k), k ? -7.6 : -9.5], [x, Y(k) + .1, -8.6], [x, Y(k + 1), -3.2]); } return [...o, [x, Y(f), -2.9]];
}
export function toBay(i, way = 0, down) {
  const x = bayX(i), f = bayF(i), y = f ? floorY(f) + .07 : 0; if (!f) return bow([[x + .4, 0, -10.2], [x + .4, 0, -3.6], [x + .7, 0, -2.6]]);
  const up = climb(f, way, down), a = way > 2 ? up[up.length - 1][0] : x > 26 ? 26.9 : 23.6, o = [...up, ...(way > 2 ? [] : [...(x > 26 ? [[26.9, y, -3]] : [[23.9, y, -3.1]]), [a, y, -6.9]])]; if (SITE.id === 'city') for (let k = 1, n = Math.ceil(Math.abs(x - a) / 6); k < n; k++) o.push([a + (x + .4 - a) * k / n, y, -6.9]); // along the back of an upper floor: following the curve
  return bow([...o, [x + .4, y, -6.9], [x + .4, y, -3.6], [x + .7, y, -2.6]]);
}
// the sports bar on the fifth floor, either side of the great hall: two bars, high tables, a counter along the rail, and booths at the back once it has grown
const half = s => [['bar', s * 9.9, -3.5], ['rail', s * 10.9, -1.25], ['table', s * 7.5, -2.35], ['bar', s * 8, -3.5], ['rail', s * 9.1, -1.25], ['table', s * 10.5, -2.35], ['rail', s * 7.2, -1.25]], booths = s => [['booth', s * 11, -8.1], ['booth', s * 9.1, -8.1], ['booth', s * 7.2, -8.1]];
export const SEATS = [...half(-1).flatMap((a, i) => [a, half(1)[i]]), ...booths(-1).flatMap((a, i) => [a, booths(1)[i]])];
export function toPub(i, way) { const [k, x, z] = SEATS[i], y = floorY(4) + .07, s = Math.sign(x), P = climb(4, way); return bow([...P, [s * 6.5, y, -6.9], ...(k === 'booth' ? [[x, y, -6.9]] : [[s * 6.5, y, -3], [x, y, k === 'rail' ? -1.9 : -2.95]])]); }
export function hop(i, j) { // from a bay upstairs straight to the sports bar: along the back to the hall, and up in the lift
  const f = bayF(i), s = SEATS[j][1] < 0 ? -1 : 1, x = s * HX, y = floorY(f) + .07, Y = floorY(4) + .07, w = s < 0 ? 4 : 5; return [...toBay(i, w).slice(climb(f, w).length - 1).reverse(), ...bow(f === 4 ? [] : [[x, y, -3.2], [x, y, -1.4], [x, Y, -1.4], [x, Y, -3.2]]), ...toPub(j, w).slice(climb(4, w).length - 1)];
}
export const pathLen = P => { let L = 0; for (let i = 1; i < P.length; i++) L += Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1], P[i][2] - P[i - 1][2]); return L; };
export function along(P, s, o) { // point and heading at distance s
  for (let i = 1; i < P.length; i++) { const a = P[i - 1], b = P[i], dx = b[0] - a[0], dy = b[1] - a[1], dz = b[2] - a[2], l = Math.hypot(dx, dy, dz); if (s <= l || i === P.length - 1) { const t = l ? Math.min(1, s / l) : 1; o.x = a[0] + dx * t; o.y = a[1] + (b[1] - a[1]) * t; o.z = a[2] + dz * t; if (Math.abs(dx) + Math.abs(dz) > .01) o.r = Math.atan2(dx, dz); o.v = l ? Math.abs(dy) / l : 0; return o; } s -= l; } return o;
}
const lane = (a, dx) => (a === 7 ? LOOP : AISLE[a > 7 ? a - 8 : a > 2 ? a - 3 : a]) + (dx > 0 ? 1.6 : -1.6), GATE = -240;
export function bend(P, r = 3.3) { // the same corners, driven rather than turned on the spot
  const o = [[P[0][0], 0, P[0][1]]]; for (let i = 1; i < P.length - 1; i++) { const [a, b, c] = [P[i - 1], P[i], P[i + 1]], la = Math.hypot(a[0] - b[0], a[1] - b[1]), lc = Math.hypot(c[0] - b[0], c[1] - b[1]), q = Math.min(r, la / 2, lc / 2); if (q < .05) { continue; } const p = [b[0] + (a[0] - b[0]) / la * q, b[1] + (a[1] - b[1]) / la * q], n = [b[0] + (c[0] - b[0]) / lc * q, b[1] + (c[1] - b[1]) / lc * q]; for (let k = 0; k <= 6; k++) { const t = k / 6, u = 1 - t; o.push([u * u * p[0] + 2 * u * t * b[0] + t * t * n[0], 0, u * u * p[1] + 2 * u * t * b[1] + t * t * n[1]]); } }
  const e = P[P.length - 1]; o.push([e[0], 0, e[1]]); return o;
}
// A road runs round behind the car park as well, from the main drive to the side drives, once there is a second row. So a car can come to its space from either end of the lane and leave by either end
export const LOOP = -91.5; const loop = dx => LOOP + (dx > 0 ? 1.6 : -1.6);
// backing out: P.rev is how much of the way is driven in reverse. o: 1 when it leaves by the side drive and the road behind
function back(i, way, o = 0) { // way: the rest of the drive, from where the car has straightened up
  const [x, z, , a] = LOT[i], s = Math.sign(x), t = o ? -s : s; let B, F; if (a === 2) { const X = s * SIDE + 1.6; B = [[x, z], [X, z], [X, z + 4.6]]; F = [[X, z + 4.6], ...way(null)]; } else { const L = lane(a, -t); B = [[x, z], [x, L], [x + t * 4.6, L]]; F = [[x + t * 4.6, L], ...way(L)]; }
  const b = bend(B, 4), P = [...b, ...bend(F).slice(1)]; P.rev = pathLen(b); return P;
}
// how cars reach the club's own drive: straight down it at home, by way of the coast road at the other place
let IN = [[-2, GATE]], OUT_ = [[2, GATE]], CP = [0, 0], caches = []; const moved = P => { if (!CP[0] && !CP[1]) return P; const o = P.map(p => [p[0] + CP[0], p[1], p[2] + CP[1]]); o.rev = P.rev; return o; };
export const parkAt = (x, z) => [x + CP[0], z + CP[1]], parkOff = () => CP;
const once = f => { let m = {}; caches.push(() => m = {}); return (...k) => m[k] || (m[k] = moved(f(...k))); };
export const CARIN = once((i, v = 0) => { // v 1: round behind and down the side
  const [x, z, , a] = LOT[i], s = Math.sign(x), X = s * SIDE - 1.6, R = loop(s), top = [...IN, [-2, R], [X, R]];
  if (a === 7) return bend([...IN, [-2, R], [x, R], [x, z]]);
  if (a > 7) { const Z = lane(a, 1), W = FIELD - 1.6; return bend([...IN, [-2, R], [W, R], [W, Z], [x, Z], [x, z]]); }
  if (a === 6) { const Z = PORTAL[1] - 2.25; return bend([...IN, [-2, Z], [PORTAL[0] + 1, Z], [PORTAL[0] - 5, Z]]); }
  if (a === 5) { const Z = lane(0, 1); return bend([...(v ? [...top, [X, Z]] : [...IN, [-2, Z]]), [GAR[0] - 19, Z], [GAR[0] - 13, Z]]); }
  if (a === 4) { const Z = lane(0, s), Y = lane(1, s), W = s * OUT - 1.5; return bend([...(v ? [...top, [X, Z]] : [...IN, [-2, Z]]), [W, Z], [W, Y], [x, Y], [x, z]]); }
  if (a === 3) { const Z = lane(0, s); return bend([...(v ? [...top, [X, Z]] : [...IN, [-2, Z]]), [x, Z], [x, z]]); }
  if (a === 2) { if (v) return bend([...top, [X, z], [x, z]]); const L = lane(0, s); return bend([...IN, [-2, L], [s * SIDE + 1.6, L], [s * SIDE + 1.6, z], [x, z]]); }
  const L = lane(a, v ? -s : s); return bend([...(v ? [...top, [X, L]] : [...IN, [-2, L]]), [x, L], [x, z]]);
});
export const CAROUT = once((i, v = 0) => {
  const s = Math.sign(LOT[i][0]), X = s * SIDE + 1.6, T = lane(1, -s), A = LOT[i][3], R = loop(-s), end = [[X, R], [2, R], ...OUT_];
  if (A === 7) return back(i, L => [[2, L], ...OUT_]);
  if (A > 7) { const W = FIELD + 1.6; return back(i, L => [[W, L], [W, R], [2, R], ...OUT_]); }
  if (A === 6) { const Z = PORTAL[1] + 2.25; return bend([[PORTAL[0] - 5, Z], [PORTAL[0] + 1, Z], [2, Z], ...OUT_]); }
  if (A === 5) { const Z = lane(0, -1); return bend([[GAR[0] - 13, Z], [GAR[0] - 19, Z], ...(v ? [[X, Z], ...end] : [[2, Z], ...OUT_])]); }
  if (A === 4) { const Z = lane(0, -s), W = s * OUT + 1.5; return back(i, L => [[W, L], [W, Z], ...(v ? [[X, Z], ...end] : [[2, Z], ...OUT_])]); }
  if (A === 3) return back(i, L => v ? [[X, L], ...end] : [[2, L], ...OUT_]);
  if (A === 2) return back(i, () => v ? end : [[X, T], [2, T], ...OUT_]);
  return v ? back(i, L => [[X, L], ...end], 1) : back(i, L => [[2, L], ...OUT_]);
});
// which way a driver goes: the far spaces are nearer by the road behind, the middle ones straight down the drive, and the rest as it comes
export const turnoff = (i, u, r) => { const [x, , , a] = LOT[i], X = Math.abs(x); return (u.park || 0) < 2 || a > 5 ? 0 : r < (a > 1 ? .82 : a ? X > 22 ? .75 : X > 14 ? .4 : .1 : X > 26 ? .6 : X > 18 ? .3 : 0) ? 1 : 0; };
// the valets: guests stop in the lay-by, someone parks the car, and brings it back when they are done
export const STOP = [7, 1.5, -4], mayValet = i => LOT[i][3] < 2 && Math.abs(LOT[i][0]) > 13;
export const VALIN = once(k => bend([...IN, [-2, -62.6], [-12.2, -62.6], [-12.2, BAYZ], [STOP[k], BAYZ]])), VALOUT = once(k => bend([[STOP[k], BAYZ], [10.4, BAYZ], [10.4, -62.6], [2, -62.6], ...OUT_]));
export const VALPARK = once((k, i) => { const [x, z, , a] = LOT[i], s = Math.sign(x), L = lane(a, s); return bend([[STOP[k], BAYZ], [10.4, BAYZ], ...(a ? [[10.4, -62.6], [2, -62.6], [2, L]] : [[10.4, L]]), [x, L], [x, z]]); });
export const VALGET = once((k, i) => { const [x, , , a] = LOT[i], s = Math.sign(x); return back(i, L => [...(a ? [[-2, L], [-2, -62.6]] : []), ...(!a && s < 0 ? [[-12.2, L], [-8, BAYZ]] : [[-12.2, -62.6], [-12.2, BAYZ]]), [STOP[k], BAYZ]]); });
// on foot from a parked car to the club's side of the car park: round the back of it, along the edge of the aisle, and over where the cars leave room
export const ONFOOT = once(i => {
  const [x, z, , a] = LOT[i], s = Math.sign(x), n = nearLot(x), X = { lotL: -27, lotM: 0, lotR: 27 }[n], g = x + 1.5; let P;
  if (a === 6) P = [[PAVIL[0], 0, PAVIL[1] + .6], [PAVIL[0], 0, PAVIL[1] + 3]]; else if (a === 5) P = [[GAR[0] - 14.6, 0, GAR[1] + 17.3], [GAR[0] - 14.6, 0, GAR[1] + 18.4]];
  else if (a === 7) { const Z = LOOP - 2.7, X = s * 27; P = x > 60 ? [[g, 0, z], [g, 0, Z], [FIELD + 3.6, 0, Z], [FIELD + 3.6, 0, -53]] : [[g, 0, z], [g, 0, Z], [X, 0, Z], [X, 0, -45.4]]; }
  else if (a > 7) { const A = AISLE[a - 8] + (z > AISLE[a - 8] ? 2.5 : -2.5); P = [[g, 0, z], [g, 0, A], [FIELD + 3.6, 0, A], [FIELD + 3.6, 0, -53]]; }
  else if (a > 2) { const A = AISLE[a - 3] + (z > AISLE[a - 3] ? 2.5 : -2.5); P = [[g, 0, z], [g, 0, A], [s * 50.4, 0, A], [s * 50.4, 0, -53]]; }
  else if (a === 2) P = [[x, 0, z + 1.5], [s * 43.2, 0, z + 1.5], [s * 43.2, 0, -58.4], [X, 0, -58.4], [X, 0, -45.4]];
  else if (z === -55.2) { const q = s * (Math.abs(x) < 14 ? 2.4 : 27); P = [[g, 0, z], [g, 0, -51], [q, 0, -51], [q, 0, -45.4]]; }
  else { const A = AISLE[a] + (z > AISLE[a] ? 2.5 : -2.5); P = X ? [[g, 0, z], [g, 0, A], [X, 0, A], [X, 0, -45.4]] : [[g, 0, z], [g, 0, A], ...(a ? [[s * 6.6, 0, A], [s * 6.6, 0, -61]] : [[s * 9, 0, A]]), [s * 9, 0, -59.6], [s * 9, 0, -51], [s * 2.4, 0, -51], [s * 2.4, 0, -45.4]]; }
  return soften(P, 1.2);
});
export const TABLES = [[-46.1, -22.7], [-37.9, -22.7], [-46.1, -19.5], [-37.9, -19.5], [-42, -19.3]];
export const PUTTS = [[-62, 12], [-58, 15], [-64, 17], [-59, 20], [-61, 24], [-57, 11], [-65, 22], [-62, 27]], CHIPS = [[-55, 45], [-56, 49], [-57, 53], [-54, 41], [-60, 56]];
// mini golf, from art/putt.py: tee, two points on the way and the cup of each winding lane, measured from the middle of the garden; lamp posts round its edge
export const MINI = [57.5, 34], LANES = [[-0.03,-25.42,-2.2,-26.0,-5.0,-25.1,-7.2,-22.9], [-8.3,-19.34,-8.6,-17.4,-8.6,-15.0,-8.4,-12.6], [-8.66,-9.38,-9.3,-7.6,-7.7,-5.2,-8.6,-2.5], [-3.74,-3.83,-4.1,-6.0,-3.3,-8.8,-3.9,-11.5], [-3.11,-14.93,-3.0,-17.4,-1.5,-20.0,1.2,-20.6], [7.37,-23.83,7.9,-21.9,7.9,-19.6,7.9,-17.0], [8.31,-13.49,8.6,-11.4,7.9,-9.0,8.3,-6.3], [3.74,-3.51,4.1,-5.6,3.5,-8.4,3.9,-11.0], [3.2,-13.82,2.8,-15.2,1.5,-16.5,-0.2,-16.9], [-8.55,1.54,-8.55,3.4,-8.55,5.6,-8.55,8.0], [-8.8,12.04,-9.3,13.9,-7.9,16.4,-8.7,18.9], [-7.47,22.76,-6.2,24.9,-3.0,26.5,0.3,26.2], [3.68,26.31,6.0,26.5,8.8,25.0,10.1,22.2], [10.63,18.41,10.7,16.4,10.6,14.2,10.6,11.8], [10.52,8.09,10.1,5.4,8.1,2.9,5.3,1.9], [4.56,7.37,5.3,9.0,4.7,11.2,5.2,13.5], [4.45,16.84,2.9,16.2,0.9,14.4,-0.6,12.3], [2.61,21.74,0.6,21.3,-2.0,22.0,-4.1,19.9]], LANTERNS = [[-9.75,-20.9],[-9.95,-11.1],[-9.7,-0.9],[-10.1,10.2],[-9.2,21.4],[1.6,27.9],[11.9,20.6],[11.7,10.2],[9.2,-4.6],[9.3,-15.4],[8.9,-24.6]];
export const CLINIC = [57.2, .3], FIRES = [[-43.4, -7.6], [-39.7, -4.7], [-43.4, -1.6]], COTTAGES = [[-60.5, 76, .5], [-61, 91, .35], [-61, 106, .5], [-61, 120, .35]], LODGE = [-60, 137.5];
// ---------- the second place: the same rooms and the same tee line, put somewhere else. Everything is still worked out as at home;
// shift() says how far a spot has moved, room by room, and the walks between the rooms are drawn up afresh
export const SITE = { id: 'home' }; const ZERO = [0, 0, 0]; let ROOMS = []; const HOME = { N: NH };
const COAST = {
  cp: [96, 20], IN: [[-252, -118.2], [-2, -118.2]], OUT: [[2, -118.2], [250, -118.2]],
  rooms: [ // x0, z0, x1, z1 at home, then the move
    [33, -50, 60, -33, -143.5, 10], [-28, -42, -20, -35, -12.6, 7], [-66, -52, -49, -20.5, -65, 12], [-50, -36, -34, -15.5, 102, 28], [-62, -20, -50, -8.5, 116, 48.5], [27, -31, 42.6, -17, -34.5, -2], [42.6, -31, 50, -20, -61, -2],
    [-24, -43.2, 24, -20.6, -66, 3], [-76, -7, -45, 34, -6, 6], [-76, 34, -45, 62, -32, -30], [46, 4.5, 72, 64, -181.5, -4], [48, -9, 68, 4.5, -151.2, -3.3],
    [-72, 68, -50, 83.5, -89.5, -84], [-72, 83.5, -50, 98.5, -105, -93], [-72, 98.5, -50, 113, -121, -104], [-72, 113, -50, 129, -137, -116], [-72, 129, -46, 150, -116, -165.5], [-400, -400, 400, -43.2, 96, 20]],
  N: { lotL: [68, -25], lotM: [96, -25], lotR: [124, -25], T1: [46, -23.5], T2: [44.6, -12], Q1: [10.5, -13], shop: [0, -21.8], repair: [-17.4, -23.4], X1: [-42, -14], K1: [-54, -13], K2: [-66, -9], K3: [-83, -8], club: [-66, -18], B3: [124, -17.8], putt: [-57.5, 9], chip: [-83.3, 7.5], clinic: [-92, 5], Z1: [-104, -14], mini: [-120.5, 2], lounge: [-100, -24.4], spa: [-114.6, -12], D1: [48, -3], grill: [52.3, 7.6], D2: [53, 15], D3: [60, 17], bar: [60, 29], beach: [84, -18.6], B2: [104, -18.6], marina: [134, -17], L1: [-110.2, -3], L2: [-110.2, 40], L3: [-106, 62], light: [-101, 71] }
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
  N: { lotL: [-132, -37], lotM: [-104, -37], lotR: [-76, -37], K0: [-64.5, -37.2], K1: [-60.6, -30], K2: [-58, -19], K3: [-55.6, -9.6], X1: [-39.4, -1.4], L1: [-28, -36.4], L2: [-34, -6], C0: [0, -42], F1: [-41.4, 2.4], fire: [-46.9, 8.3], bar: [-58.2, -3], grill: [-47, -11.6], trucks: [-80, -20],
    W0: [-76, -6.1], V0: [-80.4, -5.6], V1: [-84.9, -5.3], mini: [-84.5, 8.2], W1: [-103, -5], W2: [-106.6, 20], W3: [-107.4, 34], putt: [-121.6, 5.4], chip: [-116.6, 42], W4: [-74.6, 8], W5: [-74.8, 24], clinic: [-73, 33.4], W6: [-132, -10.6], screen: [-151, -9.4],
    R1: [28, -30], R3: [28, -40.4], S0: [29.5, -18], R2: [34.2, -5.4], X4: [51.6, 6.2], shop: [38, -15.2], repair: [49.6, -14.8], lounge: [47.5, -39], E1: [60, -11.6], spa: [81.2, -27], H1: [56.2, 13], H2: [57.6, 20.6], hall: [58.6, 24], E2: [81, -11.1], tee1: [101, -12], M1: [28.6, -62], M2: [28.6, -88], metro: [19.4, -97.8], stay: [72, -62.6] }
};
for (const L of [COAST, CITY]) for (const k of ['Y-', 'Z-', 'Y+', 'Z+', 'F+', 'pav']) L.N[k] = [NH[k][0] + L.cp[0], NH[k][1] + L.cp[1]];
for (const k in NH) if (!CITY.N[k] && bent(...NH[k])) { const q = arc(...NH[k]); CITY.N[k] = [q[0], q[1]]; }
const LANDS = { coast: COAST, city: CITY, cliff: { cp: [0, 0], IN: [[-2, -118]], OUT: [[2, -118]], rooms: [], N: {} } }; // where things stand at the cliffs is in cliffways.js
// how far a spot has moved, and how far it has turned
export function shift(x, z) { for (const r of ROOMS) if (x >= r[0] && x <= r[2] && z >= r[1] && z <= r[3]) return [r[4], r[5], 0]; if (SITE.id === 'city' && bent(x, z)) { const q = arc(x, z); return [q[0] - x, q[1] - z, q[2]]; } return ZERO; }
export function setSite(id = 'home') {
  if (SITE.id === id) return; SITE.id = id; const c = LANDS[id] || null; ROOMS = c ? c.rooms : []; CP = c ? c.cp : [0, 0]; IN = c ? c.IN : [[-2, GATE]]; OUT_ = c ? c.OUT : [[2, GATE]]; for (const f of caches) f();
  N = c ? { ...HOME.N, ...c.N } : HOME.N; for (const k in NODES) delete NODES[k]; Object.assign(NODES, N); link();
}
link();
// on the sand, and at the top of the lighthouse
export const SANDS = [...Array.from({ length: 12 }, (_, i) => [71.4 + i * 4, -9.4 + [0, 1.9, .7][i % 3]]), ...Array.from({ length: 6 }, (_, i) => [75 + i * 7.6, -2.4])], LIGHT = [-98, 78], DOCK = [88, -3];
