// The land: one draped mesh whose shader paints grass, holes, bunkers, water, paths and the range from distance fields.
import * as THREE from '../three.js';
import { U, LIT, loadTex, base, track } from './models.js';
import { WALK, SITE } from '../sim/places.js';
export const LAND = { ready: null, holes: [], trees: [], lakes: [], tour: null, links: [] }, course = () => SITE.id === 'city' ? LAND.links : LAND.holes; // the holes at the club you are at
import { plant } from './estate.js'; import { town, LEAN, TW } from './townplan.js';
const X0 = -360, Z0 = -170, W = 720, D = 400; let HM = null, NX = 0, NZ = 0;
export const GU = { uTown: { value: null }, uTw: { value: 0 }, uA: { value: null }, uB: { value: null }, uC: { value: null }, uPav: { value: null }, uN: { value: null }, uTurf: { value: null }, uWat: { value: null }, uHid: { value: null }, uHole: { value: new Float32Array(18) }, uOwn: { value: new THREE.Vector4(0, 0, 0, 0) }, uField: { value: 0 }, uCourse: { value: 0 }, uPave: { value: 0 }, uPark: { value: 0 }, uValet: { value: 0 }, uKids: { value: 0 }, uPutt: { value: 0 }, uChip: { value: 0 }, uTg: { value: [0, 0, 0, 0].map(() => new THREE.Vector4()) }, uWarm: { value: new THREE.Color(1, 1, 1) }, uDry: { value: 0 }, uSky: { value: new THREE.Color(.4, .55, .7) }, uSel: { value: new THREE.Vector4(0, 0, 0, 0) }, uFw: { value: 0 }, uBk: { value: 0 }, uTe: { value: 0 }, uGr: { value: 0 }, uHome: { value: new THREE.Vector4(0, 0, 0, 0) }, uLot: { value: new Float32Array(27) }, uBack: { value: Array.from({ length: 18 }, () => new THREE.Vector4(0, 0, 1, 0)) } };
export const PADS = [[46, -7, 70, 63], [-65, -50, -46, -21], [-69, 67, -46, 147], [-87, -93, -46, -46], [46, -93, 87, -46], [-25, -113, 4, -97], [2, -172, 208, -103], [208, -172, 230, -124], [-222, -172, -4, -103], [-270, -172, -222, -124]]; // flattened when the land is loaded
const padAt = (x, z) => { let k = 0; for (const [a, b, c, d] of PADS) { const q = Math.hypot(Math.max(a - x, 0, x - c), Math.max(b - z, 0, z - d)); k = Math.max(k, 1 - Math.min(1, q / 7)); } return k * k * (3 - 2 * k); };
let ALT = null; export const setHeight = f => { ALT = f; }; // the other place has a land of its own
// A pool of light that lies on the ground like a cloth: the cells of the ground's own mesh under it, so that no hill cuts through it
export function drape(lamps, tint) {
  const P = [], T = [], K = [], I = []; for (const [x, z, r, b] of lamps) {
    const i0 = Math.floor((x - r - X0) / 3), i1 = Math.ceil((x + r - X0) / 3), j0 = Math.floor((z - r - Z0) / 3), j1 = Math.ceil((z + r - Z0) / 3), n = i1 - i0 + 1, k = P.length / 3, c = tint(r, b);
    for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) { const X = X0 + i * 3, Z = Z0 + j * 3; P.push(X, height(X, Z) + .1, Z); T.push(.5 + (X - x) / r / 2, .5 + (Z - z) / r / 2); K.push(...c); }
    for (let j = 0; j < j1 - j0; j++) for (let i = 0; i < n - 1; i++) { const a = k + j * n + i; if (Math.hypot(X0 + (i0 + i + .5) * 3 - x, Z0 + (j0 + j + .5) * 3 - z) < r + 2.2) I.push(a, a + n, a + 1, a + 1, a + n, a + n + 1); }
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(T, 2)); g.setAttribute('color', new THREE.Float32BufferAttribute(K, 3)); g.setIndex(I); return g;
}
export function height(x, z) { if (ALT) return ALT(x, z); if (!HM) return 0; const u = Math.min(NX - 1.001, Math.max(0, (x - X0) / 2)), v = Math.min(NZ - 1.001, Math.max(0, (z - Z0) / 2)), i = u | 0, j = v | 0, a = u - i, b = v - j, k = j * NX + i; return ((HM[k] * (1 - a) + HM[k + 1] * a) * (1 - b) + (HM[k + NX] * (1 - a) + HM[k + NX + 1] * a) * b) * 9 / 32767; }
const b64 = s => { if (Uint8Array.fromBase64) return Uint8Array.fromBase64(s); const t = atob(s), u = new Uint8Array(t.length); for (let i = 0; i < u.length; i++) u[i] = t.charCodeAt(i); return u; };
// ---------- garden paths and courts: a small picture of how far each spot is from the edge of the paving, redrawn when something new is built
const PW = 640, PH = 840, PD = new Uint8Array(PW * PH); let pkey = ''; const ptex = new THREE.DataTexture(PD, PW, PH, THREE.RedFormat); ptex.magFilter = ptex.minFilter = THREE.LinearFilter; ptex.unpackAlignment = 1; GU.uPav.value = ptex;
export const curve = P => { const o = []; for (let i = 0; i < P.length - 1; i++) { const a = P[i - 1] || P[i], b = P[i], c = P[i + 1], d = P[i + 2] || c; for (let k = 0; k < 6; k++) { const t = k / 6, f = j => .5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t * t * t); o.push([f(0), f(1)]); } } o.push(P[P.length - 1]); return o; };
export function pave(u, coaches) {
  const B = [[-31, 31, -12.4, -8, .5], [-3, 3, -24, -12, .3], [-36, 36, -15.6, -12.2, 1], [-4, 4, -47, -39, .5], [-30, -26, -46, -13, .5], [26, 30, -46, -13, .5]], E = [[0, -17.5, 5.6, 5.6]], C = []; const west = u.grill || u.bar || u.putt || u.chip, pk = u.park || 0; if (u.bays > 5 || u.floor) B.push([22, u.bays > 5 ? 38.5 : 29, -12.6, -8.4, .6]); if (u.bays > 6 || u.floor > 1) B.push([u.bays > 6 ? -36 : -29, -22, -12.6, -8.4, .6]); for (const s of pk > 2 ? [-1, 1] : []) if (s < 0 || pk > 3) C.push([curve([[s * 36.6, -45.2], [s * 39, -46], [s * 44, -48.4], ...(s > 0 && pk > 4 ? [[49.5, -49.7], [54, -50.6]] : [[s * 48.6, -49.6], [s * 50.4, -52.8]])]), .95]); if (pk > 6) B.push([-13.4, -2.5, -47.5, -41.5, .8]);
  if (west) B.push([-48, -30, -15.6, -12.2, 1]); if (u.grill) B.push([-50, -33.5, -23.5, -13, 1.2]); if (u.bar) B.push([-61, -50.5, -19, -10.5, 2]); if (u.putt || u.chip) C.push([curve(u.chip ? WALK : WALK.slice(0, 9)), .95]); else if (u.bar) C.push([curve(WALK.slice(0, 3)), 1.2]);
  if (u.shop) B.push([28, 42.5, -23.4, -13, 1]); if (u.lesson || coaches) B.push([30, 44, -15.6, -12.2, 1], [36.6, 46.5, -8.6, -.2, .6], [38, 43.6, -15, -7, .6]); if (u.fire) E.push([-41.6, -4.6, 5.1, 5.9]); if (u.fire && !west) B.push([-44, -30, -15.6, -12.2, 1]); if (u.fire) B.push([-39.5, -35.5, -13.5, -8.5, .8]);
  if (u.junior || u.mini) { if (u.holes > 2) C.push([curve([[70, 11.5], [69, 5], [68.6, -3], [66, -9], [60, -10]]), 1.1]); C.push([curve([[36, -13.9], [44, -13.6], [48, -10.6], [49.3, -6], [49.1, 0], [50.4, 4.8], ...(u.mini ? [[55, 6.9], [61.4, 7.4]] : [])]), .95]); if (u.mini) C.push([[[61.5, 6.4], [61.9, 7.6]], .8]); }
  if (u.repair) B.push([41, 47.5, -23, -12.4, .8]); if (u.spa) B.push([-51.6, -48, -30.5, -14, .8]); if (u.spa > 1) { E.push([-56, -45.5, 3.9, 3.9]); C.push([curve([[-49.8, -29], [-48.6, -36], [-50, -42.5], [-54, -45]]), .9]); } if (u.lounge) { B.push([27, 50, -36.2, -33.6, .8]); if (u.lounge > 1) B.push([48, 57.6, -37.9, -35, .8]); }
  if (u.stay) C.push([curve([[-51.2, 44], [-50.8, 54], [-54.6, 66], [-55, 78], [-54.6, 92], ...(u.stay > 1 ? [[-55, 106], [-54.8, 122]] : []), ...(u.stay > 2 ? [[-52, 134], [-55, 143.5], [-60, 144]] : [])]), .95]);
  if (u.carts || u.holes) B.push([34, 60, -15.6, -12.2, 1], [46, 60, -26, -11, 1.5], [54, 61, -14, -4, 1.5]);
  B.push(...(u.more || [])); const k = JSON.stringify([B, E, C.map(c => [c[0].length, c[1]])]); PAVED.at = reader(PD, PW, PH, -80, -60); if (k === pkey) return; pkey = k; distances(PD, PW, PH, -80, -60, B, E, C); ptex.needsUpdate = true;
}
export const PAVED = { at: () => -4 }, reader = (PD, PW, PH, X0, Z0) => (x, z) => { const i = Math.round((x - X0) * 4 - .5), j = Math.round((z - Z0) * 4 - .5); return i < 0 || j < 0 || i >= PW || j >= PH ? -4 : (PD[j * PW + i] / 255 - .5) * 8; }; // metres inside the paving at a spot, below nought outside it, never less than -4
// fills a picture, four dots to the metre, with the distance to the edge of boxes [x0, x1, z0, z1, rounding], ovals [x, z, a, b] and paths [points, half width]
export function distances(PD, PW, PH, X0, Z0, B, E, C) {
  const D = new Float32Array(PW * PH).fill(-4), put = (x0, x1, z0, z1, f) => { for (let j = Math.max(0, Math.floor((z0 - Z0 - 4) * 4)); j < Math.min(PH, (z1 - Z0 + 4) * 4); j++) for (let i = Math.max(0, Math.floor((x0 - X0 - 4) * 4)); i < Math.min(PW, (x1 - X0 + 4) * 4); i++) { const d = f((i + .5) / 4 + X0, (j + .5) / 4 + Z0), q = j * PW + i; if (d > D[q]) D[q] = d; } };
  for (const [x0, x1, z0, z1, r] of B) { const X = (x0 + x1) / 2, Z = (z0 + z1) / 2, w = (x1 - x0) / 2 - r, h = (z1 - z0) / 2 - r; put(x0, x1, z0, z1, (x, z) => { const a = Math.abs(x - X) - w, b = Math.abs(z - Z) - h; return r - Math.hypot(Math.max(a, 0), Math.max(b, 0)) - Math.min(Math.max(a, b), 0); }); }
  for (const [X, Z, a, b] of E) put(X - a, X + a, Z - b, Z + b, (x, z) => (1 - Math.hypot((x - X) / a, (z - Z) / b)) * Math.min(a, b));
  for (const [L, w] of C) for (let i = 1; i < L.length; i++) { const [ax, az] = L[i - 1], [bx, bz] = L[i], dx = bx - ax, dz = bz - az, n = dx * dx + dz * dz || 1; put(Math.min(ax, bx) - w, Math.max(ax, bx) + w, Math.min(az, bz) - w, Math.max(az, bz) + w, (x, z) => { const t = Math.min(1, Math.max(0, ((x - ax) * dx + (z - az) * dz) / n)); return w - Math.hypot(ax + dx * t - x, az + dz * t - z); }); }
  for (let i = 0; i < D.length; i++) PD[i] = Math.max(0, Math.min(255, Math.round((D[i] / 8 + .5) * 255)));
}
export const TARGETS = [[-15, 40, 5.5, 50], [13, 76, 7, 100], [-10, 113, 8, 150], [17, 150, 8.5, 200]]; // x, z, radius, yards on the board
export const FRAG = `
uniform sampler2D uA,uB,uC,uPav,uN,uTurf,uWat,uHid;uniform float uHole[18];uniform vec4 uHome;uniform float uLot[27];uniform vec4 uBack[18];uniform float uFw,uBk,uTe,uGr;uniform vec4 uOwn;uniform float uKids,uField,uCourse,uPave,uPark,uValet,uPutt,uChip,uDry,uNight,uWet,uTime;uniform vec4 uTg[4];uniform vec3 uWarm,uSky;uniform vec4 uSel;varying vec3 vWp;float gW,gS,gR;
float sdf(float v){return (v-.5)*16.;}
float aa(float d,float w){return clamp(d/max(w,.02)+.5,0.,1.);}
float ell(vec2 p,vec2 c,vec2 r,float t){p-=c;float s=sin(t),k=cos(t);p=vec2(p.x*k+p.y*s,-p.x*s+p.y*k);return (1.-length(p/r))*min(r.x,r.y);}
float bx(vec2 p,vec4 b,float r){vec2 c=(b.xy+b.zw)*.5,h=(b.zw-b.xy)*.5,q=abs(p-c)-h+r;return -(length(max(q,0.))+min(max(q.x,q.y),0.)-r);}
float padK(vec2 p){float k=0.;${PADS.map(([a, b, c, d]) => `k=max(k,1.-clamp(length(max(max(vec2(${a}.,${b}.)-p,p-vec2(${c}.,${d}.)),0.))/7.,0.,1.));`).join('')}return k*k*(3.-2.*k);}
float hsh(vec2 p){return fract(sin(dot(p,vec2(41.3,289.1)))*43758.5);}`;
export const MAIN = `
vec2 P=vWp.xz,uv=(P-vec2(${X0}.,${Z0}.))/vec2(${W}.,${D}.);uv.y=1.-uv.y;float inM=step(0.,uv.x)*step(uv.x,1.)*step(0.,uv.y)*step(uv.y,1.);float fw=max(fwidth(P.x),fwidth(P.y));float e=max(fw,.10);
vec3 A=texture2D(uA,uv).rgb,B=texture2D(uB,uv).rgb,C=texture2D(uC,uv).rgb,N=texture2D(uN,uv).rgb;if(inM<.5){A=vec3(0.);B=vec3(0.);C=vec3(0.);N=vec3(.5);}
float n0=sdf(N.b)/3.2;vec3 t1=texture2D(uTurf,P*.31).rgb,t2=texture2D(uTurf,P*.043+.3).rgb,t3=texture2D(uTurf,P*.0091+.7).rgb;float l1=t1.g/.105,l2=t2.g/.105,l3=t3.g/.105;float tx=mix(1.,l1,clamp(1.2-fw*2.2,.25,1.)*.85)*mix(1.,l2,.55)*mix(1.,l3,.5);
vec2 hu=(P-vec2(${X0}.,${Z0}.))/vec2(${W}.,${D}.);int hi=int(texture2D(uHid,hu).r*255.+.5);float built=inM>.5?uHole[min(hi,17)]:0.;
float vill=smoothstep(-6.,3.,bx(P,vec4(-76.,-92.,68.,196.),10.)),own=max(vill,P.x>0.?uOwn.x:uOwn.y);float mk=smoothstep(.55,1.,built),dig=smoothstep(.02,.2,built)*(1.-mk);
// rough and meadow
vec3 rough=mix(vec3(.118,.150,.042),vec3(.105,.168,.050),clamp(n0*.5+.5,0.,1.)),meadow=mix(vec3(.235,.205,.088),vec3(.150,.165,.060),clamp(n0*.8+.5+l3*.2-.2,0.,1.));
vec3 c=mix(meadow,rough,own*(P.x>0.?1.:1.)*(.55+.45*max(vill,mk)));c*=mix(vec3(1.),vec3(1.32,1.10,.72),uDry*(1.-.5*mk));gR=.95;gW=0.;gS=1.;
float str=0.,sh=1.;
// hole stripes run along play, alternate every 5 m
float fd=sdf(A.r),gd=sdf(A.g),sd=sdf(A.b),td=sdf(B.b),wd=sdf(B.r),pd=sdf(B.g);
if(uBk>2.5){sd=max(sd,sdf(C.r));if(uBk>5.5)sd=max(sd,sdf(C.g));}if(uTe>1.5){td=max(td,sdf(C.b));if(uTe>3.5){vec4 T=uBack[min(hi,17)];vec2 q=P-T.xy;q=abs(vec2(q.x*T.z+q.y*T.w,-q.x*T.w+q.y*T.z));if(max(q.x,q.y)<9.)td=max(td,bx(q,vec4(-3.4,-2.5,3.4,2.5),.6));}}if(uFw>2.5)fd+=1.1+n0*.45;if(uGr>2.5)gd+=.55;
float sq=uCourse;vec2 dp=vec2(P.x+P.y,P.x-P.y)*.7071;float st1=smoothstep(-.35-e*.2,.35+e*.2,sin(dp.x*.72)),st2=smoothstep(-.35,.35,sin(dp.y*.72));float stripe=mix(st1,abs(st1-st2),step(2.5,sq));float amp=.16+.09*sq;if(uFw>1.5){float w=e*.25;float a1=smoothstep(-.18-w,.18+w,sin(dp.x*.62)),b1=smoothstep(-.18-w,.18+w,sin(dp.y*.62));stripe=uFw>3.5?abs(a1-b1):a1;amp=.34;if(uFw>4.5){float a2=smoothstep(-.15-w*1.6,.15+w*1.6,sin(dp.x*1.05)),b2=smoothstep(-.15-w*1.6,.15+w*1.6,sin(dp.y*1.05));stripe=abs(a2-b2)*.72+(.5-abs(a1-.5))*.28;amp=.38;}if(uFw>5.5){float cb=smoothstep(-.2-w*2.,.2+w*2.,sin(fd*2.35));stripe=mix(cb,stripe,smoothstep(3.4,4.1,fd));amp=.40;}}
vec3 fair=mix(mix(vec3(.108,.182,.044),vec3(.075,.180,.046),min(1.,sq*.5)),vec3(.062,.176,.050),max(0.,sq-2.)),first=mix(vec3(.100,.165,.042),vec3(.088,.170,.044),min(1.,sq));
fair=mix(fair,vec3(.070,.186,.046),min(1.,uFw*.5)*.8);fair=mix(fair,vec3(.060,.186,.058),clamp(uFw-3.,0.,1.)*.75);fair*=1.+(stripe-.5)*amp;
float fr=uFw>2.5?3.:1.6,f1=aa(fd+fr,e+.35)*mk,f2=aa(fd,e)*mk;if(uFw>.5)first=mix(first,vec3(.084,.168,.046),.7);c=mix(c,first,f1*(uFw>2.5?.95:.8));if(uFw>2.5)c*=1.-.16*(f1-f2)*step(.5,fract((fd+3.)*.66));c=mix(c,fair,f2);sh=mix(sh,.55,f2);
float tt=aa(td,e)*mk;float tw=smoothstep(-.2,.2,sin(P.x*3.));if(uTe>4.5)tw=abs(smoothstep(-.25,.25,sin(dp.x*4.2))-smoothstep(-.25,.25,sin(dp.y*4.2)));if(uTe>.5)c*=1.-.30*(aa(td+.5,e+.3)*mk-tt);c=mix(c,mix(vec3(.080,.200,.052),vec3(.100,.236,.072),min(1.,uTe*.25))*(1.+(tw-.5)*(uTe>4.5?.26:.12)),tt);sh=mix(sh,.35,tt);
float col=aa(gd+1.1,e)*mk,gg=aa(gd,e)*mk;vec3 grn=mix(vec3(.128,.232,.066),vec3(.112,.252,.082),min(1.,sq*.5));float gst=smoothstep(-.2,.2,sin(dp.x*2.6));if(uGr>.5){float g1=smoothstep(-.2,.2,sin(dp.x*3.1)),g2=smoothstep(-.2,.2,sin(dp.y*3.1));gst=uGr>5.5?abs(g1-g2):uGr>2.5?g1*.7+g2*.3:g1;grn=mix(grn,uGr>3.5?vec3(.104,.272,.100):vec3(.116,.262,.084),.8);}grn*=1.+(gst-.5)*(.07+.03*sq+(uGr>.5?.05:0.));if(uGr>4.5)grn*=1.+.10*sin(P.x*.52+n0*2.)*sin(P.y*.47+1.);if(uGr>1.5){float r2=aa(gd+2.5,e)*mk;c=mix(c,fair*.92,r2);c*=1.-.20*(r2-col);}c=mix(c,fair*1.08,col);c=mix(c,grn,gg);sh=mix(sh,.12,gg);
// range field
float rf=bx(P,vec4(-45.6,0.,45.6,175.),2.),rin=aa(rf,e);float wear=smoothstep(22.,0.,P.y);float patchy=smoothstep(.72,1.72,l3*.92+l2*.26+n0*.14+wear*.42);
vec3 r0=mix(vec3(.112,.160,.044),vec3(.226,.196,.086),patchy)*(1.+(smoothstep(-.3,.3,sin(P.x*1.0472))-.5)*.07),r1=mix(vec3(.098,.172,.044),vec3(.150,.176,.058),patchy*.35),r2=vec3(.070,.178,.046)*(1.+(smoothstep(-.12-e*.1,.12+e*.1,sin(P.x*1.0472))-.5)*.30);
vec3 rc=mix(mix(r0,r1,clamp(uField,0.,1.)),r2,clamp(uField-1.,0.,1.));c=mix(c,rc,rin);sh=mix(sh,mix(1.,.55,clamp(uField-1.,0.,1.)),rin);
for(int i=0;i<4;i++){vec4 T=uTg[i];if(T.w>0.&&distance(P,T.xy)<T.z*2.6){float a=atan(P.y-T.y,P.x-T.x),r=T.z*(1.+.07*sin(a*3.+T.x)+.04*sin(a*5.+T.y)),q=r-distance(P,T.xy);c=mix(c,vec3(.082,.186,.05),aa(q+1.3,e));vec3 g3=vec3(.128,.245,.075)*(1.+(smoothstep(-.2,.2,sin(P.x*2.4))-.5)*.08);c=mix(c,g3,aa(q,e));sh=mix(sh,.15,aa(q,e));
float b=max(ell(P,T.xy+vec2(-T.z*1.22,-T.z*.62),vec2(2.9,1.7),.7),ell(P,T.xy+vec2(T.z*1.18,-T.z*.75),vec2(2.4,1.6),-.6));float bb=aa(b+.02*l1,e);c=mix(c,vec3(.60,.52,.37)*(.94+.08*l1),bb);sh=mix(sh,.2,bb);c*=1.-.35*aa(b+.22,e)*(1.-bb);}}
//@pract
// practice greens beside the bays
if(P.x<-44.&&P.x>-76.&&P.y>-2.&&P.y<62.){float a=atan(P.y-19.,P.x+62.);float p0=mix(ell(P,vec2(-61.,17.),vec2(8.,7.),0.),max(max(ell(P,vec2(-61.,14.),vec2(9.5,7.),0.),ell(P,vec2(-62.,23.),vec2(7.5,7.),.2)),ell(P,vec2(-60.,19.),vec2(8.,9.),0.)),step(1.5,uPutt))+.35*sin(a*4.);if(uPutt>.5){c=mix(c,vec3(.080,.185,.05),aa(p0+1.3,e));c=mix(c,vec3(.118,.248,.078)*(1.+(smoothstep(-.2,.2,sin(dp.x*2.6))-.5)*.10),aa(p0,e));sh=mix(sh,.12,aa(p0,e));}
if(uChip>.5){float g=ell(P,vec2(-62.,48.),vec2(8.,7.),.3)+.3*sin(atan(P.y-48.,P.x+62.)*3.);float b=ell(P,vec2(-55.5,42.5),vec2(3.2,1.9),-.7);if(uChip>1.5)b=max(b,max(ell(P,vec2(-69.5,43.),vec2(3.,1.8),.8),ell(P,vec2(-60.,57.5),vec2(3.6,1.7),.1)));c=mix(c,vec3(.082,.188,.05),aa(g+3.2,e)*.9);c=mix(c,vec3(.122,.245,.078),aa(g,e));sh=mix(sh,.15,aa(g,e));float bb=aa(b,e);c*=1.-.35*aa(b+.25,e)*(1.-bb);c=mix(c,vec3(.62,.54,.38)*(.94+.08*l1),bb);sh=mix(sh,.2,bb);}}
//@earth
// earthworks
vec3 dirt=vec3(.235,.150,.085)*(.8+.35*l2)*(.92+.12*l1);float dz=max(aa(fd+3.,2.),max(aa(gd+3.5,2.),aa(td+2.,1.)))*dig*inM;c=mix(c,dirt,dz*.92);sh=mix(sh,.4,dz);
// sand
float sb=aa(sd+.05*l1,e)*max(mk,dig);if(uBk>4.5)c=mix(c,mix(vec3(.27,.235,.085),vec3(.50,.385,.16),clamp(l1*1.3-.62,0.,1.))*(.75+.3*l2),aa(sd+1.35+n0*.7,1.3)*(1.-sb)*.82*mk);c*=1.-(uBk>.5?.55:.38)*aa(sd+(uBk>.5?.20:.28),e)*(1.-sb)*mk;vec3 sand=mix(vec3(.50,.40,.25),vec3(.74,.68,.55),clamp(uCourse*.5,0.,1.))*(.93+.09*l1)*(1.+.05*sin(dot(P,vec2(9.,4.))));if(uBk>1.5)sand=mix(sand,vec3(.90,.87,.79)*(.95+.06*l1),.85);if(uBk>.5)sand*=mix(1.,.80+.20*smoothstep(0.,1.3,sd),mk);c=mix(c,sand,sb);if(uBk>3.5){float rv=(1.-smoothstep(.78,.92,sd))*sb*mk;float ly=smoothstep(.3,.5,abs(fract(sd*4.6)-.5)*2.);c=mix(c,mix(vec3(.150,.118,.050),vec3(.215,.225,.085),ly)*(.85+.25*l2),rv*clamp(1.5-fw*2.2,.55,1.));}sh=mix(sh,.15,sb);
// cart path
if(uKids>.5)pd=min(pd,-bx(P,vec4(48.,-14.,68.5,62.),2.));float pp=aa(pd,e)*mk;c*=1.-.18*aa(pd+.25,e)*mk;c=mix(c,vec3(.43,.38,.30)*(.94+.08*l1),pp);sh=mix(sh,.1,pp);
//@paving
// village paving: worn slab, then brick
vec2 pu=(P-vec2(-80.,-60.))/vec2(160.,210.);float vp=max(all(greaterThan(pu,vec2(.01)))&&all(lessThan(pu,vec2(.99)))?(texture2D(uPav,pu).r-.5)*8.:-4.,P.y<-40.?min(bx(P,vec4(-37.5,-52.6,37.5,-43.6),.6),-max(bx(vec2(abs(P.x),P.y),vec4(4.,-50.4,25.,-46.9),1.2),bx(vec2(abs(P.x),P.y),vec4(29.2,-50.4,35.6,-46.9),1.2))):-8.),va=aa(vp,e)*step(.5,inM);vec3 pav=vec3(.36,.33,.28)*(.92+.10*l2);vec2 bk=P*vec2(3.2,3.2);
if(uPave<.5){float ck=smoothstep(.985,1.,l2*.8+l3*.22);pav=mix(vec3(.34,.29,.215)*(.86+.16*l1),pav,.5);}
if(uPave>1.5){vec2 q=P*2.2;float k=mod(floor(q.x)+floor(q.y),2.);vec2 w=k<.5?vec2(q.x,q.y*2.):vec2(q.x*2.,q.y),f=fract(w);float j=smoothstep(0.,.07+fw*3.,min(min(f.x,1.-f.x),min(f.y,1.-f.y)*1.));float v=hsh(floor(w)+k*17.);vec3 br=mix(vec3(.335,.130,.085),vec3(.43,.20,.135),v);pav=mix(br,vec3(.36,.15,.10),clamp(fw*9.-.2,0.,1.));pav*=mix(1.,.62+.38*j,clamp(1.2-fw*9.,0.,1.));float ed=aa(vp,e)-aa(vp-.34,e);pav=mix(pav,vec3(.60,.56,.47),ed);}
else if(uPave>.5){vec2 q=fract(P*.6);float j=smoothstep(0.,.03+fw,min(min(q.x,1.-q.x),min(q.y,1.-q.y)));pav=vec3(.44,.40,.33)*(.95+.09*hsh(floor(P*.6)))*mix(1.,.72+.28*j,clamp(1.3-fw*4.,0.,1.));}
c=mix(c,pav,va);sh=mix(sh,.06,va);
//@park
// the car park: tarmac with a kerb, planted islands, painted bays, and the drive out to the road
float X=abs(P.x),ta=-9.,ln=0.,old=1.-clamp(uPark,0.,1.);vec2 Q=vec2(P.x,P.y+6.);if(P.y<-46.){ta=max(Q.y<-62.?4.2-X:-9.,bx(Q,vec4(-38.,-64.4,38.,-46.5),1.5));if(uPark>.5)ta=max(ta,bx(Q,vec4(-44.4,-80.8,44.4,-46.5),2.5));if(uPark>1.5)ta=max(ta,bx(Q,vec4(-49.3,-78.4,49.3,-57.4),1.2));
float ol=P.x<0.?step(2.5,uPark):step(3.5,uPark)*step(uPark,4.5);if(ol>.5)ta=max(ta,max(bx(vec2(X,Q.y),vec4(49.5,-80.8,85.8,-46.5),2.),bx(vec2(X,Q.y),vec4(38.,-58.6,56.,-51.4),.5)));if(uPark>4.5&&P.x>0.)ta=max(ta,bx(Q,vec4(38.,-59.6,54.,-50.4),.5));if(uPark>6.5)ta=max(ta,bx(Q,vec4(-16.,-104.6,-1.,-94.4),.8));
if(Q.y>-82.){vec2 q=vec2(X,Q.y);float is=max(bx(q,vec4(4.2,uPark>.5?-68.2:-66.,5.8,-58.5),.75),uPark>.5?max(bx(q,vec4(36.2,-68.2,37.7,-58.5),.7),max(bx(q,vec4(4.6,-84.,5.8,-75.),.6),bx(q,vec4(36.2,-84.,37.7,-75.),.7))):-9.);if(uPark>.5)is=max(is,bx(q,vec4(36.2,-51.6,37.7,-44.),.7));if(ol>.5)is=max(is,max(max(bx(q,vec4(53.1,-68.3,54.,-58.5),.45),bx(q,vec4(84.,-68.3,85.6,-58.5),.7)),max(bx(q,vec4(53.1,-84.,54.,-75.),.45),max(bx(q,vec4(84.,-84.,87.,-75.),.7),max(bx(q,vec4(53.1,-51.6,54.,-44.),.45),bx(q,vec4(84.,-51.6,87.,-44.),.7))))));if(uValet>.5)is=max(is,bx(q,vec4(-7.6,-52.6,7.6,-51.5),.5));ta=min(ta,-is);
float w=max(fw,.05),sx=1.-aa(abs(X-floor(X/3.+.5)*3.)-.06,w),A0=uValet>.5?12.:3.;float ra=step(abs(Q.y+49.2),2.5)*step(A0-.1,X),rb=step(abs(Q.y+60.75),2.55)*step(5.9,X),rc=step(.5,uPark)*max(step(abs(Q.y+65.85),2.55),step(abs(Q.y+77.4),2.5))*step(5.9,X);ln=sx*max(ra,max(rb,rc))*max(step(X,36.1),ol*step(53.9,X)*step(X,84.1));
if(uPark>.5)ln=max(ln,(1.-aa(abs(Q.y+63.3)-.06,w))*max(step(5.9,X)*step(X,36.1),ol*step(53.9,X)*step(X,84.1)));if(uPark>1.5)ln=max(ln,(1.-aa(abs(Q.y+58.-floor((Q.y+58.)/3.+.5)*3.)-.06,w))*step(43.5,X)*step(X,48.6)*step(Q.y,-57.8)*step(-76.2,Q.y));
if(uValet<.5){float zb=step(X,1.7)*step(-58.,Q.y)*step(Q.y,-46.7);ln=max(ln,zb*smoothstep(.5-w,.5+w,abs(fract(Q.y*.72)-.5)*2.)*.9);}}
ln=max(ln,(1.-aa(X-.07,max(fw,.05)))*step(Q.y,uPark>.5?-83.:-68.)*step(.45,fract(Q.y*.16)));ln=max(ln,(1.-aa(abs(X-3.85)-.05,max(fw,.05)))*step(Q.y,uPark>.5?-84.:-69.)*.8);}
//@street
if(uHome.x>0.&&P.y<-98.){float zc=P.y+136.,ex=P.x>0.?216.:255.,on=P.x>0.?uHome.x:uHome.y,ca=length(vec2(X-ex,zc)),az=abs(zc);
float rd=on>0.?max(bx(vec2(X,zc),vec4(-5.,-3.6,ex,3.6),.1),9.5-ca):-9.;if(on>0.){
// the lots: mown grass with a white line round it, bare earth while the builders are in, a lawn once somebody lives there
bool man=P.x<0.&&zc<0.;float w=man?38.:27.,st=P.x<0.&&zc>0.?30.:16.,fi=(X-st)/w,lz=az-6.7;int lb=(P.x>0.?0:14)+(zc>0.?0:7),li=int(floor(fi));if(fi>0.&&fi<(man?6.:7.)&&lz>-.5&&lz<27.){float S0=uLot[clamp(lb+li,0,26)];vec2 q=vec2(fract(fi)*w,lz);float d=bx(q,vec4(.35,.25,w-.35,25.7),.8),m=aa(d,e);if(S0>.5){
if(S0<1.5||S0>3.5){c=mix(c,mix(vec3(.118,.172,.052),vec3(.132,.186,.058),smoothstep(-.3,.3,sin(q.x*1.4)))*(S0>3.5?.9:1.),m);c=mix(c,vec3(.72,.70,.62),(1.-aa(abs(d-.3)-.10,max(fw,.05)))*.85*step(S0,1.5));}
else if(S0<2.5){c=mix(c,vec3(.235,.150,.085)*(.8+.35*l2)*(.92+.12*l1),aa(d-.8+n0*.8,1.2)*.95);sh=mix(sh,.4,m);}
else{float sw=mod(float(li),2.)<.5?q.x:q.y;c=mix(c,vec3(.074,.176,.046)*(1.+(smoothstep(-.2,.2,sin(sw*2.2))-.5)*.2),m);sh=mix(sh,.6,m);}}}
// verge, pavement and the road itself
c=mix(c,vec3(.090,.172,.048),aa(rd+3.1,e)*step(8.,X));if(on>.75){float pv=min(.62-abs(rd+2.28),X-9.5);if(man||zc<0.&&uHome.z<1.5)pv=min(pv,-.1);vec2 fq=fract(P*.62);float j=smoothstep(0.,.04+fw,min(fq.x,1.-fq.x));float pz=aa(pv,e);c*=1.-.2*aa(pv+.2,e)*(1.-pz);c=mix(c,vec3(.45,.42,.35)*(.93+.1*l2)*mix(1.,.8+.2*j,clamp(1.3-fw*4.,0.,1.)),pz);sh=mix(sh,.06,pz);
if(ca<9.5)rd=min(rd,ca-3.2);float h=max(5.-abs(rd-ta),0.)/5.;float tb=ta;ta=max(ta,rd)+h*h*1.25*step(abs(zc),12.)*step(X,14.);
float lw=max(fw,.05);if(X<4.6&&az<7.2)ln=0.;float wz=max(fw*.9,.07);ln=max(ln,(1.-aa(az-wz*.5-.02,lw))*step(9.4,X)*step(X,ex-11.5)*step(.45,fract(X*.16)));float sd=P.x>0.?-zc:zc;ln=max(ln,(1.-aa(abs(X-8.9)-.2,lw))*step(.25,sd)*step(sd,3.3));}
else c=mix(c,vec3(.255,.170,.10)*(.8+.35*l2)*(.92+.12*l1),aa(rd+n0*.5,.8));}}
//@tar
float tz=aa(ta,e);vec3 asp=mix(vec3(.070,.072,.076)*(.92+.12*l1),vec3(.128,.122,.115)*(.75+.4*l2),old);if(uPark>1.5&&X>21.&&X<33.&&abs(Q.y+49.2)<2.5)asp=mix(asp,vec3(.05,.17,.10),.75);
asp=mix(asp,vec3(.66,.64,.57),ln*mix(.92,.5,old));float kb=(aa(ta+.24,e)-tz)*step(P.y,-46.);c=mix(c,asp,tz);c=mix(c,vec3(.46,.44,.39),kb*mix(1.,.55,old));sh=mix(sh,.05,tz);c*=1.-.22*(aa(ta+.55,e)-aa(ta+.24,e))*step(P.y,-40.);
//@water
// water
float ww=aa(wd,e);if(ww>0.){vec3 wt=texture2D(uWat,P*.05+vec2(uTime*.010,uTime*.006)).rgb-.5,wu=texture2D(uWat,P*.13-vec2(uTime*.013,-uTime*.009)).rgb-.5;float dpt=smoothstep(0.,6.,wd);vec3 wc=mix(vec3(.10,.115,.055),vec3(.012,.052,.060),dpt);wc+=uSky*(.13+.10*clamp(.5+wt.r*1.6+wu.g*1.2,0.,1.));wc+=vec3(.16)*smoothstep(.22,.42,wt.r+wu.r)*(1.-uNight);c=mix(c,wc,ww);gW=ww;sh=mix(sh,0.,ww);}
c*=1.-.45*(aa(wd+.9,.9)*(1.-ww))*step(.5,inM);
c=mix(c,c*uWarm,clamp(sh*1.4+.15,0.,1.)*(1.-gW));c*=mix(1.,tx,sh*.9+.05);c*=mix(1.,.72,uWet*(1.-gW));gR=mix(mix(.95,.42,uWet*(1.-sh)),.08,gW);gS=sh;
//@town
// the town beyond the course: streets from the street map, and fields after the last houses
gE=0.;if(uTw>.5&&(abs(P.x)>366.||P.y<-176.||P.y>236.)){vec2 pl=P-vec2(${LEAN});vec4 T=texture2D(uTown,(pl-vec2(${TW.x}.,${TW.z}.))/vec2(${TW.nx * 2}.,${TW.nz * 2}.));float rd=(T.r*255.-128.)/16.,ac=(T.g*255.-128.)/16.,jd=T.b*31.875,sw=1.-smoothstep(1.3,1.9,abs(ac-(texelFetch(uTown,ivec2((pl-vec2(${TW.x}.,${TW.z}.))*.5),0).g*255.-128.)/16.)),ns=step(.5,T.a),mn=step(.45,fract(T.a*2.)),al=mix(pl.x,pl.y,ns),ed=smoothstep(0.,8.,max(abs(P.x)-366.,max(-176.-P.y,P.y-236.)));
vec3 g=mix(meadow,rough,mix(.55,.72,ed))*mix(vec3(1.),vec3(1.32,1.10,.72),uDry)*mix(1.,tx,.9);float fo=max(abs(pl.x)-651.,max(-pl.y-513.,pl.y-545.));if(fo>-3.){vec2 f=mat2(.96,.28,-.28,.96)*pl;f.x+=18.*sin(f.y*.011);vec2 cz=vec2(128.,92.);float rw=floor(f.y/cz.y);f.x+=rw*47.;vec2 i=vec2(floor(f.x/cz.x),rw),j=fract(f/cz)*cz;float h=hsh(i*1.7+4.),o=min(min(j.x,cz.x-j.x),min(j.y,cz.y-j.y));vec3 w=h<.26?vec3(.33,.265,.115):h<.5?vec3(.115,.170,.050):h<.66?vec3(.205,.140,.082):h<.84?vec3(.155,.180,.066):vec3(.27,.25,.105);w*=1.+.10*(smoothstep(-.3,.3,sin((hsh(i+7.)<.5?j.x:j.y)*1.25))-.5)*(1.-smoothstep(.6,2.,fw));w*=.86+.18*l2+.10*l3-.12;w=mix(vec3(.050,.088,.028)*(.6+.5*l2),w,aa(o-1.3-1.4*n0-.9*l2,1.));g=mix(g,w,aa(fo,1.));g=mix(g,vec3(.050,.088,.028),(1.-aa(abs(fo)-1.3,1.))*.9);}
g=mix(g,vec3(.092,.166,.046)*mix(vec3(1.),vec3(1.22,1.06,.8),uDry),aa(rd+4.,1.5));float hs=step(abs(pl.x),270.)*step(abs(pl.y+240.),17.),pv=hs>.5?rd+5.2:.8-abs(rd+2.3);if(abs(pl.x)<12.&&P.y>-236.)pv=min(pv,-227.-P.y);vec2 jt=fract(pl*.6);float js=smoothstep(0.,.05+fw,min(min(jt.x,1.-jt.x),min(jt.y,1.-jt.y)));g=mix(g,vec3(.40,.37,.31)*(.92+.1*l2)*mix(1.,.80+.2*js,clamp(1.3-fw*3.5,0.,1.)),aa(pv,e));g=mix(g,vec3(.47,.45,.40),aa(rd+.28,e));
vec3 as=vec3(.074,.076,.080)*(.90+.14*l2)*(.95+.07*l1);float lw=max(fw,.06),bt=step(6.,jd),li=(1.-aa(abs(ac)-.07,lw))*bt*mix(step(.5,fract(al*.11)),1.,hs);li=max(li,(1.-aa(abs(abs(ac)-4.75)-.06,lw))*mn*step(1.,jd)*mix(1.,step(5.,jd),hs));
li=max(li,hs*step(8.,jd)*step(4.75,abs(ac))*(1.-aa(3.-abs(mod(al-3.,6.)-3.)-.06,lw)));li=max(li,mn*step(2.,jd)*step(jd,4.8)*aa(abs(fract(ac*.72)-.5)*2.-.5,lw)*step(abs(ac),4.6));li=max(li,(1.-mn)*.7*(1.-aa(abs(jd-1.)-.14,lw))*step(.4,fract(ac*.9))*step(P.y,-240.));
as=mix(as,vec3(.64,.62,.55),li*.88*sw);g=mix(g,as,aa(rd,e));vec2 lp=vec2(mod(al,34.)-17.,(mn>.5?abs(ac):ac)-(rd+abs(ac)+.1));gE=uNight*mix(1.15,mn*.95+.55,smoothstep(7.,13.,jd))*mix(.38,exp(-dot(lp,lp)*.016),smoothstep(1.,7.,jd))*smoothstep(-7.,-2.5,rd)*mix(1.,.5*aa(rd+.3,1.)*smoothstep(-178.,-210.,P.y),step(abs(pl.x),20.)*step(-233.,P.y))+uNight*hs*.26*smoothstep(-5.6,-4.8,rd);
c=mix(c,g,ed);sh=mix(sh,.1,ed);gR=mix(.95,.5,uWet);gW*=1.-ed;c*=mix(1.,.74,uWet*ed);}
if(uSel.w>0.){float q=uSel.z-distance(P,uSel.xy);c=mix(c,vec3(.85,.66,.28),(aa(q,e)-aa(q-.35-fw,e))*uSel.w);}
diffuseColor.rgb=c;`;
export async function loadGround() {
  const county = town();
  const [A, B, C, N, T, V, J] = await Promise.all([loadTex('land_a.webp', { nomip: 0 }), loadTex('land_b.webp'), loadTex('land_c.webp'), loadTex('land_n.webp'), loadTex('turf_col.webp', { srgb: 1, repeat: 1, aniso: 4 }), loadTex('water.webp', { repeat: 1 }), track(fetch(base + 'land.json').then(r => r.json()))]);
  for (const [i, k, l] of J.tour.cut) J.trees[i].cut = [k, l]; Object.assign(LAND, { holes: J.holes, trees: J.trees.filter(([, x, z]) => !(Math.abs(x) < 53 && z > -89 && z < -44) && !(Math.abs(x) < 14 && z > -112 && z < -88) && !((x < -361 || x > 361 || z < -172 || z > 232) && county.taken(x, z))), lakes: J.lakes, tour: J.tour }); J.tour.bt.forEach(([x, z], i) => { const a = J.holes[i].tee[2]; GU.uBack.value[i].set(x, z, Math.cos(a), Math.sin(a)); }); [NX, NZ] = J.n; const hb = b64(J.height); HM = new Int16Array(hb.buffer, hb.byteOffset, hb.byteLength / 2); for (let j = 0; j < NZ; j++) for (let i = 0; i < NX; i++) { const k = padAt(X0 + i * 2, Z0 + j * 2); if (k > 0) HM[j * NX + i] = Math.round(HM[j * NX + i] * (1 - k)); }
  plant(); const hd = b64(J.hid), ht = new THREE.DataTexture(hd, J.hidn[0], J.hidn[1], THREE.RedFormat); ht.magFilter = ht.minFilter = THREE.NearestFilter; ht.unpackAlignment = 1; ht.needsUpdate = true;
  GU.uA.value = A; GU.uB.value = B; GU.uC.value = C; GU.uN.value = N; GU.uTurf.value = T; GU.uWat.value = V; GU.uHid.value = ht;
  const g = new THREE.BufferGeometry(), xs = [-1400, -800, -480], zs = [-900, -420]; xs.push(-372); for (let x = X0; x <= X0 + W; x += 3) xs.push(x); xs.push(372, 480, 800, 1400); zs.push(-182); for (let z = Z0; z <= Z0 + D; z += 3) zs.push(z); zs.push(Z0 + D, 242, 330, 600, 1100); const P = new Float32Array(xs.length * zs.length * 3), I = []; let k = 0;
  for (const z of zs) for (const x of xs) { P[k++] = x; P[k++] = (x < X0 || x > X0 + W || z < Z0 || z > Z0 + D) ? 0 : height(x, z) - (x > -75 && x < 67 && z > -90 && z < 195 ? 0 : 0); P[k++] = z; }
  const nx = xs.length; for (let j = 0; j < zs.length - 1; j++) for (let i = 0; i < nx - 1; i++) { const a = j * nx + i; I.push(a, a + nx, a + 1, a + 1, a + nx, a + nx + 1); } g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals();
  const m = new THREE.MeshStandardMaterial({ roughness: 1, metalness: 0 }); m.onBeforeCompile = s => {
    Object.assign(s.uniforms, U, GU); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWp;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvWp=(modelMatrix*vec4(position,1.)).xyz;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec4 uLit,uZv,uZp,uCou;uniform float uBow;uniform sampler2D uTown;uniform float uTw;float gE;' + FRAG).replace('#include <map_fragment>', MAIN).replace('#include <roughnessmap_fragment>', 'float roughnessFactor=gR;')
      .replace('#include <normal_fragment_maps>', `vec3 nn=vec3((N.r*255.-128.)/127.,0.,(N.g*255.-128.)/127.);nn.xz*=1.-padK(P);nn.y=sqrt(max(.05,1.-dot(nn.xz,nn.xz)));if(gW>.5)nn=normalize(vec3((texture2D(uWat,P*.09+uTime*.012).r-.5)*.18,1.,(texture2D(uWat,P*.09-uTime*.010).g-.5)*.18));vec3 gt=texture2D(uTurf,P*.31).rgb;nn.xz+=(vec2(texture2D(uTurf,P*.31+vec2(.004,0.)).g,texture2D(uTurf,P*.31+vec2(0.,.004)).g)-gt.g)*gS*1.1*clamp(1.-fw*3.,0.,1.);normal=normalize((viewMatrix*vec4(nn,0.)).xyz);`)
      
      .replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance+=diffuseColor.rgb*vec3(1.,.74,.44)*gE*1.5;').replace('#include <lights_fragment_end>', LIT('vWp'));
  }; const M = new THREE.Mesh(g, m); M.receiveShadow = true; M.frustumCulled = false; return M;
}
