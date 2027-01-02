# Driving range models. One bay is 3 m wide, tee edge at z=0, golfers hit towards +z.
from arch import *
ALL={}
def prop(f):p=Prop(f.__name__);f(p);ALL[f.__name__]=p;return f
H=3.15
def spandrel(p,w,x=0): # the painted band that closes the side of a floor, front and back, from the lintel of one storey to the sill of the next
    for z,o in((.03,1),(-8.43,-1)):
        p.box(w,.70,.12,(x,3.70,z),col=WHITE,bev=0,sub=1.5,rough=.6);p.box(w,.30,.05,(x,3.70,z+o*.07),col=CREAM,layer=SIDING,bev=0,sub=1.5);p.box(w,.07,.20,(x,3.33,z+o*.02),col=WHITE,bev=.012,sub=1.5);p.box(w,.06,.22,(x,4.05,z+o*.03),col=BRASS,metal=.7,rough=.35,bev=0,sub=1.5)
        p.box(w,.02,.05,(x,3.285,z),col=WARM,emit=1.,bev=0,sub=0)
@prop
def baybase(p): # concrete tee line, one bay
    p.box(3.,.14,8.4,(0,.0,-4.2),col='#b9b2a2',layer=CONC,bev=0,sub=1.5);p.box(3.,.16,.12,(0,.0,-.02),col='#8f897c',layer=CONC,bev=0)
    p.box(3.,.02,.05,(0,.075,-2.75),col='#e8e0cb',bev=0)
@prop
def bayedge(p): # end curb
    p.box(.16,.24,8.5,(0,.02,-4.2),col='#a59e8f',layer=CONC,bev=.02)
def teeball(p,x=0,z=-1.1,y=.13):p.cyl(.011,.016,.05,(x,y,z),seg=6,col='#d97b3a');p.sph(.034,(x,y+.055,z),seg=9,ring=6,col='#fbfaf4',rough=.4)
@prop
def mat0(p): # worn, curling mat
    p.box(1.5,.05,1.5,(0,.095,-1.2),(0,.03,0),col='#5d6b45',layer=TURF,bev=.012,sub=.4);p.box(.42,.012,.6,(.1,.124,-1.05),(0,.2,0),col='#4a4e38',layer=TURF,bev=0);p.box(.2,.012,.32,(-.42,.124,-1.4),(0,.5,0),col='#54533f',layer=TURF,bev=0);p.box(1.56,.03,1.56,(0,.082,-1.2),(0,.03,0),col=RUB,bev=.01);teeball(p)
@prop
def mat1(p): # commercial turf mat
    p.box(1.62,.05,1.62,(0,.09,-1.2),col=RUB,bev=.012);p.box(1.5,.05,1.5,(0,.108,-1.2),col='#3f7a40',layer=TURF,bev=.01,sub=.5)
    for x in(-.5,.5):p.box(.028,.004,1.36,(x,.136,-1.2),col='#f4f1e4',bev=0)
    teeball(p,0,-1.1,.15)
@prop
def mat2(p): # dual surface: fairway and rough strips, brass number plate edge
    p.box(1.86,.06,1.74,(0,.09,-1.2),col='#20241f',bev=.015);p.box(1.06,.06,1.62,(.36,.112,-1.2),col='#3d7d45',layer=TURF,bev=.01,sub=.5);p.box(.34,.07,1.62,(-.36,.116,-1.2),col='#5d9449',layer=TURF,bev=.01,sub=.5);p.box(.30,.085,1.62,(-.71,.12,-1.2),col='#2f6236',layer=TURF,bev=.012,sub=.5)
    p.box(1.86,.02,.05,(0,.125,-.36),col=BRASS,metal=.8,rough=.3);teeball(p,-.36,-1.1,.16)
@prop
def mat3(p): # tour mat with automatic tee and ball hopper
    p.box(2.0,.08,1.84,(0,.095,-1.2),col='#1c211d',bev=.02);p.box(1.1,.07,1.7,(.38,.12,-1.2),col='#357a42',layer=TURF,bev=.01,sub=.5);p.box(.5,.08,1.7,(-.46,.124,-1.2),col='#4f9150',layer=TURF,bev=.01,sub=.5)
    p.cyl(.07,.07,.02,(-.36,.17,-1.1),seg=14,col=BRASS,metal=.8,rough=.3);teeball(p,-.36,-1.1,.19)
    p.box(.26,.42,.86,(-.94,.30,-1.05),col=GREEN,rough=.4,bev=.03);p.box(.20,.02,.60,(-.94,.52,-1.05),col='#fff',layer=BALLS,bev=0);p.box(.03,.05,.7,(-.80,.5,-1.05),col=BRASS,metal=.8,rough=.3);p.box(.012,.12,.2,(-.805,.32,-1.05),col='#bfe3c6',emit=.7,bev=0)
@prop
def tray(p): # wire ball basket on a little stand
    for a in range(3):t=a*2.1;p.rod((math.cos(t)*.16,.07,math.sin(t)*.16),(math.cos(t)*.1,.4,math.sin(t)*.1),.012,seg=4,col=IRON)
    p.lathe([(.12,.40),(.17,.62),(.175,.63),(.16,.63)],12,col='#2f6b48',rough=.4,metal=.3);p.lathe([(0,.60),(.10,.635),(.158,.6)],12,col='#fff',layer=BALLS)
