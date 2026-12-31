# Clubhouse, shops, food, gardens, cars and carts. Fronts face +z.
from arch import *
from m_range import wheel
ALL={}
def prop(f):p=Prop(f.__name__);f(p);ALL[f.__name__]=p;return f
def base(p,w,d,x=0,z=0,h=.5,col=BRK,layer=BRICK):p.box(w,h,d,(x,h/2-.02,z),col=col,layer=layer,bev=0,sub=1.5)
def room(p,w,d,h,x=0,z=0,y=.45,col=CREAM,layer=SIDING):
    p.box(w,h,d,(x,y+h/2,z),col=col,layer=layer,bev=0,sub=1.5);[p.box(.2,h,.2,(x+sx*(w/2-.02),y+h/2,z+sz*(d/2-.02)),col=WHITE,bev=0,sub=1.5) for sx in(-1,1) for sz in(-1,1)];p.box(w+.16,.3,d+.16,(x,y+h-.36,z),col=WHITE,bev=0,sub=1.5)
def steps(p,x,z,w,n=3,y=.45,col=STONE):
    for i in range(n):p.box(w,y/n,.34*(n-i),(x,y/n*(i+.5),z+.17*(n-i)),col=col,layer=FLAG,bev=.015,sub=1.5)
@prop
def hut(p): # day one: a tired starter's hut
    p.box(6.6,.14,5.2,(0,.0,.3),col='#a59e8f',layer=CONC,bev=.02);C='#c9c0a4';p.box(5.,2.2,3.2,(0,1.2,-.6),col=C,layer=SIDING,bev=0,sub=1.4);[p.box(.14,2.2,.14,(sx*2.5,1.2,-.6+sz*1.6),col='#e3dcc6',bev=0) for sx in(-1,1) for sz in(-1,1)]
    slab(p,[(-2.95,2.45,1.75),(2.95,2.45,1.75),(2.95,3.15,-2.6),(-2.95,3.15,-2.6)],.12,'#6d6a5c',ROOF);p.sheet([(-2.5,2.5,1.0),(-2.5,2.5,-2.2),(-2.5,3.05,-2.2)][::-1],col=C);p.sheet([(2.5,2.5,1.0),(2.5,2.5,-2.2),(2.5,3.05,-2.2)],col=C)
    door(p,-1.5,.1,1.02,.95,2.05,0,'#5b6f5a','#e3dcc6',True,False);window(p,.8,.95,1.02,1.9,1.05,0,3,1,trim='#e3dcc6');awning(p,.8,2.25,1.04,2.3,.9,.35,'#7d8f72','#d8cfb4');p.box(2.1,.06,.3,(.8,.88,1.16),col=WOOD,layer=TIMBER,turn=True,bev=.01)
    chair(p,-2.6,1.9,.6,.07,'#d9d5c8','#d9d5c8');bag(p,2.3,1.5,.2,'#5d6b45',.07,.1);p.lathe([(.26,0),(.3,.7),(.31,.72)],10,(-3.0,.07,1.0),col='#6b7566',rough=.7);p.box(.9,.7,.8,(2.0,3.2,-1.6),col='#b9b5a6',bev=.04)
@prop
def club1(p): # white clapboard clubhouse with a porch
    W=11.;D=7.;base(p,W+.2,D+.2,0,-3.4);room(p,W,D,3.1,0,-3.4);
    with at(p,0,0,-3.4):gable(p,W,D,3.5,2.6,.5,SLATE,endcol=CREAM)
    p.box(W+.2,.45,2.9,(0,.2,1.45),col=BRK,layer=BRICK,bev=0,sub=1.5);p.box(W+.4,.08,3.0,(0,.46,1.45),col='#a58563',layer=DECK,bev=.02,sub=2.)
    slab(p,[(-W/2-.35,3.0,3.35),(W/2+.35,3.0,3.35),(W/2+.35,3.75,-.1),(-W/2-.35,3.75,-.1)],.12,GREEN,PAINT,rough=.42,metal=.25);[p.box(.03,.05,3.5,(-W/2-.2+i*.55,3.43,1.62),(.214,0,0),col='#27583f',bev=0,sub=0) for i in range(21)];p.box(W+.5,.26,.14,(0,2.86,2.85),col=WHITE,bev=0,sub=1.5)
    for x in(-5.35,-3.2,-1.15,1.15,3.2,5.35):column(p,x,2.78,2.4,.12,.48)
    xrail(p,-5.25,-1.25,2.78,.48,.85);xrail(p,1.25,5.25,2.78,.48,.85);steps(p,0,2.95,2.2,3)
    door(p,0,.48,.12,1.7,2.15,0,GREEN);[window(p,x,1.0,.11,1.15,1.6,0,2,3,GREEN) for x in(-4.1,-2.15,2.15,4.1)];[window(p,sx*W/2,1.0,-2.-i*2.6,1.1,1.6,sx*pi/2,2,3,GREEN) for sx in(-1,1) for i in(0,1)]
    # dormers
    for x in(-3.1,3.1):
        with at(p,x,3.95,-1.35):p.box(1.5,1.35,1.8,(0,.65,-.6),col=CREAM,layer=SIDING,bev=0);window(p,0,.32,.31,.85,.8,0,2,2)
        with at(p,x,0,-2.1,pi/2):gable(p,2.4,1.5,5.28,.7,.25,SLATE,vent=False)
    chimney(p,-4.3,4.4,-4.6,3.0);cupola(p,0,5.95,-3.4,1.15);[lantern(p,x,2.35,.3) for x in(-1.25,1.25)]
    for sx in(-1,1):hedge(p,3.7,.55,.6,sx*3.5,0,3.55,0,LEAF,2);flowers(p,3.6,.45,sx*3.5,0,4.1,['#f3ead8','#d6637b','#e8b9c4'],34,4,.25)
    chair(p,-3.9,1.6,.3,.5);table(p,-3.2,1.5,.3,.5);chair(p,-2.5,1.6,-.3,.5);chair(p,2.6,1.6,.3,.5);table(p,3.3,1.5,.3,.5);chair(p,4.0,1.6,-.3,.5)
