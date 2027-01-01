# Trading spots that came later: the pop-up shop, the course snack hut, a display table and the fitting cart.
from arch import *
ALL={}
def prop(f):p=Prop(f.__name__);f(p);ALL[f.__name__]=p;return f
def shirt(p,x,y,z,c,ry=0,s=1.):   # folded polo with a collar
    with at(p,x,y,z,ry):p.box(.30*s,.07,.36*s,(0,.035,0),col=c,bev=.02,sub=0);p.box(.13*s,.03,.08*s,(0,.075,-.12*s),col=tint(c,.75),bev=.01,sub=0)
def cap(p,x,y,z,c,ry=0):
    with at(p,x,y,z,ry):p.sph(.10,(0,.02,0),seg=10,ring=6,sc=(1,.85,1.1),col=c,rough=.85);p.box(.16,.015,.12,(0,.02,.14),col=tint(c,.8),bev=.006,sub=0)
def sleeve(p,x,y,z,c):p.box(.34,.12,.24,(x,y+.06,z),col='#f5f1e4',bev=.01,sub=0);p.box(.345,.05,.245,(x,y+.06,z),col=c,bev=0,sub=0)
def rail_(p,x,z,cols,ry=0,w=1.5,y=.06):   # clothes rail
    with at(p,x,y,z,ry):
        for sx in(-1,1):p.rod((sx*w/2,.02,0),(sx*w/2,1.52,0),.022,seg=6,col=BRASS,metal=.8,rough=.3);p.rod((sx*w/2,.03,-.24),(sx*w/2,.03,.24),.022,seg=6,col=BRASS,metal=.8,rough=.3)
        p.rod((-w/2,1.52,0),(w/2,1.52,0),.022,seg=6,col=BRASS,metal=.8,rough=.3);n=len(cols)
        for i,c in enumerate(cols):q=-w/2+w*(i+.6)/(n+.2);p.box(.06,.62,.46,(q,1.12,0),col=c,bev=.025,sub=0);p.box(.05,.26,.66,(q,1.27,0),col=tint(c,.92),bev=.025,sub=0);p.rod((q,1.44,0),(q,1.54,0),.008,seg=4,col=IRON)