@prop
def div0(p): # rope and steel stakes
    for z in(-.5,-2.4):p.cyl(.03,.03,.95,(0,.5,z),seg=8,col='#8d8f8c',metal=.6,rough=.5);p.cyl(.10,.12,.05,(0,.09,z),seg=10,col='#6f716e')
    p.tube([(0,.88,-.5),(0,.74,-.95),(0,.69,-1.45),(0,.74,-1.95),(0,.88,-2.4)],.018,5,col='#c9b98f',rough=1.)
@prop
def div1(p): # white painted fence with a planter
    for z in(-.35,-2.6):p.box(.12,1.15,.12,(0,.62,z),col=WHITE,bev=.012,sub=0);p.box(.17,.05,.17,(0,1.21,z),col=WHITE,bev=.012,sub=0);p.sph(.06,(0,1.28,z),seg=8,ring=5,col=WHITE)
    p.box(.07,.09,2.2,(0,1.05,-1.47),col=WHITE,bev=.012);p.box(.05,.07,2.2,(0,.22,-1.47),col=WHITE,bev=0)
    for i in range(10):p.box(.028,.78,.09,(0,.62,-.55-i*.205),col=WHITE,bev=0,sub=0)
    p.box(.34,.34,1.0,(0,.24,-3.3),col=GREEN,bev=.02);flowers(p,.3,.94,0,.38,-3.3,['#e9e2f0','#d6637b','#f3d7dc'],16,3,.2)
@prop
def div2(p): # mahogany and glass screen with brass caps
    p.box(.14,.5,2.35,(0,.32,-1.5),col=DARK,layer=TIMBER,rough=.6,bev=.015)
    for z in(-.9,-2.1):p.box(.16,.34,.95,(0,.33,z),col='#6b4a33',layer=TIMBER,rough=.5,bev=.02)
    p.box(.02,.62,2.2,(0,.88,-1.5),col='#9fb8ae',rough=.08,bev=0);p.box(.06,.05,2.35,(0,1.21,-1.5),col=BRASS,metal=.85,rough=.28)
    for z in(-.33,-2.67):p.box(.13,1.2,.13,(0,.66,z),col=DARK,layer=TIMBER,rough=.6,bev=.015);p.sph(.075,(0,1.33,z),seg=10,ring=7,col=BRASS,metal=.85,rough=.25)
    p.box(.4,.46,1.1,(0,.30,-3.35),col=DARK,layer=TIMBER,bev=.02);p.box(.42,.04,1.12,(0,.52,-3.35),col=BRASS,metal=.8,rough=.3);ball(p,.27,0,.72,-3.08,LEAF);ball(p,.27,0,.72,-3.62,LEAF)
@prop
def seat0(p): # plastic chair and a wire rack
    chair(p,.75,-3.9,0,.07,'#d9d5c8','#e4e0d2');p.box(.5,.03,.3,(-.7,.5,-4.0),col='#8d8f8c');[p.rod((-.7+sx*.2,.07,-4+sz*.11),(-.7+sx*.2,.5,-4+sz*.11),.012,seg=4,col='#8d8f8c') for sx in(-1,1) for sz in(-1,1)]
@prop
def seat1(p): # slatted bench, brass bag stand
    for i in range(4):p.box(1.6,.035,.10,(.1,.5,-3.75-i*.125),col=WOOD,layer=TIMBER,turn=True,bev=.008,sub=0)
    for i in range(3):p.box(1.6,.09,.03,(.1,.68+i*.13,-4.2-i*.03),col=WOOD,layer=TIMBER,turn=True,bev=.008,sub=0)
    for sx in(-1,1):p.tube([(.1+sx*.68,.07,-3.7),(.1+sx*.68,.47,-3.7),(.1+sx*.68,.47,-4.15),(.1+sx*.68,.95,-4.3)],.025,5,col=GREEN,rough=.4);p.rod((.1+sx*.68,.07,-4.24),(.1+sx*.68,.47,-4.15),.025,seg=5,col=GREEN)
    p.cyl(.24,.24,.03,(-1.05,.085,-3.8),seg=14,col=GREEN);p.rod((-1.05,.08,-3.95),(-1.05,.8,-3.95),.018,col=BRASS,metal=.8,rough=.3);bag(p,-1.05,-3.78,0,NAVY,.09,.08)
@prop
def seat2(p): # club lounge: buttoned leather sofa, rug, side table with a lamp
    p.box(2.5,.02,1.9,(0,.08,-4.1),col='#26543f',bev=0);p.box(2.3,.022,1.7,(0,.082,-4.1),col='#e4d7b8',bev=0);p.box(2.2,.024,1.6,(0,.084,-4.1),col='#2d5e47',bev=0)
    L='#6e3a26';W=1.7;x0=.25
    p.box(W,.24,.8,(x0,.27,-4.5),col=L,rough=.5,bev=.05);[p.box((W-.36)/2-.01,.16,.62,(x0+sx*(W-.36)/4,.44,-4.42),col='#7c4530',rough=.45,bev=.05) for sx in(-1,1)];p.box(W,.5,.18,(x0,.62,-4.86),col=L,rough=.5,bev=.06)
    for sx in(-1,1):p.box(.2,.34,.82,(x0+sx*(W/2-.08),.50,-4.5),col=L,rough=.5,bev=.05);p.cyl(.13,.13,.84,(x0+sx*(W/2-.08),.68,-4.5),(pi/2,0,0),seg=12,col=L,rough=.45)
    p.cyl(.11,.11,W-.1,(x0,.90,-4.88),(0,0,pi/2),seg=12,col=L,rough=.45)
    for i in range(7):
        for j in range(2):p.sph(.02,(x0-.66+i*.22,.62+j*.14,-4.765),seg=6,ring=4,col=BRASS,metal=.8,rough=.3)
    [p.box(.34,.3,.1,(x0+sx*.45,.62,-4.68),(-.25,0,0),col=c,bev=.04,sub=0) for sx,c in((-1,CREAM),(1,GREEN))]
    table(p,-1.02,-4.6,.26,.07,DARK,'#7a5338');p.cyl(.05,.08,.05,(-1.02,.86,-4.6),seg=10,col=BRASS,metal=.8,rough=.3);p.cyl(.015,.015,.28,(-1.02,1.0,-4.6),seg=6,col=BRASS,metal=.8,rough=.3);p.lathe([(.17,1.08),(.11,1.3),(.1,1.3)],14,(-1.02,0,-4.6),col='#ffefcf',emit=.9);bag(p,-1.05,-3.75,0,OX,.09,.05)
