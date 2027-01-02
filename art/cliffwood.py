# Trees of the cliff club: sea cypress shaped by the wind, big round-headed pines and low scrub. Each at three levels of detail (name, name_, name__).
# The leaf cards and the packing are those of art/m_trees.py.  python art/cliffwood.py
import os,re
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'m_trees.py')).read();head,tail=src.split("S={'oakA'",1);exec(head);tail=tail[tail.index('buf=bytearray()'):].replace("'trees.json'","'cliffwood.json'")
def puff(T,r,c,R,n,size,q0,low=-.15,flat=1.,ao0=.45,mix=.75): # a cushion of leaves: cards over a flattened ball, darker underneath
    c=np.array(c,float);R=np.array(R,float)
    for i in range(n):
        u=1-(1-low)*((i+.5)/n);a=i*2.39996+r.uniform(0,.6);sq=math.sqrt(max(0,1-u*u));o=np.array([math.cos(a)*sq,u,math.sin(a)*sq]);k=r.uniform(.86,1.08);P=c+o*R*k;nr=np.array([o[0]/R[0],o[1]/R[1]*flat+.12,o[2]/R[2]]);nr/=np.linalg.norm(nr);ao=(ao0+(1-ao0)*np.clip(u*.75+.42,0,1))*r.uniform(.9,1.05);s=size*r.uniform(.85,1.2);T.card(P,nr+r.normal(0,.24,3),r.uniform(0,6.28),s,s*.92,(5-q0 if q0>1 else q0) if r.random()>mix else q0,min(1,ao),.55,nr)
def cypress(seed,H,S,den,size,lean=1.6,q=3): # S: cushions (x, y, z, radius, thickness) in parts of the height
    r=np.random.default_rng(seed);T=Tree();t=H*.045;T.tube([(-.2,-.5,0),(.1,H*.14,.05),(lean*.42,H*.34,-.1),(lean*.8,H*.56,.1),(lean*1.1,H*.74,0)],[t*1.35,t,t*.82,t*.6,t*.3],7 if den>.95 else 4)
    for k,(x,y,z,R,h) in enumerate(S):
        x,y,z,R,h=(v*H for v in(x,y,z,R,h));f=min(.62,max(.2,y/H-.28));b=(lean*f*1.35,H*f,0);den>.95 and T.tube([b,((x*.55+b[0]*.45),(y*.5+b[1]*.5)-.02*H,z*.6),(x,y-h*.3,z)],[t*.55,t*.36,t*.12],5);puff(T,r,(x,y,z),(R*1.12,h,R),max(5,int(den*R*R/(size*size)*6.2)),size,q,-.10,1.)
    return T
def bigpine(seed,H,W,den,size,n=9,q=2): # bare below, a broken round head above
    r=np.random.default_rng(seed);T=Tree();t=H*.022;bx=r.uniform(-.5,.5);P=[(0,-.4,0),(bx*.3,H*.3,.1),(bx,H*.62,-.1),(bx*1.1,H*.93,0)];T.tube(P,[t*1.25,t,t*.7,t*.2],7 if den>.95 else 4)
    for k in range(n):
        f=k/(n-1);y=H*(.44+.50*f);a=k*2.39996+seed;R=W*(.34+.20*math.sin(math.pi*min(1,f*1.05+.12)))*r.uniform(.85,1.15);o=W*(.62*(1-f**1.6)+.03)*r.uniform(.8,1.1);c=(bx*f+math.cos(a)*o,y+r.uniform(-.3,.3),math.sin(a)*o);den>.95 and T.tube([(bx*f,y-H*.07,0),(bx*f+math.cos(a)*o*.6,y-H*.02,math.sin(a)*o*.6),(c[0],c[1]-.1,c[2])],[t*.42,t*.28,t*.1],4);puff(T,r,c,(R,R*.62,R),max(5,int(den*R*R/(size*size)*7.2)),size,q,-.35,1.,.42)
    return T
def scrub(seed,R,h,n,size,q):
    r=np.random.default_rng(seed);T=Tree()
    for k in range(3):a=k*2.1+seed;puff(T,r,(math.cos(a)*R*.42,h*.25,math.sin(a)*R*.42),(R*.62,h*r.uniform(.6,1),R*.6),n//3,size,q,0.,1.,.5)
    return T
CA=[(.16,.90,0,.34,.115),(-.14,.72,.20,.30,.10),(.44,.76,-.10,.32,.10),(.12,.62,-.34,.27,.09),(.34,.58,.32,.28,.09),(-.24,.54,-.16,.22,.08)];CB=[(.30,.86,.05,.36,.10),(.66,.74,-.12,.31,.09),(.02,.70,-.24,.27,.09),(.40,.62,.34,.29,.08),(.92,.64,.16,.22,.07)];CC=[(.0,.80,0,.20,.19),(.06,.56,.10,.29,.19),(-.10,.50,-.10,.28,.18),(.02,.30,.0,.33,.17)]
S={}
for s,den,z,n in(('',1.8,1.75,10),('_',.949,2.3,9),('__',.94,3.9,6)):
    S['mcA'+s]=cypress(4,9.2,CA[:6 if z<4 else 4],den,z*1.0,1.5,3);S['mcB'+s]=cypress(9,7.6,CB[:5 if z<4 else 3],den,z*.95,2.8,2);S['mcC'+s]=cypress(5,7.0,CC[:4],den,z*.95,.2,3);S['mpA'+s]=bigpine(3,17.5,6.4,den,z*1.25,n,1);S['mpB'+s]=bigpine(8,14.5,5.6,den,z*1.2,n,1);S['mpC'+s]=bigpine(12,20.5,6.0,den,z*1.25,n+1,1)
for s,n,z in(('',42,.8),('_',15,1.5)):S['scrA'+s]=scrub(1,1.7,1.0,n,z,0);S['scrB'+s]=scrub(2,1.3,.75,n,z*.85,0)
S={('cw'+k):v for k,v in S.items()}
exec(tail)
