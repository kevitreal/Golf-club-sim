# The great hall in the middle of the range building and everything that came with it: escalators that cross, the ball waterfall, the slide,
# the lobby bar, the sports bar on the fifth floor and the store on the ground floor.
# The hall is 12 m wide, x -6 to 6, glass at z=0, its gallery along the back. What stands on a floor starts from y=0 there; a floor's top is at .07.
from arch import *
from m_tower import stool,bottles,pendant
ALL={}
def prop(f):p=Prop(f.__name__);f(p);ALL[f.__name__]=p;return f
FH=3.93;CZ=-2.15;SR=1.6;GB='#d4e8e0';OAK='#b58a5e';PALE='#e2d9c4';LEATH='#6e3a26'
def brass(p,w,h,d,at_,**k):p.box(w,h,d,at_,col=BRASS,metal=.8,rough=.3,bev=0,sub=0,**k)
def plate(p,x0,x1,z0,z1,lay=FLAG,col=PALE,under=True): # a piece of an upper floor: stone on top, boards and lamps below
    w,d=x1-x0,z1-z0;c=((x0+x1)/2,(z0+z1)/2);p.box(w,.16,d,(c[0],-.01,c[1]),col=CREAM,top=lay,tcol=col,bev=0,sub=1.5)
    if under:p.box(max(.02,w-.04),.05,max(.02,d-.04),(c[0],-.12,c[1]),col='#e9dfc6',layer=TIMBER,turn=True,bev=0,sub=1.5)
def lip(p,a,b): # the brass and cream edge of the gallery, a line of light under it
    (x0,z0),(x1,z1)=a,b;L=math.hypot(x1-x0,z1-z0);ry=math.atan2(-(z1-z0),x1-x0)
    with at(p,(x0+x1)/2,0,(z0+z1)/2,ry):p.box(L,.30,.07,(0,-.08,0),col=WHITE,bev=0,sub=1.5);brass(p,L,.03,.09,(0,.03,0));brass(p,L,.03,.09,(0,-.20,0));p.box(L,.03,.03,(0,-.245,0),col=WARM,emit=1.,bev=0,sub=0)
def rails(p,a,b,n=None): # brass rail on slim posts; the glass is in the set of panes
    (x0,z0),(x1,z1)=a,b;L=math.hypot(x1-x0,z1-z0);n=n or max(1,round(L/1.5));p.rod((x0,1.06,z0),(x1,1.06,z1),.035,seg=7,col=BRASS,metal=.85,rough=.28)
    for i in range(n+1):t=i/n;p.box(.045,1.0,.045,(x0+(x1-x0)*t,.56,z0+(z1-z0)*t),col=BRASS,metal=.85,rough=.28,bev=0,sub=0)
