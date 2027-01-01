# Things to do besides hitting balls: coffee cart, junior corner, scoreboard, mini golf, fire-pit terrace, repair workshop, spa, members' lounge and cottages.
from arch import *
from m_club import base,room,steps,portico
from m_shop import shirt
ALL={}
def prop(f):p=Prop(f.__name__);f(p);ALL[f.__name__]=p;return f
ROCKC='#8f8777';FELT='#2f7d4a';WATER='#4f9db0';SAND='#dcc998'
def lounger(p,x,z,ry,y=0,c=CREAM):
    with at(p,x,y,z,ry):p.box(.62,.07,1.25,(0,.30,.25),col=WOOD,layer=TIMBER,turn=True,bev=.01,sub=0);p.box(.56,.08,1.2,(0,.37,.25),col=c,bev=.03,sub=0);p.box(.56,.08,.72,(0,.56,-.58),(.62,0,0),col=c,bev=.03,sub=0);p.box(.34,.07,.2,(0,.72,-.68),(.62,0,0),col=GREEN,bev=.03,sub=0);[p.box(.06,.30,.06,(sx*.27,.15,sz),col=WOOD,bev=0,sub=0) for sx in(-1,1) for sz in(-.3,.8)]
def club_chair(p,x,z,ry,y=0,c='#6b3a26'):
    with at(p,x,y,z,ry):p.box(.74,.2,.70,(0,.30,0),col=c,rough=.5,bev=.05);p.box(.74,.55,.16,(0,.62,-.30),(-.18,0,0),col=c,rough=.5,bev=.06);[p.box(.15,.34,.68,(sx*.36,.44,0),col=tint(c,.9),rough=.5,bev=.06) for sx in(-1,1)];[p.box(.05,.2,.05,(sx*.28,.1,sz*.26),col=DARK,bev=0,sub=0) for sx in(-1,1) for sz in(-1,1)]
def bulbs(p,a,b,n=9,sag=.45,r=.055):   # a string of lights between two points
    a=np.array(a,float);b=np.array(b,float);f=lambda t:a+(b-a)*t-np.array([0,sag*4*t*(1-t),0]);p.tube([f(t) for t in np.linspace(0,1,7)],.012,3,col=IRON,capends=False)
    for i in range(n):q=f((i+.5)/n);p.sph(r,(q[0],q[1]-.06,q[2]),seg=4,ring=3,col='#ffdf9e',emit=1.)
def rock(p,x,y,z,r,seed=1,col='#a79c88'):
    g=np.random.default_rng(abs(seed));p.sph(r,(x,y,z),seg=7,ring=4,sc=(g.uniform(.9,1.3),g.uniform(.55,.8),g.uniform(.8,1.1)),col=tint(col,g.uniform(.85,1.1)),layer=CONC)
@prop
def coffee(p): # a little green coffee cart: brass machine, pastry dome, striped canopy
    W=2.3;D=1.15;p.box(W,.86,D,(0,.80,0),col=GREEN,rough=.42,bev=.03);p.box(W-.3,.5,.02,(0,.80,D/2+.005),col=CREAM,rough=.5,bev=.01);p.box(W+.22,.07,D+.26,(0,1.27,0),col=WOOD,layer=TIMBER,turn=True,bev=.02)
    for sx in(-1,1):
        p.lathe([(.43,-.035),(.47,-.03),(.47,.03),(.43,.035)],24,(sx*(W/2+.08),.47,.05),(0,0,pi/2),col=RUB,rough=.8);p.cyl(.07,.07,.12,(sx*(W/2+.08),.47,.05),(0,0,pi/2),seg=10,col=BRASS,metal=.85,rough=.3)
        for i in range(5):a=i*pi/5;c,s=math.cos(a)*.43,math.sin(a)*.43;p.rod((sx*(W/2+.08),.47-s,.05-c),(sx*(W/2+.08),.47+s,.05+c),.013,seg=4,col=CREAM)
    [p.rod((sx*.9,.36,-.5),(sx*.9,0,-.5),.03,seg=6,col=IRON) for sx in(-1,1)];[p.rod((sx*(W/2-.06),1.3,sz*(D/2-.05)),(sx*(W/2-.06),2.42,sz*(D/2-.05)),.026,seg=7,col=BRASS,metal=.8,rough=.3) for sx in(-1,1) for sz in(-1,1)]
    n=9;w=W/2+.26;d=D/2+.34
    for i in range(n):
        a,b=-w+2*w*i/n,-w+2*w*(i+1)/n;c=GREEN if i%2==0 else CREAM
        for s in(-1,1):P=[(a,2.40,s*d),(b,2.40,s*d),(b,2.86,0),(a,2.86,0)];p.sheet(P[::s],col=c,rough=.95);p.sheet(P[::-s],col=tint(c,.6),rough=.95);p.sheet([(a,2.24,s*d),((a+b)/2,2.17,s*d),(b,2.24,s*d),(b,2.40,s*d),(a,2.40,s*d)],double=True,col=c,rough=.95)
    for s in(-1,1):p.sheet([(s*w,2.40,d),(s*w,2.40,-d),(s*w,2.86,0)][::s],double=True,col=CREAM,rough=.95)
    p.box(.78,.44,.42,(-.42,1.53,-.1),col='#c9cdd0',metal=.85,rough=.22,bev=.03);p.cyl(.13,.16,.26,(-.42,1.86,-.1),seg=14,col=BRASS,metal=.9,rough=.22);p.sph(.13,(-.42,2.0,-.1),seg=12,ring=6,col=BRASS,metal=.9,rough=.22);p.box(.7,.05,.14,(-.42,1.36,.16),col=IRON,bev=.01,sub=0);[p.cyl(.05,.04,.1,(-.62+k*.2,1.43,.17),seg=9,col='#fbf7ea') for k in range(3)]
    p.cyl(.24,.24,.03,(.42,1.33,.16),seg=18,col=WHITE);[p.sph(.075,(.42+math.cos(a)*q,1.39,.16+math.sin(a)*q),seg=7,ring=4,sc=(1.3,.7,.8),col=c) for a,q,c in((0,0,'#c98a45'),(.6,.14,'#b8742f'),(2.2,.14,'#d9a25c'),(3.7,.14,'#c98a45'),(5.1,.14,'#a8642a'))];[p.cyl(.06,.045,.34+.05*k,(.86+.13*(k%2),1.48,-.2+.16*k),seg=8,col='#fbf7ea') for k in range(3)]
    flowers(p,.3,.2,-1.0,1.3,.3,['#f3ead8','#d6637b'],7,3,.16)
    for s in(-1,1):p.box(.6,.9,.04,(1.95,.47,.55+s*.13),(-s*.15,0,0),col=DARK,layer=TIMBER,bev=.01,sub=0)
    p.box(.5,.76,.02,(1.95,.48,.715),(-.15,0,0),col='#22302a',bev=0,sub=0);[p.box(w_,.035,.01,(1.95,y,.79-(y-.2)*.15),(-.15,0,0),col='#efe6cf',bev=0,sub=0) for y,w_ in((.72,.34),(.60,.22),(.48,.30),(.36,.2))]
    table(p,-2.3,.9,.34,0,GREEN,WOOD);chair(p,-2.9,1.1,1.7);chair(p,-1.8,1.35,-2.5);p.cyl(.05,.04,.1,(-2.25,.82,.85),seg=8,col='#fbf7ea')