@prop
def popshop(p): # the pop-up: a canvas gazebo over trestle tables
    W=5.2;D=3.8;p.box(W+.9,.08,D+.9,(0,.0,0),col='#b39a7a',layer=DECK,bev=.015,sub=2.)
    for sx in(-1,1):
        for sz in(-1,1):post(p,sx*W/2,sz*D/2,2.5,.11,.04)
    n=12
    for i in range(n):   # striped roof, four falls
        a,b=-1+2*i/n,-1+2*(i+1)/n;c=GREEN if i%2==0 else CREAM
        for sz in(-1,1):
            w=W/2+.18;d=D/2+.18;t=.38;P=[(a*w,2.52,sz*d),(b*w,2.52,sz*d),(b*t,3.55,sz*.05),(a*t,3.55,sz*.05)];p.sheet(P[::sz],col=c,rough=.95);p.sheet(P[::-sz],col=tint(c,.6),rough=.95);p.sheet([(a*w,2.2,sz*d),((a+b)/2*w,2.10,sz*d),(b*w,2.2,sz*d),(b*w,2.52,sz*d),(a*w,2.52,sz*d)],double=True,col=c,rough=.95)
        for sx in(-1,1):
            w=W/2+.18;d=D/2+.18;P=[(sx*w,2.52,a*d),(sx*w,2.52,b*d),(sx*.38,3.55,b*.05),(sx*.38,3.55,a*.05)];p.sheet(P[::-sx],col=c,rough=.95);p.sheet(P[::sx],col=tint(c,.6),rough=.95);p.sheet([(sx*w,2.2,a*d),(sx*w,2.10,(a+b)/2*d),(sx*w,2.2,b*d),(sx*w,2.52,b*d),(sx*w,2.52,a*d)],double=True,col=c,rough=.95)
    p.box(.84,.10,.16,(0,3.58,0),col=WHITE,bev=.02,sub=0);p.cyl(.025,.03,.7,(0,3.95,0),seg=6,col=BRASS,metal=.8,rough=.3);p.sheet([(0,4.28,0),(.62,4.13,0),(0,3.98,0)],double=True,col=OX)
    # sign across the front, lettered by the game
    p.box(3.3,.62,.06,(0,2.86,D/2+.24),col=BRASS,metal=.7,rough=.35,bev=.015,sub=0);p.box(3.2,.52,.07,(0,2.86,D/2+.25),col=GREEN,rough=.45,bev=.015,sub=0);[p.box(.05,.34,.05,(sx*1.2,2.5,D/2+.22),col=WHITE,bev=0,sub=0) for sx in(-1,1)]
    # front table with a cloth: balls, gloves, caps
    p.box(3.4,.05,.95,(-.55,.86,1.15),col='#fbf7ea',bev=.01,sub=2.);p.box(3.42,.74,.97,(-.55,.46,1.15),col=GREEN,rough=.95,bev=.03,sub=2.);p.box(3.43,.10,.98,(-.55,.80,1.15),col=CREAM,rough=.95,bev=.02,sub=2.)
    for i,c in enumerate((OX,NAVY,BRASS,GREEN)):
        for j in range(3-(i%2)):sleeve(p,-1.9+i*.42,.89+j*.125,1.02,c)
    for i,c in enumerate(('#f5f1e4',NAVY,OX,GREEN)):cap(p,-.05+i*.30,.93,1.38 if i%2 else 1.30,c,.2*(i-1))
    for i,c in enumerate(('#f5f1e4','#d8ccb2',NAVY,'#f5f1e4')):shirt(p,-.02+i*.34,.89,.95,c)
    p.lathe([(.12,0),(.15,.24),(.155,.26)],10,(-2.05,.89,1.4),col='#c9a36a',layer=MESH);[p.sph(.04,(-2.05+math.cos(a)*q,1.16,1.4+math.sin(a)*q),seg=6,ring=4,col='#fdfdf8',rough=.4) for a,q in((0,0),(.3,.08),(1.6,.09),(2.9,.08),(4.2,.09),(5.4,.09))]
    # back rail, side shelves, bags and an umbrella stand
    rail_(p,-1.0,-1.25,[GREEN,'#f5f1e4',NAVY,OX,'#d8ccb2','#7f9bb0',GREEN,'#e8b9a0'],0,2.2);p.box(1.1,1.6,.42,(1.35,.86,-1.35),col=WOOD,layer=TIMBER,turn=True,bev=.015);p.box(1.0,.40,.06,(1.35,1.34,-1.12),col='#3a2a1e',bev=0,sub=0);p.box(1.0,.40,.06,(1.35,.82,-1.12),col='#3a2a1e',bev=0,sub=0)
    for y in(.62,1.14):[shirt(p,1.02+k*.33,y+.02,-1.12,c,0,.85) for k,c in enumerate((OX,'#f5f1e4',NAVY) if y<1 else ('#7f9bb0',GREEN,'#f5f1e4'))]
    bag(p,2.0,.55,-.5,OX,.05);bag(p,2.15,1.25,-.3,NAVY,.05);bag(p,1.62,1.55,.1,GREEN,.05);p.cyl(.16,.18,.5,(-2.2,.3,-.35),seg=10,col=IRON);[p.rod((-2.2,.2,-.35),(-2.2+dx,1.25,-.35+dz),.035,seg=6,col=c) for dx,dz,c in((.08,.02,OX),(-.06,.07,CREAM),(.0,-.08,GREEN))]
    # sandwich board
    for s in(-1,1):p.box(.62,.95,.04,(2.75,.50,2.2+s*.14),(-s*.15,-.0,0),col=DARK,layer=TIMBER,bev=.01,sub=0)
    p.box(.52,.80,.02,(2.75,.51,2.375),(-.15,0,0),col='#22302a',bev=0,sub=0);[p.box(w,.035,.01,(2.75,y,2.45-(y-.2)*.15),(-.15,0,0),col='#efe6cf',bev=0,sub=0) for y,w in((.75,.34),(.62,.24),(.49,.30),(.36,.20))]
    lantern(p,-1.3,2.2,0,.17);lantern(p,1.3,2.2,0,.17)
