# A tiling picture of broken rock for the cliffs: red is the relief, green the slow changes of colour, blue the cracks.  python art/cliffrocktex.py
import numpy as np, os
from PIL import Image
n = 512; r = np.random.default_rng(7); u = np.arange(n) / n; X, Y = np.meshgrid(u, u)
def fbm(f0, o, seed, ax=1, ay=1): # made of waves, so that it joins up at the edges
    k = np.fft.fftfreq(n, 1 / n); kx, ky = np.meshgrid(k, k); q = np.hypot(kx / ax, ky / ay); A = np.where(q > 0, np.maximum(q, f0) ** -o, 0) * (q >= f0 * .5); g = np.random.default_rng(seed); v = np.fft.ifft2(A * np.exp(2j * np.pi * g.random((n, n)))).real; return (v - v.mean()) / v.std()
def cells(m, seed, sx=1., sy=1., warp=0): # distance to the nearest and the next of some scattered points: blocks of stone
    g = np.random.default_rng(seed); p = g.random((m, 2)); d1 = np.full((n, n), 9.); d2 = d1.copy(); w1, w2 = fbm(4, 1.6, seed + 50) * warp, fbm(4, 1.6, seed + 51) * warp; idx = np.zeros((n, n), int)
    for i, (a, b) in enumerate(p): dx = (X + w1 - a + .5) % 1 - .5; dy = (Y + w2 - b + .5) % 1 - .5; d = np.hypot(dx * sx, dy * sy); c = d < d1; d2 = np.where(c, d1, np.minimum(d2, d)); idx = np.where(c, i, idx); d1 = np.where(c, d, d1)
    return d1, d2 - d1, g.random(m)[idx]
_, e1, v1 = cells(46, 1, 1, 1.9, .016); _, e2, v2 = cells(260, 2, 1, 1.7, .010); _, e3, v3 = cells(900, 3, 1, 1.4, .006)
S = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
h = .30 * v1 + .22 * v2 + .12 * v3 + .30 * S(0, .05, e1) + .17 * S(0, .022, e2) + .09 * S(0, .012, e3) + .05 * fbm(6, 1.3, 9) + .03 * fbm(30, 1.0, 10); h = (h - h.min()) / (h.max() - h.min())
slow = np.clip(.5 + .2 * fbm(2, 1.7, 12) + .12 * (v1 - .5) + .1 * (v2 - .5), 0, 1); crack = 1 - np.minimum(S(0, .020, e1), .35 + .65 * S(0, .010, e2))
Image.fromarray((np.stack([h, slow, crack], -1) * 255).round().astype('u1')).save(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../assets/cliffstone.webp'), 'WEBP', quality=90, method=6)
