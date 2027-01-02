// Everything modelled in Blender: packed files, one shared material with a stack of surface tiles.
import * as THREE from '../three.js';
export const base = new URL('../../assets/', import.meta.url).href;
export const SETS = {}, U = { uNight: { value: 0 }, uWet: { value: 0 }, uTime: { value: 0 }, uSeason: { value: new THREE.Color(1, 1, 1) }, uSnow: { value: 0 }, uLit: { value: new THREE.Vector4(0, 0, 0, 0) }, uZv: { value: new THREE.Vector4(-52, 52, -34, -4) }, uZp: { value: new THREE.Vector4(-46, 46, -92, -48) }, uCou: { value: new THREE.Vector4(1e5, 1e5, 1e5, 1e5) }, uLiv: { value: 0 }, uBow: { value: 0 } };
const NL = 15, tileU = { uTc: { value: null }, uTn: { value: null } };
export const prog = { n: 0, d: 0, cb: null };
export const track = p => { prog.n++; return p.then(r => { prog.d++; prog.cb?.(prog.d / prog.n); return r; }); };
export const loadTex = (n, o = {}) => track(new THREE.TextureLoader().loadAsync(base + n)).then(t => { if (o.srgb) t.colorSpace = THREE.SRGBColorSpace; if (o.repeat) t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = o.aniso || 1; if (o.flip === false) t.flipY = false; if (o.nomip) { t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; } return t; });
async function strip(n, srgb) { // tall image -> texture array
  const im = await track(new THREE.ImageLoader().loadAsync(base + n)), w = im.width, c = document.createElement('canvas'); c.width = w; c.height = im.height;
  const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(im, 0, 0); const s = x.getImageData(0, 0, w, im.height).data, d = new Uint8Array(s.length);
  for (let l = 0; l < NL; l++) for (let y = 0; y < w; y++) d.set(s.subarray((l * w + w - 1 - y) * w * 4, (l * w + w - y) * w * 4), (l * w + y) * w * 4);
  const t = new THREE.DataArrayTexture(d, w, w, NL); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.anisotropy = 4; if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.needsUpdate = true; return t;
}
let tl = null; export const loadTiles = () => tl || (tl = Promise.all([strip('tiles_col.webp', 1), strip('tiles_nr.webp')]).then(([a, b]) => { tileU.uTc.value = a; tileU.uTn.value = b; }));

const LIT = p => `#include <lights_fragment_end>
#define OUT(b) max(max(b.x-${p}.x,${p}.x-b.y),max(b.z-${p}.z,${p}.z-b.w))
float lz=max(uLit.x*smoothstep(12.,-10.,max(abs(${p}.x)-46.,max(-6.-${p}.z,${p}.z-150.))),uLit.y*max(smoothstep(-20.,20.,${p}.x-50.),smoothstep(24.,-4.,OUT(uCou)))*smoothstep(386.,362.,max(abs(${p}.x),max(190.-${p}.z,${p}.z+125.))));lz=max(lz,uLit.z*smoothstep(18.,-6.,OUT(uZv)));lz=max(lz,uLit.w*smoothstep(14.,-8.,OUT(uZp)));if(uBow>0.)lz=max(lz,mix(.20,.34+.52*exp(-max(${p}.y,0.)*.16),smoothstep(-5.,3.,max(max(-204.8-${p}.x,${p}.x-208.8),max(-102.8-${p}.z,${p}.z-204.8)))));reflectedLight.directDiffuse*=mix(1.,.10+lz*1.15,uNight);reflectedLight.directSpecular*=mix(1.,.10+lz,uNight);
if(uNight>.01){vec2 wq=${p}.xz;if(uBow>0.)wq=vec2(atan(${p}.x,uBow-${p}.z)*uBow,uBow-length(vec2(${p}.x,uBow-${p}.z)));float by=smoothstep(3.,-1.5,max(abs(wq.x)-36.,max(-9.-wq.y,wq.y-1.2)))*max(uLit.x,.35),vg=smoothstep(14.,-8.,OUT(uZv)-3.);reflectedLight.indirectDiffuse+=diffuseColor.rgb*vec3(1.,.84,.58)*uNight*(by*.62+vg*.07);}`;
export { LIT };

