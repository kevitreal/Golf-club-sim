# Bakes ambient occlusion on every model in Cycles and packs a set for the game.  usage: export.py module [names...]
import sys,os,json,time,importlib,base64;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,numpy as np
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../assets/')
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.use_denoising=False;s.world=bpy.data.worlds.new('w');s.world.light_settings.distance=6.
m=bpy.data.materials.new('ao');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();d=nt.nodes.new('ShaderNodeBsdfDiffuse');o=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(d.outputs[0],o.inputs[0])
g=bpy.data.meshes.new('g');g.from_pydata([(-80,-80,-.002),(80,-80,-.002),(80,80,-.002),(-80,80,-.002)],[],[(0,1,2,3)]);gp=bpy.data.objects.new('g',g);s.collection.objects.link(gp);g.materials.append(m)
nm=sys.argv[1];mod=importlib.import_module(nm);names=sys.argv[2:] or list(mod.ALL);buf=bytearray();H={};OLD=(json.load(open(A+nm[2:]+'.json')) if sys.argv[2:] and os.path.exists(A+nm[2:]+'.json') else None);t0=time.time();NG=getattr(mod,'NOGROUND',set())
def put(a):
    while len(buf)%4:buf.append(0)
    o=len(buf);buf.extend(a.tobytes());return o
for k in names:
    V,N,U,C,L,F=mod.ALL[k].arrays();n=len(V);me=bpy.data.meshes.new(k);me.from_pydata([(x,-z,y) for x,y,z in V],[],F.tolist());me.update();me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool));me.normals_split_custom_set_from_vertices([(x,-z,y) for x,y,z in N]);o=bpy.data.objects.new(k,me);s.collection.objects.link(o);me.materials.append(m);gp.hide_render=k in NG
    a=me.color_attributes.new('ao','FLOAT_COLOR','POINT');me.color_attributes.active_color=a;bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;s.cycles.samples=40;bpy.ops.object.bake(type='AO',target='VERTEX_COLORS');ao=np.empty(len(me.vertices)*4,np.float32);a.data.foreach_get('color',ao);ao=np.clip(ao.reshape(-1,4)[:,0],0,1);assert len(ao)==n,k
    bpy.data.objects.remove(o);sc=float(np.abs(V).max())*1.0001;um=float(max(1e-6,np.abs(U).max()));big=n>65535;lay=L.copy();lay[:,3]=np.round(ao*255)
    # colours are linear with a square-root curve, alpha is roughness; the layer attribute holds tile, metal, glow and baked shade
    H[k]=dict(n=n,i=int(F.size),s=round(sc,5),u=round(um,5),b=int(big),pos=put(np.c_[np.round(V/sc*32767),np.zeros(n)].astype(np.int16)),nrm=put(np.c_[np.round(N*127),np.zeros(n)].astype(np.int8)),uv=put(np.round(U/um*32767).astype(np.int16)),col=put(np.round(np.sqrt(np.clip(C,0,1))*255).astype(np.uint8)),lay=put(lay.astype(np.uint8)),ix=put(F.ravel().astype(np.uint32 if big else np.uint16)))
    C_=C.shape[1];print(k,n,len(F),flush=True)
if OLD: # only some models were named: keep the rest of the pack as it was
    import gzip
    b=base64.b64decode(OLD['b']);b=gzip.decompress(b) if OLD.get('z') else b
    for k,h in OLD['h'].items():
        if k in H or k not in mod.ALL:continue
        h=dict(h);z=dict(pos=8*h['n'],nrm=4*h['n'],uv=4*h['n'],col=C_*h['n'],lay=4*h['n'],ix=(4 if h['b'] else 2)*h['i'])
        for q,w in z.items():h[q]=put(np.frombuffer(b,np.uint8,w,h[q]))
        H[k]=h
    H={k:H[k] for k in mod.ALL if k in H}
json.dump({'h':H,'b':base64.b64encode(buf).decode()},open(A+nm[2:]+'.json','w'),separators=(',',':'));print('packed',len(H),'tris',sum(h['i'] for h in H.values())//3,'bytes',len(buf),round(time.time()-t0,1),'s')