def pane(p,a,b,y0=.14,y1=.98):(x0,z0),(x1,z1)=a,b;p.sheet([(x0,y0,z0),(x1,y0,z1),(x1,y1,z1),(x0,y1,z0)],double=True,col=GB,rough=.08)
GAL=[((-3.3,-6.1),(3.3,-6.1)),((-3.3,-4.2),(-3.3,-.12)),((3.3,-3.25),(3.3,-.12))]
@prop
def atbase(p): # the lobby: pale stone, a dark border, a brass ring under the waterfall
    p.box(12.,.14,8.6,(0,.0,-4.3),col=CREAM,top=FLAG,tcol=PALE,bev=0,sub=1.5)
    for x0,x1,z0,z1 in((-5.7,5.7,-.42,-.3),(-5.7,5.7,-6.12,-6.0),(-5.7,-5.58,-6.0,-.42),(5.58,5.7,-6.0,-.42)):p.box(x1-x0,.014,z1-z0,((x0+x1)/2,.075,(z0+z1)/2),col=GREEN,rough=.3,bev=0,sub=2.)
    p.lathe([(2.45,.071),(2.45,.085),(2.62,.085),(2.62,.071)],40,(0,0,CZ),col=BRASS,metal=.8,rough=.3)
    for a in range(16):t=a*pi/8;p.box(.10,.012,.5,(math.sin(t)*2.15,.077,CZ+math.cos(t)*2.15),(0,t,0),col=GREEN if a%2 else OX,rough=.3,bev=0,sub=0)
    p.box(1.5,.014,2.3,(0,.078,-7.45),col='#7a2b26',bev=0,sub=2.);[brass(p,.05,.016,2.3,(s*.68,.079,-7.45)) for s in(-1,1)]
    for s in(-1,1): # a small palm either side of the glass
        x=s*2.95;p.lathe([(.16,.07),(.24,.3),(.27,.52),(.23,.52)],14,(x,0,-.62),col=BRASS,metal=.7,rough=.35);p.cyl(.05,.035,1.15,(x,1.05,-.62),seg=7,col='#7a5a3c')
        for i in range(9):
            a=i*2.4;r=.62;P=[(x+math.cos(a)*r*t,1.6+.42*math.sin(t*2.5)-.1*t,-.62+math.sin(a)*r*t) for t in(0,.35,.7,1.)];q=np.array((-math.sin(a),0,math.cos(a)))*.075
            for j in range(3):A,B=np.array(P[j]),np.array(P[j+1]);k=(.4,1.,.8,.15);p.sheet([A-q*k[j],B-q*k[j+1],B+q*k[j+1],A+q*k[j]],double=True,col='#4f8a3f' if i%2 else '#3f7536',layer=HEDGE)
    # the welcome desk
    p.box(2.6,1.05,.55,(-4.0,.60,-7.95),col=GREEN,rough=.4,bev=.02);[p.box(.66,.64,.03,(-4.0+i*.8,.62,-7.665),col=tint(GREEN,1.35),rough=.4,bev=.012,sub=0) for i in(-1,0,1)];p.box(2.8,.06,.72,(-4.0,1.15,-7.93),col='#f1ece0',rough=.25,bev=.01)
    p.cyl(.05,.09,.3,(-4.9,1.33,-7.95),seg=8,col=BRASS,metal=.8,rough=.3);p.lathe([(.16,1.45),(.1,1.66),(.09,1.66)],12,(-4.9,0,-7.95),col='#ffefcf',emit=.9);p.sph(.13,(-3.1,1.33,-7.95),seg=9,ring=6,col='#e2a5b6',layer=HEDGE);p.cyl(.06,.05,.16,(-3.1,1.24,-7.95),seg=8,col=WHITE)
@prop
def atfloor(p): # an upper floor of the hall: the gallery along the back, and a landing down each side with room for the lift
    plate(p,-6,6,-8.85,-6.1)
    for s in(-1,1):
        q=lambda a,b,c,d:plate(p,min(s*a,s*b),max(s*a,s*b),c,d)
        q(3.3,6,-6.1,-2.48);q(3.3,3.68,-2.48,.12);q(5.62,6,-2.48,.12);q(3.68,5.62,-.32,.12)
    for a,b in GAL:lip(p,a,b);rails(p,a,b)
    lip(p,(3.3,-4.2),(3.3,-3.25));lip(p,(-3.3,-6.1),(-3.3,-4.2));lip(p,(3.3,-6.1),(3.3,-4.2))
    for x in(-4.5,-1.5,1.5,4.5):p.cyl(.11,.13,.03,(x,-.155,-7.4),seg=8,col=WARM,emit=1.)
    for s in(-1,1):p.cyl(.11,.13,.03,(s*4.6,-.155,-3.6),seg=8,col=WARM,emit=1.)
    p.box(9.4,.012,1.2,(0,.076,-7.5),col='#7a2b26',bev=0,sub=2.);[brass(p,9.4,.014,.05,(0,.077,-7.5+s*.56)) for s in(-1,1)]
@prop
def atfloorglass(p):
    for a,b in GAL:pane(p,a,b)
@prop
def atgate(p):lip(p,(3.3,-4.2),(3.3,-3.25));rails(p,(3.3,-4.2),(3.3,-3.25),1) # closes the way to the slide while there is none
def fan(p,x,w,y,h): # a fanlight in the head of a window
    N=10;P=[(x-w*math.cos(t),y+h*math.sin(t),.02) for t in np.linspace(0,pi,N+1)];p.tube(P,.03,4,col=WHITE)
    for t in(pi*.27,pi*.5,pi*.73):p.rod((x,y,.02),(x-w*math.cos(t)*.98,y+h*math.sin(t)*.98,.02),.018,seg=4,col=WHITE)