@prop
def junior(p): # the junior corner: six small mats facing a low net, cones, a rack of cut-down clubs. Children hit towards -z
    for i in range(6):x=-4.25+i*1.7;p.box(1.2,.05,1.2,(x,.03,0),col='#3f8a4c',layer=TURF,bev=.012,sub=.6);p.sph(.045,(x,.10,-.1),seg=7,ring=5,col=['#f2c23a','#e8433a','#f4f1e6'][i%3],rough=.4)
    for i in range(7):x=-5.1+i*1.7;p.rod((x,0,-5.2),(x,2.35,-5.35),.045,seg=7,col=WHITE);p.sph(.07,(x,2.4,-5.35),seg=7,ring=5,col=BRASS,metal=.8,rough=.3)
    for i in range(6):x=-5.1+i*1.7;p.sheet([(x,.05,-5.2),(x+1.7,.05,-5.2),(x+1.7,2.3,-5.34),(x,2.3,-5.34)],double=True,col='#e9e5d6',layer=MESH)
    p.rod((-5.1,2.33,-5.35),(5.1,2.33,-5.35),.03,seg=6,col=WHITE)
    for i,(x,c) in enumerate(((-3.3,'#e8433a'),(0,'#f2c23a'),(3.3,'#3e7fd0'))):p.cyl(.62,.62,.04,(x,1.25,-5.16),(pi/2+.06,0,0),seg=24,col=c);p.cyl(.40,.40,.05,(x,1.25,-5.15),(pi/2+.06,0,0),seg=22,col=WHITE);p.cyl(.18,.18,.06,(x,1.25,-5.14),(pi/2+.06,0,0),seg=18,col=c)
    for i,(x,z) in enumerate(((-5.2,-1.2),(5.2,-1.2),(-5.2,-3.),(5.2,-3.))):p.lathe([(.14,.03),(.03,.46),(0,.47)],9,(x,0,z),col=['#e0712c','#f2c23a'][i%2]);p.box(.34,.03,.34,(x,.015,z),col=['#e0712c','#f2c23a'][i%2],bev=.01,sub=0)
    with at(p,-6.5,0,.7,.5):
        [p.box(.08,1.0,.08,(sx*.7,.5,0),col=GREEN,bev=.01,sub=0) for sx in(-1,1)];p.box(1.5,.08,.3,(0,.95,0),col=WOOD,layer=TIMBER,turn=True,bev=.01);p.box(1.5,.1,.34,(0,.12,0),col=WOOD,layer=TIMBER,turn=True,bev=.01);[p.rod((-.6+k*.17,.15,.05),(-.6+k*.17,.98,-.05),.014,seg=4,col=['#e8433a','#f2c23a','#3e7fd0','#3f8a4c'][k%4]) for k in range(8)]
    [p.box(.07,1.7,.07,(6.5+sx*.75,.85,1.2),col=WHITE,bev=.01,sub=0) for sx in(-1,1)];p.box(1.7,.86,.07,(6.5,1.42,1.2),col=GREEN,rough=.5,bev=.015);p.lathe([(.2,0),(.24,.32),(.25,.34)],11,(5.2,0,1.3),col='#e9e4d4',layer=MESH);[p.sph(.05,(5.2+math.cos(a)*q,.32,1.3+math.sin(a)*q),seg=6,ring=4,col=c) for a,q,c in((0,0,'#f2c23a'),(1,.12,'#e8433a'),(2.6,.13,'#f4f1e6'),(4.2,.12,'#f2c23a'))]
