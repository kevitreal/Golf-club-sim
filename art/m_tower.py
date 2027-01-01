# Three floors of golf: the stair and lift towers between the bays, bars upstairs, private suites, the parking garage and the way underground.
# The towers stand in a 4 m gap beside the bays, x from 0 to 4. Upper floors are modelled at y=4, like the decks of the bays.
from arch import *
from m_range import mat3
ALL={}
def prop(f):p=Prop(f.__name__);f(p);ALL[f.__name__]=p;return f
RUN=(-8.6,-3.25) # where a flight starts and where it reaches the next floor
def slope(p,x,w,h,y,col,z0=RUN[0],z1=RUN[1],rise=4.,**k):
    L=math.hypot(z1-z0,rise);p.box(w,h,L,(x,y+rise/2,(z0+z1)/2),(-math.atan2(rise,z1-z0),0,0),col=col,**k)
def fascia(p,w,x=0): # the painted edge of an upper floor
    p.box(w,.42,.10,(x,3.84,.02),col=WHITE,bev=.012,sub=1.5);p.box(w,.05,.14,(x,4.05,.03),col=BRASS,metal=.7,rough=.35,sub=2.);p.box(w,.02,.03,(x,3.62,.0),col=WARM,emit=1.,bev=0,sub=2.)
def floorp(p,x0,x1,z0,z1,lay=DECK,col='#b08a62'):
    p.box(x1-x0,.16,z1-z0,((x0+x1)/2,3.92,(z0+z1)/2),col=CREAM,top=lay,tcol=col,bev=0,sub=1.5)
def stool(p,x,z,y=0,c=OX):p.cyl(.17,.15,.08,(x,y+.76,z),seg=12,col=c,rough=.5);p.cyl(.03,.03,.72,(x,y+.38,z),seg=6,col=BRASS,metal=.8,rough=.3);p.cyl(.16,.18,.03,(x,y+.02,z),seg=12,col=BRASS,metal=.8,rough=.3);p.tube([(x+math.cos(a)*.15,y+.28,z+math.sin(a)*.15) for a in np.linspace(0,2*pi,11)[:-1]],.012,4,closed=True,col=BRASS,metal=.8,rough=.3)
def bottles(p,x0,x1,y,z,n,seed=1):
    g=np.random.default_rng(seed)
    for i in range(n):x=x0+(x1-x0)*(i+.5)/n;h=g.uniform(.2,.3);c=['#a8692a','#2f5a3a','#d8b06a','#7a2a28','#dfe6dc','#c98a3a'][int(g.integers(6))];p.cyl(.035,.04,h,(x,y+h/2,z),seg=6,col=c,rough=.2,emit=.25,cap=False);p.cyl(.014,.02,.1,(x,y+h+.04,z),seg=5,col=c,rough=.2,cap=False)
def pendant(p,x,y,z,r=.2):p.rod((x,y,z),(x,y+.7,z),.012,seg=4,col=IRON);p.lathe([(r,0),(r*.9,.10),(r*.3,.22),(.02,.26)],12,(x,y-.04,z),col=GREEN,rough=.35);p.sph(r*.45,(x,y-.01,z),seg=8,ring=5,col=WARM,emit=1.)
@prop
def corebase(p): # ground floor of a tower
    p.box(4.,.14,9.,(2,.0,-4.5),col='#b9b2a2',layer=CONC,bev=0,sub=1.5);p.box(1.3,.012,8.6,(2.95,.078,-4.5),col='#7a2b26',bev=0,sub=2.);[p.box(.05,.014,8.6,(2.95+s*.6,.079,-4.5),col=BRASS,bev=0,sub=0) for s in(-1,1)]
    p.box(3.7,.34,.5,(2,.2,-.2),col=WHITE,bev=.02);hedge(p,3.5,.34,.4,2,.36,-.2,seed=4);flowers(p,3.3,.3,2,.66,-.2,['#f3ead8','#d6637b','#f2c23a'],22,5,.1)
    for x in(.1,3.9):p.box(.15,3.9,.15,(x,2.,-8.9),col=WHITE,bev=.012,sub=2.)