def glassing(p): # one storey of the glass wall, 12 m wide
    for x in(-6,-3,3,6):p.box(.2 if abs(x)==6 else .16,FH,.2,(x,FH/2,0),col=WHITE,bev=0,sub=2.)
    for x in(-4.5,-1.5,1.5,4.5):p.box(.06,2.86,.1,(x,1.43,0),col=WHITE,bev=0,sub=2.)
    p.box(12.,.16,.24,(0,.0,0),col=WHITE,bev=0,sub=1.5);p.box(12.,.08,.14,(0,2.88,0),col=WHITE,bev=0,sub=1.5);p.box(12.,.05,.1,(0,.98,0),col=WHITE,bev=0,sub=1.5);brass(p,12.,.03,.26,(0,.095,0))
    for x in(-4.5,4.5):fan(p,x,1.34,2.9,.86)
    fan(p,0,2.84,2.9,.90) # the middle window is twice as wide, so that the waterfall shows
ZF,ZB=.22,-8.72
@prop
def atfront(p):
    with at(p,0,0,ZF):glassing(p)
@prop
def atback(p): # the same at the back, upstairs
    with at(p,0,0,ZB,pi):glassing(p)
def sheets(p,z):
    for x,w in((-4.5,1.4),(-1.5,1.48),(1.5,1.48),(4.5,1.4)):p.sheet([(x-w,.1,z),(x+w,.1,z),(x+w,3.84,z),(x-w,3.84,z)],double=True,col=GB,rough=.06)
@prop
def atfrontglass(p):sheets(p,ZF)
@prop
def atbackglass(p):sheets(p,ZB)
@prop
def atside(p): # between the hall and the bays beside it, at x=0 facing +x
    for z in(-5.9,-3.0,-.2):p.box(.09,3.3,.09,(0,1.7,z),col=WHITE,bev=0,sub=2.)
    for y in(.12,1.1,3.3):p.box(.07,.07,5.7,(0,y,-3.05),col=WHITE if y!=1.1 else BRASS,bev=0,sub=2.)
@prop
def atsideglass(p):p.sheet([(0,.14,-5.9),(0,.14,-.2),(0,3.28,-.2),(0,3.28,-5.9)],double=True,col=GB,rough=.08)
E0,E1=-2.675,2.675
def run(p,w,h,y,c,**k):
    L=math.hypot(E1-E0,FH);p.box(w,h,L,(k.pop('x',0),y+FH/2,0),(-math.atan2(FH,E1-E0),0,0),col=c,bev=0,**k)
@prop
def hallesc(p): # one escalator, rising towards +x over the middle of the hall
    with at(p,0,.07,0,pi/2):
        run(p,.84,.46,-.18,'#f1ece0',rough=.4);run(p,.86,.05,.03,BRASS,metal=.8,rough=.3);run(p,.5,.02,-.42,WARM,emit=.9);n=24
        for i in range(n):t=(i+.5)/n;p.box(.6,.16,.2,(0,.06+FH*t,E0+(E1-E0)*t),col='#4a5052' if i%2 else '#5d6466',metal=.6,rough=.4,bev=0,sub=0)
        for s in(-1,1):
            x=s*.38;p.tube([(x,.50,E0-.75),(x,.84,E0-.88),(x,1.0,E0-.66),(x,1.02,E0),(x,1.02+FH,E1),(x,FH+1.0,E1+.66),(x,FH+.84,E1+.88),(x,FH+.5,E1+.75)],.036,6,col='#16191a',rough=.5)
        p.box(.8,.06,1.0,(0,.02,E0-.45),col='#9aa09f',metal=.7,rough=.4,bev=0,sub=0);p.box(.84,.34,1.0,(0,FH-.15,E1+.45),col='#f1ece0',top=METAL,tcol='#9aa09f',bev=0,sub=0)
@prop
def hallescglass(p):
    with at(p,0,.07,0,pi/2):
        for s in(-1,1):x=s*.38;p.sheet([(x,.10,E0-.75),(x,.10,E0),(x,.10+FH,E1),(x,.10+FH,E1+.75),(x,.98+FH,E1+.75),(x,.98+FH,E1),(x,.98,E0),(x,.98,E0-.75)],double=True,col='#dfeee8',rough=.1)
