# The city club's own things: tall range poles and lights, objects to hit, food trucks, the big screen, Skyline mini golf, the food hall, the hotel and the metro station.
from arch import *
from m_range import wheel
from m_club import car
import m_play as mp
from m_play import bulbs,rock,lane,lounger,club_chair,FELT,SAND,WATER,along,spots
import garden as gd
from m_city import panes,mass,parapet,bands,cornice,tank,ac,bulk,vents,green,store,STEEL,COPPER,PANE,LIME,BR1,BR3,BR4,GREYC,GRAV,AWN
ALL={};NOGROUND=set()
def prop(f=None,air=False):
    def g(f):
        p=Prop(f.__name__);f(p);ALL[f.__name__]=p
        if air:NOGROUND.add(f.__name__)
        return f
    return g(f) if f else g
BLK='#1b1f22';INK='#22303a';NEON=['#ff5a7a','#4fd0e0','#ffd25a','#9be36a','#c78bff']
# ---------- the range
@prop
def citypole(p): # lattice-topped steel pole, 28 m, for the net round the range
    p.cyl(.16,.34,28.,(0,14,0),seg=8,col='#3d474c',rough=.5,metal=.4);p.box(1.3,.7,1.3,(0,.3,0),col=GREYC,layer=CONC,bev=.03,sub=0);p.sph(.24,(0,28.2,0),seg=7,ring=5,col=BRASS,metal=.8,rough=.3)
@prop
def citylight(p): # tall light mast with a curved rack; lamps face +z
    p.cyl(.15,.36,24.,(0,12,0),seg=9,col='#3d474c',rough=.5,metal=.4);p.box(1.4,.8,1.4,(0,.35,0),col=GREYC,layer=CONC,bev=.03,sub=0)
    for y in(22.6,23.7,24.8):
        p.tube([(-2.6,y,-.5),(-1.3,y,.0),(0,y,.15),(1.3,y,.0),(2.6,y,-.5)],.07,5,col='#3d474c')
        for i in range(5):x=-2.2+i*1.1;z=.25-abs(x)**2*.1;p.box(.8,.6,.22,(x,y,z),(.5,-x*.16,0),col='#2a3236',rough=.4,bev=0,sub=0);p.box(.7,.5,.03,(x,y-.06,z+.13),(.5,-x*.16,0),col='#fff4da',emit=1.,bev=0,sub=0)
@prop
def ringdish(p): # a tilted round target with a lit rim, 4.5 m across, face to -z
    for s in(-1,1):p.rod((s*1.2,0,2.3),(s*1.,2.75,1.0),.07,seg=6,col=STEEL);p.rod((s*1.1,0,-.5),(s*1.1,.55,-.75),.06,seg=6,col=STEEL)
    p.rod((-1.2,.1,2.25),(1.2,.1,2.25),.06,seg=6,col=STEEL);t=(-.951,0,0)
    for r,c,k in((2.25,'#f4f1e6',0),(1.75,'#b8402c',1),(1.2,'#f4f1e6',2),(.65,'#1f3350',3)):p.cyl(r,r,.05,(0,1.75+.58*.03*k,-.81*.03*k),t,seg=26,col=c,rough=.6)
    p.tube([(math.cos(a)*2.3,1.75+math.sin(a)*2.3*.814,math.sin(a)*2.3*.581) for a in np.linspace(0,2*pi,27)[:-1]],.08,5,closed=True,col='#ffdf9e',emit=1.)
@prop
def icecream(p): # ice cream van with a giant cone on the roof. Drives to +z
    p.box(2.1,2.1,4.3,(0,1.55,-.5),col='#f6efdd',rough=.38,bev=.12,sub=0);p.box(2.05,1.,1.3,(0,1.,2.1),col='#f6efdd',rough=.38,bev=.14,sub=0);p.sheet([(-.95,1.5,2.5),(.95,1.5,2.5),(.9,2.4,1.68),(-.9,2.4,1.68)],col=PANE,rough=.08);p.box(2.13,.45,4.2,(0,.85,-.5),col='#e58a9a',rough=.5,bev=0,sub=0);p.box(2.13,.55,.9,(0,2.05,1.1),col=PANE,rough=.08,bev=0,sub=0)
    for s in(-1,1):p.box(.05,.95,1.9,(s*1.06,1.95,-.9),col='#2b211c',bev=0,sub=0);p.box(.06,.16,1.8,(s*1.08,2.32,-.9),col='#fff0cf',emit=.9,bev=0,sub=0);p.box(.4,.05,2.,(s*1.22,1.42,-.9),col=WOOD,bev=.01,sub=0);p.sheet([(s*1.06,2.5,.1),(s*1.06,2.5,-1.9),(s*1.9,2.25,-1.9),(s*1.9,2.25,.1)],col='#e58a9a',double=True);[wheel(p,s*.96,.36,z,.36,.24,'#f1e8d2') for z in(1.7,-1.9)];p.box(.3,.2,.05,(s*.72,1.05,2.77),col='#fff6dc',emit=.4,bev=0,sub=0)
    p.lathe([(.05,0),(.72,1.5),(.78,1.55),(.78,1.66),(.6,1.66)],14,(0,2.6,-.7),col='#d69a56',layer=MESH);p.lathe([(.05,0),(.70,1.5),(.76,1.55),(.76,1.66)],14,(0,2.6,-.7),col='#d69a56')
    for y,r,c in((4.45,.82,'#fff6e6'),(5.1,.64,'#fbe0e2'),(5.65,.42,'#fff6e6')):p.sph(r,(0,y,-.7),seg=14,ring=7,sc=(1,.72,1),col=c,rough=.6)
    p.sph(.17,(.1,6.05,-.7),seg=8,ring=6,col='#c8322b',rough=.3);p.rod((-.3,5.5,-.7),(-.85,6.5,-1.0),.08,seg=6,col='#8a5a34')
@prop
def decker(p): # an old double-decker bus. Drives to +z, 9.6 m
    C='#2f6b52';p.box(2.5,1.9,9.4,(0,1.45,0),col=C,rough=.3,bev=.14,sub=0);p.box(2.46,1.9,9.2,(0,3.2,-.05),col=C,rough=.3,bev=.18,sub=0);p.box(2.3,.12,8.8,(0,4.18,-.05),col='#efe6cf',rough=.5,bev=.05,sub=0)
    for y,h in((1.95,.8),(3.45,.8)):
        for s in(-1,1):[p.box(.05,h,1.15,(s*1.25,y,-3.6+i*1.42),col=PANE,rough=.1,emit=.9,bev=0,sub=0) for i in range(6)]
        for s in(-1,1):p.box(2.,h,.05,(0,y,s*4.66 if y>3 else s*4.72),col=PANE,rough=.1,emit=.6,bev=0,sub=0)
    for y in(1.3,2.62):p.box(2.56,.13,9.3,(0,y,0),col='#efe6cf',bev=0,sub=0)
    p.box(1.5,.36,.06,(0,2.72,4.72),col='#ffcf70',emit=1.,bev=0,sub=0);p.box(.05,.55,5.4,(1.28,2.62,-.2),col='#c9a24e',rough=.5,bev=0,sub=0);p.box(.05,.55,5.4,(-1.28,2.62,-.2),col='#c9a24e',rough=.5,bev=0,sub=0)
    for s in(-1,1):[wheel(p,s*1.12,.48,z,.48,.3,'#efe6cf') for z in(2.9,-2.8)];p.cyl(.17,.17,.06,(s*.85,.95,4.72),(pi/2,0,0),seg=10,col='#fff6dc',emit=.5)
