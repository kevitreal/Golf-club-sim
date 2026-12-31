# Surface tiles for every model: colour (normalised so the vertex colour is the average) and normal/roughness/AO. 256 px each, seamless.
import numpy as np, os
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../assets/');N=512;yy,xx=np.mgrid[0:N,0:N]/N
def noise(fx,fy,sd,oc=5,g=.55):
    r=np.random.default_rng(sd);o=np.zeros((N,N));a=1.;t=0
    for k in range(oc):
        gx,gy=min(N,fx<<k),min(N,fy<<k);G=r.random((gy,gx));o+=a*map_coordinates(G,[yy*gy,xx*gx],order=1,mode='grid-wrap');t+=a;a*=g
    o/=t;return (o-o.min())/(np.ptp(o)+1e-9)
def nrm(h,s):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*s/N);dy=(np.roll(h,-1,0)-np.roll(h,1,0))/(2*s/N);n=np.dstack([-dx,dy,np.ones_like(h)]);return n/np.linalg.norm(n,axis=2,keepdims=True)
def ao(h,s,r=.02,k=6.):return np.clip(1-k*np.maximum(0,gaussian_filter(h,r/s*N,mode='wrap')-h)/r*.5,.25,1)
hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)])/255.
T=[]
def add(c,h,s,rough,alpha=None):
    if c.ndim==2:c=np.repeat(c[...,None],3,2)
    lin=np.clip(c,0,2)**2.2;lin/=lin.reshape(-1,3).mean(0);T.append((np.clip(lin/2.2,0,1)**(1/2.2),nrm(h,s),np.clip(np.broadcast_to(rough,(N,N)),0,1),np.ones((N,N)) if alpha is None else alpha))
