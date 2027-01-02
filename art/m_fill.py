# What fills the gaps in the city: tree guards, railed beds and cafe tables on the pavements, back yards between the buildings, and the corners of the old park.
from garden import *
from m_city import STEEL,LIME,BR1,BR2,BR3,PANE,GREYC,AWN
from m_range import wheel
from m_club import car
ALL={}
def prop(f):p=Prop(f.__name__);f(p);ALL[f.__name__]=p;return f
BLK='#23282b';PINKY=['#d6637b','#f3ead8','#e0b23f','#c79bd0'];GROUND='#a19b8f'
def hoops(p,x0,x1,z,h=.5,n=None,col=BLK,ry=0):   # low iron hoops
    n=n or max(2,round((x1-x0)/.55));w=(x1-x0)/n
    for i in range(n):c=x0+w*(i+.5);p.tube([(c-w*.62,0,z),(c-w*.62,h*.7,z),(c-w*.4,h*.95,z),(c,h,z),(c+w*.4,h*.95,z),(c+w*.62,h*.7,z),(c+w*.62,0,z)],.022,3,col=col)
def chain(p,x0,z0,x1,z1,h=2.6,n=None,col='#5b6468'):   # chain-link between posts
    L=math.hypot(x1-x0,z1-z0);n=n or max(1,round(L/3.2))
    for i in range(n+1):t=i/n;p.cyl(.045,.045,h,(x0+(x1-x0)*t,h/2,z0+(z1-z0)*t),seg=5,col=col)
    for y in(.06,h-.04):p.rod((x0,y,z0),(x1,y,z1),.03,seg=4,col=col)
    p.sheet([(x0,.05,z0),(x1,.05,z1),(x1,h,z1),(x0,h,z0)],double=True,col=col,layer=MESH,rough=.6)
def fence(p,x0,z0,x1,z1,h=1.8,col='#8a6a4a'):   # close-boarded fence
    L=math.hypot(x1-x0,z1-z0);a=math.atan2(-(z1-z0),x1-x0);p.box(L,h,.07,((x0+x1)/2,h/2,(z0+z1)/2),(0,a,0),col=col,layer=TIMBER,bev=0,sub=0);p.box(L,.07,.16,((x0+x1)/2,h+.03,(z0+z1)/2),(0,a,0),col=tint(col,.8),bev=0,sub=0)
    n=max(1,round(L/2.4));[p.box(.13,h+.14,.13,(x0+(x1-x0)*i/n,(h+.14)/2,z0+(z1-z0)*i/n),(0,a,0),col=tint(col,.75),bev=0,sub=0) for i in range(n+1)]
def bench(p,x,z,ry=0,col=WOOD):
    with at(p,x,0,z,ry):p.box(1.7,.06,.42,(0,.45,0),col=col,layer=TIMBER,bev=0,sub=0);p.box(1.7,.36,.05,(0,.74,-.2),(-.14,0,0),col=col,layer=TIMBER,bev=0,sub=0);[p.box(.06,.45,.42,(s*.7,.22,0),col=BLK,bev=0,sub=0) for s in(-1,1)]
def tree(p,x,z,r=1.5,h=4.4,seed=1,col=LEAF):cloudtree(p,x,z,r,h,seed,col)
def dumpster(p,x,z,ry=0,col='#2f5a4a'):
    with at(p,x,0,z,ry):p.box(1.9,1.15,1.1,(0,.65,0),col=col,rough=.6,bev=.02,sub=0);p.box(1.96,.06,1.2,(0,1.27,-.02),(.1,0,0),col=BLK,bev=0,sub=0)
def picnic(p,x,z,ry=0,c='#8a6a4a'):
    with at(p,x,0,z,ry):p.box(1.8,.06,.75,(0,.74,0),col=c,layer=TIMBER,bev=0,sub=0);[p.box(1.8,.05,.28,(0,.44,s*.62),col=c,layer=TIMBER,bev=0,sub=0) for s in(-1,1)];[p.box(.08,.74,1.3,(s*.65,.36,0),col=tint(c,.7),bev=0,sub=0) for s in(-1,1)]
def box_(p,x,z,w,d,h=.5,c='#8a6a4a',seed=1,cols=PINKY):   # raised bed
    p.box(w,h,d,(x,h/2,z),col=c,layer=TIMBER if c!=LIME else CONC,bev=0,sub=0);p.box(w-.16,.04,d-.16,(x,h+.01,z),col=SOIL,bev=0,sub=0);g=np.random.default_rng(seed);n=max(2,int(w/.6))
    for i in range(n):u=x-w/2+w*(i+.5)/n;(clump(p,u,z,min(.34,d*.4),[cols[(i+seed)%len(cols)],cols[(i+seed+1)%len(cols)]],i+seed*9,h) if g.uniform()<.7 else orb(p,min(.3,d*.38),u,h+.14,z,LEAF2,7))