@prop
def coredeck(p): # an upper floor of a tower, open above the flight that comes up in x .1 to 1.8
    floorp(p,0,1.9,-3.2,.02);floorp(p,1.9,4,-3.2,-2.5);floorp(p,3.9,4,-2.5,.02);floorp(p,1.9,3.9,-.33,.02);floorp(p,1.85,4,-6.2,-3.2);floorp(p,0,4,-9,-6.2);fascia(p,4.,2)
    xrail(p,.06,3.94,.02,4.0,1.);xrail(p,.06,3.94,-8.95,4.0,1.)
    with at(p,1.85,0,-3.25,pi/2):xrail(p,0,2.9,0,4.,1.)
    xrail(p,.08,1.85,-6.18,4.,1.)
    for x in(.1,3.9):p.box(.15,3.9,.15,(x,6.,-8.9),col=WHITE,bev=.012,sub=2.)
@prop
def coreplug(p): # where the lift would go: a bench and a plant
    floorp(p,1.9,3.9,-2.5,-.33);p.box(1.5,.08,.45,(2.9,4.46,-.75),col=WOOD,layer=TIMBER,turn=True,bev=.01);[p.box(.08,.42,.4,(2.9+s*.6,4.21,-.75),col=IRON,bev=0,sub=0) for s in(-1,1)];p.box(1.5,.4,.06,(2.9,4.78,-.55),col=WOOD,layer=TIMBER,turn=True,bev=.01)
@prop
def stairup(p): # one white flight of stairs
    z0,z1=RUN;n=20
    for i in range(n):p.box(1.45,.06,.33,(.97,.2+i*3.8/(n-1),z0+.1+(z1-z0-.1)*i/(n-1)),col=WOOD,layer=TIMBER,turn=True,bev=.01,sub=0)
    for x in(.2,1.74):
        slope(p,x,.08,.30,.02,WHITE,bev=0);slope(p,x,.09,.07,1.0,WHITE,bev=0)
        for i in range(9):t=(i+.5)/9;p.box(.04,.9,.04,(x,.5+4*t,z0+(z1-z0)*t),col=WHITE,bev=0,sub=0)
@prop
def escal(p): # a pair of escalators: one up, one down. The glass sides are escalglass
    z0,z1=RUN
    for c in(.52,1.40):
        slope(p,c,.80,.42,-.16,'#e9e4d6',bev=0,rough=.5);n=26
        for i in range(n):t=(i+.5)/n;p.box(.6,.16,.19,(c,.06+4*t,z0+(z1-z0)*t),col='#4a5052' if i%2 else '#5d6466',metal=.6,rough=.4,bev=0,sub=0);p.box(.6,.012,.02,(c,.142+4*t,z0+(z1-z0)*t+.085*-1),col='#e0b64a',bev=0,sub=0)
        for s in(-1,1):x=c+s*.37;p.tube([(x,.55,z0-.5),(x,.84,z0-.62),(x,1.0,z0-.4),(x,1.02,z0),(x,1.02+4,z1),(x,5.0,z1+.42),(x,4.85,z1+.62),(x,4.55,z1+.5)],.035,6,col='#16191a',rough=.5);slope(p,x,.05,.10,.12,BRASS,bev=0,metal=.8,rough=.3)
        p.box(.78,.05,.95,(c,.10,z0-.45),col='#9aa09f',metal=.7,rough=.4,bev=0,sub=0);p.box(.78,.05,.7,(c,4.03,z1+.3),col='#9aa09f',metal=.7,rough=.4,bev=0,sub=0)
@prop
def escalglass(p):
    z0,z1=RUN
    for c in(.52,1.40):
        for s in(-1,1):x=c+s*.37;p.sheet([(x,.14,z0-.45),(x,.14,z0),(x,4.14,z1),(x,4.14,z1+.45),(x,4.98,z1+.45),(x,4.98,z1),(x,.98,z0),(x,.98,z0-.45)],double=True,col='#dfeee8',rough=.1)
SX,SZ=(1.95,3.85),(-.36,-2.46)
@prop
def shaft(p): # one storey of the lift shaft
    for x in SX:
        for z in SZ:p.box(.11,4.,.11,(x,2.,z),col=GREEN,rough=.4,bev=.01,sub=2.)
    for y in(.16,2.55,3.9):
        for z in SZ:p.box(1.9,.10,.09,(2.9,y,z),col=GREEN,rough=.4,bev=0,sub=0) if not(z==SZ[1] and y<1) else None
        for x in SX:p.box(.09,.10,2.1,(x,y,-1.41),col=GREEN,rough=.4,bev=0,sub=0)
    for s in(-1,1):p.box(.66,2.2,.04,(2.9+s*.34,1.2,-2.47),col=BRASS,metal=.75,rough=.28,bev=.01,sub=0);p.box(.44,1.7,.05,(2.9+s*.34,1.25,-2.47),col='#33423c',rough=.2,bev=0,sub=0)
    for x in(2.3,3.5):p.rod((x,0,-1.0),(x,4.,-1.0),.02,seg=4,col=IRON)
