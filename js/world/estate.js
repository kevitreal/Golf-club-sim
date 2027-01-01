// The estate: winding lanes round the club, drawn as ribbons over the grass, with signs on the empty lots, houses going up, homes with gardens, and the trees along the verge.
import * as THREE from '../three.js';
import { SETS, U, LIT, put, loadSet } from './models.js'; import { squares } from './far.js';
import { LAND, GU } from './ground.js'; import { land, town, RING } from './townplan.js';
import { along as on, bend, pathLen } from '../sim/places.js'; import { draw, person, frame } from './people.js';
import { LANES, ROWS, FRONT, DEEP, HALF, ISLE, spot, along, claims } from '../sim/lanes.js'; import { PHASES, LOTS, phases } from '../sim/homes.js';
const PI = Math.PI, SKIN = { 1: ['cottA', 'cottB'], 2: ['villaA', 'villaB'], 3: ['manorA', 'manorB'] }, DRIVE = { cottA: 5.3, cottB: -5.6, villaA: -6.6, villaB: 7, manorA: 1.2, manorB: -10.2 }, PAINTC = ['#f2efe6', '#22282c', '#8a1f1b', '#27466b', '#b9bdbd', '#4d5a4a', '#d8cdb2', '#1d3d30'];
export const HOUSES = new THREE.Group(), TURF = new THREE.Group(); HOUSES.add(TURF); let key = '', laid = '', asked = 0;
// the houses are a big download, so they come after the game has started. then(): called once they are here
export const arrive = { then: null }; export const homesReady = () => !!SETS.cottA;
export function fetchHomes() { if (asked) return; asked = 1; loadSet('homes').then(() => { key = ''; arrive.then?.(); }, e => { asked = 0; console.info('Homes will be fetched again', e?.message); setTimeout(fetchHomes, 20000); }); }
const model = (st, v) => SKIN[st][v], at = (l, x, z) => { const c = Math.cos(l.ry), s = Math.sin(l.ry); return [l.x + x * c + z * s, 0, l.z - x * s + z * c]; }; // a point in front of (z>0) or behind a house
const face = (li, g, s) => { const [, , a, b] = along(LANES[li], s); return Math.atan2(b * g, -a * g); }; // the turn of something that stands across a lot, front to back, at s along the lane
// ---------- the lanes and the lots themselves: flat pieces with everything on them worked out per pixel
const HEAD = `varying vec4 vQ;flat varying vec4 vF;varying vec3 vWp;uniform sampler2D uTurf;uniform float uDry,uNight,uWet,uBow;uniform vec3 uWarm;uniform vec4 uLit,uZv,uZp,uCou,uSel;
float aa(float d,float w){return clamp(d/max(w,.02)+.5,0.,1.);}`, SOIL = `vec2 P=vWp.xz;float fw=max(fwidth(P.x),fwidth(P.y)),e=max(fw,.08),al=0.,sh=1.;vec3 t1=texture2D(uTurf,P*.31).rgb,t2=texture2D(uTurf,P*.043+.3).rgb;float l1=mix(1.,t1.g/.105,clamp(1.2-fw*2.,0.,1.)),l2=t2.g/.105,n0=l2-1.;vec3 c;`, TAIL = `c=mix(c,c*uWarm,sh);c*=mix(1.,.72,uWet);if(uSel.w>0.){float q=uSel.z-distance(P,uSel.xy);c=mix(c,vec3(.85,.66,.28),(aa(q,e)-aa(q-.35-fw,e))*uSel.w);}diffuseColor=vec4(c,al);`;
const LOT = SOIL + `
// vQ: across from the middle, back from the lane, how wide here, how deep. vF: what it is (1 for sale, 2 builders in, 3 lived in, 4 held back), a number of its own
float S0=vF.x,bd=min(vQ.z*.5-abs(vQ.x),min(vQ.y+.1,vQ.w-vQ.y)),d=bd-.35;al=aa(d,e);
if(S0<1.5||S0>3.5){c=mix(vec3(.118,.172,.052),vec3(.132,.186,.058),smoothstep(-.3,.3,sin(vQ.x*1.4)))*(S0>3.5?.9:1.)*mix(1.,l1,.6)*mix(1.,l2,.4);c*=1.+uDry*vec3(.22,.05,-.15);c=mix(c,vec3(.72,.70,.62),(1.-aa(abs(d-.3)-.10,max(fw,.05)))*.85*step(S0,1.5));}
else if(S0<2.5){c=vec3(.235,.150,.085)*(.8+.35*l2)*(.92+.12*l1);al=aa(d-.8+n0*.8,1.2)*.95;sh=.4;}
else{float sw=mod(vF.y,2.)<.5?vQ.x:vQ.y;c=vec3(.074,.176,.046)*(1.+(smoothstep(-.2,.2,sin(sw*2.2))-.5)*.2)*mix(1.,l1,.7)*mix(1.,l2,.35);sh=.6;}
if(al<.01)discard;` + TAIL;
const ROAD = SOIL + `
// vQ: across (right is more), along, then how far to the edge of the road at either end. vF: built or still earth, pavement on the right, on the left, a turning circle at the end
float o=vQ.x,az=abs(o),j=min(vQ.z,vF.w>.5?99.:vQ.w),rd=j<6.&&az<9.6?length(vec2(6.-j,9.6-az))-6.:${HALF}-az,ca=99.;
if(vF.w>.5){ca=length(vec2(vQ.w,o));float r1=min(rd,vQ.w+2.),r2=${ISLE}-ca,h=max(4.-abs(r1-r2),0.)/4.;rd=max(r1,r2)+h*h;rd=min(rd,ca-3.2);}
if(vF.x<.75){c=vec3(.255,.170,.10)*(.8+.35*l2)*(.92+.12*l1);al=aa(rd+n0*.5,.8);sh=.4;}
else{float road=aa(rd,e),off=aa(j-2.9,e),lw=max(fw,.05),ln=0.;
c=vec3(.090,.172,.048)*mix(1.,l1,.7)*mix(1.,l2,.35)*(1.+uDry*vec3(.22,.05,-.15));float rs=ca>14.?${HALF}-az:rd;al=aa(rs+3.1,e)*off;
float pv=min(.62-abs(rs+2.28),j-3.1);if((o>0.?vF.y:vF.z)<.5&&ca>14.)pv=-1.;vec2 fq=fract(P*.62);float js=smoothstep(0.,.04+fw,min(fq.x,1.-fq.x)),pz=aa(pv,e);c*=1.-.2*aa(pv+.2,e)*(1.-pz);c=mix(c,vec3(.45,.42,.35)*(.93+.1*l2)*mix(1.,.8+.2*js,clamp(1.3-fw*4.,0.,1.)),pz);sh=mix(1.,.06,pz);
c*=1.-.22*(aa(rd+.55,e)-aa(rd+.24,e));c=mix(c,vec3(.46,.44,.39),aa(rd+.24,e));al=max(al,aa(rd+.24,e)*aa(j-.3,e));
float wz=max(fw*.9,.07);ln=(1.-aa(az-wz*.5-.02,lw))*step(5.2,j)*step(ca>90.?0.:13.5,ca)*step(.45,fract(vQ.y*.16));
ln=max(ln,(1.-aa(abs(vQ.z-4.7)-.2,lw))*step(.25,-o)*step(-o,3.3));if(vF.w<.5)ln=max(ln,(1.-aa(abs(vQ.w-4.7)-.2,lw))*step(.25,o)*step(o,3.3));
vec3 as=mix(vec3(.072,.074,.078)*(.90+.14*l2)*(.95+.07*l1),vec3(.64,.62,.55),ln*.9);c=mix(c,as,road);al=max(al,road);sh=mix(sh,.05,road);}
if(al<.01)discard;` + TAIL;
function flat(frag, order) {
  const m = new THREE.MeshStandardMaterial({ roughness: 1, metalness: 0, transparent: true, depthWrite: false }); m.onBeforeCompile = s => {
    Object.assign(s.uniforms, U, { uTurf: GU.uTurf, uDry: GU.uDry, uWarm: GU.uWarm, uSel: GU.uSel }); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 q,f;varying vec4 vQ;flat varying vec4 vF;varying vec3 vWp;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvQ=q;vF=f;vWp=position;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\n' + HEAD).replace('#include <map_fragment>', frag).replace('#include <roughnessmap_fragment>', 'float roughnessFactor=mix(.95,.42,uWet*(1.-sh));').replace('#include <lights_fragment_end>', LIT('vWp'));
  }; m.customProgramCacheKey = () => 'estate' + order; const o = new THREE.Mesh(new THREE.BufferGeometry(), m); o.receiveShadow = true; o.frustumCulled = false; o.renderOrder = order - 4; o.userData.own = 1; TURF.add(o); return o;
}
let lawns = null, ways = null; const mesh = (m, P, Q, F, I) => { m.geometry.dispose(); const g = m.geometry = new THREE.BufferGeometry(), A = (a, n) => new THREE.Float32BufferAttribute(a, n); g.setAttribute('position', A(P, 3)); g.setAttribute('normal', A(P.map((_, i) => i % 3 === 1 ? 1 : 0), 3)); g.setAttribute('q', A(Q, 4)); g.setAttribute('f', A(F, 4)); g.setIndex(I); m.visible = I.length > 0; };
const state = (S, n) => { const H = S.homes, bd = S.build.find(b => b.id === 'homes'), up = bd ? bd.l - 1 : -1; return { lane: LANES.map((l, li) => ROWS.some(([a], ph) => a === li && ph < n) ? 1 : ROWS.some(([a], ph) => a === li && ph === up) ? .5 : 0), lot: LOTS.map(l => { const h = H?.L[l.id]; return l.ph >= n ? l.ph === up ? 2 : 0 : !h ? H?.P[l.ph].on === 0 ? 4 : 1 : h.s < 2 ? 2 : 3; }) }; };
function lay(S, n) {
  const T = state(S, n), k = JSON.stringify(T); if (k === laid) return; laid = k; lawns ||= flat(LOT, 0); ways ||= flat(ROAD, 1);
  { const P = [], Q = [], F = [], I = []; LOTS.forEach((l, i) => { const st = T.lot[i]; if (!st) return; const b = P.length / 3, nx = 6, nz = 3; for (let v = 0; v <= nz; v++) { const o = FRONT + DEEP * v / nz, e = [spot(l.lane, l.g, l.s0, o), spot(l.lane, l.g, l.s1, o)], w = Math.hypot(e[1][0] - e[0][0], e[1][1] - e[0][1]); for (let u = 0; u <= nx; u++) { const [x, z] = spot(l.lane, l.g, l.s0 + (l.s1 - l.s0) * u / nx, o); P.push(x, .012, z); Q.push((u / nx - .5) * w, DEEP * v / nz, w, DEEP); F.push(st, l.i, 0, 0); } }
    for (let v = 0; v < nz; v++) for (let u = 0; u < nx; u++) { const a = b + v * (nx + 1) + u, c = a + nx + 1; l.g < 0 ? I.push(a, a + 1, c, a + 1, c + 1, c) : I.push(a, c, a + 1, a + 1, c, c + 1); } }); mesh(lawns, P, Q, F, I); }
  { const P = [], Q = [], F = [], I = []; LANES.forEach((l, li) => { const st = T.lane[li]; if (!st) return; const open = g => ROWS.some(([a, R], ph) => a === li && ph < n && R.some(r => r[0] === g)) ? 1 : 0, f = [st, open(1), open(-1), l.b ? 0 : 1], s0 = l.a - 1, s1 = l.b ? l.len - l.b + 1 : l.len + 13.5, N = Math.ceil((s1 - s0) / 2), b = P.length / 3; for (let i = 0; i <= N; i++) { const s = s0 + (s1 - s0) * i / N, ea = s - l.a, eb = l.b ? l.len - l.b - s : l.len - s, w = ea < 9 || l.b && eb < 9 ? 10.5 : !l.b && eb < 18 ? 13.5 : 6.75, [x, z, tx, tz] = along(l, s), k = Math.max(0, s - l.len); for (const o of [-w, w]) { P.push(x + tx * k - tz * o, .02, z + tz * k + tx * o); Q.push(o, s, ea, eb); F.push(...f); } } for (let i = 0; i < N; i++) { const a = b + i * 2; I.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); } }); mesh(ways, P, Q, F, I); }
}
// where lamps and verge trees stand: at the corners of the lots, so no drive runs into one
const POSTS = ROWS.map(([li, R]) => R.map(([g, , , k]) => ({ li, g, k }))); const edges = (ph, r) => { const { li, g, k } = POSTS[ph][r], L = LOTS.filter(l => l.ph === ph && l.g === g); return [...L.map(l => l.s0), L[k - 1].s1].map((s, i) => ({ li, g, s, i })); };
const LAMPS = ROWS.map(([, R], ph) => R.flatMap((_, r) => edges(ph, r).filter(e => (e.i + (e.g > 0 ? 0 : 1)) % 2 === 0)));
export function estate(S, u, p, L, hit, lamp) {
  const n = phases(u), H = S.homes, bd = S.build.find(b => b.id === 'homes'); if (L) { GU.uHome.value.set(n ? 1 : bd ? .5 : 0, n > 2 || bd && n > 1 ? 1 : 0, n, 0); if (n || bd) lay(S, n); HOUSES.visible = TURF.visible = !!(n || bd); } if (!n || !homesReady()) { if (L) for (const c of HOUSES.children) if (c !== TURF) c.visible = false; return; }
  const seen = new Set(); ROWS.forEach(([li, R], ph) => { if (ph >= n) return; const l = LANES[li]; if (!seen.has(li)) { seen.add(li); // a wall with the name on it either side of the way in
      for (const s of l.b ? [l.a + 8.2, l.len - l.b - 8.2] : [l.a + 8.2]) for (const g of [1, -1]) { const [x, z] = spot(li, g, s, 10.2); p('lanewall', x, 0, z); if (L) L.quad(L.text('ln' + li, l.n, 420, 84, { size: .78, col: '#f0dfb0' }), x, .72, z + .31, 3.7, .72); }
      if (!l.b) { const [x, z] = along(l, l.len); for (let a = 0; a < 8; a++) p('bed', x + Math.cos(a * PI / 4) * 1.9, 0, z + Math.sin(a * PI / 4) * 1.9, -a * PI / 4 + PI / 2, .8); p('topiary', x, 0, z, 0, .8); } }
    for (const e of LAMPS[ph]) { const [x, z] = spot(li, e.g, e.s, 4.55), [a, b] = spot(li, e.g, e.s, 1.4); p('lamp', x, 0, z); lamp(a, b, 7, .5); } });
  for (const l of LOTS) { // the small things, drawn many at a time
    if (l.ph >= n) continue; const h = H?.L[l.id]; if (!L) { const k = model(l.big ? 3 : l.ph === 1 ? 1 : 2, l.i % 2); p(k, l.x, 0, l.z, l.ry); continue; }
    if (!h || h.s < 2) { const [x, , z] = at(l, h ? 8.6 : -6.5, -1.1); p('lotsign', x, 0, z, 0, 1.25); L.quad(h ? L.text('hsS', 'Sold', 190, 110, { size: .8, col: '#8a1f1b' }) : L.text('hsF', 'For Sale', 190, 110, { size: .62, col: '#143d2d' }), x + .175, 1.75, z + .06, 1.9, 1.15); if (!h) for (const s of [l.s0 + .8, l.s1 - .8]) for (const d of [.5, DEEP - .9]) { const q = spot(l.lane, l.g, s, FRONT + d); p('stake', q[0], 0, q[1], s); } }
    else if ((l.id * 7 + S.day) % 5 < 3) { const k = model(h.st, h.v), q = at(l, DRIVE[k] + ((l.id % 2) && h.st > 1 ? 1.3 : 0), k === 'manorA' ? -4.2 : -3.4); p('car' + l.id % 4, q[0], 0, q[2], l.ry + (k === 'manorA' ? 1.2 : l.id % 3 ? PI : 0), 1, PAINTC[(l.id * 5 + 3) % 8]); }
    if (h?.s === 1 && h.d > h.t * .72) { const q = at(l, -1, -12); p('digger', q[0], 0, q[2], l.id); const r = at(l, 7, -15); p('dirt', r[0], 0, r[2], l.id, 1.5); }
  }
  if (!L) return; for (const l of LOTS) if (l.ph < n) { const q = at(l, 0, -12); hit('lot' + l.id, q[0], q[2], 11); }
  const k = JSON.stringify([n, LOTS.map(l => { const h = H.L[l.id]; return !h ? 0 : h.s < 2 ? h.d > h.t * .72 ? 1 : 2 : 10 * h.st + h.v; })]); for (const c of HOUSES.children) c.visible = true; if (k === key) return; key = k; for (const c of HOUSES.children.slice()) if (c !== TURF) { HOUSES.remove(c); c.dispose?.(); }
  const M = {}, set = (k, a) => (M[k] ||= []).push(a); for (const l of LOTS) { const h = H.L[l.id]; if (l.ph >= n || !h) continue; if (h.s < 2) { if (h.d <= h.t * .72) set('hframe', [l.x, 0, l.z, l.ry, h.st > 2 ? 1.3 : h.st > 1 ? 1.12 : 1]); continue; } set(model(h.st, h.v), [l.x, 0, l.z, l.ry]); for (const a of [0, 1]) { if (!a && l.j && H.L[l.id - 1]?.s > 1) continue; const s = a ? l.s1 : l.s0, q = spot(l.lane, l.g, s, FRONT); set('gardenhedge', [q[0], 0, q[1], face(l.lane, l.g, s)]); } }
  for (const k in M) for (const a of squares(M[k], SETS[k].index.count / 3, a => [a[0], a[2]])) HOUSES.add(put(k, a));
}
// trees along the verge and in the gardens: planted in the list before the woods are built, standing once their street is open. Trees in the way stand until then
export function plant() {
  const T = LAND.trees, add = (k, x, z, s, lv) => { const t = [k, x, z, s, 0]; t.on = ['homes', lv]; T.push(t); }, j = (a, b) => { const q = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return q - Math.floor(q); }, C = town();
  { const far = (x, z) => x < -396 || x > 396 || z > 252 || z < -206, G = {}, cell = (x, z) => (x / 7 | 0) + ',' + (z / 7 | 0); for (let i = 0; i < 2600; i++) { const [x, z] = land((j(i, 1) * 2 - 1) * (RING.x - 11), -233 + j(i, 2) * (RING.z + 222)); if (!far(x, z) || Math.abs(x) < 11 && z < 0 || C.taken(x, z) || Math.sin(x * .031 + 1.7) + Math.sin(z * .037 + x * .012) < -.55) continue; if (G[cell(x, z)]) continue; G[cell(x, z)] = 1; T.push([[0, 0, 1, 1, 2, 2, 3, 4, 5, 6][j(i, 3) * 10 | 0], x, z, .72 + .5 * j(i, 4), 0]); } } // the strip between the course and the town
  for (const t of T) if (!t.cut) { const lv = claims(t[1], t[2], 1.4); if (lv) t.cut = ['homes', lv]; }
  ROWS.forEach(([li, R], ph) => R.forEach((_, r) => { for (const e of edges(ph, r)) { const lit = LAMPS[ph].some(a => a.g === e.g && a.i === e.i), [x, z] = spot(li, e.g, e.s + (lit ? 2.6 : 0), 4.65), big = PHASES[ph].big; add(big ? 7 : ph < 4 ? ph % 2 : [0, 1, 3][ph % 3], x, z, (big ? .58 : .34) + .07 * j(e.i, ph), ph + 1); } }));
  for (const l of LOTS) { for (const s of [-1, 1]) { const q = spot(l.lane, l.g, (s < 0 ? l.s0 : l.s1) - s * (2.4 + 1.5 * j(l.id, s)), FRONT + 23.4 + 1.2 * j(s, l.id)); add(j(l.id + 3, s) < .5 ? 3 : 1, q[0], q[1], .42 + .16 * j(l.id, s + 5), l.ph + 1); } if (l.g < 0 || l.ph < 2) for (let i = 0; i < (l.ph < 4 ? 1 : 2); i++) { const q = at(l, -8 + 7 * i + 9 * j(l.id, 2 + i), -DEEP - 2.6 - 1.6 * j(l.id, 4 + i)); if (!claims(q[0], q[2], .6) && !C.taken(q[0], q[2])) add(j(l.id, 9 + i) < .6 ? 5 : 2, q[0], q[2], .62 + .22 * j(l.id, 7 + i), l.ph + 1); } }
}
// ---------- neighbours coming home and driving out, and a few people out for a walk
const TOURS = {}, o = {}, cars = [], WAY = { E: 1, W: -1, N: 1, S: -1 }; let next = 0, folk = null, by = [], look = 0;
const path = (li, g, a, b) => { const A = [], n = Math.max(1, Math.round(Math.abs(b - a) / 3)); for (let i = 0; i <= n; i++) A.push(spot(li, g, a + (b - a) * i / n, 1.8)); return A; }, up = A => A.map(([x, z]) => [x, 0, z]);
function tour(li, f) { // f 1: in at the near end, -1: the other way round. Lanes off the drive end in a circle; the others go back out to the road round the club
  const k = li + '/' + f; if (TOURS[k]) return TOURS[k]; const l = LANES[li]; if (!l.b) { const e = li ? -1 : 1, [cx, cz, tx, tz] = along(l, l.len), ring = []; for (let a = 156; a >= -156; a -= 12) { const c = 6.3 * Math.cos(a * PI / 180), s = 6.3 * Math.sin(a * PI / 180); ring.push([cx + tx * c - tz * s, cz + tz * c + tx * s]); }
    const A = bend([[-2, -240], [-2, -136 + e * 1.8], spot(li, 1, 16, 1.8)], 5), B = up([...path(li, 1, 18, l.len - 10), ...ring, ...path(li, -1, l.len - 10, 10.6)]), F = bend([spot(li, -1, 10.6, 1.8), [2, -136 - e * 1.8], [2, -240]], 5), P = [...A, ...B]; return TOURS[k] = { A: P, F, la: pathLen(P), lf: pathLen(F), c: [pathLen(A) - 14], circle: l.len, gate: 1 }; }
  const main = (q, d) => { const [kk, v] = q, w = WAY[kk], t = v + w * d; return kk === 'E' ? land(RING.x - 2.1, t) : kk === 'W' ? land(-RING.x + 2.1, t) : kk === 'S' ? land(t, RING.z - 2.1) : land(t, -240 + 2.1); }, far = (q, a, b) => { const A = []; for (let i = 0; i <= 10; i++) A.push(main(q, a + (b - a) * i / 10)); return A; }, [qa, qb] = f > 0 ? [l.ga, l.gb] : [l.gb, l.ga], s0 = f > 0 ? l.a + 7 : l.len - l.b - 7, s1 = f > 0 ? l.len - l.b - 7 : l.a + 7;
  const A = [...up(far(qa, -76, -10)), ...bend([main(qa, -9), main(qa, -1.8), spot(li, f, s0, 1.8)], 5)], B = up(path(li, f, s0 + f * 3, s1 - f * 3)), D = [...bend([spot(li, f, s1, 1.8), main(qb, 1.8), main(qb, 9)], 5), ...up(far(qb, 10, 76))], P = [...A, ...B, ...D]; return TOURS[k] = { A: P, la: pathLen(P), c: [pathLen(A) - 6, pathLen([...A, ...B]) + 7], stop: pathLen([...A, ...B]) - .5 };
}
export function traffic(sim, P, C, dt, vt, tgt, dist, sp) {
  const S = sim.S, u = S.up, n = phases(u), k = sim.hsHomes(); if (!n) { cars.length = 0; return; }
  if ((next -= dt) < 0 && k && cars.length < Math.min(6, 2 + k / 12) && !sim.night) {
    const L = LOTS.filter(l => l.ph < n && S.homes.L[l.id]?.s > 1), l = L[Math.random() * L.length | 0]; if (l) { const c = { f: 0, w: -1, c: C[Math.random() * C.length | 0], m: Math.random() * 4 | 0, v: 12, T: tour(l.lane, LANES[l.lane].b && Math.random() < .5 ? -1 : 1), s: 0 }; if (c.T.gate) { if ((sim.carT || 0) < S.t + .4) { const g = sim.gap('carT', S.t); sim.carT += 1.5; c.s = -24 * g; c.v = 24; cars.push(c); next = 9 + Math.random() * 26 / Math.min(2, .5 + k / 8); } } else { cars.push(c); next = 9 + Math.random() * 26 / Math.min(3, .5 + k / 8); } } }
  for (const c of cars) { // slow into the corner, along the lane, wait at the line for a gap
    const T = c.T; if (T.gate) { if (!c.f) { const to = T.la - c.s, v = c.s < T.c[0] - 16 ? 24 : c.s < T.c[0] + 10 ? 9 : Math.abs(c.s - T.c[0] - T.circle - 10) < 24 ? 6.5 : to < 12 ? Math.max(2.5, to * .9) : 11; c.v += (v - c.v) * Math.min(1, dt * 3); c.s += c.v * dt; if (c.s >= T.la) { c.s = T.la; if (c.w < 0) { c.w = .5 + sim.gap('outT', S.t + 1.8); sim.outT += 1.3; } if ((c.w -= dt) <= 0) { c.f = 1; c.s = 0; c.v = 4; } } } else { c.v = Math.min(24, c.v + 9 * dt); c.s += c.v * dt; } }
    else { const to = T.stop - c.s; if (!c.f && to < .6) { if (c.w < 0) c.w = .8; if ((c.w -= dt) <= 0) c.f = 1; c.v = 0; } else { const v = Math.abs(c.s - T.c[0]) < 12 || Math.abs(c.s - T.c[1]) < 9 ? 6.5 : c.s > T.c[0] && c.s < T.c[1] ? 10.5 : 13; c.v += (Math.min(v, to > 0 ? Math.max(1.2, to * .9) : 99) - c.v) * Math.min(1, dt * 3); c.s += c.v * dt; } }
    if (c.s < 0 || c.s > (c.f && T.gate ? T.lf : T.la)) continue; on(c.f && T.gate ? T.F : T.A, c.s, o); P['car' + c.m].add(o.x, 0, o.z, o.r, T.gate ? 1 : Math.max(.01, Math.min(1, c.s / 7, (T.la - c.s) / 7)), c.c);
  } for (let i = cars.length; i--;) { const c = cars[i]; if (c.T.gate ? c.f && c.s > c.T.lf : c.s > c.T.la) cars.splice(i, 1); }
  if (dist > 190 || !k) return; if ((look -= sp ? dt / sp : 1) < 0) { look = .7; by = LANES.map((l, li) => li).filter(li => { const l = LANES[li]; return l.ph < n && tgt.x > l.box[0] - 110 && tgt.x < l.box[2] + 110 && tgt.z > l.box[1] - 90 && tgt.z < l.box[3] + 110 && LOTS.some(q => q.lane === li && S.homes.L[q.id]?.s > 1); }); } if (!by.length) return;
  folk ||= Array.from({ length: 12 }, (_, i) => person(4200 + i * 17, i % 5 === 2 ? { kid: 1 } : {})); // on the pavements, in ones and twos
  const walk = Math.min(6, 1 + Math.ceil(k / 4)); for (let i = 0; i < walk; i++) { const li = by[i % by.length], l = LANES[li], a = l.a + 12, L = l.len - (l.b ? l.b + 12 : 24) - a, s = (vt * (1.15 + .1 * (i % 3)) + i * 97) % (2 * L), f = s < L ? 1 : -1, g = li === 0 && n < 2 || li === 1 && n < 4 ? li ? -1 : 1 : i % 4 < 2 ? 1 : -1, d = a + (f > 0 ? s : 2 * L - s), [, , tx, tz] = along(l, d), r = Math.atan2(tx * f, tz * f); for (let j = 0; j < 1 + (i + 1) % 2; j++) { const [x, z] = spot(li, g, d - j * .2, 5.9 + (j ? .36 : -.3)); draw(folk[i * 2 + j], x, 0, z, r, frame.walk(vt * .62 + folk[i * 2 + j].ph)); } }
}