def chair(p,x,z,ry,y=0,col=WHITE,seat=GREEN):   # a plain one, for places nobody looks at closely
    with at(p,x,y,z,ry):p.box(.44,.05,.42,(0,.45,0),col=seat,bev=0,sub=0);p.box(.44,.42,.04,(0,.72,-.2),(-.12,0,0),col=col,bev=0,sub=0);[p.box(.03,.45,.4,(s*.19,.22,0),col=col,bev=0,sub=0) for s in(-1,1)]
# ---------- pavements
@prop
def treepit(p):   # iron guard round a street tree, flowers at its foot
    p.box(1.5,.05,1.5,(0,.02,0),col=SOIL,bev=0,sub=0)
    for i in range(4):
        with at(p,0,0,0,i*pi/2):hoops(p,-.72,.72,.74,.46,3)
    [clump(p,x,z,.3,[PINKY[k%4],PINKY[(k+1)%4]],k+2) for k,(x,z) in enumerate(((-.42,-.4),(.42,.42),(.42,-.38),(-.4,.42)))]
@prop
def kerbbed(p):   # long planted strip behind a hoop rail, 6 x 1.3 m
    p.box(6.,.14,1.3,(0,.06,0),col=LIME,layer=CONC,bev=0,sub=0);p.box(5.8,.05,1.1,(0,.13,0),col=SOIL,bev=0,sub=0);hoops(p,-2.9,2.9,.58,.58,9);hoops(p,-2.9,2.9,-.58,.58,9);g=np.random.default_rng(4)
    for i in range(9):x=-2.6+i*.65;(orb(p,.38,x,.34,g.uniform(-.1,.1),[LEAF,LEAF2][i%2],8) if i%3==1 else clump(p,x,g.uniform(-.15,.15),.38,[PINKY[i%4],PINKY[(i+2)%4]],i+3,.14))
@prop
def cafe(p):   # pavement tables behind planter boxes, 6.6 x 2.4 m
    for x in(-2.9,0,2.9):box_(p,x,1.0,1.7,.4,.55,BLK,int(x*3+12),['#d6637b','#f3ead8','#e0503f'])
    for s in(-1,1):box_(p,s*3.5,0,.4,1.6,.55,BLK,7+s,['#d6637b','#f3ead8','#e0503f'])
    for i,x in enumerate((-2.1,0,2.1)):table(p,x,-.15,.38,.02,BLK,CREAM);[chair(p,x+s*.72,-.15,s*pi/2,0,BLK,[OX,'#1f3350'][i%2]) for s in(-1,1)];umbrella(p,x,-.15,1.15,2.4,0,[OX,'#23412f','#c9962e'][i],CREAM)
@prop
def newsbox(p):   # a row of newspaper boxes and a litter bin
    for i,c in enumerate(('#c9503a','#1f3a66','#e0a52e','#2f5a4a')):x=-.95+i*.55;p.box(.44,.72,.42,(x,.72,0),col=c,rough=.45,bev=.02,sub=0);p.box(.32,.3,.02,(x,.84,.22),col='#f4f1e6',bev=0,sub=0);p.box(.1,.36,.1,(x,.18,0),col=BLK,bev=0,sub=0)
    p.cyl(.3,.26,.9,(1.5,.47,0),seg=10,col=BLK,rough=.6);p.cyl(.32,.32,.06,(1.5,.94,0),seg=10,col='#5b6468')
@prop
def scaffold(p):   # boarded walkway under scaffolding, 12 x 2.4 m
    for x in np.linspace(-5.9,5.9,6):[p.cyl(.05,.05,3.1,(x,1.55,z),seg=5,col='#b7babb') for z in(-1.1,1.1)]
    p.box(12.2,.16,2.6,(0,3.1,0),col='#8a6a4a',layer=TIMBER,bev=0,sub=0);[p.box(12.2,1.0,.08,(0,3.65,z),col='#22466e',bev=0,sub=0) for z in(1.28,)];[p.rod((-5.9+i*2.36,.1,-1.1),(-3.54+i*2.36,3.,-1.1),.03,seg=4,col='#b7babb') for i in range(5)];[p.box(.5,.1,.12,(-4.8+i*2.4,2.96,0),col='#fff2d0',emit=1.,bev=0,sub=0) for i in range(5)]