@prop
def piano(p): # a grand piano hanging from a crane. Foot of the crane at the origin, the piano 9 m out along -x
    Y='#e0a52e'
    p.box(4.2,.5,4.2,(0,.25,0),col=GREYC,layer=CONC,bev=.03,sub=0)
    def lat(a,b,w,n):
        a=np.array(a,float);b=np.array(b,float);d=b-a;L=np.linalg.norm(d);d/=L;u=np.cross(d,(0,0,1.) if abs(d[2])<.9 else (1.,0,0));u/=np.linalg.norm(u);v=np.cross(d,u);c=[(u*i+v*j)*w/2 for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]
        for q in c:p.rod(a+q,b+q,.07,seg=4,col=Y)
        for k in range(n):
            s=a+d*L*k/n;e=a+d*L*(k+1)/n
            for i in range(4):j=(i+1)%4;p.rod(s+c[i if k%2 else j],e+c[j if k%2 else i],.04,seg=4,col=Y)
    lat((0,.5,0),(0,16,0),1.3,10);lat((3.6,16.3,0),(-12,16.3,0),1.1,10);p.box(1.7,1.7,1.5,(0,15.,1.3),col=Y,rough=.5,bev=.05,sub=0);p.box(1.5,.9,.05,(0,15.2,2.07),col=PANE,rough=.1,bev=0,sub=0);p.box(2.2,1.5,1.6,(4.,15.6,0),col=GREYC,layer=CONC,bev=.03,sub=0);lat((0,16.8,0),(0,19,0),.5,2)
    p.rod((0,19,0),(-10,16.9,0),.03,seg=4,col=BLK);p.rod((0,19,0),(3.5,16.9,0),.03,seg=4,col=BLK);p.rod((-9,16,0),(-9,9.3,0),.04,seg=4,col=BLK);p.sph(.2,(-9,9.3,0),seg=8,ring=5,col=Y)
    with at(p,-9,4.2,0,.5):
        o=[(-1.5,-1.3),(1.5,-1.3),(1.5,.0),(1.2,.9),(.5,1.25),(-.1,1.7),(-.5,2.6),(-1.1,2.9),(-1.5,2.5)];P=[(a*1.15,-b*1.15) for a,b in o][::-1]
        p.extrude(P,.75,(0,1.4,0),(-pi/2,0,0),col='#14181a',rough=.12);p.extrude(P,.1,(.0,2.9,.0),(-pi/2+.0,0,.55),col='#14181a',rough=.1);p.box(3.3,.16,.9,(0,1.35,-1.9),col='#14181a',rough=.12,bev=.02,sub=0);p.box(2.9,.1,.5,(0,1.48,-1.9),col='#f8f5ec',rough=.3,bev=0,sub=0);[p.box(.07,.09,.3,(-1.35+i*.2,1.55,-1.8),col='#14181a',bev=0,sub=0) for i in range(14) if i%7 not in(2,6)]
        for x,z in((-1.3,-1.2),(1.3,-1.2),(-.9,2.3)):p.cyl(.09,.14,1.1,(x,.5,z),seg=8,col='#14181a',rough=.15)
        for x,z in((-1.5,-1.2),(1.5,-1.2),(1.2,1.),(-1.2,2.6)):p.rod((x,1.8,z),(0,5.,0),.03,seg=4,col='#c8a060')
@prop
def wreckring(p): # low ring of sandbags and posts marking a thing to hit, radius 1
    for i in range(18):a=i*pi/9;p.box(.3,.10,.13,(math.cos(a),.05,math.sin(a)),(0,-a+pi/2,0),col=['#e8d9a8','#b8402c'][i%2],bev=.02,sub=0)
# ---------- food trucks. Counter on +z
def foodtruck(p,c,c2,sign):
    p.box(5.4,2.2,2.3,(-.3,1.65,0),col=c,rough=.4,bev=.10,sub=0);p.box(1.5,1.5,2.2,(3.1,1.2,0),col=c,rough=.4,bev=.16,sub=0);p.box(.06,.8,1.8,(3.84,1.65,0),col=PANE,rough=.08,bev=0,sub=0);[p.box(.9,.65,.04,(3.1,1.6,s*1.11),col=PANE,rough=.08,bev=0,sub=0) for s in(-1,1)];p.box(5.3,.4,2.34,(-.3,.85,0),col=c2,rough=.5,bev=0,sub=0)
    p.box(3.,1.05,.1,(-.5,2.,1.12),col='#2b211c',bev=0,sub=0);p.box(2.9,.2,.04,(-.5,2.4,1.18),col='#fff0cf',emit=1.,bev=0,sub=0);p.box(3.2,.06,.55,(-.5,1.44,1.4),col=WOOD,layer=TIMBER,turn=True,bev=.01,sub=0);awning(p,-.5,2.66,1.16,3.2,1.2,.45,c2,CREAM);p.box(4.4,.7,.16,(-.5,3.15,.9),col=c2,rough=.5,bev=.03,sub=0);p.box(4.1,.46,.03,(-.5,3.15,1.),col=sign,emit=.9,bev=0,sub=0);p.box(1.1,.4,1.1,(-1.9,2.95,-.4),col='#b9bab5',metal=.4,rough=.4,bev=.03,sub=0)
    for x in(-2.1,2.3):[wheel(p,x,.38,s*.98,.38,.26,'#c9ccce') for s in(-1,1)] if False else [p.cyl(.38,.38,.26,(x,.38,s*1.02),(pi/2,0,0),seg=14,col=RUB) or p.cyl(.2,.2,.28,(x,.38,s*1.02),(pi/2,0,0),seg=10,col='#c9ccce',metal=.5,rough=.4) for s in(-1,1)]
    for x in(-3.4,2.7):table(p,x,3.,.36,0,STEEL,WOOD);[p.cyl(.17,.17,.05,(x+math.cos(a)*.75,.48,3+math.sin(a)*.75),seg=10,col=c2) or p.rod((x+math.cos(a)*.75,0,3+math.sin(a)*.75),(x+math.cos(a)*.75,.48,3+math.sin(a)*.75),.03,seg=5,col=STEEL) for a in(.6,2.6,4.7)]
