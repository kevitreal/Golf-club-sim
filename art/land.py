# The land: holes, bunkers, lakes, paths, heights and trees, drawn once into distance-field images so every edge stays crisp on screen.
# x right, z towards the camera. Map covers x -360..360, z -170..230.
import numpy as np,json,base64,os,math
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
HOLES=[ # par, points from tee to green, fairway half width, bunkers as (along 0-1, side, radius), green radii and turn
 (4,[(68,-24),(132,-50),(205,-62)],8.5,[(.55,1,3.2),(.62,-1,2.6),(.95,1,3.4),(.99,-1.25,3.0)],(9,7,.3)),
 (3,[(224,-82),(292,-120)],0,[(.86,-1.1,3.0),(.95,1.15,3.4),(1.1,-.6,2.6)],(9.5,7.5,-.5)),
 (5,[(318,-108),(336,-40),(320,40),(290,96)],9,[(.34,1,3.0),(.40,1,2.6),(.63,-1,3.4),(.93,1.1,3.2),(.97,-1.15,3.6)],(10,8,.9)),
 (4,[(312,120),(330,165),(272,204)],8,[(.45,-1,3.4),(.55,-1,2.6),(.92,1.1,3.2),(1.02,-1.1,2.8)],(8,7,.2)),
 (4,[(250,214),(185,206),(116,194)],8.5,[(.52,1,3.2),(.58,1,2.4),(.95,-1.1,3.4),(1.0,1.2,3.0)],(9,7.5,0)),
 (3,[(108,170),(90,116)],0,[(.80,1.1,3.0),(.95,-1.2,3.4)],(8.5,7.5,1.2)),
 (5,[(76,88),(150,98),(235,156)],9,[(.36,-1,3.2),(.62,1,3.4),(.66,1,2.6),(.94,-1.1,3.2),(1.0,1.15,3.0)],(9.5,8,.5)),
 (4,[(242,128),(258,62),(218,6)],8.5,[(.50,-1,3.4),(.93,-1.1,3.2),(.98,1.2,3.0)],(9,7.5,.9)),
 (4,[(200,-14),(140,4),(80,18)],8.5,[(.48,1,2.8),(.56,1,3.4),(.93,-1.15,3.2),(.98,1.1,3.2),(1.06,.2,2.4)],(10,8,.1)),
 (4,[(-78,-30),(-142,-60),(-212,-50)],8.5,[(.50,-1,3.2),(.57,1,2.8),(.94,1.1,3.2),(1.0,-1.2,3.2)],(9,7.5,-.2)),
 (4,[(-230,-72),(-292,-98),(-332,-62)],8.5,[(.55,1,3.2),(.95,-1.1,3.4),(1.0,1.2,2.8)],(8.5,7.5,.8)),
 (3,[(-336,-36),(-318,32)],0,[(.84,-1.15,3.2),(.92,1.1,3.0),(1.1,.4,2.6)],(9,8,.2)),
 (5,[(-336,56),(-340,130),(-296,190),(-250,206)],9,[(.30,-1,3.2),(.52,1,3.4),(.57,1,2.6),(.93,-1.1,3.4),(.98,1.15,3.0)],(9.5,8,.1)),
 (3,[(-226,214),(-160,194)],0,[(1.02,-.95,2.2)],(9,8,.2)),
 (4,[(-134,206),(-96,162),(-90,96)],8,[(.46,1,3.2),(.93,-1.15,3.2),(.97,1.1,3.0)],(8.5,7.5,1.4)),
 (4,[(-108,78),(-160,108),(-226,150)],8.5,[(.55,-1,3.2),(.61,-1,2.6),(.94,1.1,3.4),(1.0,-1.15,2.8)],(9,7.5,-.6)),
 (5,[(-246,130),(-290,72),(-262,8),(-214,-14)],9,[(.30,1,3.2),(.55,-1,3.4),(.60,-1,2.8),(.92,1.1,3.2),(.98,-1.2,3.4)],(9.5,8,-.4)),
 (4,[(-196,2),(-140,24),(-84,16)],8.5,[(.50,-1,3.2),(.92,-1.15,3.2),(.96,1.1,3.4),(1.08,-.2,2.6)],(10.5,8.5,0))]
