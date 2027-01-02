# Planting that fills the open ground round the clubs: shrubs, flower drifts, tall grasses and planted islands for a small tree.
from garden import *
ALL={}
def prop(f):p=Prop(f.__name__);f(p);ALL[f.__name__]=p;return f
OLIVE='#6b8f4a';DEEPL='#2f5a30';LIME='#7ea24c'
def soil(p,r,seed=1,sx=1.,col=SOIL):
    g=np.random.default_rng(seed);a=g.uniform(0,6);R=lambda t:r*(.90+.11*math.sin(2*t+a)+.06*math.sin(3*t+2*a));flat(p,[(math.cos(t)*R(t)*sx,math.sin(t)*R(t)) for t in np.linspace(0,2*pi,int(10+r*6))[:-1]],.06,col,0,1.,.10)
def blossom(p,x,z,r,cols,seed,n,hk=.85,leaf=DEEPL):   # a rounded shrub covered in flowers
    g=np.random.default_rng(seed);orb(p,r,x,r*.62,z,tint(leaf,g.uniform(.9,1.15)),8,(1,hk,1))
    for k in range(n):
        a=g.uniform(0,2*pi);e=math.asin(g.uniform(.05,1));c=np.array((math.cos(a)*math.cos(e),math.sin(e),math.sin(a)*math.cos(e)));q=np.array((x,r*.62,z))+c*r*np.array((1,hk,1))*1.02;t=np.cross(c,(0,1,.01));t/=np.linalg.norm(t);b=np.cross(c,t);s=g.uniform(.09,.15);p.sheet([tuple(q+(t*math.cos(u)+b*math.sin(u))*s) for u in np.arange(4)*pi/2+a],double=False,col=cols[int(g.integers(len(cols)))],rough=.9)
def plume(p,x,z,h,seed,col='#b9a86a',top='#e2d2a4',n=13,r=.55):   # fountain grass with pale heads
    g=np.random.default_rng(seed)
    for k in range(n):
        a=k*2.4+g.uniform(-.3,.3);q=g.uniform(.25,1)*r;H=h*g.uniform(.75,1.1);c,s=math.cos(a),math.sin(a);w=.05;m=(x+c*q*.5,H*.72,z+s*q*.5);e=(x+c*q,H*(1-.25*q),z+s*q);p.sheet([(x-s*w,.02,z+c*w),(x+s*w,.02,z-c*w),(m[0]+s*w*.8,m[1],m[2]-c*w*.8),(m[0]-s*w*.8,m[1],m[2]+c*w*.8)],double=True,col=tint(col,g.uniform(.75,1.1)))
        if k%2==0:p.sheet([(m[0]-s*.06,m[1],m[2]+c*.06),(m[0]+s*.06,m[1],m[2]-c*.06),(e[0]+s*.03,e[1]+.1,e[2]-c*.03),(e[0]-s*.03,e[1]+.1,e[2]+c*.03)],double=True,col=tint(top,g.uniform(.9,1.1)))
@prop
def plBox(p):   # evergreens, 1.2 m across the group
    for x,z,r,c in((-.35,-.1,.72,DEEPL),(.62,.2,.52,LEAF),(-.2,.72,.42,OLIVE),(.45,-.62,.40,LEAF2)):orb(p,r,x,r*.55,z,c,9,(1,.86,1))
@prop
def plPink(p):
    for i,(x,z,r) in enumerate(((-.4,-.1,.70),(.62,.25,.56),(.05,.75,.42))):blossom(p,x,z,r,['#d6637b','#e58a9c','#c94f6d'],i+2,int(20*r+8))
@prop
def plWhite(p):
    for i,(x,z,r) in enumerate(((.35,-.15,.68),(-.6,.2,.54),(.0,.72,.44))):blossom(p,x,z,r,['#f6f1e4','#e9ecf0','#cfd8ea'],i+9,int(20*r+8),.8,LEAF)
@prop
def plGrass(p):
    for i,(x,z,h) in enumerate(((-.35,-.2,1.35),(.55,.1,1.1),(.0,.65,.9))):plume(p,x,z,h,i+3)