@prop
def truck1(p):foodtruck(p,'#c9502f','#23412f','#ffdf9e');p.lathe([(.5,0),(.62,.25),(.62,.5),(.5,.75),(0,.8)],14,(1.2,3.,0),(0,0,.25),col='#e8b64c');p.sph(.5,(1.1,3.5,0),seg=10,ring=6,sc=(1.1,.35,1),col='#7fa845')
@prop
def truck2(p):foodtruck(p,'#2c7a78','#efe6cf','#ffb27a');[p.lathe([(.44,0),(.5,.2),(.3,.48),(.08,.6),(0,.62)],12,(x,2.8,-.1),col='#f6efdf') for x in(.5,1.5)];p.cyl(.95,.95,.25,(1.,2.86,-.1),seg=18,col='#b98b5a',layer=TIMBER)
@prop
def truck3(p):foodtruck(p,'#3a3f6b','#e0a52e','#c9f0ff');[p.tube([(1.+math.cos(a)*.55,3.45+math.sin(a)*.55,0) for a in np.linspace(0,2*pi,15)[:-1]],.24,8,closed=True,col='#e58a9a',rough=.4)]
@prop
def stringpost(p): # posts and strings of lights over the trucks, 12 x 22 m
    Q=[(-5.5,-10.5),(5.5,-10.5),(5.5,-3.5),(-5.5,-3.5),(-5.5,3.5),(5.5,3.5),(5.5,10.5),(-5.5,10.5)]
    for x,z in Q:p.cyl(.05,.08,4.6,(x,2.3,z),seg=7,col=BLK);p.cyl(.34,.4,.45,(x,.22,z),seg=12,col=GREYC,layer=CONC)
    for a,b in((0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(7,4),(3,0),(0,2),(3,5),(4,6)):bulbs(p,(Q[a][0],4.5,Q[a][1]),(Q[b][0],4.5,Q[b][1]),12,.6,.075)
# ---------- the big screen: 15 x 8.4 m, faces +z; the picture is drawn by the game
@prop
def bigscreen(p):
    for x in(-6.8,6.8):p.box(.5,11.6,.5,(x,5.8,-.6),col=STEEL,bev=0,sub=0);p.rod((x,9.5,-.8),(x,0,-4.2),.13,seg=6,col=STEEL);p.box(1.2,.5,5.,(x,.25,-2.2),col=GREYC,layer=CONC,bev=.02,sub=0)
    for y in(2.9,6.9,11.2):p.box(13.6,.24,.24,(0,y,-.75),col=STEEL,bev=0,sub=0)
    p.box(15.8,9.2,.5,(0,7.2,0),col=BLK,rough=.4,bev=.05,sub=0);p.box(15.,8.44,.05,(0,7.2,.26),col='#0c1a20',rough=.2,emit=.02,bev=0,sub=0);p.box(15.8,.1,.1,(0,11.85,.25),col=BRASS,metal=.8,rough=.3,bev=0,sub=0)
    for s in(-1,1):
        for k in range(4):p.box(1.1,.7,.7,(s*8.9,9.4-k*.78,.2),(.05*k,-s*.2,0),col=BLK,rough=.5,bev=.03,sub=0)
        p.rod((s*8.9,11.9,.0),(s*8.9,9.7,.1),.05,seg=4,col=STEEL);p.box(1.6,.2,.2,(s*8.2,11.9,0),col=STEEL,bev=0,sub=0)
@prop
def citystage(p): # the stage below the screen, 13 x 5
    p.box(13.,1.1,5.,(0,.55,3.),col=BLK,bev=.02,sub=0,top=DECK,tcol='#8a6a48');p.box(13.06,.12,.06,(0,1.02,5.52),col='#ffdf9e',emit=1.,bev=0,sub=0)
    for s in(-1,1):[p.box(1.5,.25,.5,(s*7.2,.14+k*.25,4.4-k*.45),col=BLK,bev=0,sub=0) for k in range(4)];[p.box(1.2,1.2,1.,(s*5.6,1.7+k*1.2,1.4),col='#26292b',rough=.5,bev=.03,sub=0) for k in range(2)]
    for x,c in((-2.6,'#7a2a28'),(0,'#b8742f')):p.rod((x,1.1,4.2),(x,2.55,4.2),.02,seg=4,col=STEEL);p.sph(.05,(x,2.6,4.2),seg=6,ring=4,col=BLK)
    p.cyl(.5,.5,.5,(1.6,1.75,1.9),(pi/2,0,0),seg=16,col=OX,rough=.35);[p.cyl(.28,.28,.3,(1.6+d,2.1,2.2),seg=12,col=OX,rough=.35) for d in(-.75,.75)];[p.cyl(.34,.34,.02,(1.6+d,2.75,1.8),(.2,0,d*.1),seg=14,col=BRASS,metal=.9,rough=.2) for d in(-1.1,1.1)];p.box(1.8,.14,.5,(-4.6,1.95,2.6),col=BLK,bev=.02,sub=0);p.box(1.7,.04,.2,(-4.6,2.04,2.7),col=WHITE,bev=0,sub=0)
    for x in(-5.,-1.7,1.7,5.):p.box(.34,.3,.3,(x,1.25,5.3),(-.6,0,0),col=BLK,bev=.02,sub=0)
@prop
def rugs(p): # picnic rugs and deckchairs on the lawn, 14 x 12 m
    g=np.random.default_rng(4);C=['#b8402c','#23412f','#c9962e','#1f3350','#8a5a7a']
    for i in range(14):
        x=-6.+(i%5)*3.+g.uniform(-.4,.4);z=-4.5+(i//5)*3.8+g.uniform(-.5,.5);a=g.uniform(-.3,.3)
        if i%3==2:[lounger(p,x+d*.8,z,pi+a,0,[CREAM,C[i%5]][d]) for d in(0,1)]
        else:
            with at(p,x,0,z,a):p.box(1.9,.03,1.6,(0,.02,0),col=C[i%5],bev=0,sub=0);[p.box(1.9,.035,.12,(0,.02,-.55+k*.36),col=CREAM,bev=0,sub=0) for k in range(4)];p.box(.4,.28,.3,(.5,.15,.3),col='#b98b5a',layer=TIMBER,bev=.02,sub=0)
# ---------- Skyline mini golf: the winding garden of the other clubs (putt.py), dressed as a small city. Nine lanes at first, nine more round the harbour, then the lights
PAVER='#9a948a';STEP='#d8d2c4';BLUE='#2f6f86';CITYF=['#c79bd0','#f3ead8','#e0b23f','#7f9fd6','#d6637b'];SPLIT=gd.smooth([(-10.25,1.0),(-6.6,2.0),(-2.4,2.5),(2.4,2.4),(6.4,1.3),(9.75,.1)],4)
def halves():   # the lawn cut in two along a soft line below the first nine lanes
    E=[np.array(q) for q in gd.EDGE];a,b=SPLIT[0],SPLIT[-1];i=int(np.argmin([np.hypot(*(q-a)) for q in E]));j=int(np.argmin([np.hypot(*(q-b)) for q in E]));i,j=min(i,j),max(i,j);west=E[:i];east=E[j+1:];S=[np.array(q) for q in SPLIT];return west+S+east,S[::-1]+E[i:j+1]
def citylane(p,i):lane(p,i,[FELT,BLUE][i%2],STEP,INK)
def tower(p,x,z,w,h,k,d=None,ry=0,y=.0):   # a toy skyscraper, lit windows and all
    d=d or w
    with at(p,x,y,z,ry):
        c=['#c7b892','#8a4738','#7f95a0','#d9cdb4','#3f464b','#a0614a'][k%6];p.box(w,h,d,(0,h/2,0),col=c,layer=[CONC,BRICK,PAINT,CONC,PAINT,BRICK][k%6],rough=.6,bev=0,sub=0);n=max(2,round(w/.32));m=max(2,int(h/.42));panes(p,w,d,.12,(h-.2)/m,m,n,max(2,round(d/.32)),.2,.24,off=.012,emit=1.,rough=.1)
        if k%3==0:p.box(w*.66,h*.16,d*.66,(0,h*1.08,0),col=c,bev=0,sub=0);p.lathe([(w*.2,0),(w*.08,h*.12),(0,h*.3)],6,(0,h*1.16,0),col=COPPER,rough=.6)
        elif k%3==1:tank(p,0,h,0,.22)
        else:p.box(w*1.06,.06,d*1.06,(0,h,0),col=LIME,bev=0,sub=0);p.rod((w*.2,h,0),(w*.2,h+.8,0),.015,seg=4,col='#c9503a')
def corner(p,x,z,r,k,g):   # one gap in the plan: a toy tower in a clipped bed, or only planting
    if r>.62 and k%5 in(0,2,3):
        n=7;q=r*.98;gd.flat(p,[(x+math.cos(t)*q,z+math.sin(t)*q) for t in np.linspace(0,2*pi,15)[:-1]],.055,gd.SOIL,0,1.,.05);w=min(1.5,r*.95);ry=[0,.5,-.35,.2][k%4];tower(p,x,z,w,w*g.uniform(1.7,2.7),k,ry=ry,y=.05);a0=g.uniform(0,6)
        for i in range(n):
            a=a0+i*2*pi/n;c=math.cos(a)*r*.82,math.sin(a)*r*.82
            (gd.orb(p,r*.19,x+c[0],.16,z+c[1],[LEAF,LEAF2][i%2],8) if i%2 else gd.clump(p,x+c[0],z+c[1],r*.22,[CITYF[k%5],CITYF[(k+2)%5]],k*7+i))
    else:gd.bed(p,x,z,r,k*3+2,CITYF)
@prop
def sky1(p):
    g=np.random.default_rng(3);N,_=halves();gd.flat(p,N,.035,'#7b9c52');gd.paths(p,gd.ROADS[:1],PAVER,PAVE,STEP);[citylane(p,i) for i in range(9)];gd.ribbon(p,gd.BROOK[:-12],gd.SW);gd.banks(p,gd.BROOK[:-12],gd.SW+.1,5,.58,.18,skip=[(-.75,.2,1.25),(.1,-4.4,.5)]);mp.footbridge(p,-.72,.2,.06,1.5,1.25)
    R=[q for q in gd.rim()];k=next(i for i,q in enumerate(R) if q[1]>.6);e=next(i for i in range(len(R)-1,0,-1) if R[i][1]>-.2);gd.border(p,R[:k],1,LEAF,CITYF);gd.border(p,R[e+1:],4,LEAF,CITYF)
    for i,(x,z,r) in enumerate(spots([(6.3,-25.5,1.0),(3.0,-18.3,1.25)],-99,.3)):corner(p,x,z,r,i,g)
    # downtown: a square of towers on a stone step where the other clubs have their hill
    gd.flat(p,gd.HILL,.16,'#b9b2a4',PAVE,.9,.16);gd.sweep(p,gd.HILL+gd.HILL[:1],[(-.1,0),(-.1,.2),(.1,.2),(.1,0)],STEP,CONC,.9)
    for i,(x,z,w,h,k) in enumerate(((-1.05,-6.5,.95,2.5,1),(.95,-6.2,1.0,1.7,2),(-1.15,-8.5,.9,3.5,2),(1.15,-8.6,.95,3.0,5),(-1.0,-10.6,.95,2.2,3),(1.05,-10.9,.85,2.6,4),(.05,-12.0,.8,1.5,1))):tower(p,x,z,w,h,k,ry=[.1,-.12,0,.08][i%4],y=.16)
    with at(p,0,.16,-8.9):
        for i,(w,h,y) in enumerate(((1.25,3.0,0),(.95,1.5,3.0),(.66,.9,4.5))):p.box(w,h,w,(0,y+h/2,0),col='#cfc4a8',layer=CONC,rough=.7,bev=0,sub=0);m=int(h/.36);panes(p,w,w,y+.1,(h-.1)/m,m,max(2,round(w/.26)),max(2,round(w/.26)),.15,.22,off=.012,emit=1.,rough=.1);p.box(w*1.08,.07,w*1.08,(0,y+h,0),col=LIME,bev=0,sub=0)
        p.lathe([(.28,0),(.2,.5),(.09,.9),(.05,1.0),(0,1.9)],8,(0,5.4,0),col=COPPER,rough=.5)
    for q in((-.05,-5.0),(-1.5,-5.3),(1.35,-4.9)):gd.orb(p,.24,q[0],.36,q[1],LEAF,9)
    x,z,a=along(5,.36)
    with at(p,x,.1,z,a):   # a tunnel straight through a tower
        for s in(-1,1):p.box(.55,2.2,1.1,(s*1.02,1.1,0),col='#c7b892',layer=CONC,bev=0,sub=0)
        p.box(2.6,1.5,1.1,(0,1.75,0),col='#c7b892',layer=CONC,bev=0,sub=0);panes(p,2.6,1.1,1.15,.45,3,7,3,.22,.27,off=.012,emit=1.,rough=.1);p.box(1.6,.9,.9,(0,2.95,0),col='#c7b892',layer=CONC,bev=0,sub=0);p.lathe([(.5,0),(.16,.5),(0,1.7)],8,(0,3.4,0),col=COPPER)
    x,z,a=along(4,.5)
    with at(p,x+.0,.1,z,a):p.box(.6,.34,1.15,(.0,.28,0),col='#e9a91c',rough=.4,bev=.05,sub=0);p.box(.52,.25,.6,(0,.54,-.05),col='#e9a91c',rough=.4,bev=.05,sub=0);p.box(.54,.17,.44,(0,.55,-.05),col=PANE,rough=.1,bev=0,sub=0);p.box(.24,.09,.1,(0,.72,-.05),col='#fff4d8',emit=1.,bev=0,sub=0);[p.cyl(.12,.12,.1,(s*.28,.14,q),(0,0,pi/2),seg=9,col=RUB) for s in(-1,1) for q in(-.35,.35)]
    with at(p,3.0,0,-18.3):p.cyl(.95,1.0,.12,(0,.06,0),seg=18,col=STEP,layer=CONC);p.lathe([(.62,.1),(.62,.22),(.46,.32),(.44,1.7),(.56,1.78),(.56,1.9),(.4,2.25),(.14,2.5),(0,2.56)],14,(0,0,0),col='#b8402c',rough=.45);p.cyl(.2,.2,1.5,(0,1.3,0),(0,0,pi/2),seg=10,col='#b8402c',rough=.45);p.cyl(.24,.24,.3,(0,1.3,.5),(pi/2,0,0),seg=10,col='#b8402c',rough=.45)   # hydrant as tall as a house
    x,z,a=along(7,.5)
    with at(p,x,0,z,a):   # a little suspension bridge over the lane
        for s in(-1,1):
            p.box(.16,2.6,.2,(s*1.0,1.3,0),col='#a04a34',bev=0,sub=0);p.box(.14,.14,2.9,(s*1.0,1.05,0),col='#a04a34',bev=0,sub=0);p.tube([(s*1.0,1.1+(1-abs(t))**2*1.4,t*1.45) for t in np.linspace(-1,1,9)],.025,4,col='#a04a34')
        for y in(1.05,2.5):p.box(2.1,.13,.18,(0,y,0),col='#a04a34',bev=0,sub=0)
    mp.sandtrap(p,3,.46,.2);mp.sandtrap(p,1,.72,-.3,.34);mp.mound(p,9,.55);mp.mound(p,2,.5);x,z,a=along(6,.5);tower(p,x,z,.6,1.5,2,ry=a,y=.1);x,z,a=along(8,.5)
    with at(p,x,.1,z,a):   # two subway cars to putt between
        for s in(-1,1):p.box(.42,.62,1.9,(s*.62,.38,0),col='#c9ced0',metal=.5,rough=.35,bev=.05,sub=0);p.box(.44,.2,1.6,(s*.62,.5,0),col=PANE,emit=1.,rough=.1,bev=0,sub=0);p.box(.43,.07,1.9,(s*.62,.24,0),col=['#c9503a','#2c7a78'][s>0],bev=0,sub=0)
    with at(p,5.9,0,-28.3):   # ticket kiosk shaped like a little subway entrance
        p.box(3.6,.12,3.2,(0,0,.3),col='#b8ae98',layer=PAVE,bev=.02,sub=0);p.box(2.5,2.3,1.7,(0,1.15,-.3),col=INK,rough=.5,bev=.03,sub=0);p.box(1.6,.9,.05,(0,1.6,.56),col='#2a221a',bev=0,sub=0);p.box(1.5,.34,.03,(0,1.84,.59),col='#fff2d0',emit=.9,bev=0,sub=0);p.box(1.8,.06,.4,(0,1.13,.72),col=WOOD,layer=TIMBER,turn=True,bev=.01,sub=0);p.box(2.9,.5,.16,(0,2.65,.5),col=BRASS,metal=.6,rough=.35,bev=.02,sub=0);p.box(2.6,.34,.04,(0,2.65,.6),col='#fff4d8',emit=1.,bev=0,sub=0);[p.cyl(.05,.05,2.4,(s*1.5,1.2,1.2),seg=6,col=BLK) or p.sph(.2,(s*1.5,2.5,1.2),seg=10,ring=7,col='#9be3a0',emit=1.) for s in(-1,1)]
@prop
def skyend(p): # while there are only nine lanes: the hedge along the cut, and a round basin where the stream ends
    S=np.array(SPLIT);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(S,axis=0),axis=1))];d=np.arange(0,s[-1],.5);Q=np.c_[np.interp(d,s,S[:,0]),np.interp(d,s,S[:,1])];k=int(np.argmin(np.hypot(Q[:,0]+1.9,Q[:,1]-2.4)))
    gd.hedgeline(p,Q[1:k-3],seed=2);gd.hedgeline(p,Q[k+4:-1],seed=3);p.cyl(1.35,1.4,.34,(-1.95,.14,1.75),seg=22,col=STEP,layer=CONC);p.cyl(1.14,1.14,.03,(-1.95,.31,1.75),seg=22,col=gd.WATER,rough=.07);p.lathe([(.3,0),(.14,.3),(.1,.75),(.5,.95),(.55,1.02),(.1,1.0)],14,(-1.95,.3,1.75),col=STEP,rough=.6)