# ---------- back yards between the two rows of a block. 26 m along x, 9 m deep
@prop
def yardA(p):   # three little gardens with fences
    for i,x in enumerate((-8.8,0,8.8)):
        p.box(8.4,.07,8.6,(x,.03,0),col=['#7b9c52','#8aa85c','#74964e'][i],layer=TURF,bev=0,sub=0);p.box(3.6,.06,2.6,(x-1.6,.07,-2.6),col=['#b0744e','#b8b2a4','#a19b8f'][i],layer=[BRICK,PAVE,FLAG][i],bev=0,sub=0);tree(p,x+2.4,[1.8,-1.6,2.2][i],1.7,4.2,i+3,[LEAF,'#c98a3a','#6b8f4a'][i]);[clump(p,x-3.4+k*1.05,3.5,.46,[PINKY[(k+i)%4],PINKY[(k+i+1)%4]],k+i*9) for k in range(7)]
    table(p,-10.4,-2.6,.5,.06,WHITE);umbrella(p,-10.4,-2.6,1.3,2.4,.06,OX,CREAM);[chair(p,-10.4+math.cos(a)*.9,-2.6+math.sin(a)*.9,-a-pi/2,.06) for a in(0,2.1,4.2)];picnic(p,-1.5,-2.4,.1);p.cyl(1.5,1.5,.5,(6.8,.3,1.6),seg=18,col='#4f9db0',rough=.4);p.cyl(1.4,1.4,.04,(6.8,.53,1.6),seg=18,col=WATER,rough=.07);box_(p,-5.9,0,.9,3.4,.45)
    for x in(-13.1,-4.4,4.4,13.1):fence(p,x,-4.3,x,4.3,1.8)
    fence(p,-13.1,-4.35,13.1,-4.35,1.7,'#7a5a40');fence(p,-13.1,4.35,13.1,4.35,1.7,'#7a5a40')