@prop
def frame(p): # posts and beams of the covered bays, one side
    for z in(-.42,-5.6,-8.1):p.box(.17,H-.1,.17,(0,H/2+.03,z),col=WHITE,bev=.015,sub=1.6);p.box(.28,.16,.28,(0,.15,z),col=WHITE,bev=.015,sub=0);p.box(.26,.08,.26,(0,H-.06,z),col=WHITE,bev=.012,sub=0)
    p.box(.16,.26,8.3,(0,H+.08,-4.2),col=WHITE,bev=.015,sub=1.6)
    for z,s_ in((-.42,-1),(-5.6,1),(-5.6,-1),(-8.1,1)):
        pts=[(0,H-.75,z+s_*.07),(0,H-.42,z+s_*.17),(0,H-.18,z+s_*.38),(0,H-.05,z+s_*.72)];p.tube(pts,.05,5,col=WHITE)
@prop
def roofu(p): # glasshouse roof: a slim painted frame, one 3 m unit. The panes are roofglass
    y=H+.22;a=math.atan2(1.33,4.65);L=math.hypot(1.33,4.65)
    for x in(-1.5,-.5,.5,1.5):
        w=.09 if abs(x)>1 else .05;p.box(w,.10,L,(x,y+.68,-1.975),(a,0,0),col=WHITE,bev=0,sub=0,rough=.5);p.box(w,.10,L,(x,y+.68,-6.6),(-a,0,0),col=WHITE,bev=0,sub=0,rough=.5)
    for t in(.36,.70):yy=y+.02+1.33*t;p.box(3.,.05,.06,(0,yy,.35-4.65*t),(a,0,0),col=WHITE,bev=0,sub=0,rough=.5);p.box(3.,.05,.06,(0,yy,-8.95+4.65*t),(-a,0,0),col=WHITE,bev=0,sub=0,rough=.5)
    p.box(3.,.16,.20,(0,y+1.36,-4.3),col=GREEN,bev=.03,rough=.4);p.box(3.,.05,.05,(0,y+1.47,-4.3),col=BRASS,metal=.7,rough=.35,bev=0,sub=0);p.box(3.,.24,.11,(0,y-.08,.35),col=GREEN,bev=.01,sub=1.5,rough=.45);p.box(3.,.24,.11,(0,y-.08,-8.90),col=GREEN,bev=.01,sub=1.5,rough=.45);p.box(3.,.022,.03,(0,y-.22,.30),col=WARM,emit=1.,bev=0)
    p.box(3.,.1,.12,(0,H+.05,-.42),col=WHITE,bev=0,sub=1.5)
    for z in(-1.6,-6.9):p.cyl(.02,.02,.5,(0,H+.35,z),seg=5,col=IRON);p.lathe([(.03,.26),(.16,.06),(.17,.04),(.0,.05)],10,(0,H-.02,z),col=GREEN,rough=.4);p.sph(.06,(0,H+.0,z),seg=7,ring=5,col=WARM,emit=1.)
@prop
def roofglass(p): # the panes of the roof above
    y=H+.22
    for z0,z1 in((.33,-4.25),(-8.88,-4.35)):p.sheet([(-1.5,y+.07,z0),(1.5,y+.07,z0),(1.5,y+1.38,z1),(-1.5,y+1.38,z1)][::1 if z0>z1 else -1],col='#dcece6',rough=.1)
@prop
def roofend(p): # gable end, at x=0 facing +x
    y=H+.22
    with at(p,0,0,-4.3,pi/2):p.extrude([(-4.5,y-.05),(4.55,y-.05),(0,y+1.30)],.12,(0,0,-.04),col=CREAM,layer=SIDING);p.cyl(.46,.46,.08,(0,y+.55,.05),(pi/2,0,0),seg=20,col=GREEN,rough=.4);p.tube([(math.cos(a)*.48,y+.55+math.sin(a)*.48,.09) for a in np.linspace(0,2*pi,21)[:-1]],.035,5,closed=True,col=BRASS,metal=.8,rough=.3)
    L=math.hypot(1.33,4.65);a=math.atan2(1.33,4.65)
    p.box(.10,.26,L+.1,(.12,y+.62,-1.975),(a,0,0),col=WHITE,bev=0);p.box(.10,.26,L+.1,(.12,y+.62,-6.6),(-a,0,0),col=WHITE,bev=0)