@prop
def sky2(p):
    g=np.random.default_rng(6);_,S=halves();gd.flat(p,S,.035,'#7b9c52');gd.paths(p,gd.ROADS[1:],PAVER,PAVE,STEP,.054);[citylane(p,i) for i in range(9,18)];gd.ribbon(p,gd.BROOK[-13:],gd.SW);gd.banks(p,gd.BROOK[-13:],gd.SW+.1,7,.58,.18,skip=[(.2,7.6,.9)])
    mp.island(p,[(.2,7.3,.9)]);R=[q for q in gd.rim()];k=next(i for i,q in enumerate(R) if q[1]>.6);e=next(i for i in range(len(R)-1,0,-1) if R[i][1]>-.2);gd.border(p,R[k:e+1],2,LEAF,CITYF)
    for i,(x,z,r) in enumerate(spots([(1.5,18.6,1.9),(-3.9,5.4,1.62)],.3,99)):corner(p,x,z,r,i+1,g)
    with at(p,-3.15,0,15.4):   # the harbour: a tall lady of copper on her island
        p.cyl(1.0,1.15,.34,(0,.15,0),seg=10,col='#b9b2a4',layer=CONC);p.box(1.15,.9,1.15,(0,.72,0),col=LIME,layer=CONC,bev=.02,sub=0);p.box(.84,.7,.84,(0,1.5,0),col=LIME,layer=CONC,bev=.02,sub=0);p.lathe([(.46,0),(.4,1.0),(.3,1.9),(.17,2.2),(0,2.25)],11,(0,1.8,0),col=COPPER,rough=.7);p.sph(.2,(0,4.2,0),seg=9,ring=6,col=COPPER);[p.rod((math.cos(a)*.17,4.3,math.sin(a)*.17),(math.cos(a)*.36,4.56,math.sin(a)*.36),.02,seg=4,col=COPPER) for a in np.linspace(0,2*pi,8)[:-1]];p.rod((.22,3.75,0),(.55,4.85,0),.07,seg=6,col=COPPER);p.sph(.16,(.57,5.02,0),seg=8,ring=5,col='#ffd25a',emit=1.)
    with at(p,-3.3,.07,10.4,.5):   # the ferry
        p.extrude([(-.36,-.8),(.36,-.8),(.38,.4),(0,1.0),(-.38,.4)],.3,(0,.16,0),(pi/2,0,0),col='#e08a2e',rough=.5);p.box(.6,.28,1.1,(0,.44,-.15),col=CREAM,bev=.02,sub=0);p.box(.62,.12,.96,(0,.46,-.15),col=PANE,emit=1.,rough=.1,bev=0,sub=0);p.cyl(.07,.07,.4,(0,.75,-.3),seg=7,col=INK)
    x,z,a=along(10,.36)
    with at(p,x,0,z,a):   # the elevated railway crosses the lane, with a train on it
        for q in(-1.05,1.05):[p.box(.12,1.35,.12,(q,.68,w),col=STEEL,bev=0,sub=0) for w in(-.35,.35)]
        p.box(3.3,.12,.95,(0,1.38,0),col=STEEL,bev=0,sub=0);[p.box(1.5,.44,.52,(-.78+i*1.56,1.73,0),col='#c9ced0',metal=.5,rough=.35,bev=.05,sub=0) for i in range(2)];[p.box(1.3,.17,.54,(-.78+i*1.56,1.79,0),col=PANE,emit=1.,rough=.1,bev=0,sub=0) for i in range(2)]
    x,z,a=along(15,.42)
    with at(p,x,.1,z,a):[p.box(.24,1.1,.9,(s*.98,.55,0),col=BR1,layer=BRICK,bev=0,sub=0) for s in(-1,1)];p.box(2.2,.5,.95,(0,1.3,0),col=BR1,layer=BRICK,bev=0,sub=0);tank(p,0,1.55,0,.6)
    with at(p,1.5,0,18.6,.35):   # a giant hot dog on its own square
        p.cyl(1.7,1.8,.12,(0,.06,0),seg=22,col=STEP,layer=CONC);p.sph(.62,(0,.72,0),seg=16,ring=9,sc=(2.3,.75,.95),col='#d9a25c',rough=.7);p.sph(.36,(0,1.14,0),seg=14,ring=8,sc=(4.0,.9,.9),col='#a8432f',rough=.35);p.tube([(-1.2+k*.24,1.47,math.sin(k*1.5)*.16) for k in range(11)],.06,5,col='#f2c23a')
    with at(p,-3.9,0,5.4,.5):p.cyl(1.25,1.32,.12,(0,.06,0),seg=18,col=STEP,layer=CONC);p.cyl(.45,.6,.4,(0,.3,0),seg=12,col=LIME,layer=CONC);p.tube([(math.cos(a)*.85,1.5+math.sin(a)*.85,0) for a in np.linspace(0,2*pi,19)[:-1]],.4,10,closed=True,col='#c98a45',rough=.6);[p.sph(.045,(math.cos(a)*(.85+q),1.5+math.sin(a)*(.85+q),.36),seg=4,ring=3,col='#f4e6c8') for k,a in enumerate(np.linspace(0,2*pi,23)[:-1]) for q in((k%3-1)*.13,)]   # and a bagel
    mp.sandtrap(p,11,.3,-.2);mp.sandtrap(p,16,.62,.15);mp.mound(p,13,.5);mp.mound(p,18,.45)
    x,z,a=along(14,.5);tower(p,x,z,.66,1.9,5,ry=a,y=.1)
    for t,c in((.3,'#e9a91c'),(.52,'#c9503a')):
        x,z,a=along(12,t)
        with at(p,x,.1,z,a):p.tube([(math.cos(b)*.44,.1+math.sin(b)*.64,0) for b in np.linspace(0,pi,10)],.05,5,col=c,rough=.4)