# 0 paint
n=noise(6,6,1,6);add(.94+.06*n,n*.0006,1.,.5+.12*n)
# 1 lap siding, 7 boards in 1.2 m, thin shadow line under each
v=(yy*7)%1;b=(yy*7).astype(int);g=noise(3,64,3,5);tone=np.random.default_rng(1).uniform(.96,1.03,7)[b];e=np.clip((v-.86)/.06,0,1)*np.clip((1-v)/.04,0,1);add((.95+.05*g)*tone*(1-.42*e),-.016*v+.0004*g,1.2,.62)
# 2 timber, grain along v
g=noise(48,2,5,5)*.65+noise(120,4,6,3)*.35;add((.76+.30*g),.002*g,1.,.72)
# 3 brick, running bond, 16 courses in 1.2 m, 5 bricks across
r=np.random.default_rng(3);cy=(yy*16).astype(int);off=(cy%2)*.5;u=(xx*5+off)%5;cx=u.astype(int);fu=u-cx;fv=(yy*16)%1;m=(np.minimum(fu,1-fu)<.03)|(np.minimum(fv,1-fv)<.085);tn=r.uniform(.74,1.18,(16,5))[cy,cx];hue=r.uniform(-1,1,(16,5))[cy,cx];n=noise(24,24,31,4)
br=np.dstack([.60+.05*hue,.27+.035*hue,.19+.03*hue])*(tn*(.84+.3*n))[...,None];br[m]=np.array([.66,.60,.52]);add(br,np.where(m,0,.006)+.0015*n,1.2,.9)
# 4 slate roof, 9 courses in 1.8 m
r=np.random.default_rng(12);h=np.zeros((N,N));c=np.zeros((N,N));H9=N//9
E=np.linspace(0,N,10).astype(int)
for k in range(9):
    y0,y1=E[k],E[k+1];hh=y1-y0;ed=np.linspace(0,N,13).astype(int)[:-1]+(k%2)*21
    for i in range(12):
        ix=np.arange(ed[i],ed[i]+N//12+1)%N;w=np.arange(hh)[:,None]/hh;p=.004+.010*w+r.uniform(0,.003)+np.zeros((hh,len(ix)));p[:,:1]=0;I_=np.ix_(np.arange(y0,y1),ix);h[I_]=p;c[I_]=r.uniform(.78,1.14)*np.where(w>.9,.55,1.)*np.where(np.arange(len(ix))[None,:]<1,.6,1)
g=noise(20,20,13,5);add(c*(.86+.22*g),h+.001*g,1.8,.62+.15*g)
# 5 concrete
n=noise(4,4,14,7);g=noise(4,220,15,3);add(.86+.16*n+.04*g,.0008*g+.0006*n,2.,.9)
# 6 brushed metal
n=noise(5,5,18,6);s=noise(2,200,19,3);add(.88+.08*n+.08*s,.0001*s+.0002*n,.8,.30+.15*s)
# 7 deck boards along u, 8 per 1.2 m
v=(yy*8)%1;b=(yy*8).astype(int);g=noise(2,60,20,5)*.6+noise(5,150,21,3)*.4;tone=np.random.default_rng(2).uniform(.84,1.08,8)[b];gap=((v<.05)|(v>.95))*1.;add((.76+.26*g)*tone*(1-.62*gap),.001*g-.006*gap,1.2,.75)
# 8 artificial turf
n=noise(128,128,22,2);m=noise(8,8,23,4);add((.62+.5*n)*(.9+.14*m),.003*n,.5,.95)
# 9 asphalt
n=noise(128,128,24,2,.7);m=noise(4,4,25,5);add((.74+.3*n)*(.88+.2*m),.002*n,1.6,.95)
# 10 range balls packed
r=np.random.default_rng(26);P=[];tries=0
while len(P)<115 and tries<40000:
    q=r.random(2);tries+=1
    if all(np.hypot(*(np.minimum(abs(q-p),1-abs(q-p))))>.083 for p in P):P.append(q)
h=np.zeros((N,N));c=np.full((N,N,3),.16)
for p in P:
    dx=np.minimum(abs(xx-p[0]),1-abs(xx-p[0]));dy=np.minimum(abs(yy-p[1]),1-abs(yy-p[1]));d=np.hypot(dx,dy)/.0445;k=d<1;hh=np.sqrt(np.maximum(0,1-d*d))*.0215;up=k&(hh>h);h[up]=hh[up];col=hx('#fbfaf2') if r.random()<.82 else hx('#f2dd62');c[up]=(col*(.42+.58*np.sqrt(np.maximum(0,1-d*d)))[...,None])[up]
add(c,h,.5,.35)
# 11 wire mesh (alpha)
u=(xx*4)%1;v=(yy*4)%1;du=np.minimum(u,1-u);dv=np.minimum(v,1-v);w=.06;add(np.full((N,N),.9),np.zeros((N,N)),.2,.4,gaussian_filter(((du<w)|(dv<w))*1.,.6,mode='wrap'))
# 12 herringbone brick paving, 1.2 m
r=np.random.default_rng(8);c=np.zeros((N,N,3));h=np.zeros((N,N));L=8 # cells: 45 degree not needed, 90 degree herringbone of 1x2 bricks on an 8x8 grid
gid=-np.ones((L,L),int);ori=np.zeros((L,L),int);k=0
for y in range(L):
    for x in range(L):
        s=(x-y)%4
        if s==0:gid[y,x]=k;gid[y,(x+1)%L]=k;ori[y,x]=ori[y,(x+1)%L]=0;k+=1
        elif s==2:gid[y,x]=k;gid[(y-1)%L,x]=k;ori[y,x]=ori[(y-1)%L,x]=1;k+=1
iy=(yy*L).astype(int);ix=(xx*L).astype(int);G=gid[iy,ix];fu=xx*L-ix;fv=yy*L-iy;e=.055
nb=lambda dy,dx:gid[(iy+dy)%L,(ix+dx)%L]!=G
m=((fu<e)&nb(0,-1))|((fu>1-e)&nb(0,1))|((fv<e)&nb(-1,0))|((fv>1-e)&nb(1,0));tn=r.uniform(.78,1.16,k)[G];hue=r.uniform(-1,1,k)[G];n=noise(16,16,33,5);c=np.dstack([.62+.05*hue,.36+.04*hue,.27+.035*hue])*(tn*(.86+.26*n))[...,None];c[m]*=.52;add(c,np.where(m,0,.004)+.001*n,1.6,.88)
# 13 clipped boxwood: many small leaves
r=np.random.default_rng(9);h=np.zeros((N,N));c=np.full((N,N),.30)
for i in range(2600):
    px,py=r.random(2);a=r.uniform(0,np.pi);z=i/2600;dx=(xx-px+.5)%1-.5;y0=int(py*N);sl=np.arange(y0-14,y0+14)%N;sx=np.arange(int(px*N)-14,int(px*N)+14)%N;I_=np.ix_(sl,sx);dx=((xx[I_]-px+.5)%1-.5)*N;dy=((yy[I_]-py+.5)%1-.5)*N;U=dx*np.cos(a)+dy*np.sin(a);V=-dx*np.sin(a)+dy*np.cos(a);d=(U/11)**2+(V/5.5)**2;k=d<1;hh=.01+.03*z+.004*(1-d);cc=(.42+.75*z)*(1-.25*d)*(1-.25*(abs(V)<.7));h[I_]=np.where(k,hh,h[I_]);c[I_]=np.where(k,cc,c[I_])
add(np.dstack([c*.96,c,c*.9]),h,1.,.75)
# 14 cut flagstone, irregular ashlar, 2.4 m
r=np.random.default_rng(10);c=np.zeros((N,N));h=np.zeros((N,N));y=0;rows=[.14,.2,.12,.18,.16,.2]
for hh in rows:
    Y0,Y1=int(y*N),int((y+hh)*N) if y+hh<.999 else N;x=r.uniform(0,.3);x0=x
    while x<x0+.999:
        ww=r.uniform(.16,.36);ww=ww if x+ww<x0+.88 else x0+1-x;ii=np.arange(int(x*N),int((x+ww)*N));I_=np.ix_(np.arange(Y0,Y1),ii%N);d=np.minimum(np.minimum(np.arange(len(ii)),len(ii)-1-np.arange(len(ii)))[None,:],np.minimum(np.arange(Y1-Y0),Y1-Y0-1-np.arange(Y1-Y0))[:,None]);t=r.uniform(.86,1.08);c[I_]=np.where(d>2,t,.62);h[I_]=np.where(d>2,.004,0);x+=ww
    y+=hh
n=noise(8,8,34,6);add(c*(.88+.2*n),h+.001*n,2.4,.85)
S=256;ds=lambda a:np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).resize((S,S),Image.BOX if False else Image.LANCZOS))
col=np.concatenate([np.dstack([ds(t[0]),ds(t[3])]) for t in T]);nr=np.concatenate([ds(np.dstack([t[1][...,0]*.5+.5,t[1][...,1]*.5+.5,t[2]])) for t in T])
Image.fromarray(col[...,:3]).save(A+'tiles_col.webp',quality=90,method=6);Image.fromarray(nr).save(A+'tiles_nr.webp',quality=92,method=6)
Image.fromarray(np.concatenate([np.concatenate([col[i*S:(i+1)*S,:,:3] for i in range(j,min(j+5,15))],1) for j in(0,5,10)])).save('/tmp/tiles.jpg');print(len(T))