@prop
def heater(p): # brass radiant heater and ceiling fan, hung from the beam
    p.box(1.3,.10,.2,(0,H-.12,-2.6),(.5,0,0),col=IRON,rough=.4,metal=.5,bev=.02);p.box(1.16,.012,.12,(0,H-.18,-2.57),(.5,0,0),col='#ff9356',emit=.85,bev=0)
    p.cyl(.03,.03,.3,(0,H-.05,-4.3),seg=6,col=BRASS,metal=.8,rough=.3);p.cyl(.12,.10,.14,(0,H-.26,-4.3),seg=12,col=BRASS,metal=.8,rough=.3);[p.box(.14,.012,.62,(math.sin(i*pi/2)*.42,H-.27,-4.3+math.cos(i*pi/2)*.42),(.0,i*pi/2,.08),col=DARK,layer=TIMBER,bev=0) for i in range(4)]
@prop
def backwall(p): # panelled wall behind the walkway, one unit
    p.box(3.,.95,.16,(0,.52,-8.12),col=BRK,layer=BRICK,bev=0,sub=1.5);p.box(3.02,.07,.26,(0,1.03,-8.12),col=STONE,layer=CONC,bev=.01)
    p.box(3.,.07,.1,(0,2.0,-8.12),col=WHITE,bev=0)
@prop
def deck(p): # upper floor, one unit; its floor is at y=4.0
    p.box(3.,.16,8.4,(0,3.92,-4.2),col='#b9b2a2',layer=CONC,bev=0,sub=1.5);p.box(3.,.05,8.3,(0,3.81,-4.2),col=CREAM,layer=TIMBER,turn=True,bev=0,sub=1.5);p.box(.2,.5,8.2,(0,3.56,-4.2),col=WHITE,bev=0,sub=1.6)
    spandrel(p,3.)
@prop
def deckrail(p): # back railing upstairs, one unit
    xrail(p,-1.5,1.5,-8.25,4.0,1.0)
@prop
def stairs(p): # white stair tower at the end of the row, x from 0 to 3.4
    n=20
    for i in range(n):z=-7.4+i*.32;p.box(1.35,.07,.36,(.95,.2+i*.2,z),col=WOOD,layer=TIMBER,turn=True,bev=.01,sub=0)
    L=math.hypot(6.4,4.);a=math.atan2(4.,6.4)
    for x in(.24,1.66):p.box(.08,.3,L,(x,2.05,-4.4),(-a,0,0),col=WHITE,bev=0);p.box(.08,.08,L,(x,3.0,-4.4),(-a,0,0),col=WHITE,bev=0);[p.box(.04,.9,.04,(x,.72+i*.4,-7.2+i*.64),col=WHITE,bev=0,sub=0) for i in range(10)]
    p.box(1.9,.14,1.6,(.95,3.93,-.45),col=WOOD,layer=DECK,bev=0)
    for x,z in((.1,.3),(1.8,.3),(1.8,-1.2)):p.box(.14,4.9,.14,(x,2.45,z),col=WHITE,bev=0)
    xrail(p,.1,1.8,.32,4.0,1.)
    with at(p,1.82,0,-.45,pi/2):xrail(p,-.75,.75,0,4.0,1.)
@prop
def screen(p): # tracer screen on an arm, brass trim
    p.rod((1.15,H-.05,-.5),(1.15,H-.35,-.5),.03,col=IRON);p.box(.98,.60,.06,(1.0,2.5,-.52),(.12,-.25,0),col='#101513',rough=.3,bev=.02,sub=0);p.box(.9,.52,.01,(1.0-.008,2.5+.004,-.487),(.12,-.25,0),col='#2f8f62',emit=.95,bev=0,sub=0)
    p.box(.5,.06,.012,(.93,2.62,-.478),(.12,-.25,0),col='#fff3cf',emit=1.,bev=0,sub=0);p.box(.34,.05,.012,(.86,2.36,-.505),(.12,-.25,0),col='#f0c969',emit=1.,bev=0,sub=0)
@prop
def screenpost(p): # the same screen on its own post for open bays
    p.box(.09,2.3,.09,(1.2,1.2,-.5),col=GREEN,rough=.4,bev=.01,sub=0);p.box(.3,.06,.3,(1.2,.1,-.5),col=GREEN,rough=.4,bev=.01,sub=0);p.box(.98,.60,.06,(1.0,2.1,-.46),(0,-.25,0),col='#101513',rough=.3,bev=.02,sub=0);p.box(.9,.52,.01,(1.0-.008,2.1,-.426),(0,-.25,0),col='#2f8f62',emit=.95,bev=0,sub=0);p.box(.5,.06,.012,(.93,2.22,-.412),(0,-.25,0),col='#fff3cf',emit=1.,bev=0,sub=0);p.box(.34,.05,.012,(.86,1.96,-.40),(0,-.25,0),col='#f0c969',emit=1.,bev=0,sub=0)
@prop
def mast(p): # tracer camera mast
    p.cyl(.07,.10,6.4,(0,3.2,0),seg=10,col=GREEN,rough=.4,metal=.3);p.cyl(.24,.28,.2,(0,.1,0),seg=12,col='#a59e8f',layer=CONC);p.box(1.5,.09,.09,(0,6.3,0),col=GREEN,rough=.4)
    for x in(-.6,0,.6):p.box(.22,.2,.44,(x,6.5,.08),(.25,0,0),col=WHITE,rough=.4,bev=.04,sub=0);p.cyl(.075,.075,.06,(x,6.44,.32),(pi/2+.25,0,0),seg=12,col='#0c0e10',rough=.1)
@prop
def plate(p): # bay number: a small brass-edged tile on the pier at the side of the bay. Its face is at z=.305
    p.box(.25,.19,.03,(0,1.05,.285),col=GREEN,rough=.4,bev=.006,sub=0);p.box(.275,.215,.02,(0,1.05,.272),col=BRASS,metal=.8,rough=.35,bev=.006,sub=0)