@prop
def sky3(p): # the glow version: neon hoops along every lane, strings of lights and a lit sign
    for i in range(18):
        for j,t in enumerate((.2,.72)):
            x,z,a=along(i+1,t);w=.98;k=NEON[(i*2+j)%5]
            with at(p,x,.05,z,a):p.tube([(-w,0,0),(-w,.75,0)]+[(-w*math.cos(b),.75+.72*math.sin(b),0) for b in np.linspace(0,pi,8)[1:-1]]+[(w,.75,0),(w,0,0)],.055,5,col=k,emit=1.)
    P=mp.LAMPS
    for i,(x,z) in enumerate(P):p.cyl(.06,.09,4.4,(x,2.2,z),seg=7,col=BLK);p.sph(.16,(x,4.5,z),seg=8,ring=6,col=NEON[i%5],emit=1.)
    for a,b in((0,10),(0,9),(1,9),(2,8),(2,7),(3,7),(3,6),(4,6),(4,5),(5,6),(1,2),(3,4)):bulbs(p,(P[a][0],4.3,P[a][1]),(P[b][0],4.3,P[b][1]),15 if abs(P[a][0]-P[b][0])>9 else 8,.8,.08)
    with at(p,-1.5,0,-28.9):
        for s in(-1,1):p.box(.22,4.2,.22,(s*2.6,2.1,0),col=BLK,bev=0,sub=0)
        p.box(5.6,1.5,.24,(0,3.8,0),col=BLK,rough=.4,bev=.04,sub=0);p.tube([(-2.6,3.15,.16),(2.6,3.15,.16),(2.6,4.45,.16),(-2.6,4.45,.16)],.05,5,closed=True,col=NEON[1],emit=1.)
        for i,(x,h) in enumerate(((-1.9,.5),(-1.35,.85),(-.8,.6),(-.25,1.0),(.3,.7),(.85,.9),(1.4,.55),(1.9,.8))):p.tube([(x-.2,3.3,.17),(x-.2,3.3+h,.17),(x+.2,3.3+h,.17),(x+.2,3.3,.17)],.035,4,col=NEON[i%5],emit=1.)
# ---------- the food hall in the old foundry, 32 x 22 m, front +z
def arched(p,x,y,z,w=1.45,h=3.):   # a tall round-topped foundry window, glass and bars
    p.extrude([(-w,0),(w,0),(w,h)]+[(w*math.cos(a),h+w*math.sin(a)) for a in np.linspace(0,pi,9)[1:-1]]+[(-w,h)],.62,(x,y,z-.1),col=PANE,rough=.12,emit=1.);[p.box(.09,h+1.3,.68,(x+d,y+h/2+.6,z-.1),col=BLK,bev=0,sub=0) for d in(-.72,0,.72)];[p.box(2*w,.09,.68,(x,yy,z-.1),col=BLK,bev=0,sub=0) for yy in(y+h*.47,y+h*.97)];p.box(2*w+.3,.22,.8,(x,y-.05,z-.05),col=LIME,layer=CONC,bev=0,sub=0)
