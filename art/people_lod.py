# Golfers for a high camera: the clothed bodies modelled for Range Picker, thinned to two light levels with per-region colours instead of photo textures.
import sys,json,base64,numpy as np,bpy,os
SRC=sys.argv[1];A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../assets/')
from PIL import Image
d=json.load(open(SRC+'/people.json'));h=d['h'];b=base64.b64decode(d['b']);B=h['bones'];Q=h['q'];buf=bytearray();H={'q':Q,'bones':B,'v':[]}
def put(a):
    while len(buf)%4:buf.append(0)
    o=len(buf);buf.extend(a.tobytes());return o
bpy.ops.wm.read_factory_settings(use_empty=True)
for v in h['v']:
    l=v['lod'][1];n=l['n'];g=lambda T,o,k:np.frombuffer(b,T,n*k,o).reshape(n,k)
    P=g(np.int16,l['pos'],4)[:,:3]/32767*Q;N=g(np.int8,l['nrm'],4)[:,:3]/127;UV=g(np.uint16,l['uv'],2)/65535;BI=g(np.uint8,l['bi'],4);BW=g(np.uint8,l['bw'],4)/255.;RG=g(np.uint8,l['rg'],4)[:,0];IX=np.frombuffer(b,np.uint16,l['i'],l['ix']).reshape(-1,3)
    im=np.asarray(Image.open(f"{SRC}/p_{v['k']}_col.webp").convert('RGB'))/255.;lin=im**2.2;px=(np.clip(UV,0,.999)*np.array([lin.shape[1],lin.shape[0]])).astype(int);C=lin[px[:,1],px[:,0]]
    nra=np.asarray(Image.open(f"{SRC}/p_{v['k']}_nra.webp").convert('RGB'))/255.;px=(np.clip(UV,0,.999)*np.array([nra.shape[1],nra.shape[0]])).astype(int);AO=nra[px[:,1],px[:,0],2]
    e=dict(k=v['k'],H=v['H'],J=v['J'],grip=v['grip'],lod=[])
    for ratio in(.62,.20):
        F=[];VV=[]
        for r in np.unique(RG): # thin every region on its own so clothes keep clean borders
            t=IX[(RG[IX]==r).all(1)];
            if not len(t):continue
            u,inv=np.unique(t.ravel(),return_inverse=True);me=bpy.data.meshes.new('m');me.from_pydata(P[u].tolist(),[],inv.reshape(-1,3).tolist());me.update();o=bpy.data.objects.new('o',me);bpy.context.scene.collection.objects.link(o)
            import bmesh
            bm=bmesh.new();bm.from_mesh(me);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0015);bm.to_mesh(me);bm.free()
            k=ratio if r not in(7,8) else (ratio*1.0 if ratio>.4 else .5)
            if len(t)>40:m=o.modifiers.new('d','DECIMATE');m.ratio=k;m.use_collapse_triangulate=True
            ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data;ev.calc_loop_triangles();q=np.array([x.co[:] for x in ev.vertices]);f=np.array([list(x.vertices) for x in ev.loop_triangles])
            # nearest original vertex of the region gives weights, colour and normal
            D=((q[:,None]-P[u][None])**2).sum(2);nn=D.argsort(1)[:,:3];w=1/(np.take_along_axis(D,nn,1)+1e-6);w/=w.sum(1,keepdims=True);src=u[nn[:,0]]
            col=(C[u[nn]]*w[...,None]).sum(1);ao=(AO[u[nn]]*w).sum(1);nr=(N[u[nn]]*w[...,None]).sum(1);nr/=np.linalg.norm(nr,axis=1,keepdims=True)+1e-9
            base=sum(len(x[0]) for x in VV);VV.append((q,nr,col,ao,BI[src],BW[src],np.full(len(q),r)));F.append(f+base);bpy.data.objects.remove(o)
        q,nr,col,ao,bi,bw,rg=[np.concatenate([x[i] for x in VV]) for i in range(7)];F=np.concatenate(F);m=len(q);w=np.round(bw*255).astype(int);w[:,0]+=255-w.sum(1)
        cl=np.isin(bi[:,0],[B.index('club')]);bu=np.isin(bi[:,0],[B.index('bucket')]);rg=rg.copy();rg[bu]=8
        e['lod'].append(dict(n=m,i=int(F.size),pos=put(np.c_[np.round(np.clip(q/Q,-1,1)*32767),np.zeros(m)].astype(np.int16)),nrm=put(np.c_[np.round(nr*127),np.zeros(m)].astype(np.int8)),col=put(np.c_[np.round(np.sqrt(np.clip(col,0,1))*255),np.round(np.clip(ao,0,1)*255)].astype(np.uint8)),bi=put(bi.astype(np.uint8)),bw=put(np.clip(w,0,255).astype(np.uint8)),rg=put(np.c_[rg,np.zeros((m,3))].astype(np.uint8)),ix=put(F.ravel().astype(np.uint16))))
        print(v['k'],ratio,m,len(F))
    H['v'].append(e)
json.dump({'h':H,'b':base64.b64encode(buf).decode()},open(A+'people.json','w'),separators=(',',':'));print(len(buf))
