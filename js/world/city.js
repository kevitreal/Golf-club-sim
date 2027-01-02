// The third club's land: an old golf course in the middle of a city, with streets, blocks and a railway round it. Loaded the first time somebody goes there.
import * as THREE from '../three.js';
import { U, LIT, PM, put, propMat, loadSet, SETS } from './models.js';
import { LAND, GU, MAIN, FRAG, TARGETS, curve, distances, reader, PAVED, lotStep, setHeight } from './ground.js';
import { PLANTS, VILLAGE, WOODS, greens } from './plants.js';
import { SITE, BOW, arc, MINI, CLINIC, paved, offWays } from '../sim/places.js';
import { GX, GZ, OX, OZ, HALF, BLOCK, SQUARES, blocks, streets, groves, fillers, fitOpen } from './town.js'; export { cull, traffic } from './town.js';
const PI = Math.PI, cl = (v, a = 0, b = 1) => v < a ? a : v > b ? b : v, hash = (a, b = 0) => { const s = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return s - Math.floor(s); };
export const CITY = { group: new THREE.Group(), ready: null, trees: [] };
// ---------- the bays bend: copies of the straight parts, curved to fit the arch. '~' as they are, '^' a third wider
export function bend(k) {
  if (SETS[k] || (k[0] !== '~' && k[0] !== '^')) return SETS[k]; const g = SETS[k.slice(1)]; if (!g) return null; const w = k[0] === '^' ? 4 / 3 : 1, P = g.attributes.position, N = g.attributes.normal, n = P.count, p = new Float32Array(n * 3), m = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) { const a = P.getX(i) * w / BOW, r = BOW - P.getZ(i), c = Math.cos(a), s = Math.sin(a), x = N.getX(i), z = N.getZ(i); p[i * 3] = s * r; p[i * 3 + 1] = P.getY(i); p[i * 3 + 2] = BOW - c * r; m[i * 3] = x * c - z * s; m[i * 3 + 1] = N.getY(i); m[i * 3 + 2] = x * s + z * c; }
  const o = new THREE.BufferGeometry(); for (const j of ['pu', 'pc', 'pl']) o.setAttribute(j, g.attributes[j]); o.setAttribute('position', new THREE.BufferAttribute(p, 3)); o.setAttribute('normal', new THREE.BufferAttribute(m, 3)); o.setIndex(g.index); o.computeBoundingSphere(); o.computeBoundingBox(); return SETS[k] = o;
}
// ---------- the old course: nine holes, three to an upgrade, once round the property: up to the corner by the avenue, down the east railings,
// along behind the range, round by the railway and home over the pond. p from the tee to the green, g the size of the green and its turn, b bunkers, w the gravel walk beside it
const NINE = [
  { par: 4, p: [[109, -21], [111, -52], [136, -84], [184, -89]], g: [8.5, 6.6, .05], b: [[123, -86, 4.2, 2.2, .9], [170, -98, 3.6, 1.9, -.1], [174, -79.5, 3.4, 1.9, .3]], w: [[101, -12], [113, -16], [122, -32], [124, -52], [140, -69], [160, -75], [176, -75], [184.5, -68]] },
  { par: 3, p: [[196, -70], [187, -3]], g: [7, 8.6, .15], b: [[177, -9, 2.1, 3.6, .2], [197, -8, 1.9, 3.3, -.2], [182, 10.5, 3.2, 1.7, .3]], w: [[184.5, -68], [183.5, -55], [176, -32], [171.5, -12], [174, 7], [181.5, 19]] },
  { par: 5, p: [[194, 19], [186, 53], [153, 80], [142, 112], [161, 142], [188, 161]], g: [9, 7, .5], b: [[173, 42, 2.2, 4.2, .4], [166, 87, 4.4, 2.3, -.5], [128, 104, 2.2, 4.4, 0], [174, 164, 2, 3.4, .5], [191, 149.5, 3.6, 1.9, .4]], w: [[181.5, 19], [177, 31], [163, 53], [142, 68], [127, 87], [125, 116], [136, 139], [152, 155], [167, 168], [180, 177]] },
  { par: 4, p: [[191, 186], [152, 187], [114, 168], [84, 133]], g: [8, 7.4, -.7], b: [[136, 193, 4.6, 2.2, .3], [109, 147, 2.2, 4.2, -.7], [96, 125, 3.4, 1.9, -.6], [73.5, 140, 2, 3.4, .2]], w: [[180, 177], [178, 182.5], [168, 180], [152, 172], [127, 159], [107, 136], [98, 120.5], [84, 117], [70, 125], [64.5, 140]] },
  { par: 4, p: [[75, 156], [69, 186], [42, 195.5], [-32, 195.5]], g: [8.6, 6.4, 0], b: [[82, 190, 2.4, 4.4, .3], [12, 204, 4.6, 1.9, 0], [-20, 186.4, 3.2, 1.6, .1], [-22, 204, 3.4, 1.7, -.1]], w: [[64.5, 140], [63, 156], [58, 172], [50, 182.4], [20, 183], [-10, 183], [-36, 183], [-50, 185]] },
  { par: 3, p: [[-53, 195], [-120, 182]], g: [8.4, 6.8, .3], b: [[-107, 191.5, 3.4, 1.9, .2], [-108, 174, 3.2, 1.8, .4], [-131, 187.5, 1.9, 3.1, .2]], w: [[-50, 185], [-66, 180], [-86, 173.5], [-103, 166], [-120, 167.5], [-133, 176]] },
  { par: 4, p: [[-137, 194], [-171, 191], [-191, 160], [-189, 112]], g: [7, 8.2, 0], b: [[-188, 188, 4.4, 2.4, .9], [-177, 148, 2.2, 4.2, 0], [-199, 120, 1.9, 3.5, 0], [-179, 105, 2, 3.2, .2]], w: [[-133, 176], [-147, 179], [-163, 174], [-174, 158], [-171.5, 130], [-172.5, 112], [-166, 103]] },
  { par: 3, p: [[-158, 102], [-80, 119]], g: [7.6, 6.8, .2], b: [[-79, 108, 3.4, 1.8, .2], [-70.5, 125, 2, 3.2, .5], [-91, 127.5, 2.6, 1.6, .3]], w: [[-166, 103], [-157.5, 106], [-152, 117], [-142, 127], [-122, 136], [-98, 138.5], [-76, 135], [-62, 124], [-57, 108]] },
  { par: 4, p: [[-66, 98], [-92, 82], [-142, 80], [-178, 48]], g: [8.8, 7, -.6], b: [[-116, 92.5, 4.2, 1.7, .1], [-155, 92, 4.2, 2.2, -.3], [-189, 56, 2.1, 3.4, -.3], [-166, 43.5, 2.2, 3.5, .2]], w: [[-57, 108], [-56, 92], [-64, 80], [-80, 70.5], [-98, 69], [-120, 68.6], [-138, 65], [-151, 56], [-150, 46], [-136, 42], [-117, 41.5]] }];