# ---- the slide: one turn to a floor, between the floor at y=0 and the next. Its middle is at x=0, z=CZ
def chute(p,P,R,w=.40,rim=True,ins='#f3ead6',out=GREEN): # a half pipe along the points P (the lowest point inside), R the directions across it
    K=np.linspace(-1.75,1.75,9);n=len(P)
    for o,c in((0.,ins),(.05,out)):
        V=[];N=[];U=[];F=[]
        for i,(a,r) in enumerate(zip(P,R)):
            a=np.array(a);r=np.array(r);up=np.array((0,1.,0))
            for j,k in enumerate(K):d=math.sin(k)*r-math.cos(k)*up;V.append(a+up*w+d*(w+o));N.append(-d if o==0 else d);U.append((i*.3,k*w))
        m=len(K)
        for i in range(n-1):
            for j in range(m-1):a=i*m+j;f=[(a,a+1,a+m+1),(a,a+m+1,a+m)];F+=f
        # wind each triangle the way its normals point
        G=[]
        for a,b,c_ in F:
            nn=np.cross(V[b]-V[a],V[c_]-V[a]);G.append((a,b,c_) if nn@N[a]>0 else (a,c_,b))
        p.push(np.array(V),np.array(N),np.array(U),G,c,PAINT,.25,0,0,(0,0,0),(0,0,0))
    if rim:
        for s in(-1,1):p.tube([np.array(a)+np.array((0,w-math.cos(1.75)*(w+.025),0))+np.array(r)*s*math.sin(1.75)*(w+.025) for a,r in zip(P,R)],.045,6,col='#f7f1e2',rough=.35)
def helix(a0,a1,n):A=np.linspace(a0,a1,n);return [(math.cos(a)*SR,.2+FH*(a+pi/2)/(2*pi),CZ+math.sin(a)*SR) for a in A],[(math.cos(a),0,math.sin(a)) for a in A]
@prop
def slideturn(p):
    P,R=helix(-pi/2,1.5*pi,37);chute(p,P,R)
    for i in range(4):a=-pi/2+(i+.5)*pi/2;y=.2+FH*(a+pi/2)/(2*pi);p.rod((math.cos(a)*.76,y-.06,CZ+math.sin(a)*.76),(math.cos(a)*1.3,y+.02,CZ+math.sin(a)*1.3),.03,seg=6,col=BRASS,metal=.8,rough=.3)
    # the way in from the landing on the right, one floor up
    z=CZ-SR;Q=[(3.35,FH+.46,z),(2.6,FH+.44,z),(1.7,FH+.38,z),(.8,FH+.29,z),(0.,FH+.2,z)];chute(p,Q,[(0,0,-1)]*5);p.box(.5,.2,1.0,(3.6,FH+.17,z),col=OAK,layer=DECK,bev=.01);p.box(.3,.34,1.0,(3.42,FH+.24,z),col=OAK,layer=DECK,bev=.01)
    for s in(-1,1):p.box(.09,2.1,.09,(3.34,FH+1.1,z+s*.52),col=BRASS,metal=.8,rough=.3,bev=0,sub=0)
    p.box(.10,.42,1.2,(3.34,FH+2.3,z),col=GREEN,rough=.4,bev=.02);brass(p,.12,.03,1.24,(3.34,FH+2.53,z));brass(p,.12,.03,1.24,(3.34,FH+2.08,z))
@prop
def slideend(p):
    z=CZ-SR;chute(p,[(0.,.2,z),(-.7,.13,z),(-1.5,.10,z),(-2.35,.10,z)],[(0,0,-1)]*4);p.box(1.3,.07,1.2,(-3.05,.10,z),col=OX,rough=.9,bev=.03)
@prop
def slidepost(p):p.cyl(.16,.16,FH,(0,FH/2,CZ),seg=14,col=WHITE,cap=False);p.cyl(.24,.24,.08,(0,.1,CZ),seg=14,col=BRASS,metal=.8,rough=.3);[p.rod((math.cos(a)*.16,.2+FH*(a+pi/2)/(2*pi)-.06,CZ+math.sin(a)*.16),(math.cos(a)*.8,.2+FH*(a+pi/2)/(2*pi)-.06,CZ+math.sin(a)*.8),.03,seg=6,col=BRASS,metal=.8,rough=.3) for a in(-pi/4,pi/4,3*pi/4,5*pi/4)]
# ---- the waterfall: a clear column of falling balls
@prop
def fallring(p): # one storey of its frame
    for y in(.04,1.35,2.65):p.lathe([(.70,y-.035),(.765,y-.035),(.765,y+.035),(.70,y+.035),(.70,y-.035)],28,(0,0,CZ),col=BRASS,metal=.85,rough=.25)
    for i in range(6):a=i*pi/3+.3;p.box(.03,FH,.03,(math.cos(a)*.74,FH/2,CZ+math.sin(a)*.74),(0,-a,0),col=BRASS,metal=.85,rough=.25,bev=0,sub=0)