LAKES=[(178,54,34,20,.25),(262,-100,15,11,.5),(286,150,17,12,.2),(-162,62,34,16,-.1),(-160,194,21,19,0),(-292,-22,14,17,.3),(-285,130,20,14,.7)]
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
out={'holes':[],'lakes':LAKES};paths=[]
for l in LAKES:water=np.maximum(water,ell(*l,2.0))
SP=[]
for k,(par,P,hw,B,G) in enumerate(HOLES):
    C=spline(P);SP.append(C);seg=np.r_[0,np.cumsum(np.hypot(*np.diff(C,axis=0).T))];L=seg[-1];at=lambda t:np.array([np.interp(t*L,seg,C[:,0]),np.interp(t*L,seg,C[:,1])]) if t<=1 else C[-1]+(C[-1]-C[-2])/np.linalg.norm(C[-1]-C[-2])*(t-1)*L
    def nrm(t):t=min(t,.99);d=at(min(1,t+.01))-at(max(0,t-.01));d/=np.linalg.norm(d);return np.array([-d[1],d[0]])
    gx,gz=P[-1];gd=C[-1]-C[-3];ga=math.atan2(gd[1],gd[0])+G[2];g=ell(gx,gz,G[0]*.78,G[1]*.78,ga,.7);green=np.maximum(green,g)
    d=line(C,0);m=(-d)<hd;hid[m]=k;hd[m]=(-d)[m]
    if hw:
        i0=np.searchsorted(seg,L*(.22 if par>3 else .9));T=[hw*(.55+.45*min(1,(seg[i]-seg[i0])/18))*(1+.16*math.sin(seg[i]*.09+k)) for i in range(i0,len(C))];f=line(C[i0:],0,taper=T)+.8*wob;fair=np.maximum(fair,np.where(d>-22,f,-1e3));fair=np.maximum(fair,np.maximum(ell(gx,gz,G[0]*1.12,G[1]*1.15,ga,.6),-1e3))
    else:fair=np.maximum(fair,ell(gx,gz,G[0]*1.22,G[1]*1.25,ga,.8))
    td=C[2]-C[0];ta=math.atan2(td[1],td[0]);tees=[P[0],tuple(np.array(P[0])+td/np.linalg.norm(td)*9)]
    for q,(tx,tz) in enumerate(tees):
        c,s=math.cos(ta),math.sin(ta);u=(xx-tx)*c+(zz-tz)*s;v=-(xx-tx)*s+(zz-tz)*c;tee=np.maximum(tee,-(np.hypot(np.maximum(abs(u)-(3.2-q*.8)+1,0),np.maximum(abs(v)-2.6+1,0))+np.minimum(np.maximum(abs(u)-(3.2-q*.8)+1,abs(v)-2.6+1),0)-1))
    bl=[]
    for t,sd,r in B:
        c=at(t);n=nrm(t);near=t>.75;off=(G[1]+r*.95 if near else hw+r*.35) if abs(sd)>=.9 else 0;sg=np.sign(sd);c=c+n*sg*off*(abs(sd) if near else 1);bl.append([round(float(c[0]),1),round(float(c[1]),1),r]);b=ell(c[0],c[1],r*1.28,r*.86,rg.uniform(0,3),1.0,wob2);sand=np.maximum(sand,np.where(np.hypot(xx-c[0],zz-c[1])<r*3,b,-1e3))
    # cart path along the side away from water
    sc=[sum(max(0,40-math.hypot(*(at(t)+nrm(t)*s*15-np.array(l[:2])))) for l in LAKES for t in(.2,.5,.8)) for s in(-1,1)];sd=1 if sc[1]<=sc[0] else -1
    pp=[at(t)+nrm(t)*sd*(9 if t<.02 else 15.5) for t in np.linspace(0,1,9)];pp.append(C[-1]+(C[-1]-C[-2])/np.linalg.norm(C[-1]-C[-2])*13+nrm(1)*sd*6);paths.append(pp)
    out['holes'].append(dict(par=par,yards=int(round(L*2.65)),pts=[[round(float(a),1),round(float(b),1)] for a,b in C[::4]]+[[gx,gz]],green=[gx,gz,round(G[0]*.78,1),round(G[1]*.78,1),round(ga,2)],tee=[*P[0],round(ta,3)],bunkers=bl,path=[[round(float(a),1),round(float(b),1)] for a,b in pp]))