const even = (P, step) => { const q = curve(P), o = [q[0]]; let left = step; for (let i = 1; i < q.length; i++) { const [a, b] = q[i - 1], [c, d] = q[i], l = Math.hypot(c - a, d - b); let t = left; while (t <= l) { o.push([a + (c - a) * t / l, b + (d - b) * t / l]); t += step; } left = t - l; } const e = q[q.length - 1]; if (Math.hypot(e[0] - o[o.length - 1][0], e[1] - o[o.length - 1][1]) < step * .4) o.pop(); o.push(e); return o; };
const track = P => { const S = [0]; for (let i = 1; i < P.length; i++) S.push(S[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1])); return S; };
export const LINKS = NINE.map(h => { const mid = even(h.p, 6), S = track(mid), L = S[S.length - 1], [a, b] = mid[0], [c, d] = mid[2]; return { ...h, mid, S, L, tee: a && [a, b], green: h.p[h.p.length - 1], walk: [], yards: Math.round(L * 2.65), a: Math.atan2(d - b, c - a), x0: Math.min(...mid.map(q => q[0])), x1: Math.max(...mid.map(q => q[0])), z0: Math.min(...mid.map(q => q[1])), z1: Math.max(...mid.map(q => q[1])) }; });
{ const W = [], at = []; for (const h of LINKS) { at.push(Math.max(0, W.length - 1)); W.push(...h.w.slice(W.length ? 1 : 0)); } const q = even(W, 2.5), k = at.map(i => q.reduce((b, p, j) => Math.hypot(p[0] - W[i][0], p[1] - W[i][1]) < Math.hypot(q[b][0] - W[i][0], q[b][1] - W[i][1]) ? j : b, 0)); LINKS.forEach((h, i) => { h.walk = q.slice(k[i], (k[i + 1] ?? q.length - 1) + 1); }); } // one walk all the way round, a piece for each hole
// how far a spot is from the line of a hole, which side of it, and how far along (0 the tee, 1 the green)
export const along = (h, x, z) => { let m = 1e9, v = 0, u = 0; const P = h.mid; for (let i = 1; i < P.length; i++) { const [a, b] = P[i - 1], dx = P[i][0] - a, dz = P[i][1] - b, l = dx * dx + dz * dz, t = cl(((x - a) * dx + (z - b) * dz) / l), ex = x - a - dx * t, ez = z - b - dz * t, d = ex * ex + ez * ez; if (d < m) { m = d; v = ex * -dz + ez * dx; u = (h.S[i - 1] + Math.sqrt(l) * t) / h.L; } } m = Math.sqrt(m); return [m, v < 0 ? -m : m, u]; };
LAND.links = LINKS.map(h => ({ pts: h.mid, path: h.walk, par: h.par, yards: h.yards, green: h.green, tee: [...h.tee, Math.atan2(h.mid[2][0] - h.tee[0], h.mid[2][1] - h.tee[1])], bunkers: h.b.map(q => [q[0], q[1], Math.max(q[2], q[3])]) }));
const POND = [-112, 112, 20, 12, .45], MX = -212, MZ = -108, MW = 852, MH = 640;
function links() { // a picture of the course, two dots to the metre: how far inside the fairway, green, sand and tee each spot is, and which hole it belongs to
  const D = new Uint8Array(MW * MH * 4).fill(0), G = new Uint8Array(MW * MH), I = new Uint8Array((MW / 2) * (MH / 2)), ell = (x, z, [a, b, p, q, t], w = 0) => { const c = Math.cos(t || 0), s = Math.sin(t || 0), X = (x - a) * c + (z - b) * s, Z = (z - b) * c - (x - a) * s, an = Math.atan2(Z, X); return (1 + w * Math.sin(an * 3 + a) + w * .6 * Math.sin(an * 5 + b) - Math.hypot(X / p, Z / q)) * Math.min(p, q); };
  const put = (x0, x1, z0, z1, c, f) => { for (let j = Math.max(0, (z0 - MZ) * 2 | 0); j < Math.min(MH, (z1 - MZ) * 2); j++) for (let i = Math.max(0, (x0 - MX) * 2 | 0); i < Math.min(MW, (x1 - MX) * 2); i++) { const v = cl(Math.round((f((i + .5) / 2 + MX, (j + .5) / 2 + MZ) / 16 + .5) * 255), 0, 255), k = (j * MW + i) * 4 + c; if (v > D[k]) D[k] = v; } };
  for (const h of LINKS) {
    const [tx, tz] = h.tee, [gx, gz] = h.green, ux = Math.cos(h.a), uz = Math.sin(h.a), L = h.L, from = [.42, .2, .15][h.par - 3], M = 22;
    put(h.x0 - M, h.x1 + M, h.z0 - M, h.z1 + M, 0, (x, z) => { const [m, v, u] = along(h, x, z); if (m > 22) return -8; const w = (h.par > 3 ? 7.2 : 5.2) + 3 * cl((u - from) / .5) + 1.4 * Math.sin(u * 9 + tx), e = Math.max(0, from - u) * L; return Math.max(w - Math.hypot(v - 1.8 * Math.sin(u * 7 + tz), e), ell(x, z, [gx, gz, h.g[0] + 5, h.g[1] + 4.6, h.g[2]], .05)); });
    for (let i = 1; i < h.walk.length; i++) { const [a, b] = h.walk[i - 1], dx = h.walk[i][0] - a, dz = h.walk[i][1] - b, l = dx * dx + dz * dz; for (let j = Math.max(0, (Math.min(b, b + dz) - 4 - MZ) * 2 | 0); j < Math.min(MH, (Math.max(b, b + dz) + 4 - MZ) * 2); j++) for (let k = Math.max(0, (Math.min(a, a + dx) - 4 - MX) * 2 | 0); k < Math.min(MW, (Math.max(a, a + dx) + 4 - MX) * 2); k++) { const x = (k + .5) / 2 + MX - a, z = (j + .5) / 2 + MZ - b, t = cl((x * dx + z * dz) / l), v = cl((1.15 - Math.hypot(x - dx * t, z - dz * t)) / 8 + .5) * 255; if (v > G[j * MW + k]) G[j * MW + k] = v; } }
    put(gx - 20, gx + 20, gz - 20, gz + 20, 1, (x, z) => ell(x, z, [gx, gz, ...h.g], .07)); for (const q of h.b) put(q[0] - 12, q[0] + 12, q[1] - 12, q[1] + 12, 2, (x, z) => ell(x, z, q, .13));
    put(tx - 14, tx + 14, tz - 14, tz + 14, 3, (x, z) => { const u = Math.abs((x - tx) * ux + (z - tz) * uz) - 3.4, v = Math.abs((x - tx) * -uz + (z - tz) * ux) - 2.2; return .7 - Math.hypot(Math.max(u, 0), Math.max(v, 0)) - Math.min(Math.max(u, v), 0); });
  }
  for (let j = 0; j < MH / 2; j++) for (let i = 0; i < MW / 2; i++) { const x = i + .5 + MX, z = j + .5 + MZ; let bd = 1e9, n = 0; LINKS.forEach((h, k) => { if (x < h.x0 - bd || x > h.x1 + bd || z < h.z0 - bd || z > h.z1 + bd) return; const d = along(h, x, z)[0]; if (d < bd) { bd = d; n = k; } }); I[j * MW / 2 + i] = n; }
  const a = new THREE.DataTexture(D, MW, MH); a.magFilter = a.minFilter = THREE.LinearFilter; a.needsUpdate = true; const b = new THREE.DataTexture(I, MW / 2, MH / 2, THREE.RedFormat); b.magFilter = b.minFilter = THREE.NearestFilter; b.unpackAlignment = 1; b.needsUpdate = true; const g = new THREE.DataTexture(G, MW, MH, THREE.RedFormat); g.magFilter = g.minFilter = THREE.LinearFilter; g.unpackAlignment = 1; g.needsUpdate = true; LANDU.uCm.value = a; LANDU.uCh.value = b; LANDU.uCw.value = g;
}
// ---------- the picture of the paving, from the stage lawn to the spa and up to the station
const PX = -192, PZ = -106, PW = 1200, PH = 700, PD = new Uint8Array(PW * PH); let pkey = ''; const ptex = new THREE.DataTexture(PD, PW, PH, THREE.RedFormat); ptex.magFilter = ptex.minFilter = THREE.LinearFilter; ptex.unpackAlignment = 1;
const arch = (x0, x1, z, n = 24) => Array.from({ length: n + 1 }, (_, i) => arc(x0 + (x1 - x0) * i / n, z).slice(0, 2)); // a line along the promenade
function pave(u, coaches) { // the promenade and the squares; the walks between them are in ways.js
  const B = [], E = [[0, -16.6, 6.4, 4.6]], C = [], W = u.bays > 6 || u.floor > 1 ? -36 : -31, X = u.lesson || coaches ? 46 : u.bays > 5 || u.floor ? 38.5 : 31;
  C.push([arch(W, X, -11.9), 3.8]); B.push([-4, 4, -26, -14, .5]); if (u.lesson || coaches) C.push([arch(36, 46, -4.4, 8), 4.2]);
  if (u.grill) B.push([-55, -38.5, -20, -8.6, 1]); if (u.fire) E.push([-51, 10, 5.1, 5.9]); if (u.bar) B.push([-67.4, -57, -8.8, 1.4, 1.2]); if (u.trucks) B.push([-98, -63, -28.6, -10.4, 1.4]); if (u.screen) B.push([-180, -149, -12.6, -6.4, 1]);
  for (const [k, x, z] of [['putt', -122, 6], ['chip', -117.4, 42.2], ['junior', -72.6, 34]]) if (u[k]) E.push([x, z, 1.9, 1.6]); if (u.mini) C.push([[[-84.6, 7], [-84.2, 9.8]], .8]);
  if (u.shop) B.push([31.5, 46, -19.6, -13, 1]); if (u.repair) B.push([46, 53.2, -17.4, -13, .8]); if (u.hall) B.push([57, 92, 21.4, 30, 1.2]); if (u.lounge) B.push([39, 58, -42, -37.4, .8]); if (u.spa > 1) { E.push([73, -49.5, 3.9, 3.9]); C.push([curve([[81.2, -27], [82.4, -38], [79.6, -46], [75, -49]]), .9]); }
  if (u.metro) B.push([9, 33, -103.6, -94, 1]); if (u.stay) B.push([52, 92, -66.6, -60, 1]); if (u.park > 6) B.push(lotStep()); C.push(...paved(u));
  const k = JSON.stringify([B, E, C.map(c => [c[0].length, c[1]])]); PAVED.at = reader(PD, PW, PH, PX, PZ); if (k === pkey) return; pkey = k; distances(PD, PW, PH, PX, PZ, B, E, C); ptex.needsUpdate = true;
}
// ---------- painting the ground. Practice greens and the car park are the home club's own, moved over
const part = (a, b) => { const i = MAIN.indexOf('//@' + a), j = MAIN.indexOf('//@' + b); return MAIN.slice(i, j); }, move = (s, v) => s.replace(/\bP\b/g, v), f1 = v => v.toFixed(3);
const PRACT = part('pract', 'earth'), PARK = move(part('park', 'street'), 'K'), TAR = move(part('tar', 'water'), 'K');
const LANDU = { uPav: { value: ptex }, uCm: { value: null }, uCh: { value: null }, uCw: { value: null }, uPond: { value: 0 } };
const LANDC = `
vec2 P=vWp.xz;float fw=max(fwidth(P.x),fwidth(P.y)),e=max(fw,.10);
vec3 t1=texture2D(uTurf,P*.31).rgb,t2=texture2D(uTurf,P*.043+.3).rgb,t3=texture2D(uTurf,P*.0091+.7).rgb;float l1=t1.g/.105,l2=t2.g/.105,l3=t3.g/.105;float tx=mix(1.,l1,clamp(1.2-fw*2.2,.25,1.)*.85)*mix(1.,l2,.55)*mix(1.,l3,.5),n0=(l3-1.)*1.6+(l2-1.)*.7,inM=1.,str=0.,sh=1.;gR=.95;gW=0.;gS=1.;
vec2 dp=vec2(P.x+P.y,P.x-P.y)*.7071;float blk=bx(P,vec4(${BLOCK.map(f1).join()}),2.);vec3 c;
if(blk>-.3){
// old parkland, mown where the club uses it
float vill=max(smoothstep(-8.,6.,bx(P,vec4(-150.,-96.,96.,64.),14.)),smoothstep(-4.,8.,bx(P,vec4(-46.,0.,46.,172.),4.)));
vec3 meadow=mix(vec3(.190,.185,.075),vec3(.120,.160,.052),clamp(n0*.6+.55,0.,1.)),lawn=mix(vec3(.100,.158,.044),vec3(.084,.170,.048),clamp(n0*.5+.55,0.,1.));
vec2 mu=(P-vec2(${MX}.,${MZ}.))/vec2(${MW / 2}.,${MH / 2}.);vec4 M=(texture2D(uCm,mu)-.5)*16.;float built=uHole[int(texture2D(uCh,mu).r*255.+.5)];float mk=smoothstep(.55,1.,built),dig=smoothstep(.02,.2,built)*(1.-mk);
c=mix(meadow,lawn,max(vill,mk*mix(.30,1.,smoothstep(-15.,-5.,M.r+(l2-1.)*3.)))*.92);c*=mix(vec3(1.),vec3(1.28,1.08,.74),uDry*(1.-.6*max(vill,mk)));
// the holes: ghosts of themselves until they are restored
float fd=M.r,gd=M.g,sd=M.b,td=M.a,gh=1.-mk;c=mix(c,vec3(.150,.176,.062)*(.85+.2*l2),aa(fd,1.4)*gh*.6);c=mix(c,vec3(.128,.184,.056),aa(gd,1.)*gh*.7);c=mix(c,vec3(.30,.26,.16)*(.65+.45*l2),aa(sd,1.)*gh*(.35+.4*smoothstep(.8,1.2,l2)));
float sq=uCourse,s1=smoothstep(-.35,.35,sin(dp.x*.72)),s2=smoothstep(-.35,.35,sin(dp.y*.72)),sp=mix(s1,abs(s1-s2),step(1.5,sq));float f0=aa(fd+2.,e+.35)*mk,f2=aa(fd,e)*mk;c=mix(c,vec3(.090,.168,.046),f0*.85);vec3 fair=mix(vec3(.100,.184,.046),vec3(.068,.182,.048),min(1.,sq*.5))*(1.+(sp-.5)*(.18+.07*sq));c=mix(c,fair,f2);sh=mix(sh,.55,f2);
float g0=aa(gd+1.1,e)*mk,gg=aa(gd,e)*mk;c=mix(c,fair*1.08,g0);c=mix(c,mix(vec3(.122,.238,.070),vec3(.110,.258,.084),min(1.,sq*.5))*(1.+(smoothstep(-.2,.2,sin(dp.x*2.6))-.5)*.12),gg);sh=mix(sh,.12,gg);float tt=aa(td,e)*mk;c=mix(c,vec3(.092,.214,.060)*(1.+(smoothstep(-.2,.2,sin(P.x*3.))-.5)*.12),tt);sh=mix(sh,.35,tt);
float wk=(texture2D(uCw,mu).r-.5)*8.,wa=aa(wk,e)*mk*(1.-gg)*(1.-tt);c*=1.-.28*aa(wk+.22,e)*(1.-wa)*mk;c=mix(c,mix(vec3(.43,.36,.26),vec3(.53,.46,.35),l1*.55)*(.84+.2*l2),wa);sh=mix(sh,.1,wa); // the gravel walk
float dz=max(aa(fd+2.,2.),max(aa(gd+3.,2.),aa(td+2.,1.)))*dig;c=mix(c,vec3(.235,.150,.085)*(.8+.35*l2)*(.92+.12*l1),dz*.92);sh=mix(sh,.4,dz);float sb=aa(sd+.05*l1,e)*max(mk,dig);c*=1.-.45*aa(sd+.24,e)*(1.-sb)*mk;c=mix(c,mix(vec3(.56,.46,.31),vec3(.80,.76,.66),min(1.,sq*.5))*(.93+.09*l1),sb);sh=mix(sh,.15,sb);
// the range: worn turf, then mown in rings round the middle of the arch
float ra=length(P-vec2(0.,${BOW}.)),rf=min(bx(P,vec4(-45.6,-12.,45.6,171.4),2.),P.y<${BOW}.?${BOW}.-.3-ra:99.),rin=aa(rf,e);if(rin>0.){float D=length(P+vec2(0.,1.5)),an=atan(P.x,P.y+1.5),wear=smoothstep(20.,0.,${BOW}.-ra)*step(P.y,${BOW}.),patchy=smoothstep(.72,1.72,l3*.92+l2*.26+n0*.14+wear*.42),q1=smoothstep(-.14-e*.1,.14+e*.1,sin(D*.8976)),q2=smoothstep(-.1,.1,sin(an*26.));
vec3 r0=mix(vec3(.112,.160,.044),vec3(.226,.196,.086),patchy)*(1.+(q1-.5)*.06),r1=mix(vec3(.092,.172,.044),vec3(.140,.176,.056),patchy*.3)*(1.+(q1-.5)*.16),r2=vec3(.066,.178,.048)*(1.+(mix(q1,abs(q1-q2),.75)-.5)*.30);vec3 rc=mix(mix(r0,r1,clamp(uField,0.,1.)),r2,clamp(uField-1.,0.,1.));
float yl=0.;if(uField>.5)for(int i=1;i<5;i++){float a=abs(D-45.72*float(i))-.11;yl=max(yl,1.-aa(a,max(fw,.06)));}rc=mix(rc,vec3(.74,.73,.66),yl*.85);c=mix(c,rc,rin);sh=mix(sh,mix(1.,.5,clamp(uField-1.,0.,1.)),rin);}
// targets like dartboards, dyed into the grass
for(int i=0;i<4;i++){vec4 T=uTg[i];if(T.w>0.&&distance(P,T.xy)<T.z*1.6){vec2 o=P-T.xy;float d=length(o),q=d/T.z,sg=step(.5,fract(atan(o.y,o.x)*1.59155+.25)),m=aa(T.z-d,e);vec3 k=q<.17?vec3(.78,.50,.09):q<.45?mix(vec3(.74,.69,.55),vec3(.66,.60,.46),sg):q<.72?mix(vec3(.036,.042,.056),vec3(.060,.066,.080),sg):mix(vec3(.40,.060,.040),vec3(.31,.045,.034),sg);float ln=min(abs(d-T.z*.17),min(abs(d-T.z*.45),abs(d-T.z*.72)))-.07;k=mix(k,vec3(.82,.79,.70),1.-aa(ln,max(fw,.06)));c=mix(c,vec3(.80,.77,.68),aa(T.z+.28-d,e));c=mix(c,k,m);sh=mix(sh,.55,m);c*=1.-.25*(aa(T.z+.6-d,e)-aa(T.z+.28-d,e));}}
{vec2 G=P-vec2(-66.,1.);${move(PRACT, 'G').replace(/uChip/g, '0.')}}
{vec2 G=P-vec2(-66.,3.);${move(PRACT, 'G').replace(/uPutt/g, '0.')}}
vec2 K=P-vec2(-104.,8.);
// paving: patched asphalt, then big granite slabs, then bluestone laid in a herringbone with a brass edge
vec2 pu=(P-vec2(${PX}.,${PZ}.))/vec2(${PW / 4}.,${PH / 4}.);float vp=max(all(greaterThan(pu,vec2(.004)))&&all(lessThan(pu,vec2(.996)))?(texture2D(uPav,pu).r-.5)*8.:-4.,K.y<-40.?min(bx(K,vec4(-37.5,-52.6,37.5,-43.6),.6),-max(bx(vec2(abs(K.x),K.y),vec4(4.,-50.4,25.,-46.9),1.2),bx(vec2(abs(K.x),K.y),vec4(29.2,-50.4,35.6,-46.9),1.2))):-8.),va=aa(vp,e);
vec3 pav=mix(vec3(.20,.20,.195)*(.86+.16*l1),vec3(.155,.155,.155)*(.9+.14*l2),smoothstep(.9,1.15,l3*.6+l2*.4));
if(uPave>1.5){vec2 q=P*1.7;float k=mod(floor(q.x)+floor(q.y),2.);vec2 w=k<.5?vec2(q.x,q.y*2.):vec2(q.x*2.,q.y),f=fract(w);float j=smoothstep(0.,.06+fw*3.,min(min(f.x,1.-f.x),min(f.y,1.-f.y))),v=hsh(floor(w)+k*17.);pav=mix(vec3(.145,.160,.180),vec3(.235,.245,.255),v)*(.94+.08*l1);pav=mix(pav,vec3(.19,.20,.215),clamp(fw*7.-.2,0.,1.));pav*=mix(1.,.60+.40*j,clamp(1.2-fw*8.,0.,1.));pav=mix(pav,vec3(.50,.47,.40),aa(vp,e)-aa(vp-.42,e));pav=mix(pav,vec3(.62,.42,.13),(aa(vp-.42,e)-aa(vp-.50,e))*.9);}
else if(uPave>.5){vec2 q=P*vec2(.62,.9);q.x+=.5*mod(floor(q.y),2.);vec2 f=fract(q);float j=smoothstep(0.,.035+fw,min(min(f.x,1.-f.x),min(f.y,1.-f.y)));pav=mix(vec3(.38,.37,.35),vec3(.48,.465,.435),hsh(floor(q)))*(.95+.08*l1)*mix(1.,.72+.28*j,clamp(1.3-fw*4.,0.,1.));}
c*=1.-.18*aa(vp+.3,e+.2)*(1.-va);c=mix(c,pav,va);sh=mix(sh,.06,va);
// the pond
{vec2 o=P-vec2(${POND[0]}.,${POND[1]}.);float a=atan(o.y,o.x);float wd=ell(P,vec2(${POND[0]}.,${POND[1]}.),vec2(${POND[2]}.,${POND[3]}.)*(1.+.05*sin(a*3.+1.)+.03*sin(a*5.)),${POND[4]});float ww=aa(wd,e);c=mix(c,vec3(.50,.48,.43)*(.8+.25*l2),aa(wd+.55,e)*(1.-ww));if(ww>0.){vec3 w1=texture2D(uWat,P*.05+vec2(uTime*.010,uTime*.006)).rgb-.5,w2=texture2D(uWat,P*.13-vec2(uTime*.013,-uTime*.009)).rgb-.5;vec3 wc=mix(vec3(.060,.090,.060),vec3(.014,.052,.056),smoothstep(0.,5.,wd))+uSky*(.13+.10*clamp(.5+w1.r*1.6+w2.g*1.2,0.,1.))+vec3(.16)*smoothstep(.22,.42,w1.r+w2.r)*(1.-uNight);c=mix(c,wc,ww);gW=ww;sh=mix(sh,0.,ww);}}
${PARK}
if(K.y<-113.){ta=-9.;ln=0.;}
${TAR}
}else{
// ---------- streets, pavements and what lies behind them
vec2 q=vec2((P.x+${f1(-OX)})/${f1(GX)},(P.y+${f1(-OZ)})/${f1(GZ)}),gi=floor(q+.5),d=abs(q-gi)*vec2(${f1(GX)},${f1(GZ)});float av=step(abs(gi.y),.2),hy=av>.5?${f1(HALF[1])}:${f1(HALF[0])},hx=${f1(HALF[0])};bool thru=gi.x>.5&&gi.x<5.5&&P.y>${f1(OZ)}&&P.y<${f1(OZ + GZ * 4)},thrv=gi.y>.5&&gi.y<3.5&&P.x>${f1(OX)}&&P.x<${f1(OX + GX * 6)};
float rx=thru?-30.:hx-d.x,rz=thrv?-30.:hy-d.y,h=max(7.-abs(rx-rz),0.)/7.,rd=max(rx,rz)+h*h*1.75;float lw=max(fw,.06);
vec2 bi=floor(q);bool sqr=${SQUARES.map(([i, j]) => `bi==vec2(${i}.,${j}.)`).join('||')};
// inside the blocks: yards, and now and then a little square with grass
vec3 yard=mix(vec3(.25,.245,.235),vec3(.18,.18,.18),step(.5,hsh(bi+1.3)))*(.85+.2*l2);{vec2 f=fract(P*.25);float j=smoothstep(0.,.02+fw*.25,min(min(f.x,1.-f.x),min(f.y,1.-f.y)));yard*=mix(1.,.86+.14*j,clamp(1.3-fw*2.,0.,1.));}
if(sqr){vec2 o=(fract(q)-.5)*vec2(${f1(GX)},${f1(GZ)});float pk=max(aa(abs(abs(o.x)-abs(o.y)*.8)-1.3,e),0.)*aa(length(o)-7.,e);yard=mix(vec3(.42,.38,.30)*(.9+.12*l1),mix(vec3(.100,.158,.044),vec3(.084,.170,.048),clamp(n0*.5+.55,0.,1.)),pk);sh=pk;}else sh=.05;
c=yard;
// pavement: pale slabs with a kerb
vec2 s=P*.66,f=fract(s);float j=smoothstep(0.,.03+fw*.7,min(min(f.x,1.-f.x),min(f.y,1.-f.y)));vec3 slab=mix(vec3(.40,.39,.37),vec3(.47,.455,.425),hsh(floor(s)))*(.93+.08*l2)*mix(1.,.80+.20*j,clamp(1.25-fw*3.,0.,1.));float wk=aa(rd+2.8,e);c=mix(c,slab,wk);sh=mix(sh,.05,wk);
float rt=aa(rd,e);c=mix(c,vec3(.54,.53,.50),aa(rd+.30,e)-rt);
// tarmac: worn lighter under the wheels, patched, with covers
vec3 as=vec3(.066,.069,.075)*(.90+.14*l1)*(.92+.14*l2);as=mix(as,vec3(.046,.048,.053),smoothstep(1.16,1.24,l3*.5+l2*.5)*.6);{vec2 m=P/11.,mi=floor(m);vec2 mo=(fract(m)-.5)*11.-(vec2(hsh(mi),hsh(mi+7.))-.5)*6.;float md=length(mo)-.42;if(hsh(mi+2.)>.55)as=mix(as,vec3(.030,.031,.034)+.05*step(.5,fract(mo.x*6.)),1.-aa(md,e));}
// paint
float L=0.,Y=0.;bool ew=rz>0.&&(rx<0.||thru),ns=rx>0.&&rz<0.;if(ew||ns){float a=ew?d.x-hx:d.y-hy,o=ew?P.y-(${f1(OZ)}+gi.y*${f1(GZ)}):P.x-(${f1(OX)}+gi.x*${f1(GX)}),al=ew?P.x:P.y,half_=ew?hy:hx;float cross_=ew?1.:((thrv)?0.:1.);
if(a<3.9&&a>1.1&&cross_>.5)L=max(L,smoothstep(.5-lw,.5+lw,abs(fract(o*.83)-.5)*2.)*step(abs(o),half_-.35)*min(aa(a-1.3,lw),aa(3.7-a,lw)));
if(a>4.6&&a<5.&&cross_>.5)L=max(L,step(abs(o),half_-.3)*(ew&&av>.5?1.:step(0.,(ew?1.:-1.)*o*sign(ew?(q.x-gi.x):(q.y-gi.y))*(-1.))));
if(a>5.){if(ew&&av>.5){float k=abs(abs(o)-1.8)-.06;L=max(L,(1.-aa(k,lw))*step(.5,fract(al*.14)));}else{float k=abs(abs(o)-.14)-.05;Y=max(Y,1.-aa(k,lw));float pkl=abs(abs(o)-(half_-2.))-.04;}}}
as=mix(as,vec3(.62,.61,.57),L*.86);as=mix(as,vec3(.66,.44,.08),Y*.85);c=mix(c,as,rt);sh=mix(sh,.05,rt);c*=1.-.25*(aa(rd+.02,e)-aa(rd-.35,.5));
}
c=mix(c,c*uWarm,clamp(sh*1.4+.15,0.,1.)*(1.-gW));c*=mix(1.,tx,sh*.9+.05);c*=mix(1.,.72,uWet*(1.-gW));gR=mix(mix(gR,.40,uWet*(1.-sh)),.08,gW);gS=sh;
if(uSel.w>0.){float q=uSel.z-distance(P,uSel.xy);c=mix(c,vec3(.85,.66,.28),(aa(q,e)-aa(q-.35-fw,e))*uSel.w);}
diffuseColor.rgb=c;`;
const BUMP = `vec3 gt=texture2D(uTurf,P*.31).rgb;vec3 nn=vec3((vec2(texture2D(uTurf,P*.31+vec2(.004,0.)).g,texture2D(uTurf,P*.31+vec2(0.,.004)).g)-gt.g)*gS*1.1*clamp(1.-fw*3.,0.,1.),0.);if(gW>.5)nn=vec3((texture2D(uWat,P*.09+uTime*.012).r-.5)*.18,(texture2D(uWat,P*.09-uTime*.010).g-.5)*.18,0.);normal=normalize(normal+(viewMatrix*vec4(nn.x,0.,nn.y,0.)).xyz);`;
function paint(m) {
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, U, GU, LANDU); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWp;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvWp=(modelMatrix*vec4(position,1.)).xyz;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec4 uLit,uZv,uZp,uCou;uniform float uBow;uniform sampler2D uCm,uCh,uCw;' + FRAG).replace('#include <map_fragment>', LANDC).replace('#include <roughnessmap_fragment>', 'float roughnessFactor=gR;').replace('#include <normal_fragment_maps>', BUMP).replace('#include <lights_fragment_end>', LIT('vWp'));
  }; return m;
}
// ---------- where a tree may stand: 0 nowhere, 1 here, or [upgrade, level] when it has to make way later
const KEEP = [[-52, -14, 52, 178], [-64, -36, 66, 26], [-68, -64, 34, -34], [-152, -88, -56, -36], [-197, -88, -152, -34, 'park', 3], [-56, -88, -13, -34, 'park', 4], [-152, -94, -56, -86, 'park', 2], [-60, -95, 31, -38, 'park', 4], [-133, -104, -116, -86, 'park', 7], [-113, -104, -95, -36], [-142, -4, -112, 34, 'putt', 1], [-144, 34, -104, 66, 'chip', 1], [-110, -12, -52, 6], [-100, 2, -72, 66, 'mini', 1], [-76, 14, -52, 42, 'junior', 1], [-68, -12, -40, 18], [-100, -30, -60, -8, 'trucks', 1], [-188, -24, -142, 26, 'screen', 1], [52, -4, 106, 32, 'hall', 1], [48, -94, 96, -58, 'stay', 1], [4, -106, 38, -60], [30, -62, 66, -30], [64, -54, 94, -16, 'spa', 1], [56, -18, 110, -4], [115, 5, 133, 29, 'hall', 1], [-116, 92, -98, 104]];
function free(x, z, r) {
  for (const h of LINKS) { if (x < h.x0 - 32 || x > h.x1 + 32 || z < h.z0 - 32 || z > h.z1 + 32) continue; const [m, , t] = along(h, x, z); if (m < (t < .15 ? 7 : 11) + r || Math.hypot(x - h.green[0], z - h.green[1]) < 14 + r) return 0; for (const [p, q, w, v] of h.b) if (Math.hypot(x - p, z - q) < Math.max(w, v) + 1.5 + r) return 0; for (const [p, q] of h.walk) if (Math.hypot(x - p, z - q) < 2 + r * .6) return 0; }
  if (((x - POND[0]) / (POND[2] + 2 + r)) ** 2 + ((z - POND[1]) / (POND[3] + 4 + r)) ** 2 < 1) return 0; let cut = 0; for (const [x0, z0, x1, z1, id, lv] of KEEP) if (x > x0 - r && x < x1 + r && z > z0 - r && z < z1 + r) { if (!id) return 0; cut ||= [id, lv]; } return cut || 1;
}
// planting: how far a spot is from the holes, the water, the range and the railings; and, by what has been built, from the lawns people use
const off = (x, z, [a, b, c, d]) => Math.max(a - x, x - c, b - z, z - d), seg = (x, z, a, b, c, d) => { const L = (c - a) ** 2 + (d - b) ** 2, t = cl(((x - a) * (c - a) + (z - b) * (d - b)) / L); return [Math.hypot(x - a - (c - a) * t, z - b - (d - b) * t), t]; };
function openCity(x, z) {
  let m = Math.min(-off(x, z, BLOCK) - 3.5, off(x, z, [-49, -14, 49, 175])); for (const h of LINKS) { const far = Math.max(h.x0 - x, x - h.x1, h.z0 - z, z - h.z1) - 20; if (far > m) continue; const [d, , t] = along(h, x, z); for (const q of h.walk) m = Math.min(m, Math.hypot(x - q[0], z - q[1]) - 2.2); m = Math.min(m, d - (t < .15 ? 6.5 : 11.5), Math.hypot(x - h.green[0], z - h.green[1]) - Math.max(...h.g) - 5.5); for (const b of h.b) m = Math.min(m, Math.hypot(x - b[0], z - b[1]) - Math.max(b[2], b[3]) - 1.5); if (m < 0) return m; }
  const c = Math.cos(POND[4]), s = Math.sin(POND[4]), X = (x - POND[0]) * c + (z - POND[1]) * s, Z = (z - POND[1]) * c - (x - POND[0]) * s; return Math.min(m, (Math.hypot(X / (POND[2] + 1.6), Z / (POND[3] + 1.6)) - 1) * 13);
}
let UP = {}, GR = null; const USED = [[() => 1, [-152, -89, -56, -34]], [u => u.park > 2, [-197, -89, -150, -33]], [u => u.park > 3, [-58, -94, 31, -38]], [u => u.park > 1, [-152, -94, -56, -86]], [() => 1, [-114, -103, -94, -86]], [u => u.park > 6, [-134, -104, -114, -86]], [u => u.screen, [-183, -8, -147, 22]], [u => u.junior, [-77, 14, -52, 43]], [u => u.hall, [56, -6, 106, 32]]], GREEN = ['putt', 'chip'];
PLANTS.rules.city = { seed: 31, trees: [3, 8, 3, 0, 3], open: openCity, shut: (x, z) => { GR ||= greens(); let m = 9; for (const [f, b] of USED) if (f(UP)) m = Math.min(m, off(x, z, b)); GREEN.forEach((k, i) => { if (UP[k]) m = Math.min(m, off(x, z, GR[i])); }); return m; }, grounds: [[[-202, -100, 112, 66], 1.55, VILLAGE], [[-202, 66, -49, 202], 2.3, WOODS], [[-49, 175, 49, 202], 2.3, WOODS], [[49, 66, 206, 202], 2.3, WOODS], [[112, -100, 206, 66], 2.3, WOODS]] };
// ---------- opening the place for the first time
export const loadCity = () => CITY.ready || (CITY.ready = (async () => {
  await Promise.all(['city', 'town', 'fill'].map(n => loadSet(n).catch(() => loadSet(n)))); CITY.group.clear(); links();
  const g = new THREE.PlaneGeometry(2600, 2400, 26, 24).rotateX(-PI / 2), M = new THREE.Mesh(g, paint(new THREE.MeshStandardMaterial({ roughness: 1, metalness: 0 }))); M.receiveShadow = true; M.frustumCulled = false; CITY.group.add(M);
  blocks(CITY.group); streets(CITY.group); CITY.trees = groves(free).filter(([, x, z, s]) => offWays(x, z, 'city') > 1.2 + 3.3 * s); fillers(CITY.group);
})().catch(e => { CITY.ready = null; throw e; }));
export function atCity(on) { CITY.group.visible = on; U.uBow.value = on ? BOW : 0; if (!on) return; fitOpen(); setHeight(() => 0); U.uLiv.value = 2; U.uZv.value.set(-160, 96, -52, 24); U.uZp.value.set(-150, -58, -84, -40); }
export function cityground(u, S) { UP = u; pave(u, S.coaches.length); }
// ---------- where things are, and how close to look
export const INTOWN = { garden: [0, -16, 78], gate: [-104, -92, 90], picker: [-30, 30, 96], fire: [-51, 10, 62], lights: [38, 20, 180], skybar: [-26, 4, 62], holes: [150, 0, 330], junk: [0, 84, 170], targets: [0, 84, 170], field: [0, 70, 180], turf: [140, -30, 220], trucks: [-80, -19, 62], screen: [-165, -4, 74], hall: [76, 14, 92], stay: [72, -68, 120], metro: [21, -94, 58], mini: [-88, 36, 88], land: [0, 40, 400] };
// what people aim at out on the range, in the order it arrives: model, x, z, turn, how wide it is, how high a ball can hit it
export const JUNK = [['taxi', -3, 57, .7, 3, 1.4, 1], ['van', 26, 102, -.9, 3, 2, 2], ['icecream', -28, 82, 2.3, 3, 3, 2], ['decker', 2, 138, 1.25, 5, 3.4, 3], ['piano', -37, 128, PI, 3, 6, 4, -28, 128]], junkAt = u => JUNK.filter(j => j[6] <= (u.junk || 0)).map(j => [j[7] ?? j[1], j[8] ?? j[2], j[4], j[5], j[0]]);
export const TRUCKS = [[-71.5, -25.6], [-80.5, -25.6], [-89.5, -25.6]], SCREEN = [-165, -15], HALL = [76, 12], STAY = [72, -78], METRO = [21, -98], LAWN = [-165, 3];
const IRON = '#1a1d22', GOLD = '#f0dfb0';
// ---------- everything the club itself puts up. p puts a model down, at true coordinates
export function downtown(S, u, p, hit, lamp, L, V) {
  const g = u.garden || 0, sign = (k, t, w, h, x, y, z, W, H, r, o = {}) => L && L.quad(L.text(k, t, w, h, { size: .82, col: GOLD, ...o }), x, y, z, W, H, r);
  // the range: tall nets down both sides and across the end, because there are windows on the other side of the road
  for (const s of [-1, 1]) { for (let i = 0; i < 9; i++) p('citypole', s * 46.4, 0, 20 + i * 19, 0); for (let i = 0; i < 16; i++) for (const y of [.2, 13.5]) p('netspan', s * 46.4, y, 29.5 + i * 9.5, PI / 2, [9.5, 13.3, 1]); for (const y of [.2, 13.5]) p('netspan', s > 0 ? 41.9 : -46.4, y, 20, 0, [4.5, 13.3, 1]); }
  for (let i = 1; i < 5; i++) p('citypole', -46.4 + 18.56 * i, 0, 172); for (let i = 0; i < 10; i++) for (const y of [.2, 13.5]) p('netspan', -46.4 + 9.28 * i, y, 172, 0, [9.28, 13.3, 1]);
  if (u.targets > 2) TARGETS.forEach(([x, z, r], i) => { p('ringdish', x + [9, -12, 14, -14][i], 0, z + [3, 4, 2, 5][i], [.15, -.1, .2, -.15][i]); });
  if (u.lights) { for (const s of [-1, 1]) for (const z of [26, 77, 134]) p('citylight', s * 47.8, 0, z, -s * PI / 2.3); hit('lights', 47.8, 26, 2.5); for (const z of [22, 50, 80, 110, 142]) for (const x of [-26, 0, 26]) if (Math.abs(x) < 20 || z > 22) lamp(x, z, 26); }
  for (const [k, x, z, r, , , lv] of JUNK) if (u.junk >= lv) { p(k, x, 0, z, r, k === 'taxi' || k === 'van' ? 1.25 : k === 'piano' ? 1 : 1.15); hit('junk', k === 'piano' ? x + 5 : x, z, k === 'piano' ? 7 : 4.5); if (u.lights) lamp(k === 'piano' ? x + 9 : x, z, 9, .8); }
  if (u.picker > 2) { p('dock', -43, 0, 24.6, 0); hit('picker', -43, 24.6, 3); }
  // the yard with the food trucks
  for (let i = 0; i < (u.trucks || 0); i++) { const [x, z] = TRUCKS[i]; p('truck' + (i + 1), x, 0, z); hit('trucks', x, z + 1, 4); lamp(x, z + 3.4, 5, .8); } if (u.trucks > 1) { p('stringpost', -80.5, 0, -17.6, PI / 2); for (const a of [-7, 0, 7]) lamp(-80.5 + a, -17, 7); }
  // the lawn and the big screen
  if (u.screen) { const [x, z] = SCREEN; p('bigscreen', x, 0, z); p('rugs', LAWN[0], 0, LAWN[1]); hit('screen', x, z + 3, 8); hit('screen', ...LAWN, 7); lamp(x, z + 9, 15, .8); if (u.screen > 1) { p('citystage', x, 0, z); lamp(x, z + 4, 9, 1); } for (const s of [-1, 1]) { p('lamp', x + s * 15.6, 0, z + 9); lamp(x + s * 15.6, z + 9, 6); if (u.screen > 2) p('stringpost', x + s * 9.5, 0, z + 20, 0, [.6, 1.15, .8]); } if (L) V.screen = [x, 7.2, z + .32]; }
  // mini golf with a skyline
  if (u.mini) { const x = MINI[0] - 145.5, z = MINI[1] + 2; p('sky1', x, 0, z); p(u.mini > 1 ? 'sky2' : 'skyend', x, 0, z); if (u.mini > 2) p('sky3', x, 0, z); for (const a of u.mini > 1 ? [-17, 0, 17] : [-17, -4]) hit('mini', x, z + a, 9); lamp(x + 5.9, z - 27, 5); for (const a of u.mini > 1 ? [-21, -7, 7, 21] : [-21, -7]) for (const b of [-8.3, 0, 8.3]) lamp(x + b, z + a, 7, u.mini > 2 ? .9 : .5); sign('sk', 'Skyline Mini Golf', 420, 54, x + 5.9, 2.65, z - 27.67, 2.5, .33, 0, { col: '#3a2410' }); }
  // the food hall
  if (u.hall) { const [x, z] = HALL; p('hall1', x, 0, z); p('hallglass', x, 0, z); if (u.hall > 1) p('hall2', x, 0, z); if (u.hall > 2) p('hall3', x, 0, z); hit('hall', x, z, 12); hit('hall', x - 10, z, 9); hit('hall', x + 11, z, 9); sign('fh', 'The Foundry', 420, 64, x, 4.6, z + 11.68, 4.6, .34, 0, { col: '#3a2410' }); for (const a of [-11, -4, 4, 11]) lamp(x + a, z + 12.6, 6); for (const a of [-9, 0, 9]) lamp(x + a, z, 10, .7); if (u.hall > 1) { lamp(x + 20.5, z + 11, 7); sign('br2', 'Brewery', 260, 64, x + 20.5, 6.3, z + 8.16, 4.4, 1.05, 0); } }
  // the hotel
  if (u.stay) { const [x, z] = STAY; p('stay1', x, 0, z); if (u.stay < 2) p('stay1top', x, 0, z); if (u.stay > 1) { p('stay2', x, 0, z); if (u.stay < 3) p('stay2top', x, 0, z); } if (u.stay > 2) p('stay3', x, 0, z); hit('stay', x, z, 12); hit('stay', x - 9, z + 3, 10); hit('stay', x + 9, z + 3, 10); lamp(x, z + 13, 8); for (const s of [-1, 1]) lamp(x + s * 10, z + 11.4, 7, .7); sign('ht', `The ${(S.name || 'Tanner').split(' ')[0]}`, 420, 64, x, 4.22, z + 14.92, 4.6, .36, 0); }
  if (u.hall) { p('chess', 124, 0, 15, .3); for (const a of [-1, 1]) { p('lamp', 124 + a * 6.4, 0, 15 + a * 2.6); lamp(124 + a * 6.4, 15 + a * 2.6, 6); } }
  p('rowboats', -105.9, 0, 102.9, -.45); for (const a of [-2.5, -2.05, -1.1, -.7]) { const q = .45, X = Math.cos(a) * 22.6, Z = Math.sin(a) * 14.6; p('lowrail', POND[0] + X * Math.cos(q) - Z * Math.sin(q), 0, POND[1] + X * Math.sin(q) + Z * Math.cos(q), -q - Math.atan2(Math.cos(a) * 14.6, -Math.sin(a) * 22.6)); }
  // the metro
  if (u.metro) { const [x, z] = METRO; p('metro1', x, 0, z); if (u.metro > 1) { p(u.metro > 2 ? 'metro3' : 'metro2', x, 0, z); p(u.metro > 2 ? 'metroglass3' : 'metroglass2', x, 0, z); } hit('metro', x, z, 6); lamp(x - 4, z, 6); lamp(x + 2, z, 6); sign('mt', 'Tanner Street', 300, 58, x - 3.82, 2.5, z, 2.5, .44, -PI / 2, { col: '#1a1d22' }); }
  // the old course, three holes at a time
  const H = 3 * (u.holes || 0); V.greens = LINKS.map(h => h.green); if (u.holes) { p('starter', 101, 0, -13.5); hit('holes', 101, -13, 2.5); sign('st', 'The Old Course', 250, 60, 101, 2.5, -12.36, 1.5, .36, 0, { bg: '#1a1d22' }); }
  for (let i = 0; i < H; i++) { const h = LINKS[i], [tx, tz] = h.tee, c = Math.cos(h.a), s = Math.sin(h.a), sx = tx - s * 4.6 - c, sz = tz + c * 4.6 - s, [gx, gz] = h.green; p('teemark', tx + c * 1.6, 0, tz + s * 1.6, -h.a + PI / 2); p('holesign', sx, 0, sz, 0, 1.7); if (L) L.quad(L.text('h' + i, [String(i + 1), `Par ${h.par} · ${h.yards}`], 128, 90, { size: .92, sub: .5 }), sx, 1.68, sz + .19, 1.16, .82); p('ballwash', sx + 1.6, 0, sz); p('flagstick', gx, 0, gz, .3, 1.35, ['#e8433a', '#f4f1e6', '#f2b33a'][i % 3]); const b = h.b[0]; p('rake', b[0] + b[2] * .5, .02, b[1] + b[2] * .5, i); hit('hole' + i, gx, gz, 9); if (u.turf > 1) for (const q of [-1, 1]) p(q > 0 ? 'bed' : 'bed2', tx - s * q * 5.8 - c * 2.6, 0, tz + c * q * 5.8 - s * 2.6, -h.a, 1.2); if (u.night) { const n = h.par; for (let k = 0; k < n; k++) { const q = Math.round((k + .6) / n * (h.mid.length - 2)), [x, z] = h.mid[q], [x2, z2] = h.mid[q + 1], a = Math.atan2(z2 - z, x2 - x), c = Math.cos(a), s = Math.sin(a), e = -1; /* on the outside, the walk is on the other */ p('flood', x - s * e * 14.5, 0, z + c * e * 14.5, Math.atan2(s * e, -c * e)); lamp(x, z, 28); } } }
  garden(S, u, p, hit, lamp, g);
}
function garden(S, u, p, hit, lamp, g) { // planting, lamps and benches along the promenade and the paths
  const round = (k, x, z, r = 0, s = 1) => { const q = arc(x, z); p(k, q[0], 0, q[1], r + q[2], s); return q; }, post = (x, z) => { p('lamp', x, 0, z); lamp(x, z + 1, 5.5); }; for (const x of [-15.5, 15.5]) round('bench', x, -13.6); p('bench', -106, 0, -8.4); p('bench', 66, 0, -14.2); if (!g) return;
  const bed = g > 1 ? 'bed2' : 'bed'; for (const x of [-28.6, -7.4, 7.4, 28.6]) { const q = round('lamp', x, -16.2); lamp(q[0], q[1] + 1, 5.5); } for (const s of [-1, 1]) for (let i = 0; i < 4; i++) round(bed, s * (14 + i * 2.1), -17); for (const x of [-12.4, 12.4, 23, -23]) round('topiary', x, -17, 0, .85);
  for (const [x, z] of [[-62, -33], [-61, -18], [-84, -8.6], [-109, 0], [-104.4, 16], [-72.6, 16], [26, -46], [26, -66], [30.8, -82], [44, -17.4], [66, -9], [88, -8.8], [-121, -11.4], [-140, -13]]) post(x, z); for (const [x, z, r] of [[-64, -26, 1.4], [-70, -13, .5], [-92, -8.2, .05], [-112, -5.4, .2], [31, -54, PI / 2], [31, -74, PI / 2], [54, -15.4, .1], [76, -14, 0], [94, -14, 0]]) p(bed, x, 0, z, r, 1.1);
  if (u.club) for (const s of [-1, 1]) { for (let i = 0; i < 3; i++) p(bed, s * (8.6 + i * 2.05), 0, -36.2 - i * .2, 0); p('topiary', s * 4, 0, -40); }
  if (g > 1) { p('clock', 31.6, 0, -20); for (const s of [-1, 1]) { round('topiary', s * 31.6, -16.4); for (let i = 0; i < 3; i++) p('planter', s * (11 + i * 3.4), 0, -44.4); } for (const [x, z, r] of [[-79, -9.4, .2], [-100.6, 8, -PI / 2], [26, -56, PI / 2], [72, -14.3, 0]]) p('bench', x, 0, z, r); for (const [x, z] of [[-74, 25.4], [-104.8, 28]]) { p('topiary', x + 2, 0, z); } }
  if (g > 2) { p('fountain', 0, 0, -17.2); hit('garden', 0, -17.2, 3.6); lamp(0, -17.2, 7); for (let i = 0; i < 10; i++) { const a = (i + .5) / 10 * PI * 2; if (Math.abs(Math.sin(a)) < .93) p('bed2', Math.cos(a) * 4.9, 0, -17.2 + Math.sin(a) * 4.9, -a + PI / 2, .8); } p('jet', POND[0], .05, POND[1], 0, 1.3); hit('garden', POND[0], POND[1], 12); } else hit('garden', 0, -17, 3);
}
// ---------- the picture on the big screen: a hole, a ball in the air, and the score
let tv = null; export function screen(G, V, vt) {
  const at = V.screen; if (!at) { if (tv) tv.m.visible = false; return; } if (!tv) { const c = document.createElement('canvas'); c.width = 448; c.height = 252; const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; const m = new THREE.Mesh(new THREE.PlaneGeometry(14.9, 8.38), new THREE.MeshBasicMaterial({ map: t, color: 0xdddddd })); tv = { m, c, t, n: -1 }; G.add(m); } tv.m.visible = true; tv.m.position.set(...at); tv.m.material.color.setScalar(1.05 - .3 * U.uNight.value); const n = Math.floor(vt * 4); if (n === tv.n) return; tv.n = n; const g = tv.c.getContext('2d'), h = Math.floor(vt / 14), q = (vt % 14) / 14, k = h % 4, y0 = 168 - k * 6;
  const sky = g.createLinearGradient(0, 0, 0, y0); sky.addColorStop(0, ['#6fa3c9', '#e8a35e', '#8fb7c9', '#5a7fa8'][k]); sky.addColorStop(1, '#f2e7cc'); g.fillStyle = sky; g.fillRect(0, 0, 448, y0); g.fillStyle = '#2f5a36'; for (let i = 0; i < 24; i++) { const r = 12 + hash(i, k) * 16; g.beginPath(); g.arc(i * 20, y0 - 2, r, 0, 7); g.fill(); } g.fillStyle = '#5f9440'; g.fillRect(0, y0, 448, 90); g.fillStyle = '#7db352'; g.beginPath(); g.ellipse(300, y0 + 34, 96, 20, 0, 0, 7); g.fill(); g.fillStyle = '#e6d6ab'; g.beginPath(); g.ellipse(196, y0 + 40, 30, 8, 0, 0, 7); g.fill();
  g.strokeStyle = '#f6f2e6'; g.lineWidth = 3; g.beginPath(); g.moveTo(312, y0 + 32); g.lineTo(312, y0 - 40); g.stroke(); g.fillStyle = '#d8402f'; g.beginPath(); g.moveTo(313, y0 - 40); g.lineTo(344, y0 - 31); g.lineTo(313, y0 - 22); g.fill(); const u = cl(q * 1.7), bx = t => 40 + 262 * t, by = t => y0 + 46 - 178 * 4 * t * (1 - t) * .8 - 14 * t; g.strokeStyle = '#ffd25a'; g.lineWidth = 4; g.beginPath(); for (let i = 0; i <= 24; i++) { const t = u * i / 24; i ? g.lineTo(bx(t), by(t)) : g.moveTo(bx(t), by(t)); } g.stroke(); g.fillStyle = '#fff'; g.beginPath(); g.arc(bx(u), by(u), 5, 0, 7); g.fill();
  g.fillStyle = 'rgba(20,24,29,.86)'; g.fillRect(0, 212, 448, 40); g.fillStyle = '#f0dfb0'; g.font = '600 22px "Cormorant Garamond", Georgia, serif'; g.textBaseline = 'middle'; g.textAlign = 'left'; g.fillText(`Hole ${1 + h % 9} · Par 3`, 14, 232); g.textAlign = 'right'; g.fillText(u >= 1 ? `${2 + h * 7 % 13} ft to the cup` : `${118 + h * 37 % 70} yards`, 434, 232); tv.t.needsUpdate = true;
}