@prop
def fallglass(p):
    n=24;A=np.linspace(0,2*pi,n+1)
    for a,b in zip(A[:-1],A[1:]):p.sheet([(math.cos(a)*.72,0,CZ+math.sin(a)*.72),(math.cos(b)*.72,0,CZ+math.sin(b)*.72),(math.cos(b)*.72,FH,CZ+math.sin(b)*.72),(math.cos(a)*.72,FH,CZ+math.sin(a)*.72)],double=True,col=GB,rough=.05)
@prop
def fallbasin(p):
    p.lathe([(.9,.07),(1.02,.10),(1.0,.2),(.9,.3),(1.02,.56),(1.1,.62),(1.1,.70),(.98,.70),(.9,.52)],32,(0,0,CZ),col='#f1ece0',rough=.35);p.lathe([(1.085,.69),(1.115,.72),(1.085,.75),(1.0,.72)],32,(0,0,CZ),col=BRASS,metal=.85,rough=.25)
    p.lathe([(.97,.60),(.7,.72),(.4,.84),(0.,.9)],28,(0,0,CZ),col='#fff',layer=BALLS);g=np.random.default_rng(4)
    for i in range(46):r=.95*math.sqrt(g.uniform());a=g.uniform(0,2*pi);p.sph(.055,(math.cos(a)*r,.66+.27*(1-r/.95)+.02,CZ+math.sin(a)*r),seg=7,ring=5,col='#fdfcf7',rough=.35)
@prop
def fallhop(p): # the hopper under the roof. Hangs down from y=0
    p.lathe([(.74,-.95),(1.25,-.3),(1.3,-.24),(1.3,-.05),(1.22,-.05),(1.2,-.26),(.7,-.92)],32,(0,0,CZ),col=BRASS,metal=.85,rough=.28);p.lathe([(1.2,-.14),(.6,-.04),(0,.0)],28,(0,0,CZ),col='#fff',layer=BALLS)
    for i in range(8):a=i*pi/4;p.rod((math.cos(a)*1.3,-.15,CZ+math.sin(a)*1.3),(math.cos(a)*1.3,.5,CZ+math.sin(a)*1.3),.02,seg=5,col=BRASS,metal=.85,rough=.28)
TY,TZ=2.98,-2.55
def clip(p,x,y,z,ax='x'):p.cyl(.105,.105,.05,(x,y,z),(0,0,pi/2) if ax=='x' else (0,0,0),seg=10,col=BRASS,metal=.85,rough=.28)
@prop
def ballpipe(p): # clips for the pipe along the ceiling of a bay and down to the basket
    for x in(-1.35,1.35):clip(p,x,TY,TZ);p.rod((x,TY,TZ),(x,3.35,TZ),.015,seg=4,col=BRASS,metal=.85,rough=.28)
    clip(p,-1.,2.7,-2.35,'y');clip(p,-1.,.86,-2.35,'y')
@prop
def ballpipe3(p): # the same, to the hopper of a tour mat
    for x in(-1.35,1.35):clip(p,x,TY,TZ);p.rod((x,TY,TZ),(x,3.35,TZ),.015,seg=4,col=BRASS,metal=.85,rough=.28)
    clip(p,-.94,.62,-1.3,'y');clip(p,-.94,2.15,-1.5,'y')
def clear(p,P,r=.085,seg=7,**k):p.tube(P,r,seg,col='#eaf6f1',rough=.05,**k)
@prop
def pipeglass(p):clear(p,[(-1.5,TY,TZ),(1.5,TY,TZ)],capends=False);clear(p,[(-1.,TY,TZ),(-1.,2.75,-2.38),(-1.,.72,-2.35)],capends=False)
@prop
def pipe3glass(p):clear(p,[(-1.5,TY,TZ),(1.5,TY,TZ)],capends=False);clear(p,[(-.94,TY,TZ),(-.94,2.6,-1.75),(-.94,2.1,-1.5),(-.94,.55,-1.28)],capends=False)
@prop
def pipelong(p): # straight on, above the sports bar
    for x in(-1.35,1.35):clip(p,x,TY,TZ);p.rod((x,TY,TZ),(x,3.35,TZ),.015,seg=4,col=BRASS,metal=.85,rough=.28)