@prop
def platepost(p): # where there is no pier yet
    p.box(.09,1.2,.09,(0,.6,.215),col=GREEN,rough=.45,bev=.01,sub=0);p.box(.16,.05,.16,(0,1.22,.215),col=BRASS,metal=.7,rough=.35,bev=.01,sub=0)
def pierone(p,top):
    h=3.30 if top else 3.935
    for z,o in((.13,1),(-8.53,-1)):
        p.box(.28,h,.26,(0,h/2,z),col=WHITE,bev=0,sub=2.,rough=.6);p.box(.15,2.3,.03,(0,1.85,z+o*.135),col=CREAM,bev=0,sub=0,rough=.7);p.box(.36,.10,.34,(0,3.33-(.06 if top else 0),z),col=WHITE,bev=.015,sub=0)
        if not top:p.box(.34,.05,.32,(0,4.02,z),col=BRASS,metal=.7,rough=.35,bev=0,sub=0)
        for s in(-1,1):p.extrude([(0,0),(0,-.62),(.07,-.58),(.16,-.36),(.34,-.12),(.52,-.05),(.52,0)][::-1] if s>0 else [(0,0),(0,-.62),(-.07,-.58),(-.16,-.36),(-.34,-.12),(-.52,-.05),(-.52,0)],.09,(s*.14,3.3-(.06 if top else 0),z-o*.06),col=WHITE)
    if not top:
        p.box(.16,.55,8.3,(0,3.55,-4.2),col=WHITE,bev=0,sub=1.6)
        for z in(-.42,-5.6):p.box(.17,.5,.17,(0,3.5,z),col=WHITE,bev=0,sub=0)
@prop
def pier(p):pierone(p,0) # one storey of the piers that run the full height of the building, front and back, and the beam between them
@prop
def piertop(p):pierone(p,1) # the same under a roof
@prop
def pierfoot(p): # the base of a pier, on the ground
    for z in(.13,-8.53):p.box(.44,.34,.42,(0,.17,z),col=STONE,layer=CONC,bev=.02,sub=0)
@prop
def endwall(p): # one storey of the wall that closes the end of the row, at x=0 facing +x: panels below, a rail, and a window at the back
    p.box(.14,3.935,2.7,(0,1.9675,-7.05),col=CREAM,layer=SIDING,bev=0,sub=1.5);window(p,.07,1.0,-7.05,1.3,1.6,pi/2,cols=3,rows=3)
    p.box(.12,.62,5.3,(0,.38,-3.05),col=CREAM,layer=SIDING,bev=0,sub=1.5);p.box(.2,.07,5.4,(0,.72,-3.05),col=WHITE,bev=.01,sub=2.);p.box(.16,.70,8.4,(0,3.6,-4.2),col=WHITE,bev=0,sub=1.6);p.box(.24,.06,8.6,(0,4.0,-4.2),col=BRASS,metal=.7,rough=.35,bev=0,sub=2.)
    for a,b in(((.9,-.5),(3.15,-2.9)),((3.15,-.5),(.9,-2.9)),((.9,-3.1),(3.15,-5.5)),((3.15,-3.1),(.9,-5.5))):p.rod((0,a[0],a[1]),(0,b[0],b[1]),.045,seg=5,col=WHITE)
    p.box(.12,2.5,.14,(0,1.95,-3.0),col=WHITE,bev=0,sub=0)
def kioskbody(p,w,d,h):
    p.box(w,h,d,(0,h/2,0),col=CREAM,layer=SIDING,bev=0,sub=1.2);[p.box(.14,h,.14,(sx*w/2,h/2,sz*d/2),col=WHITE,bev=0,sub=0) for sx in(-1,1) for sz in(-1,1)];p.box(w+.1,.28,d+.1,(0,.14,0),col=BRK,layer=BRICK,bev=0)
@prop
def kiosk0(p): # tired old ball machine on a slab
    p.box(2.2,.12,1.8,(0,.04,0),col='#a7a092',layer=CONC,bev=.02);p.box(1.1,1.55,.8,(0,.87,-.1),col='#7d8a78',rough=.6,bev=.04);p.lathe([(.48,0),(.5,.05),(.5,.5),(.42,.62),(0,.66)],16,(0,1.62,-.1),col='#c8c4b4',rough=.7);p.box(.9,.4,.04,(0,1.28,.31),col='#d8ccae',bev=.01);p.box(.34,.24,.2,(0,.62,.36),col='#3a3f3b',bev=.02);p.box(.1,.16,.05,(.4,.98,.32),col=IRON)
    for i in range(3):p.lathe([(.12,0),(.16,.26),(.165,.27)],10,(-.75+i*.02,.10+i*.09,.35),col='#8a5b3c' if i<2 else '#2f6b48',rough=.7)
@prop
def kiosk1(p): # shingled ball house with a card reader and striped awning
    p.box(4.2,.12,3.6,(0,.02,.3),col=STONE,layer=FLAG,bev=.02);kioskbody(p,2.7,1.9,2.5);hip(p,2.7,1.9,2.5,1.0,.4,GROOF);awning(p,0,2.35,.96,2.5,.9,.4)
    p.box(1.9,1.2,.06,(0,1.45,.96),col='#0f1715',rough=.2,bev=0);p.box(1.8,.78,.04,(0,1.58,1.0),col='#fff',layer=BALLS,bev=0);p.box(2.0,.10,.34,(0,.86,1.08),col=WOOD,layer=TIMBER,turn=True,bev=.02)
    [p.lathe([(.11,0),(.15,.24),(.155,.25)],10,(-.6+i*.4,.91,1.08),col='#2f6b48',rough=.5) for i in range(4)];[p.lathe([(0,.22),(.08,.26),(.14,.23)],10,(-.6+i*.4,.91,1.08),col='#fff',layer=BALLS) for i in range(4)]
    p.box(.28,.42,.12,(1.12,1.28,1.02),col=IRON,rough=.4,bev=.03);p.box(.2,.14,.02,(1.12,1.38,1.085),col='#bfe8c8',emit=.8,bev=0);cupola(p,0,3.25,0,.55,GREEN,False)