@prop
def hall1(p): # brick walls, no lid: the roof is glass, so you see the stalls and the long tables
    h=8.;f=9.;W=32;D=20
    for z in(8.75,-10.75):p.box(W,h,.5,(0,h/2,z),col=BR1,layer=BRICK,bev=0,sub=6.,top=CONC,tcol=LIME)
    for x in(-15.75,15.75):p.box(.5,h,D-1,(x,h/2,-1),col=BR1,layer=BRICK,bev=0,sub=6.,top=CONC,tcol=LIME)
    p.box(W-1,.14,D-1,(0,.07,-1),col='#b9a78a',layer=PAVE,bev=0,sub=6.)
    for i in range(7):
        if i!=3:arched(p,-13.2+4.4*i,1.,8.85)
    for s in(1,3):
        with at(p,0,0,-1,s*pi/2):[arched(p,-7.2+4.8*i,1.,15.85) for i in range(4)]
    for i in range(8):x=-15.6+4.457*i;p.box(.7,h+.5,.35,(x,h/2+.25,f+.1),col=tint(BR1,.9),layer=BRICK,bev=0,sub=0);p.box(.7,h+.3,.3,(x,h/2,-11.1),col=tint(BR1,.9),layer=BRICK,bev=0,sub=0)
    p.box(32.6,.5,.9,(0,h+.1,f+.05),col=LIME,layer=CONC,bev=0,sub=0);p.box(32.6,.4,.8,(0,h+.1,-11.),col=LIME,layer=CONC,bev=0,sub=0);[p.box(.8,.4,20.4,(x,h+.1,-1),col=LIME,layer=CONC,bev=0,sub=0) for x in(-15.9,15.9)]
    p.extrude([(-4.6,0),(4.6,0),(4.6,1.2),(0,3.6),(-4.6,1.2)],.6,(0,h,f-.1),col=BR1,layer=BRICK);p.cyl(1.05,1.05,.1,(0,h+1.5,f+.24),(pi/2,0,0),seg=22,col='#fff4d8',emit=.9);p.tube([(math.cos(a)*1.1,h+1.5+math.sin(a)*1.1,f+.26) for a in np.linspace(0,2*pi,21)[:-1]],.1,6,closed=True,col=BLK);p.box(.1,.8,.05,(0,h+1.75,f+.32),col=BLK,bev=0,sub=0);p.box(.55,.1,.05,(.25,h+1.5,f+.32),col=BLK,bev=0,sub=0)
    p.box(4.2,4.4,.2,(0,2.2,f+.02),col=BLK,bev=0,sub=0);[p.box(1.7,3.3,.1,(s*.95,1.7,f+.14),col=PANE,emit=1.,rough=.1,bev=0,sub=0) for s in(-1,1)];p.box(5.6,.24,2.6,(0,4.6,f+1.3),col=BLK,bev=.03,sub=0);[p.rod((s*2.4,7.4,f+.2),(s*2.4,4.7,f+2.4),.04,seg=4,col=BLK) for s in(-1,1)];p.box(5.,.34,.06,(0,4.6,f+2.63),col='#ffdf9e',emit=1.,bev=0,sub=0)
    chimney(p,14.0,0,-9.2,19,1.8,1.8,BR1)
    # iron trusses across, with a ridge beam
    for i in range(7):
        x=-13.5+4.5*i
        for s in(-1,1):p.rod((x,8.2,-1+s*9.8),(x,11.4,-1),.09,seg=4,col=BLK)
        p.rod((x,8.2,-10.8),(x,8.2,8.8),.05,seg=4,col=BLK);p.rod((x,8.2,-1),(x,11.4,-1),.05,seg=4,col=BLK)
    p.box(31.,.2,.2,(0,11.45,-1),col=BLK,bev=0,sub=0)
    # stalls round the walls, an island bar, long tables with benches
    S=[(-12.6,-9.2,0,AWN[0]),(-7.6,-9.2,0,AWN[3]),(-2.6,-9.2,0,AWN[1]),(2.6,-9.2,0,AWN[2]),(7.6,-9.2,0,AWN[5]),(-14.2,-3.4,pi/2,AWN[3]),(-14.2,2.,pi/2,AWN[1]),(14.2,-3.4,-pi/2,AWN[0]),(14.2,2.,-pi/2,AWN[2])]
    for x,z,r,c in S:
        with at(p,x,.14,z,r):p.box(4.2,1.05,.8,(0,.52,1.),col=c,rough=.5,bev=.02,sub=0);p.box(4.4,.08,1.,(0,1.08,1.),col=WOOD,layer=TIMBER,turn=True,bev=.01,sub=0);p.box(4.2,2.7,.2,(0,1.35,-1.1),col='#efe6cf',layer=SIDING,bev=0,sub=0);p.box(4.2,.6,.16,(0,3.,1.1),col=c,rough=.5,bev=.02,sub=0);p.box(3.6,.34,.04,(0,3.,1.2),col='#fff0cf',emit=1.,bev=0,sub=0);[p.box(.1,2.7,.1,(s*2.1,1.35,1.),col=BLK,bev=0,sub=0) for s in(-1,1)];p.box(1.3,.9,.7,(-1.1,.45,-.5),col='#c9ccce',metal=.6,rough=.35,bev=.02,sub=0);p.cyl(.3,.3,.4,(.8,1.3,.95),seg=10,col='#c9793f',metal=.7,rough=.35);p.box(.5,.2,.35,(-.7,1.2,1.),col='#e0b23f',bev=.02,sub=0)
    with at(p,0,.14,-3.6):p.box(8.,1.1,2.6,(0,.55,0),col=INK,rough=.4,bev=.04,sub=0);p.box(8.4,.1,3.,(0,1.14,0),col=BRASS,metal=.5,rough=.35,bev=.02,sub=0);p.box(6.6,.05,1.3,(0,1.2,0),col='#14181a',bev=0,sub=0);[p.cyl(.07,.07,.34,(-3+i*.55,1.38,(-.3 if i%2 else .3)),seg=6,col=['#c9962e','#2f6b52','#8a4738'][i%3],rough=.2) for i in range(12)];[p.cyl(.19,.19,.07,(-3.7+i*.93,.78,s*1.95),seg=9,col=OX) or p.cyl(.03,.03,.75,(-3.7+i*.93,.38,s*1.95),seg=5,col=BLK) for i in range(9) for s in(-1,1)];p.box(7.,.12,.3,(0,3.1,0),col=BRASS,metal=.6,rough=.3,bev=0,sub=0);[p.sph(.2,(-3+i*1.5,2.85,0),seg=8,ring=6,col='#ffdf9e',emit=1.) for i in range(5)]
    for x in(-9.,0,9.):
        for z in(2.1,5.6):p.box(6.4,.09,1.,(x,.9,z),col=WOOD,layer=TIMBER,turn=True,bev=.01,sub=0);[p.box(.1,.8,.8,(x+s*2.8,.5,z),col=BLK,bev=0,sub=0) for s in(-1,1)];[p.box(6.4,.07,.34,(x,.6,z+s*.85),col=DARK,layer=TIMBER,turn=True,bev=.01,sub=0) for s in(-1,1)];[p.cyl(.15,.15,.03,(x-2.4+i*1.2,.96,z+(-.25 if i%2 else .25)),seg=9,col=CREAM) for i in range(5)]
    for i,x in enumerate((-11.5,-7.,7.,11.5)):umbrella(p,x,12.6,1.5,2.5,0,['#23412f','#7a2a28'][i%2],CREAM);table(p,x,12.6,.42,0,BLK,WOOD);[chair(p,x+math.cos(a)*.95,12.6+math.sin(a)*.95,-a-pi/2,0,BLK,WOOD) for a in(.4,2.5,4.6)]
@prop
def hallglass(p):
    for s in(-1,1):p.sheet([(-15.7,8.3,-1+s*9.9),(15.7,8.3,-1+s*9.9),(15.7,11.5,-1),(-15.7,11.5,-1)][::s],col='#ffffff')
    for s in(-1,1):p.sheet([(s*15.7,8.3,8.9),(s*15.7,8.3,-10.9),(s*15.7,11.5,-1)],col='#ffffff',double=True)
