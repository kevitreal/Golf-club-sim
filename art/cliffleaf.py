# The leaf cards of the cliff club's trees: cypress sprays, pine tufts and scrub, painted stroke by stroke.  python art/cliffleaf.py
import numpy as np, os, math
from PIL import Image, ImageDraw, ImageFilter
K = 3; n = 512 * K; r = np.random.default_rng(4); A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../assets/')
def mix(a, b, t): return tuple(int(round(x + (y - x) * t)) for x, y in zip(a, b))
def quad(kind, seed):
    global r; r = np.random.default_rng(seed); im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); P = {'cyp': ((26, 44, 22), (104, 134, 62)), 'cyp2': ((30, 48, 22), (118, 142, 66)), 'pine': ((26, 46, 26), (102, 136, 72)), 'scrub': ((42, 54, 26), (136, 146, 82))}[kind]; T = []
    m = {'cyp': 46, 'cyp2': 40, 'pine': 34, 'scrub': 52}[kind]; lob = r.uniform(0, 6.28, 3)
    for i in range(m): # tufts, those at the back first
        f = math.sqrt((i + .5) / m); a = i * 2.39996 + r.uniform(-.3, .3); edge = .395 + .035 * math.sin(3 * a + lob[0]) + .03 * math.sin(5 * a + lob[1]); R = edge * f; T.append((n * (.5 + R * math.cos(a)), n * (.5 + R * .98 * math.sin(a)), a, f, r.random()))
    T.sort(key=lambda t: t[4] - t[3] * .9 * -1, reverse=True)
    for x, y, a, f, dep in T:
        out = a; up = .5 - .5 * (y / n - .5) * 2; base = .22 + .45 * (1 - dep) + .25 * up; L = n * {'cyp': .125, 'cyp2': .135, 'pine': .15, 'scrub': .10}[kind]; c = {'cyp': 110, 'cyp2': 96, 'pine': 90, 'scrub': 46}[kind]
        d.ellipse([x - L * .62, y - L * .62, x + L * .62, y + L * .62], fill=mix(P[0], P[1], base * .30) + (255,))
        for j in range(c):
            q = j / c; b = out + r.normal(0, 1.5 if kind != 'pine' else 1.9); s = L * r.uniform(.1, .6); l = L * r.uniform(.35, .62) * (1.1 if kind == 'pine' else .8); x0, y0 = x + math.cos(b) * s, y + math.sin(b) * s; b2 = b + r.normal(0, .35); x1, y1 = x0 + math.cos(b2) * l, y0 + math.sin(b2) * l; t = np.clip(base * .55 + .5 * q + r.normal(0, .08) - .10 * math.sin(b2), 0, 1); w = K * {'cyp': 4.2, 'cyp2': 4.6, 'pine': 2.3, 'scrub': 0}[kind]
            if kind == 'scrub': u = K * r.uniform(6, 10); e = [(x1 + math.cos(b2 + g) * u * h, y1 + math.sin(b2 + g) * u * h) for g, h in ((0, 1.3), (1.2, .55), (3.14, 1.1), (-1.2, .55))]; d.polygon(e, fill=mix(P[0], P[1], t) + (255,)); continue
            d.line([x0, y0, x1, y1], fill=mix(P[0], P[1], t) + (255,), width=int(w))
            if kind != 'pine': # scaly side twigs
                for g in (-.7, .7): k = r.uniform(.35, .8); xm, ym = x0 + (x1 - x0) * k, y0 + (y1 - y0) * k; d.line([xm, ym, xm + math.cos(b2 + g) * l * .34, ym + math.sin(b2 + g) * l * .34], fill=mix(P[0], P[1], min(1, t + .06)) + (255,), width=int(w * .8))
    return im.resize((512, 512), Image.LANCZOS)
W = Image.new('RGBA', (1024, 1024)); [W.paste(quad(k, s), p) for k, s, p in (('scrub', 3, (0, 0)), ('pine', 8, (512, 0)), ('cyp', 5, (0, 512)), ('cyp2', 6, (512, 512)))]
a = np.array(W).astype(float); al = a[..., 3:] / 255; lin = (a[..., :3] / 255) ** 2.2; av = (lin * al).sum((0, 1)) / al.sum(); print('mean', av.round(3), 'cover', al.mean().round(2)); lum = av @ (.3, .6, .1); lin *= .075 / lum; rgb = np.clip(lin, 0, 1) ** (1 / 2.2) * 255; m = ((av * .075 / lum) ** (1 / 2.2)) * 255; rgb = np.where(al > .02, rgb, m)
Image.fromarray(np.concatenate([rgb, a[..., 3:]], -1).round().clip(0, 255).astype('u1'), 'RGBA').save(A + 'cliffleaf.webp', 'WEBP', quality=86, method=6, exact=True, alpha_quality=80); print(os.path.getsize(A + 'cliffleaf.webp') // 1000, 'KB')