@prop
def yardB(p):   # service yard: vans, bins, stacks of crates, wire fence
    p.box(26.2,.05,8.7,(0,.02,0),col='#5c6064',layer=ASPH,bev=0,sub=0);[p.box(.12,.02,4.4,(x,.055,-2.0),col='#e6e2d6',bev=0,sub=0) for x in(-12.4,-9.4,-6.4,-3.4,-.4)]
    for x,c in((-10.9,'#f1ede2'),(-4.9,'#3f5f6e')):
        with at(p,x,.03,-1.9):p.box(1.95,1.8,3.6,(0,1.4,-.6),col=c,rough=.4,bev=.06,sub=0);p.box(1.9,1.0,1.3,(0,.95,1.7),col=c,rough=.4,bev=.1,sub=0);p.box(1.97,.5,.9,(0,1.8,1.1),col=PANE,rough=.08,bev=0,sub=0);[wheel(p,s*.88,.36,z,.36,.24) for s in(-1,1) for z in(1.4,-1.6)]
    with at(p,-1.9,.03,-1.9):car(p,4.5,1.8,1.42,'#7d3630',(-1.6,1.,-.9,.3))
    for i,(x,c) in enumerate(((3.2,'#2f5a4a'),(5.6,'#2f5a4a'),(8.0,'#22466e'))):dumpster(p,x,-3.3,0,c)
    g=np.random.default_rng(3);[p.box(1.,.42,1.,(10.4+i%2*1.1,.24+(i//2)*.44,-3.2),(0,g.uniform(-.1,.1),0),col=['#b98b5a','#a5793f'][i%2],layer=TIMBER,bev=0,sub=0) for i in range(5)]
    chain(p,-13.,-4.3,13.,-4.3,2.4,8);chain(p,1.6,-4.3,1.6,.2,2.4,2);[box_(p,x,3.7,3.2,.8,.5,'#8a6a4a',k+2) for k,x in enumerate((-10.5,-6.8,4.,7.7,11.2))];tree(p,12.0,1.2,1.5,4.4,5)
@prop
def yardC(p):   # painted ball court behind wire
    p.box(18.,.06,8.8,(-4.,.03,0),col='#3d7a86',layer=ASPH,rough=.9,bev=0,sub=0);p.box(15.6,.06,7.4,(-4.,.045,0),col='#c26b3d',layer=ASPH,rough=.9,bev=0,sub=0);W='#f2efe4';T=lambda w,d,x,z:p.box(w,.02,d,(x,.08,z),col=W,bev=0,sub=0)
    T(15.6,.09,-4,3.66);T(15.6,.09,-4,-3.66);T(.09,7.4,-11.76,0);T(.09,7.4,3.76,0);T(.09,7.4,-4,0);[T(4.2,.08,-4+s*5.7,q*1.7) for s in(-1,1) for q in(-1,1)];[T(.08,3.4,-4+s*3.6,0) for s in(-1,1)];p.tube([(-4+math.cos(a)*1.5,.08,math.sin(a)*1.5) for a in np.linspace(0,2*pi,19)[:-1]],.045,3,closed=True,col=W)
    for s in(-1,1):
        with at(p,-4+s*7.5,0,0,-s*pi/2):p.cyl(.09,.09,3.0,(0,1.5,-.9),seg=7,col=BLK);p.rod((0,2.9,-.9),(0,3.2,.1),.06,seg=5,col=BLK);p.box(1.8,1.1,.06,(0,3.4,.15),col='#f4f1e6',bev=0,sub=0);p.tube([(math.cos(a)*.26,3.05,.48+math.sin(a)*.26) for a in np.linspace(0,2*pi,11)[:-1]],.025,4,closed=True,col='#e0602f')
    chain(p,-13.,-4.35,5.,-4.35,3.2,5);chain(p,5.,-4.35,5.,2.2,3.2,2);chain(p,-13.,-4.35,-13.,4.35,3.2,2)
    p.box(7.8,.06,8.6,(9.2,.03,0),col=GROUND,layer=PAVE,bev=0,sub=0);tree(p,10.6,-1.8,1.8,4.8,8,'#c98a3a');bench(p,7.6,2.9,pi);bench(p,10.4,2.9,pi);box_(p,12.5,0,.9,6.4,.5,LIME,4)
@prop
def yardD(p):   # courtyard cafe with lights
    p.box(26.,.06,8.7,(0,.03,0),col='#a9765a',layer=BRICK,bev=0,sub=0);[box_(p,x,z,4.2,.8,.5,LIME,k+3) for k,(x,z) in enumerate(((-10.6,-3.8),(-5.4,-3.8),(0,-3.8),(5.4,-3.8),(10.6,-3.8),(-10.6,3.8),(10.6,3.8)))];[tree(p,x,z,1.5,4.2,k+6,[LEAF,LEAF2][k%2]) for k,(x,z) in enumerate(((-11.4,0),(11.4,0),(0,.2)))]
    for k,(x,z) in enumerate(((-8,-1.1),(-5,1.4),(-2.8,-1.5),(2.8,-1.4),(5,1.5),(8,-1.)))  :table(p,x,z,.45,.06,BLK,CREAM);[chair(p,x+math.cos(a)*.8,z+math.sin(a)*.8,-a-pi/2,.06,BLK,OX) for a in(.4,2.5,4.6)];umbrella(p,x,z,1.25,2.45,.06,['#23412f','#c9962e',OX][k%3],CREAM)
    P=[(-12.6,-4.2),(0,-4.2),(12.6,-4.2),(12.6,4.2),(0,4.2),(-12.6,4.2)];[p.cyl(.05,.06,3.9,(x,1.95,z),seg=6,col=BLK) for x,z in P]
    for a,b in((0,4),(5,1),(1,3),(4,2)):A,B=P[a],P[b];[p.sph(.075,(A[0]+(B[0]-A[0])*t,3.85-1.6*t*(1-t),A[1]+(B[1]-A[1])*t),seg=5,ring=3,col='#ffe2a0',emit=1.) for t in np.linspace(.04,.96,11)];p.tube([(A[0]+(B[0]-A[0])*t,3.9-1.6*t*(1-t),A[1]+(B[1]-A[1])*t) for t in np.linspace(0,1,7)],.015,3,col=BLK)
# ---------- corners of the old park
@prop
def lowrail(p):   # two metres of low hoop rail along x
    hoops(p,-1.,1.,0,.52,4);p.rod((-1.,.18,0),(1.,.18,0),.018,seg=3,col=BLK)
@prop
def playpark(p):   # playground on soft ground, 15 x 10 m, low rail round it
    p.extrude([(math.cos(a)*7.4*(1+.06*math.sin(3*a)),math.sin(a)*4.9*(1+.06*math.sin(3*a+1))) for a in np.linspace(0,2*pi,31)[:-1]],.07,(0,.0,0),(-pi/2,0,0),col='#4f9aa2',rough=.95);p.extrude([(math.cos(a)*2.9-2.6,math.sin(a)*2.5+.4) for a in np.linspace(0,2*pi,25)[:-1]],.07,(0,.015,0),(-pi/2,0,0),col='#e0a84a',rough=.95)
    with at(p,-2.6,0,-.3):   # tower with a slide
        for x in(-.8,.8):[p.box(.14,3.3,.14,(x,1.65,z),col='#b8402c',bev=0,sub=0) for z in(-.8,.8)]
        p.box(1.8,.12,1.8,(0,1.5,0),col=WOOD,layer=TIMBER,bev=0,sub=0);p.lathe([(1.5,0),(.1,1.1),(0,1.12)],4,(0,3.2,0),(0,pi/4,0),col='#2c7a78',smooth=False);p.sheet([(-.45,1.55,.9),(.45,1.55,.9),(.45,.25,3.3),(-.45,.25,3.3)],double=True,col='#f2c23a',rough=.3);[p.sheet([(s*.45,1.85,.9),(s*.45,1.5,.9),(s*.45,.2,3.3),(s*.45,.5,3.3)],double=True,col='#e0a02e',rough=.3) for s in(-1,1)];[p.rod((-1.0-.12*k,.3+.3*k-.3,-.5),(-1.0-.12*k,.3+.3*k-.3,.5),.03,seg=4,col=BLK) for k in range(5)]
    with at(p,2.8,0,-1.8):   # swings
        for x in(-2,2):[p.rod((x,2.5,0),(x,0,s*.9),.06,seg=5,col='#2c7a78') for s in(-1,1)]
        p.rod((-2,2.5,0),(2,2.5,0),.06,seg=5,col='#2c7a78')
        for x in(-.9,.9):[p.rod((x+s*.22,2.5,0),(x+s*.22,.6,.1),.014,seg=3,col=BLK) for s in(-1,1)];p.box(.5,.05,.24,(x,.58,.1),col='#b8402c',bev=0,sub=0)
    with at(p,3.2,0,2.2):p.cyl(1.25,1.25,.1,(0,.28,0),seg=18,col='#e0602f',rough=.5);p.cyl(.08,.08,1.,(0,.6,0),seg=6,col=BLK);[p.tube([(math.cos(a)*.2,.95,math.sin(a)*.2),(math.cos(a)*1.0,.9,math.sin(a)*1.0),(math.cos(a)*1.15,.3,math.sin(a)*1.15)],.03,4,col=CREAM) for a in(0,1.57,3.14,4.71)]
    [p.sph(.34,(x,.25,z),seg=9,ring=6,col=c) for x,z,c in((.3,3.2,'#b8402c'),(-.7,3.6,'#f2c23a'),(1.1,3.6,'#2c7a78'))]
    bench(p,-6.6,-3.9,.5);bench(p,6.7,-3.6,-.5);bench(p,-6.4,4.1,pi-.5)
@prop
def allot(p):   # community garden: picket fence, raised beds, a shed and a greenhouse. 18 x 9 m
    p.box(18.,.05,9.,(0,.02,0),col='#b39a78',layer=CONC,bev=0,sub=0)
    for i in range(5):
        for j in range(2):box_(p,-7.2+i*2.5,-1.4+j*3.4,1.5,2.5,.42,'#8a6a4a',i*3+j,[['#e0503f','#f2c23a'],['#d6637b','#f3ead8'],['#7ea24c','#9ab85c']][(i+j)%3]);[orb(p,.3,-7.2+i*2.5+s*.35,.55,-1.4+j*3.4+q*.8,['#5f8a3f','#7ea24c'][(i+j)%2],7) for s in(-1,1) for q in(-1,1)]
    with at(p,6.9,0,-2.3):p.box(2.8,2.1,2.4,(0,1.05,0),col='#7f9a8a',layer=SIDING,bev=0,sub=0);gable(p,2.8,2.4,2.1,.9,.2,SLATE,th=.07,vent=False,endcol='#7f9a8a');p.box(.9,1.7,.05,(0,.85,1.22),col=CREAM,bev=0,sub=0)
    with at(p,6.9,0,2.2):p.box(3.,.4,2.6,(0,.2,0),col=BR2,layer=BRICK,bev=0,sub=0);p.box(2.9,1.4,2.5,(0,1.1,0),col='#bcd6d2',rough=.08,bev=0,sub=0);gable(p,2.9,2.5,1.8,.8,.05,'#bcd6d2',th=.04,vent=False,endcol='#bcd6d2');[p.box(.05,1.5,2.56,(x,1.1,0),col=WHITE,bev=0,sub=0) for x in(-1.45,-.5,.5,1.45)]
    for z in(-4.5,4.5):rail(p,-9,9,z,0,.95,WHITE,.3)
    for x in(-9,9):rail(p,-4.5,4.5,0,0,.95,WHITE,.3,pi/2) if 0 else [p.box(.05,.95,.1,(x,.47,-4.5+k*.3),col=WHITE,bev=0,sub=0) for k in range(31) if abs(-4.5+k*.3)>.8 or x<0]
    for x in(-9,9):p.box(.06,.08,9.,(x,.72,0),col=WHITE,bev=0,sub=0) if x<0 else [p.box(.06,.08,3.7,(x,.72,s*2.65),col=WHITE,bev=0,sub=0) for s in(-1,1)]
    p.lathe([(.16,0),(.2,.3),(.06,1.),(.12,1.25),(0,1.35)],8,(-8.1,0,3.6),col='#b98b5a');p.box(.9,.06,.08,(-8.1,.95,3.6),col='#b98b5a',bev=0,sub=0);p.cyl(.3,.3,.05,(-8.1,1.36,3.6),seg=10,col='#e0c27a')
@prop
def dogrun(p):   # dog run: wire fence, sand, tunnel and hoops. 16 x 11 m
    p.box(16.,.05,11.,(0,.02,0),col='#c9b48c',layer=CONC,bev=0,sub=0);p.box(7.,.05,10.6,(-4.3,.035,0),col='#86a35a',layer=TURF,bev=0,sub=0)
    for a in((-8,-5.5,8,-5.5),(8,-5.5,8,5.5),(-8,5.5,-8,-5.5),(-8,5.5,2.4,5.5),(4.4,5.5,8,5.5)):chain(p,*a,1.5)
    p.tube([(4+math.cos(a)*.0,.5,0) for a in(0,1)],.1,3,col=BLK) if 0 else None;p.tube([(-5.6,.42,-2.6),(-4.4,.42,-2.2),(-3.2,.42,-2.4),(-2.2,.42,-3.)],.46,9,col='#3e7fd0',rough=.6)
    for k,x in enumerate((3.,5.,7.)):p.box(1.5,.08,.08,(x,.5,-3.2),(0,pi/2,0),col=['#c9503a','#f2c23a','#3e7fd0'][k],bev=0,sub=0);[p.box(.09,.8,.09,(x,.4,-3.2+s*.75),col=WHITE,bev=0,sub=0) for s in(-1,1)]
    p.sheet([(-6.4,.05,1.4),(-4.9,.05,1.4),(-4.9,1.1,2.8),(-6.4,1.1,2.8)],double=True,col='#c9503a');p.sheet([(-6.4,1.1,2.8),(-4.9,1.1,2.8),(-4.9,.05,4.2),(-6.4,.05,4.2)],double=True,col='#c9503a');bench(p,2.,3.6,pi);bench(p,6.3,1.4,-pi/2);tree(p,-1.6,3.2,1.8,4.6,4);p.cyl(.5,.55,.5,(4.7,.25,4.1),seg=10,col=LIME,layer=CONC);p.cyl(.4,.4,.03,(4.7,.5,4.1),seg=10,col=WATER,rough=.07)
    for x,z,r in((.9,-.4,.0),(5.3,-.6,1.9)):
        with at(p,x,0,z,r):p.box(.24,.26,.62,(0,.42,0),col=['#8a5a34','#2b2622'][int(r>1)],bev=.05,sub=0);p.box(.2,.22,.28,(0,.62,.42),col=['#8a5a34','#2b2622'][int(r>1)],bev=.04,sub=0);p.rod((0,.5,-.3),(0,.78,-.5),.03,seg=4,col='#8a5a34');[p.box(.07,.32,.07,(s*.09,.16,q),col='#6f4828',bev=0,sub=0) for s in(-1,1) for q in(-.22,.22)]
@prop
def chess(p):   # a small square with stone chess tables under trees, 11 x 8 m
    p.extrude([(math.cos(a)*5.6,math.sin(a)*4.1) for a in np.linspace(0,2*pi,29)[:-1]],.07,(0,0,0),(-pi/2,0,0),col='#b0a898',layer=PAVE)
    for k,(x,z) in enumerate(((-2.6,-.9),(0,.9),(2.6,-.9))):
        p.cyl(.2,.3,.7,(x,.38,z),seg=8,col=LIME,layer=CONC);p.box(.95,.08,.95,(x,.77,z),col=LIME,layer=CONC,bev=0,sub=0);[p.box(.1,.012,.1,(x-.35+i*.1,.816,z-.35+j*.1),col=['#2b2622','#f0e8d4'][(i+j)%2],bev=0,sub=0) for i in range(8) for j in range(8)] if 0 else p.box(.74,.012,.74,(x,.816,z),col='#4a4440',bev=0,sub=0);[p.box(.18,.014,.18,(x-.28+i*.185,.82,z-.28+j*.185),col='#f0e8d4',bev=0,sub=0) for i in range(4) for j in range(4) if (i+j)%2];[p.cyl(.24,.24,.46,(x+s*.85,.25,z),seg=9,col=LIME,layer=CONC) for s in(-1,1)]
    [tree(p,x,z,1.7,4.8,k+2,c) for k,(x,z,c) in enumerate(((-4.6,2.4,LEAF),(4.6,2.3,'#c98a3a'),(0,-3.4,LEAF2)))];bench(p,-4.,-2.6,.6);bench(p,4.,-2.6,-.6);[clump(p,math.cos(a)*6.,math.sin(a)*4.5,.5,[PINKY[k%4],PINKY[(k+1)%4]],k) for k,a in enumerate(np.linspace(0,2*pi,13)[:-1]) if k not in(2,3,4)]
@prop
def railbed(p):   # clipped hedge and flowers for the foot of the railings, 6 m
    flat(p,[(-3,-.9),(3,-.9),(3,.75),(1.5,.95),(0,.75),(-1.5,1.),(-3,.8)],.05,SOIL,0,1.,.05);hedgeline(p,[(-2.9,-.4),(0,-.4),(2.9,-.4)],.7,1.0,LEAF,3);g=np.random.default_rng(12)
    for i in range(8):clump(p,-2.6+i*.74,.42+g.uniform(-.1,.12),.4,[PINKY[i%4],PINKY[(i+1)%4]],i+5)
@prop
def rowboats(p):   # a little jetty with three boats
    p.box(1.5,.12,5.,(0,.42,0),col='#9a7a55',layer=TIMBER,bev=0,sub=0);[p.cyl(.09,.09,1.3,(s*.7,.3,z),seg=6,col='#6f5640') for s in(-1,1) for z in(-2.2,0,2.2)]
    for k,(x,z,r,c) in enumerate(((1.6,1.2,.1,'#b8402c'),(-1.6,.6,-.08,'#22466e'),(1.7,-1.6,.05,'#2f6a4a'))):
        with at(p,x,.08,z,r):p.extrude([(-.5,-1.2),(.5,-1.2),(.6,0),(.4,1.0),(0,1.5),(-.4,1.0),(-.6,0)],.34,(0,.1,0),(pi/2,0,0),col=c,rough=.5);p.extrude([(-.4,-1.1),(.4,-1.1),(.48,0),(.3,.9),(0,1.3),(-.3,.9),(-.48,0)],.05,(0,.29,0),(pi/2,0,0),col='#c9a878');[p.box(.95,.05,.24,(0,.34,q),col=WOOD,bev=0,sub=0) for q in(-.6,.3)]
def arch_(x):return 3.15+1.05*math.sqrt(max(0,1-(x/7.7)**2)) if abs(x)<7.6 else 0. # the underside of the bridge
def blossom_(p,x,y,z,i):
    g=np.random.default_rng(i+70);orb(p,.5,x,y+.3,z,LEAF,7,(1.2,.8,1))
    for k in range(12):a=g.uniform(0,2*pi);e=g.uniform(.3,1.5);c=np.array((math.cos(a)*math.cos(e)*1.2,math.sin(e)*.8,math.sin(a)*math.cos(e)))*.52+np.array((x,y+.3,z));r=.12;p.sheet([(c[0]-r,c[1]+.02,c[2]+r),(c[0]+r,c[1]+.02,c[2]+r),(c[0]+r,c[1]+.02,c[2]-r),(c[0]-r,c[1]+.02,c[2]-r)],col=PINKY[i//2%4])
@prop
def overpass(p):   # the planted bridge over the avenue: gravel between flower beds, stone walls, a low arch for the buses. Along x, 64 m; 9 m wide
    def H(x):
        t=min(1,max(0,(32-abs(x))/23.));return 4.95*t*t*(3-2*t)
    X=[-32+64*i/40 for i in range(41)];g=np.random.default_rng(6)
    for x0,x1 in zip(X,X[1:]):
        a,b=H(x0),H(x1)
        for z0,z1,c,l,q in((-1.65,1.65,'#c9b894',0,0),(-3.9,-1.65,SOIL,0,.05),(1.65,3.9,SOIL,0,.05)):p.sheet([(x0,a+q,z1),(x1,b+q,z1),(x1,b+q,z0),(x0,a+q,z0)],col=c,rough=1.,layer=l)
        for s in(-1,1): # kerb of dressed stone, and the walls
            for z0,z1,h in((1.55,1.80,.16),(3.9,4.5,.62)):
                u0,u1=(z0,z1) if s>0 else(-z1,-z0);p.sheet([(x0,a+h,u1),(x1,b+h,u1),(x1,b+h,u0),(x0,a+h,u0)],col=LIME,rough=.9)
                for zz,f in((u0,-1),(u1,1)):
                    lo=0. if h<.3 else (a-.1,b-.1) if (f*s<0) else None;ya,yb=(a,b) if h<.3 else lo if lo else(arch_(x0),arch_(x1))
                    q=[(x0,ya,zz),(x1,yb,zz),(x1,b+h,zz),(x0,a+h,zz)];p.sheet(q if f>0 else q[::-1],col=LIME if h<.3 or lo else STONE,layer=0 if h<.3 or lo else FLAG,rough=.95)
        if abs((x0+x1)/2)<7.6:p.sheet([(x0,arch_(x0),-4.5),(x1,arch_(x1),-4.5),(x1,arch_(x1),4.5),(x0,arch_(x0),4.5)],col=STONE,rough=1.)
    for s in(-1,1): # the faces under the arch, a lighter ring of stones and two lamps
        p.sheet([(s*7.6,0,4.5),(s*7.6,0,-4.5),(s*7.6,arch_(7.59),-4.5),(s*7.6,arch_(7.59),4.5)][::s],col=STONE,layer=FLAG,rough=1.)
        for i in range(13):
            t=-7.4+14.8*i/12;p.box(1.05,.5,.16,(t,arch_(t)+.22,s*4.53),col=LIME,bev=.02,sub=0)
        for x in(-9.2,9.2):p.box(.9,1.3,.9,(x,H(x)+.65,s*4.2),col=LIME,bev=.04,sub=0);p.sph(.3,(x,H(x)+1.6,s*4.2),seg=8,ring=5,col=LIME)
        for x in(-31.6,31.6):p.box(.8,1.1,.8,(x,.55,s*4.2),col=LIME,bev=.04,sub=0)
        for i in range(26):
            x=-29+i*2.32;y=H(x)
            if i%5==2:orb(p,.62,x,y+.42,s*2.9,LEAF if i%2 else '#4b672e',8,(1,.9,1))
            elif i%2:clump(p,x,s*2.75,.5,[PINKY[i%4],PINKY[(i+1)%4]],i+7) if 0 else blossom_(p,x,y,s*2.75,i)
            else:orb(p,.46,x,y+.3,s*3.0,'#6b8f4a',7,(1.3,.8,1))
@prop
def fesc(p):   # a light clump of tall grass, for filling whole banks of it
    g=np.random.default_rng(9)
    for k in range(24):
        a=g.uniform(0,2*pi);q=math.sqrt(g.uniform(0,1))*1.05;x,z=math.cos(a)*q,math.sin(a)*q;h=g.uniform(.5,1.)*(1.1-.35*q);w=g.uniform(.035,.055);b=g.uniform(0,pi);c,s=math.cos(b)*w,math.sin(b)*w;u,v=math.cos(a)*.16+.12,math.sin(a)*.16+.05;f=g.uniform(.82,1.12);p.sheet([(x-c,-.03,z-s),(x+c,-.03,z+s),(x+u+c*.3,h,z+v+s*.3),(x+u-c*.3,h,z+v-s*.3)],double=True,col=tint('#c0aa68' if k%3 else '#9a9a52',f))
@prop
def wagon(p):   # an old goods wagon, left where it stopped
    for z in(-3.2,3.2):
        for s in(-1,1):p.cyl(.42,.42,.16,(s*.75,.42,z),(0,0,pi/2),seg=10,col='#3a322c')
    p.box(2.3,.28,9.,(0,.86,0),col='#3a322c',bev=0,sub=0);p.box(2.5,2.3,8.8,(0,2.1,0),col='#7d4632',layer=TIMBER,bev=.02,sub=2.);p.extrude([(-1.32,0),(1.32,0),(.8,.34),(0,.44),(-.8,.34)],9.,(0,3.25,-4.5),col='#5b5650',rough=.9)
    for s in(-1,1):p.box(.06,2.,2.2,(s*1.28,2.05,0),col='#6a3a2a',layer=TIMBER,bev=0,sub=0);[p.box(.08,2.3,.12,(s*1.27,2.1,z),col='#4a3a30',bev=0,sub=0) for z in(-4.3,-2.2,2.2,4.3)]