@prop
def shaftglass(p):
    for y0,y1 in((.2,2.5),(2.6,3.86)):
        p.sheet([(2.0,y0,-.34),(3.8,y0,-.34),(3.8,y1,-.34),(2.0,y1,-.34)],col='#d4e8e0',rough=.08)
        for x,s in((1.93,-1),(3.87,1)):P=[(x,y0,-.42),(x,y0,-2.4),(x,y1,-2.4),(x,y1,-.42)];p.sheet(P if s>0 else P[::-1],col='#d4e8e0',rough=.08)
@prop
def shaftcap(p): # the lantern on top of the shaft
    p.box(2.3,.22,2.5,(2.9,.1,-1.41),col=WHITE,bev=.03);p.box(1.9,1.0,2.1,(2.9,.7,-1.41),col=WHITE,layer=SIDING,bev=.02)
    for i in range(4):
        with at(p,2.9,0,-1.41,i*pi/2):p.box(1.0,.62,.04,(0,.72,(1.05 if i%2==0 else .95)),col=GLASS,emit=.9,rough=.2,bev=0,sub=0);[p.box(.04,.62,.06,(x,.72,(1.06 if i%2==0 else .96)),col=WHITE,bev=0,sub=0) for x in(-.5,0,.5)]
    p.box(2.4,.14,2.6,(2.9,1.26,-1.41),col=WHITE,bev=.03);p.lathe([(1.72,0),(1.6,.10),(1.1,.55),(.5,.95),(.12,1.15),(.05,1.5),(0,1.55)],8,(2.9,1.33,-1.41),(0,pi/8,0),col=GREEN,rough=.45,metal=.35);p.sph(.10,(2.9,2.95,-1.41),seg=8,ring=5,col=BRASS,metal=.9,rough=.3);p.rod((2.9,2.95,-1.41),(2.9,3.5,-1.41),.02,seg=5,col=BRASS,metal=.9,rough=.3)
@prop
def cabin(p): # the lift car, centred
    p.box(1.5,.10,1.7,(0,.05,0),col=DARK,layer=TIMBER,bev=.01);p.box(1.56,.14,1.76,(0,2.45,0),col=WHITE,bev=.02);p.box(1.2,.02,1.4,(0,2.37,0),col=WARM,emit=1.,bev=0)
    for x in(-.72,.72):
        for z in(-.82,.82):p.box(.06,2.4,.06,(x,1.2,z),col=BRASS,metal=.85,rough=.28,bev=0,sub=0)
    for y in(.45,.95):p.rod((-.72,y,.80),(.72,y,.80),.022,seg=5,col=BRASS,metal=.85,rough=.28);[p.rod((s*.72,y,-.8),(s*.72,y,.8),.022,seg=5,col=BRASS,metal=.85,rough=.28) for s in(-1,1)]