@prop
def kiosk2(p): # grand ball house with twin copper silos
    p.box(7.2,.12,4.6,(0,.02,.3),col=STONE,layer=FLAG,bev=.02);kioskbody(p,3.8,2.5,2.8);gable(p,3.8,2.5,2.8,1.25,.45,GROOF);awning(p,0,2.6,1.27,3.6,1.05,.45)
    p.box(3.0,1.3,.06,(0,1.55,1.27),col='#0f1715',rough=.2,bev=0);p.box(2.9,.86,.04,(0,1.72,1.31),col='#fff',layer=BALLS,bev=0);p.box(3.2,.12,.42,(0,.9,1.42),col=WOOD,layer=TIMBER,turn=True,bev=.02)
    [p.lathe([(.11,0),(.15,.24),(.155,.25)],10,(-1.2+i*.4,.96,1.42),col='#2f6b48',rough=.5) for i in range(7)];[p.lathe([(0,.22),(.08,.26),(.14,.23)],10,(-1.2+i*.4,.96,1.42),col='#fff',layer=BALLS) for i in range(7)]
    [ (p.box(.3,.46,.12,(sx*1.62,1.45,1.33),col=IRON,rough=.4,bev=.03),p.box(.22,.16,.02,(sx*1.62,1.55,1.40),col='#bfe8c8',emit=.8,bev=0)) for sx in(-1,1)]
    for sx in(-1,1):
        with at(p,sx*2.75,0,-.2):
            [p.rod((math.cos(a)*.6,.05,math.sin(a)*.6),(math.cos(a)*.6,1.3,math.sin(a)*.6),.05,seg=5,col=GREEN) for a in(.8,2.36,3.93,5.5)];p.lathe([(.12,.75),(.72,1.35),(.75,1.4),(.75,3.3),(.8,3.34),(.8,3.42),(.4,3.85),(.12,4.0),(0,4.02)],18,col='#b0714a',rough=.35,metal=.75);[p.lathe([(.765,y),(.78,y+.03),(.765,y+.06)],18,col=BRASS,rough=.3,metal=.8) for y in(1.5,2.3,3.15)]
            p.rod((-sx*.5,3.5,0),(-sx*1.1,3.2,.0),.06,col='#b0714a',metal=.7,rough=.35)
    cupola(p,0,3.9,0,.7)
@prop
def washer(p):
    p.box(1.3,.9,.75,(0,.5,0),col=GREEN,rough=.4,bev=.04);p.lathe([(.16,0),(.34,.3),(.36,.3)],14,(-.3,.94,0),col='#c9ccce',metal=.7,rough=.35);p.lathe([(0,.22),(.28,.27)],12,(-.3,.94,0),col='#fff',layer=BALLS);p.cyl(.13,.13,.5,(.38,1.02,0),(0,0,pi/2),seg=12,col=BRASS,metal=.8,rough=.3);p.tube([(.6,.5,0),(.85,.45,0),(.9,.12,.1),(1.2,.06,.4)],.04,6,col='#5c8f6d')
@prop
def yardsign(p): # yardage board
    for x in(-.62,.62):p.box(.10,1.7,.10,(x,.8,-.03),col=WHITE,bev=.01,sub=0);p.sph(.07,(x,1.7,-.03),seg=8,ring=5,col=BRASS,metal=.8,rough=.3)
    p.box(1.5,.86,.08,(0,1.12,.03),col=GREEN,rough=.5,bev=.015,sub=0);p.box(1.58,.94,.04,(0,1.12,.0),col=WHITE,bev=.015,sub=0)
@prop
def flagstick(p): # pin, flag flies towards +x
    p.cyl(.022,.028,3.0,(0,1.5,0),seg=7,col='#f3e7b0');p.sph(.05,(0,3.02,0),seg=7,ring=5,col=BRASS,metal=.8,rough=.3)
    V=[];F=[];U=[]
    for i in range(7):
        for j in range(3):t=i/6;V.append((.02+t*1.05,2.92-j*.36*(1-.12*t)-.10*t*t,.10*math.sin(t*5.2)*t));U.append((t,j/2))
    N=np.tile((0,0,1.),(21,1))
    for i in range(6):
        for j in range(2):a=i*3+j;F+=[(a,a+1,a+4),(a,a+4,a+3)]
    p.push(V,N,U,F,'#ffffff',0,.9,0,0,(0,0,0),(0,0,0));p.push(V,-N,U,[f[::-1] for f in F],'#ffffff',0,.9,0,0,(0,0,0),(0,0,0))
@prop
def netpole(p):
    p.cyl(.11,.17,14.,(0,7.,0),seg=9,col='#4b5a4c',rough=.6);p.cyl(.36,.4,.3,(0,.12,0),seg=12,col='#a59e8f',layer=CONC);p.sph(.15,(0,14.05,0),seg=8,ring=5,col=BRASS,metal=.7,rough=.35)
@prop
def netspan(p): # net between poles, 1 unit wide and high, scaled in game
    p.sheet([(0,0,0),(1,0,0),(1,1,0),(0,1,0)],double=True,col='#28332c',layer=MESH)