export const OPEN = { uOpen: { value: new THREE.Vector4(0, 0, 0, 0) } }; // ground that must stay in sight: whatever stands in front of it is drawn thin
export function propMat(o = {}) {
  const m = new THREE.MeshStandardMaterial({ roughness: 1, metalness: 1, side: o.side || THREE.FrontSide, transparent: !!o.ghost, depthWrite: !o.ghost }); m.defines = { ...(o.ghost ? { GHOST: 1 } : {}), ...(o.town ? { TOWN: 1 } : {}) };
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, tileU, U, OPEN);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 pc,pl;attribute vec2 pu;varying vec4 vPc,vPl;varying vec2 vPu;varying vec3 vWp,vWn;\n#ifdef TOWN\nvarying float vIr;\n#endif').replace('#include <uv_vertex>', `#include <uv_vertex>
vPc=pc;vPc.rgb*=vPc.rgb;vPl=pl;vPu=pu;vec4 wP=vec4(position,1.);vec3 wN=normal;
#ifdef USE_INSTANCING
wP=instanceMatrix*wP;wN=mat3(instanceMatrix)*wN;
#endif
vWp=(modelMatrix*wP).xyz;vWn=mat3(modelMatrix)*wN;
#if defined(TOWN)&&defined(USE_INSTANCING)
vIr=fract(sin(dot(instanceMatrix[3].xz,vec2(12.9898,78.233)))*43758.5);
#endif`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
precision highp sampler2DArray;uniform sampler2DArray uTc,uTn;uniform float uNight,uWet,uTime,uSnow,uLiv;uniform vec4 uLit,uZv,uZp,uCou;uniform float uBow;varying vec4 vPc,vPl;varying vec2 vPu;varying vec3 vWp,vWn;vec4 gNr;float gL;
#ifdef TOWN
varying float vIr;float gWin=0.,gLamp=0.;uniform vec4 uOpen;
#endif

vec3 pN(vec3 N,vec3 P,vec2 u,vec3 t){vec3 a=dFdx(P),b=dFdy(P);vec2 c=dFdx(u),d=dFdy(u);vec3 bp=cross(b,N),ap=cross(N,a);vec3 T=bp*c.x+ap*d.x,B=bp*c.y+ap*d.y;float k=max(dot(T,T),dot(B,B));float s=k==0.?0.:inversesqrt(k);return normalize(T*(t.x*s)+B*(t.y*s)+N*t.z);}`)
      .replace('#include <map_fragment>', `gL=floor(vPl.x*255.+.5);