@prop
def hall2(p): # the brewery: copper kettles behind glass and two tall tanks outside
    with at(p,20.5,0,-1):
        mass(p,8.6,7.,18,0,0,0,'#3a4046',PAINT,tcol=GRAV);p.box(7.6,5.,.1,(0,3.1,9.04),col=PANE,emit=1.,rough=.08,bev=0,sub=0);[p.box(.12,5.,.16,(-3.8+1.9*i,3.1,9.1),col=BLK,bev=0,sub=0) for i in range(5)];parapet(p,8.6,18,0,7.,0,.6,.3,'#4a5258',PAINT)
        for z in(4.2,-.6):p.lathe([(1.7,0),(1.7,1.7),(1.5,2.15),(.5,2.9),(.28,3.3),(.28,5.2),(.5,5.3),(0,5.6)],20,(0,7.1,z),col='#c9793f',metal=.85,rough=.28);p.cyl(1.76,1.76,.12,(0,8.7,z),seg=20,col=BRASS,metal=.9,rough=.25)
        ac(p,-1.,7.,-6.4,2)
    for i in range(3):
        with at(p,17.9+i*2.7,0,11.):p.lathe([(.12,.9),(1.05,1.9),(1.1,2.),(1.1,6.2),(.9,6.7),(.2,6.95),(0,7.)],18,col='#d3d7d8',metal=.75,rough=.26);[p.rod((math.cos(a)*.9,0,math.sin(a)*.9),(math.cos(a)*1.02,2.,math.sin(a)*1.02),.06,seg=5,col='#a9b0b3') for a in(.8,2.3,3.9,5.4)];p.cyl(1.13,1.13,.5,(0,4.6,0),seg=18,col=['#23412f','#7a2a28','#c9962e'][i])