@prop
def pipelongglass(p):clear(p,[(-1.5,TY,TZ),(1.5,TY,TZ)],capends=False)
@prop
def hallpipe(p): # from the waterfall to the bays on either side
    for s in(-1,1):[clip(p,s*x,TY,TZ) for x in(1.1,3.4,5.8)];p.cyl(.14,.14,.12,(s*.74,TY,-2.5),(0,0,pi/2),seg=12,col=BRASS,metal=.85,rough=.25)
@prop
def hallpipeglass(p):
    for s in(-1,1):clear(p,[(s*.7,TY,-2.5),(s*1.1,TY,TZ),(s*6.,TY,TZ)],capends=False)
# ---- bars and shops
def shelves(p,x,z,w,y=0,seed=1,rows=3): # lit shelves of bottles facing +z
    p.box(w,2.5,.14,(x,y+1.3,z),col='#4a2c1c',layer=TIMBER,bev=.01);p.box(w+.12,.14,.24,(x,y+2.6,z+.04),col='#6b432b',layer=TIMBER,turn=True,bev=.02)
    for k in range(rows):yy=y+1.2+k*.44;p.box(w-.2,.03,.22,(x,yy,z+.18),col='#7a5338',bev=0,sub=0);p.box(w-.2,.32,.01,(x,yy+.2,z+.075),col='#ffcf8a',emit=.8,bev=0,sub=0);bottles(p,x-w/2+.15,x+w/2-.15,yy+.02,z+.2,int(w*7),seed*5+k)
def counter(p,x,z,w,y=0,top='#7a4a2e',o=1): # a bar front facing +z (o=-1: the other way)
    p.box(w,1.02,.5,(x,y+.58,z),col=GREEN,rough=.42,bev=.02);n=max(2,round(w/.85));[p.box(w/n-.13,.62,.03,(x+(i-(n-1)/2)*w/n,y+.6,z+o*.262),col=tint(GREEN,1.35),rough=.42,bev=.012,sub=0) for i in range(n)]
    p.box(w+.2,.07,.74,(x,y+1.13,z+o*.03),col=top,layer=TIMBER,turn=True,rough=.5,bev=.02);p.rod((x-w/2+.08,y+.28,z+o*.43),(x+w/2-.08,y+.28,z+o*.43),.028,seg=6,col=BRASS,metal=.85,rough=.28)
def taps(p,x,y,z,n=5):
    p.rod((x-n*.09,y+.34,z),(x+n*.09,y+.34,z),.035,seg=7,col=BRASS,metal=.85,rough=.25);[p.rod((x+s*n*.085,y,z),(x+s*n*.085,y+.34,z),.03,seg=6,col=BRASS,metal=.85,rough=.25) for s in(-1,1)]
    for i in range(n):p.box(.035,.15,.035,(x+(i-(n-1)/2)*.16,y+.47,z),col=[OX,WHITE,GREEN,NAVY,BRASS][i%5],bev=0,sub=0)
def tv(p,x,y,z,w=1.5,ry=0,c='#2f8f62'):
    with at(p,x,y,z,ry):p.box(w,w*.58,.07,(0,0,0),col='#101513',rough=.3,bev=.02,sub=0);p.box(w-.1,w*.58-.1,.012,(0,0,.038),col=c,emit=.95,bev=0,sub=0);p.box(w*.42,.06,.012,(-w*.2,w*.2,.045),col='#fff3cf',emit=1.,bev=0,sub=0);p.box(w*.5,.02,.012,(0,-.05,.045),col='#dff2dc',emit=1.,bev=0,sub=0);p.cyl(.07,.07,.012,(w*.12,-.05,.045),(pi/2,0,0),seg=12,col='#dff2dc',emit=1.)
