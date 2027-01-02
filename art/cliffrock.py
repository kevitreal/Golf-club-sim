# The rock of the cliff club: cliffs, sea stacks, an arch and a few caves, carved out of a block of numbers, turned into triangles, thinned out in Blender and packed
# by the stretch of coast they belong to. Run art/cliffland.py first.  python art/cliffrock.py  writes assets/cliffrock.json
import numpy as np, os, json, base64, gzip, pickle, sys
from math import *
from scipy.ndimage import map_coordinates, gaussian_filter as gf
from skimage.measure import marching_cubes
TMP = os.environ.get('CLIFF_TMP', '/tmp/cliff/'); A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../assets/'); D = pickle.load(open(TMP + 'land.pkl', 'rb')); N = np.load(TMP + 'land.npz'); SEA = -26.; LX0, LZ0, LQ = -880, -440, 2
SP = 1.0; X0, X1, Y0, Y1, Z0, Z1 = -880, 880, -31, 17, -24, 166; nx, ny, nz = int((X1 - X0) / SP) + 1, int((Y1 - Y0) / SP) + 1, int((Z1 - Z0) / SP) + 1
S = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def plane(k): g = N[k]; x = np.arange(nx) * SP + X0; z = np.arange(nz) * SP + Z0; gx, gz = np.meshgrid(x, z, indexing='ij'); return map_coordinates(g, [(gz - LZ0) * LQ - .5, (gx - LX0) * LQ - .5], order=1, mode='nearest')
sd, top, be, fl = plane('sd'), plane('h'), plane('be'), plane('floor'); gx, gz = np.meshgrid(np.arange(nx) * SP + X0, np.arange(nz) * SP + Z0, indexing='ij'); ys = np.arange(ny) * SP + Y0
LAT = [np.random.default_rng(90 + i).random((48, 24, 48)).astype('f4') * 2 - 1 for i in range(6)]
def n3(i, x, y, z, fx, fy, fz): return map_coordinates(LAT[i], [(x * fx + 500) % 48, (y * fy + 500) % 24, (z * fz + 500) % 48], order=1, mode='grid-wrap')
V = np.full((nx, ny, nz), -6., 'f4'); V = np.where((sd[:, None, :] >= 7) & (ys[None, :, None] < top[:, None, :] - 1), 6., V).astype('f4'); band = (sd > -24) & (sd < 7)
ix, iz = np.nonzero(band); X, Z, SDc, T, B, F = gx[ix, iz], gz[ix, iz], sd[ix, iz], top[ix, iz], be[ix, iz], fl[ix, iz]
edge = T # the height of the grass above; out to sea, that of the nearest edge
E_ = top.copy(); from scipy.ndimage import distance_transform_edt as edt
_, (jx, jz) = edt(sd < .5, return_indices=True); rimh = gf(top[jx, jz], 2); RH = rimh[ix, iz]
def rock(x, y, z, t): # how far the face comes forward here: ribs and gullies, beds of harder and softer stone, splits and knobs
    wob = 5 * n3(2, x, y * 0, z, 1 / 40, 1, 1 / 40); rib = 1 - 2 * np.abs(n3(0, x + wob, y, z, 1 / 21, 1 / 90, 1 / 21)); rib2 = 1 - 2 * np.abs(n3(1, x, y, z, 1 / 8.5, 1 / 40, 1 / 8.5)); warp = 2.2 * n3(2, x, y, z, 1 / 26, 1 / 30, 1 / 26); bed = (y + .07 * x + .05 * z + warp) / 4.9; f = bed - np.floor(bed); step = np.where(f < .8, f / .8, (1 - f) / .2) - .5
    gul = S(.42, .86, n3(4, x + wob, y * 0, z, 1 / 11, 1, 1 / 11)) * (1 - .55 * np.clip(t, 0, 1)) # chutes the rain has cut
    return 3.3 * rib + 1.7 * rib2 * (.5 + .5 * np.clip(rib, 0, 1)) - 4.6 * gul + 1.35 * step + .9 * n3(3, x, y, z, 1 / 3.6, 1 / 3.0, 1 / 3.6) + .4 * n3(4, x, y, z, 1 / 1.9, 1 / 1.7, 1 / 1.9)
for j, y in enumerate(ys):
    t = np.clip((y - SEA) / np.maximum(RH - SEA, 4), 0, 1); w = 7.6 * (1 - B * .62) * (1 - t) ** 1.15; fade = S(1.02, .86, t); d = rock(X, np.full_like(X, y), Z, t)
    shelf = 3.6 * S(SEA + 2.2, SEA - .6, y) * (1 - B) * (.5 + n3(5, X, X * 0, Z, 1 / 17, 1, 1 / 17)); notch = -1.6 * np.exp(-((y - SEA - 2.6) / 1.5) ** 2) * (1 - B)
    v = SDc + w + d * (.18 + .82 * fade) - .6 * fade + shelf + notch; cap = np.where(SDc > -1, T, RH) - .06 - y + .25 * d * (SDc < 2); k = 1.3; h = np.clip(.5 + .5 * (cap - v) / k, 0, 1); V[ix, j, iz] = cap * (1 - h) + v * h - k * h * (1 - h)