@prop
def hall3(p): # a rooftop garden bar on a steel terrace out over the entrance
    Y=5.2;z0=9.4;z1=15.4
    p.box(30.,.24,z1-z0,(0,Y,(z0+z1)/2),col='#b48a5e',layer=DECK,bev=0,sub=0);p.box(30.2,.4,.2,(0,Y-.1,z1),col=BLK,bev=0,sub=0)
    for i in range(7):x=-14.6+i*4.87;p.cyl(.09,.11,Y,(x,Y/2,z1-.3),seg=7,col=BLK)
    p.box(30.,.06,.06,(0,Y+1.1,z1-.05),col=BRASS,metal=.7,rough=.3,bev=0,sub=0);p.box(29.8,.95,.03,(0,Y+.6,z1-.05),col='#9fb8b4',rough=.08,metal=.2,bev=0,sub=0)
    for i in range(6):x=-12.6+i*4.2;table(p,x,12.9,.42,Y+.12,BLK,WOOD);[chair(p,x+math.cos(a)*.9,12.9+math.sin(a)*.9,-a-pi/2,Y+.12,BLK,'#7a2a28') for a in(.3,2.3,4.3)]
    for i in range(8):x=-14.+i*4.;p.box(1.7,.5,.6,(x,Y+.37,14.8),col='#8a6a48',bev=0,sub=0);p.sph(.5,(x-.4,Y+.9,14.8),seg=8,ring=5,col=LEAF,layer=HEDGE);p.sph(.42,(x+.45,Y+.85,14.8),seg=8,ring=5,col=LEAF2,layer=HEDGE)
    with at(p,12.6,Y+.12,10.9):p.box(3.4,1.1,.8,(0,.55,.8),col=DARK,layer=TIMBER,bev=.02,sub=0);p.box(3.7,.1,1.,(0,1.14,.8),col=BRASS,metal=.7,rough=.3,bev=.01,sub=0);p.box(3.4,2.4,.4,(0,1.2,-1.),col=DARK,layer=TIMBER,bev=.02,sub=0);p.box(3.1,.1,.1,(0,1.8,-.76),col='#ffdf9e',emit=1.,bev=0,sub=0)
    Q=[(-14.8,9.8),(-7.4,9.8),(0,9.8),(7.4,9.8),(14.8,9.8),(14.8,15.2),(7.4,15.2),(0,15.2),(-7.4,15.2),(-14.8,15.2)]
    for x,z in Q:p.cyl(.05,.06,3.3,(x,Y+1.7,z),seg=6,col=BLK)
    for a,b in((0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(7,8),(8,9),(9,0),(0,8),(1,7),(2,6),(3,5)):bulbs(p,(Q[a][0],Y+3.3,Q[a][1]),(Q[b][0],Y+3.3,Q[b][1]),9,.45,.07)
    for i in range(12):p.box(1.6,.1,.34,(-15.9,.2+i*.43,9.6+ (11-i)*.4),col=BLK,bev=0,sub=0)
# ---------- the hotel on the club's corner, 34 x 20 m, front +z
@prop
def stay1(p): # four floors and a canopy
    mass(p,34,15.,20,0,0,0,BR4);mass(p,34.4,4.2,20.4,0,0,0,LIME,CONC);panes(p,34,20,4.6,3.35,3,9,5,1.5,2.);bands(p,34,20,[4.3,14.7],out=.22);parapet(p,34,20,0,15.,0,1.,.4,LIME)
    for i in range(8):
        x=-15+30*i/7
        if abs(x)>3.5:p.box(2.7,2.9,.1,(x,1.9,10.24),col=PANE,emit=1.,rough=.1,bev=0,sub=0);p.cyl(1.3,1.3,.1,(x,3.1,10.2),(pi/2,0,0),seg=14,col=PANE,emit=1.,rough=.1);ball(p,.55,x+2.1,.95,11.1,LEAF,8);p.box(.8,.6,.8,(x+2.1,.3,11.1),col=BLK,bev=.02,sub=0)
    p.box(4.6,3.5,.12,(0,1.75,10.25),col=BLK,bev=0,sub=0);p.cyl(1.5,1.5,3.2,(0,1.65,10.3),seg=18,col=PANE,emit=.9,rough=.06);p.cyl(1.6,1.6,.3,(0,3.35,10.3),seg=18,col=BRASS,metal=.8,rough=.3);p.box(7.4,.4,4.6,(0,4.2,12.6),col='#23412f',rough=.5,bev=.06,sub=0);p.box(7.5,.14,4.7,(0,4.0,12.6),col='#ffdf9e',emit=.9,bev=0,sub=0);[p.cyl(.09,.09,4.,(s*3.3,2.,14.6),seg=8,col=BRASS,metal=.85,rough=.25) for s in(-1,1)];p.box(3.2,.05,5.,(0,.03,12.6),col='#7a2a28',bev=0,sub=0)
    for s in(-1,1):p.rod((s*6.,10.6,10.2),(s*6.,12.4,11.8),.05,seg=6,col=BRASS,metal=.8,rough=.3)
@prop
def stay1top(p):   # the roof while the hotel is small: a garden bar, a water tank and the machinery
    green(p,15,9,-7.4,15.1,2.,11,7);green(p,10,5,10.4,15.1,5.5,4,5);bulk(p,4,15,-5,6,5,3.2,BR4);tank(p,-12.5,15,-6.2,1.3);ac(p,12.,15,-5,2);vents(p,[(-4,-6),(-1,-7),(9,-1)],15)
@prop
def stay2(p): # eight more floors set back, sits on stay1
    mass(p,28,29,16,0,15.,-1.2,BR4);panes(p,28,16,15.8,3.35,8,8,4,1.5,2.,0,-1.2);bands(p,28,16,[22.3,43.4],0,-1.2,.2);cornice(p,28,16,44,0,-1.2,.6,.6);parapet(p,28,16,0,44.,-1.2,1.,.4,LIME)
    for x in(-14.,14.):p.box(.7,29.,16.3,(x,29.5,-1.2),col=LIME,layer=CONC,bev=0,sub=0)
    green(p,30,1.6,0,15.,8.6,4,9,False)
@prop
def stay2top(p):bulk(p,-7,44,-3,6,5,3.2,BR4);tank(p,4.,44,-4,1.4);ac(p,8.5,44,0,2);vents(p,[(-2,2),(0,3),(9,-6)],44)
@prop
def stay3(p): # the tower: twelve more floors, a pool terrace and a lit crown
    mass(p,20,38,13,0,44,-1.8,'#cdbf9f',CONC);panes(p,20,13,44.6,3.35,11,6,4,1.7,2.2,0,-1.8);[p.box(.5,39,.5,(x,63.5,4.75),col='#ddd0b2',layer=CONC,bev=0,sub=0) for x in(-9.8,-3.3,3.3,9.8)];[p.box(.5,39,.5,(x,63.5,-8.35),col='#ddd0b2',layer=CONC,bev=0,sub=0) for x in(-9.8,-3.3,3.3,9.8)];parapet(p,20,13,0,82,-1.8,1.,.4,'#ddd0b2')
    for k,(w,d,h) in enumerate(((15,9.5,3.),(10,6.5,3.),(5.5,4.,3.))):p.box(w,h,d,(0,83.5+k*3.,-1.8),col='#ffe2b0' if k==1 else COPPER,emit=.7 if k==1 else 0.,rough=.6,bev=0,sub=0)
    p.lathe([(1.2,0),(.5,3.),(.14,6.),(0,9.)],8,(0,91.,-1.8),col=COPPER,metal=.5,rough=.4)
    p.box(7.5,.5,3.,(-9.2,44.4,5.1),col=LIME,layer=CONC,bev=0,sub=0) if False else None
    for x in(-12.,12.):p.box(3.2,.3,11,(x,44.3,-1.6),col=LIME,layer=CONC,bev=0,sub=0);p.box(2.5,.06,10.,(x,44.48,-1.6),col='#3fa3b4' if x<0 else '#4f8738',rough=.07 if x<0 else 1.,bev=0,sub=0)
# ---------- the metro station on the south pavement of the avenue, stairs go down towards +x
@prop
def metro1(p): # railings round a stairway, two lamps and a sign
    p.box(7.4,.5,.22,(0,.25,-1.5),col=GREYC,layer=CONC,bev=.01,sub=0);p.box(7.4,.5,.22,(0,.25,1.5),col=GREYC,layer=CONC,bev=.01,sub=0);p.box(.22,.5,3.2,(3.6,.25,0),col=GREYC,layer=CONC,bev=.01,sub=0);p.box(7.,.02,2.8,(0,.02,0),col='#101312',bev=0,sub=0)
    for i in range(9):p.box(.7,.03,2.7,(-3.2+i*.75,.05-.0*i,0),col=tint('#a59e8f',1-i*.1),bev=0,sub=0)
    for z in(-1.5,1.5):p.box(7.4,.06,.06,(0,1.35,z),col=GREEN,bev=0,sub=0);[p.box(.05,.9,.05,(-3.6+i*.6,.9,z),col=GREEN,bev=0,sub=0) for i in range(13)]
    for z in(-1.5,1.5):p.cyl(.07,.1,3.,(-3.7,1.5,z),seg=8,col=GREEN);p.sph(.3,(-3.7,3.2,z),seg=12,ring=8,col='#9be3a0',emit=1.);p.cyl(.16,.16,.1,(-3.7,2.95,z),seg=8,col=GREEN)
    p.box(.16,.7,3.,(-3.7,2.5,0),col=BLK,bev=.02,sub=0);p.box(.03,.5,2.7,(-3.8,2.5,0),col='#fff4d8',emit=.8,bev=0,sub=0)
@prop
def metro2(p): # glass canopy over the stairs and an elevator
    for x in(-3.6,0,3.6):[p.box(.14,3.2,.14,(x,1.6,z),col=GREEN,rough=.5,bev=0,sub=0) for z in(-1.8,1.8)];p.tube([(x,3.2,-1.8),(x,3.9,-1.),(x,4.15,0),(x,3.9,1.),(x,3.2,1.8)],.07,6,col=GREEN)
    Z=[(-1.95,3.15),(-1.,3.95),(0,4.22),(1.,3.95),(1.95,3.15)]
    for (a,b),(c,d) in zip(Z[:-1],Z[1:]):[p.rod((-4.4+i*.98,b+.03,a),(-4.4+i*.98,d+.03,c),.025,seg=4,col=GREEN) for i in range(10)]
    p.box(1.9,3.3,1.9,(5.8,1.65,0),col='#7f9a9a',rough=.08,metal=.2,bev=.02,sub=0);p.box(2.1,.2,2.1,(5.8,3.4,0),col=BLK,bev=.02,sub=0);p.box(.06,2.3,1.2,(4.83,1.2,0),col=PANE,emit=.9,rough=.1,bev=0,sub=0)
@prop
def metro3(p): # the grand pavilion with a clock and its own glowing sign
    for x in(-6.6,8.2):[p.box(.7,5.6,.7,(x,2.8,z),col=LIME,layer=CONC,bev=.02,sub=0) for z in(-2.7,2.7)]
    for z in(-2.7,2.7):p.box(15.6,.8,.7,(.8,5.9,z),col=LIME,layer=CONC,bev=.02,sub=0)
    for x in(-6.6,8.2):p.box(.7,.8,6.,(x,5.9,0),col=LIME,layer=CONC,bev=.02,sub=0)
    with at(p,.8,0,0):
        n=7;A=[(-3.05*math.cos(a),6.3+2.3*math.sin(a)) for a in np.linspace(0,pi,n+1)]
        for i in range(n):(z0,y0),(z1,y1)=A[i],A[i+1];p.rod((-7.9,y0+.04,z0),(7.9,y0+.04,z0),.05,seg=4,col=GREEN)
        for k in range(9):x=-7.9+k*1.975;p.tube([(x,y+.04,z) for z,y in A],.07,5,col=GREEN)
        p.box(.1,.1,.1,(0,8.6,0),col=GREEN,bev=0,sub=0)
    with at(p,-7.,5.9,0,-pi/2):p.cyl(1.25,1.25,.3,(0,1.3,.1),(pi/2,0,0),seg=24,col=BRASS,metal=.8,rough=.3);p.cyl(1.08,1.08,.06,(0,1.3,.28),(pi/2,0,0),seg=24,col='#fff4d8',emit=.9);p.box(.1,.75,.04,(0,1.6,.33),col=BLK,bev=0,sub=0);p.box(.6,.1,.04,(.25,1.3,.33),col=BLK,bev=0,sub=0)
    for x in(-5.,7.):flowers(p,1.6,.7,x,.3,3.6,['#d6637b','#f3ead8'],8,3,.3);p.box(1.9,.5,.9,(x,.25,3.6),col=GREYC,layer=CONC,bev=.02,sub=0)
@prop
def metroglass2(p):
    Z=[(-1.95,3.15),(-1.,3.95),(0,4.22),(1.,3.95),(1.95,3.15)]
    for (a,b),(c,d) in zip(Z[:-1],Z[1:]):p.sheet([(-4.4,d,c),(4.4,d,c),(4.4,b,a),(-4.4,b,a)],col='#ffffff')
@prop
def metroglass3(p):
    A=[(-3.05*math.cos(a),6.3+2.3*math.sin(a)) for a in np.linspace(0,pi,8)]
    for (a,b),(c,d) in zip(A[:-1],A[1:]):p.sheet([(-7.1,d,c),(8.7,d,c),(8.7,b,a),(-7.1,b,a)],col='#ffffff')
# ---------- signs, lettered by the game
@prop
def billboard(p): # rooftop hoarding, 9 x 4
    for x in(-3.6,-1.2,1.2,3.6):p.box(.14,2.2,.14,(x,1.1,0),col=STEEL,bev=0,sub=0);p.rod((x,2.6,-.1),(x,0,-2.),.06,seg=4,col=STEEL)
    p.box(9.4,4.2,.3,(0,4.2,0),col=BLK,bev=.03,sub=0);p.box(9.,3.8,.05,(0,4.2,.17),col='#f4ecd6',bev=0,sub=0);[p.box(.5,.16,.3,(x,1.85,.7),col=BLK,bev=0,sub=0) for x in(-3,0,3)]
@prop
def waterwheel(p):p.cyl(.2,.2,.2,(0,.1,0),seg=6,col=BLK)
del ALL['waterwheel'],ALL['wreckring']
