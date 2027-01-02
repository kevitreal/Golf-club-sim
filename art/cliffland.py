# The land of the cliff club, worked out once: where the sea is, how high the ground stands, both courses, and the rock itself.
# x runs west to east, z from the hills (north) down to the sea (south). Writes assets/cliff_*.webp and assets/cliffland.json.  python art/cliffland.py [quick]
import numpy as np, json, sys, os, base64, gzip
from math import *
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter as gf, map_coordinates
TMP = os.environ.get('CLIFF_TMP', '/tmp/cliff/'); os.makedirs(TMP, exist_ok=True); A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../assets/')
SEA = -26.; X0, X1, Z0, Z1 = -880, 880, -440, 180; Q = 2; W, H = (X1 - X0) * Q, (Z1 - Z0) * Q
xs = (np.arange(W) + .5) / Q + X0; zs = (np.arange(H) + .5) / Q + Z0; XX, ZZ = np.meshgrid(xs, zs)
def spline(P, n=14):
    P = [np.array(p, float) for p in P]
    if len(P) == 2: return [P[0] + (P[1] - P[0]) * t for t in np.linspace(0, 1, n + 1)]
    R = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]; o = []
    for i in range(1, len(R) - 2):
        a, b, c, d = R[i - 1:i + 3]
        for k in range(n): t = k / n; o.append(.5 * ((2 * b) + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (-a + 3 * b - 3 * c + d) * t ** 3))
    return o + [P[-1]]
def even(P, step):
    q = np.array(spline(P)); s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; n = max(2, round(s[-1] / step)); t = np.linspace(0, s[-1], n + 1); return np.c_[np.interp(t, s, q[:, 0]), np.interp(t, s, q[:, 1])], s[-1]
def noise(f, seed, oct=4, g=.5, X=None, Z=None): # smooth noise over the map, f waves to the metre, about -1 to 1
    X = XX if X is None else X; Z = ZZ if Z is None else Z; o = np.zeros_like(X); a = 1; t = 0
    for k in range(oct): n = np.random.default_rng(seed * 31 + k).random((64, 192)); o += a * (map_coordinates(n, [(Z + 1513) * f % 64, (X + 2031) * f % 192], order=3, mode='grid-wrap') - .5); t += a; a *= g; f *= 2
    return o / t * 2
S = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def n1(x, seed, f): r = np.random.default_rng(seed).random(4096) * 2 - 1; u = x * f; i = np.floor(u).astype(int); t = u - i; t = t * t * (3 - 2 * t); return r[i % 4096] * (1 - t) + r[(i + 1) % 4096] * t
# ---------- the shore: a drawn line, bitten into by the sea
SHORE = [(-900,52),(-850,64),(-800,58),(-760,70),(-722,88),(-694,112),(-664,128),(-636,126),(-616,108),(-606,82),(-598,62),(-588,64),(-580,84),(-566,104),(-546,104),(-530,84),(-520,54),(-506,22),(-482,2),(-452,-2),(-424,12),(-404,38),(-392,70),(-384,100),(-368,122),(-346,126),(-328,112),(-318,86),(-312,60),(-298,42),(-282,40),(-262,54),(-232,66),(-198,66),(-164,56),(-132,42),(-106,38),(-86,50),(-74,74),(-56,94),(-28,103),(0,105),(30,102),(54,92),(70,72),(80,48),(98,36),(122,42),(150,58),(186,70),(222,72),(256,62),(284,48),(306,52),(322,76),(336,104),(356,120),(380,118),(396,98),(404,66),(414,34),(436,8),(470,-8),(510,-10),(548,2),(576,26),(590,56),(600,86),(618,110),(646,120),(674,108),(702,86),(750,70),(800,60),(850,66),(900,50)]
BEACH = [(-508, -412), (-122, -92), (410, 574), (84, 112)] # where there is sand under the cliff
def beachy(x): o = np.zeros_like(x); [np.maximum(o, S(a - 6, a + 12, x) * (1 - S(b - 12, b + 6, x)), out=o) for a, b in BEACH]; return o
def shoreline():
    q, L = even([(-1060, 40), (-980, 44)] + SHORE + [(980, 44), (1060, 40)], 1.25); s = np.arange(len(q)) * 1.25; t = np.gradient(q, axis=0); t /= np.hypot(*t.T)[:, None]; n = np.c_[t[:, 1], -t[:, 0]]
    w = 4.6 * n1(s, 1, 1 / 36) + 3.4 * n1(s, 2, 1 / 16) + 1.5 * n1(s, 3, 1 / 7) + 15 * np.clip(n1(s, 4, 1 / 40) - .35, 0, 1); return q + n * (w * (1 - .72 * beachy(q[:, 0])))[:, None]
