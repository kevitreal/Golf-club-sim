# The land: holes, bunkers, lakes, paths, heights and trees, drawn once into distance-field images so every edge stays crisp on screen.
# x right, z towards the camera. Map covers x -360..360, z -170..230.
import numpy as np,json,base64,os,math,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter,zoom
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../assets/')
X0,Z0,W,D=-360,-170,720,400;R=4;nx,nz=W*R,D*R;zz,xx=np.mgrid[0:nz,0:nx];xx=xx/R+X0+.5/R;zz=zz/R+Z0+.5/R;rg=np.random.default_rng(7)
def noise(f,sd,oc=4,g=.5):
    r=np.random.default_rng(sd);o=np.zeros((nz//4,nx//4));a=1;t=0
    for k in range(oc):
        gx,gz=int(W/f*2**k)+2,int(D/f*2**k)+2;G=r.normal(0,1,(gz+2,gx+2));o+=a*zoom(G,((nz//4)/(gz+2),(nx//4)/(gx+2)),order=3)[:nz//4,:nx//4];t+=a*a;a*=g
    o/=math.sqrt(t);return o
up=lambda a:zoom(a,4,order=1)
def spline(P,n=24):
    P=[np.array(p,float) for p in P];P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]];o=[]
    for i in range(1,len(P)-2):
        for t in np.arange(n)/n:a,b,c,d=P[i-1:i+3];o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    o.append(P[-2]);return np.array(o)
from course18 import HOLES,LAKES,BAYS,RUNS,GT,START,TURN,AWAY,HOME,bunkers,shapes,path as cartpath
from PIL import ImageDraw
big=np.full((nz,nx),-1e3,np.float32);fair=big.copy();green=big.copy();sand=big.copy();tee=big.copy();path=big.copy();water=big.copy();pave=big.copy();tar=big.copy()
hid=np.zeros((nz,nx),np.uint8);hd=np.full((nz,nx),1e6,np.float32);wob=up(noise(16,3,3));wob2=up(noise(7,4,3))
def ell(cx,cz,a,b,t,w=0,ws=None):
    c,s=math.cos(t),math.sin(t);u=(xx-cx)*c+(zz-cz)*s;v=-(xx-cx)*s+(zz-cz)*c;q=np.hypot(u/a,v/b);return (1-q)*min(a,b)+(w*(wob if ws is None else ws))
def box(x0,x1,z0,z1,r=0):dx=np.maximum(x0+r-xx,xx-x1+r);dz=np.maximum(z0+r-zz,zz-z1+r);return -(np.hypot(np.maximum(dx,0),np.maximum(dz,0))+np.minimum(np.maximum(dx,dz),0)-r)
def line(P,w,win=None,taper=None):
    o=np.full((nz,nx),-1e3,np.float32);P=np.asarray(P)
    for i in range(len(P)-1):
        a,b=P[i],P[i+1];m=(w if taper is None else taper[i])+30;x0,x1=min(a[0],b[0])-m,max(a[0],b[0])+m;z0,z1=min(a[1],b[1])-m,max(a[1],b[1])+m;I=slice(max(0,int((z0-Z0)*R)),max(0,int((z1-Z0)*R))),slice(max(0,int((x0-X0)*R)),max(0,int((x1-X0)*R)));px,pz=xx[I]-a[0],zz[I]-a[1];d=b-a;t=np.clip((px*d[0]+pz*d[1])/(d@d+1e-9),0,1);ww=w if taper is None else taper[i]+(taper[i+1]-taper[i])*t;o[I]=np.maximum(o[I],ww-np.hypot(px-d[0]*t,pz-d[1]*t))
    return o
def poly(L): # shapes as a distance: metres inside, sharp at the edge
    I=Image.new('L',(nx,nz));d=ImageDraw.Draw(I)
    for P in L:d.polygon([((x-X0)*R,(z-Z0)*R) for x,z in P],fill=1)
    m=np.asarray(I)>0;return np.where(m,edt(m)-.5,-edt(~m)+.5).astype(np.float32)/R
out={'holes':[],'lakes':LAKES};short=big.copy()
for l in LAKES+BAYS:water=np.maximum(water,ell(*l,2.0))
BK=bunkers();BP=shapes([b[0] for b in BK]);sand=poly(BP);out['sand']=[dict(h=k,l=0,p=[round(float(v),2) for q in P for v in q],d=[round(float(v),2) for v in h],k=b[6]) for (b,k,h),P in zip(BK,BP)]
for k,r in enumerate(RUNS):
    par,P,hw,G,C,L=r.par,r.P,r.hw,r.G,r.C,r.L;gx,gz=P[-1];ga=GT[k]
    g=ell(gx,gz,G[0]*.94,G[1]*.9,ga,.5);q=ga+(.9 if k%2 else -.8);g=np.maximum(g,ell(gx+math.cos(q)*G[0]*.42,gz+math.sin(q)*G[1]*.42,G[0]*.66,G[1]*.62,ga+.5,.4));green=np.maximum(green,g) # two ovals run together
    d=line(C,0);m=(-d)<hd;hid[m]=k;hd[m]=(-d)[m];F=big
    if hw:
        s0=23 if par>3 else L*.5;i0=int(np.searchsorted(r.seg,s0));w=lambda s:hw*(.66+.34*min(1,(s-s0)/26))*(1+.13*math.sin(s*.052+k*1.7)+.05*math.sin(s*.13+k))*(1 if s<L-22 else .86);F=np.maximum(line(C[i0:],0,taper=[w(r.seg[i]) for i in range(i0,len(C))])+(.9 if par>3 else .5)*wob,-1e3);F=np.where(d>-26,F,-1e3);i1=int(np.searchsorted(r.seg,11));F=np.maximum(F,line(C[i1:i0+2],1.0))
    F=np.maximum(F,ell(gx,gz,G[0]+3.2,G[1]+3.,ga,.6))
    if par==3:short=np.maximum(short,F)
    else:fair=np.maximum(fair,F)
    td=C[2]-C[0];ta=math.atan2(td[1],td[0]);tees=[P[0],tuple(np.array(P[0])+td/np.linalg.norm(td)*9)]
    for q,(tx,tz) in enumerate(tees):
        c,s=math.cos(ta),math.sin(ta);u=(xx-tx)*c+(zz-tz)*s;v=-(xx-tx)*s+(zz-tz)*c;tee=np.maximum(tee,-(np.hypot(np.maximum(abs(u)-(3.2-q*.8)+1,0),np.maximum(abs(v)-2.6+1,0))+np.minimum(np.maximum(abs(u)-(3.2-q*.8)+1,abs(v)-2.6+1),0)-1))
    out['holes'].append(dict(par=par,yards=int(round(L*2.65)),pts=[[round(float(a),1),round(float(b),1)] for a,b in C[::4]]+[[gx,gz]],green=[gx,gz,round(G[0]*.94,1),round(G[1]*.9,1),round(ga,2)],tee=[*P[0],round(ta,3)],bunkers=[[round(float(b[0]),1),round(float(b[1]),1),round(math.sqrt(b[2]*b[3]),1)] for b,h,_ in BK if h==k]))
# island green on 14: the pond wins everywhere except the green and a neck of grass
ix,iz=LAKES[4][:2];isl=np.maximum(ell(ix,iz,11.5,10.5,.2,.6),line([(ix,iz+10),(ix+10,iz+28)],2.6));water=np.where(np.hypot(xx-ix,zz-iz)<36,np.minimum(water,-isl),water)
water=np.minimum(water,-np.maximum(green,tee)-1.6);water=np.minimum(water,-fair-.6);short=np.minimum(short,-water-.9);fair=np.maximum(fair,short);water=np.minimum(water,-sand-1.2);fair=np.minimum(fair,-sand)
S0=[((b[0][0],b[0][1]),b[0][2]+2.4) for b in BK]
for lo,hi,s,e in((0,9,START,TURN),(9,18,AWAY,HOME)):
    q=cartpath(RUNS[lo:hi],s,e,S0);path=np.maximum(path,line(q,1.15));cut_=[0]
    for k in range(lo+1,hi):cut_.append(cut_[-1]+2+int(np.hypot(*(q[cut_[-1]+2:]-np.array(HOLES[k][1][0])).T)[:150].argmin()))
    cut_.append(len(q)-1)
    for k in range(lo,hi):A_=q[cut_[k-lo]:cut_[k-lo+1]+1];out['holes'][k]['path']=[[round(float(a),1),round(float(b),1)] for a,b in np.r_[A_[:-1:3],A_[-1:]]]
path=np.minimum(path,-water+.8);path=np.minimum(path,-green-1);path=np.minimum(path,-tee-.6);path=np.minimum(path,-sand-.4)
# village: paving and asphalt
for b in((-31,31,-12.4,-8.0,.5),(-3,3,-24,-12,.3),(-48,47,-15.6,-12.2,1),(26,43,-24,-13,1),(-52,-32,-24,-13,1),(46,60,-26,-3,1.5),(-62,-48,-20,-6,2),(28.5,44,-8.6,-.2,.6),(-41,-28,-8.6,-.2,.6),(-4,4,-47,-39,.5),(-30,-26,-46,-13,.5),(26,30,-46,-13,.5),(-30,30,-46.5,-43.5,.5),(-66,-48,-8,6,3)):pave=np.maximum(pave,box(*b))
pave=np.maximum(pave,ell(0,-17.5,5.6,5.6,0));pave=np.maximum(pave,line(spline([(-54,-4),(-54,10),(-52,30),(-54,50)],8),1.1))
tar=np.maximum(tar,box(-31,31,-76,-46.5,1.5));tar=np.maximum(tar,box(31,63,-76,-46.5,1.5)*1.);tar2=box(32,64,-76,-46.5,1.5);tar=np.maximum(box(-31,31,-76,-46.5,1.5),line([(0,-70),(0,-240)],4.2));tarx=box(29,62,-76,-46.5,1.5)
# heights
flat=np.maximum(box(-72,66,-240,190,14),0);flat=np.maximum(flat,box(-68,64,-90,60,10));k=np.clip(flat/14+.0,0,1);mask=1-k;H=(up(noise(120,11,3))*2.6+up(noise(44,12,2))*.55)*mask;H=H[:nz,:nx]
for lx,lz,a,b,t in LAKES:
    lv=float(H[int((lz-Z0)*R),int((lx-X0)*R)])-.7;q=ell(lx,lz,a,b,t,2.);w=np.clip(1+q/16,0,1);w=w*w*(3-2*w);H=H*(1-w)+lv*w
ed=np.minimum(np.minimum(xx-X0,X0+W-xx),np.minimum(zz-Z0,Z0+D-zz));H*=np.clip(ed/30,0,1)
sm=lambda s,a,b:np.clip((s-a)/(b-a),0,1)**2*(3-2*np.clip((s-a)/(b-a),0,1))
Hb=H.copy();H+=sm(green,-6,3)*.75+sm(tee,-2.2,.3)*.55+sm(sand,-5,-.6)*.28;und=up(noise(13,21,2))*.10*sm(green,0,3);H+=und;Hs=gaussian_filter(H,2.);
gx_=np.gradient(Hs,axis=1)*R;gz_=np.gradient(Hs,axis=0)*R;n=np.dstack([-gx_*1.35,-gz_*1.35]);HM=H[::8,::8] # 2 m grid
ds=lambda a:a.reshape(nz//2,2,nx//2,2).mean((1,3));enc=lambda a:np.clip(np.round((np.clip(ds(a),-8,8)/16+.5)*255),0,255).astype(np.uint8)
def sd(a): # true distance from the drawn shape
    m=a>0;return np.where(m,edt(m),-edt(~m))/R*1.+np.where(m,-.5,.5)/R
L_=lambda a:enc(np.where(abs(a)<1.2,a,sd(a)))
S=lambda a:enc(gaussian_filter(sd(a),1.2))
Image.fromarray(np.dstack([S(fair),S(green),S(sand)])).save(A+'land_a.webp',lossless=True,method=6);Image.fromarray(np.dstack([S(water),S(path),S(tee)])).save(A+'land_b.webp',lossless=True,method=6);Image.fromarray(np.dstack([S(pave),S(tar),S(tarx)])).save(A+'land_c.webp',lossless=True,method=6)
Image.fromarray(np.dstack([np.clip(ds(n[...,0])*127+128,0,255),np.clip(ds(n[...,1])*127+128,0,255),enc(up(noise(26,31,4))*3.2)]).astype(np.uint8)).save(A+'land_n.webp',quality=92,method=6)
# trees
T=[];keep=np.maximum.reduce([fair+5.6,green+9,sand+4,tee+6,path+3.2,water+3]);dens=up(noise(46,41,3));occ=[]
sample=lambda a,x,z:float(a[min(nz-1,max(0,int((z-Z0)*R))),min(nx-1,max(0,int((x-X0)*R)))])
grid={}
def ok(x,z,r):
    for i in range(int(x//8)-1,int(x//8)+2):
        for j in range(int(z//8)-1,int(z//8)+2):
            for a,b,c in grid.get((i,j),()):
                if (a-x)**2+(b-z)**2<(r+c)**2:return False
    return True
def add(k,x,z,s,h):T.append([k,round(x,1),round(z,1),round(s,2),h]);grid.setdefault((int(x//8),int(z//8)),[]).append((x,z,(3.0 if k<3 else 1.6 if k in(3,7) else 2.2)*s))
for i in range(26000):
    x,z=rg.uniform(X0-40,X0+W+40),rg.uniform(Z0-40,Z0+D+26)
    if -76<x<68 and -92<z<187:continue
    if abs(x)<9 and z<-60:continue
    e=min(x-X0,X0+W-x,z-Z0,Z0+D-z);edge=e<12;inmap=e>0
    if inmap and sample(keep,x,z)>0:continue
    p=.9 if edge else np.clip(.34+.44*sample(dens,x,z),.03,.92)
    if rg.random()>p:continue
    dn=sample(dens,x,z) if inmap else rg.normal();pin=dn*.7+rg.normal()*.55>.35;k=int(rg.choice([4,5,6]) if pin else rg.choice([0,1,2,0,2]));s=rg.uniform(.72,1.12);rr=(3.0 if k<3 else 2.2)*s*(1. if edge else 1.12)
    if ok(x,z,rr):add(k,x,z,s,int(hid[min(nz-1,max(0,int((z-Z0)*R))),min(nx-1,max(0,int((x-X0)*R)))]))
    if len(T)>1500:break
# belts either side of the range and the village, and specimen trees
for z in np.arange(8,176,8.5):
    for sx in(-1,1):
        x=sx*(51.5+rg.uniform(0,2));
        if sx<0 and z<62:continue
        if sample(keep,x,z)<0:add(int(rg.choice([4,6,5])),x,z+rg.uniform(-2,2),rg.uniform(.75,1.),99)
for x in np.arange(-46,48,6.5):add(int(rg.choice([4,5,6,2])),x+rg.uniform(-1.5,1.5),178.5+rg.uniform(0,1.6),rg.uniform(.62,.85),99)
for x,z,k,s in((-36,-36,0,.8),(36,-37,1,.75),(-46,-38,2,.9),(-19,-39,3,1.),(19,-39,3,1.),(-68,-30,1,.8),(-70,-48,0,.9),(67,-40,1,.8),(-40,-54,2,.9),(-42,-68,0,1),(-44,-82,1,.9),(-20,-84,2,.9),(22,-84,0,.9),(40,-86,1,.9),(58,-88,2,.9),(-66,-66,4,.9),(-60,-84,5,.9),(-72,4,2,.8),(-74,28,0,.8),(-74,56,4,.9),(-66,66,5,.9)):add(k,x,z,s,99)
out['trees']=T;out['n']=[nx//8,nz//8]
hm=np.round(np.clip(HM,-9,9)/9*32767).astype(np.int16);out['height']=base64.b64encode(hm.tobytes()).decode();out['hid']=base64.b64encode(hid[2::4,2::4].tobytes()).decode();out['hidn']=[nx//4,nz//4];json.dump(out,open(A+'land.json','w'),separators=(',',':'));print('trees',len(T),'H',H.min(),H.max(),[h['yards'] for h in out['holes']],sum(h['par'] for h in out['holes']))
# preview
im=np.zeros((nz,nx,3))+np.array([.50,.56,.30]);
def lay(a,c):global im;k=np.clip(a*2+.5,0,1)[...,None];im=im*(1-k)+np.array(c)*k
lay(fair,(.42,.62,.27));lay(tee,(.5,.7,.32));lay(green,(.55,.76,.38));lay(sand,(.93,.87,.70));lay(water,(.25,.45,.55));lay(path,(.8,.76,.66));lay(pave,(.75,.6,.5));lay(tar,(.35,.35,.36));lay(tarx,(.45,.45,.46));lay(np.minimum(box(-46,46,0,175),9),(.4,.6,.3));im*=(1+.25*(ds(n[...,0]).repeat(2,0).repeat(2,1)*-1+ds(n[...,1]).repeat(2,0).repeat(2,1)*-1))[...,None]
im=(np.clip(im,0,1)*255).astype(np.uint8)[::2,::2]
for k,x,z,s,h in T:
    i,j=int((z-Z0)*2),int((x-X0)*2);r=int((4 if k<3 else 2.6)*2*s);
    if 0<i<im.shape[0] and 0<j<im.shape[1]:
        yy,xk=np.ogrid[max(0,i-r):i+r,max(0,j-r):j+r];q=(yy-i)**2+(xk-j)**2<r*r;im[max(0,i-r):i+r,max(0,j-r):j+r][q[:im[max(0,i-r):i+r,max(0,j-r):j+r].shape[0],:im[max(0,i-r):i+r,max(0,j-r):j+r].shape[1]]]=(45,80,45) if k<4 else (30,60,45)
Image.fromarray(im).save('/tmp/land.png')