def portico(p,x,z,w,h,n=4,y=.5,rise=1.5,d=2.6,r=.24):
    p.box(w+.6,y,d+.5,(x,y/2-.02,z+d/2),col=BRK,layer=BRICK,bev=0,sub=1.5);p.box(w+.8,.08,d+.7,(x,y+.0,z+d/2),col=STONE,layer=FLAG,bev=.02)
    for i in range(n):column(p,x-w/2+w*i/(n-1),z+d-.1,h,r,y,seg=14)
    for sx in(-1,1):column(p,x+sx*w/2,z+.25,h,r,y,seg=14)
    p.box(w+.9,.5,d+.4,(x,y+h+.25,z+d/2),col=WHITE,bev=.02,sub=1.5);p.box(w+1.2,.12,d+.7,(x,y+h+.54,z+d/2),col=WHITE,bev=.02,sub=0)
    n_=int((w+.9)/.3)
    for i in range(n_):p.box(.13,.12,.1,(x-(w+.8)/2+(w+.8)*(i+.5)/n_,y+h+.42,z+d+.24),col=WHITE,bev=0,sub=0)
    with at(p,x,0,z+d/2-.9,pi/2):gable(p,d+2.2,w+1.,y+h+.58,rise,.22,SLATE,ends=False)
    with at(p,x,0,z+d+.08):p.extrude([(-w/2-.55,0),(w/2+.55,0),(0,rise-.06)],.14,(0,y+h+.58,0),col=CREAM);p.cyl(.52,.52,.1,(0,y+h+.58+rise*.40,.1),(pi/2,0,0),seg=24,col=GREEN,rough=.4);p.tube([(math.cos(a)*.54,y+h+.58+rise*.40+math.sin(a)*.54,.14) for a in np.linspace(0,2*pi,25)[:-1]],.045,6,closed=True,col=BRASS,metal=.85,rough=.3)
    steps(p,x,z+d+.45,w*.62,4,y)
@prop
def club2(p): # brick colonial clubhouse, two storeys, white portico
    W=17.;D=9.;H=6.;base(p,W+.3,D+.3,0,-4.6,.55,STONE,FLAG);p.box(W,H,D,(0,.5+H/2,-4.6),col=BRK,layer=BRICK,bev=0,sub=1.5);p.box(W+.1,.2,D+.1,(0,3.5,-4.6),col=STONE,layer=CONC,bev=0,sub=2.);p.box(W+.3,.4,D+.3,(0,6.4,-4.6),col=WHITE,bev=.02,sub=2.)
    with at(p,0,0,-4.6):hip(p,W,D,6.5,3.0,.55,SLATE)
    X=[-7.1,-4.9,-2.7,2.7,4.9,7.1]
    for x in X:window(p,x,1.15,-.10,1.1,1.75,0,2,3,DEEP,arch=True);window(p,x,4.05,-.10,1.05,1.5,0,2,3,DEEP)
    window(p,0,4.05,-.10,1.6,1.6,0,3,3,arch=True);door(p,0,.55,-.08,2.0,2.5,0,DEEP)
    for sx in(-1,1):
        for i in range(3):window(p,sx*W/2,1.15,-2.4-i*2.3,1.1,1.75,sx*pi/2,2,3,DEEP);window(p,sx*W/2,4.05,-2.4-i*2.3,1.05,1.5,sx*pi/2,2,3,DEEP)
    portico(p,0,0,5.6,5.1,4,.5,1.5,2.7,.24)
    for x in(-5.2,5.2):
        with at(p,x,6.95,-1.75):p.box(1.7,1.5,2.2,(0,.7,-.9),col=WHITE,bev=0);window(p,0,.35,.21,.95,.95,0,2,2)
        with at(p,x,0,-3.0,pi/2):gable(p,3.2,1.7,8.4,.8,.25,SLATE,vent=False,endcol=WHITE,endlayer=PAINT)
    [chimney(p,sx*7.1,6.6,-4.9,4.,1.15,.85) for sx in(-1,1)];cupola(p,0,9.2,-4.6,1.6)
    # side sunroom
    for sx in(-1,1):
        x=sx*(W/2+1.9);base(p,3.9,6.,x,-4.2,.55,STONE,FLAG);p.box(3.7,2.9,5.8,(x,.5+1.45,-4.2),col=WHITE,bev=0,sub=1.5)
        for i in range(3):window(p,x-1.15+i*1.15,.95,-1.28,.9,2.0,0,2,4,trim=WHITE,lit=.6)
        for i in range(4):window(p,x+sx*1.85,.95,-2.2-i*1.35,1.05,2.0,sx*pi/2,2,4,trim=WHITE,lit=.6)
        p.box(4.1,.22,6.2,(x,3.5,-4.2),col=WHITE,bev=.02,sub=2.);xrail(p,x-1.95,x+1.95,-1.15,3.6,.7)
    [lantern(p,sx*1.5,2.9,.12,.24) for sx in(-1,1)]
    for sx in(-1,1):hedge(p,4.6,.6,.7,sx*6.1,0,.75,0,LEAF,3);flowers(p,4.5,.5,sx*6.1,0,1.4,['#f3ead8','#c43d4b','#e8b9c4'],40,5,.27);ball(p,.55,sx*3.6,.55,1.6)
