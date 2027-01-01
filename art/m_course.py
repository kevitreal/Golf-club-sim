# On the course, event dressing, and the building site.
from arch import *
from m_range import wheel
ALL={}
def prop(f):p=Prop(f.__name__);f(p);ALL[f.__name__]=p;return f
@prop
def teemark(p):
    for x in(-1.6,1.6):p.sph(.14,(x,.13,0),seg=12,ring=8,col='#ffffff',rough=.35)
@prop
def holesign(p): # tee sign: post, green board
    p.box(.1,1.35,.1,(0,.66,0),col=WHITE,bev=.01,sub=0);p.sph(.07,(0,1.38,0),seg=8,ring=5,col=BRASS,metal=.8,rough=.3);p.box(.72,.52,.06,(0,.98,.07),col=GREEN,rough=.45,bev=.015,sub=0);p.box(.78,.58,.03,(0,.98,.055),col=BRASS,metal=.7,rough=.35,bev=.015,sub=0)
@prop
def ballwash(p):p.cyl(.04,.05,.9,(0,.45,0),seg=8,col=GREEN);p.box(.18,.3,.18,(0,1.0,0),col=GREEN,rough=.35,bev=.03);p.rod((0,1.15,0),(0,1.4,0),.015,col='#c9ccce');p.sph(.04,(0,1.42,0),seg=7,ring=5,col=BRASS,metal=.8,rough=.3);p.lathe([(.18,0),(.2,.42),(.21,.44)],10,(.42,.35,0),col=GREEN,rough=.5);p.cyl(.03,.03,.36,(.42,.18,0),seg=6,col=IRON)
@prop
def rake(p):p.rod((0,.05,0),(1.5,.05,.2),.018,seg=5,col=WOOD);p.box(.05,.06,.5,(1.5,.05,.2),(0,.13,0),col=GREEN)
@prop
def starter(p): # starter's pavilion by the first tee
    p.box(3.6,.12,3.6,(0,.02,0),col=STONE,layer=FLAG,bev=.02);p.box(2.2,2.3,2.2,(0,1.2,0),col=CREAM,layer=SIDING,bev=0,sub=1.2);[p.box(.14,2.3,.14,(sx*1.1,1.2,sz*1.1),col=WHITE,bev=0) for sx in(-1,1) for sz in(-1,1)];hip(p,2.2,2.2,2.35,1.3,.45,GROOF);window(p,0,1.05,1.11,1.3,.95,0,3,2);p.box(1.6,.06,.34,(0,.98,1.28),col=WOOD,layer=TIMBER,turn=True,bev=.01);door(p,1.11,.1,0,.8,2.,pi/2,GREEN,fan=False);cupola(p,0,3.5,0,.5,GREEN,True)
@prop
def halfway(p): # halfway house
    p.box(6.4,.14,6.2,(0,.0,.6),col=STONE,layer=FLAG,bev=.02,sub=2.);p.box(4.6,2.6,3.,(0,1.35,-.9),col=BRK,layer=BRICK,bev=0,sub=1.3);
    with at(p,0,0,-.9):gable(p,4.6,3.,2.65,1.4,.4,GROOF,endcol=BRK,endlayer=BRICK)
    window(p,-.7,1.1,.61,2.2,1.1,0,3,1,lit=.8);p.box(2.5,.07,.4,(-.7,1.05,.82),col=WOOD,layer=TIMBER,turn=True,bev=.01);awning(p,-.7,2.45,.62,2.8,1.1,.4,OX,CREAM);door(p,1.5,.1,.62,.9,2.05,0,GREEN,fan=False);umbrella(p,-1.6,2.6,1.2,2.4,.07);table(p,-1.6,2.6,.45,.07);[chair(p,-1.6+math.sin(a)*.8,2.6+math.cos(a)*.8,a+pi,.07) for a in(0.4,2.5,4.6)];chimney(p,1.6,3.0,-1.4,1.9,.7,.6)
@prop
def bridge(p): # white arched footbridge, 9 m along z
    n=12
    for i in range(n):
        t=(i+.5)/n;z=-4.5+9*t;y=.35+1.0*math.sin(pi*t);s=math.cos(pi*t)*1.0*pi/9;p.box(2.0,.12,.80,(0,y,z),(-math.atan(s),0,0),col='#b39a7a',layer=DECK,bev=0,sub=0)
    for x in(-1.,1.):
        P=[(x,.35+1.0*math.sin(pi*t)+.95,-4.5+9*t) for t in np.linspace(0,1,13)];p.tube(P,.06,6,col=WHITE);p.tube([(a,b-1.0,c) for a,b,c in P],.10,6,col=WHITE)
        for i in range(13):t=i/12;y=.35+math.sin(pi*t);p.box(.08,1.,.08,(x,y+.45,-4.5+9*t),col=WHITE,bev=0,sub=0)
        for i in range(12):a,b=P[i],P[i+1];p.rod((a[0],a[1]-.85,a[2]),(b[0],b[1]-.05,b[2]),.02,seg=4,col=WHITE);p.rod((a[0],a[1]-.05,a[2]),(b[0],b[1]-.85,b[2]),.02,seg=4,col=WHITE)
