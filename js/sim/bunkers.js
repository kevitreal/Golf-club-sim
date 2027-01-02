// The shape of a bunker: a curved edge that is never the same twice. Only numbers here, so the land script (art/land.py, through node) and every club draw the same ones.
// x, z: the middle; a, b: half its length and width; t: its turn; s: a seed; k: 0 a plain hollow, 1 a small round pot, 2 capes and bays, 3 one long sweep; c: how far it bends round (+ towards its left)
const rnd = s => { s = (s * 2654435761) >>> 0; return () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296; };
export function shape(x, z, a, b, t, s, k = 0, c = 0) {
  const R = rnd(s + 11); for (let i = 0; i < 4; i++) R(); const p = [R(), R(), R(), R()].map(v => v * 6.283), n = Math.max(26, Math.min(120, Math.round(3.3 * (a + b) / .5))), F = [], C = Math.cos(t), S = Math.sin(t), P = [];
  const amp = k === 1 ? .05 : k === 0 ? .12 : .09; if (k > 1) { const m = k === 2 ? 3 + (R() * 2 | 0) : 5 + (R() * 2 | 0), o = R() * 6.283; for (let i = 0; i < m; i++) { const q = o + (i + .25 + R() * .5) * 6.283 / m; F.push([q, .16 + .22 * R() * (Math.abs(Math.sin(q)) * .6 + .4), .16 + .12 * R()]); } }
  for (let i = 0; i < n; i++) { const q = i / n * 6.28318; let r = 1 + amp * Math.sin(2 * q + p[0]) + amp * .8 * Math.sin(3 * q + p[1]) + amp * .35 * Math.sin(5 * q + p[2]) + .018 * Math.sin(9 * q + p[3]); for (const [f, d, w] of F) { const e = Math.atan2(Math.sin(q - f), Math.cos(q - f)) / w; r *= 1 - d * Math.exp(-e * e); } const u = a * r * Math.cos(q), v = b * r * Math.sin(q) + c * b * (u * u / (a * a) - .35); P.push([x + u * C - v * S, z + u * S + v * C]); }
  return P;
}
// metres from a spot to the edge of a shape: above nought inside
export function inside(P, x, z) { let d = 1e9, o = 0; for (let i = 0, j = P.length - 1; i < P.length; j = i++) { const [a, b] = P[j], [c, e] = P[i], X = c - a, Z = e - b, t = Math.min(1, Math.max(0, ((x - a) * X + (z - b) * Z) / (X * X + Z * Z || 1))), q = (a + X * t - x) ** 2 + (b + Z * t - z) ** 2; if (q < d) d = q; if ((b > z) !== (e > z) && x < (a - c) * (z - e) / (b - e) + c) o = !o; } return Math.sqrt(d) * (o ? 1 : -1); }
