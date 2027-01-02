# More of the cliff club: things to do, things to eat, the way in, and the great houses on the cliff lots.
from m_cliff import *
import m_cliff
ALL={}
_h,_f=hedge,flowers
def hedge(p,w,h,d,x,y,z,ry=0,col=LEAF,seed=1):_h(p,w,h,d,x,y,z,ry,col,abs(int(seed)))
def flowers(p,w,d,x,y,z,cols,n,seed=1,h=.32,ry=0,s=.09):_f(p,w,d,x,y,z,cols,n,abs(int(seed)),h,ry,s)
def prop(f):p=Prop(f.__name__);f(p);ALL[f.__name__]=p;return f
GRS='#6f9a4c'
@prop
def cxGate(p): # the way in: a stone gatehouse with an arch over the drive (which runs along z)
    for s in(-1,1):ston(p,2.6,6.2,3.2,s*4.6,0,0);p.box(2.9,.3,3.5,(s*4.6,6.2,0),col=TRM,bev=0,sub=0);fw(p,s*4.6,2.2,1.63,1.0,2.0,0,.7);fw(p,s*4.6,2.2,-1.63,1.0,2.0,pi,.7)
    a=np.linspace(0,pi,13);p.extrude([(-3.35,0),(-3.3,0)]+[(-math.cos(t)*3.3,math.sin(t)*2.1) for t in a[1:-1]]+[(3.3,0),(3.35,0),(3.35,3.1),(-3.35,3.1)],2.6,(0,3.1,0),col=STN,layer=FLAG);p.box(.8,1.0,2.8,(0,5.5,0),col=TRM,bev=0,sub=0)
    with at(p,0,0,0):hip(p,11.8,3.2,6.3,2.7,.6,SLT)
    cupola(p,0,8.5,0,1.1,COP);[lantern(p,s*3.0,3.5,1.75,.3) for s in(-1,1)]
    for s in(-1,1):
        for k in range(5):x=s*(7.4+k*3.);p.box(2.9,1.7,.5,(x,.8,.3*k*.5),col=STN,layer=FLAG,bev=0,sub=1.6);p.box(3.,.18,.66,(x,1.72,.3*k*.5),col=TRM,bev=0,sub=0)
        ston(p,1.1,2.5,1.1,s*21.2,0,.8);p.sph(.5,(s*21.2,2.9,.8),seg=12,ring=8,col=TRM);flowers(p,11.5,.9,s*13.,0,1.5,['#f3ead8','#c9577a','#7f8fd0'],50,4,.4)
    p.box(5.4,.8,.12,(-13.,1.0,.95),col=TEAL,rough=.45,bev=.02);p.box(5.0,.05,.14,(-13.,.7,.96),col=BRASS,metal=.8,bev=0,sub=0)
@prop
def cxFount(p): # the arrival court's fountain: three basins on a compass rose
    p.cyl(8.2,8.2,.06,(0,.05,0),seg=40,col=FLOOR,layer=FLAG)
    for k in range(16):
        a=k*pi/8;L=7.6 if k%4==0 else 6.2 if k%4==2 else 4.9;w=.9 if k%4==0 else .7 if k%4==2 else .45
        for s in(-1,1):t=lambda r,o:(math.sin(a)*r+math.cos(a)*o,.10+.002*(k%4==0),math.cos(a)*r-math.sin(a)*o);P=[t(3.,0),t(3.6,s*w),t(L,0)];p.sheet(P if s>0 else P[::-1],col=(TEAL if s>0 else '#8fb3b0') if k%4==0 else ('#9c6b4a' if s>0 else '#d9b98f') if k%4==2 else ('#8a8272' if s>0 else '#c9bfa8'),layer=CONC,rough=.7)
    p.lathe([(3.3,0),(3.35,.1),(3.2,.7),(3.35,.8),(2.95,.8),(2.95,.55)],32,col=TRM);p.cyl(2.96,2.96,.04,(0,.62,0),seg=30,col=SEAG,rough=.05,emit=.15);p.lathe([(.5,.5),(.3,.9),(.28,1.5),(.5,1.7),(1.7,2.0),(1.75,2.12),(1.5,2.1),(.3,1.95),(.2,2.6),(.9,2.95),(.92,3.03),(.1,2.95),(.12,3.5),(0,3.7)],20,col=TRM)
    for R,y0,y1,n in((1.68,2.1,.7,14),(.9,3.0,2.1,9)):
        for i in range(n):a=i*2*pi/n;p.tube([(math.cos(a)*(R+.28*t),y0-(y0-y1)*t*t,math.sin(a)*(R+.28*t)) for t in(0,.35,.7,1)],.035,3,col='#dcf0f2',emit=.15,capends=False)
    for a in np.linspace(0,2*pi,9)[:-1]:flowers(p,1.3,.5,math.cos(a+.39)*3.85,.08,math.sin(a+.39)*3.85,['#f3ead8','#c9577a'],7,int(a*9),.3,-(a+.39)+pi/2)