if(gL==11.){vec2 q=abs(fract(vPu*4.)-.5);float fw=max(fwidth(vPu.x),fwidth(vPu.y))*4.;float a=smoothstep(.5-.055-fw,.5-.055+fw*.5,max(q.x,q.y));a=mix(a,.26,smoothstep(.3,1.,fw));float h=fract(52.9829189*fract(dot(floor(gl_FragCoord.xy),vec2(.06711056,.00583715))));if(a<h)discard;}
vec3 pcc=vPc.rgb;if(uLiv>1.5){if(gL!=8.&&gL!=13.&&pcc.g<.17&&pcc.g>pcc.r*1.55&&pcc.b>pcc.g*.40&&pcc.b<pcc.g*.95)pcc=vec3(.42,.46,.56)*pcc.g;}else if(uLiv>.5){if(gL==3.){gL=1.;pcc=vec3(.84,.83,.79);}else if(gL!=8.&&gL!=13.&&pcc.g<.17&&pcc.g>pcc.r*1.55&&pcc.b>pcc.g*.40&&pcc.b<pcc.g*.95)pcc=vec3(.20,.47,1.12)*pcc.g;} // the city club: ink for green. The seaside club: navy for green, white shingle for brick
gNr=texture(uTn,vec3(vPu,gL));diffuseColor.rgb=pcc*texture(uTc,vec3(vPu,gL)).rgb*2.2;
#if defined(USE_COLOR)||defined(USE_INSTANCING_COLOR)
diffuseColor.rgb*=vColor.rgb;
#endif
#ifdef TOWN
{vec3 rd=vWp-cameraPosition;if(rd.y<-.001){vec2 g=cameraPosition.xz-rd.xz*(cameraPosition.y/rd.y);float m=min(min(g.x-uOpen.x,uOpen.z-g.x),min(g.y-uOpen.y,uOpen.w-g.y)),a=smoothstep(-6.,14.,m)*.95;if(a>fract(52.9829189*fract(dot(floor(gl_FragCoord.xy),vec2(.06711056,.00583715)))))discard;}
if(max(vPc.r,max(vPc.g,vPc.b))<.03&&vPl.z>.25){gWin=1.;float w=floor(vPc.a*255.+.5),a=fract(sin(w*12.9898+vIr*78.)*437.585),b=fract(a*17.31);bool shop=w<35.;gLamp=shop?1.:step(mix(.97,.58,smoothstep(.15,.9,uNight)),b)*(.45+.75*fract(a*5.7));diffuseColor.rgb=shop?vec3(.10,.085,.06):mix(vec3(.026,.038,.046),vec3(.105,.155,.19),a*a);if(!shop&&b>.30&&b<.42)diffuseColor.rgb=vec3(.36,.33,.27);}}
#endif
#ifdef GHOST
diffuseColor=vec4(mix(diffuseColor.rgb*.8,vec3(1.,.66,.16),.62),.66+.16*sin(uTime*3.));
#endif
diffuseColor.rgb*=mix(1.,.74,uWet*step(.6,vWn.y));`).replace('#include <color_fragment>', '')
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=clamp(vPc.a*(gL<.5?1.:gNr.b*1.15),.05,1.);roughnessFactor=mix(roughnessFactor,.22,uWet*step(.6,vWn.y)*.75);')
      .replace('#include <metalnessmap_fragment>', 'float metalnessFactor=vPl.y;')
      .replace('#include <normal_fragment_maps>', 'vec3 tn=vec3(gNr.xy*2.-1.,0.);tn.xy*=.8;tn.z=sqrt(max(.1,1.-dot(tn.xy,tn.xy)));normal=pN(normal,-vViewPosition,vPu,tn);')
      .replace('#include <emissivemap_fragment>', '\n#ifdef TOWN\nif(gWin>.5)totalEmissiveRadiance+=mix(vec3(1.,.66,.30),vec3(1.,.80,.56),fract(gLamp*7.3))*gLamp*(.10+.72*uNight);else\n#endif\nif(vPl.z>.05){float dk=step(max(vPc.r,max(vPc.g,vPc.b)),.03);float w=.5+.5*sin(floor(vWp.x*.8)*5.3+floor(vWp.y*.5)*7.1+floor(vWp.z*.8)*3.7);totalEmissiveRadiance+=dk>.5?vec3(1.,.66,.30)*uNight*(.25+.95*w)*vPl.z*2.2:diffuseColor.rgb*(.18+2.3*uNight)*vPl.z;}')
      .replace('#include <lights_fragment_end>', LIT('vWp')).replace('#include <aomap_fragment>', 'float aO=vPl.w;reflectedLight.indirectDiffuse*=mix(vec3(.34,.30,.27),vec3(1.),aO);reflectedLight.indirectSpecular*=aO*aO;reflectedLight.directDiffuse*=mix(1.,smoothstep(0.,.5,aO),.4);');
  }; return m;
}
export const GLASS = new THREE.MeshStandardMaterial({ color: 0xcfe4dc, transparent: true, opacity: .17, roughness: .06, metalness: .35, side: THREE.DoubleSide, depthWrite: false, envMapIntensity: 1.5 });
export const TOWNMAT = propMat({ town: 1 }); export const PM = propMat(), PM2 = propMat({ side: THREE.DoubleSide });
export const pack = n => track(fetch(base + n + '.json').then(r => r.json())).then(async ({ h, b, z }) => { let u; if (Uint8Array.fromBase64) u = Uint8Array.fromBase64(b); else { const s = atob(b); u = new Uint8Array(s.length); for (let i = 0; i < u.length; i++) u[i] = s.charCodeAt(i); } return [h, z ? await new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer() : u.buffer]; });
export async function loadSet(n) {
  const [j, b] = await pack(n);
  for (const k in j) {
    if (SETS[k]) console.error('two models share the name', k); const h = j[k], g = new THREE.BufferGeometry(), at = (T, o, it) => new THREE.BufferAttribute(new T(b, o, h.n * it), it, true);
    const p = new Int16Array(b, h.pos, h.n * 4), f = new Float32Array(h.n * 3); for (let i = 0; i < h.n; i++) for (let c = 0; c < 3; c++) f[i * 3 + c] = p[i * 4 + c] / 32767 * h.s;
    const q = new Int16Array(b, h.uv, h.n * 2), u = new Float32Array(h.n * 2); for (let i = 0; i < u.length; i++) u[i] = q[i] / 32767 * h.u;
    g.setAttribute('position', new THREE.BufferAttribute(f, 3)); g.setAttribute('normal', at(Int8Array, h.nrm, 4)); g.setAttribute('pu', new THREE.BufferAttribute(u, 2)); g.setAttribute('pc', at(Uint8Array, h.col, 4)); g.setAttribute('pl', at(Uint8Array, h.lay, 4)); g.setIndex(new THREE.BufferAttribute(h.b ? new Uint32Array(b, h.ix, h.i) : new Uint16Array(b, h.ix, h.i), 1)); g.computeBoundingSphere(); g.computeBoundingBox(); SETS[k] = g;
  }
}
const D = new THREE.Object3D(), C = new THREE.Color();
// one model, or many copies: at = [[x,y,z,ry,scale,colour],...]
export function put(n, at = [0, 0, 0], o = {}) {
  const g = SETS[n]; if (!g) { console.error('missing model', n); return new THREE.Group(); } const mat = o.mat || (o.dbl ? PM2 : PM);
  if (!Array.isArray(at[0])) { const [x = 0, y = 0, z = 0, ry = 0, s = 1] = at, m = new THREE.Mesh(g, mat); m.position.set(x, y, z); m.rotation.y = ry; Array.isArray(s) ? m.scale.set(...s) : m.scale.setScalar(s); m.castShadow = o.cast !== false; m.receiveShadow = true; return m; }
  const m = new THREE.InstancedMesh(g, mat, at.length); at.forEach(([x, y, z, ry = 0, s = 1, col], i) => { D.position.set(x, y, z); D.rotation.set(0, ry, 0); Array.isArray(s) ? D.scale.set(...s) : D.scale.setScalar(s); D.updateMatrix(); m.setMatrixAt(i, D.matrix); if (o.colour) m.setColorAt(i, C.set(col || '#fff')); });
  m.castShadow = o.cast !== false; m.receiveShadow = true; m.computeBoundingSphere(); return m;
}
export function skyEnv(renderer) { // soft studio-sky reflections
  const s = new THREE.Scene(), g = new THREE.SphereGeometry(10, 32, 16), m = new THREE.ShaderMaterial({ side: THREE.BackSide, vertexShader: 'varying vec3 v;void main(){v=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'varying vec3 v;void main(){vec3 d=normalize(v);float y=d.y;vec3 c=y>0.?mix(vec3(1.05,1.02,.95),vec3(.42,.62,.95),pow(y,.55)):mix(vec3(.55,.56,.42),vec3(.20,.26,.14),pow(-y,.5));c+=vec3(3.4,2.9,2.2)*pow(max(0.,dot(d,normalize(vec3(-.45,.62,.55)))),60.);gl_FragColor=vec4(c,1.);}' });
  s.add(new THREE.Mesh(g, m)); const p = new THREE.PMREMGenerator(renderer), t = p.fromScene(s, .02).texture; p.dispose(); return t;
}
// leaves: brightness comes from the painted leaf cards, colour from each tree
const LEAF = new Map(); export function leafMat(tex) {
  if (LEAF.has(tex)) return LEAF.get(tex); const m = new THREE.MeshStandardMaterial({ map: tex, roughness: .85, metalness: 0, side: THREE.DoubleSide, envMapIntensity: .5 }), wind = `float wv=smoothstep(1.5,9.,transformed.y);vec3 iP=vec3(0.);