@prop
def flood(p): # light tower, lamps face +z
    p.cyl(.13,.24,13.,(0,6.5,0),seg=10,col='#3b4a40',rough=.5,metal=.4);p.cyl(.45,.5,.5,(0,.2,0),seg=12,col='#a59e8f',layer=CONC)
    for y in(12.4,13.3):
        p.box(3.0,.12,.12,(0,y,.05),col='#3b4a40',rough=.5,metal=.4)
        for i in range(4):x=-1.12+i*.75;p.box(.6,.48,.2,(x,y+.05,.24),(.5,0,0),col='#2a3430',rough=.4,bev=.04,sub=0);p.box(.52,.40,.02,(x,y-.0,.34),(.5,0,0),col='#fff2d2',emit=1.,bev=0,sub=0)
@prop
def lesson(p): # teaching bay: cottage with an open front
    p.box(7.0,.16,7.4,(0,.0,-3.6),col=STONE,layer=FLAG,bev=.02,sub=1.5)
    wall(p,6.4,2.9,0,.05,-6.7,0,CREAM);wall(p,3.6,2.9,-3.2,.05,-5.0,-pi/2,CREAM);wall(p,3.6,2.9,3.2,.05,-5.0,pi/2,CREAM);wall(p,3.4,2.9,3.0,.05,-5.0,-pi/2,'#d9cba8',TIMBER);wall(p,3.4,2.9,-3.0,.05,-5.0,pi/2,'#d9cba8',TIMBER)
    window(p,-3.2,1.1,-5.0,1.4,1.3,-pi/2,shut=GREEN);window(p,3.2,1.1,-5.0,1.4,1.3,pi/2,shut=GREEN)
    for x in(-3.1,3.1):post(p,x,-.6,2.95,.2);post(p,x,-3.2,2.95,.18)
    with at(p,0,0,-3.6):hip(p,6.6,6.4,2.95,1.8,.5,GROOF)
    cupola(p,0,4.5,-3.6,.9)
    p.box(6.4,.26,.12,(0,2.85,-.55),col=WHITE,bev=0)
    p.box(2.3,1.35,.07,(0,1.7,-6.45),col='#101513',rough=.3,bev=.02);p.box(2.16,1.22,.01,(0,1.7,-6.41),col='#2f8f62',emit=.9,bev=0);p.box(1.0,.09,.012,(-.4,2.05,-6.40),col='#fff3cf',emit=1.,bev=0);p.box(.7,.07,.012,(-.55,1.35,-6.40),col='#f0c969',emit=1.,bev=0)
    for x in(-1.6,1.6):
        p.box(1.7,.06,1.7,(x,.11,-1.5),col='#20241f',bev=.012);p.box(1.56,.06,1.56,(x,.13,-1.5),col='#3d7d45',layer=TURF,bev=.01,sub=.5);p.sph(.034,(x,.2,-1.4),seg=8,ring=5,col='#fbfaf4')
    p.rod((.0,.1,-1.3),(.0,1.0,-1.5),.02,col=IRON);p.rod((-.25,.1,-1.7),(.0,1.0,-1.5),.02,col=IRON);p.rod((.25,.1,-1.7),(.0,1.0,-1.5),.02,col=IRON);p.box(.16,.12,.24,(0,1.06,-1.5),col=IRON)
    bag(p,2.6,-3.0,0,NAVY,.08);bag(p,2.2,-3.1,.4,OX,.08);p.box(1.8,.42,.5,(-1.8,.28,-6.2),col=DARK,layer=TIMBER,turn=True,bev=.03)
def wheel(p,x,y,z,r=.24,w=.16,hub='#d9d6cb'):
    p.lathe([(r*.58,-w/2),(r*.94,-w/2),(r,-w/2+.02),(r,w/2-.02),(r*.94,w/2),(r*.58,w/2)],16,(x,y,z),(0,0,pi/2),col=RUB,rough=.9);p.lathe([(0,-w*.42),(r*.6,-w*.42),(r*.6,w*.42),(0,w*.42)],14,(x,y,z),(0,0,pi/2),col=hub,rough=.35,metal=.3)
@prop
def picker(p): # caged range cart pushing a three-gang ball picker, drives towards +z
    for sx in(-1,1):
        wheel(p,sx*.52,.25,.75);wheel(p,sx*.52,.25,-.75)
    p.box(1.05,.16,2.1,(0,.36,0),col=IRON,bev=.03);p.box(1.12,.42,.62,(0,.60,.82),(-.12,0,0),col=GREEN,rough=.35,bev=.10,sub=0);p.box(1.12,.40,.85,(0,.58,-.68),col=GREEN,rough=.35,bev=.08,sub=0);p.box(1.0,.12,.5,(0,.84,-.35),col='#e4d9bc',rough=.7,bev=.05);p.box(1.0,.46,.12,(0,1.10,-.62),(-.15,0,0),col='#e4d9bc',rough=.7,bev=.05)
    for sx in(-1,1):
        for z in(.55,-.85):p.rod((sx*.54,.7,z),(sx*.52,1.98,z*.95),.025,seg=5,col=IRON)
        p.sheet([(sx*.54,.78,-.85),(sx*.54,.78,.55),(sx*.52,1.96,.52),(sx*.52,1.96,-.81)],double=True,col='#30382f',layer=MESH)
    p.sheet([(-.54,.92,.58),(.54,.92,.58),(.52,1.96,.54),(-.52,1.96,.54)],double=True,col='#30382f',layer=MESH);p.box(1.2,.07,1.6,(0,2.0,-.15),col=CREAM,rough=.4,bev=.03)
    p.tube([(-.25,1.05,.42),(-.12,1.16,.34),(-.05,1.05,.30),(-.12,.94,.36)],.018,5,closed=True,col=RUB)
    for x in(-1.35,0,1.35):
        z=1.75 if x==0 else 1.35;p.box(1.25,.06,.75,(x,.52,z),col='#c33f2d',rough=.4,bev=.015);p.box(1.2,.26,.34,(x,.36,z-.30),col='#d8d2c0',rough=.5,bev=.02);p.box(1.1,.02,.26,(x,.50,z-.30),col='#fff',layer=BALLS,bev=0)
        for i in range(12):p.cyl(.2,.2,.035,(x-.55+i*.1,.21,z+.1),(0,0,pi/2),seg=12,col='#e8e5da',rough=.6)
        for sx in(-1,1):p.box(.05,.34,.6,(x+sx*.61,.34,z),col='#c33f2d',rough=.4,bev=.01,sub=0)
    p.rod((-1.35,.55,1.2),(1.35,.55,1.2),.04,seg=6,col='#c33f2d');p.rod((0,.45,.95),(0,.5,1.5),.05,seg=6,col=IRON)