@prop
def cxParterre(p): # a garden in the French manner, half of it: clipped edges, roses, two cypress columns. 20 x 14
    for x,z,w,d in((0,-6.2,18.,.5),(0,6.2,18.,.5),(-9.,0,.5,12.9),(9.,0,.5,12.9)):hedge(p,w,.5,d,x,0,z,0,LEAF,int(x+z))
    for sx in(-1,1):
        for sz in(-1,1):
            x,z=sx*4.6,sz*3.1
            for a,b,w,d in((0,-2.1,6.4,.42),(0,2.1,6.4,.42),(-3.2,0,.42,4.6),(3.2,0,.42,4.6)):hedge(p,w,.42,d,x+a,0,z+b,0,LEAF2,int(a*3+b+7))
            flowers(p,5.6,3.5,x,0,z,[['#f3ead8','#e9b9c2','#c9577a'],['#f3ead8','#b9a6dc','#7f8fd0'],['#f6dfae','#e0a83c','#f3ead8'],['#f3ead8','#c9577a','#8e3b56']][(sx+1)+(sz+1)//2],46,int(x*3+z),.34,s=.12);ball(p,.62,x,.85,z,LEAF,10)
    p.box(18.,.05,1.1,(0,.02,0),col='#d8c9a6',layer=CONC,bev=0,sub=2.4);p.box(1.5,.05,12.,(0,.02,0),col='#d8c9a6',layer=CONC,bev=0,sub=2.4);urn(p,0,0,0,1.5);[p.lathe([(.42,0),(.55,.6),(.5,2.4),(.3,4.6),(0,5.8)],8,(sx*9.,0,sz*6.2),col=LEAF,layer=HEDGE) for sx in(-1,1) for sz in(-1,1)]
@prop
def cxCourts(p): # two tennis courts, two for pickleball, and a pavilion between. 46 x 34
    def court(x,z,w,l,c1,c2,m):
        p.box(w+5.,.10,l+7.,(x,.02,z),col=c2,bev=0,sub=3.5,rough=.95);p.box(w,.12,l,(x,.02,z),col=c1,bev=0,sub=3.5,rough=.95);g=lambda a,b,c,d:p.box(c,.125,d,(x+a,.022,z+b),col='#f4f1e6',bev=0,sub=0)
        for s in(-1,1):g(s*w/2,0,.1,l);g(0,s*l/2,w,.1);g(s*w*.375 if m else 0,0,.08 if m else .0001,l if m else .1);g(0,s*l*(.27 if m else .16),w*(.75 if m else 1),.08)
        g(0,0,.08,l*.54 if m else .1);[p.rod((x+s*(w/2+.5),0,z),(x+s*(w/2+.5),1.1,z),.06,seg=6,col=GREEN) for s in(-1,1)];p.sheet([(x-w/2-.5,.15,z),(x+w/2+.5,.15,z),(x+w/2+.5,.98,z),(x-w/2-.5,.98,z)],double=True,col='#20302a',layer=MESH);p.box(w+1.,.09,.05,(x,1.0,z),col=WHITE,bev=0,sub=0)
    for x in(-14.6,0.6):court(x,-1.5,8.23 if 0 else 9.4,20.,'#3c7f9a','#4f8a62',1)
    for z in(-9.,6.6):court(15.4,z,6.1,11.5,'#3f6f9e','#a9634a',0)
    for a,b in(((-22.4,-15.4),(20.8,-15.4)),((20.8,-15.4),(20.8,15.)),((20.8,15.),(-22.4,15.)),((-22.4,15.),(-22.4,-15.4))):
        L=math.hypot(b[0]-a[0],b[1]-a[1]);n=int(L/4)
        for i in range(n):x0,z0=[a[k]+(b[k]-a[k])*i/n for k in(0,1)];x1,z1=[a[k]+(b[k]-a[k])*(i+1)/n for k in(0,1)];p.rod((x0,0,z0),(x0,3.,z0),.045,seg=5,col=GREEN);(z0!=15. or abs((x0+x1)/2)>4) and p.sheet([(x0,.05,z0),(x1,.05,z1),(x1,2.95,z1),(x0,2.95,z0)],double=True,col='#2f4a3e',layer=MESH)
    with at(p,-7.,0,13.2):p.box(7.,.3,3.6,(0,.1,0),col=FLOOR,layer=FLAG,bev=0,sub=2);[post(p,x,z,2.6,.16,.2,CED) for x in(-3.1,0,3.1) for z in(-1.4,1.4)];hip(p,6.6,3.2,2.85,1.5,.5,SLT);p.box(2.4,1.,.7,(-1.6,.7,0),col=CED,layer=SIDING,bev=0);p.box(2.6,.08,.9,(-1.6,1.22,0),col=CREAM,bev=.01);table(p,1.5,0,.45,.24,BRZ,CREAM);[chair(p,1.5+s*.8,0,-s*pi/2,.24,BRZ,CREAM) for s in(-1,1)]
@prop
def cxStable(p): # the stables: a cedar barn with a hay loft, boxes along the front and a paddock
    W=18.;D=8.;ston(p,W,1.2,D,0,0,0);p.box(W-.1,2.6,D-.1,(0,2.4,0),col=CED,layer=SIDING,bev=0,sub=1.8)
    with at(p,0,0,0):gable(p,W,D,3.75,3.9,.8,SLT,endcol=CED)
    for i,x in enumerate((-7.4,-4.9,4.9,7.4)):p.box(1.5,2.5,.1,(x,1.3,D/2+.02),col='#171311',bev=0,sub=0);p.box(1.5,1.2,.14,(x,.65,D/2+.06),col=TEAL,bev=.01,sub=0);[p.box(.14,2.7,.16,(x+s*.82,1.35,D/2+.04),col=CREAM,bev=0,sub=0) for s in(-1,1)];p.box(1.9,.16,.18,(x,2.72,D/2+.05),col=CREAM,bev=0,sub=0);i%3!=1 and (p.sph(.30,(x,1.72,D/2+.25),seg=8,ring=6,sc=(.62,.85,1.1),col=['#6b4630','#2c2420','#8f7358','#c9bfae'][i]),p.sph(.2,(x,1.52,D/2+.56),seg=7,ring=5,sc=(.6,.75,1.1),col=['#6b4630','#2c2420','#8f7358','#c9bfae'][i]),[p.lathe([(.06,0),(0,.16)],5,(x+e*.1,1.95,D/2+.16),col='#4a3222') for e in(-1,1)])
    p.box(3.4,3.1,.1,(0,1.6,D/2+.02),col='#171311',bev=0,sub=0);[p.box(1.6,3.,.1,(s*2.6,1.55,D/2+.1),col=TEAL,bev=.01,sub=0) for s in(-1,1)];[p.box(.12,3.2,.12,(s*1.7,1.6,D/2+.06),col=CREAM,bev=0,sub=0) for s in(-1,1)];cupola(p,0,7.5,0,1.5,COP);dorm(p,0,4.6,D/2-.6,2.,1.8);[fw(p,x,1.4,-D/2-.0,1.1,1.1,pi,.4) for x in(-6,-3,0,3,6)]
    r=np.random.default_rng(2);[p.box(1.1,.5,.55,(7.2+(k%3)*.1-(k%2)*1.15,.25+.5*(k//2),D/2+1.5),(0,r.uniform(-.1,.1),0),col='#cba552',layer=HEDGE,bev=.04,sub=0) for k in range(5)]
    P=[(-16.,8.),(16.,8.),(16.,22.),(-16.,22.)] # the paddock rails
    for a,b in zip(P,P[1:]+P[:1]):
        L=math.hypot(b[0]-a[0],b[1]-a[1]);n=int(L/2.9);ry=math.atan2(-(b[1]-a[1]),b[0]-a[0]);m=((a[0]+b[0])/2,(a[1]+b[1])/2);[p.box(L,.13,.06,(m[0],y,m[1]),(0,ry,0),col=WHITE,bev=0,sub=0) for y in(.5,.92,1.32)];[p.box(.14,1.5,.14,(a[0]+(b[0]-a[0])*i/n,.75,a[1]+(b[1]-a[1])*i/n),col=WHITE,bev=0,sub=0) for i in range(n)]
    p.box(31.8,.06,13.8,(0,.0,15.),col='#b59a70',layer=CONC,bev=0,sub=4);p.box(2.2,.5,.7,(-13.,.3,10.),col='#6b6f70',bev=.02,sub=0)
    for x,z,a in((-5.,14.),) if 0 else ():pass
def horse(p,c,mane): # stands at the origin, looks along +z
    p.sph(.42,(0,1.28,0),seg=12,ring=8,sc=(.78,.86,1.9),col=c,rough=.55);p.sph(.36,(0,1.34,-.55),seg=10,ring=7,sc=(.9,1.,1.0),col=c,rough=.55);p.tube([(0,1.42,.5),(0,1.72,.82),(0,2.02,1.0)],[.27,.2,.15],8,col=c,rough=.55);p.tube([(0,2.06,.96),(0,1.98,1.22),(0,1.82,1.48)],[.17,.14,.085],8,col=c,rough=.55);[p.lathe([(.045,0),(0,.17)],5,(s*.08,2.15,.95),col=c) for s in(-1,1)];p.tube([(0,2.2,.98),(0,2.0,.78),(0,1.72,.52)],[.05,.07,.05],5,col=mane)
    for s in(-1,1):
        for z in(-.62,.52):p.tube([(s*.2,1.1,z),(s*.2,.62,z+.03),(s*.2,.08,z)],[.13,.07,.055],6,col=c,rough=.55);p.cyl(.07,.085,.12,(s*.2,.06,z),seg=7,col='#241c18')
    p.tube([(0,1.5,-.88),(0,1.3,-1.1),(0,.75,-1.12)],[.05,.085,.03],5,col=mane)
@prop
def cxHorseA(p):horse(p,'#6d4227','#1d1512')
@prop
def cxHorseB(p):horse(p,'#b7aa98','#efe8dc')
@prop
def cxSaddle(p):p.box(.5,.07,.62,(0,1.66,-.05),col=OX,rough=.6,bev=.02,sub=0);p.box(.42,.12,.44,(0,1.71,-.05),col='#5b3320',rough=.45,bev=.04,sub=0);p.rod((0,1.95,1.35),(0,1.72,.15),.014,seg=3,col='#3a2418')
@prop
def cxBeach(p): # the beach club: cedar and canvas on a deck above the sand, a bar under a shingle roof
    p.box(24.,.3,9.,(0,.9,0),col='#a58563',layer=DECK,bev=.02,sub=2.4);[p.box(.3,1.8,.3,(x,.0,z),col=DARK,bev=0,sub=0) for x in np.linspace(-11.4,11.4,7) for z in(-4.,4.)];W=12.;p.box(W,2.7,4.4,(0,2.4,-2.1),col='#dfe3dc',layer=SIDING,bev=0,sub=1.8);p.box(7.2,1.3,.14,(0,2.75,.13),col='#33464e',emit=.5,bev=0,sub=0);p.box(7.8,.10,.75,(0,2.08,.35),col=WOOD,layer=TIMBER,turn=True,bev=.02);r=np.random.default_rng(4);[p.cyl(.05,.05,.28,(-3.2+k*.45,2.3,.1),seg=6,col=['#4f8a62','#c98a45','#5fa7b5','#e9e4d2'][k%4]) for k in range(15)];[fw(p,s*4.8,1.9,.13,1.3,1.5,0,.6) for s in(-1,1)]
    with at(p,0,0,-.9):hip(p,W+1.,7.6,3.95,2.4,.5,'#a08a68')
    [post(p,x,2.6,2.9,.2,1.05,CED) for x in(-6.,-2.2,2.2,6.)];[(p.cyl(.2,.2,.05,(x,1.75,1.2),seg=10,col=TEAL),p.cyl(.03,.03,.7,(x,1.4,1.2),seg=5,col=BRZ)) for x in np.linspace(-3.,3.,6)]
    for s in(-1,1):
        for x,z in((8.2,-2.),(8.2,2.2),(10.9,.2)):table(p,s*x,z,.45,1.05,WHITE,CREAM);[chair(p,s*x+math.sin(a)*.85,z+math.cos(a)*.85,a+pi,1.05,WHITE,TEAL) for a in(.6,2.7,4.8)];umbrella(p,s*x,z,1.45,2.5,1.05,TEAL if z>0 else CREAM,CREAM)
        xrail(p,s*9.5-2.4,s*9.5+2.4,4.3,1.05,.85,CED)
    for i in range(5):p.box(5.,.16,.45,(0,.85-i*.2,4.7+i*.42),col='#a58563',layer=DECK,bev=0,sub=0)
    [p.extrude([(-.28,0),(.28,0),(.3,1.2),(.0,2.1),(-.3,1.2)],.07,(-7.1+k*.7,1.05,-4.2+.0),(-.0,0,0),col=['#e7c35a','#5fa7b5','#e9e4d2','#c9577a'][k]) for k in range(4)]
@prop
def cxJetty(p): # a timber jetty out to deep water, with lanterns and a boat house at its root. Runs along +z from 0 to 34; deck at y=2
    p.box(3.2,.2,34.,(0,1.9,17.),col='#a08262',layer=DECK,bev=0,sub=2.4);p.box(13.,.2,4.,(0,1.9,34.),col='#a08262',layer=DECK,bev=0,sub=2.4);[p.cyl(.17,.2,5.6,(s*1.5,-.7,z),seg=7,col=DARK) for s in(-1,1) for z in np.arange(1.5,34,4.6)];[p.cyl(.17,.2,5.6,(x,-.7,z),seg=7,col=DARK) for x in(-6.,6.) for z in(32.4,35.6)]
    for z in np.arange(3.8,32,4.6):[(p.cyl(.05,.06,1.1,(s*1.45,2.5,z),seg=6,col=BRZ),lantern(p,s*1.45,3.2,z,.17)) for s in((-1,) if int(z)%2 else (1,))]
    [p.cyl(.16,.19,.5,(x,2.2,35.5),seg=9,col=BRZ) for x in(-5,-2,2,5)];[p.tube([(s*1.5,2.9,z),(s*1.5,2.66,z+2.3),(s*1.5,2.9,z+4.6)],.03,4,col='#d8c9a6') for s in(-1,1) for z in np.arange(1.5,28,4.6)]
    p.box(7.,3.,6.,(-6.,3.2,-1.),col='#dfe3dc',layer=SIDING,bev=0,sub=1.8);p.box(7.4,2.2,6.4,(-6.,.8,-1.),col=STN2,layer=FLAG,bev=0,sub=1.8)
    with at(p,-6.,0,-1.):gable(p,7.,6.,4.8,2.3,.5,SLT,endcol='#dfe3dc')
    fw(p,-6.,2.6,2.05,2.4,1.6,0,.6,3,2);door(p,-2.45,2.0,-1.,1.3,2.2,pi/2,TEAL,TRM,True,False)
@prop
def cxHeli(p): # the helipad, with its lights and wind sock
    p.cyl(8.,8.1,.24,(0,.06,0),seg=36,col='#77787a',layer=ASPH);p.lathe([(6.6,.185),(6.9,.19),(6.9,.185)],36,col='#f4f1e6');p.lathe([(6.55,.186),(6.95,.186)],36,col='#f4f1e6');[p.box(.6,.02,4.2,(s*1.3,.19,0),col='#f4f1e6',bev=0,sub=0) for s in(-1,1)];p.box(2.2,.02,.6,(0,.19,0),col='#f4f1e6',bev=0,sub=0);[p.sph(.12,(math.cos(a)*7.6,.24,math.sin(a)*7.6),seg=7,ring=4,col='#ffd08a',emit=1.) for a in np.linspace(0,2*pi,13)[:-1]];p.cyl(.05,.06,4.6,(-9.2,2.3,-4.),seg=6,col=WHITE);p.tube([(-9.2,4.5,-4.),(-8.3,4.4,-4.1),(-7.4,4.15,-4.2)],[.28,.2,.12],9,col='#e0712c',rough=.9)
@prop
def cxChop(p): # a helicopter in the club's colours. Nose along +z
    p.sph(1.15,(0,1.75,.5),seg=18,ring=12,sc=(.92,1.0,1.75),col=TEAL,rough=.3);p.sph(1.1,(0,1.82,.95),seg=16,ring=10,sc=(.88,.92,1.5),col='#33464e',rough=.05);p.box(1.6,.9,2.,(0,1.5,-.3),col=TEAL,rough=.3,bev=.15);p.tube([(0,2.1,-1.0),(0,2.3,-3.2),(0,2.5,-6.)],[.62,.3,.15],10,col=TEAL,rough=.3);p.extrude([(-.9,-.3),(.3,-.1),(.25,.2),(-.4,1.3),(-.85,1.3)],.09,(0,2.5,-5.9),(0,-pi/2,0),col=CREAM,rough=.3);p.box(2.3,.07,.55,(0,2.45,-5.),col=CREAM,rough=.3,bev=.02,sub=0);p.box(.9,.6,1.6,(0,2.9,-.2),col=CREAM,rough=.3,bev=.12);p.cyl(.11,.13,.6,(0,3.35,-.1),seg=8,col='#3a3f42',metal=.7)
    for s in(-1,1):p.tube([(s*.95,.3,-1.5),(s*.95,.26,1.2),(s*.95,.36,2.),(s*.95,.55,2.3)],.06,6,col='#c9ccce',metal=.6,rough=.35);[p.rod((s*.95,.3,z),(s*.5,1.1,z),.05,seg=5,col='#c9ccce',metal=.6,rough=.35) for z in(-.8,1.0)];p.box(.03,.12,3.,(s*1.02,1.5,.3),col=BRASS,metal=.6,rough=.3,bev=0,sub=0)
@prop
def cxRotor(p):[p.box(.28,.035,4.9,(math.sin(a)*2.5,0,math.cos(a)*2.5),(0,a,0),col='#33393c',bev=0,sub=0) for a in(0,pi/2,pi,3*pi/2)];p.cyl(.22,.22,.14,(0,0,0),seg=9,col='#c9ccce',metal=.7)
@prop
def cxHalf(p): # a halfway house: stone, a hatch for hot rolls, a terrace with a view
    W=7.6;D=5.;base(p,W+.3,D+.3,0,0,.45,STN2,FLAG);ston(p,W,3.,D,0,.35,0)
    with at(p,0,0,0):hip(p,W,D,3.35,2.5,.7,SLT)
    p.box(3.4,1.2,.1,(-.9,1.85,D/2+.0),col='#33464e',emit=.8,bev=0,sub=0);p.box(3.8,.1,.7,(-.9,1.2,D/2+.3),col=WOOD,layer=TIMBER,turn=True,bev=.02);awning(p,-.9,2.75,D/2+.02,3.9,1.5,.5,TEAL,CREAM);door(p,2.6,.42,D/2+.02,1.1,2.1,0,TEAL,TRM,True,False);p.box(W+4.,.35,4.6,(1.,.15,D/2+2.4),col=FLOOR,layer=FLAG,bev=0,sub=2);stack(p,2.8,4.,-.6,3.4,1.2,.9)
    for x,z in((-2.8,D/2+3.),(.6,D/2+3.),(4.2,D/2+2.)):table(p,x,z,.45,.33,BRZ,CREAM);[chair(p,x+math.sin(a)*.85,z+math.cos(a)*.85,a+pi,.33,BRZ,TEAL) for a in(.6,2.7,4.8)];umbrella(p,x,z,1.35,2.4,.33,CREAM,'#e4d6b4')
    with at(p,4.9,0,D/2+3.9,-.5):p.box(2.,.08,.1,(0,.45,-.2),col=WOOD,bev=0,sub=0);bag(p,0,0,0,OX,.33);bag(p,.6,.05,.1,NAVY,.33)
@prop
def cxGreen(p): # the kitchen garden: a white glasshouse, rows of vegetables, espaliered pears and bee hives
    W=11.;D=5.4;ston(p,W,.8,D,0,0,-6.)
    with at(p,0,0,-6.):
        for s in(-1,1):p.sheet([(-W/2*s,.8,s*D/2),(W/2*s,.8,s*D/2),(W/2*s,2.7,s*D/2),(-W/2*s,2.7,s*D/2)],col='#7fa39a',rough=.06,emit=.2);p.sheet([(-W/2*s,2.7,s*D/2),(W/2*s,2.7,s*D/2),(W/2*s,4.5,0),(-W/2*s,4.5,0)],col='#9fbdb4',rough=.06,emit=.2);[p.sheet([(s*W/2,.8,s*D/2),(s*W/2,.8,-s*D/2),(s*W/2,2.7,-s*D/2),(s*W/2,4.5,0),(s*W/2,2.7,s*D/2)],col='#7fa39a',rough=.06,emit=.2)]
        for i in range(9):x=-W/2+W*i/8;p.tube([(x,.8,D/2),(x,2.7,D/2),(x,4.5,0),(x,2.7,-D/2),(x,.8,-D/2)],.05,4,col=WHITE)
        [p.box(W+.1,.1,.1,(0,y,z),col=WHITE,bev=0,sub=0) for y,z in((2.7,D/2),(2.7,-D/2),(4.52,0),(.85,D/2),(.85,-D/2))]
    r=np.random.default_rng(7);C=['#6f9a4c','#3f6b38','#8ea84d','#557f46','#7a3f5c','#a9b24f']
    for i in range(3):
        for j in range(3):
            x,z=-5.6+i*5.6,.4+j*3.1;p.box(4.6,.42,2.0,(x,.18,z),col=CED,layer=TIMBER,turn=True,bev=.01,sub=0);p.box(4.4,.06,1.8,(x,.40,z),col='#4a3323',layer=HEDGE,bev=0,sub=0);c=C[(i*2+j)%6]
            for a in range(7):
                for b in range(3):q=r.uniform(.16,.27);p.sph(q,(x-1.9+a*.63,.48+q*.4,z-.58+b*.58),seg=6,ring=4,sc=(1,.9,1),col=tint(c,r.uniform(.85,1.2)),layer=HEDGE)
    [(p.box(.6,.7,.5,(8.6,.55,-7.+k*1.3),col=['#efe4c8','#8fb3b0','#e6c16a'][k],layer=SIDING,bev=.01,sub=0),p.box(.7,.1,.6,(8.6,.95,-7.+k*1.3),col=WHITE,bev=.01,sub=0)) for k in range(3)];[p.cyl(.04,.04,2.2,(-9.,1.1,-2.+k*2.),seg=5,col=CED) for k in range(6)];[hedge(p,.3,1.5,1.7,-9.,.4,-1.+k*2.,0,LEAF2,k) for k in range(5)]
@prop
def cxKids(p): # the kids' club: a wooden ship in a sand pit, a slide, and a striped tent
    p.cyl(6.4,6.4,.2,(0,.02,0),seg=30,col='#dcc59a',layer=CONC);p.tube([(math.cos(a)*6.5,.14,math.sin(a)*6.5) for a in np.linspace(0,2*pi,31)[:-1]],.16,5,closed=True,col=CED)
    with at(p,-.5,.1,0,.4):
        H=[(-3.6,1.6),(-2.6,.2),(2.4,.2),(4.,2.)];p.extrude([(a,b) for a,b in((-2.6,.1),(2.2,.1),(4.2,2.1),(-3.6,2.1))],2.2,(0,0,0),col=CED,layer=TIMBER);p.box(6.6,.1,2.4,(-.2,1.5 if 0 else 2.1,0),col='#a58563',layer=DECK,bev=0);[xrail(p,-3.4,3.2,z,2.1,.7,WHITE) for z in(-1.1,1.1)]
        for x,h in((-1.4,6.4),(1.6,5.4)):p.cyl(.08,.11,h,(x,h/2,0),seg=7,col=WOOD);p.extrude([(-1.3,0),(1.3,0),(1.1,2.2),(-1.1,2.2)],.05,(x,h-3.,.15),(0,.0,0),col=CREAM if x<0 else '#e7c9a0')
        p.extrude([(0,0),(.9,-.25),(0,-.5)],.03,(-1.4,6.4,0),col=OX)
    for k in range(7):t=k/6;p.box(.9,.06,.62,(3.4+2.*t*.9,1.9-1.75*t,3.4+1.5*t-.9),(0,-.0,0),col='#e0b23f',bev=.01,sub=0)
    with at(p,-9.2,0,-3.):p.cyl(1.7,1.8,1.7,(0,.85,0),seg=12,col='#efe6d2');p.lathe([(2.1,1.7),(1.,2.7),(.05,4.)],12,col=TEAL,rough=.9);p.box(.9,1.4,.1,(0,.7,1.78),col=DARK,bev=0,sub=0);p.extrude([(0,0),(.7,-.2),(0,-.4)],.03,(0,4.5,0),col=OX);p.cyl(.03,.03,.8,(0,4.2,0),seg=5,col=WOOD)
@prop
def cxPutt(p): # the evening putting course: soft humps of green, little flags, and a light beside every cup
    O=[(math.cos(t)*(11.5+1.6*math.sin(2*t+.6)+.9*math.sin(3*t)),math.sin(t)*(8.4+1.1*math.sin(3*t+1))) for t in np.linspace(0,2*pi,41)[:-1]];p.extrude(O,.1,(0,.05,0),(-pi/2,0,0),col='#5c9a4a',layer=TURF);p.tube([(a,.08,-b) for a,b in O],.14,5,closed=True,col=TRM)
    r=np.random.default_rng(11);[p.sph(q,(x,.0,z),seg=16,ring=7,sc=(1.,.20,.8),col='#63a351',layer=TURF) for x,z,q in((-6.4,1.5,2.4),(-1.,-3.4,2.7),(4.8,2.2,2.5),(8.4,-2.,1.8),(.4,4.6,2.))]
    for k,(x,z) in enumerate(((-9.2,1.6),(-6.,-3.8),(-3.4,2.6),(-2.2,-6.),(1.6,.4),(3.6,-4.6),(5.,5.2),(7.6,.8),(10.2,-2.4))):p.cyl(.11,.11,.02,(x,.115,z),seg=10,col='#0e1210');p.rod((x,.1,z),(x,1.2,z),.016,seg=4,col=WHITE);p.sheet([(x,1.2,z),(x+.4,1.07,z),(x,.94,z)],double=True,col=[OX,TEAL,'#e0a83c'][k%3]);p.cyl(.05,.06,.5,(x-.5,.3,z+.4),seg=6,col=BRZ);p.sph(.1,(x-.5,.62,z+.4),seg=7,ring=5,col='#ffe0a0',emit=1.)
    with at(p,-10.5,0,6.6,.6):p.box(2.6,2.3,2.,(0,1.2,0),col=CED,layer=SIDING,bev=0);hip(p,2.6,2.,2.4,1.2,.35,SLT);p.box(1.7,.9,.05,(0,1.6,1.02),col='#33464e',emit=.9,bev=0,sub=0);p.box(1.9,.06,.35,(0,1.1,1.15),col=WOOD,bev=.01,sub=0)
    for a,b in(((-11,5.4),(-3,7.8)),((-3,7.8),(5,7.6)),((5,7.6),(11.6,3.4)),((11.6,3.4),(10.6,-5.4)),((-11,5.4),(-11.4,-3.4))):bulbs(p,(a[0],3.2,a[1]),(b[0],3.2,b[1]),11,.5);[p.cyl(.04,.05,3.2,(q[0],1.6,q[1]),seg=6,col=BRZ) for q in(a,b)]
@prop
def cxOyster(p): # the oyster bar: a weathered shack with a zinc counter and barrels for tables
    W=6.4;D=3.8;p.box(W+3.4,.24,D+4.6,(0,.08,1.7),col='#a58563',layer=DECK,bev=.02,sub=2.2);p.box(W,2.6,D,(0,1.5,0),col='#9aa7a4',layer=SIDING,bev=0,sub=1.8)
    with at(p,0,0,0):gable(p,W,D,2.85,1.8,.5,'#7b7468',endcol='#9aa7a4')
    p.box(4.4,1.2,.1,(0,1.85,D/2+.01),col='#33464e',emit=.8,bev=0,sub=0);p.box(4.9,.1,.8,(0,1.2,D/2+.35),col='#c9ccce',metal=.7,rough=.3,bev=.02);awning(p,0,2.8,D/2+.02,4.9,1.4,.5,'#c65d4a',CREAM);r=np.random.default_rng(6);[p.sph(.09,(r.uniform(-2,2),1.29,D/2+.4+r.uniform(-.2,.2)),seg=6,ring=4,sc=(1.3,.5,.9),col=tint('#cfcabd',r.uniform(.8,1.1))) for _ in range(26)]
    for x,z in((-3.2,4.3),(0,4.8),(3.2,4.3)):p.lathe([(.34,0),(.42,.5),(.34,1.)],12,(x,.2,z),col=WOOD,layer=TIMBER);p.cyl(.5,.5,.05,(x,1.22,z),seg=14,col=WOOD,layer=TIMBER);p.cyl(.17,.17,.06,(x,1.28,z),seg=10,col='#e9eef0')
    with at(p,-4.,0,-1.,.3):p.extrude([(-.5,0),(.5,0),(.36,1.9),(-.36,1.9)],.05,(0,.2,0),(-.1,0,0),col=TEAL)
    p.extrude([(-1.1,0),(.9,0),(1.1,.35),(.5,.75),(-.4,.8),(-1.2,.4)],.1,(0,4.0,D/2+.6),col='#d8d3c6',rough=.6)
@prop
def cxFire(p): # a ring of low chairs round a fire at the edge of the cliff
    p.cyl(3.4,3.5,.2,(0,.02,0),seg=26,col=FLOOR,layer=FLAG);firebowl(p,0,0,.1,1.0);[club_chair(p,math.sin(a)*2.5,math.cos(a)*2.5,a+pi,.12,'#8a7f6c') for a in np.linspace(.3,2*pi-.3,8)]
# ---------- the great houses for the cliff lots: 24 wide, front to the lane (+z), gardens and sea behind (-z)
@prop
def cxEstA(p): # stone and slate, like a small castle
    W=15.;D=9.;Z=-12.;ston(p,W+.4,.6,D+.4,0,0,Z,col=STN2);ston(p,W,3.6,D,0,.5,Z);plas(p,W-.1,3.,D-.1,0,4.1,Z);p.box(W+.2,.25,D+.2,(0,4.1,Z),col=TRM,bev=0,sub=2)
    with at(p,0,0,Z):hip(p,W,D,7.15,4.,.8,SLT)
    with at(p,-3.6,0,Z+2.4,pi/2):gable(p,7.,5.6,7.15,3.3,.5,SLT,endcol=STN,endlayer=FLAG,vent=False)
    ston(p,5.6,7.,1.3,-3.6,.3,Z+D/2+.55);fw(p,-3.6,1.,Z+D/2+1.23,2.8,2.2,0,.7,3,2);fw(p,-3.6,4.6,Z+D/2+1.23,2.2,1.9,0,.6,3,2);turret(p,5.6,Z+D/2-.3,2.5,0,8.2,4.8,16,4.1,5,-1.4,1.9,SLT,1);door(p,1.,.55,Z+D/2+.05,1.7,2.5,0,OX,TRM);fw(p,1.,4.7,Z+D/2+.0,1.5,1.9,0,.6)
    for x in(-5.4,-1.8,1.8,5.4):fw(p,x,.75,Z-D/2-.03,2.5,2.6,pi,.7,2,2);fw(p,x,4.7,Z-D/2-.03,1.9,2.1,pi,.6);balc(p,x,4.6,Z-D/2,3.,1.3,pi)
    [stack(p,x,8.,Z-.8,4.6,1.5,1.) for x in(-5.2,2.8)];ston(p,7.,3.,6.6,9.6 if 0 else -10.2,.1,Z+1.6)
    with at(p,-10.2,0,Z+1.6):hip(p,7.,6.6,3.2,2.6,.5,SLT)
    for s in(-1,1):p.box(2.5,2.2,.1,(-10.2+s*1.5,1.2,Z+4.95),col=CED,layer=SIDING,bev=0,sub=0)
    p.box(6.4,.07,8.,(-10.2,.03,-3.2),col='#c9bda2',layer=PAVE,bev=0,sub=2);p.box(1.8,.07,7.,(1.,.03,-3.6),col='#c9bda2',layer=FLAG,bev=0,sub=2);p.box(18.,.35,8.,(0,.1,Z-D/2-4.),col=FLOOR,layer=FLAG,bev=0,sub=2.2);water(p,9.,3.4,1.,.31,Z-D/2-5.4);[lounger(p,x,Z-D/2-1.9,pi,.28,CREAM) for x in(-6.,-4.3,5.6,7.2)];[flowers(p,w,.8,x,0,z,['#f3ead8','#c9577a','#7f8fd0'],18,k,.4) for k,(x,z,w) in enumerate(((-3.6,Z+D/2+1.8,5.),(4.,-1.2,6.),(-4.,-1.2,4.)))]
@prop
def cxEstB(p): # long roofs, cedar and glass: a modern house for the same view
    Z=-12.;ston(p,20.,.5,10.,0,0,Z,col=STN2);ston(p,9.,3.4,8.,-4.6,.45,Z);p.box(9.6,3.0,7.4,(4.6,1.95,Z),col=CED,layer=SIDING,bev=0,sub=1.8);p.box(10.4,.34,9.4,(-4.6,4.,Z),col=SLT2,bev=.02,sub=2.4);p.box(11.2,.34,9.,(5.,3.65,Z),col=SLT2,bev=.02,sub=2.4);p.box(8.6,2.9,6.4,(-3.8,5.6,Z-.4),col=PLA,bev=0,sub=1.8);p.box(10.2,.34,8.6,(-3.8,7.2,Z-.6),col=SLT2,bev=.02,sub=2.4);ston(p,1.5,9.,2.6,.7,.3,Z+1.2)
    for z,s in((Z+4.02,1),(Z-4.02,-1)):p.box(7.4,2.7,.1,(-4.6,1.95,z),col='#33464e',rough=.05,emit=.8,bev=0,sub=2);[p.box(.1,2.8,.2,(x,1.95,z),col=BRZ,bev=0,sub=0) for x in(-8.3,-6.4,-4.6,-2.7,-.9)]
    p.box(7.6,2.5,.1,(4.8,1.95,Z-3.75),col='#33464e',rough=.05,emit=.8,bev=0,sub=2);p.box(7.6,2.2,.1,(-3.8,5.7,Z-3.65),col='#33464e',rough=.05,emit=.7,bev=0,sub=2);p.box(6.,1.6,.1,(-3.8,5.8,Z+2.85),col='#33464e',rough=.05,emit=.6,bev=0,sub=2);[p.box(.1,1.2,.1,(x,4.7,Z-4.5),col=BRZ,bev=0,sub=0) for x in np.linspace(-8.4,.6,8)];p.box(9.,.08,.1,(-3.9,5.2,Z-4.5),col=BRZ,bev=0,sub=0)
    door(p,2.1,.5,Z+3.75,1.5,2.4,0,CED,BRZ,True,False);[p.box(2.5,2.2,.1,(4.9+s*1.4,1.6,Z+3.75),col='#55493c',layer=SIDING,bev=0,sub=0) for s in(0,2)];p.box(7.,.07,8.,(6.3,.03,-4.2),col='#c9bda2',layer=PAVE,bev=0,sub=2);p.box(20.,.35,8.,(0,.1,Z-9.),col=FLOOR,layer=FLAG,bev=0,sub=2.2);water(p,13.,3.2,-2.,.31,Z-10.6);[lounger(p,x,Z-6.9,pi,.28,CREAM) for x in(-7.,-5.3,-3.6,3.)];firebowl(p,7.4,Z-9.4,.28,.7);[club_chair(p,7.4+math.sin(a)*1.7,Z-9.4+math.cos(a)*1.6,a+pi,.28,'#b89b72') for a in(.8,2.4,3.9,5.4)];[p.lathe([(.5,0),(.62,.6),(.5,2.4),(.25,4.),(0,4.8)],8,(x,0,-1.6),col=LEAF,layer=HEDGE) for x in(-8.5,-6.9,-5.3)];flowers(p,6.,1.,-4.6,0,Z+5.2,['#f3ead8','#b9a6dc'],22,3,.45)
@prop
def cxCol(p):p.lathe([(.30,0),(.62,.5),(.70,1.8),(.60,3.6),(.34,5.4),(.10,6.6),(0,6.9)],9,col='#3f5f36',layer=HEDGE) # an Italian cypress, for lining a drive
@prop
def cxHedge(p):hedge(p,4.,.75,.7,0,0,0,0,LEAF,3)
@prop
def cxPrac(p): # the practice green by the clubhouse door
    O=[(math.cos(t)*(8.4+.9*math.sin(2*t+.9)+.5*math.sin(3*t)),math.sin(t)*(6.4+.7*math.sin(3*t+.4))) for t in np.linspace(0,2*pi,37)[:-1]];p.extrude([(a*1.10,b*1.12) for a,b in O],.05,(0,.03,0),(-pi/2,0,0),col='#7fae58',layer=TURF);p.extrude(O,.06,(0,.05,0),(-pi/2,0,0),col='#8cc46a',layer=TURF)
    for k,(x,z) in enumerate(((-5.6,1.),(-2.4,-3.),(-.6,2.9),(2.8,-.6),(6.,1.8),(5.2,-3.))):p.cyl(.11,.11,.02,(x,.085,z),seg=10,col='#0e1210');p.rod((x,.1,z),(x,.75,z),.014,seg=4,col=WHITE);p.sheet([(x,.75,z),(x+.24,.67,z),(x,.59,z)],double=True,col=OX)
@prop
def cxBed(p): # a generous border: lavender, roses, white daisies and low green shrubs in drifts. 5 x 2.4
    r=np.random.default_rng(21);O=[(math.cos(t)*(2.7+.25*math.sin(3*t)),math.sin(t)*(1.25+.16*math.sin(2*t+1))) for t in np.linspace(0,2*pi,21)[:-1]];p.extrude(O,.10,(0,.0,0),(-pi/2,0,0),col='#5d4330',layer=HEDGE)
    for x,z,q,c in((-1.7,-.5,.55,LEAF),(-.6,-.7,.62,'#4c7a3a'),(.7,-.6,.58,LEAF2),(1.8,-.4,.52,LEAF),(-2.1,.25,.36,'#7d9a5a'),(2.2,.3,.34,'#7d9a5a')):ball(p,q,x,q*.55,z,c,8,(1.15,.85,.95))
    for x,z,w,d,c,n,h in((-1.2,.35,1.5,.8,['#8d7cc4','#a596d6','#7668b0'],22,.42),(.3,.45,1.4,.8,['#f6f1e4','#f6f1e4','#f2d77a'],20,.30),(1.55,.35,1.2,.7,['#d98aa4','#c9577a','#f0c9d2'],18,.36),(0,.0,2.6,.5,['#e9a95a','#f3ead8'],12,.5)):flowers(p,w,d,x,0,z,c,n,int(x*9+30),h,.0)
@prop
def cxHed(p): # four metres of garden hedge, light enough to use by the hundred
    r=np.random.default_rng(5);xs=np.linspace(-2.05,2.05,6);S=[(-.42,0),(-.47,.55),(-.36,.98),(0,1.08),(.36,.98),(.47,.55),(.42,0)];P=[[(x,y*(1+r.uniform(-.07,.07)),z*(1+r.uniform(-.1,.1))) for z,y in S] for x in xs]
    for i in range(5):
        for k in range(6):p.sheet([P[i][k],P[i][k+1],P[i+1][k+1],P[i+1][k]],col=tint(LEAF,r.uniform(.9,1.12)),layer=HEDGE)
    for i,s in((0,-1),(5,1)):q=P[i];p.sheet(q if s>0 else q[::-1],col=LEAF,layer=HEDGE)
# ---------- houses for the streets. 20 wide or less, front to the lane (+z), the garden behind (-z)
SHG='#8d8474';SHG2='#a39a88'
def garage(p,x,z,w=5.6,d=6.,wall=STN,roof=SLT,ry=0,layer=FLAG):
    with at(p,x,0,z,ry):
        p.box(w,2.9,d,(0,1.45,0),col=wall,layer=layer,bev=0,sub=1.8);gable(p,w,d,2.9,1.9,.4,roof,endcol=wall,endlayer=layer,vent=False) if 0 else hip(p,w,d,2.9,2.0,.45,roof);p.box(w-1.4,2.25,.1,(0,1.15,d/2+.03),col=CED,layer=SIDING,bev=0,sub=0);p.box(w-1.1,.16,.2,(0,2.36,d/2+.05),col=CREAM,bev=0,sub=0);[lantern(p,s*(w/2-.35),2.0,d/2+.15,.2) for s in(-1,1)]
def yard(p,x,w,z0,z1):p.box(w,.07,z0-z1,(x,.03,(z0+z1)/2),col='#c9bda2',layer=PAVE,bev=0,sub=2)
@prop
def cxCotA(p): # a shingled cottage with a deep porch and a stone chimney
    Z=-10.5;W=11.;D=7.;ston(p,W+.3,.6,D+.3,0,0,Z,col=STN2);p.box(W,2.9,D,(0,1.95,Z),col=SHG,layer=SIDING,bev=0,sub=1.6)
    with at(p,0,0,Z):gable(p,W,D,3.4,3.3,.55,SLT,endcol=SHG)
    with at(p,-2.6,0,Z+1.9,pi/2):gable(p,5.2,4.2,3.4,2.5,.4,SLT,endcol=SHG2,vent=False)
    p.box(4.0,2.9,1.,(-2.6,1.95,Z+D/2+.25),col=SHG,layer=SIDING,bev=0,sub=1.6);fw(p,-2.6,1.,Z+D/2+.78,2.2,1.9,0,.7,3,2,CREAM);door(p,1.1,.6,Z+D/2+.03,1.1,2.2,0,TEAL,CREAM,True,False);fw(p,3.7,1.1,Z+D/2+.02,1.4,1.5,0,.6,2,2,CREAM);p.box(5.6,.3,2.2,(2.7,.45,Z+D/2+1.1),col='#a58563',layer=DECK,bev=0);[post(p,x,Z+D/2+2.05,2.55,.16,.55,CREAM) for x in(.1,2.7,5.3)];p.sheet([(-.2,3.1,Z+D/2+2.4),(5.7,3.1,Z+D/2+2.4),(5.7,3.9,Z+D/2-.1),(-.2,3.9,Z+D/2-.1)],double=True,col=SLT,layer=ROOF);[chair(p,x,Z+D/2+1.,0,.62,CED,TEAL) for x in(3.3,4.5)]
    for x in(-3.6,0,3.6):fw(p,x,.95,Z-D/2-.02,1.8,1.9,pi,.6,2,2,CREAM)
    stack(p,W/2-.1,0.,Z-.6,7.6,1.5,1.1);garage(p,8.1 if 0 else -8.2,Z+.2,4.4,5.4,SHG,SLT,0,SIDING);yard(p,-8.2,3.6,0,Z+2.9);p.box(1.3,.07,-Z-D/2-2.2,(1.1,.03,(Z+D/2+2.2)/2),col='#c9bda2',layer=FLAG,bev=0,sub=1.5)
    for k,(x,z,w) in enumerate(((-2.7,Z+D/2+1.25,3.8),(4.,Z+D/2+2.9,3.),(-.5,-.9,2.4),(3.4,-.9,3.2))):flowers(p,w,.8,x,0,z,['#8d7cc4','#f3ead8','#d98aa4'],13,k+2,.38)
    p.box(5.4,.16,3.4,(.6,.06,Z-D/2-1.9),col=FLOOR,layer=FLAG,bev=0,sub=1.7);table(p,.6,Z-D/2-1.9,.5,.14,CED,CREAM);[chair(p,.6+math.sin(a)*1.,Z-D/2-1.9+math.cos(a)*1.,a+pi,.14,CED,CREAM) for a in(.8,2.4,3.9,5.5)]
@prop
def cxCotB(p): # white boards, two dormers and a garden room
    Z=-10.5;W=10.4;D=7.2;ston(p,W+.3,.6,D+.3,1.,0,Z,col=STN2);p.box(W,2.9,D,(1.,1.95,Z),col='#e9e2d0',layer=SIDING,bev=0,sub=1.6)
    with at(p,1.,0,Z):gable(p,W,D,3.4,3.7,.55,SLT,endcol='#e9e2d0')
    for x in(-1.4,3.4):dorm(p,x,4.35,Z+D/2-1.,1.5,1.5)
    for x in(-2.6,4.6):fw(p,x,1.05,Z+D/2+.02,1.5,1.7,0,.65,2,2,CREAM);[p.box(.42,1.7,.07,(x+s*1.05,1.9,Z+D/2+.05),col=TEAL,layer=SIDING,bev=0,sub=0) for s in(-1,1)]
    door(p,1.,.6,Z+D/2+.03,1.2,2.2,0,OX,CREAM,True,False);p.box(2.8,.2,1.6,(1.,.4,Z+D/2+.8),col=FLOOR,layer=FLAG,bev=0,sub=0);[post(p,1.+s*1.2,Z+D/2+1.4,2.7,.16,.5,CREAM) for s in(-1,1)]
    with at(p,1.,0,Z+D/2+.55,pi/2):gable(p,2.2,3.,3.2,1.2,.3,SLT,endcol=CREAM,vent=False)
    p.box(5.,2.5,3.6,(-.6,1.6,Z-D/2-1.7),col='#31454d',rough=.08,emit=.7,bev=0,sub=0);[p.box(.12,2.6,.12,(x,1.6,Z-D/2-3.5),col=CREAM,bev=0,sub=0) for x in(-3.1,-1.4,.2,1.9)];p.box(5.4,.16,4.,(-.6,2.9,Z-D/2-1.7),col=COP,rough=.5,bev=.02,sub=0);stack(p,-4.,0.,Z+.8,8.,1.3,1.);garage(p,9. if 0 else 9.0,Z+.3,4.6,5.4,'#e9e2d0',SLT,0,SIDING);yard(p,9.,3.7,0,Z+3.);p.box(1.3,.07,4.9,(1.,.03,-2.5),col='#c9bda2',layer=FLAG,bev=0,sub=1.5)
    for k,(x,z,w) in enumerate(((-2.8,Z+D/2+.6,3.4),(4.6,Z+D/2+.6,3.2),(-1.6,-1.,3.6),(3.8,-1.,3.))):flowers(p,w,.8,x,0,z,['#f3ead8','#c9577a','#e9b9c2'],13,k+9,.38)
    p.box(4.,.14,3.,(5.6,.05,Z-D/2-1.6),col=FLOOR,layer=FLAG,bev=0,sub=1.5);umbrella(p,5.6,Z-D/2-1.6,1.3,2.4,.1,TEAL,CREAM);table(p,5.6,Z-D/2-1.6,.45,.12,WHITE,CREAM)
@prop
def cxFairA(p): # a fairway home: stone below, plaster above, a terrace that watches the golf
    Z=-11.;W=12.5;D=8.;ston(p,W,3.1,D,0,0,Z);plas(p,W-.1,2.7,D-.1,0,3.1,Z);p.box(W+.15,.2,D+.15,(0,3.1,Z),col=TRM,bev=0,sub=2)
    with at(p,0,0,Z):hip(p,W,D,5.8,3.2,.65,SLT)
    with at(p,-3.4,0,Z+1.6,pi/2):gable(p,6.,4.6,5.8,2.7,.4,SLT,endcol=STN,endlayer=FLAG,vent=False)
    ston(p,4.6,5.8,1.,-3.4,0,Z+D/2+.4);fw(p,-3.4,.8,Z+D/2+.93,2.4,1.8,0,.7,3,2);fw(p,-3.4,3.7,Z+D/2+.93,1.8,1.6,0,.6,3,2);door(p,.9,.2,Z+D/2+.05,1.4,2.4,0,TEAL,TRM);fw(p,.9,3.7,Z+D/2,1.3,1.6,0,.6);fw(p,4.2,.8,Z+D/2+.02,1.9,1.8,0,.65,2,2);fw(p,4.2,3.7,Z+D/2,1.6,1.6,0,.6)
    for x in(-4.,0,4.):fw(p,x,.3,Z-D/2-.03,2.6,2.4,pi,.7,3,2);fw(p,x,3.5,Z-D/2,1.7,1.9,pi,.6)
    balc(p,0,3.4,Z-D/2,9.6,1.5,pi);[post(p,x,Z-D/2-1.4,3.3,.2,.1,CED) for x in(-4.6,0,4.6)];stack(p,5.,7.2,Z-1.,3.4,1.4,1.);garage(p,9.4,Z+1.,5.4,6.2);yard(p,9.4,4.4,0,Z+4.1);p.box(1.5,.07,6.,(.9,.03,-3.5),col='#c9bda2',layer=FLAG,bev=0,sub=1.5)
    p.box(11.,.2,4.6,(0,.05,Z-D/2-2.4),col=FLOOR,layer=FLAG,bev=0,sub=2.2);firebowl(p,-3.,Z-D/2-2.8,.15,.6);[club_chair(p,-3.+math.sin(a)*1.5,Z-D/2-2.8+math.cos(a)*1.4,a+pi,.15,'#b89b72') for a in(.8,2.5,3.9,5.4)];umbrella(p,3.,Z-D/2-2.6,1.5,2.5,.15,CREAM,'#e4d6b4');table(p,3.,Z-D/2-2.6,.5,.15,BRZ,CREAM);[chair(p,3.+s*.9,Z-D/2-2.6,-s*pi/2,.15,BRZ,CREAM) for s in(-1,1)]
    for k,(x,z,w) in enumerate(((-3.4,Z+D/2+1.6,4.2),(4.2,Z+D/2+.7,3.4),(-2.6,-1.,4.),(4.,-1.,3.))):flowers(p,w,.85,x,0,z,['#f3ead8','#8d7cc4','#c9577a'],15,k+15,.4)
@prop
def cxFairB(p): # plaster, a round tower and a small pool
    Z=-11.;W=11.5;D=8.;ston(p,W+.2,.9,D+.2,.6,0,Z,col=STN);plas(p,W,5.,D,.6,.9,Z)
    with at(p,.6,0,Z):hip(p,W,D,5.9,3.1,.65,SLT)
    turret(p,-4.4,Z+D/2-.4,2.1,0,6.9,3.8,14,3.3,5,-1.3,1.7,SLT,1);door(p,.3,.5,Z+D/2+.05,1.4,2.4,0,CED,TRM);fw(p,3.9,1.1,Z+D/2,2.3,1.9,0,.7,3,2);[fw(p,x,3.8,Z+D/2-.0,1.4,1.6,0,.6) for x in(.3,3.,5.)]
    with at(p,.3,0,Z+D/2+.8,pi/2):gable(p,2.4,3.2,3.3,1.3,.3,SLT,endcol=PLA,vent=False)
    [post(p,.3+s*1.3,Z+D/2+1.8,3.2,.2,.1,STN2) for s in(-1,1)];[fw(p,x,.5,Z-D/2-.02,2.3,2.3,pi,.7,3,2) for x in(-3.,.6,4.2)];[fw(p,x,3.7,Z-D/2,1.5,1.8,pi,.6) for x in(-3.,.6,4.2)];stack(p,4.8,7.,Z-1.4,3.2,1.4,1.);garage(p,9.4,Z+1.,5.2,6.);yard(p,9.4,4.3,0,Z+4.);p.box(1.5,.07,5.2,(.3,.03,-2.7),col='#c9bda2',layer=FLAG,bev=0,sub=1.5)
    p.box(12.,.3,5.4,(.6,.05,Z-D/2-2.8),col=FLOOR,layer=FLAG,bev=0,sub=2.2);water(p,7.,2.5,-.4,.22,Z-D/2-3.6);[lounger(p,x,Z-D/2-1.,pi,.2,CREAM) for x in(4.6,6.)];umbrella(p,5.3,Z-D/2-1.6,1.3,2.4,.2,TEAL,CREAM)
    for k,(x,z,w) in enumerate(((3.9,Z+D/2+.7,3.6),(-3.,-1.,4.),(3.6,-1.,3.4))):flowers(p,w,.85,x,0,z,['#f3ead8','#e9a95a','#7f8fd0'],15,k+22,.4)
