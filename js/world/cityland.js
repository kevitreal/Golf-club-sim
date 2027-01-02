// The city club's eighteen. Where every hole, bunker, pond and path lies is worked out in art/city18.py and read here:
// pictures of distances for the ground to paint from, and the same distances as plain numbers for whatever has to keep clear of the course.
import * as THREE from '../three.js';
import { loadTex, base, track } from './models.js';
import { LAND, b64 } from './ground.js'; import { BLOCK, BLOCK2, SPAN } from './town.js'; import { fair } from './fete.js';
export const BOX = [-212, -108, 568, 320]; // the drawing's corner and size
export const CU = { uA: { value: null }, uB: { value: null }, uC: { value: null }, uTall: { value: null }, uHid: { value: null }, uBack: { value: Array.from({ length: 18 }, () => new THREE.Vector4()) } };
let FREE = null, TOUR = null, NX = 0, NZ = 0;
export async function loadLinks() {
  const [A, B, C, D, J] = await Promise.all([loadTex('city_a.webp', { nomip: 1 }), loadTex('city_b.webp', { nomip: 1 }), loadTex('city_c.webp', { nomip: 1 }), loadTex('city_d.webp', { nomip: 1 }), track(fetch(base + 'cityland.json').then(r => { if (!r.ok) throw Error('cityland'); return r.json(); }))]);
  const over = (P, d) => { const o = []; for (let i = 1; i < P.length; i++) { const [a, b] = P[i - 1], dx = P[i][0] - a, dz = P[i][1] - b, l = Math.hypot(dx, dz) || 1, x = a + dz / l * d, z = b - dx / l * d; for (let j = 1; j < J.brook.length; j++) { const [p, q] = J.brook[j - 1], ex = J.brook[j][0] - p, ez = J.brook[j][1] - q, k = dx * ez - dz * ex, t = ((p - x) * ez - (q - z) * ex) / k, v = ((p - x) * dz - (q - z) * dx) / k; if (t >= 0 && t < 1 && v >= 0 && v < 1) o.push([x + dx * t, z + dz * t, Math.atan2(dx, dz)]); } } return o; }; J.cross = [0, 1, 2, 3].flatMap(i => [...over(J.holes[i].path, 0).map(q => [...q, 1]), ...over(J.holes[i].pts, 5).map(q => [...q, 0])]); // the cart path, and the way a group walks beside the line of play
  Object.assign(LAND, { links: J.holes, cityTour: J.tour, cityLakes: J.lakes, citysand: J.sand, cross: J.cross, clumps: J.fesc, huts: J.huts }); [NX, NZ] = J.n; FREE = b64(J.open); TOUR = b64(J.openT);
  const h = new THREE.DataTexture(b64(J.hid), NX, NZ, THREE.RedFormat); h.magFilter = h.minFilter = THREE.NearestFilter; h.unpackAlignment = 1; h.needsUpdate = true;
  CU.uA.value = A; CU.uB.value = B; CU.uC.value = C; CU.uTall.value = D; CU.uHid.value = h; J.tour.bt.forEach(([x, z], i) => { const a = J.holes[i].tee[2]; CU.uBack.value[i].set(x, z, Math.cos(a), Math.sin(a)); });
}
// metres from a spot to the nearest fairway, green, sand, path, water or tee, below nought on any of them; tour: and to everything a championship brings
export const cityOpen = (x, z, tour = 0) => { const T = tour ? TOUR : FREE; if (!T) return 4; const u = (x - BOX[0]) / 2 - .5, v = (z - BOX[1]) / 2 - .5, i = Math.floor(u), j = Math.floor(v); if (i < 0 || j < 0 || i >= NX - 1 || j >= NZ - 1) return -4; const a = u - i, b = v - j, k = j * NX + i; return ((T[k] * (1 - a) + T[k + 1] * a) * (1 - b) + (T[k + NX] * (1 - a) + T[k + NX + 1] * a) * b - 128) / 10; };
// the planted bridge over the avenue: how high you stand on it
export const spanY = (x, z) => { const t = Math.min(1, (SPAN[2] - Math.abs(x - SPAN[0])) / 23); return t <= 0 || Math.abs(z - SPAN[1]) > 4.6 ? 0 : 4.95 * t * t * (3 - 2 * t); };
// ground that buildings, walks and lawns need, and from which upgrade on
const KEEP = [[-52, -14, 52, 178], [-64, -36, 66, 26], [-68, -64, 34, -34], [-152, -88, -56, -36], [-197, -88, -152, -34, 'park', 3], [-56, -88, -13, -34, 'park', 4], [-152, -94, -56, -86, 'park', 2], [-60, -95, 31, -38, 'park', 4], [-133, -104, -116, -86, 'park', 7], [-113, -104, -95, -36], [-80, 2, -52, 34, 'putt', 1], [-80, 34, -52, 62, 'chip', 1], [-110, -12, -52, 6], [-79, 77, -50, 144, 'mini', 1], [-79, 56, -52, 77, 'junior', 1], [-68, -12, -40, 18], [-100, -30, -60, -8, 'trucks', 1], [-188, -24, -142, 8, 'screen', 1], [52, -4, 102, 26, 'hall', 1], [48, -94, 96, -58, 'stay', 1], [4, -106, 38, -60], [30, -62, 66, -30], [64, -54, 94, -16, 'spa', 1], [56, -18, 102, -4], [102, 8, 120, 28, 'hall', 1]];
const off = (x, z, [a, b, c, d]) => Math.max(a - x, x - c, b - z, z - d), bridge = (x, z) => Math.max(Math.abs(x - SPAN[0]) - SPAN[2] - 1.5, Math.abs(z - SPAN[1]) - 6.5);
// may a tree stand here? 0 no, 1 yes, or [upgrade, level] when it has to make way later. Championship stands and tees need their places too, so nothing grows there
export function free(x, z, r) { if (cityOpen(x, z, 1) < r * .8 || bridge(x, z) < r * .5) return 0; if (x > 216) return fair(x, z, r * .6) ? 0 : 1; let cut = 0; for (const [x0, z0, x1, z1, id, lv] of KEEP) if (x > x0 - r && x < x1 + r && z > z0 - r && z < z1 + r) { if (!id) return 0; cut ||= [id, lv]; } return cut || 1; }
// metres of open ground for planting, and for the lights and seats beside the holes
export const openCity = (x, z) => fair(x, z, .7) ? -1 : Math.min(-off(x, z, x > 216 ? BLOCK2 : BLOCK) - 3.5, off(x, z, [-49, -14, 49, 175]), cityOpen(x, z, 1), bridge(x, z));
export const roomy = (x, z) => { let m = openCity(x, z); for (const k of KEEP) if (m > 0) m = Math.min(m, off(x, z, k)); return m; };