@prop
def snackhut(p): # the little hut by a green: hatch, awning, stools, one parasol
    p.box(5.4,.12,4.6,(.2,.0,.5),col='#cdbf9f',layer=FLAG,bev=.02,sub=2.);W=2.9;D=2.2;p.box(W,2.35,D,(0,1.22,-.7),col=CREAM,layer=SIDING,bev=0,sub=1.2);p.box(W+.08,.72,D+.08,(0,.42,-.7),col=GREEN,layer=SIDING,bev=0,sub=1.2);[p.box(.13,2.2,.13,(sx*W/2,1.13,-.7+sz*D/2),col=WHITE,bev=0,sub=0) for sx in(-1,1) for sz in(-1,1)]
    p.box(1.9,1.0,.05,(-.2,1.62,.42),col='#2a221a',bev=0,sub=0);p.box(1.8,.42,.03,(-.2,1.88,.44),col='#fff2d0',emit=.75,bev=0,sub=0);p.box(2.2,.07,.46,(-.2,1.10,.6),col=WOOD,layer=TIMBER,turn=True,bev=.015)
    with at(p,0,0,-.7):gable(p,W,D,2.42,.95,.4,GROOF)
    awning(p,-.2,2.36,.44,2.4,1.0,.42,OX,CREAM);p.box(.56,.34,.34,(-.8,1.30,.58),col='#cfe0d6',rough=.1,bev=.02,sub=0);[p.lathe([(.05,0),(.055,.2),(.02,.27),(.02,.33)],7,(-.25+k*.15,1.14,.66),col=c,rough=.2) for k,c in enumerate(('#8a3b1c','#d8b23a','#2f5d3a','#b5352c'))];p.lathe([(.09,0),(.10,.12),(.0,.14)],9,(.5,1.14,.62),col='#c9a36a')
    p.box(.52,.95,.62,(1.75,.53,-.5),col=OX,rough=.4,bev=.03,sub=0);p.box(.44,.66,.02,(1.75,.62,-.18),col='#cfe6ea',emit=.35,bev=0,sub=0)   # drinks cooler
    for x in(-.9,.5):p.cyl(.17,.17,.05,(x,.72,1.3),seg=11,col=GREEN,rough=.6);p.cyl(.022,.022,.64,(x,.4,1.3),seg=6,col=BRASS,metal=.8,rough=.3);p.cyl(.15,.17,.04,(x,.08,1.3),seg=11,col=BRASS,metal=.8,rough=.3)
    umbrella(p,2.05,1.75,1.15,2.35,.06,GREEN,CREAM);table(p,2.05,1.75,.42,.06);[chair(p,2.05+math.sin(a)*.75,1.75+math.cos(a)*.75,a+pi,.06) for a in(.5,2.6,4.7)];p.lathe([(.2,0),(.24,.5),(.25,.56)],9,(-1.95,.06,.75),col=GREEN,rough=.6);p.cyl(.26,.26,.05,(-1.95,.64,.75),seg=9,col=DEEP)
    flowers(p,1.0,.34,-.2,.06,.75,['#d6637b','#f3ead8','#e0b23f'],14,5,.3)
@prop
def display(p): # shop window table: shirts, shoes and a tall mirror
    p.box(1.5,.06,.8,(0,.74,0),col=WOOD,layer=TIMBER,turn=True,bev=.012);[p.box(.07,.72,.07,(sx*.68,.36,sz*.33),col=DARK,bev=.01,sub=0) for sx in(-1,1) for sz in(-1,1)];p.box(1.36,.04,.68,(0,.26,0),col=WOOD,layer=TIMBER,turn=True,bev=.01)
    for i,c in enumerate((NAVY,'#f5f1e4',OX,'#7f9bb0')):
        for j in range(3-i%2):shirt(p,-.54+i*.36,.77+j*.075,.12,tint(c,1-.05*j))
    [cap(p,-.5+i*.34,.79,-.25,c) for i,c in enumerate((GREEN,'#f5f1e4',NAVY,OX))]
    for i,c in enumerate(('#f5f1e4',DARK,'#f5f1e4')):[p.box(.09,.08,.28,(-.45+i*.42+sx*.06,.32,.1),col=c,bev=.03,sub=0) for sx in(-1,1)]
    p.cyl(.02,.02,1.45,(.0,1.4,-.5),seg=6,col=BRASS,metal=.8,rough=.3) if False else None
