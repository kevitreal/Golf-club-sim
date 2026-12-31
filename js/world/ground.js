// The land: one draped mesh whose shader paints grass, holes, bunkers, water, paths and the range from distance fields.
import * as THREE from '../three.js';
import { U, LIT, loadTex, base, track } from './models.js';
export const LAND = { ready: null, holes: [], trees: [], lakes: [] };
const X0 = -360, Z0 = -170, W = 720, D = 400; let HM = null, NX = 0, NZ = 0;
export const GU = { uA: { value: null }, uB: { value: null }, uC: { value: null }, uN: { value: null }, uTurf: { value: null }, uWat: { value: null }, uHid: { value: null }, uHole: { value: new Float32Array(18) }, uOwn: { value: new THREE.Vector4(0, 0, 0, 0) }, uField: { value: 0 }, uCourse: { value: 0 }, uPave: { value: 0 }, uPark: { value: 0 }, uPutt: { value: 0 }, uChip: { value: 0 }, uTg: { value: [0, 0, 0, 0].map(() => new THREE.Vector4()) }, uWarm: { value: new THREE.Color(1, 1, 1) }, uDry: { value: 0 }, uSky: { value: new THREE.Color(.4, .55, .7) }, uSel: { value: new THREE.Vector4(0, 0, 0, 0) } };
export function height(x, z) { if (!HM) return 0; const u = Math.min(NX - 1.001, Math.max(0, (x - X0) / 2)), v = Math.min(NZ - 1.001, Math.max(0, (z - Z0) / 2)), i = u | 0, j = v | 0, a = u - i, b = v - j, k = j * NX + i; return ((HM[k] * (1 - a) + HM[k + 1] * a) * (1 - b) + (HM[k + NX] * (1 - a) + HM[k + NX + 1] * a) * b) * 9 / 32767; }
const b64 = s => { if (Uint8Array.fromBase64) return Uint8Array.fromBase64(s); const t = atob(s), u = new Uint8Array(t.length); for (let i = 0; i < u.length; i++) u[i] = t.charCodeAt(i); return u; };
export const TARGETS = [[-15, 40, 5.5, 50], [13, 76, 7, 100], [-10, 113, 8, 150], [17, 150, 8.5, 200]]; // x, z, radius, yards on the board
const FRAG = `
uniform sampler2D uA,uB,uC,uN,uTurf,uWat,uHid;uniform float uHole[18];uniform vec4 uOwn;uniform float uField,uCourse,uPave,uPark,uPutt,uChip,uDry,uNight,uWet,uTime;uniform vec4 uTg[4];uniform vec3 uWarm,uSky;uniform vec4 uSel;varying vec3 vWp;float gW,gS,gR;
float sdf(float v){return (v-.5)*16.;}
float aa(float d,float w){return clamp(d/max(w,.02)+.5,0.,1.);}
float ell(vec2 p,vec2 c,vec2 r,float t){p-=c;float s=sin(t),k=cos(t);p=vec2(p.x*k+p.y*s,-p.x*s+p.y*k);return (1.-length(p/r))*min(r.x,r.y);}
float bx(vec2 p,vec4 b,float r){vec2 c=(b.xy+b.zw)*.5,h=(b.zw-b.xy)*.5,q=abs(p-c)-h+r;return -(length(max(q,0.))+min(max(q.x,q.y),0.)-r);}
float hsh(vec2 p){return fract(sin(dot(p,vec2(41.3,289.1)))*43758.5);}`;
const MAIN = `
vec2 P=vWp.xz,uv=(P-vec2(${X0}.,${Z0}.))/vec2(${W}.,${D}.);uv.y=1.-uv.y;float inM=step(0.,uv.x)*step(uv.x,1.)*step(0.,uv.y)*step(uv.y,1.);float fw=max(fwidth(P.x),fwidth(P.y));float e=max(fw,.10);
vec3 A=texture2D(uA,uv).rgb,B=texture2D(uB,uv).rgb,C=texture2D(uC,uv).rgb,N=texture2D(uN,uv).rgb;if(inM<.5){A=vec3(0.);B=vec3(0.);C=vec3(0.,sdf(1.)*0.+ (abs(P.x)<4.4&&P.y<0.?.55:0.),0.);N=vec3(.5);}
float n0=sdf(N.b)/3.2;vec3 t1=texture2D(uTurf,P*.31).rgb,t2=texture2D(uTurf,P*.043+.3).rgb,t3=texture2D(uTurf,P*.0091+.7).rgb;float l1=t1.g/.105,l2=t2.g/.105,l3=t3.g/.105;float tx=mix(1.,l1,clamp(1.2-fw*2.2,.25,1.)*.85)*mix(1.,l2,.55)*mix(1.,l3,.5);
vec2 hu=(P-vec2(${X0}.,${Z0}.))/vec2(${W}.,${D}.);int hi=int(texture2D(uHid,hu).r*255.+.5);float built=inM>.5?uHole[min(hi,17)]:0.;
float vill=smoothstep(-6.,3.,bx(P,vec4(-76.,-92.,68.,196.),10.)),own=max(vill,P.x>0.?uOwn.x:uOwn.y);float mk=smoothstep(.55,1.,built),dig=smoothstep(.02,.2,built)*(1.-mk);
// rough and meadow
vec3 rough=mix(vec3(.118,.150,.042),vec3(.105,.168,.050),clamp(n0*.5+.5,0.,1.)),meadow=mix(vec3(.235,.205,.088),vec3(.150,.165,.060),clamp(n0*.8+.5+l3*.2-.2,0.,1.));
vec3 c=mix(meadow,rough,own*(P.x>0.?1.:1.)*(.55+.45*max(vill,mk)));c*=mix(vec3(1.),vec3(1.32,1.10,.72),uDry*(1.-.5*mk));gR=.95;gW=0.;gS=1.;
float str=0.,sh=1.;
// hole stripes run along play, alternate every 5 m
float fd=sdf(A.r),gd=sdf(A.g),sd=sdf(A.b),td=sdf(B.b),wd=sdf(B.r),pd=sdf(B.g);
float sq=uCourse;vec2 dp=vec2(P.x+P.y,P.x-P.y)*.7071;float st1=smoothstep(-.35-e*.2,.35+e*.2,sin(dp.x*.72)),st2=smoothstep(-.35,.35,sin(dp.y*.72));float stripe=mix(st1,abs(st1-st2),step(2.5,sq));
vec3 fair=mix(mix(vec3(.108,.182,.044),vec3(.075,.180,.046),min(1.,sq*.5)),vec3(.062,.176,.050),max(0.,sq-2.)),first=mix(vec3(.100,.165,.042),vec3(.088,.170,.044),min(1.,sq));
fair*=1.+(stripe-.5)*(.16+.09*sq);
float f1=aa(fd+1.6,e+.5)*mk,f2=aa(fd,e)*mk;c=mix(c,first,f1*.8);c=mix(c,fair,f2);sh=mix(sh,.55,f2);
float tt=aa(td,e)*mk;c=mix(c,vec3(.080,.200,.052)*(1.+(smoothstep(-.2,.2,sin(P.x*3.)) -.5)*.12),tt);sh=mix(sh,.35,tt);
float col=aa(gd+1.1,e)*mk,gg=aa(gd,e)*mk;vec3 grn=mix(vec3(.128,.232,.066),vec3(.112,.252,.082),min(1.,sq*.5));float gst=smoothstep(-.2,.2,sin(dp.x*2.6));grn*=1.+(gst-.5)*(.07+.03*sq);c=mix(c,fair*1.08,col);c=mix(c,grn,gg);sh=mix(sh,.12,gg);
// range field
float rf=bx(P,vec4(-45.6,0.,45.6,175.),2.),rin=aa(rf,e);float wear=smoothstep(22.,0.,P.y);float patchy=smoothstep(.72,1.72,l3*.92+l2*.26+n0*.14+wear*.42);
vec3 r0=mix(vec3(.112,.160,.044),vec3(.226,.196,.086),patchy)*(1.+(smoothstep(-.3,.3,sin(P.x*1.0472))-.5)*.07),r1=mix(vec3(.098,.172,.044),vec3(.150,.176,.058),patchy*.35),r2=vec3(.070,.178,.046)*(1.+(smoothstep(-.12-e*.1,.12+e*.1,sin(P.x*1.0472))-.5)*.30);
vec3 rc=mix(mix(r0,r1,clamp(uField,0.,1.)),r2,clamp(uField-1.,0.,1.));c=mix(c,rc,rin);sh=mix(sh,mix(1.,.55,clamp(uField-1.,0.,1.)),rin);
for(int i=0;i<4;i++){vec4 T=uTg[i];if(T.w>0.&&distance(P,T.xy)<T.z*2.6){float a=atan(P.y-T.y,P.x-T.x),r=T.z*(1.+.07*sin(a*3.+T.x)+.04*sin(a*5.+T.y)),q=r-distance(P,T.xy);c=mix(c,vec3(.082,.186,.05),aa(q+1.3,e));vec3 g3=vec3(.128,.245,.075)*(1.+(smoothstep(-.2,.2,sin(P.x*2.4))-.5)*.08);c=mix(c,g3,aa(q,e));sh=mix(sh,.15,aa(q,e));
float b=max(ell(P,T.xy+vec2(-T.z*1.22,-T.z*.62),vec2(2.9,1.7),.7),ell(P,T.xy+vec2(T.z*1.18,-T.z*.75),vec2(2.4,1.6),-.6));float bb=aa(b+.02*l1,e);c=mix(c,vec3(.60,.52,.37)*(.94+.08*l1),bb);sh=mix(sh,.2,bb);c*=1.-.35*aa(b+.22,e)*(1.-bb);}}
// practice greens beside the bays
if(P.x<-44.&&P.x>-76.&&P.y>-2.&&P.y<62.){float a=atan(P.y-19.,P.x+62.);float p0=mix(ell(P,vec2(-61.,17.),vec2(8.,7.),0.),max(max(ell(P,vec2(-61.,14.),vec2(9.5,7.),0.),ell(P,vec2(-62.,23.),vec2(7.5,7.),.2)),ell(P,vec2(-60.,19.),vec2(8.,9.),0.)),step(1.5,uPutt))+.35*sin(a*4.);if(uPutt>.5){c=mix(c,vec3(.080,.185,.05),aa(p0+1.3,e));c=mix(c,vec3(.118,.248,.078)*(1.+(smoothstep(-.2,.2,sin(dp.x*2.6))-.5)*.10),aa(p0,e));sh=mix(sh,.12,aa(p0,e));}
if(uChip>.5){float g=ell(P,vec2(-62.,48.),vec2(8.,7.),.3)+.3*sin(atan(P.y-48.,P.x+62.)*3.);float b=ell(P,vec2(-55.5,42.5),vec2(3.2,1.9),-.7);if(uChip>1.5)b=max(b,max(ell(P,vec2(-69.5,43.),vec2(3.,1.8),.8),ell(P,vec2(-60.,57.5),vec2(3.6,1.7),.1)));c=mix(c,vec3(.082,.188,.05),aa(g+3.2,e)*.9);c=mix(c,vec3(.122,.245,.078),aa(g,e));sh=mix(sh,.15,aa(g,e));float bb=aa(b,e);c*=1.-.35*aa(b+.25,e)*(1.-bb);c=mix(c,vec3(.62,.54,.38)*(.94+.08*l1),bb);sh=mix(sh,.2,bb);}}
// earthworks
vec3 dirt=vec3(.235,.150,.085)*(.8+.35*l2)*(.92+.12*l1);float dz=max(aa(fd+3.,2.),max(aa(gd+3.5,2.),aa(td+2.,1.)))*dig*inM;c=mix(c,dirt,dz*.92);sh=mix(sh,.4,dz);
// sand
float sb=aa(sd+.05*l1,e)*max(mk,dig);c*=1.-.38*aa(sd+.28,e)*(1.-sb)*mk;vec3 sand=mix(vec3(.50,.40,.25),vec3(.74,.68,.55),clamp(uCourse*.5,0.,1.))*(.93+.09*l1)*(1.+.05*sin(dot(P,vec2(9.,4.))));c=mix(c,sand,sb);sh=mix(sh,.15,sb);
// cart path
float pp=aa(pd,e)*mk;c*=1.-.18*aa(pd+.25,e)*mk;c=mix(c,vec3(.43,.38,.30)*(.94+.08*l1),pp);sh=mix(sh,.1,pp);
// village paving: worn slab, then brick
float vp=sdf(C.r),va=aa(vp,e)*step(.5,inM);vec3 pav=vec3(.36,.33,.28)*(.92+.10*l2);vec2 bk=P*vec2(3.2,3.2);
if(uPave<.5){float ck=smoothstep(.985,1.,l2*.8+l3*.22);pav=mix(vec3(.34,.29,.215)*(.86+.16*l1),pav,.5);}
if(uPave>1.5){vec2 q=P*2.2;float k=mod(floor(q.x)+floor(q.y),2.);vec2 w=k<.5?vec2(q.x,q.y*2.):vec2(q.x*2.,q.y),f=fract(w);float j=smoothstep(0.,.07+fw*3.,min(min(f.x,1.-f.x),min(f.y,1.-f.y)*1.));float v=hsh(floor(w)+k*17.);vec3 br=mix(vec3(.335,.130,.085),vec3(.43,.20,.135),v);pav=mix(br,vec3(.36,.15,.10),clamp(fw*9.-.2,0.,1.));pav*=mix(1.,.62+.38*j,clamp(1.2-fw*9.,0.,1.));float ed=aa(vp,e)-aa(vp-.34,e);pav=mix(pav,vec3(.60,.56,.47),ed);}
else if(uPave>.5){vec2 q=fract(P*.6);float j=smoothstep(0.,.03+fw,min(min(q.x,1.-q.x),min(q.y,1.-q.y)));pav=vec3(.44,.40,.33)*(.95+.09*hsh(floor(P*.6)))*mix(1.,.72+.28*j,clamp(1.3-fw*4.,0.,1.));}
c=mix(c,pav,va);sh=mix(sh,.06,va);
// asphalt, painted bays
float ta=max(sdf(C.g),uPark>.5?sdf(C.b):-8.),tz=aa(ta,e);if(inM<.5)tz=aa(4.2-abs(P.x),e)*step(P.y,0.);vec3 asp=mix(vec3(.128,.122,.115)*(.75+.4*l2),vec3(.070,.072,.076)*(.92+.12*l1),clamp(uPark,0.,1.));
float ln=0.;vec2 lp=P;if(abs(P.x)<(30.5)||(uPark>.5&&P.x>0.&&P.x<61.)){float gx=abs(fract((P.x)/3.)-.5)*3.;float inr=max(step(abs(P.y+49.2),2.5),max(step(abs(P.y+60.7),2.5),step(abs(P.y+65.7),2.5)));ln=(1.-aa(abs(P.x-floor(P.x/3.+.5)*3.)-.06,max(fw,.05)))*inr*step(abs(P.x),30.4);ln=max(ln,(1.-aa(abs(P.y+63.2)-.06,max(fw,.05)))*step(abs(P.x),30.2));}
float rl=(1.-aa(abs(P.x)-.07,max(fw,.05)))*step(P.y,-79.)*step(.5,fract(P.y*.16));asp=mix(asp,vec3(.62,.60,.52),max(ln*mix(.45,.9,min(uPark,1.)),rl*.8));c=mix(c,asp,tz);sh=mix(sh,.05,tz);c*=1.-.25*(aa(ta+.35,e)-tz)*(1.-tz);
// water
float ww=aa(wd,e);if(ww>0.){vec3 wt=texture2D(uWat,P*.05+vec2(uTime*.010,uTime*.006)).rgb-.5,wu=texture2D(uWat,P*.13-vec2(uTime*.013,-uTime*.009)).rgb-.5;float dpt=smoothstep(0.,6.,wd);vec3 wc=mix(vec3(.10,.115,.055),vec3(.012,.052,.060),dpt);wc+=uSky*(.13+.10*clamp(.5+wt.r*1.6+wu.g*1.2,0.,1.));wc+=vec3(.16)*smoothstep(.22,.42,wt.r+wu.r)*(1.-uNight);c=mix(c,wc,ww);gW=ww;sh=mix(sh,0.,ww);}
c*=1.-.45*(aa(wd+.9,.9)*(1.-ww))*step(.5,inM);
c=mix(c,c*uWarm,clamp(sh*1.4+.15,0.,1.)*(1.-gW));c*=mix(1.,tx,sh*.9+.05);c*=mix(1.,.72,uWet*(1.-gW));gR=mix(mix(.95,.42,uWet*(1.-sh)),.08,gW);gS=sh;
if(uSel.w>0.){float q=uSel.z-distance(P,uSel.xy);c=mix(c,vec3(.85,.66,.28),(aa(q,e)-aa(q-.35-fw,e))*uSel.w);}
diffuseColor.rgb=c;`;
export async function loadGround() {
  const [A, B, C, N, T, V, J] = await Promise.all([loadTex('land_a.webp', { nomip: 0 }), loadTex('land_b.webp'), loadTex('land_c.webp'), loadTex('land_n.webp'), loadTex('turf_col.webp', { srgb: 1, repeat: 1, aniso: 4 }), loadTex('water.webp', { repeat: 1 }), track(fetch(base + 'land.json').then(r => r.json()))]);
  Object.assign(LAND, { holes: J.holes, trees: J.trees, lakes: J.lakes }); [NX, NZ] = J.n; const hb = b64(J.height); HM = new Int16Array(hb.buffer, hb.byteOffset, hb.byteLength / 2);
  const hd = b64(J.hid), ht = new THREE.DataTexture(hd, J.hidn[0], J.hidn[1], THREE.RedFormat); ht.magFilter = ht.minFilter = THREE.NearestFilter; ht.unpackAlignment = 1; ht.needsUpdate = true;
  GU.uA.value = A; GU.uB.value = B; GU.uC.value = C; GU.uN.value = N; GU.uTurf.value = T; GU.uWat.value = V; GU.uHid.value = ht;
  const g = new THREE.BufferGeometry(), xs = [-1400, -800, -480], zs = [-900, -420]; for (let x = X0; x <= X0 + W; x += 3) xs.push(x); xs.push(480, 800, 1400); for (let z = Z0; z <= Z0 + D; z += 3) zs.push(z); zs.push(Z0 + D, 330, 600, 1100); const P = new Float32Array(xs.length * zs.length * 3), I = []; let k = 0;
  for (const z of zs) for (const x of xs) { P[k++] = x; P[k++] = (x < X0 || x > X0 + W || z < Z0 || z > Z0 + D) ? 0 : height(x, z) - (x > -75 && x < 67 && z > -90 && z < 195 ? 0 : 0); P[k++] = z; }
  const nx = xs.length; for (let j = 0; j < zs.length - 1; j++) for (let i = 0; i < nx - 1; i++) { const a = j * nx + i; I.push(a, a + nx, a + 1, a + 1, a + nx, a + nx + 1); } g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals();
  const m = new THREE.MeshStandardMaterial({ roughness: 1, metalness: 0 }); m.onBeforeCompile = s => {
    Object.assign(s.uniforms, U, GU); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWp;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvWp=(modelMatrix*vec4(position,1.)).xyz;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec3 uLit;' + FRAG).replace('#include <map_fragment>', MAIN).replace('#include <roughnessmap_fragment>', 'float roughnessFactor=gR;')
      .replace('#include <normal_fragment_maps>', `vec3 nn=vec3((N.r*255.-128.)/127.,0.,(N.g*255.-128.)/127.);nn.y=sqrt(max(.05,1.-dot(nn.xz,nn.xz)));if(gW>.5)nn=normalize(vec3((texture2D(uWat,P*.09+uTime*.012).r-.5)*.18,1.,(texture2D(uWat,P*.09-uTime*.010).g-.5)*.18));vec3 gt=texture2D(uTurf,P*.31).rgb;nn.xz+=(vec2(texture2D(uTurf,P*.31+vec2(.004,0.)).g,texture2D(uTurf,P*.31+vec2(0.,.004)).g)-gt.g)*gS*1.1*clamp(1.-fw*3.,0.,1.);normal=normalize((viewMatrix*vec4(nn,0.)).xyz);`)
      .replace('#include <lights_fragment_end>', LIT('vWp'));
  }; const M = new THREE.Mesh(g, m); M.receiveShadow = true; M.frustumCulled = false; return M;
}