RIM = shoreline()
def fill(P): im = Image.new('L', (W, H)); ImageDraw.Draw(im).polygon([((x - X0) * Q, (z - Z0) * Q) for x, z in P], fill=1); return np.array(im, bool)
land = fill([(-1070, -990)] + [tuple(p) for p in RIM] + [(1070, -990)]); sd = (edt(land) - edt(~land)) / Q; sd = gf(sd, 1.2) # + on land, - out at sea, from the top edge of the cliff
samp = lambda M, p: map_coordinates(M, [(np.asarray(p)[:, 1] - Z0) * Q - .5, (np.asarray(p)[:, 0] - X0) * Q - .5], order=1, mode='nearest')
# rocks that stand in the sea: x, z, radius, how high above the water
STACKS = [(-742,112,5.5,13),(-733,121,3,5),(-600,128,4.2,15),(-588,133,2.6,6),(-583,119,1.8,3),(-470,58,5,12),(-462,66,2.6,4),(-440,82,3.2,7),(-322,142,6,20),(-312,149,3,8),(-307,136,2,3),(-240,98,4,9),(-232,104,2.2,4),(-150,90,3,6),(-92,86,2.4,4),(88,96,3,7),(160,96,2.6,4),(226,108,5,16),(236,114,2.6,6),(300,90,2.4,5),(414,106,4.4,13),(423,114,2,4),(500,74,4.6,11),(508,80,2,3),(582,130,5.4,19),(593,138,2.8,7),(662,144,4,10),(704,128,2.6,5),(-10,131,3.6,8),(1,137,2,3),(-196,104,1.7,2),(262,98,1.8,2.5),(-672,150,2.2,3),(-404,112,2,3.5)]
ARCH = [(352, 116), (344, 131), (337, 147), 5.2, 17] # a fin of rock running out from the cape, with a hole through it
def radial(x, z, r, i): a = np.arctan2(ZZ - z, XX - x); return r * (1 + .2 * np.sin(a * 3 + i) + .13 * np.sin(a * 5 + i * 2)) - np.hypot(XX - x, ZZ - z)
# ---------- the two courses
HOLES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cliffholes.json'))); names = list(HOLES); YD = 2.85
def along(P, s): # distance from a line, how far along, and which side
    bd = np.full(s[0].shape, 1e9); bu = np.zeros(s[0].shape); bv = np.zeros(s[0].shape); L = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    for i in range(len(P) - 1): a = P[i]; d = P[i + 1] - a; l = d @ d; x = s[0] - a[0]; z = s[1] - a[1]; t = np.clip((x * d[0] + z * d[1]) / l, 0, 1); ex = x - d[0] * t; ez = z - d[1] * t; q = np.hypot(ex, ez); m = q < bd; bd[m] = q[m]; bu[m] = ((L[i] + sqrt(l) * t) / L[-1])[m]; bv[m] = (ez * d[0] - ex * d[1])[m]
    return bd, bu, np.sign(bv)
def smax(a, b, k): h = np.clip(.5 + .5 * (a - b) / k, 0, 1); return b * (1 - h) + a * h + k * h * (1 - h)
def blob(L, s, k=1.6): # circles and ovals run together
    o = None
    for x, z, a, b, t in L: c, n = cos(t), sin(t); u = (s[0] - x) * c + (s[1] - z) * n; v = (s[1] - z) * c - (s[0] - x) * n; d = (1 - np.hypot(u / a, v / b)) * min(a, b); o = d if o is None else smax(o, d, k)
    return o