@prop
def pushpicker(p): # hand-pushed roller, handle towards -z
    for i in range(9):p.cyl(.17,.17,.03,(-.36+i*.09,.18,0),(0,0,pi/2),seg=12,col='#e8e5da',rough=.6)
    p.box(.86,.22,.26,(0,.34,-.26),col='#c33f2d',rough=.4,bev=.02);p.box(.78,.02,.2,(0,.46,-.26),col='#fff',layer=BALLS,bev=0);[p.box(.03,.2,.5,(sx*.43,.24,-.08),col='#c33f2d',bev=0) for sx in(-1,1)];[p.rod((sx*.2,.4,-.36),(sx*.16,.98,-1.0),.016,seg=5,col=IRON) for sx in(-1,1)];p.rod((-.24,.98,-1.0),(.24,.98,-1.0),.022,seg=6,col=RUB)
@prop
def robot(p): # robot picker with its own light mast, drives towards +z
    p.box(1.0,.30,1.15,(0,.36,-.1),col=WHITE,rough=.35,bev=.10,sub=0);p.box(.78,.14,.80,(0,.56,-.12),col=GREEN,rough=.35,bev=.06,sub=0);[wheel(p,sx*.52,.2,-.45,.2,.14) for sx in(-1,1)];[wheel(p,sx*.40,.13,.36,.13,.1) for sx in(-1,1)];p.box(.6,.05,.02,(0,.42,.48),col='#9ff0be',emit=1.,bev=0);p.cyl(.02,.02,.4,(.3,.8,-.4),seg=6,col=IRON);p.sph(.05,(.3,1.02,-.4),seg=8,ring=5,col='#ffb648',emit=1.)
    z=1.15;p.box(1.7,.05,.7,(0,.42,z),col=GREEN,rough=.4,bev=.015);p.box(1.6,.2,.3,(0,.30,z-.24),col='#d8d2c0',bev=.02);p.box(1.5,.02,.24,(0,.41,z-.24),col='#fff',layer=BALLS,bev=0);[p.cyl(.17,.17,.03,(-.75+i*.1,.18,z+.12),(0,0,pi/2),seg=10,col='#e8e5da',rough=.6) for i in range(16)];p.rod((0,.35,.4),(0,.4,z-.3),.035,col=IRON)
@prop
def dock(p): # robot charging shed
    p.box(4.4,.12,3.0,(0,.02,0),col='#b9b2a2',layer=CONC,bev=.02);wall(p,4.0,1.5,0,.05,-1.2,0,CREAM);[post(p,sx*1.95,1.1,1.55,.12) for sx in(-1,1)];wall(p,2.3,1.5,-2.0,.05,-.05,-pi/2,CREAM);wall(p,2.3,1.5,2.0,.05,-.05,pi/2,CREAM);wall(p,2.2,1.5,-1.85,.05,-.05,pi/2,CREAM);wall(p,2.2,1.5,1.85,.05,-.05,-pi/2,CREAM);gable(p,4.0,2.5,1.55,.85,.3,GROOF,vent=False);[p.box(.3,.4,.1,(x,.8,-1.1),col='#9ff0be',emit=.7,bev=.02) for x in(-1,1)]
@prop
def chipnet(p): # floating target net
    for a in range(5):t=a*2*pi/5+.3;p.rod((math.cos(t)*.3,0,math.sin(t)*.3),(math.cos(t)*1.05,.95,math.sin(t)*1.05),.03,seg=5,col=IRON)
    pts=[(math.cos(t)*1.05,.95,math.sin(t)*1.05) for t in np.linspace(0,2*pi,19)[:-1]];p.tube(pts,.05,6,closed=True,col='#e0a83a',rough=.5);p.lathe([(.25,.35),(.75,.6),(1.03,.94)],16,col='#e9e5d6',layer=MESH);p.lathe([(1.03,.94),(.75,.6),(.25,.35)],16,col='#e9e5d6',layer=MESH)
@prop
def ledring(p): # glowing target ring, radius 1, scaled in game
    pts=[(math.cos(t),.10,math.sin(t)) for t in np.linspace(0,2*pi,49)[:-1]];p.tube(pts,.035,6,closed=True,col='#ffd98a',emit=1.)
@prop
def rangebunker(p):pass
del ALL['rangebunker']