@prop
def club3(p): # the grand clubhouse: brick centre, white wings, twin chimneys and a clock tower
    W=20.;D=11.;H=6.6;base(p,W+.3,D+.3,0,-5.6,.65,STONE,FLAG);p.box(W,H,D,(0,.6+H/2,-5.6),col=BRK,layer=BRICK,bev=0,sub=1.6);p.box(W+.12,.22,D+.12,(0,3.85,-5.6),col=STONE,layer=CONC,bev=0,sub=2.);p.box(W+.4,.45,D+.4,(0,7.1,-5.6),col=WHITE,bev=.02,sub=2.)
    with at(p,0,0,-5.6):hip(p,W,D,7.25,3.6,.6,SLATE)
    for x in(-8.5,-6.3,-4.2,4.2,6.3,8.5):window(p,x,1.3,-.1,1.2,2.0,0,2,4,DEEP,arch=True);window(p,x,4.5,-.1,1.1,1.6,0,2,3,DEEP)
    for x in(-2.2,0,2.2):window(p,x,4.5,-.1,1.2,1.7,0,2,3,arch=True)
    door(p,0,.65,-.08,2.4,2.7,0,DEEP);[window(p,sx*2.4,1.1,-.1,1.0,2.2,0,2,4) for sx in(-1,1)];portico(p,0,0,8.,5.5,6,.6,1.9,3.2,.27)
    for x in(-6.3,6.3):
        with at(p,x,7.7,-2.2):p.box(1.9,1.7,2.6,(0,.8,-1.),col=WHITE,bev=0);window(p,0,.4,.31,1.05,1.1,0,2,2,arch=True)
        with at(p,x,0,-3.4,pi/2):gable(p,3.8,1.9,9.4,.9,.25,SLATE,vent=False,endcol=WHITE,endlayer=PAINT)
    [chimney(p,sx*8.6,7.4,-6.0,4.8,1.3,.95) for sx in(-1,1)];[chimney(p,sx*3.6,9.4,-8.4,2.6,1.2,.9) for sx in(-1,1)]
    # clock tower
    p.box(3.1,2.6,3.1,(0,11.2,-5.6),col=WHITE,bev=.03,sub=1.5);p.box(3.5,.2,3.5,(0,12.5,-5.6),col=WHITE,bev=.03)
    for i in range(4):
        with at(p,0,0,-5.6,i*pi/2):
            p.cyl(.86,.86,.08,(0,11.4,1.58),(pi/2,0,0),seg=28,col='#fbf6e6',emit=.55);p.tube([(math.cos(a)*.9,11.4+math.sin(a)*.9,1.62) for a in np.linspace(0,2*pi,29)[:-1]],.05,6,closed=True,col=BRASS,metal=.85,rough=.3);p.box(.06,.6,.02,(.0,11.62,1.65),(0,0,0),col=IRON,bev=0);p.box(.07,.42,.02,(.16,11.32,1.65),(0,0,1.05),col=IRON,bev=0);[p.box(.05,.13,.02,(math.sin(a)*.72,11.4+math.cos(a)*.72,1.635),(0,0,-a),col=IRON,bev=0,sub=0) for a in np.linspace(0,2*pi,13)[:-1]]
    cupola(p,0,12.5,-5.6,2.0)
    # wings
    for sx in(-1,1):
        x=sx*(W/2+4.6);base(p,9.4,8.2,x,-5.0,.65,STONE,FLAG);room(p,9.2,8.,3.9,x,-5.,.6)
        with at(p,x,0,-5.):hip(p,9.2,8.,4.55,2.5,.5,SLATE)
        for i in range(4):window(p,x-3.4+i*2.27,1.0,-.98,1.45,2.5,0,2,4,trim=WHITE,lit=.6,arch=True)
        for i in range(3):window(p,x+sx*4.6,1.0,-2.6-i*2.4,1.4,2.5,sx*pi/2,2,4,trim=WHITE,lit=.6)
        cupola(p,x,6.9,-5.,.85);p.box(9.6,.6,2.4,(x,.28,.3),col=STONE,layer=FLAG,bev=.02,sub=2.);xrail(p,x-4.7,x+4.7,1.4,.58,.85);hedge(p,9.2,.6,.7,x,0,1.95,0,LEAF,5);flowers(p,9.,.55,x,0,2.6,['#f3ead8','#c43d4b','#e8b9c4','#8c6bb0'],64,6,.28)
        umbrella(p,x-2.4,.3,1.05,2.3,.58);table(p,x-2.4,.3,.4,.58);umbrella(p,x+2.4,.3,1.05,2.3,.58);table(p,x+2.4,.3,.4,.58)
    [lantern(p,sx*1.75,3.3,.12,.28) for sx in(-1,1)];[ball(p,.65,sx*5.0,.7,2.3) for sx in(-1,1)];[(p.box(.9,.7,.9,(sx*5.0,.35,3.7),col=WHITE,bev=.03),ball(p,.5,sx*5.0,1.05,3.7),ball(p,.34,sx*5.0,1.75,3.7)) for sx in(-1,1)]
@prop
def proshop(p): # brick and bay-window shop
    W=8.6;D=6.4;base(p,W+.2,D+.2,0,-3.2,.35,STONE,FLAG);p.box(W,3.3,D,(0,1.9,-3.2),col=BRK,layer=BRICK,bev=0,sub=1.5);p.box(W+.2,.42,D+.2,(0,3.18,-3.2),col=WHITE,bev=.02,sub=2.)
    with at(p,0,0,-3.2):gable(p,W,D,3.6,2.3,.45,GROOF,endcol=BRK,endlayer=BRICK)
    door(p,0,.3,.05,1.5,2.2,0,GREEN)
    for sx in(-1,1):
        x=sx*2.75;p.box(2.6,.6,.9,(x,.6,.35),col=GREEN,rough=.45,bev=.02);p.box(2.5,1.75,.82,(x,1.75,.32),col=GLASS,rough=.12,emit=.8,bev=0);[p.box(.07,1.8,.07,(x+q,1.75,.76),col=WHITE,bev=0,sub=0) for q in(-1.25,-.42,.42,1.25)];[p.box(.07,1.8,.07,(x+q,1.75,-.0),col=WHITE,bev=0,sub=0) for q in(-1.25,1.25)];p.box(2.6,.06,.06,(x,1.2,.76),col=WHITE,bev=0);p.box(2.7,.16,1.0,(x,2.68,.36),col=WHITE,bev=.02)
        for i,c in enumerate((GREEN,CREAM,OX,NAVY)):p.box(.36,.5,.12,(x-.84+i*.56,1.55,.62),col=c,bev=.03,sub=0);p.cyl(.05,.05,.1,(x-.84+i*.56,1.88,.62),seg=6,col='#d8b48c')
        awning(p,x,3.18,.10,2.9,1.45,.45)
    [window(p,sx*W/2,1.1,-3.2,1.6,1.6,sx*pi/2,3,3,GREEN) for sx in(-1,1)];p.box(4.2,.62,.08,(0,3.66,.60),col=GREEN,rough=.45,bev=.02);p.box(4.3,.72,.05,(0,3.66,.58),col=BRASS,metal=.7,rough=.35,bev=.02);cupola(p,0,5.75,-3.2,.9);bag(p,-1.15,.7,0,GREEN,.1);bag(p,1.15,.7,.3,OX,.1);bag(p,1.5,.9,-.3,NAVY,.1)
