# Packs what art/cliffland.py worked out: pictures for the graphics card, and js/sim/cliffplan.js with everything the rules need to know.  python art/cliffpack.py
import numpy as np, os, json, pickle
from PIL import Image
TMP = os.environ.get('CLIFF_TMP', '/tmp/cliff/'); R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); A = R + '/assets/'; D = pickle.load(open(TMP + 'land.pkl', 'rb')); N = np.load(TMP + 'land.npz'); half = lambda a: a.reshape(a.shape[0] // 2, 2, a.shape[1] // 2, 2).mean((1, 3))
e8 = lambda a: np.clip(np.round((a / 16 + .5) * 255), 0, 255).astype('u1'); hi = lambda a, lo, k: (lambda v: [(v >> 8).astype('u1'), (v & 255).astype('u1')])(np.clip(np.round((a - lo) * k), 0, 65535).astype(int))
def save(n, c, **o): Image.fromarray(np.stack(c, -1)).save(A + n, 'WEBP', lossless=True, quality=100, method=5); print(n, os.path.getsize(A + n) // 1000, 'KB')
F = np.load(TMP + 'foot.npy'); from scipy.ndimage import map_coordinates, distance_transform_edt as edt, gaussian_filter as gf # the water's edge, from the rock itself and the slope of the beaches
yy, xx = np.meshgrid((np.arange(1240) + .5) / 2 - 440, (np.arange(3520) + .5) / 2 - 880, indexing='ij'); foot = map_coordinates(F, [xx + 880, yy + 24], order=1, mode='nearest'); wet = (foot < 0) & (N['sd'] < -1) & ((N['be'] < .05) | (-N['sd'] > N['bw'])); N = dict(N); N['wd'] = gf((edt(wet) - edt(~wet)) / 2, 1.0); sb = gf(N['be'], 3); N['wd'] = np.where(sb > .3, N['wd'] * (1 - sb) + (-N['sd'] - N['bw']) * sb, N['wd'])
save('cliff_a.webp', [e8(N['fw']), e8(N['gr']), e8(N['sa'])]); save('cliff_b.webp', [e8(N['te']), e8(N['cart']), e8(np.maximum(N['road'], N['lane']))])
save('cliff_c.webp', [N['hid'][::2, ::2], e8(half(N['lake'])), e8(half(N['lotm']))])
save('cliff_h.webp', [*hi(half(N['h']), -40, 256), np.round(half(N['be']) * 255).astype('u1')]); save('cliff_s.webp', [*hi(np.clip(half(N['sd']), -40, 88), -40, 256), np.round(np.clip(half(N['floor']) + 32, 0, 15) * 17).astype('u1')]); save('cliff_w.webp', [*hi(np.clip(half(N['wd']), -16, 112), -16, 256), e8(half(N['st']))])
r1 = lambda v: round(float(v), 1); r2 = lambda v: round(float(v), 2); J = lambda o: json.dumps(o, separators=(',', ':')); I = D['INFO']
H = [dict(par=h['par'], yards=h['yards'], pts=h['pts'], green=h['green'], tee=h['tee'], tees=h['tees'], bunkers=h['bunkers'], path=h['path']) for h in I.values()]
L = [[l['ph'], r1(l['x']), r1(l['z']), r2(l['ry']), r1(l['w']), round(l['deep']), l['y'], [[r1(a), r1(b)] for a, b in l['q']]] for l in D['LOTS']]
open(R + '/js/sim/cliffplan.js', 'w').write('// Made by art/cliffpack.py from art/cliffland.py: where everything lies at the cliff club. Change it there, not here.\n' + ''.join(f'export const {k} = {v};\n' for k, v in [
    ('HOLES36', '[\n' + ',\n'.join('  ' + J(h) for h in H) + ']'), ('PLOTS', '[\n' + ',\n'.join('  ' + J(l) for l in L) + ']'), ('LANES4', J({k: [[r1(a), r1(b)] for a, b in v[::3]] + [[r1(v[-1][0]), r1(v[-1][1])]] for k, v in D['LANE'].items()})), ('ROADS4', J(D['ROADS'])),
    ('VILLAS4', J([[r1(a), r1(b), r2(c), k] for a, b, c, k in D['VILLA']])), ('LAKES4', J([[*l, y] for l, y in zip(D['LAKE'], D['LAKEY'])])), ('CARTS', J(D['CART'])), ('STACKS4', J(D['STACKS'])), ('RIM', J([[r1(a), r1(b)] for a, b in D['RIM'][::2]]))]))
print('cliffplan.js', os.path.getsize(R + '/js/sim/cliffplan.js') // 1000, 'KB')