fw = np.full_like(XX, -9.); gr = fw.copy(); sa = fw.copy(); te = fw.copy(); hid = np.zeros(XX.shape, np.uint8); hd = np.full_like(XX, 1e9); INFO = {}; TEES = []
def box(x0, x1, z0, z1): return slice(max(0, int((z0 - Z0) * Q)), min(H, int((z1 - Z0) * Q) + 1)), slice(max(0, int((x0 - X0) * Q)), min(W, int((x1 - X0) * Q) + 1))
for k, nm in enumerate(names):
    h = HOLES[nm]; par = h['par']; P, L = even(h['p'], 4); r = np.random.default_rng(100 + k); west = nm[0] == 'W'; g = P[-1]; e = P[-1] - P[-4]; ga = atan2(e[1], e[0]); tee = P[0]; d = P[3] - P[0]; ta = atan2(d[1], d[0])
    b = box(P[:, 0].min() - 34, P[:, 0].max() + 34, P[:, 1].min() - 34, P[:, 1].max() + 34); s = (XX[b], ZZ[b]); D, u, sg = along(P, s)
    u0 = [.40, .16, .12][par - 3]; wid = (8.2 if west else 9.6) if par > 3 else 6; w = wid + 1.8 * np.sin(u * 8 + k * 2) + 1.4 * np.sin(u * 17 + k); w = w - 2.4 * np.exp(-((u - .52) / .09) ** 2) * (par == 5); e0 = np.maximum(0, u0 - u) * L; lat = D * sg - 2.2 * np.sin(u * 6 + k * 1.7) * (par > 3); f = w - np.hypot(lat, e0 * 1.1)
    ga2 = ga + pi / 2 + r.uniform(-.5, .5); ra, rb = r.uniform(6.2, 7.6), r.uniform(4.9, 5.8); G = [(g[0], g[1], ra, rb, ga2), (g[0] + cos(ga2) * 3.4, g[1] + sin(ga2) * 3.4, rb * .95, rb * .85, 0)]; gg = blob(G, s, 2.5); f = smax(f, gg + 3.2, 4); fw[b] = np.maximum(fw[b], f); gr[b] = np.maximum(gr[b], gg)
    B = []; sides = r.permutation([-1, 1])
    def lay(x, z, t, sz): # a bunker with capes and bays
        n = r.integers(2, 5) if west else r.integers(1, 3); c = []
        for q in range(n): a = (q - (n - 1) / 2) * sz * .95; j = r.uniform(-.5, .5) * sz * .7; c.append((x + cos(t) * a - sin(t) * j, z + sin(t) * a + cos(t) * j, sz * r.uniform(.72, 1.05), sz * r.uniform(.6, .85), t + r.uniform(-.6, .6)))
        B.append(c)
    for q, (da, sz) in enumerate([(1.25, 2.7), (2.15, 2.4), (1.75, 2.1)][:2 + int(r.random() < .6)]): s_ = sides[q % 2]; a = ga + pi + s_ * da * (1 if q < 2 else 1.35); R = ra + 4.8; lay(g[0] + cos(a) * R, g[1] + sin(a) * R, a + pi / 2, sz)
    if par > 3:
        spots = [(.60, 2.9), (.66, 2.5)] if par == 4 else [(.40, 2.9), (.47, 2.5), (.76, 2.8)]; spots = [(*q, sides[i % 2] * (wid + 2.2 + (i + 1) % 2), 1 if west else .8) for i, q in enumerate(spots)]
        if not west: spots += [(r.uniform(.3, .85), 1.6, r.choice([-1, 1]) * (wid + r.uniform(1, 5)), 1) for _ in range(3)]
        for uu, sz, off, m in spots: i = int(uu * (len(P) - 1)); c = P[i]; t = P[i + 1] - P[i - 1]; t = t / hypot(*t); lay(c[0] - t[1] * off, c[1] + t[0] * off, atan2(t[1], t[0]), sz * m)
    bk = []
    for c in B: v = np.minimum(blob(c, s, 1.3), -(gg + 1.1)); sa[b] = np.maximum(sa[b], v); q = np.mean([p[:2] for p in c], 0); bk.append([round(q[0], 1), round(q[1], 1), round(max(hypot(p[0] - q[0], p[1] - q[1]) + p[2] for p in c), 1)])
    tb = []
    for o, ln in [(-1.5, 2.6), (7.5, 3.0), (14.5, 2.2)][:2 if par == 3 else 3]: # platforms, the champions' at the back
        c = tee + np.array([cos(ta), sin(ta)]) * o; U = np.abs((s[0] - c[0]) * cos(ta) + (s[1] - c[1]) * sin(ta)) - ln; V = np.abs((s[1] - c[1]) * cos(ta) - (s[0] - c[0]) * sin(ta)) - 2.1; te[b] = np.maximum(te[b], .8 - np.hypot(np.maximum(U, 0), np.maximum(V, 0)) - np.minimum(np.maximum(U, V), 0)); tb.append([round(c[0], 1), round(c[1], 1)]); TEES.append((*c, ta, ln))
    m = D < hd[b]; hd[b] = np.where(m, D, hd[b]); hid[b] = np.where(m, k, hid[b]); INFO[nm] = dict(par=par, yards=round(L * YD), pts=P.round(1).tolist(), green=[round(g[0], 1), round(g[1], 1)], tee=[round(tee[0], 1), round(tee[1], 1), round(ta, 3)], tees=tb, bunkers=bk)