@prop
def skybar(p): # a bar upstairs, in the tower on the far side: counter, glowing shelves, stools, two high tables at the rail
    floorp(p,0,4,-9,.02);fascia(p,4.,2);xrail(p,.06,3.94,.02,4.0,1.);xrail(p,.06,3.94,-8.95,4.0,1.);y=4.
    p.box(3.7,2.55,.22,(2,y+1.27,-5.9),col='#5a3622',layer=TIMBER,bev=.015);p.box(3.84,.16,.34,(2,y+2.6,-5.88),col='#6b432b',layer=TIMBER,turn=True,bev=.03)
    p.box(1.3,1.1,.03,(2,y+1.75,-5.77),col='#9db4ae',metal=.9,rough=.08,bev=0,sub=0);p.box(1.44,.06,.06,(2,y+2.33,-5.76),col=BRASS,metal=.8,rough=.3,bev=0,sub=0)
    for s in(-1,1):
        for k in range(3):p.box(1.0,.035,.24,(2+s*1.28,y+1.2+k*.42,-5.68),col='#7a5338',bev=0,sub=0);p.box(1.0,.30,.01,(2+s*1.28,y+1.4+k*.42,-5.785),col='#ffcf8a',emit=.75,bev=0,sub=0);bottles(p,2+s*1.28-.45,2+s*1.28+.45,y+1.22+k*.42,-5.66,8,k*2+s+3)
    p.box(3.5,.95,.5,(2,y+.48,-5.55),col='#4a2c1c',layer=TIMBER,bev=.01);p.box(3.5,.05,.56,(2,y+.98,-5.53),col='#e4ddcd',rough=.3,bev=.01)
    p.box(3.3,1.02,.5,(2,y+.52,-3.95),col=GREEN,rough=.42,bev=.02);[p.box(.72,.62,.03,(.72+i*.853,y+.55,-3.69),col=tint(GREEN,1.35),rough=.42,bev=.012,sub=0) for i in range(4)];p.box(3.5,.07,.72,(2,y+1.08,-3.92),col='#7a4a2e',layer=TIMBER,turn=True,rough=.5,bev=.02);p.rod((.4,y+.24,-3.52),(3.6,y+.24,-3.52),.028,seg=6,col=BRASS,metal=.85,rough=.28)
    for i in range(3):p.cyl(.035,.045,.34,(1.4+i*.14,y+1.30,-4.0),seg=8,col=BRASS,metal=.85,rough=.28)
    for i in range(5):p.cyl(.045,.035,.16,(2.3+i*.24,y+1.2,-3.85+.06*(i%2)),seg=7,col=['#e0a53a','#f4ecd6','#c9523a','#e0a53a','#8fbf7a'][i],rough=.2,emit=.2)
    for i in range(4):stool(p,.75+i*.84,-3.1,y)
    for x in(.9,2,3.1):pendant(p,x,y+2.2,-3.9)
    for x in(1.05,2.95):p.cyl(.38,.38,.05,(x,y+1.05,-1.15),seg=16,col='#7a4a2e',layer=TIMBER);p.cyl(.04,.04,1.0,(x,y+.52,-1.15),seg=8,col=BRASS,metal=.8,rough=.3);p.cyl(.06,.26,.05,(x,y+.03,-1.15),seg=12,col=BRASS,metal=.8,rough=.3);stool(p,x-.55,-1.35,y,GREEN);stool(p,x+.55,-1.35,y,GREEN);p.cyl(.05,.05,.09,(x,y+1.12,-1.15),seg=8,col=WARM,emit=.9)
    for x in(.1,3.9):p.box(.15,3.9,.15,(x,6.,-8.9),col=WHITE,bev=.012,sub=2.)
    hedge(p,3.5,.26,.26,2,y+.02,-.28,seed=9);p.box(3.6,.2,.34,(2,y+.10,-.28),col=WHITE,bev=.01)