@prop
def boardwalk(p): # three metres of the same bridge, level, on piles. Along z
    p.box(2.0,.12,3.,(0,.35,0),col='#b39a7a',layer=DECK,bev=0,sub=0)
    for x in(-1.,1.):
        p.box(.12,.12,3.,(x,1.30,0),col=WHITE,bev=0,sub=0);p.box(.18,.2,3.,(x,.32,0),col=WHITE,bev=0,sub=0)
        for z in(-1.5,-.5,.5):p.box(.08,1.,.08,(x,.8,z),col=WHITE,bev=0,sub=0);p.rod((x,.42,z),(x,1.24,z+1.),.02,seg=4,col=WHITE);p.rod((x,1.24,z),(x,.42,z+1.),.02,seg=4,col=WHITE)
        p.cyl(.13,.13,3.,(x,-1.2,0),seg=7,col='#e6e0d0')
@prop
def stonenook(p): # beside a green: a curved drystone wall with roses behind it and a seat in front. Looks towards +z
    from garden import boulder,clump,hedgeline,seat
    R=3.1;g=np.random.default_rng(5);A=np.linspace(-1.15,1.15,19);ST=['#c9bda3','#b3a78e','#d6cbb3','#a89c86']
    for j in range(3):
        for i,a in enumerate(A[:-1]):
            b=a+(A[1]-A[0])*(.5+.5*(j%2));r=R+g.uniform(-.03,.03);p.box(.40,.21,.42,(math.sin(b)*r,.10+j*.21,-math.cos(b)*r+2.),(0,-b,g.uniform(-.03,.03)),col=ST[int(g.integers(4))],layer=CONC,bev=.03,sub=0)
    for a in(-1.2,1.2):p.box(.62,1.0,.62,(math.sin(a)*R,.5,-math.cos(a)*R+2.),(0,-a,0),col='#c9bda3',layer=CONC,bev=.03,sub=0);p.box(.76,.12,.76,(math.sin(a)*R,1.05,-math.cos(a)*R+2.),(0,-a,0),col='#e6dcc4',layer=CONC,bev=.02,sub=0);ball(p,.34,math.sin(a)*R,1.38,-math.cos(a)*R+2.,LEAF,9)
    L=[(math.sin(a)*(R+.95),-math.cos(a)*(R+.95)+2.) for a in np.linspace(-1.05,1.05,7)];hedgeline(p,L,.6,.95,LEAF,2);C=['#d6637b','#f3ead8','#e58a9c','#f6f1e4','#e0b23f']
    for i,a in enumerate(np.linspace(-1.05,1.05,10)):clump(p,math.sin(a)*(R+.45),-math.cos(a)*(R+.45)+2.,.34,[C[i%5],C[(i+2)%5]],i+3,.34)
    for i,a in enumerate((-.95,-.72,.72,.95)):clump(p,math.sin(a)*(R-.5),-math.cos(a)*(R-.5)+2.,.34,[C[(i+1)%5],C[(i+3)%5]],i+20)
    p.extrude([(math.cos(a)*1.55,math.sin(a)*1.05) for a in np.linspace(0,2*pi,21)[:-1]],.06,(0,.0,-.1),(-pi/2,0,0),col='#b8ac94',layer=FLAG,rough=.95);seat(p,0,-.35,0)
@prop
def jet(p): # pond fountain
    p.cyl(.5,.6,.2,(0,.05,0),seg=14,col=IRON);r=np.random.default_rng(1)
    for i in range(14):a=i*2*pi/14;P=[(math.cos(a)*q*1.5,.2+3.4*(1-(2*q-.75)**2/.5625)*.8+.1,math.sin(a)*q*1.5) for q in np.linspace(.03,.76,8)];p.tube(P,[.05,.05,.045,.05,.06,.07,.08,.09],4,col='#e8f4f6',rough=.3,emit=.12)
    p.tube([(0,.2,0),(0,2.2,0),(0,4.4,0)],[.09,.08,.03],6,col='#f2f9fa',rough=.3,emit=.12)
@prop
def rock(p):
    r=np.random.default_rng(3);i=len(p.V);p.sph(.8,(0,.25,0),seg=11,ring=8,sc=(1.2,.7,1.),col='#9a9384',layer=CONC,rough=.95)
    for v in range(i,len(p.V)):q=p.V[v];p.V[v]=q*(1+.16*np.sin(q[:,[1]]*5+q[:,[0]]*3)+.12*np.sin(q[:,[2]]*6+1))
@prop
def board(p): # leaderboard
    [p.box(.16,3.6,.16,(sx*2.1,1.8,-.05),col=WHITE,bev=.012,sub=0) for sx in(-1,1)];p.box(4.4,2.6,.12,(0,2.3,0),col=GREEN,rough=.5,bev=.02);p.box(4.1,1.9,.04,(0,2.1,.07),col='#fbf7ea',bev=0);[p.box(4.0,.02,.02,(0,1.3+i*.27,.10),col=GREEN,bev=0,sub=0) for i in range(7)];[p.box(.02,1.8,.02,(x,2.1,.10),col=GREEN,bev=0,sub=0) for x in(-.4,.2,.8,1.4)];r=np.random.default_rng(2);[p.box(r.uniform(.7,1.3),.10,.012,(-1.15,1.43+i*.27,.10),col='#33413a',bev=0,sub=0) for i in range(6)];[p.box(.16,.12,.012,(-.1+j*.6,1.43+i*.27,.10),col=OX if r.random()<.4 else '#33413a',bev=0,sub=0) for i in range(6) for j in range(4)];hip(p,4.6,.5,3.62,.35,.15,GREEN,rough=.45)
