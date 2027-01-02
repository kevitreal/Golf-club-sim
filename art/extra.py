# The championship course: extra fairway bunkers, signature bunkers, more tee boxes, and where stands, tents and cameras go.
# Runs after land.py. Writes land_c.webp (red: fairway bunkers, green: signature bunkers, blue: forward tees) and adds "tour" to land.json.
import numpy as np,json,os,math,base64,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from course18 import RUNS,shapes
from PIL import ImageDraw
from PIL import Image
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter,zoom
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../assets/');X0,Z0,W,D=-360,-170,720,400;R=2;nx,nz=W*R,D*R
zz,xx=np.mgrid[0:nz,0:nx];xx=xx/R+X0+.25;zz=zz/R+Z0+.25;rg=np.random.default_rng(11)
a=np.asarray(Image.open(A+'land_a.webp')).astype(float);b=np.asarray(Image.open(A+'land_b.webp')).astype(float);J=json.load(open(A+'land.json'))
def sd(m):return np.where(m,edt(m),-edt(~m))/R+np.where(m,-.5,.5)/R
dec=lambda v:sd(v>127.5)
fair,green,sand=[dec(a[...,i]) for i in range(3)];water,path,tee=[dec(b[...,i]) for i in range(3)]
g=rg.normal(0,1,(nz//14+3,nx//14+3));wob=zoom(g,(nz/(nz//14+3),nx/(nx//14+3)),order=3)[:nz,:nx]
at=lambda f,x,z:float(f[min(nz-1,max(0,int((z-Z0)*R))),min(nx-1,max(0,int((x-X0)*R)))])
def ell(cx,cz,p,q,t,w=0.):
    c,s=math.cos(t),math.sin(t);u=(xx-cx)*c+(zz-cz)*s;v=-(xx-cx)*s+(zz-cz)*c;return (1-np.hypot(u/p,v/q))*min(p,q)+w*wob
def box(tx,tz,ta,h,w,r=1.):
    c,s=math.cos(ta),math.sin(ta);u=abs((xx-tx)*c+(zz-tz)*s)-h+r;v=abs(-(xx-tx)*s+(zz-tz)*c)-w+r;return -(np.hypot(np.maximum(u,0),np.maximum(v,0))+np.minimum(np.maximum(u,v),0)-r)
big=np.full((nz,nx),-1e3);b3=big.copy();b6=big.copy();ft=big.copy();bk=[];sg=[];fts=[];bts=[]
vill=np.minimum(np.minimum(xx+77,69-xx),np.minimum(zz+93,188-zz)) # the range and village
def hole(k):
    h=J['holes'][k];P=np.array(h['pts']);s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];L=s[-1];f=lambda t:np.array([np.interp(t*L,s,P[:,0]),np.interp(t*L,s,P[:,1])])
    def n(t):d=f(min(1,t+.03))-f(max(0,t-.03));d/=np.linalg.norm(d);return np.array([-d[1],d[0]])
    return h,f,n,L
LIM=np.minimum.reduce([-water-1.6,-path-1.4,-green-1.2,-tee-3]);occ=sand.copy()
KEEP=[['gs1',-91.2,43.0,2.88,1,1,'stand'],['gs2',-91.2,43.0,2.88,2,4,'stand'],['gs3',-91.2,43.0,2.88,5,9,'stand'],['gs1',-91.0,-10.1,.262,1,2,'stand'],['gs2',-91.0,-10.1,.262,3,9,'stand'],['mq',-118.0,46.3,math.pi,1,9,'tent'],['mq',-118.0,58.8,0,1,9,'tent'],['mq',-135.1,42.3,-3.138,2,9,'tent'],['mq',-160.6,37.7,2.989,2,9,'tent'],['mq',-119.2,75.6,math.pi,2,9,'tent'],['pav',-117.0,-17.6,0,3,9,'tent'],['mq',-102.6,62.3,math.pi,4,9,'tent'],['mq',-88.4,63.4,math.pi,4,9,'tent'],['trk',-140.0,-20.0,0,1,9,'tv'],['comm',-105.4,-2.0,.873,2,9,'tv'],['trk',-140.0,-14.0,0,2,9,'tv'],['trk',-138.4,-25.8,-.018,2,9,'tv'],['media',-158.0,-24.0,0,3,9,'tv'],['dish',-137.5,-31.4,-3.098,2,9,'tv'],['dish',-145.0,-31.9,3.056,3,9,'tv'],['dish',-151.2,-33.4,2.947,3,9,'tv'],['led',-112.6,-.5,1.047,1,9,'stand']]
KSZ={'gs1':(5.4,3.4),'gs2':(9.6,5.6),'gs3':(12.6,7.),'mq':(6.6,4.6),'pav':(9.5,6.5),'led':(3.6,1.2),'comm':(2.6,2.2)}
for m_,x_,z_,r_,*_ in KEEP:LIM=np.minimum(LIM,-box(x_,z_,-r_,*KSZ.get(m_,(3,3)),.5)-1.2)
DUG=[] # every new bunker: the shape, its hole, the level it comes with, and the way its high face looks
def spot(c,a,b,t): # how much room a bunker of this size has here, clear of everything and of the other bunkers
    C,S=math.cos(t),math.sin(t);m=99;o=99
    for u in np.linspace(-1,1,7):
        for v in(-1,1):x,z=c[0]+u*a*C-v*b*S,c[1]+u*a*S+v*b*C;m=min(m,at(LIM,x,z));o=min(o,-at(occ,x,z))
    return m,o
def dig(c,a,b,t,kd,bend,k,l,hi,L):
    global occ
    DUG.append(([float(c[0]),float(c[1]),a,b,t,900+len(DUG)*13,kd,bend],k,l,hi));L.append([round(float(c[0]),1),round(float(c[1]),1),round(math.sqrt(a*b),1)]);occ=np.maximum(occ,ell(c[0],c[1],a*1.05,b*1.1,t))
for k in range(18):
    h,f,n,L=hole(k);hw=RUNS[k].hw;par=h['par'];gr=max(h['green'][2:4]);gc=np.array(h['green'][:2],float)
    # one great sweeping bunker on most holes first, so that it has the room it needs
    C=[]
    for t in (np.linspace(.3,.96,34) if par>3 else np.linspace(.66,1.,14)):
        for s_ in(-1,1):
            for o in(1.2,2.6,4.4,6.5):
                for a_ in(11.5,9.5,8.):
                    b_=a_*.36;near=np.hypot(*(f(t)-gc))<gr+6;p=f(t)+n(t)*s_*((gr+2.4 if near or par==3 else hw)+b_+o-1.);d=n(t);tt=math.atan2(-d[0],d[1])+.12*s_;m,q=spot(p,a_,b_,tt)
                    if m>.8 and q>3.4:C.append((a_*.35+rg.random()*1.6-abs(t-(.8 if par<5 else .62))*3-o*.12,p,a_,b_,tt,s_,d))
    if C:C.sort(key=lambda c:-c[0]);_,p,a_,b_,tt,s_,d=C[0];hi=(np.array([d[1],-d[0]])*.3+d*s_*.9);dig(p,a_,b_,tt,3,.9*s_*(-1 if par==3 else 1),k,6,hi,sg)
    # then clusters of two or three where a careless drive comes down
    want=2 if par==4 else 3 if par==5 else 1;got=0;C=[]
    for t in (np.linspace(.3,.9,31) if par>3 else np.linspace(.78,1.,9)):
        for s_ in(-1,1):
            a_=rg.uniform(3.4,4.6);b_=a_*rg.uniform(.46,.56);p=f(t)+n(t)*s_*((hw if par>3 else gr+2.6)+b_*.5);d=n(t);tt=math.atan2(-d[0],d[1])+rg.uniform(-.35,.35);m,q=spot(p,a_,b_,tt)
            if m>.9 and q>5:C.append((rg.random(),p,a_,b_,tt,s_,d,t))
    C.sort(key=lambda c:c[0])
    for _,p,a_,b_,tt,s_,d,t in C:
        if got>=want:break
        if spot(p,a_,b_,tt)[1]<5:continue
        hi=np.array([d[1],-d[0]])*.5+d*s_*.8;dig(p,a_,b_,tt,2 if a_>4 else 0,.4*s_,k,3,hi,bk);got+=1
        for dt in(.045,-.045,.06,-.06):
            r_=rg.uniform(2.1,2.7);p2=f(t+dt)+n(t+dt)*s_*((hw if par>3 else gr+2.6)+r_*.9+rg.uniform(0,1.2));m,q=spot(p2,r_,r_*.78,tt)
            if m>.9 and q>1.5:dig(p2,r_,r_*.78,tt+.4,1,0,k,3,hi,bk);break
DP=shapes([d[0] for d in DUG])
def poly(L):
    I=Image.new('L',(nx*2,nz*2));d=ImageDraw.Draw(I)
    for P in L:d.polygon([((x-X0)*R*2,(z-Z0)*R*2) for x,z in P],fill=1)
    m=np.asarray(I)>0;q=np.where(m,edt(m)-.5,-edt(~m)+.5)/R/2;return q.reshape(nz,2,nx,2).mean((1,3))
b3=poly([P for P,d in zip(DP,DUG) if d[2]==3]);b6=poly([P for P,d in zip(DP,DUG) if d[2]==6]);occ=np.maximum.reduce([sand,b3,b6])
J['sand']=[q for q in J['sand'] if not q['l']]+[dict(h=k,l=l,p=[round(float(v),2) for q in P for v in q],d=[round(float(v),2) for v in hi],k=b[6]) for (b,k,l,hi),P in zip(DUG,DP)]
huts=np.maximum.reduce([6.5-np.hypot(xx-x,zz-z) for x,z in((305,70),(241,-38),(-312,45),(-226,158))]+[np.minimum(np.minimum(xx-46,92-xx),np.minimum(zz+96,-38.5-zz)),np.minimum(np.minimum(xx+92,-46-xx),np.minimum(zz+96,-46-zz))]) # snack huts and the far car parks
keep=np.maximum.reduce([huts,fair+1.5,green+3,occ+1.6,path+1.2,water+2.2]);teeo=tee.copy()
def room(x,z,t,h,w,F):
    c,s=math.cos(t),math.sin(t);return -max(at(F,x+c*u-s*v,z+s*u+c*v) for u in np.linspace(-h,h,5) for v in np.linspace(-w,w,5))
hid=np.frombuffer(base64.b64decode(J['hid']),np.uint8).reshape(J['hidn'][1],J['hidn'][0]).copy()
def own(k,x,z,r=7):
    j,i=np.mgrid[0:hid.shape[0],0:hid.shape[1]];hid[np.hypot(i+X0+.5-x,j+Z0+.5-z)<r]=k
for k in range(18):
    h,f,n,L=hole(k);tx,tz,ta=h['tee'];c,s=math.cos(ta),math.sin(ta);F=np.maximum(keep,teeo+1.2);F2=np.maximum(F,np.where(vill>0,vill+2,-9))
    fl=[]
    for base in(17.5,25.5):
        F3=np.maximum(keep,teeo+1.2);best=max(((room(tx+c*(base+u)-s*v,tz+s*(base+u)+c*v,ta,2.3,2.2,F3)-abs(v)*.08-abs(u)*.05-.0*k,u,v) for u in np.arange(-2,7,1.) for v in np.arange(-6,7,1.)),key=lambda q:min(q[0],.4)-abs(q[2]-(1.5 if base<20 else -1.5))*.05-abs(q[1])*.05);_,u,v=best;x,z=tx+c*(base+u)-s*v,tz+s*(base+u)+c*v;q=box(x,z,ta,2.3,2.2);np.maximum(ft,q,out=ft);np.maximum(teeo,q,out=teeo);fl.append([round(x,1),round(z,1)]);own(k,x,z,5)
    fts.append(fl)
for k in range(18):
    h,f,n,L=hole(k);tx,tz,ta=h['tee'];c,s=math.cos(ta),math.sin(ta);F=np.maximum(np.maximum(keep,teeo+1.0),np.where(vill>0,vill+2,-9));best=None
    for u in np.arange(-20,1.,1.):
        for v in np.arange(-14,14.1,1.):
            if u>-7 and abs(v)<7:continue
            x,z=tx+c*u-s*v,tz+s*u+c*v;m=room(x,z,ta,3.4,2.5,F);e=min(x-X0,X0+W-x,z-Z0,Z0+D-z)-4
            q=min(m,e,.6)*3-math.hypot(u+9.5,v)*.1
            if best is None or q>best[0]:best=(q,x,z,min(m,e))
    _,x,z,m=best;np.maximum(teeo,box(x,z,ta,3.4,2.5),out=teeo);bts.append([round(float(x),1),round(float(z),1)]);own(k,x,z,6)
    if m<.2:print('tight back tee',k+1,round(m,2))
# ---------- where the crowds go
T=J['trees'] if 'trees0' not in J else J['trees0'];solid=np.maximum.reduce([fair+2.2,green+4.5,occ+1.2,path+1.4,water+1.5,teeo+2.5,np.where(vill>0,vill+2,-9),huts]);use=big.copy()
SZ={'gs1':(5.4,3.4),'gs2':(9.6,5.6),'gs3':(12.6,7.0),'mq':(6.6,4.6),'pav':(9.5,6.5),'cam':(1.7,1.7),'trk':(6.2,2.1),'media':(8.5,5.),'led':(3.6,1.2),'comm':(2.6,2.2),'dish':(2.2,2.2)}
def find(kind,x0,z0,rmin,rmax,face=None,pref=None,lim=.3,bias=.06,turn=0):
    w,d=SZ[kind];best=None;FF=np.maximum(solid,use)
    for rr in np.arange(rmin,rmax+.1,1.):
        for an in np.arange(0,2*math.pi,math.pi/36):
            x,z=x0+math.sin(an)*rr,z0+math.cos(an)*rr;fx,fz=(x0,z0) if face is None else face;ry=math.atan2(fx-x,fz-z)+turn # looks at the play
            m=-max(at(FF,x+math.cos(ry)*u+math.sin(ry)*v,z-math.sin(ry)*u+math.cos(ry)*v) for u in np.linspace(-w,w,9) for v in np.linspace(-d,d,7));e=min(x-X0,X0+W-x,z-Z0,Z0+D-z)-max(w,d)-1;q=min(m,e,lim)*6-(rr-rmin)*bias
            if pref is not None:q-=abs((an-pref+math.pi)%(2*math.pi)-math.pi)*.45
            if best is None or q>best[0]:best=(q,x,z,ry,min(m,e))
    q,x,z,ry,m=best;c,s=math.cos(-ry),math.sin(-ry);np.maximum(use,box(x,z,-ry,w,d,.5)+1.0,out=use)
    if m<-.2:print('tight',kind,round(x),round(z),round(m,2))
    return [round(float(x),1),round(float(z),1),round(float(ry),3)]
G=lambda k:J['holes'][k]['green'][:2];TE=lambda k:J['holes'][k]['tee'][:2];S=math.pi;out=[] # [model,x,z,ry,from level,to level,track]
def add(tr,kind,lv,pos,to=9):out.append([kind,*pos,lv,to,tr])
def grow(tr,steps,*a_,**k_): # one place, reserved for its biggest model
    p=find(steps[-1][0],*a_,**k_)
    for i,(m,l) in enumerate(steps):add(tr,m,l,p,steps[i+1][1]-1 if i+1<len(steps) else 9)
    return p
# angle 0 is the near (+z) side. The stands at the last green, the tent village and the television compound were placed by hand
for m_,x_,z_,r_,lo_,hi_,tr_ in KEEP:
    w_,d_=SZ[m_];np.maximum(use,box(x_,z_,-r_,w_,d_,.5)+1.0,out=use);out.append([m_,x_,z_,round(r_,3),lo_,hi_,tr_]);m=-max(at(solid,x_+math.cos(r_)*u+math.sin(r_)*v,z_-math.sin(r_)*u+math.cos(r_)*v) for u in np.linspace(-w_,w_,9) for v in np.linspace(-d_,d_,7))
    if m<-1.5:print('in the way of play',m_,x_,z_,round(m,1))
grow('stand',[('gs1',2)],*TE(0),8,24,pref=S*.9)
grow('stand',[('gs1',2),('gs2',4)],*G(8),16,30,pref=.5)
grow('stand',[('gs2',3)],*G(16),15,28,pref=S*.6)
grow('stand',[('gs1',3)],*G(15),13,28,pref=S*1.5)
grow('stand',[('gs1',4),('gs3',5)],*G(13),31,46,pref=S*.66)
for p in(S*.97,S*1.27):grow('stand',[('gs2',4)],*G(13),30,40,pref=p)
for k,p in((14,1.),(1,0.),(6,S),(2,S*1.5),(0,0.),(9,S),(12,0.),(3,S*1.6),(7,S)):grow('stand',[('gs1',5)],*G(k),13,28,pref=p)
add('tent','mq',4,find('mq',-120,92,0,40,face=(-120,-300)))
for l,k,p in((1,17,S*.5),(1,0,0.),(1,13,S*1.6),(2,15,0.),(2,16,S),(2,8,S),(2,14,S*1.2),(2,12,S),(2,6,0.),(3,1,S),(3,2,0.),(3,4,S),(3,7,S*.5),(3,9,0.),(3,10,S),(3,11,0.),(3,3,0.),(3,5,S)):add('tv','cam',l,find('cam',*G(k),12,24,pref=p))
for l,k,p in((3,13,S*1.5),(3,8,S*1.1),(4,0,S*.8)):add('stand','led',l,find('led',*G(k),15,38,pref=p,bias=.03))
# trees that have to go, and with which upgrade
cut=[]
for i,(k,x,z,s_,hh,*_) in enumerate(T):
    r=(3.0 if k<3 else 1.6 if k in(3,7) else 2.0)*s_;c_=None
    if at(teeo,x,z)>-r-.6 and at(tee,x,z)<-r-.6:c_=['tees',2 if min((math.hypot(x-p[0],z-p[1]) for q in fts for p in q))<7.5 else 4]
    elif at(b3,x,z)>-r-1.6:c_=['bunk',3]
    elif at(b6,x,z)>-r-1.6:c_=['bunk',6]
    else:
        L_=[]
        for m,px,pz,ry,lo,hi,tr in out:
            w,d=SZ[m];c,s=math.cos(ry),math.sin(ry);u=(x-px)*c-(z-pz)*s;v=(x-px)*s+(z-pz)*c
            if abs(u)<w+r*.8 and abs(v)<d+r*.8 or (v>0 and v<26 and abs(u)<w and m[:2]=='gs' and math.hypot(x-px,z-pz)<22) or (m[:2]=='gs' and abs(x-px)<w+r*.6 and 0<z-pz<d+15):L_.append((lo,tr))
        if L_:lo,tr=min(L_);c_=[tr,lo]
    if c_:cut.append([i,*c_])
enc=lambda f:np.clip(np.round((np.clip(f,-8,8)/16+.5)*255),0,255).astype(np.uint8)
S_=lambda f:enc(gaussian_filter(sd(f>0),.7))
Image.fromarray(np.dstack([S_(b3),S_(b6),enc(np.where(abs(ft)<8,ft,sd(ft>0)))])).save(A+'land_c.webp',lossless=True,method=6)
J['hid']=base64.b64encode(hid.tobytes()).decode();J['tour']=dict(bk=bk,sg=sg,ft=fts,bt=bts,pos=out,cut=cut);json.dump(J,open(A+'land.json','w'),separators=(',',':'));print(len(bk),'new bunkers',len(sg),'signature',len(out),'places',len(cut),'trees')
if os.environ.get('MAP'):
    from PIL import ImageDraw
    im=np.zeros((nz,nx,3))+np.array([150,165,95.])
    for m,c in((fair,(110,160,70)),(tee,(60,190,60)),(green,(140,210,100)),(sand,(240,220,170)),(water,(60,110,150)),(path,(200,190,165)),(b3,(255,250,240)),(b6,(255,200,240)),(ft,(30,120,255))):im[m>0]=c
    I=Image.fromarray(im.astype(np.uint8));d=ImageDraw.Draw(I);P=lambda x,z:((x-X0)*2,(z-Z0)*2);ci={c[0] for c in cut}
    for i,(k,x,z,s,*_) in enumerate(T):u,v=P(x,z);r=(3 if k<3 else 2)*2*s;d.ellipse([u-r,v-r,u+r,v+r],outline=(200,40,40) if i in ci else (50,85,45))
    for k,(x,z) in enumerate(bts):t=J['holes'][k]['tee'][2];c,s=math.cos(t),math.sin(t);d.polygon([P(x+c*u-s*v,z+s*u+c*v) for u,v in((-3.4,-2.5),(3.4,-2.5),(3.4,2.5),(-3.4,2.5))],outline=(255,0,0))
    CL=dict(stand=(20,20,160),tent=(250,250,250),tv=(160,20,20))
    for m,x,z,ry,lo,hi,tr in out:
        w,dd=SZ[m];c,s=math.cos(ry),math.sin(ry);d.polygon([P(x+c*u+s*v,z-s*u+c*v) for u,v in((-w,-dd),(w,-dd),(w,dd),(-w,dd))],outline=CL[tr]);d.text(P(x,z),str(lo),fill=CL[tr])
    d.rectangle([*P(-76,-92),*P(68,196)],outline=(200,60,60));I.save(os.environ['MAP'])
