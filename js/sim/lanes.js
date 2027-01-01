// Where the lanes of the estate run and where every lot lies along them. Only numbers here: js/world/estate.js draws it, js/sim/homes.js sells it.
import { land, RING } from '../world/townplan.js';
export const FRONT = 6.7, DEEP = 26, HALF = 3.6, ISLE = 9.6; // from the middle of a lane to the front of a lot, how deep a lot is, half a lane, the turning circle at the end of a lane
// a lane bends gently past its points without touching them, except the two at its ends
const on = (k, v) => k === 'E' ? land(RING.x, v) : k === 'W' ? land(-RING.x, v) : k === 'S' ? land(v, RING.z) : land(v, -240);
const C = { E: [-1, 0], W: [1, 0], S: [0, -1], N: [0, 1] }, gate = ([k, v, far = 24]) => { const p = on(k, v), d = C[k]; return [0, .5, 1].map(t => [p[0] + d[0] * far * t, p[1] + d[1] * far * t]); };
function bendy(P) { // a smooth curve, then a point every two metres or so along it
  const Q = [P[0], P[0], ...P, P[P.length - 1], P[P.length - 1]], L = []; for (let i = 0; i < Q.length - 3; i++) for (let k = 0; k < 24; k++) { const t = k / 24, b = [(1 - t) ** 3 / 6, (3 * t ** 3 - 6 * t * t + 4) / 6, (-3 * t ** 3 + 3 * t * t + 3 * t + 1) / 6, t ** 3 / 6]; L.push([0, 1].map(a => b.reduce((s, w, j) => s + w * Q[i + j][a], 0))); } L.push(P[P.length - 1]);
  const S = [0]; for (let i = 1; i < L.length; i++) S.push(S[i - 1] + Math.hypot(L[i][0] - L[i - 1][0], L[i][1] - L[i - 1][1])); const len = S[S.length - 1], n = Math.ceil(len / 2), A = []; for (let i = 0, j = 0; i <= n; i++) { const s = len * i / n; while (j < S.length - 2 && S[j + 1] < s) j++; const t = (s - S[j]) / (S[j + 1] - S[j] || 1); A.push([L[j][0] + (L[j + 1][0] - L[j][0]) * t, L[j][1] + (L[j + 1][1] - L[j][1]) * t]); } return { A, len };
}
// a, b: how far the edge of the road it joins is from that road's middle, at either end; b 0 is a turning circle. ga, gb: which road, and where along it
const lane = (n, A, P, B) => { const q = B ? [...gate(A), ...P, ...gate(B).reverse()] : P, e = { N: 7.2 }; return { n, a: B ? e[A[0]] || 5.2 : 4.2, b: B ? e[B[0]] || 5.2 : 0, ga: A, gb: B, ...bendy(q) }; };
export const LANES = [
  lane('Fairway Lane', 0, [[0, -136], [14, -136], [36, -137], [74, -146], [114, -159], [154, -156], [188, -144], [214, -141], [228, -143]]),
  lane('Heron Lane', 0, [[0, -136], [-14, -136], [-36, -135], [-74, -125], [-114, -116], [-154, -124], [-192, -141], [-228, -149], [-264, -146]]),
  lane('Kingfisher Way', ['N', 244, 20], [[248, -207], [266, -190], [300, -184], [338, -186], [376, -185], [406, -170], [418, -144], [414, -118]], ['E', -100]),
  lane('Larch Drive', ['E', -44], [[428, -38], [406, -20], [398, 10], [408, 44], [420, 78], [412, 112], [414, 142]], ['E', 160]),
  lane('Orchard Bend', ['E', 200], [[424, 206], [402, 226], [380, 256], [348, 278], [310, 280], [280, 290]], ['S', 270]),
  lane('Long Meadow', ['S', 222], [[204, 290], [172, 274], [132, 272], [92, 254], [48, 241], [4, 249], [-34, 272]], ['S', -50]),
  lane('Curlew Lane', ['S', -94], [[-106, 286], [-136, 272], [-176, 280], [-220, 280], [-262, 264], [-306, 261], [-342, 280]], ['S', -360]),
  lane('Partridge Way', ['W', 222], [[-422, 212], [-400, 190], [-398, 154], [-411, 120], [-411, 84], [-397, 48], [-404, 14]], ['W', -4]),
  lane('Mill Lane', ['W', -58], [[-426, -66], [-404, -88], [-403, -122], [-392, -158], [-360, -180], [-322, -180], [-286, -188]], ['N', -258]),
];
export const along = (l, s) => { const n = l.A.length - 1, u = Math.min(n - 1e-6, Math.max(0, s / l.len * n)), i = u | 0, a = l.A[i], b = l.A[i + 1], t = u - i, d = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, (b[0] - a[0]) / d, (b[1] - a[1]) / d]; };
// rows of lots, by lane: [which side of the lane (1 is on the right, going in), from, to, how many]
export const ROWS = [
  [0, [[1, 16, 205, 7]]], [0, [[-1, 16, 205, 7]]], [1, [[-1, 30, 219, 7]]], [1, [[1, 16, 244, 6]]],
  [2, [[1, 52, 252, 5], [-1, 64, 238, 5]]], [3, [[1, 42, 236, 6], [-1, 63, 226, 5]]], [4, [[1, 40, 222, 6], [-1, 52, 192, 4]]], [5, [[1, 44, 306, 8], [-1, 54, 292, 7]]],
  [6, [[1, 44, 288, 8], [-1, 56, 268, 7]]], [7, [[1, 44, 250, 6], [-1, 60, 234, 5]]], [8, [[1, 44, 282, 6], [-1, 54, 262, 5]]],
];
const side = (L, g, s, o) => { const [x, z, a, b] = along(L, s); return [x - b * g * o, z + a * g * o]; };
function share(L, g, a, b, k) { // k lots between a and b, each as wide as the next where the house stands rather than at the kerb, so bends are fair
  const S = [0], n = Math.round(b - a); for (let i = 1, p = side(L, g, a, FRONT + 13); i <= n; i++) { const q = side(L, g, a + (b - a) * i / n, FRONT + 13); S.push(S[i - 1] + Math.hypot(q[0] - p[0], q[1] - p[1])); p = q; } const o = [a]; for (let j = 1, i = 0; j < k; j++) { const t = S[n] * j / k; while (S[i + 1] < t) i++; o.push(a + (b - a) * (i + (t - S[i]) / (S[i + 1] - S[i])) / n); } return [...o, b];
}
export const LOTS = []; ROWS.forEach(([li, R], ph) => { const L = LANES[li]; let i = 0; for (const [g, a, b, k] of R) { const E = share(L, g, a, b, k); for (let j = 0; j < k; j++, i++) { // q: the corners, front left and right, then back right and left; n: the way out to the back; fw, bw: how wide in front and at the back
  const s0 = E[j], s1 = E[j + 1], q0 = side(L, g, s0, FRONT), q1 = side(L, g, s1, FRONT), b0 = side(L, g, s0, FRONT + DEEP), b1 = side(L, g, s1, FRONT + DEEP), dx = q1[0] - q0[0] + b1[0] - b0[0], dz = q1[1] - q0[1] + b1[1] - b0[1], e = Math.hypot(dx, dz), nx = -dz / e * g, nz = dx / e * g, [x, z] = side(L, g, (s0 + s1) / 2, FRONT);
  LOTS.push({ id: LOTS.length, ph, i, j, k, g, s0, s1, x, z, ry: Math.atan2(-nx, -nz), nx, nz, q: [q0, q1, b1, b0], lane: li, w: Math.hypot(b1[0] + q1[0] - b0[0] - q0[0], b1[1] + q1[1] - b0[1] - q0[1]) / 2 });
} } });
export const spot = (li, g, s, o) => side(LANES[li], g, s, o); // s along lane li, o to its right (g 1) or left (g -1)
for (const l of LANES) { let a = 1e9, b = 1e9, c = -1e9, d = -1e9; for (const [x, z] of l.A) { a = Math.min(a, x); b = Math.min(b, z); c = Math.max(c, x); d = Math.max(d, z); } l.box = [a, b, c, d]; l.ph = ROWS.findIndex(r => LANES[r[0]] === l); }
// how far along lane l the nearest point to x, z is, and how far off to the right
export function near(l, x, z) { let m = 1e9, k = 0; l.A.forEach(([a, b], i) => { const d = (a - x) ** 2 + (b - z) ** 2; if (d < m) { m = d; k = i; } }); const s = k / (l.A.length - 1) * l.len, [a, b, tx, tz] = along(l, s), u = (x - a) * tx + (z - b) * tz; return [s + u, (z - b) * tx - (x - a) * tz, Math.sqrt(m)]; }
const close = (l, x, z, m) => x > l.box[0] - m && x < l.box[2] + m && z > l.box[1] - m && z < l.box[3] + m;
// which level of the homes upgrade takes this spot, or 0 if none ever does
export function claims(x, z, m = 1) { let v = 0; LANES.forEach((l, li) => { if (!close(l, x, z, FRONT + DEEP + m)) return; const [s, o, d] = near(l, x, z); let q = 0; if (d < HALF + 3 + m || !l.b && Math.hypot(x - l.A[l.A.length - 1][0], z - l.A[l.A.length - 1][1]) < ISLE + 3 + m) q = l.ph + 1; else if (Math.abs(o) < FRONT + DEEP + m && d < FRONT + DEEP + m + 2) ROWS.forEach(([a, R], ph) => { if (!q && a === li) for (const [g, s0, s1] of R) if (g * o > 0 && s > s0 - m && s < s1 + m) q = ph + 1; }); if (q && (!v || q < v)) v = q; }); return v; }
// 1 on ground that has to be level for the lanes and the lots, falling to 0 around it
export function level(x, z) { let m = 99; for (const l of LANES) if (close(l, x, z, 46)) for (let i = 0; i < l.A.length; i += 2) { const d = Math.hypot(l.A[i][0] - x, l.A[i][1] - z); if (d < m) m = d; } return 1 - Math.min(1, Math.max(0, (m - 34.5) / 9)); }
export const reach = (n, b = [1e9, 1e9, -1e9, -1e9]) => LANES.reduce((b, l) => l.ph < n ? [Math.min(b[0], l.box[0] - 12), Math.min(b[1], l.box[1] - 30), Math.max(b[2], l.box[2] + 12), Math.max(b[3], l.box[3] + 12)] : b, b); // the ground the first n levels cover, west, north, east, south