@prop
def snack(p): # snack bar with a striped awning and stools
    p.box(6.4,.14,5.2,(0,.0,.2),col='#fff',layer=PAVE,bev=.02) if False else p.box(6.4,.14,5.2,(0,.0,.2),col='#a06a52',layer=PAVE,bev=.02,sub=2.)
    W=5.;D=2.8;p.box(W,2.6,D,(0,1.4,-1.1),col=WHITE,layer=SIDING,bev=0,sub=1.4);p.box(W+.1,.85,D+.1,(0,.5,-1.1),col=GREEN,layer=SIDING,bev=0,sub=1.4)
    p.box(3.9,1.25,.06,(0,1.75,.31),col='#2a221a',rough=.6,emit=.0,bev=0);p.box(3.7,.5,.03,(0,2.05,.33),col='#fff2d0',emit=.75,bev=0);[p.box(.035,1.25,.05,(x,1.75,.35),col=WHITE,bev=0,sub=0) for x in(-1.95,-.65,.65,1.95)];p.box(4.2,.08,.62,(0,1.12,.55),col=WOOD,layer=TIMBER,turn=True,bev=.02)
    with at(p,0,0,-1.1):hip(p,W,D,2.7,1.15,.4,GROOF)
    awning(p,0,2.62,.36,4.7,1.25,.5,OX,CREAM);cupola(p,0,3.65,-1.1,.6,GREEN,False)
    for x in(-1.5,-.5,.5,1.5):p.cyl(.18,.18,.06,(x,.74,1.25),seg=12,col=OX,rough=.6);p.cyl(.025,.025,.66,(x,.4,1.25),seg=6,col=BRASS,metal=.8,rough=.3);p.cyl(.16,.18,.04,(x,.09,1.25),seg=12,col=BRASS,metal=.8,rough=.3)
    p.box(.32,.4,.3,(-1.6,1.36,.5),col='#c33f2d',bev=.03);p.lathe([(.08,0),(.09,.3),(.02,.38)],8,(-1.0,1.16,.5),col='#d8b23a');p.lathe([(.08,0),(.09,.3),(.02,.38)],8,(-.78,1.16,.5),col='#b5352c');p.box(.5,.34,.34,(1.4,1.33,.5),col='#cfe0d6',rough=.1,bev=.02)
    p.box(.72,1.1,.05,(-2.75,.75,1.6),(-.16,.35,0),col=DARK,layer=TIMBER,bev=.01);p.box(.6,.9,.02,(-2.74,.78,1.64),(-.16,.35,0),col='#22302a',bev=0)
@prop
def grill(p): # the Grill Room, with a tall chimney and folding doors
    W=13.;D=8.;base(p,W+.2,D+.2,0,-4.2,.45,STONE,FLAG);room(p,W,D,3.5,0,-4.2,.4)
    with at(p,0,0,-4.2):gable(p,W,D,3.95,3.0,.5,SLATE)
    with at(p,0,0,-1.6,pi/2):gable(p,5.2,5.6,3.95,2.2,.4,SLATE,ends=False)
    p.box(5.6,3.5,.6,(0,2.15,.1),col=BRK,layer=BRICK,bev=0,sub=1.4);p.extrude([(-2.8,0),(2.8,0),(0,2.16)],.3,(0,3.9,.25),col=BRK,layer=BRICK);p.cyl(.5,.5,.1,(0,4.85,.42),(pi/2,0,0),seg=22,col=GREEN,rough=.4);p.tube([(math.cos(a)*.52,4.85+math.sin(a)*.52,.46) for a in np.linspace(0,2*pi,23)[:-1]],.04,5,closed=True,col=BRASS,metal=.8,rough=.3)
    door(p,0,.42,.44,2.1,2.4,0,OX)
    for sx in(-1,1):[window(p,sx*(3.75+i*1.55),.62,-.16,1.3,2.2,0,2,4,lit=.7) for i in(0,1)];awning(p,sx*4.55,3.2,-.14,3.5,1.3,.45,GREEN,CREAM);[window(p,sx*W/2,1.1,-2.6-i*2.6,1.3,1.7,sx*pi/2,2,3,GREEN) for i in(0,1)]
    chimney(p,4.6,4.6,-5.8,4.2,1.4,1.0);chimney(p,-4.6,5.0,-5.2,2.6,.9,.8);cupola(p,-2.,6.75,-4.2,1.0);[lantern(p,sx*1.6,2.6,.5,.22) for sx in(-1,1)];[(p.box(.7,.6,.7,(sx*1.75,.32,1.0),col=GREEN,bev=.03),ball(p,.42,sx*1.75,.85,1.0)) for sx in(-1,1)]
@prop
def patio(p): # stone terrace for the grill, 13 x 7
    p.box(13.,.16,7.,(0,.0,3.5),col=STONE,layer=FLAG,bev=.02,sub=2.)
    for sx in(-1,1):hedge(p,.55,.7,6.4,sx*6.2,.05,3.5,0,LEAF,3)
    for x,z in((-4.1,1.9),(4.1,1.9),(-4.1,5.1),(4.1,5.1),(0,5.3)):
        table(p,x,z,.5,.08,WHITE);umbrella(p,x,z,1.4,2.5,.08)
        for k in range(4):a=k*pi/2+.5;chair(p,x+math.sin(a)*.85,z+math.cos(a)*.85,a+pi,.08,WHITE,GREEN)
        p.cyl(.04,.05,.12,(x+.1,.9,z+.12),seg=8,col='#e8b64c',rough=.2);p.cyl(.1,.1,.02,(x-.18,.85,z-.1),seg=10,col=WHITE)
@prop
def firepit(p):
    p.cyl(1.9,1.9,.06,(0,.03,0),seg=26,col='#a06a52',layer=PAVE);p.lathe([(.55,.05),(.62,.05),(.62,.5),(.66,.52),(.66,.58),(.42,.58),(.42,.4),(0,.4)],18,col=STONE,layer=FLAG)
    for i in range(5):a=i*1.26;p.rod((math.cos(a)*.3,.44,math.sin(a)*.3),(-math.cos(a+.5)*.05,.62,-math.sin(a+.5)*.05),.05,seg=6,col='#3a2a1e')
    for i in range(6):a=i*1.05;p.lathe([(.09,0),(.11,.1),(.04,.32),(0,.42)],6,(math.cos(a)*.14,.5,math.sin(a)*.14),(math.sin(a)*.2,0,-math.cos(a)*.2),col=['#ff9a2e','#ffc04a'][i%2],emit=1.)
    for i in range(4):
        a=i*pi/2+.8
        with at(p,math.sin(a)*1.4,.05,math.cos(a)*1.4,a+pi):p.box(.75,.1,.65,(0,.36,0),col=GREEN,bev=.04);p.box(.75,.5,.1,(0,.62,-.32),(-.25,0,0),col=GREEN,bev=.04);[p.box(.07,.55,.65,(sx*.39,.32,-.02),col=WHITE,bev=.01) for sx in(-1,1)]
