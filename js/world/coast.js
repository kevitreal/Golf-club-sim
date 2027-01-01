// The second club's land: a headland, a beach and a harbour, with the range running out over the water. Loaded the first time somebody goes there.
import * as THREE from '../three.js';
import { U, LIT, PM, GLASS, put, loadSet, SETS } from './models.js';
import { PLANTS, greens, VILLAGE, WOODS } from './plants.js';
import { GU, MAIN, FRAG, TARGETS, curve, distances, reader, PAVED, setHeight } from './ground.js';
import { SANDS, LIGHT, SITE } from '../sim/places.js';
const PI = Math.PI, cl = (v, a = 0, b = 1) => v < a ? a : v > b ? b : v, sm = (a, b, t) => { t = cl((t - a) / (b - a)); return t * t * (3 - 2 * t); };
export const SEA = -3, COAST = { group: new THREE.Group(), ready: null, trees: [], sea: null };
// ---------- the shoreline, west to east. w: built wall, r: rock, b: sand
const RAW = [['r', [[-520, 10], [-440, 18], [-380, 6], [-340, 12], [-300, 2], [-268, -9], [-240, -11], [-222, -3], [-213, 9], [-200, 16.5], [-184, 19], [-166, 17.5], [-151, 16], [-143, 15], [-138.6, 22], [-141, 38], [-139, 54], [-130, 62], [-120, 63], [-115, 69], [-115, 80], [-110, 90], [-101, 95], [-92, 92], [-86, 83], [-84, 72], [-79, 61], [-69, 53], [-60, 45], [-54, 34], [-52, 20], [-50.4, 9], [-48, 4]]], ['w', [[-48, 4], [66, 4]]], ['b', [[66, 4], [72, 7], [80, 9.6], [92, 10.6], [104, 9.4], [114, 7]]], ['r', [[114, 7], [119, 12], [123.5, 15], [127, 10], [127, -12]]], ['w', [[127, -12], [224, -12]]], ['r', [[224, -12], [229, -6], [236, 2], [246, 6], [258, -3], [276, -6], [304, 4], [336, 12], [380, 4], [440, 14], [520, 8]]]];
export const MOLE = curve([[224, -11], [231, -5], [236, 9], [235, 27], [226, 42], [209, 52], [186, 55]]);
const LINE = []; for (const [k, P] of RAW) { const Q = k === 'w' ? P : curve(P); for (let i = 0; i < Q.length - 1; i++) { const [a, b] = Q[i], [c, d] = Q[i + 1], n = Math.max(1, Math.round(Math.hypot(c - a, d - b) / 1.9)); for (let j = 0; j < n; j++) LINE.push([a + (c - a) * j / n, b + (d - b) * j / n, k]); } } LINE.push([520, 8, 'r']);
// how far each spot is from the water's edge, in metres: positive on land
const GX = -340, GZ = -40, GW = 680, GH = 160, FAR = 24; let SD = null, FD = null;
function survey() {
  SD = new Float32Array(GW * GH).fill(FAR); FD = new Float32Array(GW * GH); const seg = (D, L) => { for (let i = 1; i < L.length; i++) { const [ax, az] = L[i - 1], [bx, bz] = L[i], dx = bx - ax, dz = bz - az, n = dx * dx + dz * dz || 1; for (let z = Math.max(0, Math.floor(Math.min(az, bz) - FAR - GZ)); z < Math.min(GH, Math.max(az, bz) + FAR - GZ); z++) for (let x = Math.max(0, Math.floor(Math.min(ax, bx) - FAR - GX)); x < Math.min(GW, Math.max(ax, bx) + FAR - GX); x++) { const px = x + .5 + GX, pz = z + .5 + GZ, t = cl(((px - ax) * dx + (pz - az) * dz) / n), d = Math.hypot(ax + dx * t - px, az + dz * t - pz), k = z * GW + x; if (d < D[k]) D[k] = d; } } }; seg(SD, LINE);
  const C = Array.from({ length: GW }, () => []); for (let i = 1; i < LINE.length; i++) { const [ax, az] = LINE[i - 1], [bx, bz] = LINE[i], a = Math.min(ax, bx), b = Math.max(ax, bx); for (let x = Math.max(0, Math.ceil(a - .5 - GX)); x < GW && x + .5 + GX < b; x++) C[x].push(az + (bz - az) * (x + .5 + GX - ax) / (bx - ax)); }
  for (let x = 0; x < GW; x++) for (let z = 0; z < GH; z++) { const q = z + .5 + GZ; let n = 0; for (const c of C[x]) if (c < q) n++; if (n & 1) SD[z * GW + x] *= -1; }
  const M = new Float32Array(GW * GH).fill(FAR); seg(M, MOLE); for (let i = 0; i < SD.length; i++) FD[i] = Math.max(SD[i], 3 - M[i]);
}
const look = (D, x, z) => { const u = cl(x - GX - .5, 0, GW - 1.001), v = cl(z - GZ - .5, 0, GH - 1.001), i = u | 0, j = v | 0, a = u - i, b = v - j, k = j * GW + i; return (D[k] * (1 - a) + D[k + 1] * a) * (1 - b) + (D[k + GW] * (1 - a) + D[k + GW + 1] * a) * b; };
export const shore = (x, z) => z < GZ ? FAR : look(SD, x, z), sandy = (x, z) => z < -30 ? 0 : sm(65, 70, x) * (1 - sm(112, 117, x));
const nz = (x, z) => .5 + .25 * (Math.sin(x * .031 + 1.3) + Math.sin(z * .043 + x * .017)) + .12 * Math.sin(x * .09 + z * .07), hills = (x, z) => sm(-112, -215, z) * (7 + 17 * nz(x, z)) + sm(-113, -124, z) * 1.5 + sm(215, 330, Math.abs(x)) * sm(2, 24, shore(x, z)) * 7 * nz(z, x);
export function land(x, z) { if (z < -40) return hills(x, z); const d = shore(x, z), b = sandy(x, z); if (d <= 0) return b > .5 ? SEA + Math.max(-2.6, d * .17) : 0; const h = hills(x, z); return b > 0 ? h * (1 - b) + b * SEA * Math.pow(1 - cl(d / 20), 1.15) : h; }
// where you can stand: the pier and the floating greens count too
export const footing = (x, z) => { if (x > 50 && x < 70 && z > 3.4 && z < 43) return 0; if (shore(x, z) < 0 && !sandy(x, z)) return SEA; return Math.max(SEA, land(x, z)); };
export const afloat = (x, z, u) => { if (u.targets > 1) for (const [a, b, r] of TARGETS) if ((x - a) ** 2 + (z - b) ** 2 < r * r * .9) return SEA + .62 * r / 7; return SEA; };
// ---------- the picture of the paving: this one reaches from the last cottage to the harbour
const PX = -212, PZ = -36, PW = 1712, PH = 456, PD = new Uint8Array(PW * PH); let pkey = ''; const ptex = new THREE.DataTexture(PD, PW, PH, THREE.RedFormat); ptex.magFilter = ptex.minFilter = THREE.LinearFilter; ptex.unpackAlignment = 1;
function pave(u, coaches) {
  const B = [[-31, 31, -12.4, -8, .5], [-36, 46, -15.6, -12.2, 1]], E = [[0, -14.6, 4.4, 3]], C = [], c = (P, w) => C.push([curve(P), w]), west = u.club || u.putt || u.chip || u.mini || u.spa || u.lounge || u.clinic || u.junior || u.stay || u.light, pk = u.park || 0;
  if (u.bays > 5 || u.floor) B.push([22, u.bays > 5 ? 38.5 : 29, -12.6, -8.4, .6]); if (u.bays > 6 || u.floor > 1) B.push([u.bays > 6 ? -36 : -29, -22, -12.6, -8.4, .6]);
  c([[61, -25.4], [53, -25.2], [47.4, -22.4], [44.8, -17], [44, -12.5]], 1.9); // up from the car park
  if (u.grill || u.bar) { c([[43.6, -13], [46.4, -7.6], [49, -2.4], [52, 2.4]], 1.5); B.push([50.2, 69.8, -7.4, 5, .8]); } else c([[43.6, -13], [46.4, -7.6], [50, -1.4], [56, 2.4], [60, 4.6]], 1.1);
  if (u.shop || u.repair) { c([[10.5, -13.6], [10.6, -18], [10, -21.6], [5, -22.6]], 1.05); B.push([-4.6, 6.6, -25.4, -20.4, 1]); } if (u.repair) { c([[-3, -22.9], [-10, -23.2], [-17.4, -23.3]], .95); c([[-9.5, -13.6], [-9.7, -18], [-9.6, -23]], .85); }
  if (u.lesson || coaches) B.push([30, 44, -15.6, -12.2, 1], [36.6, 46.5, -8.6, -.2, .6], [38, 43.6, -15, -7, .6]); if (u.fire) { E.push([-41.6, -4.6, 5.1, 5.9]); B.push([-44, -30, -15.6, -12.2, 1], [-39.5, -35.5, -13.5, -8.5, .8]); }
  if (west) c([[-34, -13.9], [-42, -14], [-54, -13], [-66, -9.6], [-83, -8], ...(u.mini || u.spa || u.lounge || u.stay || u.light ? [[-95, -10.6], [-104, -13.6]] : [])], 1.4);
  if (u.club) { B.push([-69, -63, -21, -9, .5]); E.push([-66, -14, 7, 4.4]); } if (u.putt) c([[-54, -13], [-55, -7], [-54.7, -2], [-57.6, 8]], .95); if (u.chip || u.junior) c([[-83, -8], [-84.6, 0], [-83.3, 8.6], [-84.4, 15]], .9); if (u.junior) c([[-83.6, 6], [-88, 5.6], [-92, 4.4], [-97, 4.4]], .95);
  if (u.lounge) { c([[-103.6, -13.6], [-102.4, -19], [-100, -24.6]], 1); B.push([-107, -93, -26.2, -23.6, .8]); if (u.lounge > 1) B.push([-95.5, -85.9, -27.9, -25, .8]); } if (u.spa) { c([[-104, -13.8], [-109, -12.4], [-114.6, -12]], 1); B.push([-116.6, -113, -18.5, -5, .8]); if (u.spa > 1) { E.push([-121, -33.5, 3.9, 3.9]); c([[-114.8, -17], [-113.6, -24], [-115, -30.5], [-119, -33]], .9); } }
  if (u.mini || u.light || u.stay) c([[-104, -13.6], [-108.4, -8.6], [-110.2, -3]], 1); if (u.mini || u.light) c([[-110.2, -4], [-110.7, 14], [-110.2, 28], [-110.2, 40], ...(u.light ? [[-109, 52], [-106, 62], [-102, 69.4], [-99.4, 73.6]] : [])], .95);
  if (u.mini) { c([[-110.2, -3], [-114, .4], [-120.1, 3.4]], .95); }
  if (u.stay) { c([[-110.6, -4.4], [-126, -5], [-138, -1.6], [-150, -1.4], [-166, 4.6], ...(u.stay > 1 ? [[-182, 8.6], [-199, 10.6]] : [])], .95); if (u.stay > 2) c([[-140, -1.6], [-148, -9], [-157, -18], [-167, -21.4], [-175.6, -21.4], [-176, -24.4]], .95); }
  if (u.light) E.push([LIGHT[0], LIGHT[1], 6, 6]);
  if (u.beach || u.marina) { c([[66, -24.6], [69, -21], [76, -19], [84, -18.5], [94, -18.3], [104, -18.5], ...(u.marina ? [[120, -17.6], [131, -16.6]] : [[118, -18]])], 1.3); } if (u.marina) B.push([126.6, [0, 162, 184, 223][u.marina], -18.4, -11, .5]);
  const k = JSON.stringify([B, E, C.map(c => [c[0].length, c[1]])]); PAVED.at = reader(PD, PW, PH, PX, PZ); if (k === pkey) return; pkey = k; distances(PD, PW, PH, PX, PZ, B, E, C); ptex.needsUpdate = true;
}
// ---------- painting the land. Practice greens and the car park are the home club's own, moved over
const part = (a, b) => { const i = MAIN.indexOf('//@' + a), j = MAIN.indexOf('//@' + b); return MAIN.slice(i, j); }, move = (s, v) => s.replace(/\bP\b/g, v);
const PRACT = part('pract', 'earth'), PARK = move(part('park', 'street'), 'K'), TAR = move(part('tar', 'water'), 'K');
const LANDU = { uPav: { value: ptex }, uShore: { value: null }, uBeach: { value: 0 }, uHarb: { value: 0 } };
const SHORE = `uniform sampler2D uShore;uniform float uBeach,uHarb;vec2 shore(vec2 p){vec2 q=(p-vec2(${GX}.,${GZ}.))/vec2(${GW}.,${GH}.);return p.y<${GZ}.?vec2(${FAR}.):texture2D(uShore,clamp(q,.001,.999)).rg;}float sandy(vec2 p){return smoothstep(65.,70.,p.x)*(1.-smoothstep(112.,117.,p.x))*step(-30.,p.y);}`;
const LANDC = `
vec2 P=vWp.xz;float fw=max(fwidth(P.x),fwidth(P.y)),e=max(fw,.10);float sd=shore(P).r,by=sandy(P);if(sd<0.&&by<.9)discard;
vec3 t1=texture2D(uTurf,P*.31).rgb,t2=texture2D(uTurf,P*.043+.3).rgb,t3=texture2D(uTurf,P*.0091+.7).rgb;float l1=t1.g/.105,l2=t2.g/.105,l3=t3.g/.105;float tx=mix(1.,l1,clamp(1.2-fw*2.2,.25,1.)*.85)*mix(1.,l2,.55)*mix(1.,l3,.5),n0=(l3-1.)*1.6+(l2-1.)*.7,mk=0.,inM=1.,str=0.,sh=1.;gR=.95;gW=0.;gS=1.;
vec2 dp=vec2(P.x+P.y,P.x-P.y)*.7071;
// golden hills, greener where the club mows
float vill=max(smoothstep(-5.,4.,bx(P,vec4(-206.,-34.,128.,64.),12.)),smoothstep(-6.,4.,bx(P,vec4(2.,-90.,190.,-20.),12.)));
vec3 meadow=mix(vec3(.300,.245,.105),vec3(.165,.172,.066),clamp(n0*.55+.52+.25*(l3-1.),0.,1.)),lawn=mix(vec3(.112,.160,.046),vec3(.088,.172,.050),clamp(n0*.5+.55,0.,1.));
vec3 c=mix(meadow,lawn,vill*.9);c*=mix(vec3(1.),vec3(1.30,1.10,.74),uDry*(1.-.45*vill));
// where the grass gives out above the rocks
float ed=sd+(l2-1.)*1.6+(l1-1.)*.5;vec3 bare=mix(vec3(.300,.255,.190),vec3(.225,.200,.165),clamp(l2*.8-.3,0.,1.))*(.9+.14*l1);float bk=smoothstep(3.1,1.3,ed)*(1.-by)*step(P.y,120.)*(P.y<5.&&abs(P.x)<66.?0.:1.);c=mix(c,bare,bk*.94);sh=mix(sh,.45,bk);
// sand: dry and pale above, dark and smooth where the last wave reached
float sn=smoothstep(24.5,20.5,sd+(l2-1.)*2.2)*by;float rip=.5+.5*sin(sd*5.+l2*5.+P.x*.7);vec3 sand=mix(vec3(.66,.545,.37),vec3(.74,.63,.455),clamp(l2*.9-.35,0.,1.))*(.955+.05*l1)*(1.-.05*rip*smoothstep(14.,6.,sd));float wsh=1.1*sin(uTime*.55+P.x*.07)+.5*sin(uTime*.9+P.x*.19),wet=smoothstep(4.6,1.6,sd-wsh*.5);sand=mix(sand,vec3(.37,.295,.20),wet*.85);
if(uBeach<.5)sand=mix(sand,vec3(.50,.43,.31)*(.8+.3*l2),.35*smoothstep(6.,14.,sd));c=mix(c,sand,sn);sh=mix(sh,.16,sn);gR=mix(gR,.42,sn*wet);
{vec2 G=P-vec2(-6.,6.);${move(PRACT, 'G').replace(/uChip/g, '0.')}}
{vec2 G=P-vec2(-32.,-30.);${move(PRACT, 'G').replace(/uPutt/g, '0.')}}
vec2 K=P-vec2(96.,20.);
// paving: worn slab, pale shell stone, then teak
vec2 pu=(P-vec2(${PX}.,${PZ}.))/vec2(${PW / 4}.,${PH / 4}.);float vp=max(all(greaterThan(pu,vec2(.004)))&&all(lessThan(pu,vec2(.996)))?(texture2D(uPav,pu).r-.5)*8.:-4.,K.y<-40.?min(bx(K,vec4(-37.5,-52.6,37.5,-43.6),.6),-max(bx(vec2(abs(K.x),K.y),vec4(4.,-50.4,25.,-46.9),1.2),bx(vec2(abs(K.x),K.y),vec4(29.2,-50.4,35.6,-46.9),1.2))):-8.),va=aa(vp,e);
vec3 pav=mix(vec3(.37,.32,.245)*(.86+.16*l1),vec3(.38,.35,.30)*(.92+.10*l2),.5);if(uPave>1.5&&K.y>-42.){float q=P.y*3.6,f=fract(q),id=floor(q),j=smoothstep(0.,.07+fw*3.,min(f,1.-f)),b=fract(P.x*.31+hsh(vec2(id,3.)));float v=hsh(vec2(id,floor(P.x*.31+hsh(vec2(id,3.)))));pav=mix(vec3(.315,.225,.150),vec3(.415,.318,.222),v)*(.9+.12*l1);pav*=mix(1.,.55+.45*j*smoothstep(0.,.012+fw,min(b,1.-b)),clamp(1.3-fw*5.,0.,1.));pav=mix(pav,vec3(.62,.60,.54),aa(vp,e)-aa(vp-.30,e));}
else if(uPave>.5){vec2 q=P*.72;q.x+=.5*mod(floor(q.y),2.);vec2 f=fract(q);float j=smoothstep(0.,.03+fw,min(min(f.x,1.-f.x),min(f.y,1.-f.y)));pav=vec3(.53,.50,.43)*(.93+.11*hsh(floor(q)))*mix(1.,.74+.26*j,clamp(1.3-fw*4.,0.,1.));}
c*=1.-.16*aa(vp+.3,e+.2)*(1.-va);c=mix(c,pav,va);sh=mix(sh,.06,va);
${PARK}
if(K.y<-114.9){ln=0.;}if(K.y<-120.)ta=-9.;
if(P.y<-84.){float rz=abs(P.y+100.),rd=4.7-rz,h=max(5.-abs(rd-ta),0.)/5.,lw=max(fw,.05);c=mix(c,vec3(.40,.35,.26)*(.85+.2*l2),aa(rd+1.3,e+.2)*.85);ta=max(ta,rd)+h*h*1.25*step(X,14.);
ln=max(ln,(1.-aa(rz-max(fw*.5,.06),lw))*step(.42,fract(P.x*.14))*step(7.5,X));ln=max(ln,(1.-aa(abs(rz-4.3)-.055,lw))*.85*(P.y<-100.?1.:step(9.,X)));ln=max(ln,(1.-aa(abs(K.y+114.2)-.17,lw))*step(.35,K.x)*step(K.x,3.6));}
${TAR}
c=mix(c,c*uWarm,clamp(sh*1.4+.15,0.,1.));c*=mix(1.,tx,sh*.9+.05);c*=mix(1.,.72,uWet);gR=mix(gR,.42,uWet*(1.-sh));gS=sh;
if(uSel.w>0.){float q=uSel.z-distance(P,uSel.xy);c=mix(c,vec3(.85,.66,.28),(aa(q,e)-aa(q-.35-fw,e))*uSel.w);}
diffuseColor.rgb=c;`;
// ---------- painting the sea: clear over sand, dark off the rocks, turquoise once the lagoon is laid
const SEAC = `
vec2 P=vWp.xz;float fw=max(fwidth(P.x),fwidth(P.y));vec2 so=shore(P);float d=-so.r,df=-so.g,by=sandy(vec2(P.x,0.))*step(P.y,60.);if(d<-3.&&by<.02)discard;
vec3 w1=texture2D(uWat,P*.021+vec2(uTime*.0045,uTime*.006)).rgb-.5,w2=texture2D(uWat,P*.083+vec2(-uTime*.011,uTime*.009)).rgb-.5,w3=texture2D(uWat,P*.0061+vec2(uTime*.0016,-uTime*.001)).rgb-.5;float swl=w1.r+w2.g*.7;
float shal=exp(-max(d,0.)*.105)*mix(.55,1.,by);float in_=bx(P,vec4(-45.6,4.,45.6,175.),1.5);float lag=uField>1.5?smoothstep(-7.,11.,in_+w3.b*14.+w1.r*6.):0.;
vec3 deep=mix(vec3(.008,.070,.112),vec3(.012,.098,.135),clamp(.5+w3.r*2.4,0.,1.)),mid=vec3(.016,.185,.215),lite=vec3(.085,.375,.365);vec3 c=mix(deep,mid,clamp(shal*1.5+.10*step(.5,uField)*smoothstep(-.5,2.,in_),0.,1.));c=mix(c,lite,clamp(shal*1.7-.75,0.,1.));
if(lag>0.){vec3 lc=mix(vec3(.022,.255,.305),vec3(.070,.385,.395),clamp(.45+w3.g*3.+w1.b*.8,0.,1.));float ca=smoothstep(.07,.0,abs(w1.g+w2.r*.8));lc+=vec3(.05,.085,.075)*ca*(1.-uNight)*clamp(1.25-fw*1.4,.15,1.);c=mix(c,lc*mix(1.,.42,uNight),lag*.9);}
c+=uSky*(.045+.055*clamp(.5+swl*1.3,0.,1.));c+=vec3(.20)*smoothstep(.26,.46,swl)*(1.-uNight)*clamp(1.2-fw*.9,.15,1.);
// white water: rollers on the sand, a broken line along the rocks and the walls
float wb=1.1*sin(uTime*.55+P.x*.07)+.5*sin(uTime*.9+P.x*.19);float fo=0.;
if(by>.02){float q=d+wb*.5,f1=smoothstep(.95+w2.r*1.2,.15,abs(q-.35-w1.g*1.6)),ph=fract(uTime*.075),z2=mix(13.,1.5,ph),f2=smoothstep(1.1,.1,abs(q-z2+w1.r*3.))*smoothstep(0.,.25,ph)*smoothstep(1.,.8,ph)*smoothstep(-.25,.35,w2.b+w1.g+.15),ph2=fract(uTime*.075+.5),z3=mix(13.,1.5,ph2),f3=smoothstep(1.1,.1,abs(q-z3+w1.b*3.))*smoothstep(0.,.25,ph2)*smoothstep(1.,.8,ph2)*smoothstep(-.25,.35,w2.g+w1.r+.15);fo=max(f1,max(f2,f3)*.8)*by;}
float rk=(1.-by)*smoothstep(1.9+.8*sin(uTime*.8+P.x*.21+P.y*.17),.1,df+(w2.r+w1.g)*3.)*(P.x>-47.5&&P.x<48.&&P.y<12.?.45:1.);fo=max(fo,rk);c=mix(c,vec3(.82,.88,.87),clamp(fo,0.,1.)*.9);
// the boom: a rope of floats round the range
if(uField>.5){float q=abs(in_);float rp=(1.-smoothstep(.05,.05+max(fw,.12),q))*step(8.,P.y);float bd=step(.5,fract((abs(P.x)>45.?P.y:P.x)*.45));c=mix(c,mix(vec3(.80,.28,.10),vec3(.80,.78,.70),bd),rp);}
for(int i=0;i<4;i++){vec4 T=uTg[i];float q=distance(P,T.xy)-T.z*.5*(T.w>0.?2.:.0)-.4;if(q<1.8&&T.w>0.)c=mix(c,vec3(.70,.82,.80),smoothstep(1.3+w2.g*2.5,0.,q)*.5);}
float a=mix(.97,smoothstep(-.4,5.5,d)*.62+.36,by);a=by>.02?mix(a,1.,clamp(fo,0.,1.))*smoothstep(-1.4,-.2,d-wb*.3):a;
if(uNight>.01&&uLit.x>.5)c+=c*uNight*.5*smoothstep(10.,-10.,-in_);
diffuseColor.rgb=c;diffuseColor.a=a;gR=mix(mix(.16,.30,clamp(fw*.8,0.,1.)),.75,clamp(fo,0.,1.));`;
const DECL = (ex = '') => '#include <common>\nuniform vec4 uLit,uZv,uZp,uCou;uniform float uBow;' + FRAG + SHORE + ex;
function paint(m, body, normal) {
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, U, GU, LANDU); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWp;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvWp=(modelMatrix*vec4(position,1.)).xyz;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', DECL()).replace('#include <map_fragment>', body).replace('#include <roughnessmap_fragment>', 'float roughnessFactor=gR;').replace('#include <normal_fragment_maps>', normal).replace('#include <lights_fragment_end>', LIT('vWp'));
  }; return m;
}
const BUMP = `vec3 gt=texture2D(uTurf,P*.31).rgb;vec3 nn=vec3((vec2(texture2D(uTurf,P*.31+vec2(.004,0.)).g,texture2D(uTurf,P*.31+vec2(0.,.004)).g)-gt.g)*gS*1.1*clamp(1.-fw*3.,0.,1.),0.);normal=normalize(normal+(viewMatrix*vec4(nn.x,0.,nn.y,0.)).xyz);`, WAVE = `vec2 wn=(texture2D(uWat,P*.083+vec2(-uTime*.011,uTime*.009)).rg-.5)*.34+(texture2D(uWat,P*.021+vec2(uTime*.0045,uTime*.006)).rg-.5)*.30;wn*=clamp(1.25-fw*.45,.25,1.);normal=normalize((viewMatrix*vec4(wn.x,1.,wn.y,0.)).xyz);`;
// ---------- rock faces and harbour walls, made from the shoreline itself
const hash = (a, b = 0) => { const s = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return s - Math.floor(s); };
function faces() {
  const P = [], N = [], UV = [], C = [], L = [], tri = (a, b, c, col, layer, rough, shade, uv) => { const e = b.map((v, i) => v - a[i]), f = c.map((v, i) => v - a[i]), n = [e[1] * f[2] - e[2] * f[1], e[2] * f[0] - e[0] * f[2], e[0] * f[1] - e[1] * f[0]], l = Math.hypot(...n) || 1; [a, b, c].forEach((p, i) => { P.push(...p); N.push(n[0] / l, n[1] / l, n[2] / l); UV.push(...uv[i]); C.push(...col.map(v => Math.round(Math.sqrt(v) * 255)), Math.round(rough * 255)); L.push(layer, 0, 0, Math.round(shade[i] * 255)); }); };
  const n = LINE.length, out = LINE.map((p, i) => { const a = LINE[Math.max(0, i - 1)], b = LINE[Math.min(n - 1, i + 1)], dx = b[0] - a[0], dz = b[1] - a[1], l = Math.hypot(dx, dz) || 1; return [-dz / l, dx / l]; });
  const ring = (i, k, wall) => { const [x, z] = LINE[i], [ox, oz] = out[i], h = (q) => hash(i * 1.7 + 3, k * 5.1 + q), R = wall ? [[-.7, .10], [.02, .10], [.02, -.42], [-.12, -.42], [-.12, -5]][k] : [[-1.3, .02], [-.1 + .3 * h(1), .07 * h(2)], [.35 + .8 * h(1), -.55 - .7 * h(2)], [.8 + 1.1 * h(1), -1.5 - .6 * h(2)], [1.5 + 1.6 * h(1), -2.6 - .5 * h(2)], [3.4 + h(1), -5]][k]; return [x + ox * R[0], R[1], z + oz * R[0]]; };
  for (let i = 0; i < n - 1; i++) {
    const k = LINE[i][2]; if (k === 'b' && LINE[i][0] > 69 && LINE[i][0] < 113) continue; const wall = k === 'w', m = wall ? 4 : 5; for (let j = 0; j < m; j++) { const a = ring(i, j, wall), b = ring(i, j + 1, wall), c = ring(i + 1, j, wall), d = ring(i + 1, j + 1, wall), g = hash(i, j * 3 + 7), low = Math.min(1, .35 + (5 + a[1]) / 6), lo2 = Math.min(1, .35 + (5 + b[1]) / 6), w = (i % 400) * 1.9; let col, lay, U4;
      if (wall) { lay = j < 2 ? 5 : 3; col = j < 2 ? [.60, .56, .48] : j === 2 ? [.30, .27, .23] : [.37, .33, .27]; if (j === 3) lay = 14; U4 = j === 3 ? [[w / 2.4, 0], [w / 2.4, -4.6 / 2.4], [(w + 1.9) / 2.4, 0], [(w + 1.9) / 2.4, -4.6 / 2.4]] : [[w / 2, 0], [w / 2, .3], [(w + 1.9) / 2, 0], [(w + 1.9) / 2, .3]]; }
      else { const t = .8 + .42 * g; col = j === 0 ? [.265 * t, .232 * t, .175 * t] : j > 3 ? [.135 * t, .125 * t, .110 * t] : [.285 * t, .250 * t, .205 * t]; lay = 5; U4 = [[w / 2, j], [w / 2, j + 1], [w / 2 + .95, j], [w / 2 + .95, j + 1]]; }
      tri(a, b, d, col, lay, j > 3 ? .5 : .95, [low, lo2, lo2], [U4[0], U4[1], U4[3]]); tri(a, d, c, col.map(v => v * (wall ? 1 : .88 + .2 * hash(i, j))), lay, j > 3 ? .5 : .95, [low, lo2, low], [U4[0], U4[3], U4[2]]); }
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('pu', new THREE.Float32BufferAttribute(UV, 2)); g.setAttribute('pc', new THREE.BufferAttribute(new Uint8Array(C), 4, true)); g.setAttribute('pl', new THREE.BufferAttribute(new Uint8Array(L), 4, true)); const M = new THREE.Mesh(g, PM); M.castShadow = M.receiveShadow = true; M.frustumCulled = false; return M;
}
function scatter(G) { // loose rock along the foot of the cliffs and the breakwater, grass and sea pinks above
  const A = { rockA: [], rockB: [], rockC: [], dune: [], iceplant: [] }; let q = 0; for (let i = 0; i < LINE.length; i += 1) { const [x, z, k] = LINE[i]; if (k !== 'r' || Math.abs(x) > 330) continue; const a = LINE[Math.max(0, i - 1)], b = LINE[Math.min(LINE.length - 1, i + 1)], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, ox = -(b[1] - a[1]) / l, oz = (b[0] - a[0]) / l, h = s => hash(i, s); if (i % 3 === 0) { const d = 1.6 + 3.6 * h(1), K = ['rockA', 'rockB', 'rockB', 'rockC'][h(2) * 4 | 0]; A[K].push([x + ox * d, SEA - .25 + (K === 'rockC' ? -.5 : 0), z + oz * d, h(3) * 6.28, .55 + .75 * h(4)]); } if (Math.abs(x) > 232) continue; if (i % 4 === 1 && !(x > 105 && x < 128)) { const d = -.3 - 1.1 * h(5); A.iceplant.push([x + ox * d, .0, z + oz * d, h(6) * 6.28, .8 + .7 * h(7)]); } if (i % 5 === 2) { const d = -1.4 - 2.4 * h(8); A.dune.push([x + ox * d, 0, z + oz * d, h(9) * 6.28, .7 + .6 * h(10)]); } }
  for (let i = 0, s = 0; i < MOLE.length - 1; i++) { const [a, b] = MOLE[i], [c, d] = MOLE[i + 1], l = Math.hypot(c - a, d - b), ox = -(d - b) / l, oz = (c - a) / l; for (; s < l; s += 2.9) { const t = s / l, x = a + (c - a) * t, z = b + (d - b) * t, h = k => hash(x, z + k); A.rockC.push([x, SEA - .15, z, h(1) * 6.28, [.95, .62 + .1 * h(2), .95]]); for (const e of [-1, 1]) A[h(e + 4) < .5 ? 'rockA' : 'rockB'].push([x + ox * e * (2.9 + h(3)), SEA - .15, z + oz * e * (2.9 + h(3)), h(e + 6) * 6.28, .8 + .5 * h(e + 8)]); } s -= l; }
  for (const [x, z] of [[67.6, 8.4], [70.6, 11], [115.6, 11], [118, 7.4], [121, 16.5], [125.6, 15], [129, 9], [128.8, 2], [128.6, -5]]) A[['rockA', 'rockB', 'rockC'][Math.abs(x | 0) % 3]].push([x, SEA - .3, z, x, .8]);
  for (let i = 0; i < 46; i++) { const x = 67 + 50 * hash(i, 31), z = -14.6 - 1.6 * hash(i, 32) + (x < 70 || x > 113 ? 14 * hash(i, 34) : 0); A.dune.push([x, land(x, z) - .05, z, i, .8 + .5 * hash(i, 33)]); }
  for (const k in A) { const m = put(k, A[k], { cast: k !== 'iceplant' }); m.userData.keep = 1; G.add(m); }
}
// ---------- trees: [kind, x, z, size, height, cut by]
function groves() {
  const T = [], R = (() => { let s = 4099; return () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296; })(), ok = (x, z, r) => T.every(t => (t[1] - x) ** 2 + (t[2] - z) ** 2 > r * r), add = (k, x, z, s, r = 6) => { if (!ok(x, z, r)) return; const t = [k, x, z, s, 0], K = [x - 96, z - 20]; if (K[1] > -100 && K[1] < -44) { if (K[0] > -93 && K[0] < -45) t.cut = ['park', 3]; else if (K[0] > 45 && K[0] < 93) t.cut = ['park', 4]; } if (K[0] > -31 && K[0] < -3 && K[1] < -93) t.cut = ['park', 7]; T.push(t); };
  for (const [x, z, s] of [[-57, 31, .9], [-62, 42, 1.05], [-74.5, 47, .95], [-103.5, 35, .9], [-104.5, 44, 1.1], [-136, 24, .85], [-131, 58.6, 1], [-88, 79, .8], [-112, 74, .85], [-84, -18, .95], [-82, -28, 1.1], [-110, -24, .9], [-131, -11, .95], [-142, -18, 1.1], [-158, -15, .95], [-190, -8, 1], [-207, 2, .9], [-193, -24, 1.1], [-46, -24, .95], [-38, -22.5, .85], [122, -21.4, .8], [71, -23.4, .62], [229, -19, .9], [238, -6, .8], [-28.5, -24, .8], [25, -24, .9], [34, -22.5, .75], [-60.5, -4.6, .62]]) { add(8, x, z, s, 3); if (x === -131 && z > 50 || x === -136) T[T.length - 1].cut = ['mini', 1]; }
  for (let i = 0; i < 900 && T.length < 190; i++) { const x = -228 + 468 * R(), z = -87 + 51 * R(); if (Math.abs(x - 96) < 50 && z < -24) continue; if (Math.abs(x - 96) < 9) continue; if (x > -52 && x < 6 && z > -50 && R() < .5) continue; add(R() < .55 ? 8 : R() < .5 ? 4 : 6, x, z, (.75 + .5 * R()) * (z > -50 ? .85 : 1), 7.5); }
  for (let i = 0; i < 1500 && T.length < 470; i++) { const x = -330 + 660 * R(), z = -114 - 125 * Math.pow(R(), 1.2); add([4, 5, 6, 8, 8][R() * 5 | 0], x, z, .8 + .5 * R(), 8.5); }
  for (let i = 0; i < 300; i++) { const s = R() < .5 ? -1 : 1, x = s * (228 + 100 * R()), z = -90 + 95 * R(); if (shore(x, z) > 7) add([8, 8, 6][R() * 3 | 0], x, z, .8 + .4 * R(), 11); }
  return T;
}
// ---------- opening the place for the first time
export const loadCoast = () => COAST.ready || (COAST.ready = (async () => {
  await loadSet('coast').catch(() => loadSet('coast')); COAST.group.clear(); survey(); const px = new Uint16Array(GW * GH * 2), hf = THREE.DataUtils.toHalfFloat; for (let i = 0; i < SD.length; i++) { px[i * 2] = hf(SD[i]); px[i * 2 + 1] = hf(FD[i]); } const t = new THREE.DataTexture(px, GW, GH, THREE.RGFormat, THREE.HalfFloatType); t.magFilter = t.minFilter = THREE.LinearFilter; t.needsUpdate = true; LANDU.uShore.value = t;
  const xs = [-1500, -800, -460], zs = [-1100, -500]; for (let x = -345; x <= 345; x += 3) xs.push(x); xs.push(460, 800, 1500); for (let z = -260; z < -112; z += 6) zs.push(z); for (let z = -112; z <= 99; z += z < -36 ? 4 : 3) zs.push(z); const P = new Float32Array(xs.length * zs.length * 3), I = []; let k = 0; for (const z of zs) for (const x of xs) { P[k++] = x; P[k++] = land(cl(x, -345, 345), Math.max(z, -300)); P[k++] = z; } const nx = xs.length; for (let j = 0; j < zs.length - 1; j++) for (let i = 0; i < nx - 1; i++) { const a = j * nx + i; if (zs[j] > 4 && xs[i] > -46 && xs[i + 1] < 62 || Math.max(shore(xs[i], zs[j]), shore(xs[i + 1], zs[j]), shore(xs[i], zs[j + 1]), shore(xs[i + 1], zs[j + 1])) < -14) continue; I.push(a, a + nx, a + 1, a + 1, a + nx, a + nx + 1); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals(); const M = new THREE.Mesh(g, paint(new THREE.MeshStandardMaterial({ roughness: 1, metalness: 0 }), LANDC, BUMP)); M.receiveShadow = true; M.frustumCulled = false;
  const S = COAST.sea = new THREE.Mesh(new THREE.PlaneGeometry(3400, 1700).rotateX(-PI / 2).translate(0, SEA, 810), paint(new THREE.MeshStandardMaterial({ roughness: .2, metalness: 0, transparent: true, depthWrite: false, envMapIntensity: .8 }), SEAC, WAVE)); S.receiveShadow = true; S.frustumCulled = false; S.renderOrder = -2;
  COAST.group.add(M, S, faces()); scatter(COAST.group); COAST.trees = groves();
})().catch(e => { COAST.ready = null; throw e; }));
// stepping in and out of the place: heights, lights and colours follow
export function atCoast(on) {
  COAST.group.visible = on; setHeight(on ? footing : null); U.uLiv.value = on ? 1 : 0; on ? (U.uZv.value.set(-140, 128, -32, 6), U.uZp.value.set(50, 142, -72, -28)) : (U.uZv.value.set(-52, 52, -34, -4), U.uZp.value.set(-46, 46, -92, -48));
}
export function groundwork(u, S) { pave(u, S.coaches.length); LANDU.uBeach.value = u.beach ? 1 : 0; LANDU.uHarb.value = u.marina || 0; }
// ---------- what stands by the sea. p puts a model down, at true coordinates
export const FL = [[149, 4, 7.4, -6, 'a'], [172, 6, 7.4, -6, 'b'], [201.5, 5, 9, -5, 'c']]; // the harbour's three walkways: x, pairs of berths, spacing, first berth
export const BERTHS = FL.flatMap(([x, n, d, z0, k]) => Array.from({ length: n * 2 }, (_, i) => [x + (i & 1 ? 1 : -1) * (k === 'c' ? 10.4 : 6.4), z0 + (i >> 1) * d + (k === 'c' ? 2.4 : 1.9), i & 1 ? PI / 2 : -PI / 2, k])), CRUISE = l => [[131.6, 9], [131.6, 9], [132.9, 12], [134.2, 44]][l];
export function seaside(S, u, p, hit, lamp, L, V) {
  const q = (k, x, z, r = 0, s = 1, y) => p(k, x, y ?? footing(x, z), z, r, s);
  // the range, out on the water
  if (u.targets === 1) TARGETS.forEach(([x, z, r]) => p('ringfloat', x, SEA, z, 0, r / 3.4)); if (u.targets > 1) TARGETS.forEach(([x, z, r], i) => p('isle', x, SEA, z, i * 1.7, r / 7));
  for (let z = 10; z < 178; z += u.field ? 11 : 33) for (const s of [-1, 1]) p('buoy', s * 45.6, SEA, z, 0, 1.5); for (let x = -36; x < 40; x += u.field ? 12 : 36) p('buoy', x, SEA, 175, 0, 1.5);
  if (u.lights) { for (const s of [-1, 1]) for (const z of [22, 74, 126]) { p('dolphin', s * 47.4, SEA, z); p('flood', s * 47.4, SEA + 1.36, z, -s * PI / 2.4); } for (const s of [-1, 1]) p('flood', s > 0 ? 39.6 : -38.6, 0, -10.9, -s * .3); hit('lights', 39.6, -10.9, 2); for (const z of [14, 46, 78, 110]) for (const x of [-26, 0, 26]) lamp(x, z, 26); }
  if (u.picker > 2) { p('dock7', -49.2, SEA, 9.6, 0, .8); hit('picker', -49.2, 9.6, 3); }
  // the pier is there from the start; what stands on it comes later
  p('pier', 60, .02, 4.02); for (const [x, z] of [[50.7, 19.8], [69.3, 19.8], [56.5, 23.5], [63.5, 23.5], [50.7, 42.8], [69.3, 42.8], [60, 42.8]]) lamp(x, z, 4.6); for (let i = 0; i < 6; i++) if (Math.abs(i - 2.5) > 1) q('searail', 51.6 + i * 3.3, 4.2 - .4);
  // the lighthouse
  p(u.light ? 'lhouse' : 'lhouse0', LIGHT[0], 0, LIGHT[1]); hit('light', LIGHT[0], LIGHT[1], 5); if (u.light) { lamp(LIGHT[0], LIGHT[1] + 4, 8); for (const [x, z] of [[-112.4, 22], [-112.2, 46], [-108.6, 62]]) { p('lamp', x, 0, z); lamp(x, z, 5); } for (const [x, z, r] of [[-106.4, 88, .5], [-97, 91.4, -.1], [-90.6, 85, -.95]]) { q('searail', x, z, r); q('searail', x + 3 * Math.cos(r), z - 3 * Math.sin(r), r); } q('bench', -103.5, 86.6, PI - .5); q('bench', -93, 86.4, PI + .6); }
  // the beach
  if (u.beach) { const n = u.beach > 1 ? 12 : 6; for (let i = 0; i < n; i++) q('bhut' + 'ABCD'[i % 4], 71.4 + i * 3.94, -15.1); for (let i = 0; i < n; i++) { const [x, z] = SANDS[i]; q(u.beach > 1 ? 'loungeset' : 'deckset', x, z, (hash(i, 2) - .5) * .24); } if (u.beach > 2) for (let i = 12; i < 18; i++) q('cabana', SANDS[i][0], SANDS[i][1], 0); q('guard', 94, 3.4, .1); hit('beach', 82, -10, 9); hit('beach', 101, -9, u.beach > 1 ? 9 : 5); if (u.beach > 2) { q('beachbar', 78, 4.6 - 1.6, 0, .9, land(78, 2) + .05); lamp(78, 3, 6); } for (const x of [72, 84, 96, 108]) { p('lamp', x, 0, -20.6); lamp(x, -19, 5); } }
  // the harbour
  if (u.marina) {
    for (let w = 0; w < u.marina; w++) { const [x, n, d, z0, k] = FL[w], len = Math.ceil((n * d + 6) / 7); p('gangway', x, SEA, -8.6); for (let i = 0; i < len; i++) p('dock7', x, SEA, -2.6 + i * 7); for (let i = 0; i < n; i++) for (const s of [-1, 1]) p('finger', x, SEA, z0 + i * d + (k === 'c' ? 5.6 : 4.6), s > 0 ? 0 : PI, k === 'c' ? [1.45, 1, 1] : 1); lamp(x, 6, 7); lamp(x, 22, 7); hit('marina', x, 8, 12); }
    p('harbour', 140, 0, -20.4); hit('marina', 140, -20, 4); lamp(139, -16.6, 5); const [bx, bz] = MOLE[MOLE.length - 1]; p('beacon', bx, SEA + 1.5, bz); lamp(bx, bz, 6); for (let x = 150; x < [0, 162, 184, 222][u.marina]; x += 9) { p('lamp', x, 0, -17.2); lamp(x, -16, 5); }
  }
  if (u.cruise) { p('gangway', 128.4, SEA, -8.6); for (let i = 0; i < [0, 3, 4, 9][u.cruise]; i++) p('dock7', 128.4, SEA, -2.6 + i * 7); hit('cruise', ...CRUISE(u.cruise), 8); lamp(128.4, 4, 7); }
  garden(S, u, q, p, hit, lamp);
}
function garden(S, u, q, p, hit, lamp) { // planting, lamps and benches along the front and out on the headland
  const g = u.garden || 0; for (const x of [-15.5, 15.5]) p('bench', x, 0, -13.4); q('bench', -56.4, -15.6, .3); q('searail', -50.8, 2.2, 1.45);
  if (!g) return; const bed = g > 1 ? 'bed2' : 'bed'; for (const x of [-28.9, -6.6, 6.6, 28.9]) { p('lamp', x, 0, -16); lamp(x, -14.6, 5.5); } for (const s of [-1, 1]) for (let i = 0; i < 4; i++) p(bed, s * (14 + i * 2.1), 0, -17, 0); for (const x of [-12.4, 12.8, 22.8, -22.8]) p('topiary', x, 0, -17, 0, .85);
  for (const [x, z] of [[-48, -16], [-60, -14.2], [-75, -11.4], [-90, -11.4], [49, -27.2], [42.4, -18]]) { p('lamp', x, 0, z); lamp(x, z + 1, 5.5); } for (const [x, z, r] of [[-45, -16.2, 0], [-51, -15.6, .1], [-79, -10.9, .1], [-87, -10.8, -.2], [46, -26.8, .6], [41.8, -21.4, 1.3]]) p(bed, x, 0, z, r);
  if (u.club) for (const s of [-1, 1]) { for (let i = 0; i < 3; i++) p(bed, -66 + s * (8.6 + i * 2.05), 0, -15.4 - i * .5, -s * .2); p('topiary', -66 + s * 3.8, 0, -16.6); p('topiary', -66 + s * 3.8, 0, -11.4, 0, .9); }
  if (u.grill) for (const [x, z, r] of [[50.6, -6.4, .9], [69.6, -6.4, -.9]]) p('bed2', x, 0, z, r, 1.1);
  if (g > 1) { p('clock', 31.4, 0, -16.2); for (const x of [-32.4, -18, 18]) p('topiary', x, 0, -16.8); for (const [x, z] of [[-47.4, -12], [-60, -10.4], [-74.4, -7.8]]) p('bench', x, 0, z, PI + .1); }
  if (g > 2) { p('fountain', 0, 0, -17.2); hit('garden', 0, -17.2, 3.6); lamp(0, -17.2, 7); for (let i = 0; i < 10; i++) { const a = (i + .5) / 10 * PI * 2; if (Math.abs(Math.sin(a)) < .93) p('bed2', Math.cos(a) * 4.9, 0, -17.2 + Math.sin(a) * 4.9, -a + PI / 2, .8); } } else hit('garden', 0, -17, 3);
}
// ---------- planting: lawns and beds on the headland, scrub under the pines, nothing on the sand or the car park
let GR = null; const BARE = [[2, -96, 190, -26.5], [64, -24, 132, 60], [-400, -130, 400, -96]], inb = (x, z, [a, b, c, d]) => x > a && x < c && z > b && z < d;
PLANTS.rules.coast = { seed: 23, trees: [8, 3, 8, 7, 3, 6], open: (x, z) => { GR ||= greens(); if (BARE.some(b => inb(x, z, b)) || GR.some(b => inb(x, z, b))) return -1; return Math.min(4, shore(x, z) - 3.4); }, grounds: [[[-212, -46, 212, 84], 1.25, VILLAGE], [[-232, -95, 232, -44], 2.6, WOODS]] };