fw = np.minimum(fw, sd - 3.5); te = np.minimum(te, sd - 3); sa = np.minimum(sa, sd - 2.5); gr = np.minimum(gr, sd - 4); sa = np.minimum(sa, -te - 1.2)
# ---------- cart paths: beside each hole on the side with more room, and on to the next tee
def off(P, o): t = np.gradient(P, axis=0); t /= np.hypot(*t.T)[:, None]; return P + np.c_[-t[:, 1], t[:, 0]] * np.asarray(o).reshape(-1, 1)
LINES = []; CART = {}
for c in 'WE':
    pts = []
    for i in range(1, 19):
        P = np.array(INFO[f'{c}{i}']['pts']); best = None
        for s_ in (-1, 1):
            p = off(P, np.r_[7, np.full(len(P) - 2, 14.5), 15] * s_); v = np.sum(np.clip(samp(fw, p) + 1.5, 0, 9)) + np.sum(np.clip(9 - samp(sd, p), 0, 30)) * .8
            if best is None or v < best[0]: best = (v, p)
        p = best[1]; pts += [p[0]] + [p[j] for j in range(3, len(p) - 3, 4)] + [p[-1]] if len(p) > 8 else [p[0], p[len(p) // 2], p[-1]]
    start, end = {'W': ((-70, -52), (-82, -4)), 'E': ((72, 4), (76, -50))}[c]; q, L = even([start] + pts + [end], 3)
    for it in range(70): # push it off the grass and back from the edge
        f = np.maximum(samp(fw, q) + 1.6, samp(sa, q) + 2.4); f = np.maximum(f, samp(te, q) + 2); e = 6.5 - samp(sd, q); M = np.maximum; gx = np.zeros_like(q)
        for T, o in ((fw, 1.6), (sa, 2.4), (te, 2)): v = np.clip(samp(T, q) + o, 0, 2)[:, None]; gx += v * np.c_[samp(T, q + [1, 0]) - samp(T, q - [1, 0]), samp(T, q + [0, 1]) - samp(T, q - [0, 1])] / 2
        sx = np.c_[samp(sd, q + [1, 0]) - samp(sd, q - [1, 0]), samp(sd, q + [0, 1]) - samp(sd, q - [0, 1])] / 2; q[1:-1] = (q - gx * .5 + sx * np.clip(e, 0, 3)[:, None] * .5)[1:-1]; q[1:-1] += (q[2:] + q[:-2] - 2 * q[1:-1]) * .3
    LINES.append((q, 1.15, 'cart')); n = len(q)
    at = [0] + [int(np.argmin(np.hypot(*(q - INFO[f'{c}{i}']['tee'][:2]).T))) for i in range(1, 19)]; at = np.maximum.accumulate(at)
    for i in range(1, 19): INFO[f'{c}{i}']['path'] = q[at[i]:(at[i + 1] if i < 18 else n - 1) + 1].round(1).tolist()
    CART[c] = q.round(1).tolist()
ROADS = [[(0,-262),(-12,-225),(10,-185),(-6,-140),(0,-100),(0,-62)], [(-22,-52),(-70,-36),(-120,-34),(-170,-44),(-226,-40),(-276,-50),(-300,-66)], [(22,-52),(64,-24),(112,-18),(160,-22),(214,-14),(262,-20),(318,-28),(352,-20)], [(-1060,-262),(-880,-268),(-740,-276),(-600,-268),(-400,-272),(-200,-264),(0,-268),(200,-262),(400,-272),(600,-262),(740,-274),(880,-266),(1060,-264)]]
ROADS = [even(R, 3)[0] for R in ROADS]; RW = [2.7, 1.9, 1.9, 4.2]
# ---------- houses and lots: lanes, and rows of lots along them. None of them stands between a coastal hole and the sea
LANES = [ # name, the line, then rows: side (1 on the right going in), from, to, how many, deep
 ('Fairway Court', [(-5,-138),(-50,-130),(-100,-125),(-150,-123),(-184,-123)], [(1, 46, 132, 4, 24), (-1, 66, 146, 4, 23)]),
 ('Meadow Court', [(-4,-134),(40,-138),(92,-126),(140,-112),(186,-108)], [(1, 98, 178, 4, 22), (-1, 116, 176, 3, 19)]),
 ('Cypress Lane', [(-780,-273),(-786,-232),(-776,-180),(-786,-120),(-778,-60),(-784,-14),(-812,6),(-862,10)], [(-1, 24, 232, 8, 26), (1, 22, 236, 8, 26)]),
 ('West Point', None, [(-1, 268, 352, 3, 36)]),
 ('Seabright Lane', [(790,-270),(796,-230),(786,-180),(794,-120),(786,-60),(792,-20),(820,-4),(868,-4)], [(1, 24, 128, 4, 26), (1, 166, 236, 3, 26), (-1, 22, 236, 8, 26)]),
 ('East Point', None, [(1, 268, 352, 3, 36)]),
 ('The Crescent', [(789,-146),(764,-132),(734,-125),(704,-138),(674,-160),(644,-180),(618,-190)], [(-1, 92, 164, 3, 23), (1, 100, 148, 2, 18)]),
 ('Highland Road West', [(-150,-262),(-176,-292),(-250,-318),(-350,-312),(-460,-328),(-560,-318)], [(-1, 60, 410, 11, 27), (1, 76, 412, 10, 30)]),
 ('Highland Road East', [(150,-260),(176,-290),(250,-316),(350,-310),(460,-326),(560,-316)], [(1, 60, 410, 11, 27), (-1, 76, 412, 10, 30)])]
LW = 2.9; FRONT = 5.6; LOTS = []; LANE = {}
def onl(q, s): i = min(len(q) - 2, max(0, int(s))); t = s - i; p = q[i] * (1 - t) + q[i + 1] * t; d = q[min(len(q) - 1, i + 2)] - q[max(0, i - 1)]; return p, d / hypot(*d)
for ph, (nm, P, rows) in enumerate(LANES):
    if P: q, L = even(P, 1); LANE[nm] = q; cur = q
    else: q = cur
    for g, a, b, k, deep in rows:
        sd_ = lambda s, o: (lambda p, d: p + np.array([-d[1], d[0]]) * g * o)(*onl(q, s)); s = np.linspace(a, min(b, len(q) - 1), 400); M = np.array([sd_(v, FRONT + 13) for v in s]); c = np.r_[0, np.cumsum(np.hypot(*np.diff(M, axis=0).T))]; E = np.interp(np.linspace(0, c[-1], k + 1), c, s)
        for j in range(k):
            s0, s1 = E[j], E[j + 1]; q0, q1, b1, b0 = sd_(s0, FRONT), sd_(s1, FRONT), sd_(s1, FRONT + deep), sd_(s0, FRONT + deep); m = sd_((s0 + s1) / 2, FRONT); v = (b0 + b1 - q0 - q1); v = v / hypot(*v)
            LOTS.append(dict(ph=ph, j=j, x=m[0], z=m[1], nx=v[0], nz=v[1], ry=atan2(-v[0], -v[1]), q=[q0, q1, b1, b0], w=(hypot(*(q1 - q0)) + hypot(*(b1 - b0))) / 2, deep=deep))
def strokes(L): # how far inside the nearest of these lines each spot is
    o = np.full_like(XX, -9.)
    for q, w in L:
        b0 = box(q[:, 0].min() - 12, q[:, 0].max() + 12, q[:, 1].min() - 12, q[:, 1].max() + 12)
        for i in range(0, len(q) - 1, 12): p = q[i:i + 13]; b = box(p[:, 0].min() - 12, p[:, 0].max() + 12, p[:, 1].min() - 12, p[:, 1].max() + 12); o[b] = np.maximum(o[b], w - along(p, (XX[b], ZZ[b]))[0])
    return o
cart = strokes([(q, w) for q, w, _ in LINES]); road = strokes(list(zip(ROADS, RW))); lane = strokes([(q[::3] if len(q) % 3 == 1 else np.r_[q[::3], q[-1:]], LW) for q in LANE.values()])
lotm = np.full_like(XX, -9.)
for l in LOTS: c = np.mean(l['q'], 0); b = box(c[0] - 32, c[0] + 32, c[1] - 32, c[1] + 32); U = np.abs((XX[b] - c[0]) * l['nz'] - (ZZ[b] - c[1]) * l['nx']) - l['w'] / 2; V = np.abs((XX[b] - c[0]) * l['nx'] + (ZZ[b] - c[1]) * l['nz']) - l['deep'] / 2; lotm[b] = np.maximum(lotm[b], -np.maximum(U, V))
# ---------- villas, lakes and the other places that want level ground
VILLA = []
for i, x in enumerate(range(-262, -110, 23)): VILLA.append((x, -22 + 3 * sin(x), .06 * sin(x * 2), 'f'))
for i, x in enumerate(range(-250, -120, 26)): VILLA.append((x, 1 + 2.5 * sin(x * 1.3), .1 * sin(x), 'f'))
for x in (-236, -208, -176, -146): VILLA.append((x, -60 + 2 * sin(x), .1 * sin(x), 'f'))
for x in range(132, 322, 25): VILLA.append((x, -1 + 3 * sin(x), .08 * sin(x * 2), 'f'))
for x in (232, 258, 284, 310, 336): VILLA.append((x, -42 + 3 * sin(x), .1 * sin(x), 'f'))
for p in [(-668,14,.5),(-646,34,.2),(-650,66,.5),(-622,50,-.1),(-598,34,-.4),(-622,8,0),(-588,4,-.5),(-578,-18,-.3),(612,-8,-.5),(634,14,-.5),(650,42,-.3),(676,34,.2),(664,8,.1),(638,-26,0),(672,-24,.2)]: VILLA.append((*p, 'c'))
LAKE = [(-438,-166,27,15,-.5),(322,-170,34,13,.05),(-640,-130,20,11,.3)]; lake = np.full_like(XX, -9.)
for L_ in LAKE: lake = np.maximum(lake, blob([L_, (L_[0] + L_[2] * .5, L_[1] + 4, L_[2] * .5, L_[3] * .8, 0)], (XX, ZZ), 6) + .8 * noise(1 / 12, 21, 2))
# ---------- how high the ground stands
hill = lambda X, Z: 30 * S(-40, -300, Z) ** 1.15 + 60 * S(-290, -700, Z) * (1 + .5 * noise(1 / 170, 5, 3, X=X, Z=Z)) + 7.5 * noise(1 / 130, 3, 2, X=X, Z=Z) * S(70, 150, np.abs(X)) + 2.4 * noise(1 / 46, 4, 2, X=X, Z=Z) * S(70, 130, np.abs(X))
h = hill(XX, ZZ); cape = np.zeros_like(XX)
for x, z, r, v in [(-650, 100, 90, 8), (-556, 90, 60, 5), (-360, 95, 70, 7), (350, 90, 75, 7), (646, 90, 80, 5), (-462, 10, 90, -9), (492, 10, 130, -10), (-106, 40, 46, -4), (98, 40, 46, -4)]: cape += v * np.exp(-((XX - x) ** 2 + (ZZ - z) ** 2) / r ** 2)
h += cape; h = h * (1 - .0) ; pad = S(110, 70, np.hypot(XX * .95, (ZZ - 8) * 1.1)); h = h * (1 - pad) + pad * (-2.5 * S(48, 104, ZZ) + 3 * S(-60, -110, ZZ))
def level(mask, r, k=1): # bring the ground together where the mask says, by what is round about
    global h; m = np.clip(mask, 0, 1); a = gf(h, r * Q); h = h * (1 - m * k) + a * m * k
level(S(-6, 2, fw), 7, .8); level(S(-9, 0, road), 9, 1); level(S(-9, 0, lane), 8, 1); level(S(-5, 0, cart), 4, .9)
for L_, in zip(LAKE): x, z, a, b, t = L_; v = h[int((z - Z0) * Q), int((x - X0) * Q)] - 1; m = S(-16, 0, lake) * (np.hypot(XX - x, ZZ - z) < 70); h = h * (1 - m) + v * m
LAKEY = [round(float(h[int((l[1] - Z0) * Q), int((l[0] - X0) * Q)]), 2) for l in LAKE]
for nm in names: # greens tilt a little towards the player and stand a little proud
    g = INFO[nm]['green']; b = box(g[0] - 22, g[0] + 22, g[1] - 22, g[1] + 22); v = np.average(h[b], weights=(gr[b] > -1)); m = S(-7, 1, gr[b]) * (np.hypot(XX[b] - g[0], ZZ[b] - g[1]) < 21); P = INFO[nm]['pts']; t = atan2(P[-1][1] - P[-4][1], P[-1][0] - P[-4][0]); s_ = ((XX[b] - g[0]) * cos(t) + (ZZ[b] - g[1]) * sin(t)); h[b] = h[b] * (1 - m) + (v + .5 + .035 * s_ + .25 * noise(1 / 9, 33, 2)[b]) * m
for x, z, t, ln in TEES: b = box(x - 9, x + 9, z - 9, z + 9); v = h[int((z - Z0) * Q), int((x - X0) * Q)] + .55; m = S(-1.6, .2, te[b]) * (np.hypot(XX[b] - x, ZZ[b] - z) < 6.5); h[b] = h[b] * (1 - m) + v * m
for i, (x, z, t, k) in enumerate(VILLA): b = box(x - 18, x + 18, z - 18, z + 18); j, l = int((z - Z0) * Q), int((x - X0) * Q); v = h[j - 6:j + 7, l - 6:l + 7].mean(); m = S(15, 8.5, np.hypot(XX[b] - x, ZZ[b] - z)) * S(-.5, -4, fw[b]) * S(0, -3, cart[b]); h[b] = h[b] * (1 - m) + v * m
for l in LOTS: # a level garden round each house, a step above the lane
    x, z = l['x'] + l['nx'] * 11, l['z'] + l['nz'] * 11; b = box(x - 30, x + 30, z - 30, z + 30); p = [l['x'] - l['nx'] * 3, l['z'] - l['nz'] * 3]; v = float(h[int((p[1] - Z0) * Q), int((p[0] - X0) * Q)]) + .15; c = np.mean(l['q'], 0); U = np.abs((XX[b] - c[0]) * l['nz'] - (ZZ[b] - c[1]) * l['nx']) - l['w'] / 2; V = np.abs((XX[b] - c[0]) * l['nx'] + (ZZ[b] - c[1]) * l['nz']) - l['deep'] / 2; m = S(3.5, -2.5, np.maximum(U, V)) * S(0, 2.5, -lane[b]) * S(-.5, -4, fw[b]); l['y'] = round(v, 2); h[b] = h[b] * (1 - m) + v * m
PADS = [(-62, -38, 19, .0), (62, -40, 19, 0), (45, -170, 17, None), (-42, -108, 13, None), (46, -113, 27, None), (-50, -195, 24, None), (30, -78, 14, None), (-30, -80, 12, None), (-4, -249, 9, None), (-722, -186, 9, None), (670, -84, 9, None)]
for x, z, r, v in PADS: b = box(x - r - 12, x + r + 12, z - r - 12, z + r + 12); v = float(h[int((z - Z0) * Q), int((x - X0) * Q)]) if v is None else v; m = S(r + 9, r, np.hypot(XX[b] - x, ZZ[b] - z)); h[b] = h[b] * (1 - m) + v * m
lip = np.exp(-((sa + .5) / .8) ** 2); h = h - 1.0 * S(-.6, 2.0, sa) + .35 * lip; h = np.where(lake > -1, np.minimum(h, h - .5 * np.clip(lake + 1, 0, 3)), h)
TOP = gf(h, 2); h = np.where(sd < 4, TOP * S(4, 1, sd) + h * (1 - S(4, 1, sd)), h)
# ---------- the sea floor: sand under the coves, rock elsewhere
be = beachy(XX) * S(-34, -4, sd); W0 = 7.5 + 2.2 * noise(1 / 22, 8, 2) # cliff foot
bn = noise(1 / 30, 9, 2); bw = 7.5 + be * (15 + 4 * bn) * (1 + .25 * (XX > 300)) # out to the waterline
floor = np.where(sd > 0, SEA + 6, SEA + np.where(be > .05, 3.6 * (1 - np.clip(-sd / np.maximum(bw, 1), 0, 1.9)), -3.2))
floor = np.maximum(floor, SEA - 5)
st = np.full_like(XX, -99.)
for i, (x, z, r, hh) in enumerate(STACKS): st = np.maximum(st, radial(x, z, r * 1.18, i))
a = np.array(ARCH[:3], float); st = np.maximum(st, ARCH[3] + .6 - along(np.array(spline(ARCH[:3], 6)), (XX, ZZ))[0])
wet = (-sd > bw) & (st < 0); wd = gf((edt(wet) - edt(~wet)) / Q, 1.0) # + out at sea, from the water's edge, rocks and all
if __name__ == '__main__':
    import pickle
    pickle.dump(dict(LOTS=LOTS, LANE=LANE, INFO=INFO, VILLA=VILLA, LAKE=LAKE, LAKEY=LAKEY, ROADS=[r.round(1).tolist() for r in ROADS], CART=CART, RIM=RIM, STACKS=STACKS, ARCH=ARCH), open(TMP + 'land.pkl', 'wb'))
    np.savez(TMP + 'land.npz', h=h.astype('f4'), sd=sd.astype('f4'), wd=wd.astype('f4'), st=st.astype('f4'), floor=floor.astype('f4'), fw=fw.astype('f4'), gr=gr.astype('f4'), sa=sa.astype('f4'), te=te.astype('f4'), cart=cart.astype('f4'), road=road.astype('f4'), lake=lake.astype('f4'), lane=lane.astype('f4'), lotm=lotm.astype('f4'), be=be.astype('f4'), TOP=TOP.astype('f4'), hid=hid, hd=hd.astype('f4'), bw=bw.astype('f4'))
    print('height', h[sd > 0].min().round(1), h[sd > 0].max().round(1), 'at the rim', h[(sd > 0) & (sd < 1)].min().round(1), h[(sd > 0) & (sd < 1)].max().round(1)); print({c: sum(INFO[f'{c}{i}']['yards'] for i in range(1, 19)) for c in 'WE'})
    bad = [(i, LANES[l['ph']][0], round(float(max(samp(np.maximum(np.maximum(fw, te), np.maximum(cart, road)), l['q']))), 1), round(float(min(samp(sd, l['q']))), 1)) for i, l in enumerate(LOTS)]; print(len(LOTS), 'lots; too near the golf or the edge:', [b for b in bad if b[2] > -2.5 or b[3] < 6]); print('slope', max(abs(l['y'] - float(samp(TOP, [l['q'][2]])[0])) for l in LOTS))