#ifdef USE_INSTANCING
iP=instanceMatrix[3].xyz;
#endif
transformed.x+=wv*.16*sin(uTime*1.3+iP.x*.21+iP.z*.17+transformed.y*.25);transformed.z+=wv*.10*sin(uTime*1.05+iP.x*.13+transformed.x*.6);`;
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, U); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 pc,pl;attribute vec2 pu;uniform float uTime;varying vec4 vPl;varying vec3 vPc;varying vec2 vPu;varying vec3 vWp;').replace('#include <uv_vertex>', '#include <uv_vertex>\nvPl=pl;vPc=pc.rgb*pc.rgb;vPu=pu;vWp=vec3(0.);\n#ifdef USE_INSTANCING\nvWp=instanceMatrix[3].xyz;\n#endif').replace('#include <begin_vertex>', '#include <begin_vertex>\n' + wind);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec4 vPl;varying vec3 vPc;varying vec2 vPu;varying vec3 vWp;uniform float uNight;uniform vec4 uLit,uZv,uZp,uCou;uniform float uBow;float lf;').replace('#include <map_fragment>', `lf=step(.9,vPl.x);if(lf>.5){vec4 t=texture2D(map,vPu);if(t.a<.42)discard;float l=dot(t.rgb,vec3(.3,.6,.1))/.075;diffuseColor.rgb=mix(vec3(l),t.rgb/vec3(.062,.092,.024)*.95,.35);
#if defined(USE_COLOR)||defined(USE_INSTANCING_COLOR)
diffuseColor.rgb*=vColor.rgb;
#endif
}else diffuseColor.rgb=vPc;`).replace('#include <color_fragment>', '').replace('#include <normal_fragment_begin>', 'vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;')
      .replace('#include <lights_fragment_end>', LIT('vWp')).replace('#include <aomap_fragment>', 'reflectedLight.indirectDiffuse*=.30+.70*vPl.w;reflectedLight.directDiffuse*=.45+.55*vPl.w;reflectedLight.indirectSpecular*=.4;');
  };
  m.customDepth = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: tex, side: THREE.DoubleSide }); m.customDepth.onBeforeCompile = s => { Object.assign(s.uniforms, U); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 pl;attribute vec2 pu;uniform float uTime;varying vec2 vPu;varying float vL;').replace('#include <uv_vertex>', '#include <uv_vertex>\nvPu=pu;vL=pl.x;').replace('#include <begin_vertex>', '#include <begin_vertex>\n' + wind); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec2 vPu;varying float vL;').replace('#include <map_fragment>', 'if(vL>.9&&texture2D(map,vPu).a<.42)discard;'); };
  LEAF.set(tex, m); return m;
}