@prop
def fitcart(p): # the club fitter's cart: a wall of heads and shafts, a launch monitor on a tripod
    p.box(2.0,.12,.75,(0,.34,0),col=WOOD,layer=TIMBER,turn=True,bev=.015);[p.cyl(.16,.16,.08,(sx*.75,.17,sz*.30),(pi/2,0,0),seg=12,col=RUB,rough=.8) for sx in(-1,1) for sz in(-1,1)];p.box(2.0,1.75,.10,(0,1.28,-.28),col=GREEN,rough=.5,bev=.02);p.box(2.08,.10,.18,(0,2.18,-.28),col=WHITE,bev=.015,sub=0);p.box(1.96,.62,.42,(0,.70,-.02),col=CREAM,layer=SIDING,bev=.01)
    for i in range(12):x=-.88+i*.16;p.rod((x,1.06,-.17),(x,2.02,-.21),.012,seg=5,col='#c9ccce' if i%3 else '#2a2c2e',metal=.7,rough=.3);p.box(.10,.07,.07,(x+.02,1.08,-.14),col='#3a3d40' if i<5 else '#c9ccce',metal=.8,rough=.25,bev=.015,sub=0);p.rod((x,1.82,-.20),(x,2.04,-.213),.018,seg=5,col=[RUB,OX,NAVY][i%3])
    for i,c in enumerate((OX,NAVY,BRASS)):p.box(.26,.10,.2,(-.6+i*.32,1.06,.06),col=c,bev=.015,sub=0)
    p.box(.44,.30,.03,(.62,1.2,.06),(-.25,0,0),col='#10181a',emit=.0,bev=.01,sub=0);p.box(.40,.26,.01,(.62,1.2,.08),(-.25,0,0),col='#8fd0b0',emit=.55,bev=0,sub=0)
    for a in(0,2.1,4.2):p.rod((1.6,.95,.7),(1.6+math.cos(a)*.34,.0,.7+math.sin(a)*.34),.018,seg=5,col=IRON)
    p.box(.22,.30,.14,(1.6,1.08,.7),col=OX,rough=.35,bev=.03,sub=0);p.cyl(.05,.05,.03,(1.52,1.1,.7),(0,0,pi/2),seg=10,col='#10181a',rough=.1)
@prop
def carrybag(p): # what a caddie carries: one bag slung across the back, sized to a 1.75 m person at the origin
    p.M=rotm((-.35,0,1.05));p.off=np.array((.34,.86,-.20))
    p.lathe([(0,0),(.12,0),(.13,.06),(.115,.4),(.125,.62),(.14,.84),(.10,.86)],10,(0,0,0),col=GREEN,rough=.75);p.box(.16,.32,.09,(0,.36,-.12),col=tint(GREEN,1.3),bev=.02,sub=0);p.tube([(0,.76,.10),(0,.55,.30),(0,.22,.12)],.02,5,col=BRASS)
    for i in range(6):
        a=i*1.05;c=(math.cos(a)*.06,.8,math.sin(a)*.06);t=(math.cos(a)*.1,1.10+.05*(i%3),math.sin(a)*.09);p.rod(c,t,.009,seg=4,col='#c9ccce',metal=.8,rough=.3)
        if i<2:p.sph(.055,t,seg=7,ring=5,sc=(1.1,.8,1.3),col=[RUB,OX][i%2],rough=.4)
        else:p.box(.05,.07,.025,t,(0,a,0),col='#c9ccce',metal=.8,rough=.3,bev=0,sub=0)
    p.M=np.eye(3);p.off=np.zeros(3)
@prop
def charger(p): # EV post
    p.box(.34,1.25,.22,(0,.63,0),col=WHITE,rough=.35,bev=.05,sub=0);p.box(.26,.30,.02,(0,.98,-.115),col='#10181a',bev=0,sub=0);p.box(.20,.20,.01,(0,.98,-.128),col='#7fd6a4',emit=.8,bev=0,sub=0);p.box(.35,.07,.23,(0,1.24,0),col=GREEN,rough=.4,bev=.02,sub=0);p.tube([(.17,.85,-.02),(.32,.55,-.10),(.26,.22,-.16),(.10,.42,-.17)],.022,5,col=RUB)
def rope(p,x0,z0,x1,z1):
    p.tube([(x0+(x1-x0)*t,.86-.22*math.sin(pi*t),z0+(z1-z0)*t) for t in(0,.2,.4,.6,.8,1.)],.028,5,col=OX)
def stanchion(p,x,z):p.cyl(.15,.17,.04,(x,.03,z),seg=12,col=BRASS,metal=.8,rough=.3);p.cyl(.026,.026,.92,(x,.48,z),seg=7,col=BRASS,metal=.8,rough=.3);p.sph(.05,(x,.97,z),seg=8,ring=6,col=BRASS,metal=.8,rough=.3)
def podium(p,x,z):
    with at(p,x,0,z,pi):
        p.box(.95,1.05,.5,(0,.56,0),col=GREEN,rough=.45,bev=.03,sub=0);p.box(1.05,.06,.62,(0,1.12,0),(.12,0,0),col=WOOD,layer=TIMBER,turn=True,bev=.012);p.box(.6,.42,.02,(0,.62,.255),col=BRASS,metal=.7,rough=.35,bev=0,sub=0);p.box(.54,.36,.02,(0,.62,.265),col=CREAM,bev=0,sub=0)
        p.box(1.3,.9,.12,(0,1.65,-.62),col=WOOD,layer=TIMBER,turn=True,bev=.015);p.box(1.16,.76,.02,(0,1.65,-.555),col=DEEP,bev=0,sub=0);[p.box(.05,.09,.02,(-.48+i*.16,1.92-j*.24,-.54),col=BRASS,metal=.8,rough=.3,bev=0,sub=0) for i in range(7) for j in range(3)];[p.box(.07,1.9,.07,(sx*.6,.95,-.62),col=DARK,bev=.01,sub=0) for sx in(-1,1)]