@prop
def suite(p): # a private suite across two bays: curtains, a deep sofa, a chandelier and its own bar
    for s in(-1,1):
        p.rod((s*2.9,2.78,-2.6),(s*2.9,2.78,-6.1),.03,seg=6,col=BRASS,metal=.85,rough=.28)
        n=15
        for i in range(n):z=-2.7-3.3*(i+.5)/n;p.cyl(.10,.13,2.6,(s*2.9,1.42,z),seg=6,col='#23513c' if i%2 else '#1d4633',rough=.9,cap=False)
        p.box(.3,.10,.34,(s*2.87,1.25,-4.35),col=BRASS,metal=.85,rough=.28,bev=.02,sub=0)
    p.box(5.3,.02,3.1,(0,.082,-4.4),col='#6e2622',bev=0,sub=2.);p.box(5.05,.022,2.85,(0,.084,-4.4),col='#d8c390',bev=0,sub=2.);p.box(4.9,.024,2.7,(0,.086,-4.4),col='#7d2d28',bev=0,sub=2.)
    L='#efe4cc';L2='#e2d3b4'
    p.box(3.3,.26,.9,(0,.30,-5.35),col=L,rough=.6,bev=.06);p.box(3.3,.55,.22,(0,.68,-5.74),col=L2,rough=.6,bev=.08)
    for s in(-1,1):p.box(.9,.26,1.5,(s*1.95,.30,-4.9),col=L,rough=.6,bev=.06);p.box(.22,.55,1.9,(s*2.34,.68,-4.95),col=L2,rough=.6,bev=.08);p.box(.42,.4,.13,(s*1.1,.66,-5.5),(-.25,0,0),col=OX if s>0 else GREEN,bev=.05,sub=0);p.box(.13,.4,.42,(s*2.14,.66,-4.5),(0,0,s*.2),col=GREEN if s>0 else OX,bev=.05,sub=0)
    p.cyl(.62,.62,.06,(0,.48,-4.25),seg=22,col='#f1ece0',rough=.25);p.cyl(.18,.34,.42,(0,.27,-4.25),seg=14,col=BRASS,metal=.85,rough=.3);p.cyl(.15,.11,.22,(.18,.62,-4.3),seg=12,col='#d6d9da',metal=.9,rough=.2);p.cyl(.035,.045,.3,(.2,.78,-4.3),(.2,0,-.25),seg=7,col='#2f5a3a',rough=.3);[p.cyl(.035,.012,.16,(-.2+i*.11,.60,-4.15-.07*(i%2)),seg=6,col='#f3e2b0',rough=.2,emit=.2) for i in range(3)]
    p.tube([(math.cos(a)*.55,2.5,-4.3+math.sin(a)*.55) for a in np.linspace(0,2*pi,17)[:-1]],.025,5,closed=True,col=BRASS,metal=.85,rough=.28);p.rod((0,2.5,-4.3),(0,3.3,-4.3),.02,seg=5,col=BRASS,metal=.85,rough=.28)
    for i in range(8):a=i*pi/4;p.rod((0,2.75,-4.3),(math.cos(a)*.55,2.5,-4.3+math.sin(a)*.55),.014,seg=4,col=BRASS,metal=.85,rough=.28);p.sph(.07,(math.cos(a)*.55,2.58,-4.3+math.sin(a)*.55),seg=6,ring=5,sc=(.8,1.4,.8),col=WARM,emit=1.)
    for s in(-1,1):
        p.box(1.5,.95,.42,(s*1.75,.55,-6.2),col='#5a3622',layer=TIMBER,bev=.015);p.box(1.6,.05,.5,(s*1.75,1.05,-6.2),col='#f1ece0',rough=.3,bev=.01);bottles(p,s*1.75-.6,s*1.75+.1,1.07,-6.25,6,5+s);p.lathe([(.16,1.35),(.1,1.55),(.09,1.55)],12,(s*1.75+.5,0,-6.2),col='#ffefcf',emit=.9);p.cyl(.02,.06,.3,(s*1.75+.5,1.22,-6.2),seg=7,col=BRASS,metal=.8,rough=.3)
        p.box(1.3,.76,.06,(s*1.6,2.45,-.55),(.14,0,0),col='#101513',rough=.3,bev=.02,sub=0);p.box(1.2,.66,.012,(s*1.6,2.45,-.515),(.14,0,0),col='#2f8f62',emit=.95,bev=0,sub=0);p.box(1.2,.66,.012,(s*1.6,2.45,-.59),(.14,0,0),col='#2f8f62',emit=.9,bev=0,sub=0);p.rod((s*1.6,2.8,-.6),(s*1.6,3.1,-.6),.03,seg=5,col=BRASS,metal=.8,rough=.3)
    p.box(.16,1.0,.6,(0,.55,-1.3),col='#5a3622',layer=TIMBER,bev=.02);p.sph(.10,(0,1.13,-1.3),seg=10,ring=6,col=BRASS,metal=.85,rough=.28)
