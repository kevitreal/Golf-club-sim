# The city club's eighteen: the plan, and the pictures the ground is painted from. Writes assets/cityland.json and city_a, city_b, city_c .webp
# (a: fairway, green, sand; b: water, path, tee; c: tall grass, forward tees, championship tees). x right, z towards the camera, two dots to the metre.
# The ground is flat. Fifteen holes lie on the old land and three on the goods yard over the avenue, reached by a planted bridge.
#   python3 art/city18.py        MAP=out.png draws a plan as well
import numpy as np,json,math,os,sys,base64
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import course18 as C
from PIL import Image,ImageDraw
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter,zoom
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../assets/');S=math.pi
# par, points from tee to green, half the fairway, green (half length, half width, turn), cart path side, bunkers: the same way of writing as course18.py
C.HOLES=[
 (4,[(-97,12),(-90,60),(-87,110),(-98,160)],7.4,(8.4,7,.3),1,[('g',60,3.8,2,2),('g',-75,3.2,1.9,0),('f',.50,1,4.6,2.2,2),('f',.60,-1,2.8,1.8,0)]),
 (5,[(-122,171),(-156,130),(-148,74),(-156,31),(-186,23)],7.4,(8.2,6.6,0),-1,[('g',75,3.8,2,2),('g',-65,3,1.9,1),('f',.30,-1,4.8,2.2,2),('f',.58,1,4.4,2.1,2)]),
 (3,[(-191,48),(-193,104)],5.6,(7.8,7,0),-1,[('g',34,2.9,2.1,1),('g',-34,2.9,2.1,1),('g',95,3,2.1,1),('g',-95,3,2.1,1)]),
 (4,[(-194,124),(-190,166),(-166,192),(-114,194)],7.2,(8,6.6,.2),-1,[('g',60,3.6,2,2),('g',-70,3,1.8,0),('f',.44,-1,4.6,2.2,2),('f',.56,1,3,1.9,0)]),
 (3,[(-87,197),(-47,195)],5.,(7.4,6.4,.2),-1,[('g',20,2.6,1.9,1),('g',-48,2.8,1.9,1),('g',80,3.2,1.8,0)]),
 (5,[(-26,196),(22,196),(62,180),(75,130),(76,68)],7.4,(8.4,6.8,.1),-1,[('g',60,3.8,2,2),('g',-70,3.2,1.9,0),('f',.30,1,4.8,2.2,2),('f',.58,1,4.4,2.1,2),('f',.65,1,2.7,1.8,0)]),
 (4,[(99,60),(105,112),(104,160),(110,193)],7.2,(8,6.8,.4),1,[('g',55,3.4,1.9,2),('g',-65,3.2,1.9,1),('f',.52,-1,4.4,2.1,2)]),
 (4,[(133,196),(135,140),(133,84)],7.2,(8.2,6.8,-.3),-1,[('g',65,3.4,2,2),('g',-65,3.2,1.9,1),('f',.50,1,4.2,2.,2),('f',.58,1,2.6,1.8,0)]),
 (4,[(133,60),(130,2),(139,-54)],7.2,(8.4,6.8,.5),1,[('g',70,3.6,2,2),('g',-60,3.2,1.9,0),('f',.50,1,4.2,2.1,2)]),
 (3,[(163,-62),(164,-9)],5.2,(7.8,6.8,.2),-1,[('g',85,3,1.9,0),('g',-85,3.2,1.9,1),('g',180,3.4,1.7,0)]),
 (5,[(163,13),(167,62),(163,136),(157,188)],7.2,(8.2,6.6,-.3),1,[('g',60,3.6,1.9,2),('g',-75,3,1.8,0),('f',.30,-1,4.6,2.1,2),('f',.60,-1,4.4,2.1,2)]),
 (3,[(178,197),(196,148)],5.2,(7.6,6.6,.3),-1,[('g',75,3,1.9,1),('g',-80,3,1.8,0)]),
 (4,[(196,126),(193,70),(195,17)],7.2,(8,6.8,.3),-1,[('g',-60,3.4,2,2),('g',65,3,1.9,1),('f',.48,-1,4.2,2.1,2)]),
 (5,[(241,-28),(243,-66),(276,-91),(318,-80),(335,-36),(334,2)],7.6,(8.6,7,.3),1,[('g',60,3.8,2,2),('g',-70,3.2,1.9,0),('f',.30,-1,4.8,2.3,2),('f',.60,1,4.8,2.2,2),('f',.67,1,2.8,1.9,0)]),
 (4,[(336,24),(337,92),(322,156)],7.6,(8.6,7.2,-.3),1,[('g',-65,3.8,2.1,2),('g',80,3.2,1.9,0),('f',.50,1,4.8,2.2,2)]),
 (5,[(303,190),(262,184),(241,134),(240,19)],7.6,(8.6,7,.2),1,[('g',55,3.6,2,2),('g',-65,3.4,2,2),('f',.32,-1,4.8,2.2,2),('f',.60,1,4.8,2.2,2),('f',.67,1,2.8,1.9,0)]),
 (3,[(194,-17),(194.5,-68)],0,(6.4,5.8,.2),-1,[('g',160,2.6,1.2,0)]),
 (4,[(197,-94),(140,-89),(110,-66),(107,-27)],7.6,(9,7.4,.2),-1,[('g',50,3.8,2.1,2),('g',-60,3.6,2,2),('f',.46,1,4.8,2.2,2),('f',.56,1,2.9,1.9,0),('f',.60,-1,3.8,2,2)])]