def carve(x0, x1, z0, z1, fn, add=1):
    a, b, c, e = int((x0 - X0) / SP), int((x1 - X0) / SP) + 1, int((z0 - Z0) / SP), int((z1 - Z0) / SP) + 1; gX, gY, gZ = np.meshgrid(np.arange(a, b) * SP + X0, ys, np.arange(c, e) * SP + Z0, indexing='ij'); v = fn(gX, gY, gZ); o = V[a:b, :, c:e]; V[a:b, :, c:e] = np.maximum(o, v) if add else np.minimum(o, v)
for i, (x, z, r, hh) in enumerate(D['STACKS']):
    def f(a, y, c): t = np.clip((y - SEA) / hh, -.4, 1.3); q = r * (1.18 - .52 * np.clip(t, 0, 1) ** 1.3); lean = .6 * t * sin(i * 2.1); return np.minimum(q - np.hypot(a - x - lean * r * .5, (c - z) * (1 + .25 * sin(i))) + rock(a + 300 * i, y, c, t) * min(.62, r / 7), (SEA + hh + 1.5 * n3(3, a, y, c, 1 / 4, 1 / 4, 1 / 4) + 2.2 * n3(1, a + 40 * i, y * 0, c, 1 / 9, 1, 1 / 9) - .05 * ((a - x) ** 2 + (c - z) ** 2) / max(r / 5, .5) - y) * .9)
    carve(x - r * 2.2 - 3, x + r * 2.2 + 3, max(Z0, z - r * 2.2 - 3), min(Z1, z + r * 2.2 + 3), f)
(ax, az), (bx, bz), (cx, cz), th, hh = D['ARCH']
def fin(a, y, c): l = np.array([cx - ax, cz - az]); L = hypot(*l); u = l / L; s = (a - ax) * u[0] + (c - az) * u[1]; o = np.abs((c - az) * u[0] - (a - ax) * u[1]); q = th * (1 - .28 * np.clip((y - SEA) / hh, 0, 1)) - np.hypot(o, np.maximum(np.maximum(-s, s - L), 0)) + rock(a, y, c, 0) * .55; roof = SEA + hh - 3.2 * S(.2, 1, s / L) + 1.3 * n3(3, a, y * 0, c, 1 / 5, 1, 1 / 5) + 2.6 * n3(0, a, y * 0, c, 1 / 13, 1, 1 / 13) - .16 * o ** 2 - y; hole = np.hypot((s - L * .52) / 6.0, np.maximum(y - SEA - 3.2, 0) / 6.4) * 5 - 4.6; return np.minimum(np.minimum(q, roof), hole + .35 * rock(a, y, c, 0))
carve(328, 368, 104, 158, fin)
for x, z, r in [(-548, 112, 4.4), (-384, 112, 3.6), (-212, 74, 3.8), (-34, 108, 3.4), (190, 77, 4), (276, 62, 3.4), (632, 122, 4.2), (-700, 118, 3.4), (-650, 134, 3.8), (-292, 50, 3.2), (720, 86, 3.2)]: # caves at the waterline
    i = int((x - X0) / SP); col = sd[i]; k = np.nonzero(col < -3)[0]; zc = gz[i, k[0]] if len(k) else z; carve(x - 9, x + 9, zc - 14, zc + 10, lambda a, y, c: np.sqrt(((a - x) / r) ** 2 + ((y - SEA - .6) / (r * 1.15)) ** 2 + ((c - zc + 1) / (r * 1.9)) ** 2) * r - r + .5 * n3(3, a, y, c, 1 / 3, 1 / 3, 1 / 3), 0)
rg = np.random.default_rng(5); E = [] # boulders that have come down
for i in range(520):
    x = rg.uniform(X0 + 12, X1 - 12); i0 = int((x - X0) / SP); d = rg.uniform(4.5, 12.5); k = np.nonzero(sd[i0] < -d)[0]
    if not len(k): continue
    z = gz[i0, k[0]]; r = rg.uniform(.9, 1.7) + 1.5 * rg.random() ** 4; y0 = SEA + rg.uniform(-.5, .5) + (1.6 if be[i0, k[0]] > .4 else 0)
    if be[i0, k[0]] > .4 and (rg.random() < .8 or d > 8): continue
    sq = rg.uniform(.7, 1.3, 3); carve(x - 6, x + 6, max(Z0, z - 6), min(Z1, z + 6), lambda a, y, c: r - np.sqrt(((a - x) / sq[0]) ** 2 + ((y - y0) / (sq[1] * .85)) ** 2 + ((c - z) / sq[2]) ** 2) + .34 * n3(3, a + i * 9, y, c, 1 / 2.2, 1 / 2.2, 1 / 2.2))
