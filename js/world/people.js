// The crowd: every golfer, guest and member of staff, drawn as instances from five Blender bodies.
import * as THREE from '../three.js';
import { pack, U, LIT } from './models.js';
import { bake, bones, CL, FR, STRIDE, CONTACT } from './poses.js';
export { STRIDE, CONTACT };
const VAR = [], MAX = [90, 230]; let Q = 2.6; export const crowd = new THREE.Group();
const lin = h => { const c = new THREE.Color(h); return [c.r, c.g, c.b].map(v => Math.min(255, Math.round(Math.sqrt(Math.min(2, v * 1.75) / 2) * 255))); }, pk = a => a[0] + a[1] * 256 + a[2] * 65536, C = (...h) => h.map(x => pk(lin(x)));
const skin = [[1, .97, .95], [.95, .86, .78], [.74, .56, .45], [.5, .34, .26], [.27, .17, .125]].map(c => pk(c.map(v => Math.round(Math.sqrt(v / 2) * 255))));
const SHIRT = C('#f1ede2', '#23457c', '#a3382c', '#2f6b5a', '#2c3036', '#d8a54a', '#7fa3cc', '#c97a8c', '#4d6b9a', '#93ad7f', '#e0dac8', '#e9c8c0', '#5a8f7a', '#f0e2b4'), PANT = C('#b8a47e', '#23262d', '#54585f', '#d8d2c2', '#2e3b52', '#6a5b47', '#ece6d8'), CAP = C('#f4f2ec', '#1b2740', '#7d2420', '#25262a', '#cbbd9c', '#1f4a38'), HAIR = C('#2a1c13', '#4a3020', '#17130f', '#7c5b34', '#8a8882', '#b08a4e');
export const tint = h => C(h)[0];
export const TINT = { staff: C('#1f5a40')[0], cream: C('#f1e8d2')[0], ink: C('#1d2a24')[0], tan: C('#b8a47e')[0], white: C('#f8f6ee')[0], red: C('#b3392c')[0], gold: C('#d9aa4a')[0], navy: C('#22365c')[0] };
export function person(seed, o = {}) { // a stable look from one number
  let s = seed >>> 0 || 1; const r = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; r(); const v = o.v ?? (r() * 5 | 0), d = v === 0 ? 2 + (r() * 3 | 0) : v === 2 || v === 4 ? (r() * 2 | 0) : [0, 0, 1, 2][r() * 4 | 0];
  return { v, a: [skin[d], o.top || SHIRT[r() * SHIRT.length | 0], o.leg || PANT[r() * PANT.length | 0], o.hat || CAP[r() * CAP.length | 0]], h: v === 1 ? HAIR[4] : d > 1 ? HAIR[2] : HAIR[r() * 6 | 0], ph: r(), sc: (o.kid ? .74 : .97) + r() * .07 };
}
const HEAD = `attribute vec4 bI,bW;attribute float rg;attribute vec4 aA,aC;uniform highp sampler2D uB;varying vec3 vT;varying float vRg;
mat4 bM(float b){int y=int(aA.x),x=int(b*255.+.5)*3;vec4 a=texelFetch(uB,ivec2(x,y),0),c=texelFetch(uB,ivec2(x+1,y),0),d=texelFetch(uB,ivec2(x+2,y),0);return mat4(a.x,c.x,d.x,0.,a.y,c.y,d.y,0.,a.z,c.z,d.z,0.,a.w,c.w,d.w,1.);}
mat4 skM(){return bM(bI.x)*bW.x+bM(bI.y)*bW.y+bM(bI.z)*bW.z+bM(bI.w)*bW.w;}
vec3 up(float f){vec3 c=vec3(mod(f,256.),mod(floor(f/256.),256.),floor(f/65536.))/255.;return c*c*2.;}`;
const inject = (s, tex, depth) => {
  s.uniforms.uB = { value: tex }; s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n' + HEAD + (depth ? '' : 'attribute vec4 col;varying vec4 vCl;varying vec3 vWp;')).replace('#include <begin_vertex>', `mat4 sM=skM();vec3 transformed=(sM*vec4(position*${Q.toFixed(3)},1.)).xyz;int rr=int(rg+.5);if((rr==7&&aA.y<.5)||rr==8)transformed=vec3(0.);vRg=float(rr);vT=rr==1?up(aC.x):rr==2?up(aC.y):rr==3?up(aC.z):rr==4?up(aC.w):rr==5?up(aA.w):vec3(1.);` + (depth ? '' : 'vCl=vec4(col.rgb*col.rgb,col.a);vWp=(instanceMatrix*vec4(transformed,1.)).xyz;'));
  if (!depth) s.vertexShader = s.vertexShader.replace('#include <beginnormal_vertex>', 'vec3 objectNormal=normalize(mat3(skM())*normal);');
};
export async function loadPeople() {
  const [H, b] = await pack('people'); Q = H.q; bones(H.bones);
  H.v.forEach((d, vi) => {
    const bt = bake(d), S = VAR[vi] = []; d.lod.forEach((l, li) => {
      const g = new THREE.BufferGeometry(), at = (T, o, it) => new THREE.BufferAttribute(new T(b, o, l.n * it), it, true); g.setAttribute('position', at(Int16Array, l.pos, 4)); g.setAttribute('normal', at(Int8Array, l.nrm, 4)); g.setAttribute('col', at(Uint8Array, l.col, 4)); g.setAttribute('bI', at(Uint8Array, l.bi, 4)); g.setAttribute('bW', at(Uint8Array, l.bw, 4));
      const rg = new Uint8Array(b, l.rg, l.n * 4), r1 = new Float32Array(l.n); for (let i = 0; i < l.n; i++) r1[i] = rg[i * 4]; g.setAttribute('rg', new THREE.BufferAttribute(r1, 1)); g.setIndex(new THREE.BufferAttribute(new Uint16Array(b, l.ix, l.i), 1));
      const m = new THREE.MeshStandardMaterial({ roughness: .85, metalness: 0 }); m.onBeforeCompile = s => {
        Object.assign(s.uniforms, U); inject(s, bt); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vT,vWp;varying float vRg;varying vec4 vCl;uniform float uNight;uniform vec4 uLit,uZv,uZp,uCou;uniform float uBow;').replace('#include <map_fragment>', 'diffuseColor.rgb=vCl.rgb*vT;').replace('#include <roughnessmap_fragment>', 'float roughnessFactor=vRg<1.5?.55:vRg>6.5?.35:.88;').replace('#include <metalnessmap_fragment>', 'float metalnessFactor=vRg>6.5?.5:0.;').replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance+=diffuseColor.rgb*(.05+.10*uNight);').replace('#include <lights_fragment_end>', LIT('vWp')).replace('#include <aomap_fragment>', 'reflectedLight.indirectDiffuse*=vCl.a;reflectedLight.indirectSpecular*=vCl.a*.7;');
      };
      g.userData.unit = Q; const im = new THREE.InstancedMesh(g, m, MAX[li]), dm = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking }); dm.onBeforeCompile = s => inject(s, bt, 1); im.customDepthMaterial = dm; im.instanceMatrix.setUsage(THREE.DynamicDrawUsage); im.instanceMatrix.array.fill(0); im.A = {};
      for (const n of ['aA', 'aC']) { const a = im.A[n] = new THREE.InstancedBufferAttribute(new Float32Array(MAX[li] * 4), 4); a.setUsage(THREE.DynamicDrawUsage); g.setAttribute(n, a); } im.count = 0; im.frustumCulled = false; im.castShadow = im.receiveShadow = true; crowd.add(im); S.push(im);
    });
  });
}
let near = 0, TX = 0, TZ = 0; export function begin(close, x = 0, z = 0) { near = close ? 0 : 1; TX = x; TZ = z; for (const S of VAR) for (const l of S) l.count = 0; }
// clip frames: pass an absolute time or phase
export const frame = { swing: t => CL.swing[2] + clampI(t * FR, CL.swing[0]), wag: u => loop('wag', u), walk: u => loop('walk', u), idle: u => loop('idle', u), sit: u => loop('sit', u), putt: u => loop('putt', u), cheer: u => loop('cheer', u), drive: u => loop('drive', u), bend: u => CL.bend[2] + clampI(u * 23, 24) };
const clampI = (v, n) => Math.max(0, Math.min(n - 1, v | 0)), loop = (c, u) => CL[c][2] + ((u - Math.floor(u)) * CL[c][0] | 0);
let top = 1e9, deep = 0; export const cut = (y, d = 0) => { top = y; deep = d; }; // a floor lifted away takes its people with it
let MX = 0, MZ = 0, MR = 0, MC = 1, MS = 0, PX = 0, PZ = 0; export const move = (x = 0, z = 0, r = 0, px = 0, pz = 0) => { MX = x; MZ = z; MR = r; MC = Math.cos(r); MS = Math.sin(r); PX = px; PZ = pz; }; // everyone drawn until the next call stands this much further on, and turned this far about a point
export function draw(p, x, y, z, ry, f, club) { if (MR) { const a = x - PX, b = z - PZ; x = PX + a * MC + b * MS; z = PZ - a * MS + b * MC; ry += MR; } x += MX; z += MZ;
  if (y > top && z > -11.5 && z < 2 + deep && x > -39 && x < 39) return;
  const S = VAR[p.v], far = near || (x - TX) ** 2 + (z - TZ) ** 2 > 1300 ? 1 : 0; let im = S?.[far]; if (im && !far && im.count >= im.instanceMatrix.count) im = S[1]; if (!im || im.count >= im.instanceMatrix.count) return; /* those further off are drawn with less detail */ const i = im.count++, m = im.instanceMatrix.array, o = i * 16, c = Math.cos(ry) * p.sc, s = Math.sin(ry) * p.sc;
  m[o] = c; m[o + 1] = 0; m[o + 2] = -s; m[o + 3] = 0; m[o + 4] = 0; m[o + 5] = p.sc; m[o + 6] = 0; m[o + 7] = 0; m[o + 8] = s; m[o + 9] = 0; m[o + 10] = c; m[o + 11] = 0; m[o + 12] = x; m[o + 13] = y; m[o + 14] = z; m[o + 15] = 1;
  const a = im.A.aA.array, k = im.A.aC.array, j = i * 4; a[j] = f; a[j + 1] = club ? 1 : 0; a[j + 2] = 0; a[j + 3] = p.h; k[j] = p.a[0]; k[j + 1] = p.a[1]; k[j + 2] = p.a[2]; k[j + 3] = p.a[3];
}
export function end() { for (const S of VAR) for (const l of S) { l.visible = l.count > 0; if (l.count) { l.instanceMatrix.needsUpdate = true; l.A.aA.needsUpdate = l.A.aC.needsUpdate = true; } } }