@prop
def plDrift(p):   # a flower bed with a loose edge, 3.4 x 2.4 m
    soil(p,1.35,4,1.3);g=np.random.default_rng(8)
    for i,(x,z,r) in enumerate(((-1.25,.1,.40),(-.65,-.55,.42),(-.5,.45,.44),(.15,-.1,.46),(.25,.72,.36),(.85,-.5,.42),(1.0,.30,.44),(.2,-.85,.32),(1.5,-.05,.30))):clump(p,x,z,r,[PINKS[i*2%5],PINKS[(i+1)%5]],i+2,leaf=[LEAF2,OLIVE,LEAF][i%3])
def isle(p,ring,seed,rad=2.5):
    soil(p,rad,seed)
    for i,(a,q,k,s) in enumerate(ring):
        x,z=math.cos(a)*q,math.sin(a)*q
        if k=='b':orb(p,s,x,s*.55,z,[DEEPL,LEAF,OLIVE,LEAF2][i%4],8,(1,.85,1))
        elif k=='p':blossom(p,x,z,s,['#d6637b','#e58a9c','#f0b6c2'],i+seed,int(22*s+6))
        elif k=='w':blossom(p,x,z,s,['#f6f1e4','#e9ecf0','#dfe4f2'],i+seed,int(22*s+6),.8,LEAF)
        elif k=='g':plume(p,x,z,s*2.2,i+seed,n=11)
        elif k=='r':boulder(p,x,s*.25,z,s,i+seed,n=16)
        else:clump(p,x,z,s,[PINKS[(i+seed)%5],PINKS[(i+seed+1)%5]],i+seed)
@prop
def plIsleA(p):isle(p,[(0,1.5,'p',.55),(.75,1.75,'f',.40),(1.4,1.45,'b',.50),(2.1,1.8,'f',.42),(2.8,1.5,'p',.50),(3.5,1.8,'f',.38),(4.1,1.4,'b',.56),(4.8,1.75,'f',.42),(5.5,1.6,'w',.46),(.4,.8,'f',.34),(2.5,.85,'f',.34),(4.4,.75,'f',.30)],5)
@prop
def plIsleB(p):isle(p,[(.2,1.4,'b',.60),(.95,1.6,'g',.5),(1.7,1.5,'w',.50),(2.35,1.75,'r',.42),(2.9,1.45,'b',.52),(3.6,1.6,'w',.46),(4.3,1.5,'g',.55),(5.0,1.55,'b',.46),(5.7,1.7,'f',.38),(1.3,.75,'f',.32),(3.9,.8,'f',.32)],11,2.3)
@prop
def plRough(p):   # long golden grass for the edges of the course: thin blades in loose clumps, green at the foot and pale at the tip, all leaning with the wind
    g=np.random.default_rng(3);C=[(math.cos(a)*q,math.sin(a)*q,r) for a,q,r in((.3,.2,.5),(1.9,.85,.42),(3.4,.95,.46),(4.9,.8,.40),(5.9,1.05,.34))]
    for k in range(64):
        X,Z,R=C[k%5];a=g.uniform(0,2*pi);q=math.sqrt(g.uniform(0,1))*R;x,z=X+math.cos(a)*q,Z+math.sin(a)*q;h=g.uniform(.42,.86)*(1.15-.5*q/R);w=g.uniform(.020,.032);b=g.uniform(0,pi);c,s_=math.cos(b)*w,math.sin(b)*w;u,v=math.cos(a)*q*.45+.13+g.uniform(-.06,.06),math.sin(a)*q*.45+.05+g.uniform(-.06,.06);f=g.uniform(.8,1.15);m=(x+u*.35,h*.60,z+v*.35)
        p.sheet([(x-c,-.02,z-s_),(x+c,-.02,z+s_),(m[0]+c*.8,m[1],m[2]+s_*.8),(m[0]-c*.8,m[1],m[2]-s_*.8)],double=True,col=tint('#8f9048',f));p.sheet([(m[0]-c*.9,m[1],m[2]-s_*.9),(m[0]+c*.9,m[1],m[2]+s_*.9),(x+u+c*.25,h,z+v+s_*.25),(x+u-c*.25,h,z+v-s_*.25)],double=True,col=tint('#cdb877',f))
@prop
def plWild(p):   # wild shrubs under the trees
    for x,z,r,c in((-.6,0,.75,'#55702f'),(.55,.35,.58,'#65803a'),(.25,-.65,.48,'#4b672e')):orb(p,r,x,r*.45,z,c,8,(1.05,.74,1))
    for i,(x,z) in enumerate(((1.15,-.1),(-.15,1.0))):plume(p,x,z,.8,i+40,'#a39a58','#c9ba7e',8,.4)