# ---- the garage: 34 m square, one level is 3.1 m high
W=34.;LV=3.1
@prop
def gardeck(p): # one level: brick piers, planted parapets, lit and dark inside, and the floor above
    w=W/2;p.box(W-.6,.02,W-.6,(0,.03,0),col='#3a3d3f',layer=ASPH,bev=0,sub=6.);p.box(W-8,LV-.3,W-8,(0,LV/2,0),col='#15191a',bev=0,sub=6.)
    p.box(W,.28,W,(0,LV-.14,0),col='#a9a294',layer=CONC,bev=0,sub=4.,top=ASPH,tcol='#565a5c')
    for i in range(4):
        with at(p,0,0,0,i*pi/2):
            n=7
            for k in range(n+1):
                x=-w+.4+(W-.8)*k/n
                if k<n or 1:p.box(.8,LV+.9 if k%7 else LV+1.1,.62,(x,(LV+.9)/2,w-.28),col=BRK,layer=BRICK,bev=0,sub=2.);p.box(.98,.12,.8,(x,LV+.96 if k%7 else LV+1.1,w-.28),col=STONE,layer=CONC,bev=.02,sub=0)
            p.box(W-.6,.95,.28,(0,LV+.30,w-.22),col=CREAM,layer=CONC,bev=0,sub=3.);p.box(W-.6,.10,.42,(0,LV+.80,w-.22),col=WHITE,bev=.01,sub=4.);p.box(W-.6,.06,.34,(0,LV-.20,w-.2),col=BRASS,metal=.6,rough=.4,bev=0,sub=4.)
            for k in range(n):
                x=-w+.4+(W-.8)*(k+.5)/n;p.box(3.3,.05,.1,(x,LV-.34,w-1.4),col=WARM,emit=1.,bev=0,sub=0)
                if i%2==0 or k not in(4,5):p.box(3.9,.62,.14,(x,.38,w-.3),col=CREAM,layer=CONC,bev=0,sub=3.);p.box(3.9,.07,.24,(x,.72,w-.3),col=WHITE,bev=0,sub=0)
                if i!=3 and k%2==0:hedge(p,3.4,.34,.34,x,LV+.82,w-.2,seed=k+i*9)
@prop
def garroof(p): # the open top: painted spaces, lamps and a stair tower with a cupola
    for z in(-11.2,-2.75,2.75,11.2):
        for k in range(11):p.box(.10,.012,4.7,(-15+k*3,.012,z),col='#efe9da',bev=0,sub=0)
    p.box(30.,.012,.10,(0,.012,0),col='#efe9da',bev=0,sub=0)
    for x in(-10,10):
        for z in(-.0,):p.cyl(.05,.07,3.6,(x,1.8,z),seg=8,col=IRON);p.box(.3,.5,.3,(x,.25,z),col=STONE,layer=CONC,bev=.02,sub=0);[lantern(p,x+s*.5,3.5,z,.26) for s in(-1,1)];p.rod((x-.5,3.75,z),(x+.5,3.75,z),.03,seg=5,col=IRON)
    with at(p,-14.6,0,14.6):
        p.box(4.2,3.2,4.2,(0,1.6,0),col=BRK,layer=BRICK,bev=.02,sub=2.);p.box(4.6,.22,4.6,(0,3.25,0),col=WHITE,bev=.03);hip(p,4.3,4.3,3.35,1.3,.4);cupola(p,0,4.15,0,1.0)
        for r in(0,pi/2,-pi/2):
            with at(p,0,0,0,r):window(p,0,.9,2.1,1.5,1.7,cols=3,rows=3,arch=True)
@prop
def garfoot(p): # the foot of the stair tower, and the way in on the side
    with at(p,-14.6,0,17.15):door(p,0,0,0,1.8,2.4);awning(p,0,2.95,.1,2.8,1.1,.45)
    with at(p,-17.1,0,8.5,-pi/2):
        p.box(9.6,.9,.3,(0,3.25,.05),col=GREEN,rough=.4,bev=.03);p.box(9.9,.10,.4,(0,3.74,.05),col=BRASS,metal=.75,rough=.3,bev=.01);p.box(.3,.16,2.4,(0,.1,.9),col=STONE,layer=CONC,bev=.03,sub=0);p.cyl(.05,.05,1.0,(0,.6,1.7),seg=8,col='#d8a93a');[p.rod((s*.3,1.0,1.0),(s*4.4,1.0,1.0),.035,seg=6,col='#f4ecd6') for s in(-1,1)];p.box(.34,1.1,.3,(0,.6,1.0),col=GREEN,rough=.4,bev=.02,sub=0)