@prop
def barpav(p): # outdoor bar pavilion
    p.box(6.8,.14,6.8,(0,.0,0),col=STONE,layer=FLAG,bev=.02,sub=2.);[column(p,sx*2.8,sz*2.8,2.8,.15,.06) for sx in(-1,1) for sz in(-1,1)];p.box(6.,.3,6.,(0,2.95,0),col=WHITE,bev=.02,sub=2.);hip(p,6.,6.,3.1,2.1,.4,GREEN,rough=.45);cupola(p,0,5.0,0,.8)
    for i in range(4):
        with at(p,0,0,0,i*pi/2):p.box(3.3,1.05,.4,(0,.58,1.5),col=DARK,layer=TIMBER,rough=.5,bev=.02);p.box(3.8,.07,.68,(0,1.13,1.58),col='#7a4a30',layer=TIMBER,turn=True,rough=.35,bev=.02);p.rod((-1.6,.25,1.78),(1.6,.25,1.78),.025,seg=6,col=BRASS,metal=.85,rough=.3);[(p.cyl(.17,.17,.06,(x,.78,2.2),seg=12,col=OX,rough=.6),p.cyl(.025,.025,.7,(x,.42,2.2),seg=6,col=BRASS,metal=.8,rough=.3)) for x in(-1.1,0,1.1)];[p.lathe([(.045,0),(.05,.2),(.02,.27),(.02,.33)],7,(-.9+k*.3,1.17,1.5),col=['#8a3b1c','#d8b23a','#2f5d3a','#c9d4c4'][k%4],rough=.15) for k in range(7)]
    p.box(.9,1.6,.9,(0,.85,0),col=DARK,layer=TIMBER,rough=.5,bev=.02);[p.box(.95,.04,.95,(0,.5+k*.4,0),col=BRASS,metal=.7,rough=.3,bev=0) for k in range(4)];[lantern(p,sx*1.7,2.5,sz*1.7,.2) for sx in(-1,1) for sz in(-1,1)]
@prop
def vend(p): # pair of vending machines under a little roof
    p.box(2.6,.1,1.6,(0,.02,.1),col='#a59e8f',layer=CONC,bev=.02)
    for x,c,g in((-.55,GREEN,'#cfe8d4'),(.55,OX,'#f3d9c0')):
        p.box(.98,1.85,.8,(x,1.0,0),col=c,rough=.35,bev=.04);p.box(.6,1.3,.02,(x-.13,1.2,.405),col=g,emit=.55,bev=0);p.box(.18,.4,.03,(x+.34,1.3,.405),col=IRON,bev=.01);p.box(.6,.18,.03,(x-.1,.36,.405),col=IRON,bev=.01)
        for r in range(4):p.box(.56,.02,.03,(x-.13,.66+r*.3,.42),col=IRON,bev=0,sub=0);[p.cyl(.045,.045,.15,(x-.35+q*.11,.77+r*.3,.42),seg=6,col=['#c33f2d','#e8b64c','#2f6b8a','#f5f1e4'][(q+r)%4]) for q in range(5)]
    [p.box(.09,2.35,.09,(sx*1.2,1.2,sz*.62),col=WHITE,bev=0,sub=0) for sx in(-1,1) for sz in(-1,1)];gable(p,2.4,1.24,2.4,.55,.2,GREEN,rough=.45,vent=False)
# ---------- gardens and grounds
@prop
def hedge2(p):hedge(p,2.,.75,.7,0,0,0,0,LEAF,1)
@prop
def bed(p): # flower bed, 2 m
    p.box(2.04,.12,.94,(0,.05,0),col=STONE,layer=CONC,bev=.02);flowers(p,1.9,.8,0,.06,0,['#f3ead8','#c43d4b','#e8b9c4','#e9c25a'],34,2,.3)
@prop
def bed2(p):
    p.box(2.04,.12,.94,(0,.05,0),col=STONE,layer=CONC,bev=.02);flowers(p,1.9,.8,0,.06,0,['#f7f2e6','#8c6bb0','#b79ad0','#d6637b'],36,7,.34)
@prop
def topiary(p):p.box(.8,.62,.8,(0,.33,0),col=WHITE,bev=.03);p.box(.88,.08,.88,(0,.64,0),col=WHITE,bev=.02);ball(p,.46,0,1.05,0);p.cyl(.04,.04,.5,(0,1.4,0),seg=6,col=DARK);ball(p,.34,0,1.78,0);ball(p,.2,0,2.24,0)
@prop
def fountain(p):
    p.cyl(3.6,3.6,.08,(0,.03,0),seg=40,col='#a06a52',layer=PAVE);p.lathe([(2.2,.05),(2.3,.1),(2.3,.5),(2.4,.55),(2.4,.66),(2.0,.66),(2.0,.4)],36,col=STONE,layer=CONC);p.cyl(2.02,2.02,.02,(0,.50,0),seg=30,col='#5f97a8',rough=.08);p.lathe([(.4,.4),(.32,.6),(.2,.8),(.24,1.2),(1.0,1.5),(1.05,1.58),(.98,1.58),(.3,1.45)],24,col=STONE,layer=CONC);p.cyl(.96,.96,.02,(0,1.53,0),seg=22,col='#6fa6b5',rough=.08);p.lathe([(.16,1.5),(.12,1.9),(.44,2.08),(.46,2.14),(.4,2.14),(.1,2.06),(.08,2.4),(0,2.5)],18,col=STONE,layer=CONC)
