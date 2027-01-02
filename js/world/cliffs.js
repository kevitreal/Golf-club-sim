// The fourth club's land: two courses on a cliff, with the sea along the bottom. What lies where was worked out once by art/cliffland.py; this file puts it on show.
// Loaded the first time somebody goes there.
import * as THREE from '../three.js';
import { U, LIT, base, track, loadTex, loadSet, pack, leafMat, SETS, PM } from './models.js';
import { GU, FRAG, setHeight } from './ground.js';
import { HOLES36, PLOTS, VILLAS4, LAKES4, RIM, STACKS4 } from '../sim/cliffplan.js';
const PI = Math.PI, cl = (v, a = 0, b = 1) => v < a ? a : v > b ? b : v, sm = (a, b, t) => { t = cl((t - a) / (b - a)); return t * t * (3 - 2 * t); };
export const DEEP = -26, CLIFF = { group: new THREE.Group(), ready: null, trees: [], sea: null, tiles: [], wood: [], holes: HOLES36 };
const X0 = -880, Z0 = -440, NX = 1760, NZ = 620; let HM = null, SD = null, WD = null, BE = null, LK = null, LO = null, HID = null, A4 = null, B4 = null;
// ---------- reading the pictures back into numbers: one dot to the metre, two bytes to a number
async function dots(n) { const im = await track(fetch(base + n).then(r => r.blob())), b = await createImageBitmap(im, { colorSpaceConversion: 'none', premultiplyAlpha: 'none' }), c = document.createElement('canvas'); c.width = b.width; c.height = b.height; const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(b, 0, 0); return x.getImageData(0, 0, b.width, b.height); }
const pairs = (P, lo, k) => { const d = P.data, o = new Float32Array(d.length / 4); for (let i = 0, j = 0; i < o.length; i++, j += 4) o[i] = (d[j] * 256 + d[j + 1]) / k + lo; return o; }, third = (P, c) => { const d = P.data, o = new Uint8Array(d.length / 4); for (let i = 0; i < o.length; i++) o[i] = d[i * 4 + c]; return o; };
const at = (M, x, z) => { const u = cl(x - X0 - .5, 0, NX - 1.001), v = cl(z - Z0 - .5, 0, NZ - 1.001), i = u | 0, j = v | 0, a = u - i, b = v - j, k = j * NX + i; return (M[k] * (1 - a) + M[k + 1] * a) * (1 - b) + (M[k + NX] * (1 - a) + M[k + NX + 1] * a) * b; };
const hash = (a, b = 0) => { const s = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return s - Math.floor(s); };
const vn = (x, z) => { const i = Math.floor(x), j = Math.floor(z), u = x - i, v = z - j, a = u * u * (3 - 2 * u), b = v * v * (3 - 2 * v); return (hash(i, j) * (1 - a) + hash(i + 1, j) * a) * (1 - b) + (hash(i, j + 1) * (1 - a) + hash(i + 1, j + 1) * a) * b; };
// how high the grass stands. Past the edge of the map the hills go on by themselves
export function grass(x, z) { if (!HM) return 0; const ox = Math.max(0, Math.abs(x) - 878), oz = Math.max(0, -438 - z), h = at(HM, x, z); if (!ox && !oz) return h; const q = Math.hypot(ox, oz), r = .5 * vn(x / 210, z / 210) + .5 * vn(x / 90 + 7, z / 90); return h + sm(0, 700, oz) * (70 + 90 * r) + sm(0, 260, q) * 14 * (r - .5) * 2 + sm(0, 900, ox) * sm(60, -500, z) * 60 * r; }
export const edge = (x, z) => SD ? at(SD, x, z) : 9, surf = (x, z) => WD ? at(WD, x, z) : -9, sandy = (x, z) => BE ? at(BE, x, z) / 255 : 0;
const shoreY = (x, z) => DEEP + cl(-surf(x, z) * .165, -3, 4.4); // the beaches climb gently from the water to the foot of the cliff
export const footing = (x, z) => { const d = edge(x, z); if (d > .4) return grass(x, z); return sandy(x, z) > .25 ? shoreY(x, z) : DEEP; };
// what the drawing says about a spot: metres inside the fairway, green, sand, tee, cart path, road (less than nought outside)
export const marks = (x, z) => { const i = Math.round((x - X0) * 2 - .5), j = Math.round((z - Z0) * 2 - .5); if (i < 0 || j < 0 || i >= NX * 2 || j >= NZ * 2) return [-8, -8, -8, -8, -8, -8]; const k = (j * NX * 2 + i) * 4, f = v => (v / 255 - .5) * 16, a = A4.data, b = B4.data; return [f(a[k]), f(a[k + 1]), f(a[k + 2]), f(b[k]), f(b[k + 1]), f(b[k + 2])]; };
const cell = (M, x, z) => M[cl(z - Z0 | 0, 0, NZ - 1) * NX + cl(x - X0 | 0, 0, NX - 1)], lotin = (x, z) => (cell(LO, x, z) / 255 - .5) * 16, lakein = (x, z) => (cell(LK, x, z) / 255 - .5) * 16; export const holeAt = (x, z) => cell(HID, x, z);
// ---------- painting. The helpers (sdf, aa, bx, hsh) are the home club's
export const CU = { uA: { value: null }, uB: { value: null }, uHid: { value: null }, uL4: { value: null }, uM4: { value: null }, uRock: { value: null }, uPav: { value: null }, uNine: { value: new THREE.Vector4(1, 1, 1, 1) }, uLots: { value: null }, uPv: { value: new THREE.Vector4(-150, -280, 300, 400) }, uSun: { value: new THREE.Vector3(0, 1, 0) } };
const MAPS = `uniform sampler2D uL4,uM4,uRock;uniform vec4 uNine,uPv;uniform sampler2D uLots;uniform vec3 uSun;
const vec2 M0=vec2(${X0}.,${Z0}.),MS=vec2(${NX}.,${NZ}.);vec2 mapuv(vec2 p){return clamp((p-M0)/MS,vec2(.0004),vec2(.9996));}
float vno(vec2 p){return texture2D(uWat,p).r;}`;
const LANDC = `
vec2 P=vWp.xz,uv=mapuv(P),tv=vec2(uv.x,1.-uv.y);float fw=max(fwidth(P.x),fwidth(P.y)),e=max(fw,.10);vec4 L4=texture2D(uL4,uv),M4=texture2D(uM4,uv);float rim=L4.r;
vec3 t1=texture2D(uTurf,P*.31).rgb,t2=texture2D(uTurf,P*.043+.3).rgb,t3=texture2D(uTurf,P*.0091+.7).rgb;float l1=t1.g/.105,l2=t2.g/.105,l3=t3.g/.105;
if(rim<.55+(l2-1.)*.9+(l1-1.)*.5)discard;
float tx=mix(1.,l1,clamp(1.2-fw*2.2,.25,1.)*.85)*mix(1.,l2,.55)*mix(1.,l3,.5),n0=(l3-1.)*1.6+(l2-1.)*.7,inM=step(abs(P.x),879.)*step(-439.,P.y),sh=1.;gR=.95;gW=0.;gS=1.;
vec3 A=texture2D(uA,tv).rgb,B=texture2D(uB,tv).rgb;if(inM<.5){A=vec3(0.);B=vec3(0.);}int hi=int(texture2D(uHid,uv).r*255.+.5);float built=hi<9?uNine.x:hi<18?uNine.y:hi<27?uNine.z:uNine.w,mk=smoothstep(.55,1.,built),dig=smoothstep(.02,.2,built)*(1.-mk);
float fd=sdf(A.r),gd=sdf(A.g),sd=sdf(A.b),td=sdf(B.r),pd=sdf(B.g),rd=sdf(B.b),lk=M4.b*16.-8.,lt=(M4.a-.5)*16.;vec2 dp=vec2(P.x+P.y,P.x-P.y)*.7071;
// the wild ground: pine needles and fern in the west, pale gold fescue in the east, sea pinks and ice plant along the edge
float east=smoothstep(-60.,120.,P.x+n0*30.),up=smoothstep(-150.,-330.,P.y);
vec3 wood=mix(vec3(.088,.118,.042),vec3(.190,.150,.080),clamp((l3-.85)*1.3+(l2-1.)*.7,0.,1.)),fesc=mix(vec3(.320,.262,.118),vec3(.190,.190,.074),clamp(n0*.55+.40,0.,1.));fesc*=.90+.20*smoothstep(.7,1.35,texture2D(uTurf,vec2(dp.x*.09,dp.y*.021)).g/.105);
vec3 c=mix(wood,fesc,east*(1.-up*.75));vec3 head=mix(vec3(.165,.175,.066),vec3(.285,.240,.105),clamp(.5+n0*.9,0.,1.));c=mix(c,head,smoothstep(34.,8.,rim+n0*9.)*.8);
c*=mix(vec3(1.),vec3(1.26,1.08,.76),uDry*(1.-.4*mk));
float nearp=max(max(fd,gd),max(td,sd));float ro=smoothstep(-7.9,-3.2,nearp+n0*1.1);vec3 rough=mix(vec3(.108,.150,.044),vec3(.092,.168,.048),clamp(n0*.5+.5,0.,1.));c=mix(c,rough,ro*max(mk,.25)*(1.-.25*east));
// ice plant and thrift, in drifts near the drop, and bare ochre ground where nothing holds on
{float ip=texture2D(uWat,P*.027).r+texture2D(uWat,P*.11+.4).g*.45-.72,zone=smoothstep(10.5,5.,rim)*smoothstep(-.8,-2.4,max(fd,pd))*inM;float im=smoothstep(.02,.10,ip+.06)*zone;vec3 ice=mix(vec3(.095,.165,.060),vec3(.215,.115,.075),smoothstep(.9,1.25,l2*.8+l1*.25));ice=mix(ice,vec3(.50,.14,.30),smoothstep(1.28,1.5,l1)*.75*clamp(1.5-fw*3.,0.,1.));ice=mix(ice,vec3(.62,.50,.12),smoothstep(1.3,1.5,t1.r/.085)*step(.52,hsh(floor(P*.09)))*.6*clamp(1.5-fw*3.,0.,1.));c=mix(c,ice,im*.92);sh=mix(sh,.7,im);
float bare=smoothstep(3.0,1.1,rim+(l2-1.)*2.2+(l1-1.)*.7+ip*2.5)*inM;c=mix(c,mix(vec3(.330,.262,.170),vec3(.240,.200,.145),clamp(l2*.8-.3,0.,1.))*(.9+.14*l1),bare*.92);sh=mix(sh,.4,bare);}
// lots: pegged out once the street is open, dug up by the builders, then a lawn with a house on it. And low scrub in drifts over the open ground
{float sg=smoothstep(.06,.20,texture2D(uWat,P*.0105+.37).g+texture2D(uWat,P*.029).r*.30-.645+.02*n0)*(1.-smoothstep(-5.5,-3.,max(nearp,max(pd,rd))))*mix(.35,1.,east);c=mix(c,mix(vec3(.150,.165,.070),vec3(.235,.215,.098),clamp(l2*1.1-.55,0.,1.))*(.78+.28*l1),sg*.72);
vec4 Lt=texture2D(uLots,uv)*16.-8.;if(inM<.5)Lt=vec4(-8.);float e3=e+.15,sl=aa(Lt.g,e3),li=aa(Lt.r,e3),bu=aa(Lt.b+n0*.5-.6,.9);c=mix(c,mix(vec3(.135,.185,.060),vec3(.165,.190,.075),clamp(l2-.4,0.,1.)),sl*.85);c=mix(c,vec3(.72,.70,.62),(1.-aa(abs(Lt.g-.5)-.11,max(fw,.06)))*.85);c=mix(c,vec3(.250,.172,.102)*(.8+.35*l2),bu*.92);
vec3 yd=mix(vec3(.088,.172,.050),vec3(.100,.190,.056),smoothstep(-.3,.3,sin(dp.x*1.9)));c=mix(c,yd*(.95+.07*l1),li);sh=mix(sh,.55,max(li,bu));}
// the hotel's own lawns, rolled and striped down to the cliff
{float hl=min(93.-length(vec2(P.x*.98,(P.y-6.)*1.02)),rim-6.5)+n0*.6,ha=aa(hl,e+.5)*inM,hs=smoothstep(-.2,.2,sin(P.x*.9));c=mix(c,mix(vec3(.086,.172,.044),vec3(.070,.168,.046),hs)*(.97+.05*l1),ha);sh=mix(sh,.45,ha);}
// fairways, mown in stripes that cross on the bias
if(uFw>2.5)fd+=.9+n0*.3;if(uGr>2.5)gd+=.45;if(uBk>2.5)sd+=.25;float wv=e*.25;float s1=smoothstep(-.18-wv,.18+wv,sin(dp.x*.60)),s2=smoothstep(-.18-wv,.18+wv,sin(dp.y*.60));float stripe=uFw>1.5?abs(s1-s2):s1,amp=.15+.04*min(uFw,3.);
vec3 fair=mix(vec3(.094,.176,.044),vec3(.066,.180,.046),min(1.,uCourse*.34+uFw*.2)),first=vec3(.088,.162,.044);fair*=1.+(stripe-.5)*amp;float f1=aa(fd+(uFw>2.5?2.8:1.7),e+.35)*mk,f2=aa(fd,e)*mk;c=mix(c,first,f1*.9);c=mix(c,fair,f2);sh=mix(sh,.5,f2);
float tt=aa(td,e)*mk,tw=smoothstep(-.2,.2,sin(dp.x*3.2));if(uTe>.5)c*=1.-.25*(aa(td+.5,e+.3)*mk-tt);c=mix(c,vec3(.078,.200,.054)*(1.+(tw-.5)*.14),tt);sh=mix(sh,.3,tt);
float col=aa(gd+1.1,e)*mk,gg=aa(gd,e)*mk;vec3 grn=mix(vec3(.120,.236,.070),vec3(.104,.266,.092),min(1.,uGr*.3));float g1=smoothstep(-.2,.2,sin(dp.x*2.9)),g2=smoothstep(-.2,.2,sin(dp.y*2.9));grn*=1.+((uGr>2.5?abs(g1-g2):g1)-.5)*(.09+.02*min(uGr,3.));c=mix(c,fair*1.10,col);c=mix(c,grn,gg);sh=mix(sh,.10,gg);
// earthworks while a nine is being made
vec3 dirt=vec3(.255,.175,.105)*(.8+.35*l2)*(.92+.12*l1);float dz=max(aa(fd+3.,2.),max(aa(gd+3.5,2.),aa(td+2.,1.)))*dig*inM;c=mix(c,dirt,dz*.92);sh=mix(sh,.4,dz);
// sand: a grass lip, a shaded wall under it, raked rings on the floor
float sb=aa(sd+.06*(l1-1.),e)*mk;c*=1.-.30*aa(sd+.55,e+.25)*(1.-sb)*mk;if(uBk>1.5)c=mix(c,vec3(.230,.215,.085)*(.8+.3*l1),aa(sd+.9+n0*.4,.8)*(1.-sb)*.55*mk);float wall=1.-smoothstep(.10,.75,sd);vec3 sand=mix(vec3(.66,.56,.40),vec3(.78,.72,.60),clamp(.2+uBk*.2,0.,1.))*(.95+.06*l1);sand*=1.+.055*sin(sd*9.5+l2*1.5)*clamp(1.6-fw*9.,0.,1.);sand=mix(sand,sand*vec3(.66,.60,.52),wall*.8);c=mix(c,sand,sb);sh=mix(sh,.14,sb);
// cart paths, roads, lanes
float pp=aa(pd,e)*mk;c*=1.-.18*aa(pd+.25,e)*mk*(1.-pp);c=mix(c,vec3(.47,.42,.335)*(.94+.08*l1),pp);sh=mix(sh,.1,pp);
if(inM<.5){float rx=abs(P.y+264.-4.*sin(P.x*.004));rd=4.2-rx;}
if(abs(P.x)<83.&&P.y>-61.5)rd=-9.;float rt=aa(rd,e);c=mix(c,vec3(.36,.32,.235)*(.85+.2*l2),aa(rd+.9,e+.25)*.7);vec3 asp=vec3(.088,.088,.090)*(.90+.14*l2)*(.94+.08*l1);float lw=max(fw,.07);if(P.y<-240.&&P.y>-284.){asp=mix(asp,vec3(.62,.45,.10),(1.-aa(abs(rd-4.05)-.09,lw))*step(3.3,rd));asp=mix(asp,vec3(.66,.64,.58),(1.-aa(abs(rd-.42)-.07,lw))*.85);}c=mix(c,asp,rt);sh=mix(sh,.06,rt);
// the resort's own paving, from the picture drawn when something new is built
{vec2 pu=(P-uPv.xy)/uPv.zw;float vp=all(greaterThan(pu,vec2(.004)))&&all(lessThan(pu,vec2(.996)))?(texture2D(uPav,pu).r-.5)*8.:-4.,va=aa(vp,e);vec2 q=P*.62;q.x+=.5*mod(floor(q.y),2.);vec2 f=fract(q);float j=smoothstep(0.,.03+fw,min(min(f.x,1.-f.x),min(f.y,1.-f.y)));vec3 pav=mix(vec3(.47,.41,.32),vec3(.56,.50,.40),hsh(floor(q)))*(.95+.07*l1)*mix(1.,.76+.24*j,clamp(1.3-fw*4.,0.,1.));pav=mix(pav,vec3(.40,.33,.25),(aa(vp,e)-aa(vp-.34,e))*.9);c*=1.-.16*aa(vp+.3,e+.2)*(1.-va);c=mix(c,pav,va);sh=mix(sh,.06,va);}
// ponds
float ww=aa(lk,e)*inM;if(ww>0.){vec3 wt=texture2D(uWat,P*.05+vec2(uTime*.010,uTime*.006)).rgb-.5,wu=texture2D(uWat,P*.13-vec2(uTime*.013,-uTime*.009)).rgb-.5;vec3 wc=mix(vec3(.085,.110,.060),vec3(.012,.050,.058),smoothstep(0.,5.,lk));wc+=uSky*(.13+.10*clamp(.5+wt.r*1.6+wu.g*1.2,0.,1.));c=mix(c,wc,ww);gW=ww;sh=mix(sh,0.,ww);}c*=1.-.40*(aa(lk+.9,.9)*(1.-ww))*inM;
c=mix(c,c*uWarm,clamp(sh*1.4+.15,0.,1.)*(1.-gW));c*=mix(1.,tx,sh*.9+.05);c*=mix(1.,.72,uWet*(1.-gW));c*=mix(1.,M4.g*1.0,.0);gR=mix(mix(.95,.42,uWet*(1.-sh)),.08,gW);gS=sh;
if(uSel.w>0.){float q=uSel.z-distance(P,uSel.xy);c=mix(c,vec3(.85,.66,.28),(aa(q,e)-aa(q-.35-fw,e))*uSel.w);}
diffuseColor.rgb=c;`;
const LANDN = `{vec2 g=(texture2D(uM4,mapuv(P)).rg-.5)*2.;vec3 wn=normalize(vec3(g.x,sqrt(max(.05,1.-dot(g,g))),g.y));if(inM<.5)wn=normalize(vGn);vec3 gt=texture2D(uTurf,P*.31).rgb;vec2 nn=(vec2(texture2D(uTurf,P*.31+vec2(.004,0.)).g,texture2D(uTurf,P*.31+vec2(0.,.004)).g)-gt.g)*gS*1.1*clamp(1.-fw*3.,0.,1.);if(gW>.5)wn=normalize(vec3((texture2D(uWat,P*.06+uTime*.01).rg-.5)*.2,1.).xzy);normal=normalize((viewMatrix*vec4(wn+vec3(nn.x,0.,nn.y),0.)).xyz);}`;
// ---------- the rock: beds of ochre, cream and rust over dark wet stone, grass hanging over the lip, sea birds on the stacks
const ROCKC = `
vec3 Q=vWp,N3=normalize(vGn);float fw=length(fwidth(Q));vec3 bl=pow(abs(N3),vec3(4.));bl/=bl.x+bl.y+bl.z;
#define TRI(s) (texture2D(uRock,Q.zy*s).rgb*bl.x+texture2D(uRock,Q.xz*s).rgb*bl.y+texture2D(uRock,Q.xy*s).rgb*bl.z)
vec3 r1=TRI(.052),r2=TRI(.19);float hgt=Q.y+${-DEEP}.,lo=texture2D(uWat,Q.xz*.008).r,mid=texture2D(uWat,Q.xz*.031+.3).g;float y=Q.y+.07*Q.x+.05*Q.z+(lo-.5)*13.+(r1.g-.5)*1.1;
float b=y*.62,i=floor(b),f=fract(b),h1=hsh(vec2(i,3.)),h2=hsh(vec2(i+1.,3.)),hb=mix(h1,h2,smoothstep(.72,1.,f)),thin=smoothstep(.35,.65,sin(y*7.3+h1*9.)*.5+.5);
vec3 c=mix(vec3(.400,.278,.160),vec3(.505,.380,.235),smoothstep(.2,.75,hb));c=mix(c,vec3(.375,.205,.110),smoothstep(.72,.9,hb)*.80);c=mix(c,vec3(.580,.475,.325),smoothstep(.88,.98,h1)*.6);c=mix(c,vec3(.255,.205,.155),smoothstep(.30,.05,hb)*.8);c*=.93+.12*thin;
c=mix(c,c*vec3(.82,.80,.80),smoothstep(.35,.75,mid));c*=.60+.72*r1.r;c*=.74+.46*r2.r;c*=1.-.52*r1.b*.9;c*=1.-.28*r2.b*clamp(1.4-fw*3.,0.,1.);
// the older stone at the foot is nearly black, and wet as high as the swell reaches
float foot=smoothstep(8.5,3.2,hgt+(r1.g-.5)*5.+(lo-.5)*5.)*(1.-vAo.z*.75);vec3 dk=mix(vec3(.118,.110,.100),vec3(.200,.178,.150),r1.g)*(.55+.8*r1.r)*(.75+.45*r2.r);c=mix(c,dk,foot*.9);
float wl=2.1+.9*sin(uTime*.8+Q.x*.17)*.5+(r1.g-.5)*1.6,wt=smoothstep(wl+.7,wl-.5,hgt);c*=mix(1.,.52,wt);c=mix(c,vec3(.085,.098,.045)*(.6+.8*r2.r),smoothstep(1.5,.5,hgt+(r1.g-.5)*1.4)*.75);c=mix(c,vec3(.46,.44,.39)*(.6+.7*r2.r),smoothstep(.55,0.,abs(hgt-wl-.7-(r2.g-.5)*.9))*.28*(1.-vAo.z));
// lichen, then whatever grows on ledges and over the edge
c=mix(c,vec3(.44,.31,.10)*(.7+.5*r2.r),smoothstep(.60,.78,mid+r2.g*.18)*smoothstep(.15,.6,N3.y)*smoothstep(9.,14.,hgt)*.5);
float land=vAo.y,gr=smoothstep(.50,.74,N3.y+(r1.g-.5)*.5+(mid-.5)*.5)*smoothstep(7.,13.,hgt+(mid-.5)*8.),top=smoothstep(.45,.95,land+(r1.g-.5)*.8);gr=max(gr*.9,top*smoothstep(.05,.45,N3.y+(r2.g-.5)*.5));float s_=1.-step(.02,land);
vec3 gc=mix(vec3(.118,.150,.050),vec3(.250,.215,.090),clamp(r1.g*1.3-.15+(mid-.5)*1.5,0.,1.));gc=mix(gc,vec3(.190,.100,.066),smoothstep(.55,.8,r2.g)*.45);gc*=.62+.62*r2.r;c=mix(c,gc,clamp(gr,0.,1.)*mix(1.,.55,s_));
float gu=s_*smoothstep(.25,.7,N3.y)*smoothstep(3.5,6.,hgt)*smoothstep(.42,.72,r1.g+(r2.g-.5)*.7+(mid-.5)*.5);c=mix(c,vec3(.60,.585,.53)*(.72+.35*r2.r),gu*.72);
c*=mix(1.,.72,uWet);gR=mix(mix(.96,.34,wt),.5,uWet);gS=1.-gr;gW=0.;diffuseColor.rgb=c;`;
const ROCKN = `{vec3 a1=vec3(0.);float k=.012;vec3 q=Q*.052;float h0=texture2D(uRock,q.zy).r*bl.x+texture2D(uRock,q.xz).r*bl.y+texture2D(uRock,q.xy).r*bl.z;
vec3 d=vec3(texture2D(uRock,q.xz+vec2(k,0.)).r*bl.y+texture2D(uRock,q.xy+vec2(k,0.)).r*bl.z+texture2D(uRock,q.zy).r*bl.x,texture2D(uRock,q.zy+vec2(0.,k)).r*bl.x+texture2D(uRock,q.xy+vec2(0.,k)).r*bl.z+texture2D(uRock,q.xz).r*bl.y,texture2D(uRock,q.zy+vec2(k,0.)).r*bl.x+texture2D(uRock,q.xz+vec2(0.,k)).r*bl.y+texture2D(uRock,q.xy).r*bl.z)-h0;
vec3 w=normalize(N3-(d-N3*dot(d,N3))*3.4*(.35+.65*gS));normal=normalize((viewMatrix*vec4(w,0.)).xyz);}`;
// ---------- beaches
const SANDC = `
vec2 P=vWp.xz,uv=mapuv(P);float fw=max(fwidth(P.x),fwidth(P.y)),e=max(fw,.10);vec4 L4=texture2D(uL4,uv);float d=-L4.g,by=L4.b;vec3 t1=texture2D(uTurf,P*.31).rgb,t2=texture2D(uTurf,P*.043+.3).rgb;float l1=t1.g/.105,l2=t2.g/.105;
float rip=.5+.5*sin(d*4.2+l2*5.+P.x*.5);vec3 c=mix(vec3(.56,.455,.300),vec3(.655,.545,.375),clamp(l2*.9-.35,0.,1.))*(.955+.05*l1)*(1.-.05*rip*smoothstep(20.,6.,d));
float run=1.6*sin(uTime*.42+P.x*.045)+.6*sin(uTime*.9+P.x*.13),wet=smoothstep(7.,2.4,d-run*.7);c=mix(c,vec3(.335,.275,.195),wet*.86);float wr=abs(d-9.5-2.*texture2D(uWat,P*.02).r*3.+2.);c=mix(c,vec3(.17,.135,.075),smoothstep(.55,.1,wr)*smoothstep(.95,1.25,l1)*.7);
float pe=smoothstep(2.2,.2,-L4.r-3.+ (l2-1.)*4.-2.);c=mix(c,vec3(.36,.30,.225)*(.7+.35*l1),smoothstep(-9.5,-5.,L4.r+(l2-1.)*3.)*.7);
c*=mix(1.,.72,uWet);gR=mix(.95,.30,wet);gS=1.-wet;gW=0.;diffuseColor.rgb=c;`;
const SANDN = `{vec3 gt=texture2D(uTurf,P*.31).rgb;vec2 nn=(vec2(texture2D(uTurf,P*.31+vec2(.004,0.)).g,texture2D(uTurf,P*.31+vec2(0.,.004)).g)-gt.g)*gS*.9*clamp(1.-fw*3.,0.,1.);normal=normalize(normal+(viewMatrix*vec4(nn.x,0.,nn.y,0.)).xyz);}`;
// ---------- the sea
const SEAC = `
vec2 P=vWp.xz;float fw=max(fwidth(P.x),fwidth(P.y));float inM=step(abs(P.x),878.)*step(P.y,178.);vec4 L4=texture2D(uL4,mapuv(P));float d=L4.g,by=L4.b*inM;float ox=max(abs(P.x)-878.,0.),oz=max(P.y-178.,0.);d+=max(oz,0.)+ox*.0;if(d<-2.5)discard;
vec3 w1=texture2D(uWat,P*.021+vec2(uTime*.0045,uTime*.006)).rgb-.5,w2=texture2D(uWat,P*.083+vec2(-uTime*.011,uTime*.009)).rgb-.5,w3=texture2D(uWat,P*.0061+vec2(uTime*.0016,-uTime*.001)).rgb-.5,w4=texture2D(uWat,P*.0017+.2).rgb-.5;float swl=w1.r+w2.g*.7;
float q=d+w3.r*16.+w1.b*4.,shal=exp(-max(q,0.)*mix(.085,.045,by));
vec3 deep=mix(vec3(.006,.052,.098),vec3(.010,.082,.128),clamp(.5+w4.r*2.+w3.b,0.,1.)),mid=vec3(.012,.165,.205),lite=vec3(.080,.345,.335);vec3 c=mix(deep,mid,clamp(shal*1.55,0.,1.));c=mix(c,lite,clamp(shal*1.75-.80,0.,1.)*mix(.75,1.,by));
// kelp beds off the points, and the dark of the reef
float ke=smoothstep(.10,.26,w4.g*1.3+texture2D(uWat,P*.011+.5).g-.5+.06)*smoothstep(8.,18.,d)*smoothstep(95.,40.,d)*(1.-by);c=mix(c,vec3(.016,.062,.052)+.018*w1.r,ke*.50*(.45+.9*clamp(w1.g+.5,0.,1.)));
float reef=smoothstep(.05,.3,texture2D(uWat,P*.035+.1).b-.5)*smoothstep(16.,3.,d)*(1.-by);c*=1.-.38*reef;
// long swells roll in, bending round to meet the shore
float ph=mix(P.y*.095+P.x*.028,d*.15,smoothstep(70.,12.,d))+w3.g*5.+uTime*mix(.30,.42,0.);float cr=pow(.5+.5*sin(ph),6.);c+=vec3(.020,.050,.055)*cr*smoothstep(0.,14.,d)*(1.-.6*ke);
c+=uSky*(.040+.055*clamp(.5+swl*1.3,0.,1.));c+=vec3(.11)*smoothstep(.29,.48,swl)*(1.-uNight)*clamp(1.1-fw*1.3,.0,1.);
// white water: a lace apron on every rock, streaks drawn back out, rollers on the sand
float pul=.5+.5*sin(uTime*.62+P.x*.045+P.y*.03+w3.r*6.),lace=abs(w1.g+w2.r*.9+w2.b*.4),ap=mix(1.5,5.6,pul*pul)+w3.b*5.;
float fo=smoothstep(ap,ap*.2,d+w2.g*2.2)*mix(.45,1.,smoothstep(.02,.20,lace+.10*pul)),back=smoothstep(17.,5.,d+w1.r*9.)*smoothstep(.070,.0,lace)*smoothstep(.0,.25,w3.g+.20)*.75;fo=max(fo,back)*(1.-by);
if(by>.02){float wb=1.6*sin(uTime*.42+P.x*.045)+.6*sin(uTime*.9+P.x*.13),z=d+wb*.7,s=0.;for(int k=0;k<3;k++){float t=fract(uTime*.050+float(k)*.333),z2=mix(34.,.8,t),am=smoothstep(0.,.22,t)*smoothstep(1.,.86,t),br=smoothstep(-.34,.10,w3.g+w1.g*.5+t*.55-.15);float wd2=mix(.7,2.8,t),lead=smoothstep(wd2*.35,0.,z2-(z+w1.r*3.))*smoothstep(-wd2*2.6,0.,z2-(z+w1.r*3.)-0.);s=max(s,lead*br*am*mix(.55,1.,smoothstep(.0,.16,lace)));c+=vec3(.02,.09,.085)*smoothstep(2.4,.0,abs(z-z2-1.6+w1.r*3.))*am;}
float ed=smoothstep(1.0+w2.r*1.2,.1,abs(z-.3-w1.g*1.6));s=max(s,ed*.9);s=max(s,smoothstep(.060,.0,lace)*smoothstep(13.,2.,z)*.55);fo=mix(fo,s,smoothstep(.02,.3,by));}
fo=max(fo,smoothstep(.37,.43,w1.r+w3.r*.5+w2.r*.3)*smoothstep(40.,110.,d)*.45*clamp(1.6-fw*.5,.2,1.));
c=mix(c,vec3(.84,.89,.885),clamp(fo,0.,1.)*.92);
float wbr=1.6*sin(uTime*.42+P.x*.045)+.6*sin(uTime*.9+P.x*.13);float a=mix(smoothstep(-1.6,.6,d),clamp(smoothstep(-.9,9.,d+wbr*.5)*.72+.20+fo,0.,1.)*smoothstep(-2.,-.5,d+wbr*.45),by);if(oz>0.||ox>0.)a=1.;
float hz=smoothstep(700.,2400.,length(P-cameraPosition.xz));c=mix(c,uSky*.55+vec3(.02,.06,.09),hz*.55);
diffuseColor.rgb=c;diffuseColor.a=a;gR=mix(mix(.24,.40,clamp(fw*1.2,0.,1.)),.85,clamp(fo*1.4,0.,1.));`;
const SEAN = `vec2 wn=(texture2D(uWat,P*.083+vec2(-uTime*.011,uTime*.009)).rg-.5)*.26+(texture2D(uWat,P*.021+vec2(uTime*.0045,uTime*.006)).rg-.5)*.30;wn+=vec2(.028,.095)*cos(ph)*.55;wn*=clamp(1.15-fw*1.1,.16,1.);normal=normalize((viewMatrix*vec4(wn.x,1.,wn.y,0.)).xyz);`;
const DECL = '#include <common>\nuniform vec4 uLit,uZv,uZp,uCou;uniform float uBow;varying vec3 vGn;varying vec4 vAo;' + FRAG + MAPS;
function paint(m, body, normal, rock) {
  m.customProgramCacheKey = () => 'cliff' + body.length + (rock ? 'r' : ''); m.onBeforeCompile = s => {
    Object.assign(s.uniforms, U, GU, CU); s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>\nvarying vec3 vWp,vGn;varying vec4 vAo;${rock ? 'attribute vec4 ao;' : ''}`).replace('#include <begin_vertex>', `#include <begin_vertex>\nvWp=(modelMatrix*vec4(position,1.)).xyz;vGn=normal;vAo=${rock ? 'ao' : 'vec4(1.)'};`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', DECL).replace('#include <map_fragment>', body).replace('#include <roughnessmap_fragment>', 'float roughnessFactor=gR;').replace('#include <normal_fragment_maps>', normal).replace('#include <lights_fragment_end>', LIT('vWp')).replace('#include <aomap_fragment>', rock ? 'reflectedLight.indirectDiffuse*=mix(vec3(.30,.28,.30),vec3(1.05),vAo.x);reflectedLight.directDiffuse*=mix(.35,1.,smoothstep(.05,.55,vAo.x));reflectedLight.indirectSpecular*=vAo.x*vAo.x;' : '');
  }; return m;
}
// ---------- the grass: squares of ground, each drawn finely near by and plainly from afar, with a skirt so that no gap shows between them
const TS = 88, QN = 44, FI = []; // metres to a square, and steps across it
function index(n) { const I = [], w = QN + 1, k = QN / n, a = (i, j) => j * k * w + i * k; for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) I.push(a(i, j), a(i, j + 1), a(i + 1, j), a(i + 1, j), a(i, j + 1), a(i + 1, j + 1)); const e = w * w; for (let s = 0; s < 4; s++) for (let i = 0; i < n; i++) { const p = q => s === 0 ? a(q, 0) : s === 1 ? a(q, n) : s === 2 ? a(0, q) : a(n, q), t = q => e + s * w + q * k, A = p(i), B = p(i + 1), C = t(i), D = t(i + 1); s === 0 || s === 3 ? I.push(A, B, C, B, D, C) : I.push(A, C, B, B, C, D); } return new THREE.BufferAttribute(new Uint16Array(I), 1); }
function tile(x0, z0, M) {
  const w = QN + 1, P = new Float32Array((w * w + 4 * w) * 3), N = new Float32Array(P.length); let k = 0, on = 0, lo = 1e9, hi = -1e9; const st = TS / QN, put = (x, z, o) => { const y = grass(x, z) - o; P[k] = x; P[k + 1] = y; P[k + 2] = z; N[k + 1] = 1; k += 3; if (!o) { lo = Math.min(lo, y); hi = Math.max(hi, y); if (edge(x, z) > -1) on = 1; } };
  for (let j = 0; j < w; j++) for (let i = 0; i < w; i++) put(x0 + i * st, z0 + j * st, 0); for (let s = 0; s < 4; s++) for (let i = 0; i < w; i++) put(x0 + (s === 2 ? 0 : s === 3 ? TS : i * st), z0 + (s === 0 ? 0 : s === 1 ? TS : i * st), 1.6); if (!on) return;
  const pa = new THREE.BufferAttribute(P, 3), na = new THREE.BufferAttribute(N, 3), G = FI.map(ix => { const g = new THREE.BufferGeometry(); g.setAttribute('position', pa); g.setAttribute('normal', na); g.setIndex(ix); g.boundingSphere = new THREE.Sphere(new THREE.Vector3(x0 + TS / 2, (lo + hi) / 2, z0 + TS / 2), Math.hypot(TS * .71, (hi - lo) / 2 + 1)); g.boundingBox = new THREE.Box3(new THREE.Vector3(x0, lo, z0), new THREE.Vector3(x0 + TS, hi, z0 + TS)); return g; });
  const m = new THREE.Mesh(G[1], M); m.receiveShadow = true; m.userData.own = 1; m.userData.G = G; m.userData.c = [x0 + TS / 2, z0 + TS / 2]; CLIFF.tiles.push(m); CLIFF.group.add(m);
}
function beyond(M) { // the country round about, for the far distance
  const xs = [], zs = []; for (const a of [-4200, -3200, -2500, -2000, -1600, -1350, -1180, -1060, -960, -879.4]) xs.push(a); for (let x = -792; x < 800; x += 88) xs.push(x); for (const a of [879.4, 960, 1060, 1180, 1350, 1600, 2000, 2500, 3200, 4200]) xs.push(a); for (const a of [-2600, -2000, -1600, -1300, -1080, -900, -760, -650, -560, -490, -438.4, -360, -280, -200, -130, -70, -20, 20, 50, 80]) zs.push(a);
  const P = [], I = [], w = xs.length, sh = x => 52 + 70 * (vn(x / 420 + 3, 1) - .4) + 26 * (vn(x / 130, 5) - .5); for (const z of zs) for (const x of xs) { const o = Math.max(0, Math.abs(x) - 880), s = o ? sh(x) * sm(0, 90, o) + 50 * (1 - sm(0, 90, o)) : 200, d = s - z; P.push(x, o && d < 24 ? Math.max(DEEP - 4, grass(x, z) * sm(-6, 24, d) - 31 * (1 - sm(-6, 24, d))) : grass(x, z), z); }
  for (let j = 0; j < zs.length - 1; j++) for (let i = 0; i < w - 1; i++) { if (xs[i] >= -880 && xs[i + 1] <= 880 && zs[j] >= -439) continue; const a = j * w + i; I.push(a, a + w, a + 1, a + 1, a + w, a + w + 1); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals(); const m = new THREE.Mesh(g, M); m.userData.own = 1; m.receiveShadow = false; CLIFF.group.add(m);
}
async function rocks(M) {
  const [H, b] = await pack('cliffrock'); for (const r of H) { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Int16Array(b, r.p, r.n * 4), 4, true)); g.setAttribute('normal', new THREE.BufferAttribute(new Int8Array(b, r.m, r.n * 4), 4, true)); g.setAttribute('ao', new THREE.BufferAttribute(new Uint8Array(b, r.a, r.n * 4), 4, true)); g.setIndex(new THREE.BufferAttribute(r.b ? new Uint32Array(b, r.ix, r.i) : new Uint16Array(b, r.ix, r.i), 1)); g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1.5); g.boundingBox = new THREE.Box3(new THREE.Vector3(-1, -1, -1), new THREE.Vector3(1, 1, 1)); const m = new THREE.Mesh(g, M); m.position.set(...r.c); m.scale.setScalar(r.s); m.castShadow = m.receiveShadow = true; m.userData.own = 1; CLIFF.group.add(m); }
}
function lip(M) { // a strip of ground just under the edge, so that no daylight shows where turf meets stone
  const P = [], I = [], A = [], n = RIM.length; RIM.forEach(([x, z], i) => { const a = RIM[Math.max(0, i - 2)], b = RIM[Math.min(n - 1, i + 2)], dx = b[0] - a[0], dz = b[1] - a[1], l = Math.hypot(dx, dz) || 1, nx = dz / l, nz = -dx / l; for (const [o, d] of [[6, .30], [1.6, .42], [.7, 1.1], [1.3, 9]]) { const X = x + nx * o, Z = z + nz * o; P.push(X, grass(X, Z) - d, Z); A.push(d > 5 ? .4 : .9, d > 5 ? 0 : 1, 0, 1); } if (i) for (let k = 0; k < 3; k++) { const q = (i - 1) * 4 + k; I.push(q, q + 1, q + 4, q + 1, q + 5, q + 4); } });
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('ao', new THREE.Float32BufferAttribute(A, 4)); g.setIndex(I); g.computeVertexNormals(); const m = new THREE.Mesh(g, M); m.receiveShadow = true; m.userData.own = 1; CLIFF.group.add(m);
}
// which lots are for sale, being built on, or have somebody's lawn on them. T: 0 nothing, 1 for sale, 2 builders in, 3 lived in
let LT = null, ltex = null, lkey = ''; export function lotLawns(T, near = []) { // near: villas that have a lawn of their own
  const k = T.join('') + near.length; if (k === lkey) return; lkey = k; if (!LT) { LT = new Uint8Array(NX * NZ * 4); ltex = new THREE.DataTexture(LT, NX, NZ, THREE.RGBAFormat); ltex.magFilter = ltex.minFilter = THREE.LinearFilter; CU.uLots.value = ltex; } LT.fill(0);
  [...PLOTS, ...near.map(([x, z, r]) => [0, x + 9 * Math.sin(r), z + 9 * Math.cos(r), r, 19, 19])].forEach(([, a, b, r, w, deep], n) => { const st = n < T.length ? T[n] : 3; if (!st) return; const ch = st > 2 ? 0 : st > 1 ? 2 : 1, c = Math.cos(r), s = Math.sin(r), R = Math.hypot(w, deep) + 4; for (let j = Math.max(0, b - R - Z0 | 0); j < Math.min(NZ, b + R - Z0); j++) for (let i = Math.max(0, a - R - X0 | 0); i < Math.min(NX, a + R - X0); i++) { const dx = i + .5 + X0 - a, dz = j + .5 + Z0 - b, u = dx * c - dz * s, v = dx * s + dz * c, d = n < T.length ? Math.min(w / 2 - Math.abs(u), 1.6 - v, v + deep) : 10.5 - Math.hypot(u, (v + 8) * 1.05), q = (j * NX + i) * 4 + ch, e = Math.max(0, Math.min(255, Math.round((d + 8) * 15.94))); if (e > LT[q]) LT[q] = e; } }); ltex.needsUpdate = true;
}
function beach(x0, x1, z0, z1, M) { const P = [], I = [], st = 2.2, nx = Math.ceil((x1 - x0) / st) + 1, nz = Math.ceil((z1 - z0) / st) + 1; for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) { const x = x0 + i * st, z = z0 + j * st; P.push(x, shoreY(x, z), z); } for (let j = 0; j < nz - 1; j++) for (let i = 0; i < nx - 1; i++) { const x = x0 + (i + .5) * st, z = z0 + (j + .5) * st; if (edge(x, z) > 3 || surf(x, z) > 17) continue; const a = j * nx + i; I.push(a, a + nx, a + 1, a + 1, a + nx, a + nx + 1); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals(); const m = new THREE.Mesh(g, M); m.receiveShadow = true; m.userData.own = 1; CLIFF.group.add(m); }
// ---------- trees: [kind, x, z, size, , cut by]. Dense pine and cypress in the west and on the hills, open links ground in the east
const KN = ['cwmcA', 'cwmcB', 'cwmcC', 'cwmpA', 'cwmpB', 'cwmpC', 'cwscrA', 'cwscrB'], KC = ['#465a2a', '#4b5f2c', '#40552a', '#455a30', '#4c6133', '#3e5430', '#626a3a', '#6e7036'].map(h => new THREE.Color(h));
export const nineOf = k => k < 9 ? 1 : k < 18 ? 2 : k < 27 ? 3 : 4; // the order the nines are made in
function plotAt(x, z) { for (const [ph, a, b, r, w, deep] of PLOTS) { const dx = x - a, dz = z - b, c = Math.cos(r), s = Math.sin(r), u = dx * c - dz * s, v = dx * s + dz * c; if (Math.abs(u) < w / 2 + 2 && v < 4.5 && v > -deep - 3) return [ph, Math.abs(u) < w / 2 - 2 && v > -Math.min(deep, 27) ? 1 : 0, 0]; } return null; } // [street, in the way of the house]
function grove() {
  const T = [], G = new Map(), key = (x, z) => (x / 14 | 0) * 1000 + (z / 14 | 0), rd = (() => { let s = 7717; return () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296; })(), free = (x, z, r) => { const i = x / 14 | 0, j = z / 14 | 0; for (let a = -1; a < 2; a++) for (let b = -1; b < 2; b++) for (const t of G.get((i + a) * 1000 + j + b) || []) if ((t[1] - x) ** 2 + (t[2] - z) ** 2 < (r + t[6]) ** 2) return 0; return 1; };
  for (let z = -436; z < 130; z += 5.2) for (let x = -876; x < 876; x += 5.2) {
    const X = x + rd() * 5, Z = z + rd() * 5, a = rd(), b = rd(), c = rd(), d = edge(X, Z); if (d < 4) continue; const north = sm(-235, -300, Z), west = 1 - sm(-90, 130, X), clump = vn(X / 46 + 9, Z / 46) * .65 + vn(X / 19, Z / 19 + 4) * .35, scrub = X > 60 && vn(X / 37 + 40, Z / 37) > .60;
    const low = a > (scrub ? .80 : X > 80 ? .955 : .965) && d > 4.5 && (d < 60 || X > 80); let want = low ? 1 : Math.max(north * (.30 + .9 * clump), west * (.18 + 1.0 * clump) * (1 - .2 * north), (1 - west) * Math.max(0, clump - .50) * 3.0); want *= .25 + .75 * sm(5, 40, d + clump * 14); if (Math.abs(X) < 130 && Z > -118) want *= .28; if (a > want) continue;
    const [f, g, s, t, p, r] = marks(X, Z); if (r > -3.4 || lakein(X, Z) > -3) continue; const on = Math.max(f + 3.4, g + 5, s + 3, t + 3.2, p + 2.4); let cut; if (on > 0) { if (on < 2.2 || rd() > .5) continue; cut = ['holes', nineOf(holeAt(X, Z))]; }
    if (Math.hypot(X * .95, (Z - 8) * 1.05) < 104) continue; if (VILLAS4.some(v => (v[0] - X) ** 2 + (v[1] - Z) ** 2 < 120 || Math.abs(v[0] - X) < 7 && Z > v[1] && Z < v[1] + 17) || [[45, -170, 19], [-42, -108, 15], [46, -112, 29], [-4, -249, 9], [-50, -196, 27], [30, -78, 18], [-30, -80, 15], [-721, -183, 12], [670, -82, 12]].some(q => (q[0] - X) ** 2 + (q[1] - Z) ** 2 < q[2] ** 2)) continue;
    const li = lotin(X, Z); if (li > -7) { const q = plotAt(X, Z); if (q) { if (q[1] > .5 || rd() > .30) cut = ['homes', q[0] + 1]; else if (q[2]) continue; } else if (rd() > .55) continue; }
    const sea = d < 60 && Z > -70, k = sea ? (b < .42 ? 0 : b < .78 ? 1 : 2) : X > 90 && north < .5 ? (b < .35 ? 0 : b < .6 ? 2 : b < .85 ? 4 : 3) : b < .14 ? 0 : b < .26 ? 2 : b < .52 ? 3 : b < .78 ? 4 : 5, S = (.80 + .50 * c) * (d < 24 ? .78 : 1), R = (k < 3 ? 2.9 : 2.5) * S + (north > .5 ? .3 : .6); if (!free(X, Z, R)) continue; const q = low ? [b < .5 ? 6 : 7, X, Z, (X > 80 ? 1 : .7) + .8 * c, 0, , .8] : [k, X, Z, S, 0, , R]; if (cut) q.cut = cut; T.push(q); const K = key(X, Z); (G.get(K) || G.set(K, []).get(K)).push(q);
  }
  return T;
}
const DM = new THREE.Object3D(), TC = new THREE.Color();
function plantTrees(tex) {
  const M = leafMat(tex), C = {}; CLIFF.trees.forEach((t, i) => { t.i = i; (C[Math.floor((t[1] + 880) / 88) + ',' + Math.floor((t[2] + 440) / 80) + ',' + t[0]] ||= []).push(t); });
  for (const k in C) { const L = C[k], n = KN[L[0][0]], m = new THREE.InstancedMesh(SETS[n + '_'], M, L.length); L.forEach((t, j) => { stand(m, t, j, 0); const v = .80 + hash(t.i, 2) * .38; m.setColorAt(j, TC.copy(KC[t[0]]).multiplyScalar(v).offsetHSL((hash(t.i, 3) - .5) * .03, 0, 0)); }); m.customDepthMaterial = M.customDepth; m.castShadow = true; m.receiveShadow = false; m.userData.own = 1; m.userData.L = L; m.userData.G = [SETS[n], SETS[n + '_'], SETS[n + '__'] || SETS[n + '_']]; m.computeBoundingSphere(); m.userData.c = [m.boundingSphere.center.x, m.boundingSphere.center.z]; CLIFF.wood.push(m); CLIFF.group.add(m); }
}
function stand(m, t, j, off) { const [, x, z, s] = t, d = edge(x, z), w = d < 26 ? 1 - d / 26 : 0; DM.position.set(x, off ? -400 : grass(x, z) - .15, z); DM.rotation.set(-.10 * w, w > .05 || t[0] === 1 ? 1.57 + (hash(t.i, 1) - .5) * 1.5 : hash(t.i, 1) * 6.28, 0, 'XYZ'); DM.scale.set(s * (1 + .18 * w), s * (.86 + .26 * hash(t.i, 4)) * (1 - .12 * w), s * (1 + .18 * w)); DM.updateMatrix(); m.setMatrixAt(j, DM.matrix); }
export function thinWood(u) { for (const m of CLIFF.wood) { let hit = 0; m.userData.L.forEach((t, j) => { const off = !!t.cut && (u[t.cut[0]] || 0) >= t.cut[1]; if (!!t.off === off) return; t.off = off; hit = 1; stand(m, t, j, off); }); if (hit) m.instanceMatrix.needsUpdate = true; } }
// ---------- opening the place for the first time
export const loadCliff = () => CLIFF.ready || (CLIFF.ready = (async () => {
  const H = HOLES36, [a, b, h, s, w, c, A, B, R] = await Promise.all([dots('cliff_a.webp'), dots('cliff_b.webp'), dots('cliff_h.webp'), dots('cliff_s.webp'), dots('cliff_w.webp'), dots('cliff_c.webp'), loadTex('cliff_a.webp', { aniso: 4 }), loadTex('cliff_b.webp', { aniso: 4 }), loadTex('cliffstone.webp', { repeat: 1, aniso: 4 })]);
  A4 = a; B4 = b; HM = pairs(h, -40, 256); BE = third(h, 2); SD = pairs(s, -40, 256); WD = pairs(w, -16, 256); HID = third(c, 0); LK = third(c, 1); LO = third(c, 2); CU.uA.value = A; CU.uB.value = B; CU.uRock.value = R;
  const hf = THREE.DataUtils.toHalfFloat, n = NX * NZ, px = new Uint16Array(n * 4), nm = new Uint8Array(n * 4); for (let i = 0; i < n; i++) { px[i * 4] = hf(SD[i]); px[i * 4 + 1] = hf(WD[i]); px[i * 4 + 2] = hf(BE[i] / 255); px[i * 4 + 3] = hf(HM[i]); }
  for (let j = 0; j < NZ; j++) for (let i = 0; i < NX; i++) { const k = j * NX + i, dx = HM[k + (i < NX - 1 ? 1 : 0)] - HM[k - (i ? 1 : 0)], dz = HM[k + (j < NZ - 1 ? NX : 0)] - HM[k - (j ? NX : 0)], l = Math.hypot(dx, 2, dz); nm[k * 4] = Math.round((-dx / l * .5 + .5) * 255); nm[k * 4 + 1] = Math.round((-dz / l * .5 + .5) * 255); nm[k * 4 + 2] = LK[k]; nm[k * 4 + 3] = LO[k]; }
  const tx = (d, f, t, lin = 1) => { const q = new THREE.DataTexture(d, NX, NZ, f, t); q.magFilter = lin ? THREE.LinearFilter : THREE.NearestFilter; q.minFilter = q.magFilter; q.unpackAlignment = 1; q.needsUpdate = true; return q; }; CU.uL4.value = tx(px, THREE.RGBAFormat, THREE.HalfFloatType); CU.uM4.value = tx(nm, THREE.RGBAFormat, THREE.UnsignedByteType); CU.uHid.value = tx(HID, THREE.RedFormat, THREE.UnsignedByteType, 0);
  if (!CU.uPav.value) CU.uPav.value = tx1(); lotLawns(PLOTS.map(() => 0));
  for (const k of [44, 22, 11]) FI.push(index(k)); const std = (o = {}) => new THREE.MeshStandardMaterial({ roughness: 1, metalness: 0, ...o }), G = paint(std(), LANDC, LANDN), SM = paint(std(), SANDC, SANDN);
  for (let z = Z0; z < 160; z += TS) for (let x = X0; x < 880; x += TS) tile(x, z, G); beyond(G); const RM = paint(std(), ROCKC, ROCKN, 1); await rocks(RM); lip(RM); for (const q of [[-524, -396, -16, 62], [-140, -74, 26, 84], [396, 590, -26, 74], [66, 130, 24, 74]]) beach(...q, SM);
  const S = CLIFF.sea = new THREE.Mesh(new THREE.PlaneGeometry(9000, 5200).rotateX(-PI / 2).translate(0, DEEP, 2540), paint(std({ roughness: .2, transparent: true, depthWrite: false, envMapIntensity: .8 }), SEAC, SEAN)); S.receiveShadow = true; S.frustumCulled = false; S.renderOrder = -2; S.userData.own = 1; CLIFF.group.add(S);
  const [lf] = await Promise.all([loadTex('cliffleaf.webp', { srgb: 1, aniso: 4 }), loadSet('cliffwood')]); CLIFF.trees = grove(); plantTrees(lf);
})().catch(e => { CLIFF.ready = null; throw e; }));
const tx1 = () => { const t = new THREE.DataTexture(new Uint8Array(4), 1, 1); t.needsUpdate = true; return t; };
export function atCliff(on) { CLIFF.group.visible = on; if (on) setHeight(footing); }
// every frame: fine ground and full trees near the camera, plain ones far off, and nothing behind it
export function rove(cam, t, d) { const q = d < 70 ? 1 : Math.sqrt(d / 70), p = cam.position; for (const m of CLIFF.tiles) { const a = Math.hypot(m.userData.c[0] - p.x, m.userData.c[1] - p.z, p.y * .8), l = a < 210 ? 0 : a < 460 ? 1 : 2; if (m.userData.l !== l) { m.userData.l = l; m.geometry = m.userData.G[l]; } } for (const m of CLIFF.wood) { const a = Math.hypot(m.userData.c[0] - p.x, m.userData.c[1] - p.z, p.y * .7), l = a < 170 ? 0 : a < 420 ? 1 : 2; if (m.userData.l !== l) { m.userData.l = l; m.geometry = m.userData.G[l]; } m.castShadow = a < 700; } }