@prop
def portal(p): # the drive down to the underground car park; cars go in towards -z
    p.box(10.6,.03,13.,(0,.02,6.3),col='#3d4042',layer=ASPH,bev=0,sub=3.)
    for i in range(8):z=.2+i*.9;p.box(8.9,.004,.94,(0,.037,z),col=tint('#3d4042',.34+.08*i),bev=0,sub=0)
    for x in(0,):[p.box(.1,.006,1.3,(x,.045,1.6+i*2.3),col='#efe9da',bev=0,sub=0) for i in range(5)]
    for s in(-1,1):
        for i in range(6):h=2.2-i*.34;p.box(.5,h,1.55,(s*4.85,h/2,.8+i*1.5),col=BRK,layer=BRICK,bev=0,sub=2.);p.box(.68,.12,1.55,(s*4.85,h+.05,.8+i*1.5),col=STONE,layer=CONC,bev=.02,sub=0)
    p.box(10.4,.5,5.4,(0,4.0,-2.7),col=WHITE,bev=.02);[p.box(1.2,3.9,5.,(x,1.95,-2.7),col=BRK,layer=BRICK,bev=0,sub=2.) for x in(-4.5,0,4.5)];p.box(10.2,3.9,.3,(0,1.95,-5.1),col=BRK,layer=BRICK,bev=0,sub=2.)
    for x in(-2.25,2.25):
        p.box(3.3,3.8,.1,(x,1.9,-3.8),col='#07090a',bev=0,sub=0);[p.box(2.2,.06,.1,(x,3.2,-.9-i*1.1),col=WARM,emit=1.,bev=0,sub=0) for i in range(3)]
        n=12;R=1.66
        for i in range(n):a0,a1=pi*i/n,pi*(i+1)/n;p.sheet([(x+R*math.cos(a0),2.2+R*.9*math.sin(a0),-.19),(x+R*math.cos(a0),3.9,-.19),(x+R*math.cos(a1),3.9,-.19),(x+R*math.cos(a1),2.2+R*.9*math.sin(a1),-.19)],col=BRK,layer=BRICK)
        p.tube([(x+R*math.cos(a),2.2+R*.9*math.sin(a),-.16) for a in np.linspace(0,pi,13)],.11,6,col=STONE,layer=CONC,capends=False)
    with at(p,0,0,-2.7):hip(p,10.4,5.4,4.25,1.7,.5)
    p.box(3.4,.8,.12,(0,3.75,.02),col=GREEN,rough=.4,bev=.02);[lantern(p,x,2.6,.1,.26) for x in(-4.5,0,4.5)]
@prop
def pavil(p): # the glass lift house that brings drivers up by the front lawn. Its panes are pavilglass
    w=1.8;p.box(4.2,.14,4.2,(0,.07,0),col=STONE,layer=CONC,bev=.02,sub=2.)
    for x in(-w,w):
        for z in(-w,w):p.box(.15,2.8,.15,(x,1.5,z),col=GREEN,rough=.4,bev=.012,sub=2.)
    for i in range(4):
        with at(p,0,0,0,i*pi/2):p.box(2*w,.14,.12,(0,2.85,w),col=GREEN,rough=.4,bev=0,sub=2.);p.box(2*w,.08,.08,(0,.22,w),col=GREEN,rough=.4,bev=0,sub=2.) if i!=2 else None;[p.box(.05,2.6,.05,(x,1.5,w),col=GREEN,rough=.4,bev=0,sub=0) for x in(-.6,.6)]
    p.box(1.7,2.3,1.5,(0,1.3,-.2),col='#e9e2d0',bev=.02,sub=2.);[p.box(.6,2.0,.04,(s*.31,1.15,-.96),col=BRASS,metal=.8,rough=.28,bev=.01,sub=0) for s in(-1,1)];[p.box(.6,2.0,.04,(s*.31,1.15,.56),col=BRASS,metal=.8,rough=.28,bev=.01,sub=0) for s in(-1,1)]
    p.box(4.2,.16,4.2,(0,2.98,0),col=WHITE,bev=.03);p.lathe([(2.95,0),(2.8,.14),(1.7,.75),(.7,1.15),(.3,1.3),(.06,1.9),(0,1.95)],4,(0,3.06,0),(0,pi/4,0),col=GREEN,rough=.45,metal=.35,smooth=False);p.sph(.12,(0,4.95,0),seg=8,ring=5,col=BRASS,metal=.9,rough=.3);p.box(.8,.8,.10,(0,3.2,2.12),col=NAVY,rough=.4,bev=.02,sub=0)
@prop
def pavilglass(p):
    w=1.8
    for i in(0,1,3):
        with at(p,0,0,0,i*pi/2):p.sheet([(-w+.1,.3,w),(w-.1,.3,w),(w-.1,2.75,w),(-w+.1,2.75,w)],col='#d4e8e0',rough=.08)