@prop
def clock(p): # street clock
    p.lathe([(.32,0),(.34,.1),(.2,.3),(.12,.5),(.09,2.6),(.13,2.7),(.09,2.8)],14,col=GREEN,rough=.4,metal=.3);p.box(.2,.2,.2,(0,2.86,0),col=GREEN,rough=.4)
    for z in(-1,1):p.cyl(.44,.44,.04,(0,3.35,z*.13),(pi/2,0,0),seg=26,col='#fbf6e6',emit=.7);p.box(.03,.3,.01,(0,3.46,z*.16),col=IRON,bev=0);p.box(.035,.2,.01,(.07,3.30,z*.16),(0,0,1.1),col=IRON,bev=0)
    p.cyl(.52,.52,.24,(0,3.35,0),(pi/2,0,0),seg=26,cap=False,col=GREEN,rough=.4,metal=.3);p.tube([(math.cos(a)*.5,3.35+math.sin(a)*.5,.13) for a in np.linspace(0,2*pi,27)[:-1]],.03,5,closed=True,col=BRASS,metal=.85,rough=.3);p.lathe([(.14,3.85),(.08,3.95),(.1,4.05),(0,4.25)],10,col=BRASS,metal=.85,rough=.3)
@prop
def pole(p):p.lathe([(.7,0),(.7,.25),(.5,.3),(.5,.5),(.14,.55)],20,col=STONE,layer=CONC);p.cyl(.05,.09,10.5,(0,5.6,0),seg=9,col=WHITE);p.sph(.14,(0,10.95,0),seg=10,ring=6,col=BRASS,metal=.85,rough=.25);p.rod((-1.1,8.2,0),(1.1,8.2,0),.04,seg=6,col=WHITE)
@prop
def bench(p):
    for i in range(4):p.box(1.7,.035,.10,(0,.46,-.05-i*.125+.2),col=WOOD,layer=TIMBER,turn=True,bev=.008,sub=0)
    for i in range(3):p.box(1.7,.09,.03,(0,.62+i*.13,-.27-i*.03),col=WOOD,layer=TIMBER,turn=True,bev=.008,sub=0)
    for sx in(-1,1):p.tube([(sx*.72,0,.2),(sx*.72,.43,.2),(sx*.72,.43,-.22),(sx*.72,.92,-.36)],.028,5,col=GREEN,rough=.4);p.rod((sx*.72,0,-.32),(sx*.72,.43,-.22),.028,seg=5,col=GREEN)
@prop
def lamp(p):p.lathe([(.2,0),(.2,.1),(.1,.24),(.055,.5),(.05,2.9),(.09,3.0),(.05,3.05)],10,col=GREEN,rough=.4,metal=.3);lantern(p,0,3.32,0,.28);p.rod((-.28,2.86,0),(.28,2.86,0),.02,seg=5,col=GREEN)
@prop
def bagrack(p):
    p.box(2.2,.08,.5,(0,.10,0),col=GREEN,rough=.45,bev=.02);p.rod((-1.05,.78,-.15),(1.05,.78,-.15),.035,seg=6,col=BRASS,metal=.8,rough=.3);[p.box(.09,.9,.09,(sx*1.05,.5,-.15),col=GREEN,rough=.45,bev=.01) for sx in(-1,1)];[bag(p,-.8+i*.4,.0,.1*i,c,.12,.1) for i,c in enumerate((GREEN,OX,NAVY,'#e8e0cc',IRON))]
@prop
def gate(p): # entrance: brick piers, iron arch, brass lanterns. opening 7 m
    for sx in(-1,1):
        x=sx*4.;p.box(1.1,2.5,1.1,(x,1.25,0),col=BRK,layer=BRICK,bev=0,sub=1.2);p.box(1.36,.18,1.36,(x,2.58,0),col=STONE,layer=CONC,bev=.03);p.box(1.2,.3,1.2,(x,.15,0),col=STONE,layer=CONC,bev=.02);lantern(p,x,3.05,0,.42)
        p.box(3.2,1.1,.42,(sx*6.1,.55,0),col=BRK,layer=BRICK,bev=0,sub=1.4);p.box(3.3,.12,.56,(sx*6.1,1.14,0),col=STONE,layer=CONC,bev=.02);p.box(.7,1.5,.7,(sx*7.9,.75,0),col=BRK,layer=BRICK,bev=0);p.box(.86,.14,.86,(sx*7.9,1.56,0),col=STONE,layer=CONC,bev=.03);p.sph(.26,(sx*7.9,1.86,0),seg=14,ring=9,col=STONE,layer=CONC);flowers(p,3.2,.7,sx*6.1,0,.75,['#f3ead8','#c43d4b','#e8b9c4'],40,int(8+sx),.32)
    pts=[(math.cos(a)*3.5,2.7+math.sin(a)*1.55,0) for a in np.linspace(0,pi,19)];p.tube(pts,.05,6,col=IRON);pts=[(math.cos(a)*3.5,2.7+math.sin(a)*2.05,0) for a in np.linspace(0,pi,19)];p.tube(pts,.05,6,col=IRON);p.box(4.2,.72,.08,(0,4.35,0),col=GREEN,rough=.45,bev=.03);p.box(4.34,.86,.05,(0,4.35,0),col=BRASS,metal=.75,rough=.35,bev=.03)
@prop
def signpost(p): # small painted club sign at the road before the gate is bought
    [p.box(.14,2.1,.14,(sx*1.2,1.05,0),col=WHITE,bev=.012,sub=0) for sx in(-1,1)];[p.sph(.09,(sx*1.2,2.16,0),seg=8,ring=5,col=WHITE) for sx in(-1,1)];p.box(2.26,1.0,.08,(0,1.4,0),col=GREEN,rough=.5,bev=.02);p.box(2.3,1.06,.04,(0,1.4,0),col='#d9cfb2',bev=.02)