@prop
def stand(p): # small grandstand
    for i in range(5):p.box(8.,.10,.75,(0,.45+i*.42,-i*.75),col='#d8ccb2',layer=DECK,bev=.01,sub=2.);p.box(8.,.3+i*.42,.06,(0,.2+i*.21,.36-i*.75),col=GREEN,bev=0,sub=2.)
    xrail(p,-4.,4.,-3.45,2.1,1.);[p.box(.1,3.2,.1,(x,1.6,-3.45),col=WHITE,bev=0) for x in(-4,0,4)]
# ---------- building site
@prop
def digger(p):
    Y='#d9a02c'
    for sx in(-1,1):p.box(.55,.62,2.9,(sx*.85,.34,0),col=RUB,bev=.14,sub=0);[p.cyl(.2,.2,.58,(sx*.85,.32,-1.1+i*.55),(0,0,pi/2),seg=10,col='#55524a') for i in range(5)]
    p.box(1.5,.3,1.6,(0,.72,0),col='#55524a',bev=.04);p.box(2.1,.75,2.2,(0,1.25,-.45),col=Y,rough=.5,bev=.10,sub=0);p.box(.95,1.25,1.2,(-.52,1.95,.55),col=Y,rough=.5,bev=.06,sub=0);p.box(.99,.72,1.0,(-.52,2.15,.58),col=GLASS,rough=.1,bev=.03,sub=0);p.tube([(.35,1.4,.6),(.35,2.9,1.5),(.35,3.3,2.7)],.17,6,col=Y,rough=.5);p.tube([(.35,3.3,2.7),(.35,1.6,3.6)],.13,6,col=Y,rough=.5);p.rod((.35,1.9,.8),(.35,2.9,1.9),.06,seg=6,col='#c9ccce',metal=.7,rough=.3);p.box(.8,.6,.55,(.35,1.1,3.5),(.3,0,0),col='#55524a',bev=.06,sub=0);[p.box(.1,.2,.08,(.35+q,.75,3.62),(.3,0,0),col='#8a867a',bev=0,sub=0) for q in(-.3,-.1,.1,.3)]
@prop
def dirt(p):
    i=len(p.V);p.lathe([(2.2,0),(1.7,.35),(1.1,.85),(.45,1.2),(0,1.28)],16,col='#8a6a48',layer=CONC,rough=1.)
    for v in range(i,len(p.V)):q=p.V[v];p.V[v]=q*(1+.10*np.sin(q[:,[0]]*4+1)+.10*np.sin(q[:,[2]]*5))
@prop
def fence(p): # site hoarding, 2.5 m
    p.box(2.5,1.7,.06,(0,.95,0),col=GREEN,rough=.7,bev=0,sub=0);p.box(2.5,.14,.08,(0,1.72,0),col=CREAM,bev=0,sub=0);[p.box(.09,1.95,.09,(sx*1.22,.95,-.05),col=WOOD,layer=TIMBER,bev=0,sub=0) for sx in(-1,1)]
@prop
def cone(p):p.lathe([(.16,.04),(.03,.52),(0,.53)],10,col='#d9622c');p.box(.4,.04,.4,(0,.02,0),col='#d9622c',bev=.01);p.lathe([(.115,.2),(.085,.32)],10,col='#f5f1e4')
@prop
def crate(p):[p.box(1.3,.5,.9,(x,y,z),(0,a,0),col=WOOD,layer=TIMBER,turn=True,bev=.02) for x,y,z,a in((0,.25,0,0),(.1,.76,.05,.1),(1.5,.25,.1,-.1))]
@prop
def goose(p): # a visitor nobody booked
    p.sph(.2,(0,.36,0),seg=10,ring=7,sc=(.85,.8,1.5),col='#8a7a66',rough=.9);p.sph(.12,(0,.36,-.28),seg=8,ring=5,sc=(.8,.6,1.4),col='#3a332b',rough=.9);p.tube([(0,.42,.22),(0,.62,.32),(0,.78,.30)],[.06,.045,.05],7,col='#1f1c19',rough=.8);p.sph(.065,(0,.80,.34),seg=8,ring=6,sc=(.9,.95,1.3),col='#1f1c19',rough=.8);p.box(.04,.05,.03,(0,.77,.32),col='#f2efe6',bev=0);p.lathe([(.022,0),(0,.09)],6,(0,.80,.42),(pi/2,0,0),col='#2a2622');[p.rod((sx*.07,0,.02),(sx*.06,.22,.0),.014,seg=4,col='#2a2622') for sx in(-1,1)]