# island green on 14: pond wins everywhere except the green and a neck of grass
isl=np.maximum(ell(-160,194,11.5,10.5,.2,.6),line([(-160,204),(-150,222)],2.6));water=np.where(np.hypot(xx+160,zz-194)<34,np.minimum(water,-isl),water)
clear=np.maximum(np.maximum(green,fair*0-1e3),tee);water=np.minimum(water,-np.maximum(green,tee)-1.6);water=np.minimum(water,-(fair)-.6);sand=np.minimum(sand,-water-1.2);sand=np.minimum(sand,-green-.5);sand=np.minimum(sand,-tee-1);fair=np.minimum(fair,-sand+.0)
for k in range(9 if True else 0):
    pass
def joinpath(ps,start,end):
    for i,p in enumerate(ps):
        q=ps[i+1][0] if i+1<len(ps) else end;yield spline([start if i==0 else ps[i-1][-1],*p],8) if i==0 else spline([*ps[i-1][-1:],*p],8)
    yield spline([ps[-1][-1],end],4)
for ps,s,e in((paths[:9],(56,-14),(58,-6)),(paths[9:],(-66,-16),(-66,-8))):
    for q in joinpath(ps,s,e):path=np.maximum(path,line(q,1.15))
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
Hb=H.copy();H+=sm(green,-6,3)*.75+sm(tee,-2.2,.3)*.55+sm(sand,-3,-.3)*.22-sm(sand,-.2,1.6)*.85;und=up(noise(13,21,2))*.10*sm(green,0,3);H+=und;Hs=gaussian_filter(H,2.);
gx_=np.gradient(Hs,axis=1)*R;gz_=np.gradient(Hs,axis=0)*R;n=np.dstack([-gx_*1.35,-gz_*1.35]);HM=H[::8,::8] # 2 m grid
ds=lambda a:a.reshape(nz//2,2,nx//2,2).mean((1,3));enc=lambda a:np.clip(np.round((np.clip(ds(a),-8,8)/16+.5)*255),0,255).astype(np.uint8)
def sd(a): # true distance from the drawn shape
    m=a>0;return np.where(m,edt(m),-edt(~m))/R*1.+np.where(m,-.5,.5)/R
L_=lambda a:enc(np.where(abs(a)<1.2,a,sd(a)))
S=lambda a:enc(gaussian_filter(sd(a),1.2))
Image.fromarray(np.dstack([S(fair),S(green),S(sand)])).save(A+'land_a.webp',lossless=True,method=6);Image.fromarray(np.dstack([S(water),S(path),S(tee)])).save(A+'land_b.webp',lossless=True,method=6);Image.fromarray(np.dstack([S(pave),S(tar),S(tarx)])).save(A+'land_c.webp',lossless=True,method=6)
Image.fromarray(np.dstack([np.clip(ds(n[...,0])*127+128,0,255),np.clip(ds(n[...,1])*127+128,0,255),enc(up(noise(26,31,4))*3.2)]).astype(np.uint8)).save(A+'land_n.webp',quality=92,method=6)
# trees
T=[];keep=np.maximum.reduce([fair+7,green+9,sand+4,tee+6,path+3.2,water+3]);dens=up(noise(46,41,3));occ=[]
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
    if -76<x<68 and -92<z<196:continue
    if abs(x)<9 and z<-60:continue
    e=min(x-X0,X0+W-x,z-Z0,Z0+D-z);edge=e<12;inmap=e>0
    if inmap and sample(keep,x,z)>0:continue
    p=.9 if edge else np.clip(.34+.44*sample(dens,x,z),.03,.92)
    if rg.random()>p:continue
    dn=sample(dens,x,z) if inmap else rg.normal();pin=dn*.7+rg.normal()*.55>.35;k=int(rg.choice([4,5,6]) if pin else rg.choice([0,1,2,0,2]));s=rg.uniform(.72,1.12);rr=(3.0 if k<3 else 2.2)*s*(1. if edge else 1.12)
    if ok(x,z,rr):add(k,x,z,s,int(hid[min(nz-1,max(0,int((z-Z0)*R))),min(nx-1,max(0,int((x-X0)*R)))]))
    if len(T)>1500:break
# belts either side of the range and the village, and specimen trees
for z in np.arange(8,186,8.5):
    for sx in(-1,1):
        x=sx*(51.5+rg.uniform(0,2));
        if sx<0 and z<62:continue
        if sample(keep,x,z)<0:add(int(rg.choice([4,6,5])),x,z+rg.uniform(-2,2),rg.uniform(.75,1.),99)
for x in np.arange(-44,46,8.):add(int(rg.choice([4,5,6])),x+rg.uniform(-2,2),186+rg.uniform(0,5),rg.uniform(.8,1.05),99)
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