@prop
def tent(p): # event marquee 8 x 5 with scalloped edge
    W,D=8.,5.;[p.cyl(.05,.05,2.5,(sx*(W/2-.1),1.25,sz*(D/2-.1)),seg=7,col=WHITE) for sx in(-1,0,1) for sz in(-1,1)]
    n=16;[ (lambda a,b,c:[p.sheet([(a,2.5,sz*D/2),(b,2.5,sz*D/2),(b,4.1,0),(a,4.1,0)][::sz],col=c,rough=.95) or p.sheet([(a,2.5,sz*D/2),(b,2.5,sz*D/2),(b,4.1,0),(a,4.1,0)][::-sz],col=tint(c,.6),rough=.95) or p.sheet([(a,2.12,sz*D/2),((a+b)/2,2.02,sz*D/2),(b,2.12,sz*D/2),(b,2.5,sz*D/2),(a,2.5,sz*D/2)],double=True,col=c,rough=.95) for sz in(-1,1)])(-W/2+W*i/n,-W/2+W*(i+1)/n,GREEN if i%2==0 else CREAM) for i in range(n)]
    for sx in(-1,1):p.sheet([(sx*W/2,2.5,-D/2),(sx*W/2,2.5,D/2),(sx*W/2,4.1,0)],double=True,col=CREAM,rough=.95);p.sheet([(sx*W/2,2.12,-D/2),(sx*W/2,2.12,D/2),(sx*W/2,2.5,D/2),(sx*W/2,2.5,-D/2)],double=True,col=GREEN,rough=.95);p.cyl(.03,.03,.9,(sx*W/2,4.5,0),seg=6,col=BRASS,metal=.8,rough=.3);p.sheet([(sx*W/2,4.9,0),(sx*W/2+.6,4.75,0),(sx*W/2,4.6,0)],double=True,col=OX)
    for x in(-2.4,0,2.4):p.box(1.9,.05,.8,(x,.78,0),col='#fbf7ea',bev=.01);p.box(1.92,.6,.82,(x,.5,0),col='#fbf7ea',bev=.03);[chair(p,x+q,s_*.75,pi if s_>0 else 0,0,WHITE,GREEN) for q in(-.5,.5) for s_ in(-1,1)];flowers(p,.3,.3,x,.8,0,['#d6637b','#f3ead8'],8,3,.2)
@prop
def balloons(p): # party cluster on a weighted ribbon
    r=np.random.default_rng(4);C=['#1d4a35','#efe6cf','#c29a52','#c43d4b','#e8b9c4','#22324e'];p.cyl(.14,.18,.2,(0,.1,0),seg=10,col=BRASS,metal=.7,rough=.3)
    for i in range(11):a=i*2.4;q=.18+.10*(i%4);c=(math.cos(a)*q*1.5,2.1+.22*(i%5)+.1*r.random(),math.sin(a)*q*1.5);p.rod((0,.2,0),(c[0],c[1]-.24,c[2]),.006,seg=3,col='#e8e0cc');p.sph(.22,c,seg=10,ring=7,sc=(1,1.18,1),col=C[i%6],rough=.25)
@prop
def stage(p): # prize table and backdrop
    p.box(5.,.3,3.,(0,.13,0),col=WOOD,layer=DECK,bev=.02);[p.box(.12,3.,.12,(sx*2.3,1.6,-1.3),col=WHITE,bev=.01) for sx in(-1,1)];p.box(4.6,1.7,.08,(0,2.1,-1.3),col=GREEN,rough=.6,bev=.02);p.box(4.4,1.5,.03,(0,2.1,-1.25),col=CREAM,bev=.02);p.box(1.9,.8,.8,(0,.7,-.2),col='#fbf7ea',bev=.03);[p.lathe([(.12,0),(.13,.06),(.04,.12),(.04,.22),(.16,.4),(.17,.5)],12,(x,1.1,-.2),col=BRASS if x==0 else '#c9ccce',metal=.9,rough=.2) for x in(-.5,0,.5)]
# ---------- vehicles; every car faces +z
def car(p,L,W,H,col,cab,roofcol=None,bed=False,wagon=False,open_=False):
    # body as stacked rounded slabs, glasshouse as a tapered loft
    y=.34;p.box(W,.46,L,(0,y+.23,0),col=col,rough=.28,metal=.15,bev=.13,sub=0);p.box(W*.97,.2,L*.96,(0,y+.52,0),col=col,rough=.28,metal=.15,bev=.09,sub=0);p.box(W+.03,.14,L*.98,(0,y+.02,0),col=RUB,bev=.03,sub=0)
    z0,z1,t0,t1=cab;h0=y+.6;h1=H;w0,w1=W*.46,W*.36
    def ring(z,w,h):return [(-w,h,z),(w,h,z)]
    q=[(-w0,h0,z0),(w0,h0,z0),(w0,h0,z1),(-w0,h0,z1)];r=[(-w1,h1,t0),(w1,h1,t0),(w1,h1,t1),(-w1,h1,t1)]
    if not open_:
        for i in range(4):a,b=q[i],q[(i+1)%4];c,d=r[(i+1)%4],r[i];p.sheet([b,a,d,c],col='#121a1e',rough=.08,emit=.0);p.rod(q[i],r[i],.045,seg=5,col=roofcol or col,rough=.3)
        p.box(w1*2+.1,.07,t1-t0+.1,(0,h1,(t0+t1)/2),col=roofcol or col,rough=.28,metal=.15,bev=.03,sub=0)
    else:
        p.sheet([(-w0,h0,z1),(w0,h0,z1),(w1,h1,z1-.35),(-w1,h1,z1-.35)],double=True,col='#2a3a40',rough=.08);p.box(W*.8,.1,1.5,(0,h0-.08,(z0+z1)/2-.2),col='#7a4a30',bev=.03);[p.box(.5,.5,.18,(sx*.4,h0+.12,(z0+z1)/2-.7),col='#8a5a3a',bev=.06) for sx in(-1,1)]
    if bed:p.box(W*.84,.05,L*.33,(0,y+.63,-L*.31),col=RUB,bev=0);[p.box(.08,.22,L*.36,(sx*W*.45,y+.68,-L*.31),col=col,rough=.3,bev=.02,sub=0) for sx in(-1,1)];p.box(W*.9,.22,.08,(0,y+.68,-L*.485),col=col,rough=.3,bev=.02,sub=0)
    for sx in(-1,1):
        for z in(L*.31,-L*.31):wheel(p,sx*(W/2-.06),.33,z,.33,.2,'#c9ccce')
        p.box(.34,.12,.05,(sx*W*.34,y+.42,L/2+.005),col='#fff6dc',emit=.35,bev=.02,sub=0);p.box(.34,.1,.05,(sx*W*.34,y+.46,-L/2-.005),col='#b52a22',emit=.35,bev=.02,sub=0);p.box(.1,.12,.16,(sx*(W/2+.05),h0+.12,z1-.12),col=col,rough=.3,bev=.03,sub=0)
    p.box(W*.5,.16,.04,(0,y+.24,L/2+.01),col=IRON,rough=.4,bev=.01,sub=0)