@prop
def punchsign(p): # easel by the till: nine stamps and a free one
    for s in(-1,1):p.rod((s*.34,0,.06),(s*.26,1.45,-.06),.022,seg=5,col=WOOD)
    p.rod((0,0,-.45),(0,1.35,-.08),.022,seg=5,col=WOOD);p.box(.86,.06,.10,(0,.48,.05),col=WOOD,bev=.01,sub=0);p.box(.84,.62,.03,(0,.83,.02),(-.09,0,0),col=CREAM,bev=.01,sub=0);p.box(.84,.14,.035,(0,1.07,.0),(-.09,0,0),col=GREEN,bev=0,sub=0)
    for i in range(10):p.cyl(.055,.055,.02,(-.30+.15*(i%5),.86-.17*(i//5),.04+.016*(i//5)),(pi/2-.09,0,0),seg=10,col=BRASS if i==9 else OX)
@prop
def scoreboard(p): # bay games: a lit board in a white frame, lettered by the game
    [p.box(.2,3.4,.2,(sx*2.25,1.7,0),col=WHITE,bev=.015,sub=0) for sx in(-1,1)];p.box(4.9,.5,.7,(0,.25,0),col=BRK,layer=BRICK,bev=0);p.box(5.05,.08,.84,(0,.52,0),col=STONE,layer=CONC,bev=.02);p.box(4.5,2.5,.16,(0,2.2,0),col=GREEN,rough=.45,bev=.02);p.box(4.2,2.2,.05,(0,2.2,.08),col='#0d1b16',rough=.25,emit=.03,bev=0);[p.box(4.34,.05,.06,(0,2.2+s*1.12,.10),col=BRASS,metal=.8,rough=.3,bev=0,sub=0) for s in(-1,1)];[p.box(.05,2.28,.06,(s*2.14,2.2,.10),col=BRASS,metal=.8,rough=.3,bev=0,sub=0) for s in(-1,1)]
    with at(p,0,0,0):hip(p,4.9,.6,3.5,.42,.2,GREEN,rough=.45)
    for s in(-1,1):p.lathe([(.26,0),(.28,.34),(.30,.36)],12,(s*2.9,0,.15),col=WHITE);ball(p,.34,s*2.9,.62,.15)
# ---------- mini golf: the winding garden drawn in putt.py
import garden as gd
from garden import OUT,ROADS,EDGE,POND,ISLE,STREAM,BROOK,SW,along,spots,boulder,rosearch
LOT=[(1.5,18.6,1.9),(-3.9,5.4,1.62),(3.0,-18.3,1.25),(6.3,-25.5,1.0),(-3.1,20.,.1)] # corners kept for the things that stand in them
FLAGS=['#e8433a','#f2b33a','#3e7fd0','#f4f1e6']
def lane(p,i,felt=FELT,kerb='#f1e8d2',tee=GREEN):   # lane i, from 0: felt, a round kerb, the tee plate, the cup with its flag and the number post
    L,Q=OUT[i];Q=[(a,-b) for a,b in Q];A=sum(Q[k][0]*Q[(k+1)%len(Q)][1]-Q[(k+1)%len(Q)][0]*Q[k][1] for k in range(len(Q)));Q=Q if A>0 else Q[::-1]
    p.extrude(Q,.10,(0,.06,0),(-pi/2,0,0),col=felt,layer=TURF);p.tube([(a,.12,-b) for a,b in Q],.095,4,closed=True,col=kerb,rough=.8)
    d=(L[1]-L[0])/np.linalg.norm(L[1]-L[0]);t=L[0]+d*.5;e=L[-1];m=np.array([-d[1],d[0]]);ry=math.atan2(d[0],d[1]);p.box(.5,.03,.3,(t[0],.125,t[1]),(0,ry,0),col=DARK,bev=0,sub=0);p.cyl(.12,.12,.012,(e[0],.118,e[1]),seg=12,col='#0e1210');p.rod((e[0],.1,e[1]),(e[0],1.3,e[1]),.016,seg=5,col=WHITE);p.sheet([(e[0],1.29,e[1]),(e[0]+.44,1.16,e[1]),(e[0],1.0,e[1])],double=True,col=FLAGS[i%4])
    b=t+m*1.02;p.cyl(.045,.045,.5,(b[0],.25,b[1]),seg=6,col=WHITE);p.cyl(.20,.20,.05,(b[0],.58,b[1]),(pi/2-.5,0,0),seg=14,col=tee)
def minihouse(p,x,z,ry=0):   # the clubhouse in miniature, with a tunnel under the front door
    with at(p,x,.1,z,ry):
        for sx in(-1,1):p.box(.7,.95,1.0,(sx*.72,.47,0),col=CREAM,layer=SIDING,bev=0,sub=0)
        p.box(2.14,.5,1.0,(0,.85,0),col=CREAM,layer=SIDING,bev=0,sub=0);gable(p,2.14,1.,1.1,.55,.14,SLATE,th=.06,vent=False);[p.box(.24,.34,.03,(sx*.72,.55,.51),col=GLASS,emit=.5,bev=0,sub=0) for sx in(-1,1)];p.box(.34,.34,.34,(0,1.75,0),col=WHITE,bev=.01,sub=0);p.lathe([(.28,0),(.2,.14),(.04,.3),(0,.42)],8,(0,1.92,0),col=GREEN,rough=.45)
def sandtrap(p,i,t,off=0.,r=.4):x,z,a=along(i,t);p.cyl(r,r*1.08,.03,(x+math.cos(a)*off,.118,z-math.sin(a)*off),seg=16,col=SAND,layer=CONC)
def mound(p,i,t,off=0.,r=.36):x,z,a=along(i,t);p.sph(r,(x+math.cos(a)*off,.0,z-math.sin(a)*off),seg=14,ring=6,sc=(1,.62,1),col=FELT,layer=TURF)
def footbridge(p,x,z,ry,w=1.3,l=1.3,n=10):   # a little arched bridge, walked along its own x
    with at(p,x,0,z,ry):
        for i in range(n):t=-1+2*i/(n-1);p.box(2.3*l/n,.07,w,(t*l,.10+.34*(1-t*t),0),(0,0,-t*.5),col=WOOD,layer=TIMBER,bev=.01,sub=0)
        for s in(-1,1):p.tube([(t*l*1.02,.66+.34*(1-t*t),s*w/2) for t in np.linspace(-1,1,8)],.035,5,col=WHITE);[p.box(.06,.58,.06,(t*l,.36+.34*(1-t*t),s*w/2),col=WHITE,bev=0,sub=0) for t in(-1,-.33,.33,1)]
def island(p,skip=()):   # the lagoon, its stones, the island and the boards out to it
    gd.flat(p,POND,.07,gd.WATER,0,.07,.07);gd.banks(p,POND+POND[:1],.06,3,.66,.26,True,skip=[(*along(17,.34)[:2],1.25),*skip]);gd.flat(p,ISLE,.10,'#6f9a4c',TURF,1.,.1);gd.banks(p,ISLE+ISLE[:1],.02,9,.6,.2,True,skip=[(*along(17,.62)[:2],1.0)])
    for t in np.linspace(.2,.66,13):
        x,z,a=along(17,t);p.box(1.95,.06,.24,(x,.075,z),(0,a,0),col='#a5845f',layer=TIMBER,bev=0,sub=0)
    for s in(-1,1):
        P=[]
        for t in(.22,.33,.44,.55,.66):x,z,a=along(17,t);q=(x+math.cos(a)*s*.98,z-math.sin(a)*s*.98);P.append((q[0],.62,q[1]));p.box(.07,.62,.07,(q[0],.33,q[1]),(0,a,0),col=WHITE,bev=0,sub=0)
        p.tube(P,.03,5,col=WHITE)
    gd.pads(p,[(-3.6,10.6,.26),(-3.3,11.2,.2),(-3.9,12.,.22),(2.1,9.2,.24),(1.6,8.7,.19),(2.3,10.,.2),(-1.2,16.4,.24),(-.5,16.7,.18),(-3.2,8.6,.18)])
@prop
def mini(p):
    gd.flat(p,EDGE,.035,'#7da04e');gd.paths(p,ROADS);[lane(p,i) for i in range(18)];print('LANES',gd.numbers())
    gd.hill(p);gd.ribbon(p,BROOK,SW);gd.banks(p,BROOK,SW+.1,5,.58,.19,skip=[(-.75,.2,1.25),(.2,7.6,.9),(.1,-4.4,.5)]);footbridge(p,-.72,.2,.06,1.5,1.25);island(p,[(.2,7.3,.9)])
    # round the edge: clipped hedge in long curves, with breaks full of flowers
    gd.border(p,gd.rim())
    for i,(x,z,r) in enumerate(spots(LOT)):gd.bed(p,x,z,r,i*3+1)
    # something to putt past on most lanes, and things worth walking over to look at
    minihouse(p,*along(5,.36));x,z,a=along(2,.5)
    with at(p,x,.1,z,a):[p.box(.24,.55,.5,(s*.66,.28,0),col=BRK,layer=BRICK,bev=0,sub=0) for s in(-1,1)];p.tube([(math.cos(a)*.66,.5+math.sin(a)*.42,0) for a in np.linspace(0,pi,9)],.17,6,col=BRK,layer=BRICK)
    sandtrap(p,3,.46,.2);sandtrap(p,7,.5,-.15);sandtrap(p,11,.3,-.2);sandtrap(p,16,.62,.15);sandtrap(p,1,.72,-.3,.34);mound(p,4,.5);mound(p,9,.55);mound(p,13,.5);mound(p,18,.45);mound(p,10,.74,.5);mound(p,10,.74,-.5)
    x,z,a=along(6,.5);p.box(.62,.42,.62,(x,.3,z),col=WHITE,bev=.02,sub=0);ball(p,.38,x,.82,z,LEAF,12);ball(p,.22,x,1.3,z,LEAF,10)
    x,z,a=along(14,.5);boulder(p,x,.3,z,.5,4,n=18);boulder(p,x+.35,.2,z+.35,.28,8)
    for i,(x,y,z,r) in enumerate(((2.35,.5,-7.3,.62),(2.5,1.15,-7.35,.5),(2.95,1.6,-7.3,.42),(3.5,1.78,-7.25,.42),(4.05,1.6,-7.2,.42),(4.5,1.15,-7.15,.4),(4.68,.5,-7.1,.44))):boulder(p,x,y,z,r,i+21,n=18)   # a natural arch over lane 8
    for t in(.26,.46,.66):rosearch(p,*along(15,t),1.02,2.1,int(t*100))
    for t in(.3,.5):
        x,z,a=along(12,t)
        with at(p,x,.1,z,a):p.tube([(math.cos(a)*.42,.1+math.sin(a)*.62,0) for a in np.linspace(0,pi,10)],.045,5,col='#e8433a' if t<.4 else '#3e7fd0',rough=.4)
    rosearch(p,4.33,-25.9,.05,1.0,2.6,2)
    with at(p,1.5,0,18.6):p.cyl(1.25,1.35,.12,(0,.06,0),seg=20,col=STONE,layer=CONC);p.lathe([(.62,.1),(.2,.6),(.13,1.25),(.5,1.68),(.56,1.76),(.25,1.76)],16,col='#f2c23a',rough=.5);p.sph(.80,(0,2.42,0),seg=18,ring=12,col='#fdfdf8',rough=.45);[gd.clump(p,math.cos(a)*1.45,math.sin(a)*1.45,.3,gd.PINKS[k%3:k%3+2],k) for k,a in enumerate(np.linspace(0,2*pi,9)[:-1])]   # a giant ball on a tee
    gd.gazebo(p,-3.9,5.4,1.3)
    with at(p,3.0,0,-18.3,.2):p.lathe([(.62,0),(.62,.7),(.68,.74),(.5,.74),(.5,.5),(0,.5)],14,col='#a79c88',layer=BRICK);[post(p,s*.58,0,1.7,.08,.3) for s in(-1,1)];gable(p,1.5,1.,1.95,.5,.1,OX,th=.06,vent=False);p.cyl(.07,.07,1.1,(0,1.55,0),(0,0,pi/2),seg=7,col=WOOD);[gd.clump(p,math.cos(a)*.98,math.sin(a)*.98,.26,gd.PINKS[k%3:k%3+2],k+9) for k,a in enumerate(np.linspace(.4,2*pi+.4,7)[:-1])]   # wishing well
    gd.seat(p,4.95,-24.0,-pi/2) if 0 else None;gd.seat(p,-4.7,-20.6,2.2) if 0 else None
    with at(p,5.9,0,-28.3):
        p.box(3.4,.12,3.2,(0,0,.3),col='#cdbf9f',layer=FLAG,bev=.02);p.box(2.3,2.1,1.7,(0,1.08,-.3),col=CREAM,layer=SIDING,bev=0);p.box(2.36,.7,1.76,(0,.40,-.3),col=GREEN,layer=SIDING,bev=0);p.box(1.4,.8,.05,(0,1.55,.56),col='#2a221a',bev=0,sub=0);p.box(1.3,.32,.03,(0,1.76,.58),col='#fff2d0',emit=.75,bev=0,sub=0);p.box(1.6,.06,.36,(0,1.13,.70),col=WOOD,layer=TIMBER,turn=True,bev=.01)
        with at(p,0,0,-.3):hip(p,2.3,1.7,2.13,.95,.35,GROOF)
        awning(p,0,2.1,.58,1.9,.8,.34,GREEN,CREAM);p.box(1.3,.08,.3,(1.55,.9,.5),(0,pi/2,0),col=WOOD,bev=.01,sub=0);[p.rod((1.5,.1,.0+k*.16),(1.58,.98,.0+k*.16),.014,seg=4,col=['#e8433a','#f2c23a','#3e7fd0','#f4f1e6'][k%4]) for k in range(7)]
LAMPS=[(-9.75,-20.9),(-9.95,-11.1),(-9.7,-.9),(-10.1,10.2),(-9.2,21.4),(1.6,27.9),(11.9,20.6),(11.7,10.2),(9.2,-4.6),(9.3,-15.4),(8.9,-24.6)]
@prop
def mini2(p): # the showpieces: a windmill on the hill with a waterfall below it, a lighthouse in the lagoon, a covered bridge and strings of lights
    with at(p,0,1.98,-8.8):
        p.lathe([(1.15,0),(1.15,.55),(1.08,.58),(.72,2.9),(.74,2.96)],8,(0,0,0),(0,pi/8,0),col=CREAM,layer=SIDING,smooth=False);p.box(.62,1.2,.1,(0,.62,1.02),(-.13,0,0),col=GREEN,bev=.02,sub=0);p.lathe([(.86,0),(.78,.16),(.42,.62),(.08,.86),(0,.95)],8,(0,2.9,0),(0,pi/8,0),col=OX,rough=.6,smooth=False);[p.box(.26,.34,.05,(0,1.55+k*.7,.90-.13*k-.06),(-.15,0,0),col=GLASS,emit=.8,bev=0,sub=0) for k in range(2)];p.cyl(.07,.07,.6,(0,2.75,.95),(pi/2,0,0),seg=8,col=BRASS,metal=.8,rough=.3);p.tube([(math.cos(a)*1.3,.5,math.sin(a)*1.3) for a in np.linspace(0,2*pi,17)[:-1]],.03,5,closed=True,col=WHITE);[p.box(.05,.5,.05,(math.cos(a)*1.3,.25,math.sin(a)*1.3),col=WHITE,bev=0,sub=0) for a in np.linspace(0,2*pi,9)[:-1]]
    p.box(1.3,1.7,1.6,(.08,.85,-6.8),col=tint(ROCKC,.8),layer=CONC,bev=0,sub=0);p.box(1.3,.85,.9,(.08,.42,-5.7),col=tint(ROCKC,.8),layer=CONC,bev=0,sub=0)
    for (y0,z0),(y1,z1),w in(((1.99,-7.5),(1.74,-5.98),.46),((1.74,-5.98),(.92,-5.72),.52),((.92,-5.72),(.89,-5.22),.56),((.89,-5.22),(.12,-4.95),.6),((.12,-4.95),(.09,-4.2),.62)):p.sheet([(.08-w,y1,z1),(.08+w,y1,z1),(.08+w*.94,y0+.005,z0),(.08-w*.94,y0+.005,z0)],col='#dff0f2' if y0-y1>.5 else '#8fc6d2',rough=.1,emit=.1 if y0-y1>.5 else .03)
    for i,(x,y,z,r) in enumerate(((-.85,1.35,-5.9,.42),(1.0,1.35,-5.9,.42),(-.9,.6,-5.1,.42),(1.05,.6,-5.1,.42),(-.8,.2,-4.4,.3),(.95,.2,-4.4,.3))):boulder(p,x,y,z,r,i+3)
    for i,a in enumerate(np.linspace(0,2*pi,8)[:-1]):boulder(p,-3.15+math.cos(a)*.95,.1,15.4+math.sin(a)*.9,.42,i+50)
    p.cyl(.95,1.05,.3,(-3.15,.2,15.4),seg=12,col=ROCKC,layer=CONC)
    for i,(c,r0,r1) in enumerate(((WHITE,.72,.65),(OX,.65,.58),(WHITE,.58,.51),(OX,.51,.44))):p.cyl(r1,r0,.78,(-3.15,.72+i*.77,15.4),seg=16,col=c,rough=.7,cap=False)   # lighthouse
    p.cyl(.62,.62,.08,(-3.15,3.46,15.4),seg=16,col=IRON);p.cyl(.32,.32,.5,(-3.15,3.74,15.4),seg=12,col='#ffe9b8',emit=1.);p.lathe([(.44,0),(.28,.2),(0,.42)],12,(-3.15,3.98,15.4),col=GREEN,rough=.45);[p.rod((-3.15+math.cos(a)*.56,3.48,15.4+math.sin(a)*.56),(-3.15+math.cos(a)*.56,3.76,15.4+math.sin(a)*.56),.014,seg=4,col=IRON) for a in np.linspace(0,2*pi,11)[:-1]]
    x,z,a=along(10,.36)
    with at(p,x,.02,z,a):   # covered bridge over the lane
        [p.box(.12,1.2,2.4,(s*.95,.7,0),col=OX,layer=SIDING,bev=0,sub=0) for s in(-1,1)];[p.box(.14,.42,.5,(s*.96,.85,q),col='#15110e',bev=0,sub=0) for s in(-1,1) for q in(-.6,.6)]
        with at(p,0,0,0,pi/2):gable(p,2.5,2.02,1.3,.7,.16,SLATE,th=.07,endcol=OX,vent=False)
    for x,z in LAMPS:p.cyl(.05,.07,3.6,(x,1.8,z),seg=7,col=GREEN,rough=.5);p.sph(.09,(x,3.64,z),seg=7,ring=5,col=BRASS,metal=.8,rough=.3)
    for a,b in((0,10),(0,9),(1,9),(2,8),(2,7),(3,7),(3,6),(4,6),(4,5),(5,6),(1,2),(3,4)):bulbs(p,(LAMPS[a][0],3.55,LAMPS[a][1]),(LAMPS[b][0],3.55,LAMPS[b][1]),15 if abs(LAMPS[a][0]-LAMPS[b][0])>9 else 8,.8)
@prop
def sails(p): # windmill sails, turned by the game about the z axis
    for i in range(4):
        a=i*pi/2;c,s=math.cos(a),math.sin(a);f=lambda u,v,z=0:(c*u-s*v,s*u+c*v,z);p.rod((0,0,0),f(1.95,0),.035,seg=5,col=WHITE);p.sheet([f(.5,.03,.01),f(1.9,.03,.01),f(1.9,.42,.01),f(.5,.42,.01)],double=True,col='#f6efdc',rough=.9);[p.rod(f(.5+.35*k,.0),f(.5+.35*k,.44),.014,seg=4,col=WHITE) for k in range(5)];p.rod(f(.5,.43),f(1.9,.43),.014,seg=4,col=WHITE)
    p.cyl(.14,.14,.14,(0,0,0),(pi/2,0,0),seg=10,col=BRASS,metal=.85,rough=.3)
# ---------- the terrace
@prop
def firedeck(p): # posts, strings of lights, planters and a log store round three fire pits. 9 x 10 m
    Q=[(-4.2,-4.6),(4.2,-4.6),(4.3,0),(4.2,4.6),(-4.2,4.6),(-4.3,0)]
    for x,z in Q:p.box(.5,.5,.5,(x,.25,z),col=BRK,layer=BRICK,bev=0,sub=0);p.box(.58,.07,.58,(x,.53,z),col=STONE,layer=CONC,bev=.015,sub=0);p.cyl(.045,.06,2.9,(x,1.95,z),seg=7,col=GREEN,rough=.5);p.sph(.09,(x,3.44,z),seg=7,ring=5,col=BRASS,metal=.8,rough=.3)
    for a,b in((0,1),(1,2),(2,3),(3,4),(4,5),(5,0),(0,2),(1,5),(2,4),(3,5)):bulbs(p,(Q[a][0],3.35,Q[a][1]),(Q[b][0],3.35,Q[b][1]),10,.5)
    for x,z,w,r in((0,4.75,5.4,0),(-4.4,2.3,3.2,pi/2),(-4.4,-2.3,3.2,pi/2)):
        with at(p,x,0,z,r):p.box(w,.42,.4,(0,.21,0),col=BRK,layer=BRICK,bev=0);p.box(w+.06,.06,.48,(0,.45,0),col=STONE,layer=CONC,bev=.015);flowers(p,w-.3,.3,0,.44,0,['#d6637b','#f3ead8','#e0b23f'],int(w*4),7,.2)
    with at(p,3.9,0,2.4,-pi/2):
        p.box(1.5,.1,.6,(0,.05,0),col=DARK,layer=TIMBER,bev=.01);[p.box(.07,1.3,.5,(s*.74,.65,0),col=DARK,layer=TIMBER,bev=.01,sub=0) for s in(-1,1)];p.box(1.7,.07,.74,(0,1.32,0),(.08,0,0),col=GROOF,bev=.01,sub=0)
        for j in range(6):[p.cyl(.085,.085,.5,(-.60+i*.172+(j%2)*.06,.19+j*.165,0),(pi/2,0,0),seg=7,col=['#c69a68','#b98b5a','#d3ab78'][(i+j)%3]) for i in range(7)]
    for x,z,r in((-1.5,.2,.3),(1.9,-3.1,-.3)):table(p,x,z,.28,0,DARK,WOOD);[p.cyl(.035,.03,.13,(x+dx,.83,z+dz),seg=7,col='#e8b64c',rough=.2) for dx,dz in((.08,.05),(-.1,-.04))]
@prop
def bandstand(p): # a small stage for weekend music
    p.box(4.2,.3,2.6,(0,.15,0),col=WOOD,layer=DECK,bev=.02,sub=1.5);[post(p,sx*1.95,sz*1.15,2.5,.12,.3) for sx in(-1,1) for sz in(-1,1)];p.box(4.1,.2,2.5,(0,2.62,0),col=WHITE,bev=.02,sub=0);hip(p,4.2,2.6,2.85,.9,.35,GREEN,rough=.45);p.box(3.8,1.9,.06,(0,1.35,-1.1),col='#6e2624',rough=.95,bev=0)
    p.cyl(.28,.28,.34,(1.0,.62,-.5),(pi/2,0,0),seg=16,col=OX,rough=.35);p.cyl(.26,.26,.36,(1.0,.62,-.5),(pi/2,0,0),seg=16,col='#f5f1e4');p.cyl(.16,.16,.16,(.62,1.0,-.35),seg=12,col=OX);p.cyl(.17,.17,.01,(1.35,1.25,-.3),(.2,0,.1),seg=14,col=BRASS,metal=.9,rough=.2);p.rod((1.35,.3,-.3),(1.35,1.25,-.3),.012,seg=4,col=IRON)
    for s in(-1,1):p.box(.46,.9,.4,(s*1.75,.75,.95),col=IRON,rough=.7,bev=.02);p.cyl(.15,.15,.02,(s*1.75,.62,1.16),(pi/2,0,0),seg=14,col='#3a3f3d')
    p.rod((-.5,.3,.55),(-.5,1.72,.55),.014,seg=5,col=IRON);p.sph(.045,(-.5,1.76,.6),seg=7,ring=5,col='#33393a',metal=.5,rough=.4);[p.sph(.06,(x,2.56,1.28),seg=6,ring=4,col=c,emit=1.) for x,c in((-1.5,'#ffcf7a'),(-.9,'#ff9f6a'),(-.3,'#ffcf7a'),(.3,'#ff9f6a'),(.9,'#ffcf7a'),(1.5,'#ff9f6a'))]
# ---------- club repair
@prop
def workshop(p): # timber shed with an open bench front: vice, grips on pegs, shafts in barrels
    W=5.;D=4.2;p.box(W+.9,.12,D+1.6,(0,0,.1),col='#b9b2a2',layer=CONC,bev=.02);wall(p,W,2.6,0,.05,-D/2-.05,0,CREAM);wall(p,D,2.6,-W/2,.05,0,-pi/2,CREAM);wall(p,D,2.6,W/2,.05,0,pi/2,CREAM);wall(p,W-.3,2.6,0,.05,-D/2+.02,0,'#c9a878',TIMBER);[post(p,x,D/2-.1,2.65,.18) for x in(-W/2,W/2)];p.box(W+.2,.3,.16,(0,2.52,D/2-.1),col=WHITE,bev=.01);gable(p,W,D,2.75,1.35,.4,GROOF);cupola(p,1.2,4.0,0,.55,GREEN,False)
    for z,x0,x1 in((D/2-.55,-2.3,.6),):p.box(x1-x0,.10,.8,((x0+x1)/2,.95,z),col=WOOD,layer=TIMBER,turn=True,bev=.02);[p.box(.12,.9,.12,(x,.47,z+s*.3),col=DARK,bev=.01,sub=0) for x in(x0+.1,x1-.1) for s in(-1,1)];p.box(x1-x0-.3,.04,.6,((x0+x1)/2,.3,z),col=WOOD,bev=.01,sub=0)
    zb=D/2-.55;p.box(.24,.2,.3,(-1.7,1.1,zb),col='#3c6a8a',metal=.3,rough=.4,bev=.02);p.rod((-2.1,1.18,zb),(-.5,1.24,zb),.014,seg=5,col='#c9ccce',metal=.8,rough=.3);p.box(.09,.07,.08,(-2.12,1.18,zb),col='#3a3d40',metal=.8,bev=.01,sub=0);[p.cyl(.025,.03,.24,(-.2+k*.14,1.04,zb-.1+.06*(k%2)),(pi/2,0,.3*k),seg=6,col=c) for k,c in enumerate((RUB,OX,NAVY,GREEN))];p.box(.26,.06,.2,(.3,1.03,zb+.1),col=OX,bev=.01,sub=0)
    for k in range(13):x=-2.1+k*.35;p.rod((x,1.15,-D/2+.12),(x,2.15,-D/2+.08),.012,seg=4,col='#c9ccce' if k%3 else '#2a2c2e',metal=.7,rough=.3);p.rod((x,1.95,-D/2+.1),(x,2.17,-D/2+.08),.02,seg=5,col=[RUB,OX,NAVY,GREEN][k%4]);p.box(.10,.06,.06,(x+.03,1.16,-D/2+.15),col='#3a3d40',metal=.8,rough=.3,bev=.01,sub=0)
    for x,c in((1.35,WOOD),(1.95,DARK)):p.lathe([(.22,0),(.27,.35),(.22,.7),(.19,.7)],12,(x,.06,1.35),col=c,layer=TIMBER);[p.rod((x+math.cos(a)*.1,.3,1.35+math.sin(a)*.1),(x+math.cos(a)*.17,1.35,1.35+math.sin(a)*.17),.011,seg=4,col='#c9ccce',metal=.7,rough=.3) for a in(0,1.3,2.5,3.9,5.1)]
    p.cyl(.18,.18,.06,(-.9,.66,2.55),seg=12,col=OX,rough=.6);p.cyl(.025,.16,.6,(-.9,.34,2.55),seg=8,col=IRON);p.box(2.9,.5,.07,(0,2.95,D/2+.42),col=BRASS,metal=.7,rough=.35,bev=.01,sub=0);p.box(2.8,.42,.08,(0,2.95,D/2+.43),col=GREEN,rough=.45,bev=.01,sub=0);[p.box(.05,.3,.4,(s*1.1,2.72,D/2+.2),col=WHITE,bev=0,sub=0) for s in(-1,1)];bag(p,2.1,2.4,-.3,NAVY,.06);lantern(p,-2.5,2.1,D/2+.12,.18)
# ---------- spa
def pool(p,x,z,w,d,y=.1):
    p.box(w+.9,.16,d+.9,(x,y-.02,z),col='#e9e0c9',layer=FLAG,bev=.03,sub=1.5);p.box(w,.05,d,(x,y+.055,z),col='#3f9fb4',rough=.05,emit=.10,bev=0,sub=1.2)
    for i in range(3):p.box(w*.28,.012,.16,(x-w*.33,y+.083,z-d/2+.16+i*.2),col=['#a5dbe2','#8fd0da','#74c0ce'][i],rough=.05,emit=.1,bev=0,sub=0)
@prop
def spa(p): # long white pavilion with a glass gym and a plunge pool on the terrace. Fronts +z
    W=13.;D=6.5;base(p,W+.3,D+.3,0,-4.,.45,STONE,FLAG);room(p,W,D,3.2,0,-4.,.4,'#f3ecd9',PAINT)
    with at(p,0,0,-4.):hip(p,W,D,3.65,1.9,.6,SLATE)
    with at(p,0,0,-1.6,pi/2):gable(p,4.4,4.6,3.65,1.7,.4,SLATE,ends=False)
    p.box(4.6,3.2,.5,(0,2.0,-.55),col=WHITE,bev=.01);p.extrude([(-2.3,0),(2.3,0),(0,1.66)],.3,(0,3.6,-.45),col=WHITE);[column(p,x,.05,3.15,.16,.35) for x in(-2.1,-.9,.9,2.1)];p.box(4.7,.26,.9,(0,3.44,-.1),col=WHITE,bev=.02);p.box(5.0,.4,1.5,(0,.2,.2),col=STONE,layer=FLAG,bev=.02);steps(p,0,.9,2.2,2,.4);door(p,0,.42,-.28,1.7,2.3,0,'#5b7f78')
    for s,n in((1,3),):   # the gym: floor-to-ceiling glass, treadmills behind it
        p.box(3.7,2.5,.12,(4.3,1.85,-.72),col='#16201f',rough=.1,emit=.35,bev=0);[p.box(.08,2.6,.16,(2.45+k*1.24,1.85,-.68),col=WHITE,bev=0,sub=0) for k in range(4)];p.box(3.8,.08,.16,(4.3,2.5,-.68),col=WHITE,bev=0,sub=0)
        for k in range(3):x=3.05+k*1.24;p.box(.5,.1,.02,(x,.85,-.64),col='#3a4a46',bev=0,sub=0);p.box(.06,.9,.02,(x-.2,1.3,-.64),col='#8fb8ae',emit=.3,bev=0,sub=0);p.box(.4,.25,.02,(x,1.72,-.64),col='#a8e0cf',emit=.7,bev=0,sub=0)
    [window(p,x,1.0,-.73,1.2,1.8,0,2,3,'#5b7f78') for x in(-5.3,-3.5)];[window(p,sx*W/2,1.0,-2.6-i*2.6,1.2,1.7,sx*pi/2,2,3,'#5b7f78') for sx in(-1,1) for i in(0,1)];cupola(p,0,5.4,-4.,1.0,'#5b7f78')
    p.box(13.4,.12,6.2,(0,.02,4.2),col='#e2d7bd',layer=FLAG,bev=.02,sub=1.8);pool(p,1.6,4.6,6.2,3.0)
    for i,x in enumerate((-.8,1.0,2.8,4.6)):lounger(p,x,2.1,0,.08,[CREAM,'#dfe9e2'][i%2])
    umbrella(p,.1,2.0,1.1,2.3,.08,'#5b7f78',CREAM);umbrella(p,3.7,2.0,1.1,2.3,.08,'#5b7f78',CREAM)
    for x,z in((-4.6,3.2),):table(p,x,z,.45,.08,WHITE);[chair(p,x+math.sin(a)*.8,z+math.cos(a)*.8,a+pi,.08,WHITE,'#5b7f78') for a in(.4,2.5,4.6)];umbrella(p,x,z,1.25,2.35,.08,'#5b7f78',CREAM)
    hedge(p,13.2,.8,.55,0,.02,7.5,0,LEAF,2);hedge(p,.55,.8,5.6,-6.9,.02,4.3,0,LEAF,3);hedge(p,.55,.8,2.6,6.9,.02,6.0,0,LEAF,3);[(p.lathe([(.28,0),(.34,.5),(.36,.52)],12,(x,.08,1.35),col=WHITE),ball(p,.40,x,.85,1.35)) for x in(-3.0,3.0)];p.box(.7,.5,.3,(-2.6,.32,4.6),col=WOOD,layer=TIMBER,bev=.02);[p.cyl(.10,.10,.34,(-2.8+k*.2,.64,4.6),(pi/2,0,0),seg=9,col=c) for k,c in enumerate(('#f5f1e4','#cfe0d6','#f5f1e4'))]
@prop
def spa2(p): # hydrotherapy garden: a round pool under a pergola and a steam house, left of the pavilion in front
    p.cyl(3.0,3.0,.14,(0,.03,0),seg=34,col='#e2d7bd',layer=FLAG);p.lathe([(1.9,.05),(1.95,.1),(1.95,.48),(2.1,.52),(2.1,.60),(1.7,.60),(1.7,.5)],30,col=STONE,layer=CONC);p.cyl(1.72,1.72,.03,(0,.52,0),seg=28,col='#56b3c2',rough=.05,emit=.14)
    for i in range(8):
        a=i*pi/4+pi/8;column(p,math.cos(a)*2.55,math.sin(a)*2.55,2.5,.10,.08)
    p.tube([(math.cos(a)*2.55,2.66,math.sin(a)*2.55) for a in np.linspace(0,2*pi,25)[:-1]],.10,6,closed=True,col=WHITE);[p.box(5.5,.09,.09,(0,2.80,0),(0,i*pi/8,0),col=WHITE,bev=0,sub=0) for i in range(8)]
    for i in range(8):a=i*pi/4+pi/8;ball(p,.26,math.cos(a)*2.55,2.86,math.sin(a)*2.55,['#527f3d','#b07fc0'][i%2],9)
# ---------- members' lounge
@prop
def lounge(p): # brick house with tall arched windows and leather chairs on the terrace. Fronts +z
    W=12.;D=7.;H=3.7;base(p,W+.3,D+.3,0,-4.2,.5,STONE,FLAG);p.box(W,H,D,(0,.45+H/2,-4.2),col=BRK,layer=BRICK,bev=0,sub=1.5);p.box(W+.25,.30,D+.25,(0,3.94,-4.2),col=WHITE,bev=.02,sub=2.)
    with at(p,0,0,-4.2):hip(p,W,D,4.25,2.5,.5,SLATE)
    for x in(-4.6,-2.7,2.7,4.6):window(p,x,.95,-.70,1.2,2.1,0,2,4,None,arch=True,lit=.7)
    p.box(2.5,3.0,.5,(0,1.95,-.55),col=DARK,layer=TIMBER,bev=.02);door(p,0,.48,-.26,1.6,2.3,0,OX,WHITE);p.box(3.0,.14,1.5,(0,3.5,.0),col=GREEN,rough=.45,bev=.02);[p.rod((s*1.35,3.45,.65),(s*1.35,4.15,-.68),.025,seg=5,col=BRASS,metal=.8,rough=.3) for s in(-1,1)];p.box(3.0,.5,.08,(0,3.86,.05),col=DEEP,rough=.4,bev=.01);[lantern(p,s*1.25,2.5,-.18,.22) for s in(-1,1)]
    [window(p,sx*W/2,.95,-3.-i*2.5,1.2,2.0,sx*pi/2,2,4,None,arch=True,lit=.6) for sx in(-1,1) for i in(0,1)];chimney(p,-4.3,4.9,-5.,3.2,1.2,.9);chimney(p,4.3,4.9,-5.,3.2,1.2,.9);cupola(p,0,6.6,-4.2,.95,GREEN)
    p.box(12.4,.3,4.2,(0,.1,1.45),col='#b06a50',layer=PAVE,bev=.02,sub=1.8);p.box(12.6,.07,4.3,(0,.27,1.45),col=STONE,layer=FLAG,bev=.02,sub=1.8);steps(p,0,3.5,2.2,2,.28)
    for x in(-4.2,4.2):
        table(p,x,1.8,.42,.3,DARK,'#5a3826');[club_chair(p,x+math.sin(a)*1.05,1.8+math.cos(a)*1.0,a+pi,.3) for a in(.7,2.4,3.9,5.6)];p.lathe([(.06,0),(.065,.2),(.025,.27),(.025,.34)],8,(x,1.06,1.75),col='#8a4a1c',rough=.15);[p.cyl(.04,.035,.09,(x+dx,1.11,1.8+dz),seg=8,col='#d9a13c',rough=.1) for dx,dz in((.17,.1),(-.18,.08),(.05,-.2))]
    for s in(-1,1):hedge(p,4.4,.55,.5,s*3.9,.1,3.75,0,LEAF,2);p.lathe([(.3,0),(.36,.5),(.38,.54)],12,(s*1.55,.3,.9),col=WHITE);ball(p,.36,s*1.55,1.15,.9);ball(p,.22,s*1.55,1.65,.9)
@prop
def cigar(p): # the cigar terrace: a dark pergola, leather chairs, lanterns and a humidor cabinet. 6 x 5
    p.box(6.4,.14,5.4,(0,.02,0),col='#b06a50',layer=PAVE,bev=.02,sub=1.8);[p.box(.2,2.7,.2,(sx*2.9,1.4,sz*2.3),col=DARK,layer=TIMBER,bev=.015) for sx in(-1,1) for sz in(-1,1)];[p.box(6.6,.2,.16,(0,2.8,sz*2.3),col=DARK,layer=TIMBER,turn=True,bev=.01) for sz in(-1,1)];[p.box(.09,.16,5.5,(-3.0+i*.6,2.96,0),col=DARK,layer=TIMBER,bev=.01) for i in range(11)]
    for i in range(7):ball(p,.3,-2.9+.5*i,3.08,-2.3+.2*math.sin(i*2),['#527f3d','#3d6a34'][i%2],9,(1.2,.7,1))
    table(p,0,.2,.5,.08,DARK,'#5a3826');[club_chair(p,math.sin(a)*1.25,.2+math.cos(a)*1.2,a+pi,.08) for a in(.3,1.5,2.7,4.,5.2)];p.box(1.5,1.3,.45,(-1.9,.72,-2.0),col='#5a2f1c',layer=TIMBER,rough=.35,bev=.02);p.box(1.3,.9,.03,(-1.9,.85,-1.76),col='#ffd99a',emit=.5,rough=.1,bev=0);[p.box(1.3,.03,.05,(-1.9,.6+k*.25,-1.75),col=BRASS,metal=.8,rough=.3,bev=0,sub=0) for k in range(3)];[lantern(p,sx*1.5,2.35,0,.24) for sx in(-1,1)];[p.rod((sx*1.5,2.5,0),(sx*1.5,2.9,0),.012,seg=4,col=IRON) for sx in(-1,1)];p.cyl(.1,.1,.03,(.15,.85,.25),seg=10,col=BRASS,metal=.8,rough=.3)
# ---------- somewhere to stay
@prop
def cottage(p): # white clapboard cottage with a deep porch. Fronts +z
    W=7.2;D=5.2;base(p,W+.2,D+.2,0,-3.,.45,STONE,FLAG);room(p,W,D,2.8,0,-3.,.4,WHITE,SIDING)
    with at(p,0,0,-3.):gable(p,W,D,3.2,2.4,.45,GROOF,endcol=WHITE)
    p.box(W,.36,2.0,(0,.2,.5),col=BRK,layer=BRICK,bev=0);p.box(W+.2,.07,2.1,(0,.41,.5),col='#a58563',layer=DECK,bev=.02);slab(p,[(-W/2-.3,2.72,1.9),(W/2+.3,2.72,1.9),(W/2+.3,3.5,-.5),(-W/2-.3,3.5,-.5)],.10,GROOF);p.box(W+.3,.2,.12,(0,2.62,1.42),col=WHITE,bev=0);[post(p,x,1.38,2.15,.13,.42) for x in(-3.4,-1.15,1.15,3.4)];xrail(p,-3.35,-1.2,1.38,.42,.75);xrail(p,1.2,3.35,1.38,.42,.75);steps(p,0,1.55,1.8,2,.42)
    door(p,0,.43,-.38,1.05,2.1,0,OX,WHITE,True,False);[window(p,x,.95,-.38,1.2,1.45,0,2,3,GREEN,lit=.7) for x in(-2.2,2.2)];[window(p,sx*W/2,.95,-3.,1.2,1.4,sx*pi/2,2,3,GREEN) for sx in(-1,1)];[flowers(p,1.3,.24,x,.72,-.18,['#d6637b','#f3ead8'],9,4,.2) for x in(-2.2,2.2)]
    for x in(-1.9,1.9):
        with at(p,x,4.0,-1.35):p.box(1.2,1.1,1.5,(0,.5,-.5),col=WHITE,layer=SIDING,bev=0);window(p,0,.24,.26,.7,.7,0,2,2,lit=.7)
        with at(p,x,0,-2.0,pi/2):gable(p,2.1,1.2,5.05,.6,.2,GROOF,vent=False)
    chimney(p,2.5,4.2,-3.6,2.5,.85,.7);chair(p,-2.6,.55,.3,.45,WHITE,GREEN);table(p,-1.9,.45,.26,.45);chair(p,2.3,.55,-.3,.45,WHITE,GREEN);lantern(p,.95,2.15,-.25,.16);[flowers(p,2.9,.5,s*2.3,0,2.0,['#f3ead8','#c79bd0','#d6637b'],20,6,.3) for s in(-1,1)]
@prop
def lodge(p): # twelve rooms on two floors, a long veranda and three gables. Fronts +z
    W=17.;D=7.5;H=5.6;base(p,W+.3,D+.3,0,-4.2,.5,STONE,FLAG);room(p,W,D,H,0,-4.2,.45,WHITE,SIDING)
    with at(p,0,0,-4.2):gable(p,W,D,6.05,2.9,.5,SLATE,endcol=WHITE)
    for x in(-5.6,0,5.6):
        with at(p,x,0,-2.2,pi/2):gable(p,4.4,3.9,6.05,1.9,.35,SLATE,endcol=WHITE)
        p.box(3.9,1.2,.3,(x,5.5,-.3),col=WHITE,layer=SIDING,bev=0)
    for lv in(0,1):
        y=.5+lv*2.85
        for x in(-7.2,-5.6,-4.0,-1.9,1.9,4.0,5.6,7.2):window(p,x,y+.5,-.40 if lv==0 or abs(abs(x)-5.6)>1.9 else -.13,1.05,1.55,0,2,3,GREEN,lit=.7)
    door(p,0,.5,-.38,1.7,2.3,0,OX);window(p,0,3.85,-.13,1.6,1.5,0,3,3,GREEN,lit=.7)
    p.box(W,.42,2.4,(0,.22,.8),col=BRK,layer=BRICK,bev=0);p.box(W+.2,.07,2.5,(0,.46,.8),col='#a58563',layer=DECK,bev=.02);slab(p,[(-W/2-.3,2.95,2.5),(W/2+.3,2.95,2.5),(W/2+.3,3.55,-.45),(-W/2-.3,3.55,-.45)],.11,GREEN,PAINT,rough=.42,metal=.25);p.box(W+.3,.22,.14,(0,2.84,1.92),col=WHITE,bev=0);[column(p,-W/2+.3+i*(W-.6)/8,1.88,2.28,.11,.48) for i in range(9)];[xrail(p,a,b,1.88,.48,.8) for a,b in((-8.2,-1.2),(1.2,8.2))];steps(p,0,2.05,2.1,3,.48)
    [chimney(p,s*7.0,6.9,-4.6,3.2,1.1,.85) for s in(-1,1)];cupola(p,0,8.75,-4.2,1.2);[window(p,sx*W/2,1.0+2.85*l,-2.8-i*2.6,1.1,1.55,sx*pi/2,2,3,GREEN,lit=.6) for sx in(-1,1) for i in(0,1) for l in(0,1)]
    for x in(-6.5,-4.6,4.6,6.5):chair(p,x-.4,.9,.2,.5,WHITE,GREEN);chair(p,x+.5,.9,-.2,.5,WHITE,GREEN)
    [flowers(p,6.6,.55,s*4.8,0,2.55,['#f3ead8','#d6637b','#c79bd0'],26,6,.32) for s in(-1,1)]