j0 = int(round((SEA - Y0) / SP)); np.save(TMP + 'foot.npy', np.maximum(V[:, j0, :], V[:, j0 + 1, :]).astype('f4')) # where the water meets the stone
V[:, 0, :] = -3; V[0] = V[-1] = -3; V[:, :, -1] = -3
P, I, Nn, _ = marching_cubes(V, 0., spacing=(SP, SP, SP)); print(len(P), 'points', len(I), 'triangles')
occ = (V > 0).astype('f4'); o1 = gf(occ, 2.2 / SP); o2 = gf(occ, 6 / SP)
c = P[I].mean(1); kx, kz = np.clip((c[:, 0] / SP).astype(int), 0, nx - 1), np.clip((c[:, 2] / SP).astype(int), 0, nz - 1); keep = ((sd[kx, kz] < 2.0) | (c[:, 1] + Y0 < top[kx, kz] - 1.6)) & (c[:, 1] + Y0 > -28.6) & (c[:, 0] > 1) & (c[:, 0] < (nx - 2) * SP); I = I[keep] # nothing under the grass or the water
import bpy
P = P + [X0, Y0, Z0]
me = bpy.data.meshes.new('r'); used, inv = np.unique(I, return_inverse=True); me.from_pydata(P[used].tolist(), [], inv.reshape(-1, 3).tolist()); ob = bpy.data.objects.new('r', me); bpy.context.collection.objects.link(ob); bpy.context.view_layer.objects.active = ob
mo = ob.modifiers.new('d', 'DECIMATE'); mo.ratio = float(sys.argv[1]) if len(sys.argv) > 1 else .30; bpy.ops.object.modifier_apply(modifier='d'); me = ob.data; n = len(me.vertices); P = np.empty(n * 3); me.vertices.foreach_get('co', P); P = P.reshape(-1, 3); me.calc_loop_triangles(); I = np.empty(len(me.loop_triangles) * 3, int); me.loop_triangles.foreach_get('vertices', I); I = I.reshape(-1, 3); print('thinned to', n, len(I))
g = lambda M, p: map_coordinates(M, [(p[:, 0] - X0) / SP, (p[:, 1] - Y0) / SP, (p[:, 2] - Z0) / SP], order=1, mode='nearest'); G = gf(V, .8); nn = np.stack([g(G, P + e) - g(G, P - e) for e in np.eye(3) * .8], 1); nn = -nn / np.maximum(np.linalg.norm(nn, axis=1), 1e-6)[:, None]
f = P[I]; fn = np.cross(f[:, 1] - f[:, 0], f[:, 2] - f[:, 0]); vn = np.zeros_like(P); [np.add.at(vn, I[:, k], fn) for k in range(3)]; vn /= np.maximum(np.linalg.norm(vn, axis=1), 1e-9)[:, None]
if (vn * nn).sum(1).mean() < 0: I = I[:, ::-1]; vn = -vn
nn = nn * .5 + vn * .5; nn /= np.linalg.norm(nn, axis=1)[:, None]
ao = np.clip(1.28 - .95 * g(o1, P + nn * 2.0) - .9 * g(o2, P + nn * 5.0), .12, 1); pl = lambda M: map_coordinates(M, [(P[:, 0] - X0) / SP, (P[:, 2] - Z0) / SP], order=1, mode='nearest'); near = np.clip((pl(sd) + 4.5) / 6.5, 0, 1); bb = np.clip(pl(be), 0, 1)
# packed by stretches of coast, 110 metres each, so that only what is in sight is drawn
out = []; blob = b''
def put(a): global blob; o = len(blob); blob += a.tobytes(); blob += b'\0' * (-len(blob) % 4); return o
mid = P[I].mean(1); cell = np.floor((mid[:, 0] - X0) / 110).astype(int)
for k in range(cell.max() + 1):
    t = I[cell == k]
    if not len(t): continue
    u, inv = np.unique(t, return_inverse=True); p = P[u]; c0 = (p.min(0) + p.max(0)) / 2; s = float(np.abs(p - c0).max()); q = np.zeros((len(u), 4), 'i2'); q[:, :3] = np.round((p - c0) / s * 32767); m = np.zeros((len(u), 4), 'i1'); m[:, :3] = np.round(nn[u] * 127); cc = np.stack([ao[u], near[u], bb[u], ao[u] * 0], 1); big = len(u) > 65535
    out.append(dict(c=[round(float(v), 3) for v in c0], s=round(s, 5), n=len(u), i=len(t) * 3, p=put(q), m=put(m), a=put(np.round(cc * 255).astype('u1')), ix=put(inv.reshape(-1).astype('u4' if big else 'u2')), b=int(big)))
z = gzip.compress(blob, 9); json.dump(dict(h=out, b=base64.b64encode(z).decode(), z=1), open(A + 'cliffrock.json', 'w'), separators=(',', ':')); print(len(out), 'stretches', round(len(z) / 1e3), 'KB', 'top', P[:, 1].max().round(1))