def hitop(p,x,z,y=.07,r=.40):p.cyl(r,r,.05,(x,y+1.05,z),seg=16,col='#7a4a2e',layer=TIMBER);p.cyl(.04,.04,1.0,(x,y+.52,z),seg=8,col=BRASS,metal=.8,rough=.3);p.cyl(.06,.26,.05,(x,y+.03,z),seg=12,col=BRASS,metal=.8,rough=.3);p.cyl(.05,.05,.09,(x,y+1.12,z),seg=8,col=WARM,emit=.9)
@prop
def lobbybar(p): # against the back of the lobby, on the right
    shelves(p,3.95,-8.62,3.7,0,2);counter(p,3.95,-7.75,3.5);taps(p,3.4,1.16,-7.8);p.box(3.9,.012,1.6,(3.95,.078,-7.0),col='#23513c',bev=0,sub=2.)
    for i in range(4):stool(p,2.75+i*.8,-7.05,.07)
    for x in(2.9,3.95,5.0):pendant(p,x,2.3,-7.7)
    for i in range(4):p.cyl(.045,.035,.16,(4.3+i*.22,1.25,-7.7),seg=7,col=['#e0a53a','#f4ecd6','#c9523a','#e0a53a'][i],rough=.2,emit=.2)
@prop
def sportsbar(p): # the right half of the sports bar, x 6 to 12. The left half is its mirror image
    p.box(5.9,.014,5.3,(9,.08,-3.1),col='#234c39',bev=0,sub=1.5);p.box(5.6,.016,5.0,(9,.081,-3.1),col='#2c5a45',bev=0,sub=1.5)
    # the bar stands free: bottles down the middle, a counter at the front
    p.box(4.5,.95,.42,(9,.55,-5.55),col='#4a2c1c',layer=TIMBER,bev=.01);shelves(p,9,-5.62,4.3,.0,3,2);counter(p,9,-4.35,4.4);taps(p,8.0,1.16,-4.42,6);taps(p,10.2,1.16,-4.42,4)
    for x in(7.4,9.,10.6):tv(p,x,2.78,-5.48,1.45,c='#2f8f62' if x!=9. else '#3f7fb5')
    for i in range(6):stool(p,7.1+i*.76,-3.58,.07)
    for x,z in((7.5,-2.35),(10.5,-2.35)):hitop(p,x,z);[stool(p,x+math.cos(a)*.62,z+math.sin(a)*.62,.07,GREEN) for a in(.4,2.0,3.5,5.1)]
    p.box(5.4,.07,.42,(9,1.13,-.42),col='#7a4a2e',layer=TIMBER,turn=True,rough=.5,bev=.02);[p.box(.07,1.05,.3,(6.5+i*1.25,.6,-.42),col=GREEN,bev=0,sub=0) for i in range(5)];p.box(5.4,.02,.03,(9,1.07,-.62),col=WARM,emit=1.,bev=0,sub=0)
    for i in range(7):stool(p,6.7+i*.77,-1.12,.07)
    for i in range(5):p.cyl(.045,.035,.16,(6.9+i*1.05,1.25,-.42),seg=7,col=['#e0a53a','#f4ecd6','#c9523a','#e0a53a','#8fbf7a'][i],rough=.2,emit=.2)
    for x in(7.2,9.,10.8):pendant(p,x,2.35,-4.2,.24)
    tv(p,7.5,2.55,-.75,1.3,pi);tv(p,10.5,2.55,-.75,1.3,pi,'#3f7fb5')
    for x in(7.5,10.5):p.rod((x,2.9,-.75),(x,3.35,-.75),.02,seg=5,col=IRON)
@prop
def booths(p): # leather booths along the back of the right half, and more screens
    for x in(7.2,9.1,11.0):
        for s in(-1,1):p.box(.5,.42,1.0,(x+s*.62,.30,-8.15),col=LEATH,rough=.5,bev=.05);p.box(.16,.75,1.0,(x+s*.85,.72,-8.15),col=tint(LEATH,1.15),rough=.5,bev=.05)
        p.box(.62,.05,.9,(x,.80,-8.15),col='#7a4a2e',layer=TIMBER,bev=.01);p.box(.08,.72,.5,(x,.42,-8.15),col=BRASS,metal=.8,rough=.3,bev=0,sub=0);pendant(p,x,2.0,-8.15,.17);tv(p,x,1.9,-8.62,1.1,c='#2f8f62')