ISLE=(194.5,-68);C.LAKES=[(-120,107,15,12.5,.4),(163.5,-35,10.5,7.5,.1),(194.5,-68.5,11.4,13.4,0),(266,-38,10,8,.4),(286,46,24,54,.04),(290,104,13,11,.5)];C.BAYS=[(-130,113,8,7,.3),(-112,100,8,7,.2),(300,14,12,20,-.2),(275,84,11,20,.3)]
C.RUNS=[C.Run(h) for h in C.HOLES];RUNS=C.RUNS;C.GT=[math.atan2(*(r.C[-1]-r.C[-4])[::-1])+r.G[2] for r in RUNS];GT=C.GT
BROOK=[(-134,110),(-144,101),(-156,94.5),(-169,91.5),(-180,86),(-190,83.5),(-199,81),(-207,77)] # the stream across the third that was buried in 1958, and across the second on its way
WASTE=[([189,170,15,4.6,1.24,77,3,.5],11,[.9,-.3]),([176.5,173,8.6,3.2,1.2,91,3,-.4],11,[-.8,-.4])] # the long sand of the twelfth
TALL=[(184,183,7,4,.9),(197,181,5,11,.1),(181,160,4.4,9,.3),(203.5,160,2.6,12,0),(178,80,4,15,0),(149.5,110,4,18,0),(120,128,4,20,0),(-172,118,8,14,.2),(-172,60,8,15,0),(-120,70,10,16,.2),(-146,168,9,7,.5),(-120,140,10,9,.3),(318,-46,7,13,.3),(284,-66,15,7,0),(349,60,2.4,26,0),(310,128,5,9,.5),(228.5,92,3,24,0),(262,140,7,14,0),(346,-64,4,16,.3),(150,-78,9,4,0),(146,32,4,14,0),(88,100,4,16,0),(148,-14,4,16,0),(-60,186,12,4,0)]
BRIDGE=(184,248,-4) # from, to and z of the planted bridge over the avenue
START,END=(-91,2),(97,-12.5)
# ground that is spoken for: the club, its car parks, the range, the practice strip down the west side, the food hall, the hotel, the bridge
BOX=[(-68,-64,66,3),(-49,-14,49,175),(-157,-88,-52,-34),(-197,-88,-150,-34),(-56,-95,31,-38),(-134,-104,-92,-86),(-98,-30,-60,-8),(-184,-22,-146,11),(-150,-14,-60,-2),(-79.5,-8,-48,141),(56,-4,103,30),(52,-94,93,-58),(62,-54,84,-14),(38,-54,64,-36),(6,-104,36,-88),(46,-23,92,2),(80,-15,97,-9),(BRIDGE[0]-1,BRIDGE[2]-6,BRIDGE[1]+1,BRIDGE[2]+6)]
LAND=[(-204.8,-102.8,208.8,204.8),(223.4,-102.8,351.4,204.8)]
X0,Z0,W,D=-212,-108,568,320;R=4;nx,nz=W*R,D*R;zz,xx=np.mgrid[0:nz,0:nx];xx=(xx+.5)/R+X0;zz=(zz+.5)/R+Z0;rg=np.random.default_rng(5)
def noise(f,sd):r=np.random.default_rng(sd);g=r.normal(0,1,(int(D/f)+4,int(W/f)+4));return zoom(g,(nz/4/(g.shape[0]),nx/4/(g.shape[1])),order=3)[:nz//4,:nx//4].repeat(4,0).repeat(4,1)
wob=gaussian_filter(noise(15,3),2)*.6+gaussian_filter(noise(7,5),2)*.4
def ell(cx,cz,a,b,t,w=0):
    c,s=math.cos(t),math.sin(t);u=(xx-cx)*c+(zz-cz)*s;v=-(xx-cx)*s+(zz-cz)*c;return (1-np.hypot(u/a,v/b))*min(a,b)+w*wob
def box(x0,z0,x1,z1,r=0):dx=np.maximum(x0+r-xx,xx-x1+r);dz=np.maximum(z0+r-zz,zz-z1+r);return -(np.hypot(np.maximum(dx,0),np.maximum(dz,0))+np.minimum(np.maximum(dx,dz),0)-r)
def rect(tx,tz,ta,h,w,r=1.):
    c,s=math.cos(ta),math.sin(ta);u=abs((xx-tx)*c+(zz-tz)*s)-h+r;v=abs(-(xx-tx)*s+(zz-tz)*c)-w+r;return -(np.hypot(np.maximum(u,0),np.maximum(v,0))+np.minimum(np.maximum(u,v),0)-r)
big=np.full((nz,nx),-1e3,np.float32)
def line(P,w,taper=None):
    o=big.copy();P=np.asarray(P,float)
    for i in range(len(P)-1):
        a,b=P[i],P[i+1];m=(w if taper is None else taper[i])+26;I=slice(max(0,int((min(a[1],b[1])-m-Z0)*R)),max(0,int((max(a[1],b[1])+m-Z0)*R))),slice(max(0,int((min(a[0],b[0])-m-X0)*R)),max(0,int((max(a[0],b[0])+m-X0)*R)));px,pz=xx[I]-a[0],zz[I]-a[1];d=b-a;t=np.clip((px*d[0]+pz*d[1])/(d@d+1e-9),0,1);ww=w if taper is None else taper[i]+(taper[i+1]-taper[i])*t;o[I]=np.maximum(o[I],ww-np.hypot(px-d[0]*t,pz-d[1]*t))
    return o
def sdf(m):return (np.where(m,edt(m)-.5,-edt(~m)+.5)/R).astype(np.float32)
def poly(L):
    I=Image.new('L',(nx,nz));d=ImageDraw.Draw(I)
    for P in L:d.polygon([((x-X0)*R,(z-Z0)*R) for x,z in P],fill=1)
    return sdf(np.asarray(I)>0)
fair=big.copy();short=big.copy();green=big.copy();tee=big.copy();water=big.copy();hd=np.full((nz,nx),1e6,np.float32);hid=np.zeros((nz,nx),np.uint8);out={'holes':[]}
for l in C.LAKES+C.BAYS:water=np.maximum(water,ell(*l,1.3))
BR=C.spline(BROOK,10);water=np.maximum(water,line(BR,0,[1.25+.3*math.sin(i*.35) for i in range(len(BR))])+.25*wob)
BK=C.bunkers()+WASTE
# the bunkers keep off anything else
BP=C.shapes([b[0] for b in BK]);sand=poly(BP);out['sand']=[dict(h=k,l=0,p=[round(float(v),2) for q in P for v in q],d=[round(float(v),2) for v in h],k=b[6]) for (b,k,h),P in zip(BK,BP)]
play=big.copy()
for k,r in enumerate(RUNS):
    play=np.maximum(play,line(r.C[:-14],4.))
    par,P,hw,G,Cc,L=r.par,r.P,r.hw,r.G,r.C,r.L;gx,gz=P[-1];ga=GT[k];g=ell(gx,gz,G[0]*.94,G[1]*.9,ga,.35);q=ga+(.9 if k%2 else -.8);g=np.maximum(g,ell(gx+math.cos(q)*G[0]*.38,gz+math.sin(q)*G[1]*.38,G[0]*.66,G[1]*.62,ga+.5,.3));green=np.maximum(green,g)
    d=line(Cc,0);m=(-d)<hd;hid[m]=k;hd[m]=(-d)[m];F=big
    if hw:
        s0=19 if par>3 else L*.52;i0=int(np.searchsorted(r.seg,s0));w=lambda s:hw*(.68+.32*min(1,(s-s0)/22))*(1+.11*math.sin(s*.06+k*1.7)+.05*math.sin(s*.15+k))*(1 if s<L-18 else .86);F=line(Cc[i0:],0,[w(r.seg[i]) for i in range(i0,len(Cc))])+(.7 if par>3 else .4)*wob;i1=int(np.searchsorted(r.seg,9));F=np.maximum(F,line(Cc[i1:i0+2],.9))
    F=np.maximum(F,ell(gx,gz,G[0]+2.8,G[1]+2.6,ga,.45))
    if par==3:short=np.maximum(short,F)
    else:fair=np.maximum(fair,F)
    td=Cc[2]-Cc[0];ta=math.atan2(td[1],td[0]);u=td/np.linalg.norm(td);tees=[P[0],tuple(np.array(P[0])+u*8)];tee=np.maximum(tee,rect(*tees[0],ta,2.9,2.3));tee=np.maximum(tee,rect(*tees[1],ta,2.2,2.3)) if par>3 or L>45 else tee
    out['holes'].append(dict(par=par,yards=int(round(L*2.65)),pts=[[round(float(a),1),round(float(b),1)] for a,b in Cc[::4]]+[[gx,gz]],green=[gx,gz,round(G[0]*.94,1),round(G[1]*.9,1),round(ga,2)],tee=[*P[0],round(ta,3)],bunkers=[[round(float(b[0]),1),round(float(b[1]),1),round(math.sqrt(b[2]*b[3]),1)] for b,h,_ in BK if h==k]))
isl=np.maximum(ell(*ISLE,8.,7.4,.2,.35),line([(ISLE[0]-2,ISLE[1]-6),(ISLE[0]-4.5,ISLE[1]-18)],1.9));near=np.hypot(xx-ISLE[0],zz-ISLE[1])<26;water=np.where(near,np.minimum(water,-isl),water)
club=np.maximum.reduce([box(*b) for b in BOX]);inside=np.maximum.reduce([box(*b) for b in LAND])
water=np.minimum(water,-np.maximum(green,tee)-1.3);short=np.minimum(short,-water-.7);fair=np.minimum(fair,-water-.7);fair=np.maximum(fair,short);water=np.minimum(water,-sand-.9);water=np.minimum(water,inside-.6);fair=np.minimum(np.minimum(fair,-sand),inside-4)
S0=[((b[0][0],b[0][1]),b[0][2]+1.8) for b in BK]+[((x,-3.),9.) for x in(103,110,117,122)]+[((174,-73),6.),((174,-79),6.)];a,b,z=BRIDGE;PT=[];own_=[]
for lo,hi,s,e in((0,13,START,(a,z)),(13,16,(b,z),(b,z)),(16,18,(a,z),END)):
    q=C.path(RUNS[lo:hi],s,e,S0);q=np.c_[np.clip(q[:,0],LAND[1 if lo==13 else 0][0]+5.2,LAND[1 if lo==13 else 0][2]-5.2),np.clip(q[:,1],-97.5,199.5)];PT.append(q);cut=[0]
    for k in range(lo+1,hi):cut.append(cut[-1]+2+int(np.hypot(*(q[cut[-1]+2:]-np.array(C.HOLES[k][1][0])).T)[:150].argmin()))
    cut.append(len(q)-1)
    for k in range(lo,hi):
        Q=q[cut[k-lo]:cut[k-lo+1]+1];Q=np.r_[Q[:-1:3],Q[-1:]]
        if k==12:Q=np.r_[Q,[[b,z]]]
        if k==15:Q=np.r_[Q,[[a,z]]]
        out['holes'][k]['path']=[[round(float(u),1),round(float(v),1)] for u,v in Q]
for k_,q_ in enumerate(PT):hid[(line(q_,3.4)>0)&(fair<-.6)&(green<-1.6)]=k_ # a path opens with the hole it leads round
path=np.maximum.reduce([line(q,1.1) for q in PT]);wet=line(BR,2.2);path=np.minimum(path,np.where(wet>0,99,-water+.5));path=np.minimum(np.minimum(path,-green-.9),np.minimum(-tee-.5,-sand-.3))
out['cross']=[] # where the cart path goes over the brook
for q in PT:
    on=[(float(BR[np.hypot(*(BR-p).T).argmin()][0]),float(BR[np.hypot(*(BR-p).T).argmin()][1]),math.atan2(*(q[min(len(q)-1,i+1)]-q[max(0,i-1)]))) for i,p in enumerate(q) if np.hypot(*(BR-p).T).min()<1.9]
    while on:g=[v for v in on if math.hypot(v[0]-on[0][0],v[1]-on[0][1])<6];out['cross'].append([round(v,2) for v in g[len(g)//2]]);on=[v for v in on if v not in g]
at=lambda f,x,z:float(f[min(nz-1,max(0,int((z-Z0)*R))),min(nx-1,max(0,int((x-X0)*R)))])
tall=np.maximum.reduce([ell(*t,1.2) for t in TALL]);tall=np.minimum.reduce([tall,-fair-2.4,-green-3,-path-.9,-water-.7,-tee-1.6,-club-1,inside-3.4,-sand+.2])
# ---------- what the championship upgrades add: bunkers in clusters (level 3) and one sweeping one (level 6), more tees, stands, tents and cameras
KEEP=[['gs2',112.,-5.2,S,1,2,'stand'],['gs3',112.,-4.,S,3,9,'stand'],['gs1',88.5,-28.,S/2,2,3,'stand'],['gs2',87.6,-28.,S/2,4,9,'stand'],['gs1',173.5,-76.,S/2,2,9,'stand']]
SZ={'gs1':(5.4,3.4),'gs2':(9.6,5.6),'gs3':(12.6,7.0),'mq':(6.6,4.6),'pav':(9.5,6.5),'cam':(1.7,1.7),'trk':(6.2,2.1),'media':(8.5,5.),'led':(3.6,1.2),'comm':(2.6,2.2),'dish':(2.2,2.2),'hut':(4.6,4.2)}
LIM=np.minimum.reduce([-water-1.4,-path-1.2,-green-1,-tee-2.6,-club-.8,inside-4])
for m_,x_,z_,r_,*_ in KEEP:LIM=np.minimum(LIM,-rect(x_,z_,-r_,*SZ[m_],.5)-1)
occ=sand.copy();DUG=[];bk=[];sg=[];fts=[];bts=[]
def spot(c,a,b,t):
    Co,Si=math.cos(t),math.sin(t);m=99;o=99
    for u in np.linspace(-1,1,7):
        for v in(-1,1):x,z=c[0]+u*a*Co-v*b*Si,c[1]+u*a*Si+v*b*Co;m=min(m,at(LIM,x,z));o=min(o,-at(occ,x,z))
    return m,o
def dig(c,a,b,t,kd,bend,k,l,hi,L):
    global occ
    DUG.append(([float(c[0]),float(c[1]),a,b,t,700+len(DUG)*13,kd,bend],k,l,hi));L.append([round(float(c[0]),1),round(float(c[1]),1),round(math.sqrt(a*b),1)]);occ=np.maximum(occ,ell(c[0],c[1],a*1.05,b*1.1,t))
for k,r in enumerate(RUNS):
    par,hw,gr,gc=r.par,r.hw,max(r.G[:2]),np.array(r.P[-1],float);f,n=r.at,r.nrm;Cn=[]
    for t in(np.linspace(.3,.96,30) if par>3 else np.linspace(.6,1.,12)):
        for s_ in(-1,1):
            for o in(1.,2.2,3.6,5.2):
                for a_ in(9.4,8.,6.8):
                    b_=a_*.35;nr=np.hypot(*(f(t)-gc))<gr+5;p=f(t)+n(t)*s_*((gr+2 if nr or par==3 else hw)+b_+o-.8);d=n(t);tt=math.atan2(-d[0],d[1])+.12*s_;m,q=spot(p,a_,b_,tt)
                    if m>.5 and q>2.4:Cn.append((a_*.4+rg.random()*1.4-abs(t-(.8 if par<5 else .62))*3-o*.12,p,a_,b_,tt,s_,d))
    if Cn and k!=16:Cn.sort(key=lambda c:-c[0]);_,p,a_,b_,tt,s_,d=Cn[0];dig(p,a_,b_,tt,3,.9*s_*(-1 if par==3 else 1),k,6,np.array([d[1],-d[0]])*.3+d*s_*.9,sg)
    want=2 if par>3 else 1;got=0;Cn=[]
    for t in(np.linspace(.3,.9,31) if par>3 else np.linspace(.74,1.,9)):
        for s_ in(-1,1):
            a_=rg.uniform(2.8,3.8);b_=a_*rg.uniform(.48,.58);p=f(t)+n(t)*s_*((hw if par>3 else gr+2.2)+b_*.5);d=n(t);tt=math.atan2(-d[0],d[1])+rg.uniform(-.35,.35);m,q=spot(p,a_,b_,tt)
            if m>.5 and q>3.4:Cn.append((rg.random(),p,a_,b_,tt,s_,d,t))
    Cn.sort(key=lambda c:c[0])
    for _,p,a_,b_,tt,s_,d,t in Cn:
        if got>=want or k==16:break
        if spot(p,a_,b_,tt)[1]<3.4:continue
        dig(p,a_,b_,tt,2 if a_>3.3 else 0,.4*s_,k,3,np.array([d[1],-d[0]])*.5+d*s_*.8,bk);got+=1
        for dt in(.06,-.06,.08,-.08):
            r_=rg.uniform(1.8,2.3);p2=f(t+dt)+n(t+dt)*s_*((hw if par>3 else gr+2.2)+r_*.9+rg.uniform(0,1.));m,q=spot(p2,r_,r_*.78,tt)
            if m>.5 and q>1.2:dig(p2,r_,r_*.78,tt+.4,1,0,k,3,np.array([d[1],-d[0]])*.5+d*s_*.8,bk);break
DP=C.shapes([d[0] for d in DUG]);out['sand']+=[dict(h=k,l=l,p=[round(float(v),2) for q in P for v in q],d=[round(float(v),2) for v in hi],k=b[6]) for (b,k,l,hi),P in zip(DUG,DP)];late=poly(DP);occ=np.maximum(sand,late);tall=np.minimum(tall,-late+.2)
keep=np.maximum.reduce([fair+1.2,green+2.4,occ+1.2,path+1.,water+1.6,club+.6,-inside+4.4]);teeo=tee.copy();ft=big.copy();bt=big.copy()
def room(x,z,t,h,w,F):c,s=math.cos(t),math.sin(t);return -max(at(F,x+c*u-s*v,z+s*u+c*v) for u in np.linspace(-h,h,5) for v in np.linspace(-w,w,5))
for k,r in enumerate(RUNS):
    tx,tz,ta=out['holes'][k]['tee'];c,s=math.cos(ta),math.sin(ta);fl=[]
    for base in((15.,21.5) if r.par>3 else (9.,15.)):
        F=np.maximum(keep,teeo+1.);_,u,v=max(((min(room(tx+c*(base+u)-s*v,tz+s*(base+u)+c*v,ta,2,1.9,F),.4)-abs(v)*.05-abs(u)*.05,u,v) for u in np.arange(-3,6,1.) for v in np.arange(-5,6,1.)),key=lambda q:q[0]);x,z=tx+c*(base+u)-s*v,tz+s*(base+u)+c*v;q=rect(x,z,ta,2,1.9);ft=np.maximum(ft,q);teeo=np.maximum(teeo,q);fl.append([round(float(x),1),round(float(z),1)])
    fts.append(fl)
for k in range(18):
    tx,tz,ta=out['holes'][k]['tee'];c,s=math.cos(ta),math.sin(ta);F=np.maximum(keep,teeo+.8);best=None
    for u in np.arange(-15,1.,1.):
        for v in np.arange(-12,12.1,1.):
            if u>-6 and abs(v)<6:continue
            x,z=tx+c*u-s*v,tz+s*u+c*v;m=room(x,z,ta,3.,2.3,F);q=min(m,.4)*3-math.hypot(u+7.5,v)*.1
            if best is None or q>best[0]:best=(q,x,z,m)
    _,x,z,m=best;q=rect(x,z,ta,3.,2.3);teeo=np.maximum(teeo,q);bt=np.maximum(bt,q);bts.append([round(float(x),1),round(float(z),1)])
    if m<0:print('tight back tee',k+1,round(m,2))
tall=np.minimum.reduce([tall,-teeo-1.4])
solid=np.maximum.reduce([play,fair+1.8,green+3.6,occ+1,path+1.2,water+1.2,teeo+2,club+.4,-inside+4.2]);use=big.copy();pos=[]
def find(kind,x0,z0,rmin,rmax,face=None,pref=None,lim=.3,bias=.06):
    w,d=SZ[kind];best=None;FF=np.maximum(solid,use)
    for rr in np.arange(rmin,rmax+.1,1.):
        for an in np.arange(0,2*S,S/36):
            x,z=x0+math.sin(an)*rr,z0+math.cos(an)*rr;fx,fz=(x0,z0) if face is None else face;ry=math.atan2(fx-x,fz-z);m=-max(at(FF,x+math.cos(ry)*u+math.sin(ry)*v,z-math.sin(ry)*u+math.cos(ry)*v) for u in np.linspace(-w,w,9) for v in np.linspace(-d,d,7));q=min(m,lim)*6-(rr-rmin)*bias
            if pref is not None:q-=abs((an-pref+S)%(2*S)-S)*.45
            if best is None or q>best[0]:best=(q,x,z,ry,m)
    return best
def grow(tr,steps,*a_,**k_):
    global use
    for cutoff in range(len(steps),0,-1): # the biggest that will fit
        q,x,z,ry,m=find(steps[cutoff-1][0],*a_,**k_)
        if m>-.25:break
    else:print('no room for',steps[0][0],a_[:2],round(m,1));return
    w,d=SZ[steps[cutoff-1][0]];use=np.maximum(use,rect(x,z,-ry,w,d,.5)+.8);st=steps[:cutoff]
    for i,(mm,l) in enumerate(st):pos.append([mm,round(float(x),1),round(float(z),1),round(float(ry),3),l,st[i+1][1]-1 if i+1<len(st) else 9,tr])
for m_,x_,z_,r_,lo_,hi_,tr_ in KEEP:
    w_,d_=SZ[m_];use=np.maximum(use,rect(x_,z_,-r_,w_,d_,.5)+.8);pos.append([m_,x_,z_,round(r_,3),lo_,hi_,tr_]);m=-max(at(np.maximum(solid-np.where(club>-1,99,0),club*0-99),x_+math.cos(r_)*u+math.sin(r_)*v,z_-math.sin(r_)*u+math.cos(r_)*v) for u in np.linspace(-w_,w_,9) for v in np.linspace(-d_,d_,7))
    if m<-1:print('in the way',m_,x_,z_,round(m,1))
Gr=lambda k:RUNS[k].P[-1];Te=lambda k:RUNS[k].P[0]
grow('stand',[('gs1',2),('gs2',5)],*Gr(8),13,28,pref=S*.5)
grow('stand',[('gs1',3),('gs2',5)],*Gr(15),13,28,pref=S*.5);grow('stand',[('gs1',1)],*Te(0),8,22,pref=S*1.6)
for k,p in((13,S),(14,S*1.5),(2,S*.5),(9,S*.5),(11,0.),(5,S*1.5),(7,S*.5),(3,S),(10,S)):grow('stand',[('gs1',4 if k in(13,2) else 5)],*Gr(k),12,26,pref=p)
# the tent village, on the yard by the lake
put=[('mq',285.8,134.5,S,1,9,'tent'),('mq',271.5,141,S,1,9,'tent'),('mq',296.5,145.2,-3.,1,9,'tent'),('mq',281,155.5,0.,2,9,'tent'),('mq',291.4,166.6,.07,2,9,'tent'),('mq',262.8,113.3,S/2,3,9,'tent'),('mq',311.8,97,-S/2,4,9,'tent')]
grow('tent',[('mq',2)],112,50,0,14,face=(300,50));grow('tent',[('pav',3)],112,34,0,14,face=(300,34));grow('tent',[('mq',4)],110,64,0,12,face=(300,64));
for l,k,p in((1,17,S*.5),(1,0,0.),(1,16,S*1.5),(2,15,0.),(2,8,S),(2,14,0.),(2,2,S*.5),(2,13,S),(2,5,S*.5),(3,1,S),(3,3,S),(3,4,S),(3,7,S*.5),(3,9,S*.5),(3,10,S*.5),(3,11,0.),(3,12,0.),(3,6,S)):grow('tv',[('cam',l)],*Gr(k),11,24,pref=p)
for l,k,p in((1,17,S*.75),(2,16,S),(3,8,S*1.1),(4,0,S*.2)):grow('stand',[('led',l)],*(Gr(k) if k else Te(k)),14,34,pref=p,bias=.03)
put+=[('trk',295,-37,0.,1,9,'tv'),('trk',295,-30.4,0.,2,9,'tv'),('media',294.5,-50,0.,3,9,'tv'),('dish',306,-34.5,-.07,2,9,'tv'),('dish',284.6,-36.5,.07,3,9,'tv')]
for m_,x_,z_,r_,lo_,hi_,tr_ in put:w_,d_=SZ[m_];use=np.maximum(use,rect(x_,z_,-r_,w_,d_,.5)+.8);pos.append([m_,x_,z_,round(r_,3),lo_,hi_,tr_])
grow('tv',[('comm',2)],*Gr(17),14,30,pref=S*.35);pos.append(['pav',332,187,3.142,3,9,'tent']);use=np.maximum(use,rect(332,187,0,9.6,6.4,.5)+.8) # the patrons' pavilion, over the fifteenth green
HUTS=[[-122,64,-.3],[112,26,0],[178,42,0],[267,124,.3]]
for h in HUTS:
    FF=np.maximum(solid,use);x,z=max(((h[0]+a,h[1]+b) for a in np.arange(-9,9.1,1) for b in np.arange(-9,9.1,1)),key=lambda q:min(room(*q,-h[2],3.4,3.,FF),.4)*5-math.hypot(q[0]-h[0],q[1]-h[1])*.1);h[0],h[1]=round(float(x),1),round(float(z),1);ry=h[2];m0=room(x,z,-ry,3.2,2.8,FF)
    use=np.maximum(use,rect(x,z,-ry,4,3.6,.5)+.8)
    if m0<0:print('hut in the way',x,z,round(m0,1))
out['tour']=dict(bk=bk,sg=sg,ft=fts,bt=bts,pos=pos,cut=[]);out['lakes']=C.LAKES[:4]+[(286,46,54,24,.04+S/2)];out['brook']=[[round(float(u),1),round(float(v),1)] for u,v in BR[::4]]+[list(BROOK[-1])];out['tall']=TALL;out['bridge']=BRIDGE;out['huts']=HUTS;out['box']=[X0,Z0,W,D]
ds=lambda a:a.reshape(nz//2,2,nx//2,2).mean((1,3));enc=lambda a:np.clip(np.round((np.clip(ds(a),-8,8)/16+.5)*255),0,255).astype(np.uint8);Sm=lambda a:enc(gaussian_filter(sdf(a>0),1.1)) if (a>0).any() else enc(a)
for n,L in(('a',(fair,green,sand)),('b',(water,path,tee)),('c',(poly([P for P,d in zip(DP,DUG) if d[2]==3]),poly([P for P,d in zip(DP,DUG) if d[2]==6]),ft)),('d',(tall,bt,np.full_like(tall,-9)))):Image.fromarray(np.dstack([Sm(v) for v in L])).save(A+f'city_{n}.webp',lossless=True,method=6)
# which hole a spot belongs to, one dot to the two metres; and, for planting, how far each spot is from anything in play
out['hid']=base64.b64encode(hid[4::8,4::8].tobytes()).decode();open_=np.minimum.reduce([-fair-4.2,-green-5,-sand-1.4,-path-1.8,-water-1.2,-tee-3.4,inside-3.6]);o4=np.minimum.reduce([open_,-teeo-2.6,-late-1.2,-use-.4]);e8=lambda a:base64.b64encode(np.clip(np.round(a[4::8,4::8]*10+128),0,255).astype(np.uint8).tobytes()).decode();out['open']=e8(open_);out['openT']=e8(o4);out['n']=[nx//8,nz//8]
fe=[];cell={}
for _ in range(90000): # where the clumps of tall grass stand
    x,z=rg.uniform(X0,X0+W),rg.uniform(Z0,Z0+D)
    if at(tall,x,z)<.3:continue
    i,j=int(x//1.5),int(z//1.5)
    if any((a-x)**2+(b-z)**2<2.1 for u in(-1,0,1) for v in(-1,0,1) for a,b in cell.get((i+u,j+v),())):continue
    cell.setdefault((i,j),[]).append((x,z));fe.append([round(float(x),1),round(float(z),1)])
out['fesc']=fe;print('clumps',len(fe))
json.dump(out,open(A+'cityland.json','w'),separators=(',',':'));H=out['holes'];print([h['yards'] for h in H],sum(h['yards'] for h in H),'par',sum(h['par'] for h in H[:9]),sum(h['par'] for h in H[9:]),'bunkers',len(BK),len(bk),len(sg),'places',len(pos),{f'city_{n}':os.path.getsize(A+f'city_{n}.webp')//1024 for n in'abcd'},os.path.getsize(A+'cityland.json')//1024)
if os.environ.get('MAP'):
    im=np.zeros((nz,nx,3))+np.array([150,165,95.]);im[inside<0]=(120,120,118)
    for m,c in((club,(176,150,120)),(tall,(196,178,98)),(fair,(110,160,70)),(tee,(60,190,60)),(green,(140,210,100)),(water,(60,110,150)),(path,(214,204,178)),(sand,(244,226,180)),(late,(255,200,240)),(ft,(30,120,255)),(bt,(255,90,60))):im[m>0]=c
    I=Image.fromarray(im.astype(np.uint8));d=ImageDraw.Draw(I);P=lambda x,z:((x-X0)*R,(z-Z0)*R);CL=dict(stand=(20,20,160),tent=(250,250,250),tv=(160,20,20))
    for m,x,z,ry,lo,hi,tr in pos:w,dd=SZ[m];c,s=math.cos(ry),math.sin(ry);d.polygon([P(x+c*u+s*v,z-s*u+c*v) for u,v in((-w,-dd),(w,-dd),(w,dd),(-w,dd))],outline=CL[tr],width=3);d.text(P(x,z),str(lo),fill=CL[tr])
    for x,z,ry in HUTS:d.ellipse([*P(x-4,z-4),*P(x+4,z+4)],outline=(255,0,255),width=3)
    for k,r in enumerate(RUNS):u,v=P(*r.P[0]);d.ellipse([u-14,v-14,u+14,v+14],fill=(250,247,234));d.text((u-5,v-6),str(k+1),fill=(0,0,0))
    I.save(os.environ['MAP'])