@prop
def car0(p):car(p,4.5,1.8,1.45,'#ffffff',(-1.75,.95,-1.05,.25))
@prop
def car1(p):car(p,4.7,1.95,1.75,'#ffffff',(-2.2,.95,-2.0,.35))
@prop
def car2(p):car(p,5.4,1.98,1.8,'#ffffff',(-.6,1.3,-.45,.7),bed=True)
@prop
def car3(p):car(p,4.4,1.85,1.28,'#ffffff',(-1.3,.75,-.7,.1),open_=True)
def cart(p,body,seat,roof,trim=IRON,lux=0):
    for sx in(-1,1):wheel(p,sx*.50,.22,.78,.22,.15,'#d9d6cb' if not lux else BRASS);wheel(p,sx*.50,.22,-.72,.22,.15,'#d9d6cb' if not lux else BRASS)
    p.box(1.02,.12,2.1,(0,.32,.02),col=IRON,bev=.03);p.box(1.14,.34,.58,(0,.52,.86),(-.18,0,0),col=body,rough=.25,metal=.1*lux,bev=.10,sub=0);p.box(1.06,.32,.06,(0,.78,.60),(.2,0,0),col=IRON,bev=.03,sub=0);p.box(1.14,.38,.9,(0,.52,-.62),col=body,rough=.25,metal=.1*lux,bev=.09,sub=0);p.box(1.02,.13,.48,(0,.78,-.20),col=seat,rough=.6,bev=.05,sub=0);p.box(1.02,.42,.12,(0,1.05,-.48),(-.18,0,0),col=seat,rough=.6,bev=.05,sub=0)
    for sx in(-1,1):p.rod((sx*.52,.72,.66),(sx*.49,1.82,.38),.022,seg=5,col=trim);p.rod((sx*.52,.72,-.62),(sx*.49,1.82,-.66),.022,seg=5,col=trim);p.box(.16,.1,.03,(sx*.36,.6,1.13),(-.18,0,0),col='#fff6dc',emit=.6,bev=.01,sub=0)
    p.box(1.16,.07,1.62,(0,1.86,-.12),col=roof,rough=.3,bev=.035,sub=0);p.tube([(-.24+math.cos(a)*.15,.98+math.sin(a)*.12,.34-math.sin(a)*.08) for a in np.linspace(0,2*pi,11)[:-1]],.016,5,closed=True,col=RUB)
    p.box(.95,.06,.42,(0,.56,-1.12),col=IRON,bev=.01,sub=0);bag(p,-.24,-1.08,0,GREEN if not lux else OX,.56,.1);bag(p,.24,-1.08,.2,NAVY if not lux else GREEN,.56,.1)
@prop
def cart0(p):cart(p,'#e9e4d4','#c9bd9c','#e9e4d4') # used fleet
@prop
def cart1(p): # new lithium cart with a GPS screen
    cart(p,GREEN,'#e8dfc6',CREAM,WHITE);p.box(.3,.2,.03,(0,1.62,.36),(.2,0,0),col='#101513',bev=.01,sub=0);p.box(.26,.16,.01,(0,1.62,.342),(.2,0,0),col='#6fd39a',emit=.9,bev=0,sub=0)
@prop
def cart2(p): # president's cart: leather, brass, cooler
    cart(p,DEEP,'#8a4f33',CREAM,BRASS,1);p.box(1.22,.03,1.68,(0,1.83,-.12),col=BRASS,metal=.8,rough=.3,bev=.01,sub=0);p.box(.3,.2,.03,(0,1.62,.36),(.2,0,0),col='#101513',bev=.01,sub=0);p.box(.26,.16,.01,(0,1.62,.342),(.2,0,0),col='#6fd39a',emit=.9,bev=0,sub=0);p.box(.3,.26,.3,(-.66,.6,-.6),col=CREAM,bev=.03,sub=0);p.box(1.18,.05,.03,(0,.52,1.16),(-.18,0,0),col=BRASS,metal=.8,rough=.3,bev=.01,sub=0)
@prop
def pushcart(p):
    [wheel(p,x,.15,z,.15,.05,GREEN) for x,z in((-.3,-.1),(.3,-.1),(0,.55))];p.rod((-.28,.16,-.1),(0,.3,.1),.018,seg=5,col='#c9ccce',metal=.6,rough=.4);p.rod((.28,.16,-.1),(0,.3,.1),.018,seg=5,col='#c9ccce',metal=.6,rough=.4);p.rod((0,.16,.55),(0,.95,-.55),.022,seg=5,col='#c9ccce',metal=.6,rough=.4);p.rod((-.16,.97,-.57),(.16,.97,-.57),.022,seg=5,col=RUB);bag(p,0,.12,pi,OX,.2,-.5)
@prop
def bevcart(p): # drinks cart
    cart(p,OX,'#e8dfc6',CREAM,BRASS,1);p.box(1.2,.8,.9,(0,.98,-1.1),col=CREAM,rough=.4,bev=.05);p.box(1.24,.06,.94,(0,1.4,-1.1),col=OX,rough=.4,bev=.02);awning(p,.6,1.75,-1.1,.95,.5,.2,OX,CREAM,pi/2);[p.lathe([(.04,0),(.045,.18),(.018,.24),(.018,.3)],7,(-.45+k*.18,1.43,-.85),col=['#8a3b1c','#d8b23a','#2f5d3a'][k%3],rough=.15) for k in range(6)]
@prop
def cartbarn(p): # open-fronted cart barn, 12 x 6
    W=12.;D=6.;p.box(W+.4,.12,D+1.6,(0,.02,-2.6),col='#b9b2a2',layer=CONC,bev=.02,sub=2.);wall(p,W,2.6,0,.05,-D+.1,0,CREAM);wall(p,D,2.6,-W/2,.05,-D/2,-pi/2,CREAM);wall(p,D,2.6,W/2,.05,-D/2,pi/2,CREAM);wall(p,W-.3,2.6,0,.05,-D+.12,0,'#d9cba8',TIMBER)
    for i in range(5):post(p,-W/2+W*i/4,-.1,2.7,.2)
    p.box(W+.2,.36,.2,(0,2.42,-.1),col=WHITE,bev=.01,sub=2.)
    with at(p,0,0,-D/2):gable(p,W,D,2.85,2.0,.4,GROOF);cupola(p,0,4.7,0,.9)
    [window(p,sx*W/2,1.0,-D/2,1.3,1.2,sx*pi/2,2,2,GREEN) for sx in(-1,1)]
    for i in range(4):x=-W/2+W*(i+.5)/4;[p.rod((x+sx*1.1,2.55,-.1),(x+sx*1.42,2.1,-.1),.05,seg=5,col=WHITE) for sx in(-1,1)]