@prop
def valet(p): # valet stand: podium, key board, parasol, brass and rope, a strip of carpet to the kerb
    p.box(2.2,.025,3.2,(0,.05,-1.0),col=OX,rough=1.,bev=0,sub=1.);[p.box(.06,.03,3.2,(sx*1.04,.052,-1.0),col=BRASS,rough=.6,bev=0,sub=0) for sx in(-1,1)]
    podium(p,3.1,-.6);umbrella(p,3.1,-.1,1.6,2.75,0,OX,CREAM)
    for sx in(-1,1):stanchion(p,sx*1.45,-2.3);stanchion(p,sx*1.45,-.4);rope(p,sx*1.45,-2.3,sx*1.45,-.4)
    for sx in(-1,1):p.lathe([(.26,0),(.34,.5),(.36,.56)],10,(sx*2.0-(.1 if sx>0 else 0),.02,-2.5),col=GREEN,rough=.5);ball(p,.42,sx*2.0-(.1 if sx>0 else 0),.95,-2.5)
@prop
def portico(p): # porte-cochere frame: white columns, brass lanterns, a glass canopy over the lay-by
    p.box(3.0,.025,3.4,(0,.05,-1.0),col=OX,rough=1.,bev=0,sub=1.);[p.box(.06,.03,3.4,(sx*1.42,.052,-1.0),col=BRASS,rough=.6,bev=0,sub=0) for sx in(-1,1)]
    X=6.0;Z0=-6.45;Z1=.2;Y=3.55
    for x in(-X,0,X):
        for z in(Z0,Z1):column(p,x,z,Y,.19);p.box(.62,.12,.62,(x,.06,z),col=STONE,bev=.02,sub=0)
    for z in(Z0,Z1):p.box(2*X+1.0,.42,.30,(0,Y+.21,z),col=WHITE,bev=.02,sub=2.);p.box(2*X+1.1,.07,.40,(0,Y+.44,z),col=GREEN,rough=.45,bev=.01,sub=2.)
    for x in(-X,-X/2,0,X/2,X):p.box(.16,.30,Z1-Z0,(x,Y+.24,(Z0+Z1)/2),col=WHITE,bev=0,sub=2.)
    m=(Z0+Z1)/2;D=(Z1-Z0)/2;L=math.hypot(D,1.1);a=math.atan2(1.1,D)
    for i in range(13):x=-X-.3+i*(2*X+.6)/12;w=.045;p.box(w,.07,L,(x,Y+1.0,m+D/2),(a,0,0),col=WHITE,bev=0,sub=0);p.box(w,.07,L,(x,Y+1.0,m-D/2),(-a,0,0),col=WHITE,bev=0,sub=0)
    p.box(2*X+.8,.12,.14,(0,Y+1.55,m),col=GREEN,rough=.4,bev=.02,sub=0)
    for x in(-X/2,X/2):lantern(p,x,Y-.25,m,.30);p.cyl(.02,.02,1.2,(x,Y+.65,m),seg=5,col=IRON)
    for x in(-X,0,X):lantern(p,x,2.35,Z1+.34,.17)
    podium(p,3.4,-.5)
    for sx in(-1,1):stanchion(p,sx*1.8,-2.3);stanchion(p,sx*1.8,-.6);rope(p,sx*1.8,-2.3,sx*1.8,-.6);p.lathe([(.26,0),(.34,.5),(.36,.56)],10,(sx*4.6,.02,-.3),col=GREEN,rough=.5);ball(p,.42,sx*4.6,.95,-.3)
@prop
def porticoglass(p):
    X=6.3;Z0=-6.45;Z1=.2;m=(Z0+Z1)/2;Y=3.62
    p.sheet([(-X,Y+.45,Z1),(X,Y+.45,Z1),(X,Y+1.53,m),(-X,Y+1.53,m)],col='#dcece6',rough=.1);p.sheet([(-X,Y+.45,Z0),(-X,Y+1.53,m),(X,Y+1.53,m),(X,Y+.45,Z0)],col='#dcece6',rough=.1)