@prop
def rangestore(p): # the shop under the west tower: x from 0 to 4, glass to the range and a door to the promenade
    p.box(4.,.14,9.,(2,.0,-4.5),col='#b9b2a2',top=DECK,tcol=OAK,bev=0,sub=1.5)
    for z,o in((-.12,1),(-8.42,-1)):
        for x in(.1,3.9):p.box(.2,3.2,.2,(x,1.6,z),col=WHITE,bev=0,sub=2.)
        p.box(4.,.34,.24,(2,3.02,z),col=GREEN,rough=.4,bev=.01);brass(p,4.,.03,.28,(2,3.2,z));brass(p,4.,.03,.28,(2,2.84,z));p.box(3.8,.5,.14,(2,.3,z),col=GREEN,rough=.4,bev=.01) if o>0 else None
        for x in(1.3,2.7):p.box(.07,2.3,.1,(x,1.7,z),col=WHITE,bev=0,sub=0)
    awning(p,2,3.3,-8.64,3.3,1.0,.5,GREEN,CREAM,pi);awning(p,2,3.3,.24,3.3,.7,.4,GREEN,CREAM)
    # lit walls of caps, gloves and balls
    for s,x in((1,.16),(-1,3.84)):
        p.box(.1,2.7,7.4,(x,1.45,-4.4),col='#5a3622',layer=TIMBER,bev=0,sub=2.)
        for k in range(4):
            y=.55+k*.58;p.box(.34,.04,7.2,(x+s*.2,y,-4.4),col='#7a5338',bev=0,sub=0);p.box(.01,.4,7.2,(x+s*.06,y+.28,-4.4),col='#ffdfa8',emit=.55,bev=0,sub=0)
            for i in range(12):
                z=-7.7+i*.6;c=[GREEN,OX,WHITE,NAVY,'#c9a55c','#8fb0a4'][(i*5+k*3)%6]
                if k==3:p.sph(.12,(x+s*.22,y+.08,z),seg=8,ring=5,sc=(1,.75,1),col=c);p.cyl(.13,.13,.012,(x+s*.33,y+.05,z),seg=8,col=c)
                elif k==2:p.box(.26,.16,.34,(x+s*.2,y+.10,z),col=c,bev=.02,sub=0)
                elif k==1:p.box(.24,.1,.3,(x+s*.2,y+.07,z),col=WHITE,bev=0,sub=0);p.box(.25,.03,.3,(x+s*.2,y+.12,z),col=c,bev=0,sub=0)
                else:p.box(.28,.34,.4,(x+s*.2,y+.2,z),col=c,bev=.02,sub=0)
    for z in(-2.4,-4.6):
        p.box(1.0,.8,1.3,(2,.47,z),col='#f1ece0',bev=.02);p.box(1.1,.05,1.4,(2,.9,z),col=OAK,layer=TIMBER,bev=.01)
        for i in range(3):
            for j in range(3-i):p.box(.24,.12,.3,(2-.28*(2-i)/2+j*.28,.99+i*.125,z+.25),col=[WHITE,GREEN,OX][(i+j)%3],bev=.01,sub=0)
        p.sph(.11,(1.75,1.03,z-.35),seg=8,ring=6,col='#fdfcf7');p.sph(.11,(2.05,1.03,z-.35),seg=8,ring=6,col='#fdfcf7')
    counter(p,2,-6.6,1.9);p.box(.4,.3,.06,(2.3,1.36,-6.6),(-.2,0,0),col='#16191a',bev=.01)
    for z in(-1.6,-3.6,-5.6,-7.4):pendant(p,2,2.45,z,.2)
@prop
def rangestoreglass(p):
    for z in(-.12,-8.42):
        for a,b,y in((.2,1.27,.55),(1.33,2.67,.55 if z>-1 else 2.4),(2.73,3.8,.55)):p.sheet([(a,y,z),(b,y,z),(b,2.84,z),(a,2.84,z)],double=True,col=GB,rough=.08)
@prop
def printer(p): # prints names on balls and caps, in the window of the store
    p.box(1.1,.75,.6,(2,.46,-1.0),col='#f1ece0',bev=.03);p.box(1.0,.4,.5,(2,1.03,-1.0),col=GREEN,rough=.35,bev=.04);p.box(.5,.22,.02,(2,1.05,-.74),col='#bfe3c6',emit=.9,bev=0,sub=0);p.lathe([(.2,1.24),(.24,1.5),(.23,1.52),(.18,1.26)],14,(1.72,0,-1.0),col=GB,rough=.1);p.sph(.19,(1.72,1.34,-1.0),seg=9,ring=6,col='#fff',layer=BALLS)
