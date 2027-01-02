# Championship week: grandstands, hospitality, television, scoreboards, ropes, sponsor boards, and the finer things of a great course.
# Every stand and tent looks towards +z, the play. Seats are open to the sky or under glass, so the crowd can be seen from above.
from arch import *
ALL={}
def prop(f):p=Prop(f.__name__);f(p);ALL[f.__name__]=p;return f
NOGROUND={'airship'}
GOLD='#c9a24e'
def rows(p,w,n,z0,y0,dy=.40,dz=.82,aisles=(0,),alt=(GREEN,CREAM),gap=.55):
    """n rows of seats climbing away from the play; aisles are at the given x"""
    cuts=sorted([-w/2,w/2]+[a for a in aisles]);seg=[(cuts[i]+(gap if i else .12),cuts[i+1]-(gap if i<len(cuts)-2 else .12)) for i in range(len(cuts)-1)]
    for r in range(n):
        y=y0+r*dy;z=z0-r*dz;p.box(w,.10,dz+.04,(0,y,z),col='#b7ab92',layer=DECK,bev=0,sub=3.);p.box(w,dy,.05,(0,y-dy/2,z+dz/2),col='#8f866f',bev=0,sub=3.)
        for i,(a,b) in enumerate(seg):
            c=alt[(i)%len(alt)];m=max(1,int((b-a)/1.2));q=(b-a)/m
            for k in range(m):p.box(q*.90,.06,.40,(a+q*(k+.5),y+.42,z-.12),col=c,rough=.5,bev=0,sub=0);p.box(q*.90,.34,.06,(a+q*(k+.5),y+.64,z-.33),(-.16,0,0),col=c,rough=.5,bev=0,sub=0)
        for a in aisles:p.box(2*gap-.1,.05,dz*.5,(a,y+.24,z+dz*.25),col='#d9cfb6',bev=0,sub=0)
def pennant(p,x,y,z,h=1.6,c=OX,L=.9):p.rod((x,y,z),(x,y+h,z),.03,seg=6,col=WHITE);p.sph(.06,(x,y+h,z),seg=7,ring=5,col=GOLD,metal=.8,rough=.3);p.box(L,.42,.02,(x+L/2+.03,y+h-.28,z),(0,.18,.05),col=c,rough=.8,bev=0,sub=.5)
def shield(p,x,y,z,s=1.,ry=0.):
    with at(p,x,y,z,ry):p.cyl(.62*s,.62*s,.06,(0,0,0),(pi/2,0,0),seg=22,col=GOLD,metal=.6,rough=.35);p.cyl(.54*s,.54*s,.08,(0,0,.01),(pi/2,0,0),seg=22,col=DEEP,rough=.5);p.rod((-.22*s,-.3*s,.06),(.22*s,.3*s,.06),.03*s,seg=5,col=CREAM);p.rod((.22*s,-.3*s,.06),(-.22*s,.3*s,.06),.03*s,seg=5,col=CREAM);p.sph(.08*s,(0,.34*s,.06),seg=8,ring=5,col=WHITE)
FD=1.7 # how far the brickwork goes down below the grass, for stands on a slope
IVORY='#f7f1e0';LAWN2='#35603f';COP='#5c8f7c'
def shift(prof,y):return [(a,b-3.30+y) for a,b in prof]
def rear(p,W,z,h,n,doors=(),y0=0.,col=BRK2,lay=BRICK,foot=True,aw=(),win=(1.15,1.35),lit=.55):
    """a wall that looks away from the play, at z: piers, arched windows and doors, and the same entablature as the range building. h is the height up to it"""
    b=W/n
    with at(p,0,y0,z,pi):
        d=FD if foot else 0.;p.box(W,h+d,.16,(0,(h-d)/2,-.08),col=col,layer=lay,bev=0,sub=1.6)
        if foot:p.box(W+.12,.34+d,.30,(0,(.34-d)/2,-.05),col=STONE,layer=CONC,bev=.02,sub=2.4)
        for i in range(n+1):
            x=-W/2+b*i;p.box(.42,h-.04,.20,(x,h/2,.04),col=col if foot else LIME,layer=lay if foot else PAINT,bev=0,sub=1.6);p.box(.56,.42,.34,(x,.21,.04),col=STONE if foot else LIME,layer=CONC,bev=.02,sub=0);p.box(.54,.10,.30,(x,h-.12,.05),col=LIME,bev=.012,sub=0);p.box(.50,.06,.26,(x,h-.30,.05),col=LIME,bev=0,sub=0)
        for i in range(n):
            x=-W/2+b*(i+.5)
            if i in doors:
                door(p,x,.06,.03,1.45,2.15,0,GREEN)
            else:window(p,x,.78,.02,win[0],win[1],0,3,3,arch=True,lit=lit)
            if i in aw:awning(p,x,2.62,.10,b*.74,.95,.42,GREEN,CREAM)
        entab(p,W+.2,0,.06,1,True,shift(ENT,h))
def flank(p,x,z0,z1,y0,y1,s,col=CREAM,lay=SIDING,foot=BRK2,rails=True):
    """the side of a stand at x, from the front (z0, y0 high) to the back (z1, y1 high); s says which side"""
    with at(p,x,0,0,s*pi/2):
        k=-s;a,b=(k*z0,y0),(k*z1,y1);P=[(a[0],.55),(b[0],.55),b,a];P=P if b[0]>a[0] else [P[1],P[0],P[3],P[2]];p.extrude(P,.10,(0,0,0),col=col,layer=lay)
        m=(a[0]+b[0])/2;L=abs(b[0]-a[0]);p.box(L+.1,.6+FD,.20,(m,(.6-FD)/2,.02),col=foot,layer=BRICK,bev=0,sub=1.6);p.box(L+.2,.08,.28,(m,.63,.02),col=LIME,layer=CONC,bev=.01,sub=2.5)
        n=max(2,int(L/1.5))
        for i in range(n+1):
            t=i/n;X=a[0]+(b[0]-a[0])*t;Y=y0+(y1-y0)*t;p.box(.10,Y-.62,.06,(X,.62+(Y-.62)/2,.07),col=WHITE,bev=0,sub=0)
            if rails:p.rod((X,Y,0),(X,Y+.62,0),.022,seg=5,col=WHITE)
        p.rod((a[0],y0+.03,.02),(b[0],y1+.03,.02),.07,seg=6,col=WHITE)
        if rails:p.rod((a[0],y0+.62,0),(b[0],y1+.62,0),.035,seg=6,col=BRASS,metal=.7,rough=.35);p.rod((a[0],y0+.34,0),(b[0],y1+.34,0),.018,seg=5,col=WHITE)
def front(p,W,z,seed=1): # the edge towards the play: brick foot, painted board, clipped box and flowers
    p.box(W+.1,.5+FD,.16,(0,(.5-FD)/2,z),col=BRK2,layer=BRICK,bev=0,sub=2.);p.box(W+.2,.42,.10,(0,.66,z+.04),col=IVORY,bev=.01,sub=3.);p.box(W+.24,.09,.18,(0,.90,z+.03),col=GREEN,rough=.5,bev=0,sub=3.);p.box(W+.24,.035,.16,(0,.46,z+.05),col=GOLD,metal=.6,rough=.35,bev=0,sub=3.)
    n=int(W/3);b=W/n
    for i in range(n):x=-W/2+b*(i+.5);p.box(b*.80,.30+.9,.46,(x,-.30,z+.36),col=LIME,layer=CONC,bev=.02,sub=0);flowers(p,b*.72,.34,x,.24,z+.36,['#f3ead8','#d6637b','#f2c23a'] if i%2 else ['#f3ead8','#7a5ca8','#d6637b'],11,seed+i,.34,s=.10)
def lattice(p,P,Q,d=.5,n=6,r=.05,col=WHITE): # a light truss between two points, d deep, in the plane of the line and the vertical
    P,Q=np.array(P,float),np.array(Q,float);dn=np.array((0,-d,0));p.rod(tuple(P),tuple(Q),r,seg=6,col=col);p.rod(tuple(P+dn),tuple(Q+dn*.55),r*.8,seg=5,col=col)
    lo=lambda t:P+(Q-P)*t+dn*(1-.45*t)
    for i in range(n):a=P+(Q-P)*((i+.5)/n);p.rod(tuple(lo(i/n)),tuple(a),r*.5,seg=4,col=col);p.rod(tuple(a),tuple(lo((i+1)/n)),r*.5,seg=4,col=col)
def scallops(p,x0,x1,z,y,w=.5,h=.36,c1=GREEN,c2=IVORY,ry=0.,x=0,zz=0): # a cut canvas edge
    with at(p,x,0,zz,ry):
        n=max(3,int(round((x1-x0)/w)))|1;w=(x1-x0)/n
        for i in range(n):a=x0+w*i;c=c1 if i%2==0 else c2;p.sheet([(a,y-h*.62,z),(a+w*.25,y-h*.92,z),(a+w*.5,y-h,z),(a+w*.75,y-h*.92,z),(a+w,y-h*.62,z),(a+w,y,z),(a,y,z)],double=True,col=c,rough=.9)
def swoop(p,x,z,w,d,y,h,cols,per=5,circ=False,pw=1.75,lift=0.,T=(.02,.10,.24,.46,.74,1.),fin=True,flag=None):
    """a canvas roof that sweeps up to a point, cut in strips from the eave to the top; cols are the strips of one side"""
    R=[]
    for k in range(4):
        for i in range(per):R.append((k*per+i,cols[i%len(cols)]))
    def edge(u):
        if circ:a=u/(4*per)*2*pi;return math.sin(a)*w/2,math.cos(a)*d/2
        k=int(u//per)%4;f=u/per-u//per;q=-1+2*f;return [(q*w/2,d/2),(w/2,-q*d/2),(-q*w/2,-d/2),(-w/2,q*d/2)][k]
    def pt(u,t):ex,ez=edge(u);q=abs((u%per)/per-.5)*2;return np.array((x+ex*t,y+h*(1-t)**pw+lift*(q**3)*t**3*(0 if circ else 1),z+ez*t))
    for s,c in R:
        sb=2 if circ else 1;V=[];N=[];U=[];F=[];US=[s+j/sb*.9999 for j in range(sb+1)]
        for t in T:
            for u in US:
                e=.02;a=pt(min(u+e,s+.9999),t)-pt(max(u-e,s),t);b=pt(u,min(1,t+e))-pt(u,max(.01,t-e));n=np.cross(b,a);n/=max(1e-9,np.linalg.norm(n));V.append(pt(u,t));N.append(n);U.append((u*.7,t*3))
        m=len(US)
        for i in range(len(T)-1):
            for j in range(m-1):q=i*m+j;F+=[(q,q+m,q+m+1),(q,q+m+1,q+1)]
        p.push(V,N,U,F,c,0,.8,0.,.05,(0,0,0),(0,0,0))
    if fin:
        p.cyl(.07,.13,.30,(x,y+h+.0,z),seg=8,col=GOLD,metal=.8,rough=.3);p.sph(.10,(x,y+h+.22,z),seg=8,ring=6,col=GOLD,metal=.85,rough=.28)
        if flag:pennant(p,x,y+h+.2,z,1.15,flag,.75)
def dome(p,x,y,z,r,h,col=COP,seg=12): # copper, ribbed, with a gilt ball
    p.cyl(r*1.12,r*1.12,.16,(x,y+.08,z),seg=seg,col=WHITE);p.lathe([(r*1.02,.16),(r*.99,h*.30),(r*.86,h*.58),(r*.60,h*.82),(r*.24,h*.96),(.05,h)],seg,(x,y,z),col=col,rough=.5,metal=.3)
    for i in range(seg//2):
        a=2*pi*i/(seg//2);p.tube([(x+math.sin(a)*r*k*1.01,y+h*q,z+math.cos(a)*r*k*1.01) for k,q in((1.02,.16/h),(.99,.30),(.86,.58),(.60,.82),(.24,.96))],.035,4,col=tint(col,.82),rough=.5,metal=.3)
    p.lathe([(.16,0),(.20,.06),(.07,.22),(.13,.38),(.04,.55),(.02,1.1),(0,1.12)],8,(x,y+h-.03,z),col=GOLD,metal=.85,rough=.3)
@prop
def gs1(p): # six open rows with a striped shade along the top
    rows(p,10.,6,2.2,.45,aisles=(0,));front(p,10.,2.68,3)
    for s in(-1,1):flank(p,s*5.05,2.7,-2.3,.95,2.95,s)
    with at(p,0,0,-2.36,pi):
        p.box(10.1,2.95+FD,.14,(0,(2.95-FD)/2,0),col=CREAM,layer=SIDING,bev=0,sub=2.);p.box(10.2,.6+FD,.24,(0,(.6-FD)/2,.02),col=BRK2,layer=BRICK,bev=0,sub=2.);p.box(10.3,.08,.32,(0,.63,.02),col=LIME,layer=CONC,bev=.01,sub=2.5);p.box(10.3,.12,.26,(0,2.98,.02),col=WHITE,bev=.01,sub=3.);p.box(10.2,.05,.20,(0,2.84,.03),col=GOLD,metal=.6,rough=.35,bev=0,sub=3.)
        for x in(-3.75,-1.25,1.25,3.75):
            p.box(1.9,1.5,.05,(x,1.75,.09),col=LAWN2,bev=0,sub=0);[p.box(.05,1.5,.07,(x+q,1.75,.11),col=WHITE,bev=0,sub=0) for q in(-.95,0,.95)];[p.rod((x+q,1.0,.13),(x+q+.75*o,2.5,.13),.022,seg=4,col=WHITE) for q in(-.55,.55) for o in(-.55,.55)];[p.box(2.0,.06,.09,(x,y,.11),col=WHITE,bev=0,sub=0) for y in(1.0,2.5)]
        shield(p,0,1.85,.16,.72)
        for x in(-5,-2.5,0,2.5,5):p.box(.16,2.9,.12,(x,1.5,.08),col=WHITE,bev=0,sub=0)
        for x in(-3.75,3.75):flowers(p,1.7,.36,x,.0,.42,['#f3ead8','#d6637b'],8,5,.42,s=.10)
    for x in(-5,-2.5,0,2.5,5):p.rod((x,.5,-2.3),(x,5.15,-2.3),.055,seg=6,col=WHITE);p.rod((x,5.1,-2.3),(x,4.75,-.35),.035,seg=5,col=WHITE);p.rod((x,4.2,-2.3),(x,4.88,-1.1),.028,seg=5,col=WHITE)
    for i in range(20):x=-5.1+.51*i;c=GREEN if i%2==0 else IVORY;p.sheet([(x,4.74,-.3),(x+.51,4.74,-.3),(x+.51,5.16,-2.5),(x,5.16,-2.5)],double=True,col=c,rough=.9)
    scallops(p,-5.1,5.1,-.3,4.76,.51,.32);scallops(p,-5.1,5.1,2.5,5.16,.51,.28,ry=pi);p.box(10.3,.09,.09,(0,5.17,-2.4),col=WHITE,bev=0,sub=0)
    for s,c in((-1,OX),(1,GREEN)):pennant(p,s*5.0,5.15,-2.35,1.5,c,1.)
def kiosk(p,x,z,y1,c=OX,ry=0.,cols=(GREEN,IVORY)): # a round corner tower with a striped roof
    with at(p,x,0,z,ry):
        p.cyl(1.42,1.42,1.1+FD,(0,(1.1-FD)/2,0),seg=8,col=BRK2,layer=BRICK);p.cyl(1.52,1.52,.12,(0,1.14,0),seg=8,col=LIME);p.cyl(1.28,1.28,y1-1.1,(0,1.1+(y1-1.1)/2,0),seg=8,col=CREAM)
        for i in range(8):
            a=(i+.5)*pi/4
            with at(p,0,0,0,a):
                R=1.28*math.cos(pi/8);window(p,0,1.7,R,.5,1.1,0,2,3,arch=True,lit=.6)
                if y1>5:window(p,0,y1-1.75,R,.5,.95,0,2,3,arch=True,lit=.6)
            a=i*pi/4;p.rod((math.sin(a)*1.3,1.2,math.cos(a)*1.3),(math.sin(a)*1.3,y1,math.cos(a)*1.3),.06,seg=5,col=WHITE)
        p.cyl(1.42,1.42,.20,(0,y1+.04,0),seg=8,col=WHITE);p.cyl(1.45,1.45,.05,(0,y1-.1,0),seg=8,col=GOLD,metal=.6,rough=.35)
        swoop(p,0,0,3.5,3.5,y1+.10,2.5,cols,2,True,1.55,flag=c);n=16
        for i in range(n):a,b=2*pi*i/n,2*pi*(i+1)/n;m=(a+b)/2;R=1.75;y=y1+.11;p.sheet([(math.sin(a)*R,y-.20,math.cos(a)*R),(math.sin(m)*R,y-.32,math.cos(m)*R),(math.sin(b)*R,y-.20,math.cos(b)*R),(math.sin(b)*R,y,math.cos(b)*R),(math.sin(a)*R,y,math.cos(a)*R)],double=True,col=cols[(i+1)%2],rough=.9)
@prop
def gs2(p): # ten rows under glass, a brick front to the lawn and a round tower at each corner
    rows(p,18.,10,4.5,.7,aisles=(-4.5,4.5));front(p,18.,4.98,7)
    for s in(-1,1):flank(p,s*9.05,5.0,-4.3,1.15,5.15,s)
    rear(p,18.,-4.5,3.30,6,(1,4),aw=(1,4))
    with at(p,0,4.06,-4.5,pi):
        p.box(18.,1.0,.12,(0,.45,-.06),col=CREAM,layer=SIDING,bev=0,sub=2.);p.box(18.1,.10,.22,(0,.98,-.04),col=WHITE,bev=.01,sub=3.)
    shield(p,0,3.75,-4.95,1.0,pi)
    X=(-9,-4.5,0,4.5,9)
    for x in X:p.rod((x,.5,-4.45),(x,8.0,-4.45),.10,seg=8,col=WHITE);lattice(p,(x,8.0,-5.2),(x,7.35,4.0),.85,7,.06);p.sph(.13,(x,8.1,-5.2),seg=8,ring=5,col=GOLD,metal=.8,rough=.3)
    for z,y in((-5.2,8.0),(-2.1,7.78),(1.,7.56),(4.0,7.35)):p.rod((-9.3,y,z),(9.3,y,z),.06,seg=6,col=WHITE)
    for i in range(1,12):
        if i%3:x=-9+1.5*i;p.rod((x,8.0,-5.2),(x,7.35,4.0),.022,seg=4,col=WHITE)
    p.box(18.8,.20,.10,(0,7.34,4.08),col=WHITE,bev=0,sub=3.);scallops(p,-9.4,9.4,4.14,7.30,.55,.46);p.box(18.8,.06,.14,(0,7.28,4.10),col=GOLD,metal=.6,rough=.35,bev=0,sub=3.)
    p.box(18.8,.20,.10,(0,7.99,-5.26),col=WHITE,bev=0,sub=3.);scallops(p,-9.4,9.4,5.32,7.95,.55,.46,ry=pi)
    for x in(-6.75,-2.25,2.25,6.75):p.rod((x,7.25,-.6),(x,6.75,-.6),.012,seg=4,col=IRON);p.sph(.15,(x,6.65,-.6),seg=8,ring=6,col='#ffe6b0',emit=.9)
    for s,c in((-1,OX),(1,NAVY)):kiosk(p,s*10.45,-3.9,5.3,c)
    for x,c in((-4.5,GREEN),(4.5,GREEN)):pennant(p,x,8.0,-5.2,1.7,c,1.1)
@prop
def gs2glass(p):p.sheet([(-9.3,7.37,4.0),(9.3,7.37,4.0),(9.3,8.02,-5.2),(-9.3,8.02,-5.2)],double=True,col='#e9f2ea',rough=.1)
@prop
def gs3(p): # the great stand: two decks, a floor of boxes between them, a colonnade to the lawn and two domed towers
    rows(p,24.,8,5.9,.7,aisles=(-6,6));front(p,24.,6.42,11)
    for s in(-1,1):flank(p,s*12.05,6.4,.2,1.15,4.35,s)
    # the floor of boxes
    p.box(24.1,.26,6.4,(0,3.92,-3.40),col=CREAM,top=DECK,tcol='#b08a62',bev=0,sub=3.);p.box(24.2,.42,.12,(0,3.86,-.16),col=IVORY,bev=0,sub=3.);p.box(24.2,.06,.16,(0,4.08,-.16),col=GOLD,metal=.6,rough=.35,bev=0,sub=3.)
    xrail(p,-12,12,-.22,4.05,.85,n=18)
    for i in range(9):x=-12+i*3;p.box(.16,2.1,3.0,(x,5.1,-2.9),col=CREAM,bev=0,sub=0);p.box(.20,2.2,.20,(x,5.1,-1.35),col=WHITE,bev=0,sub=0)
    p.box(24.,2.1,.1,(0,5.1,-4.3),col='#7d3a30',emit=.10,bev=0,sub=3.);p.box(24.,.03,2.9,(0,4.07,-2.9),col='#234a3b',bev=0,sub=3.)
    for i in range(8):
        x=-10.5+i*3;table(p,x,-2.0,.5,4.05,top=CREAM);[chair(p,x+q,-1.9,0.,4.05) for q in(-.85,.85)];p.sph(.13,(x,5.95,-2.3),seg=8,ring=5,col='#ffe2a6',emit=1.);p.box(1.3,.7,.05,(x,5.3,-4.22),col='#2f8f62',emit=.5,bev=0,sub=0);flowers(p,1.6,.2,x,4.95,-.20,['#f3ead8','#d6637b','#f2c23a'],6,i,.16,s=.07)
    # the upper deck
    rows(p,24.,7,1.0,6.4,dy=.48,aisles=(-6,6),alt=(CREAM,GREEN));p.box(24.1,.55,.12,(0,6.22,1.46),col=IVORY,bev=0,sub=3.);p.box(24.2,.08,.18,(0,6.52,1.47),col=GREEN,rough=.5,bev=0,sub=3.);p.box(24.2,.045,.16,(0,6.0,1.47),col=GOLD,metal=.6,rough=.35,bev=0,sub=3.);p.rod((-12,7.15,1.44),(12,7.15,1.44),.035,seg=6,col=BRASS,metal=.7,rough=.35);[p.rod((x,6.5,1.44),(x,7.15,1.44),.02,seg=4,col=WHITE) for x in np.linspace(-12,12,17)]
    p.sheet([(-12,6.02,1.42),(-12,8.7,-4.6),(12,8.7,-4.6),(12,6.02,1.42)],col=CREAM)
    for s in(-1,1):
        with at(p,s*12.05,0,0,s*pi/2):
            k=-s;P=[(k*1.45,6.0),(k*-4.6,6.0),(k*-4.6,9.95),(k*1.45,6.95)];P=P if k<0 else P[::-1];p.extrude(P,.10,(0,0,0),col=CREAM,layer=SIDING);p.rod((k*1.45,7.0,.02),(k*-4.6,10.0,.02),.07,seg=6,col=WHITE);p.box(6.1,.14,.2,(k*-1.58,6.0,.02),col=WHITE,bev=0,sub=0)
    # to the lawn: brick arches, a terrace, tall doors, and a gable with the crest
    rear(p,24.,-6.55,3.30,8,(1,3,4,6),aw=(1,6));xrail(p,-12,12,-6.75,4.06,.95,n=16)
    rear(p,24.,-4.95,2.95,8,(0,1,2,3,4,5,6,7),4.06,CREAM,SIDING,False,aw=(0,1,2,5,6,7))
    with at(p,0,7.75,-4.95,pi):
        p.box(24.,1.9,.14,(0,.95,-.07),col=CREAM,layer=SIDING,bev=0,sub=2.)
        for i in range(8):window(p,-10.5+3*i,.30,.02,.85,.85,0,2,2,arch=True,lit=.5)
        for i in range(9):p.box(.34,1.85,.14,(-12+3*i,.95,.03),col=LIME,bev=0,sub=0)
        mould(p,shift(ENT,1.85),24.3,0,.06,1);[p.box(.15,.10,.12,(-12+(i+.5)*.3,2.34,.19),col=WHITE,bev=0,sub=0) for i in range(80)]
        p.extrude([(-4.9,2.6),(4.9,2.6),(0,4.6)],.34,(0,0,.06),col=IVORY)
        for s in(-1,1):p.extrude([(s*5.3,2.58),(s*5.3,2.82),(0,4.98),(0,4.70)][::s],.56,(0,0,.10),col=LIME)
        shield(p,0,3.42,.32,1.15)
    for i in range(7):
        x=-9+3*i
        if i!=3:hedge(p,1.5,.45,.34,x,4.06,-6.42,seed=i)
    # the roof
    X=(-12,-6,0,6,12)
    for x in X:p.rod((x,9.6,-4.7),(x,13.3,-4.7),.12,seg=8,col=WHITE);lattice(p,(x,13.3,-5.6),(x,12.4,2.6),1.0,7,.075);p.sph(.15,(x,13.42,-5.6),seg=8,ring=5,col=GOLD,metal=.8,rough=.3)
    for z,y in((-5.6,13.3),(-2.9,13.0),(-.15,12.7),(2.6,12.4)):p.rod((-12.4,y,z),(12.4,y,z),.07,seg=6,col=WHITE)
    for i in range(1,16):
        if i%4:x=-12+1.5*i;p.rod((x,13.3,-5.6),(x,12.4,2.6),.024,seg=4,col=WHITE)
    for z,y,o in((2.68,12.38,1),(-5.68,13.28,-1)):p.box(25.,.24,.10,(0,y,z),col=WHITE,bev=0,sub=3.);p.box(25.,.06,.16,(0,y-.10,z+o*.03),col=GOLD,metal=.6,rough=.35,bev=0,sub=3.);scallops(p,-12.5,12.5,o*z+.06,y-.08,.6,.52,ry=0 if o>0 else pi)
    for x in(-9,-3,3,9):p.rod((x,12.2,-1.4),(x,11.6,-1.4),.014,seg=4,col=IRON);p.sph(.18,(x,11.5,-1.4),seg=8,ring=6,col='#ffe6b0',emit=.9)
    # the towers
    for s in(-1,1):
        cx,cz,w=s*13.75,-4.55,3.3
        p.box(w,9.5+FD,w,(cx,(9.5-FD)/2,cz),col=BRK2,layer=BRICK,bev=0,sub=1.7);p.box(w+.24,.5+FD,w+.24,(cx,(.5-FD)/2,cz),col=STONE,layer=CONC,bev=.03,sub=2.)
        for a in range(4):
            with at(p,cx,0,cz,a*pi/2):
                D=w/2;[mould(p,shift(ENT,y),w+.5,0,D-.02,1,sub=4.) for y in(3.30,8.95)];[p.box(.14,.09,.11,(-w/2+(k+.5)*w/11,y+.43,D+.12),col=WHITE,bev=0,sub=0) for y in(3.30,8.95) for k in range(11)]
                if a==2:door(p,0,.06,D+.03,1.3,2.1,0,GREEN)
                elif (a==0)or(a==1 and s>0)or(a==3 and s<0):window(p,0,.9,D+.01,1.,1.4,0,2,3,arch=True,lit=.55)
                if a==2 or a==0 or (a==1 and s>0)or(a==3 and s<0):window(p,0,4.75,D+.01,1.05,2.3,0,2,4,arch=True,lit=.6);p.cyl(.42,.42,.08,(0,8.3,D),(pi/2,0,0),seg=18,col=LIME);p.cyl(.33,.33,.10,(0,8.3,D+.01),(pi/2,0,0),seg=18,col=GLASS,rough=.15,emit=.6)
        for sx in(-1,1):
            for sz in(-1,1):quoins(p,cx+sx*(w/2+.02),cz+sz*(w/2+.02),.5,3.2,.5,.5,.34,sx,sz);quoins(p,cx+sx*(w/2+.02),cz+sz*(w/2+.02),4.1,8.85,.5,.5,.36,sx,sz)
        p.cyl(1.30,1.30,1.5,(cx,10.45,cz),seg=8,col=WHITE)
        for a in range(8):
            with at(p,cx,0,cz,(a+.5)*pi/4):window(p,0,9.95,1.30*math.cos(pi/8)+.01,.5,.85,0,2,2,arch=True,lit=.95)
        dome(p,cx,11.2,cz,1.36,1.7,seg=16);pennant(p,cx,13.9,cz,1.5,OX if s<0 else NAVY,1.2)
    for x,c in((-6,GREEN),(0,NAVY),(6,GREEN)):pennant(p,x,13.3,-5.6,2.1,c,1.4)
@prop
def gs3glass(p):
    p.sheet([(-12.4,12.43,2.6),(12.4,12.43,2.6),(12.4,13.33,-5.6),(-12.4,13.33,-5.6)],double=True,col='#e9f2ea',rough=.1)
def drape(p,x,z,y,h=2.9,c=IVORY): # a tied back curtain round a post
    p.lathe([(.20,-.02),(.17,-h*.22),(.075,-h*.52),(.13,-h*.72),(.17,-h+.03)],7,(x,y+h,z),col=c,rough=.9);p.cyl(.10,.10,.06,(x,y+h*.48,z),seg=7,col=GOLD,metal=.5,rough=.4)
def dine(p,x,z,y=0.,r=.62,seed=0,n=4,cloth='#fbf8ef',seat=WHITE): # a laid table
    p.cyl(r,r*1.04,.72,(x,y+.38,z),seg=14,col=cloth,rough=.9);p.cyl(r*.42,r*.42,.02,(x,y+.755,z),seg=10,col=[OX,GREEN,NAVY][seed%3],rough=.9);p.sph(.15,(x,y+.90,z),seg=7,ring=5,sc=(1,.8,1),col=['#d6637b','#f3ead8','#f2c23a','#c98bb0'][seed%4],layer=HEDGE)
    for i in range(n):
        a=2*pi*(i+.5)/n+seed*.4;X,Z=x+math.sin(a)*(r+.30),z+math.cos(a)*(r+.30);p.cyl(.07,.07,.012,(x+math.sin(a)*r*.68,y+.755,z+math.cos(a)*r*.68),seg=7,col='#e9e4d6')
        with at(p,X,y,Z,a+pi):p.box(.42,.05,.40,(0,.46,0),col=GREEN,rough=.8,bev=0,sub=0);p.box(.42,.46,.04,(0,.76,-.2),(-.12,0,0),col=seat,bev=0,sub=0);[p.box(.035,.46,.035,(sx*.18,.23,sz*.17),col=seat,bev=0,sub=0) for sx in(-1,1) for sz in(-1,1)]
def deckbase(p,w,d,z=0.,y=.16,steps=(),sw=2.4): # boards on a stone foot, with steps down to the grass; steps are (x, side)
    p.box(w,.12,d,(0,y-.06,z),col='#c9b78f',layer=DECK,bev=.01,sub=3.);p.box(w-.1,FD,d-.1,(0,y-.12-FD/2,z),col=BRK2,layer=BRICK,bev=0,sub=3.);p.box(w+.06,.09,d+.06,(0,y-.06,z),col=WHITE,bev=0,sub=3.)
    for x,s in steps:
        for i in range(4):p.box(sw,.9,.34,(x,y-.14*(i+1)-.45,z+s*(d/2+.17+.34*i)),col=STONE,layer=FLAG,bev=.01,sub=0)
def tubs(p,x,z,y=.16,h=.9):p.lathe([(.16,0),(.20,.05),(.27,.36),(.31,.42),(.25,.42)],10,(x,y,z),col=STONE);ball(p,.28,x,y+.62,z,LEAF,9);ball(p,.19,x,y+1.02,z,LEAF,8) if h>.8 else None
def porch(p,z=4.55,seed=0): # what stands out in front of a tent: tables under parasols, box hedge, the way in
    for s in(-1,1):dine(p,s*4.1,z-.1,.16,.48,seed+s,3);umbrella(p,s*4.1,z-.1,1.3,2.45,.16,*( (GREEN,IVORY) if (seed+s)%2 else (OX,IVORY)))
    for s in(-1,1):tubs(p,s*1.5,z+.35);hedge(p,3.0,.50,.34,s*4.55,.16,z+.72,seed=seed+3);p.rod((s*1.28,.16,z+.62),(s*1.28,1.05,z+.62),.03,seg=6,col=BRASS,metal=.8,rough=.3)
    p.box(2.1,.02,1.9,(0,.17,z-.05),col='#7a2b26',bev=0,sub=0)
def rearend(p,z,seed=0): # the other side of it: planting along the boards
    for s in(-1,1):flowers(p,3.6,.46,s*3.7,-.10,z-.42,['#f3ead8','#d6637b','#7a5ca8','#f2c23a'],15,seed+s+2,.52,s=.11);tubs(p,s*1.35,z+.32)
@prop
def mq(p): # hospitality marquee: two peaks, open sides with the curtains tied back, tables laid inside
    deckbase(p,12.8,10.0,.55,steps=((0,1),(0,-1)));H=3.05
    for x in(-3.05,3.05):swoop(p,x,-.4,6.1,7.,H,2.5,(IVORY,IVORY,'#fdfaf0',IVORY,IVORY),5,lift=.06,flag=OX if x<0 else GREEN)
    for x in(-3.05,3.05):
        for k in range(4):sx,sz=((-1,-1),(1,-1),(1,1),(-1,1))[k];p.tube([(x+sx*3.05*t,H+2.5*(1-t)**1.75+.07*t**3+.02,-.4+sz*3.5*t) for t in(.04,.12,.26,.48,.75,1.)],.05,4,col=GREEN,rough=.8)
    p.tube([(-.02,H+.03+.05*math.sin(t*9),-.4+3.5*t) for t in np.linspace(-1,1,7)],.06,4,col='#d8d1bd',rough=.8)
    for o,z in((0,3.12),(pi,3.92)):scallops(p,-6.1,6.1,z,H+.07,.55,.40,ry=o);p.box(12.3,.06,.05,(0,H+.06,z if not o else -z),col=GOLD,metal=.6,rough=.4,bev=0,sub=0)
    for s in(-1,1):scallops(p,-3.5,3.5,0,H+.07,.5,.40,ry=pi/2*s,x=s*6.12,zz=-.4)
    for x in(-6,-3,0,3,6):
        for z in(3.05,-3.85):p.rod((x,.1,z),(x,H+.05,z),.05,seg=6,col=WHITE);drape(p,x,z,.16,2.8)
    for s in(-1,1): # the ends: clear arched panes in a low panel
        with at(p,s*6.02,.16,-.4,s*pi/2):p.box(6.7,.85,.05,(0,.42,0),col=IVORY,rough=.8,bev=0,sub=0);[p.box(.06,2.0,.06,(q,1.8,0),col=WHITE,bev=0,sub=0) for q in(-3.3,-1.1,1.1,3.3)];p.box(6.7,.06,.08,(0,.88,0),col=WHITE,bev=0,sub=0)
    i=0
    for x in(-4.5,-1.5,1.5,4.5):
        for z in(-2.6,1.5):dine(p,x+(.25 if z>0 else -.15),z,.16,.62,i);i+=1
    p.box(3.2,1.0,.55,(0,.66,-.5),col=GREEN,rough=.5,bev=.02,sub=0);p.box(3.4,.06,.75,(0,1.19,-.5),col='#7a4a2e',layer=TIMBER,bev=0,sub=0);[p.cyl(.05,.05,.26,(-1.3+j*.37,1.34,-.45),seg=6,col=c,rough=.2) for j,c in enumerate(['#2d5a3d','#8a5a22','#e9e4d6','#2d5a3d','#c9523a','#e9e4d6','#8a5a22','#2d5a3d'])]
    for x in(-3.05,3.05):p.rod((x,H+2.2,-.4),(x,2.75,-.4),.012,seg=4,col=BRASS);p.cyl(.42,.42,.04,(x,2.7,-.4),seg=14,col=BRASS,metal=.8,rough=.3);[p.sph(.055,(x+math.sin(a)*.42,2.78,-.4+math.cos(a)*.42),seg=5,ring=4,col='#ffe2a6',emit=1.) for a in np.linspace(0,2*pi,9)[:-1]]
    porch(p,4.55,1);rearend(p,-4.4,4)
@prop
def mqglass(p):
    for s in(-1,1):
        for a,b in((-3.3,-1.1),(-1.1,1.1),(1.1,3.3)):p.sheet([(s*6.02,1.04,-.4+a),(s*6.02,1.04,-.4+b),(s*6.02,2.8,-.4+b),(s*6.02,2.8,-.4+a)],double=True,col='#e9f2ea',rough=.1)
@prop
def mqb(p): # a round tent in green and ivory with a little one on each side
    deckbase(p,12.8,10.0,.55,steps=((0,1),(0,-1)));H=3.0
    swoop(p,0,-.3,8.2,8.2,H,3.3,(GREEN,IVORY),6,True,1.6,flag=OX);n=24
    for i in range(n):a,b=2*pi*i/n,2*pi*(i+1)/n;m=(a+b)/2;R=4.1;p.sheet([(math.sin(a)*R,H-.24,-.3+math.cos(a)*R),(math.sin(m)*R,H-.42,-.3+math.cos(m)*R),(math.sin(b)*R,H-.24,-.3+math.cos(b)*R),(math.sin(b)*R,H+.01,-.3+math.cos(b)*R),(math.sin(a)*R,H+.01,-.3+math.cos(a)*R)],double=True,col=(IVORY,GREEN)[i%2],rough=.9)
    for i in range(10):a=2*pi*(i+.5)/10;x,z=math.sin(a)*3.95,-.3+math.cos(a)*3.95;p.rod((x,.1,z),(x,H,z),.05,seg=6,col=WHITE);drape(p,x,z,.16,2.75)
    for s in(-1,1):
        swoop(p,s*5.15,-1.9,2.5,2.5,2.7,1.5,(IVORY,GREEN,IVORY),3,lift=.05,flag=GREEN)
        for sx in(-1,1):
            for sz in(-1,1):p.rod((s*5.15+sx*1.15,.1,-1.9+sz*1.15),(s*5.15+sx*1.15,2.75,-1.9+sz*1.15),.045,seg=6,col=WHITE)
        for q in range(4):scallops(p,-1.25,1.25,1.26,2.75,.42,.28,ry=q*pi/2,x=s*5.15,zz=-1.9)
        p.box(1.6,.95,.5,(s*5.15,.62,-1.9),col=OX if s>0 else GREEN,rough=.5,bev=.02,sub=0);p.box(1.8,.05,.68,(s*5.15,1.12,-1.9),col=IVORY,bev=0,sub=0);[p.cyl(.09,.05,.16,(s*5.15-.6+j*.3,1.22,-1.9),seg=7,col=c) for j,c in enumerate(['#e0a53a','#c9523a','#f4ecd6','#e0a53a','#6a8f3c'])]
    dine(p,0,-.3,.16,.85,2,6);[dine(p,math.sin(a)*2.5,-.3+math.cos(a)*2.5,.16,.55,i,3) for i,a in enumerate(np.linspace(0,2*pi,7)[:-1]+.52)]
    p.cyl(.07,.07,3.,(0,4.6,-.3),seg=6,col=WHITE);p.cyl(.62,.62,.05,(0,2.75,-.3),seg=16,col=BRASS,metal=.8,rough=.3);[p.sph(.06,(math.sin(a)*.62,2.84,-.3+math.cos(a)*.62),seg=5,ring=4,col='#ffe2a6',emit=1.) for a in np.linspace(0,2*pi,11)[:-1]]
    porch(p,4.55,2);rearend(p,-4.4,9)
@prop
def mqc(p): # three square pagodas in a row
    deckbase(p,12.8,10.0,.55,steps=((0,1),(0,-1)));H=2.85
    for i,x in enumerate((-4.15,0,4.15)):
        c=(OX,GREEN,OX)[i];h=3.3 if i==1 else 2.7;swoop(p,x,-.3,4.1,5.4,H,h,(IVORY,),4,pw=2.3,lift=.10,flag=c)
        for k in range(4):sx,sz=((-1,-1),(1,-1),(1,1),(-1,1))[k];p.tube([(x+sx*2.05*t,H+h*(1-t)**2.3+.10*t**3+.02,-.3+sz*2.7*t) for t in(.04,.12,.26,.48,.75,1.)],.045,4,col=c,rough=.8)
        for o,z in((0,2.42),(pi,3.02)):scallops(p,x-2.05 if not o else -x-2.05,x+2.05 if not o else -x+2.05,z,H+.08,.46,.36,c,IVORY,ry=o)
        p.rod((x,H+h-.4,-.3),(x,2.7,-.3),.012,seg=4,col=BRASS);p.sph(.20,(x,2.55,-.3),seg=9,ring=6,col='#ffe6b0',emit=.9)
    for x in(-2.08,2.08):p.box(.16,.07,5.4,(x,H+.10,-.3),col=IVORY,bev=0,sub=0)
    for s,c in((-1,OX),(1,OX)):scallops(p,-2.7,2.7,0,H+.08,.46,.36,c,IVORY,ry=s*pi/2,x=s*6.22,zz=-.3)
    for x in(-6.15,-2.08,2.08,6.15):
        for z in(2.35,-2.95):p.rod((x,.1,z),(x,H+.05,z),.05,seg=6,col=WHITE);drape(p,x,z,.16,2.62)
    i=0
    for x in(-4.15,4.15):
        for z in(-1.5,1.0):dine(p,x,z,.16,.62,i);i+=1
    p.box(3.,1.0,.5,(0,.66,-1.9),col=OX,rough=.5,bev=.02,sub=0);p.box(3.2,.06,.7,(0,1.19,-1.9),col='#7a4a2e',layer=TIMBER,bev=0,sub=0);[p.cyl(.05,.05,.26,(-1.2+j*.4,1.34,-1.9),seg=6,col=c,rough=.2) for j,c in enumerate(['#2d5a3d','#8a5a22','#e9e4d6','#2d5a3d','#c9523a','#e9e4d6','#8a5a22'])];dine(p,0,.9,.16,.7,2,5)
    for s in(-1,1):[flowers(p,.4,1.9,s*6.0,.16,z,['#f3ead8','#d6637b'],6,int(z*3+9),.42,s=.1) for z in(-1.6,1.1)]
    porch(p,4.55,3);rearend(p,-4.4,14)
def dormer3(p,x,y,z,ry=0.,w=1.1): # a small dormer on a slope; z is where its face stands
    with at(p,x,y,z,ry):
        p.box(w,1.0,1.5,(0,.5,-.75),col=WHITE,bev=0,sub=0);window(p,0,.14,.01,w*.62,.72,0,2,2,lit=.7,sill=False)
        for s in(-1,1):p.sheet([(s*(w/2+.16),.92,.16),(s*(w/2+.16),.92,-1.7),(0,1.45,-1.7),(0,1.45,.16)][::s],double=True,col=GROOF,layer=ROOF)
        p.extrude([(-w/2,.96),(w/2,.96),(0,1.42)],.06,(0,0,.02),col=WHITE)
def window_at(p,a,R,y):
    with at(p,0,0,0,(a+.5)*pi/4):window(p,0,y,R,.46,.78,0,2,2,arch=True,lit=.95)
@prop
def pav(p): # the Patrons' Pavilion: brick arches below, a deep balcony, tall doors, a slate roof with dormers and a lantern
    W=17.;D=8.2;zc=-.8;zf=zc+D/2;zb=zc-D/2
    p.box(W+3.,.22+FD,D+5.4,(0,(.22-FD)/2,.5),col=STONE,layer=FLAG,bev=.02,sub=2.5);[p.box(4.-.0,.9,.36,(0,.10-.12*i-.45,.5+D/2+2.7+.18+.34*i),col=STONE,layer=FLAG,bev=.01,sub=0) for i in range(3)]
    with at(p,0,.2,0,0):
        with at(p,0,0,0,pi):rear(p,W,-zf,3.15,5,(1,2,3))
        rear(p,W,zb,3.15,5,(0,2,4),aw=(0,4))
        for s in(-1,1):
            with at(p,s*W/2,0,zc,s*pi/2):p.box(D,3.2,.14,(0,1.6,-.07),col=BRK2,layer=BRICK,bev=0,sub=1.6);[window(p,x,.78,.02,1.1,1.3,0,3,3,arch=True,lit=.55) for x in(-2.4,0,2.4)];entab(p,D+.3,0,.06,1,True,shift(ENT,3.15))
    y=4.1;p.box(W+2.4,.20,D+4.2,(0,y-.02,.9),col=CREAM,top=DECK,tcol='#b08a62',bev=.02,sub=3.);p.box(W+2.5,.07,D+4.3,(0,y-.14,.9),col=GOLD,metal=.6,rough=.35,bev=0,sub=4.)
    for x in(-9.3,-5.6,-1.9,1.9,5.6,9.3):column(p,x,zf+2.75,y-.32,.17,.2)
    xrail(p,-W/2-1.1,W/2+1.1,zf+2.9,y+.08,.95,n=13);xrail(p,-W/2-1.1,W/2+1.1,zb-1.05,y+.08,.95,n=13)
    for s in(-1,1):
        with at(p,s*(W/2+1.1),0,.9,pi/2):xrail(p,-(D+4.)/2,(D+4.)/2,0,y+.08,.95,n=9)
    with at(p,0,y+.08,0,0): # upstairs
        p.box(W,3.0,D,(0,1.5,zc),col=CREAM,layer=SIDING,bev=0,sub=2.)
        for a,Z,n,L in((0,zf,7,W),(pi,-zb,7,W)):
            with at(p,0,0,0,a):
                for i in range(n):x=-L/2+L/n*(i+.5);door(p,x,.02,Z+.03,1.4,2.05,0,WHITE,LIME,True,True) if i!=n//2 or a else door(p,x,.02,Z+.03,1.7,2.2,0,GREEN)
                for i in range(n+1):x=-L/2+L/n*i;p.box(.26,2.95,.14,(x,1.48,Z+.03),col=WHITE,bev=0,sub=0);p.box(.36,.14,.22,(x,2.78,Z+.04),col=WHITE,bev=0,sub=0)
        for s in(-1,1):
            with at(p,s*W/2,0,zc,s*pi/2):[window(p,x,.7,.02,1.0,1.4,0,3,3,arch=True,lit=.6) for x in(-2.6,0,2.6)]
    t=y+3.08
    for a,Z,L in((0,zf,W),(pi,-zb,W)):
        with at(p,0,0,0,a):entab(p,L+.4,0,Z+.02,1,True,shift(ENT,t-.1))
    for s in(-1,1):
        with at(p,s*W/2,0,zc,s*pi/2):entab(p,D+.4,0,.02,1,True,shift(ENT,t-.1))
    with at(p,0,0,zc,0):
        hip(p,W+.3,D+.3,t+.70,2.9,.45,GROOF);[dormer3(p,x,t+1.10,2.9) for x in(-5.4,5.4)];[dormer3(p,x,t+1.10,2.9,pi) for x in(-5.4,0,5.4)]
        # the gable over the door, with the crest
        p.extrude([(-2.6,0),(2.6,0),(0,1.75)],.3,(0,t+.60,D/2+.10),col=IVORY)
        for s in(-1,1):p.extrude([(s*2.95,-.02),(s*2.95,.20),(0,2.10),(0,1.84)][::s],.5,(0,t+.60,D/2+.14),col=LIME);p.sheet([(s*2.95,t+.80,D/2+.3),(s*2.95,t+.80,D/2-2.2),(0,t+2.70,D/2-4.0),(0,t+2.70,D/2+.3)][::s],double=True,col=GROOF,layer=ROOF)
        shield(p,0,t+1.28,D/2+.36,.82)
        p.cyl(1.05,1.05,1.3,(0,t+4.0,0),seg=8,col=WHITE);[window_at(p,a,1.05*math.cos(pi/8)+.01,t+3.62) for a in range(8)];dome(p,0,t+4.62,0,1.10,1.35,seg=16)
        for x in(-7.,7.):chimney(p,x,t+1.3,-.6,2.2,1.0,.8,BRK2)
    for i,x in enumerate((-7.2,-3.8,3.8,7.2)):dine(p,x,zf+1.6,y+.08,.5,i,3);umbrella(p,x,zf+1.6,1.25,2.35,y+.08,*((GREEN,IVORY) if i%2 else (OX,IVORY)))
    for i in range(6):x=-7.75+3.1*i;flowers(p,1.7,.28,x,y+.95,zf+3.02,['#f3ead8','#d6637b','#f2c23a'],9,i,.24,s=.09)
    for s in(-1,1):tubs(p,s*2.6,zf+3.4,.22);hedge(p,5.2,.55,.5,s*6.0,.22,zf+3.45,seed=5+s);pennant(p,s*(W/2+1.1),y+1.0,zf+2.9,2.2,OX if s<0 else NAVY,1.2)
@prop
def cam(p): # camera tower, its foot dressed in the club's colours
    S='#d5d9da';k=lambda y:1.12-y*.030
    for x in(-1,1):
        for z in(-1,1):p.rod((x*k(0),-FD*.5,z*k(0)),(x*k(6),6.0,z*k(6)),.055,seg=6,col=S,metal=.6,rough=.35)
    for a in range(4):
        with at(p,0,0,0,a*pi/2):
            for y in(2.35,4.15):w=k(y);v=k(y+1.8);p.rod((-w,y,w),(w,y,w),.032,seg=5,col=S,metal=.6,rough=.35);p.rod((-w,y,w),(v,y+1.75,v),.024,seg=4,col=S,metal=.6,rough=.35);p.rod((w,y,w),(-v,y+1.75,v),.024,seg=4,col=S,metal=.6,rough=.35)
            w=k(1.2);p.box(w*2.05,1.75,.04,(0,1.33,w+.03),col=GREEN,rough=.85,bev=0,sub=0);p.box(w*2.06,.10,.06,(0,2.18,w+.03),col=GOLD,metal=.5,rough=.4,bev=0,sub=0);p.box(w*2.06,.10,.06,(0,.48,w+.03),col=IVORY,bev=0,sub=0);shield(p,0,1.35,w+.07,.62)
            p.box(2.5,.10,.14,(0,6.0,1.20),col=WHITE,bev=0,sub=0);p.box(2.4,.62,.05,(0,6.42,1.16),col=GREEN,rough=.8,bev=0,sub=0);p.box(2.46,.07,.11,(0,6.76,1.16),col=WHITE,bev=0,sub=0);p.box(2.42,.05,.07,(0,6.16,1.17),col=GOLD,metal=.5,rough=.4,bev=0,sub=0)
            scallops(p,-1.42,1.42,1.43,8.34,.36,.30,GREEN,IVORY)
            flowers(p,1.5,.3,0,-.05,k(0)+.34,['#f3ead8','#d6637b'],6,a+2,.34,s=.09)
    p.box(2.5,.10,2.5,(0,6.0,0),col=WOOD,layer=DECK,bev=0);[p.rod((x*1.16,6.0,z*1.16),(x*1.16,8.3,z*1.16),.035,seg=6,col=WHITE) for x in(-1,1) for z in(-1,1)]
    swoop(p,0,0,2.84,2.84,8.28,1.25,(IVORY,),3,pw=1.7,flag=OX)
    for i in range(14):p.rod((-.22,.3+i*.42,-k(i*.42)-.16),(.22,.3+i*.42,-k(i*.42)-.16),.016,seg=4,col=S,metal=.6,rough=.35)
    for s in(-1,1):p.rod((s*.24,0,-k(0)-.18),(s*.24,6.3,-k(6)-.16),.025,seg=5,col=S,metal=.6,rough=.35)
    for a in(.5,2.6,4.7):p.rod((.25+math.sin(a)*.42,6.05,.25+math.cos(a)*.42),(.25,7.0,.25),.03,seg=5,col=IRON)
    p.cyl(.10,.10,.12,(.25,7.04,.25),seg=8,col=IRON);p.box(.36,.40,.86,(.25,7.30,.30),col='#2b3032',rough=.4,bev=.04,sub=0);p.cyl(.17,.20,.50,(.25,7.32,.95),(pi/2,0,0),seg=14,col='#15191a',rough=.3);p.cyl(.155,.155,.02,(.25,7.32,1.21),(pi/2,0,0),seg=14,col='#40566b',rough=.1,metal=.3);p.box(.22,.16,.30,(.25,7.60,.30),col='#2b3032',rough=.4,bev=.02,sub=0);p.box(.1,.1,.02,(.25,7.62,.47),col='#e2402c',emit=1.,bev=0,sub=0)
    p.rod((.10,7.25,-.12),(-.12,7.05,-.62),.02,seg=5,col=IRON);p.box(.40,.28,.04,(.62,7.35,-.05),(0,-.5,0),col='#2f8f62',emit=.6,bev=0,sub=0)
@prop
def camman(p): # the man behind it, in a cap and headphones; he looks towards the play
    N='#22324e';K='#c9b48a';H='#d8a684'
    for s in(-1,1):p.tube([(s*.10,6.06,-.62),(s*.11,6.45,-.60),(s*.10,6.86,-.64)],.075,7,col=K,rough=.95);p.box(.11,.08,.27,(s*.10,6.09,-.56),col='#e9e4d6',bev=.02,sub=0);p.tube([(s*.20,7.36,-.62),(s*.27,7.12,-.48),(s*.12,7.10,-.22)],.045,6,col=N,rough=.95);p.sph(.055,(s*.12,7.10,-.20),seg=6,ring=5,col=H);p.cyl(.055,.055,.05,(s*.125,7.66,-.58),(0,0,pi/2),seg=8,col='#15191a')
    p.lathe([(.15,0),(.17,.10),(.205,.40),(.16,.55),(.06,.60)],10,(0,6.82,-.63),col=N,rough=.95)
    p.cyl(.05,.05,.12,(0,7.45,-.62),seg=7,col=H);p.sph(.115,(0,7.63,-.59),seg=10,ring=8,sc=(.9,1.1,1.),col=H,rough=.8);p.sph(.122,(0,7.68,-.60),seg=10,ring=6,sc=(.95,.85,1.),col=GREEN,rough=.9);p.box(.17,.02,.14,(0,7.68,-.44),col=GREEN,bev=.005,sub=0)
@prop
def trk(p): # outside broadcast truck: a dark green tractor, a cream trailer with its side let out, steps and an awning
    Y=.95;CH='#c9ccce'
    p.box(9.4,2.75,2.5,(-1.,Y+1.45,0),col=IVORY,rough=.3,bev=.08,sub=0);p.box(9.42,.62,2.53,(-1.,Y+.56,0),col=GREEN,rough=.3,bev=.01,sub=0);p.box(9.43,.07,2.54,(-1.,Y+.92,0),col=GOLD,metal=.6,rough=.3,bev=0,sub=0);p.box(9.43,.03,2.54,(-1.,Y+1.02,0),col=GOLD,metal=.6,rough=.3,bev=0,sub=0);p.box(9.46,.10,2.56,(-1.,Y+2.76,0),col=CH,metal=.6,rough=.35,bev=.02,sub=0);p.box(9.2,.22,1.3,(-1.,Y-.02,0),col='#33383a',bev=0,sub=0)
    for i in range(13):
        for s in(-1,1):p.box(.03,1.6,.02,(-5.4+i*.73,Y+1.95,s*1.262),col='#e6dfcc',bev=0,sub=0)
    # the part that slides out, with a window into the gallery
    p.box(4.6,2.1,.62,(-.6,Y+1.35,1.52),col=IVORY,rough=.3,bev=.05,sub=0);p.box(4.62,.50,.64,(-.6,Y+.55,1.52),col=GREEN,rough=.3,bev=.01,sub=0);p.box(3.6,.85,.04,(-.6,Y+1.70,1.84),col='#1b3038',rough=.08,emit=.2,bev=0,sub=0)
    for i in range(6):
        for j in range(2):p.box(.50,.32,.02,(-2.1+i*.60,Y+1.52+j*.38,1.865),col=['#3f9a62','#2f8f62','#5aa9c9','#3f9a62','#c9a24e','#2f8f62'][(i+j*2)%6],emit=.55,bev=0,sub=0)
    for s in(-1,1):p.box(3.8,.06,.08,(-.6,Y+1.70+s*.46,1.85),col=WHITE,bev=0,sub=0)
    n=11
    for i in range(n):a=-2.9+4.6*i/n;b=-2.9+4.6*(i+1)/n;c=GREEN if i%2==0 else IVORY;p.sheet([(a,Y+2.15,3.5),(b,Y+2.15,3.5),(b,Y+2.55,1.8),(a,Y+2.55,1.8)],double=True,col=c,rough=.9)
    scallops(p,-2.9,1.7,3.5,Y+2.16,.42,.30);[p.rod((x,0,3.45),(x,Y+2.15,3.45),.03,seg=5,col=WHITE) for x in(-2.85,1.65)]
    door(p,-4.0,Y+.1,1.27,.85,2.0,0,GREEN,fan=False);[p.box(1.1,.10,.32,(-4.0,Y-.05-.22*i,1.5+.30*i),col='#8d9091',metal=.4,rough=.5,bev=0,sub=0) for i in range(4)];[p.rod((-4.0+s*.55,Y+.9,1.35),(-4.0+s*.55,.9,2.5),.02,seg=4,col=CH,metal=.7,rough=.3) for s in(-1,1)]
    shield(p,2.75,Y+1.85,1.28,1.0);shield(p,-1.,Y+1.85,-1.28,1.3,pi)
    p.box(2.0,.5,2.2,(4.9,Y+.0,0),col='#2b3032',bev=.02,sub=0);p.box(1.75,2.2,2.34,(5.05,Y+1.25,0),col=GREEN,rough=.28,bev=.20,sub=0);p.box(.62,.85,2.0,(5.66,Y+1.72,0),(0,0,-.12),col='#1f2f36',rough=.06,bev=.06,sub=0);p.box(.95,.72,2.37,(5.15,Y+1.72,0),col='#1f2f36',rough=.06,bev=.04,sub=0);p.box(1.5,.55,2.1,(4.75,Y+2.50,0),(0,0,.20),col=GREEN,rough=.28,bev=.14,sub=0);p.box(.06,.7,1.5,(5.95,Y+.72,0),col=CH,metal=.8,rough=.25,bev=.01,sub=0);p.box(.24,.30,2.3,(5.96,Y+.02,0),col=CH,metal=.8,rough=.25,bev=.04,sub=0);p.box(1.78,.07,2.36,(5.05,Y+.92,0),col=GOLD,metal=.6,rough=.3,bev=0,sub=0)
    for s in(-1,1):p.box(.05,.20,.36,(5.97,Y+.30,s*.82),col='#fff3cf',emit=.8,bev=0,sub=0);p.cyl(.07,.07,2.3,(3.95,Y+1.9,s*1.05),seg=8,col=CH,metal=.9,rough=.2);p.box(.06,.42,.20,(5.75,Y+1.75,s*1.33),col='#2b3032',bev=.02,sub=0)
    for x in(-4.9,-3.8,3.2,5.1):
        for s in(-1,1):p.cyl(.53,.53,.34,(x,.53,s*1.02),(pi/2,0,0),seg=18,col=RUB,rough=.9);p.cyl(.27,.27,.36,(x,.53,s*1.03),(pi/2,0,0),seg=12,col=CH,metal=.8,rough=.25);p.cyl(.09,.09,.40,(x,.53,s*1.03),(pi/2,0,0),seg=8,col='#8d9091',metal=.7,rough=.3)
    for i in range(3):p.box(1.25,.16,.95,(-4.5+i*1.9,Y+2.86,-.3),col='#d9dcd8',layer=METAL,bev=.03,sub=0);p.cyl(.30,.30,.05,(-4.5+i*1.9,Y+2.97,-.3),seg=12,col='#8d9091')
    p.cyl(.09,.14,.35,(1.9,Y+3.0,0),seg=10,col=CH,metal=.6,rough=.3);p.lathe([(.04,0),(.45,.08),(.85,.28),(1.05,.50),(1.07,.53),(1.0,.52),(.5,.16),(0,.07)],24,(1.9,Y+3.2,0),(.55,.4,0),col=WHITE,rough=.35);p.rod((1.9,Y+3.2,0),(2.15,Y+4.0,.55),.02,seg=4,col=IRON)
    for x,c in((-1.9,'#f3ead8'),(-.2,'#f3ead8')):table(p,x,2.75,.42,0,top=IVORY);chair(p,x-.6,2.8,1.4,0);chair(p,x+.6,2.8,-1.4,0)
@prop
def media(p): # the press house: brick and cream, tall windows, a veranda, a slate roof with a clock
    W=14.;D=7.;zc=-.8;zf=zc+D/2;zb=zc-D/2
    p.box(W+2.,.20+FD,D+4.6,(0,(.20-FD)/2,.5),col=STONE,layer=FLAG,bev=.02,sub=2.5)
    with at(p,0,.18,0,0):
        with at(p,0,0,0,pi):rear(p,W,-zf,3.15,5,(2,),win=(1.5,1.45),lit=.7)
        rear(p,W,zb,3.15,5,(1,3),win=(1.3,1.35))
        for s in(-1,1):
            with at(p,s*W/2,0,zc,s*pi/2):p.box(D,3.2,.14,(0,1.6,-.07),col=BRK2,layer=BRICK,bev=0,sub=1.6);[window(p,x,.78,.02,1.2,1.35,0,3,3,arch=True,lit=.6) for x in(-1.9,1.9)];entab(p,D+.3,0,.06,1,True,shift(ENT,3.15))
    t=3.95
    with at(p,0,0,zc,0):
        hip(p,W+.3,D+.3,t+.12,2.6,.40,GROOF);[dormer3(p,x,t+.50,2.5) for x in(-4.6,4.6)];[dormer3(p,x,t+.50,2.5,pi) for x in(-4.,4.)]
        p.extrude([(-2.1,0),(2.1,0),(0,1.5)],.3,(0,t+.05,D/2+.10),col=IVORY)
        for s in(-1,1):p.extrude([(s*2.4,-.02),(s*2.4,.18),(0,1.82),(0,1.58)][::s],.5,(0,t+.05,D/2+.14),col=LIME);p.sheet([(s*2.4,t+.23,D/2+.3),(s*2.4,t+.23,D/2-1.9),(0,t+1.87,D/2-3.4),(0,t+1.87,D/2+.3)][::s],double=True,col=GROOF,layer=ROOF)
        p.cyl(.52,.52,.10,(0,t+.62,D/2+.26),(pi/2,0,0),seg=22,col=GOLD,metal=.6,rough=.35);p.cyl(.45,.45,.12,(0,t+.62,D/2+.27),(pi/2,0,0),seg=22,col='#fbf7ea');p.rod((0,t+.62,D/2+.35),(0,t+.94,D/2+.35),.022,seg=4,col=IRON);p.rod((0,t+.62,D/2+.35),(.20,t+.70,D/2+.35),.022,seg=4,col=IRON)
        cupola(p,0,t+2.5,0,1.15,COP)
        for x in(-5.6,5.6):p.cyl(.05,.07,4.6,(x,t+2.6,-1.2),seg=6,col='#c9ccce',metal=.6,rough=.35);[p.rod((x-.6+j*.1,t+3.5+j*.34,-1.2),(x+.6-j*.1,t+3.5+j*.34,-1.2),.022,seg=4,col='#c9ccce',metal=.6,rough=.35) for j in range(4)]
        p.lathe([(.04,0),(.45,.08),(.85,.28),(1.05,.50),(1.07,.53),(1.0,.52),(.5,.16),(0,.07)],22,(3.4,t+2.15,-1.9),(-.5,.5,0),col=WHITE,rough=.35)
    awning(p,0,3.05,zf+.12,2.3,1.5,.5,GREEN,CREAM)
    for s in(-1,1):dine(p,s*3.2,zf+1.4,.2,.48,2+s,3);umbrella(p,s*3.2,zf+1.4,1.25,2.35,.2,GREEN,IVORY);hedge(p,4.6,.5,.45,s*4.9,.2,zf+2.45,seed=s+6);tubs(p,s*1.3,zf+2.4,.2);pennant(p,s*7.4,.2,zf+2.4,5.2,OX if s<0 else NAVY,1.5)
@prop
def comm(p): # the commentary box: white timber on a dressed foot, windows all round, a striped roof
    for x in(-1.9,1.9):
        for z in(-1.3,1.3):p.box(.18,3.3+FD*.5,.18,(x,(3.3-FD*.5)/2,z),col=WHITE,bev=0,sub=0)
    for a,w,d in((0,3.9,1.36),(pi,3.9,1.36),(pi/2,2.7,1.96),(-pi/2,2.7,1.96)):
        with at(p,0,0,0,a):
            p.box(w,1.9,.05,(0,1.5,d),col=GREEN,rough=.8,bev=0,sub=0);p.box(w,.08,.08,(0,2.42,d),col=GOLD,metal=.5,rough=.4,bev=0,sub=0);p.box(w,.10,.08,(0,.58,d),col=IVORY,bev=0,sub=0);shield(p,0,1.5,d+.05,.72)
            p.box(w+.5,.85,.08,(0,3.72,d+.18),col=CREAM,layer=SIDING,bev=0,sub=0);p.box(w+.6,.08,.16,(0,4.16,d+.18),col=WHITE,bev=0,sub=0)
            n=4 if w>3 else 3
            for i in range(n+1):p.box(.09,1.3,.09,(-w/2-.1+(w+.2)*i/n,4.8,d+.18),col=WHITE,bev=0,sub=0)
            p.box(w+.5,.20,.14,(0,5.5,d+.20),col=WHITE,bev=0,sub=0);scallops(p,-w/2-.55,w/2+.55,d+.55,5.62,.42,.34)
            flowers(p,w*.8,.28,0,3.86,d+.38,['#f3ead8','#d6637b','#f2c23a'],9,int(w*3+a),.26,s=.09)
    p.box(4.5,.16,3.3,(0,3.28,0),col=WOOD,layer=DECK,bev=0);p.box(3.6,.10,.7,(0,4.05,.85),col='#7a5338',bev=0,sub=0);[p.box(.6,.36,.04,(x,4.3,1.15),(-.2,0,0),col='#2f8f62',emit=.6,bev=0,sub=0) for x in(-1.1,0,1.1)]
    for x in(-.8,.8):p.box(.44,.06,.42,(x,3.80,.1),col=OX,bev=0,sub=0);p.box(.44,.5,.05,(x,4.08,-.1),col=OX,bev=0,sub=0)
    swoop(p,0,0,5.5,4.4,5.60,1.7,(GREEN,IVORY),5,pw=1.5,flag=NAVY)
    for i in range(10):p.box(1.0,.07,.32,(-2.95,.25+i*.33,2.0-i*.30),col='#c9ccce',metal=.3,rough=.5,bev=0,sub=0)
    for s in(-1,1):p.rod((-2.95+s*.5,1.1,2.1),(-2.95+s*.5,4.2,-.9),.028,seg=5,col=WHITE);p.rod((-2.95+s*.5,.1,2.1),(-2.95+s*.5,3.3,-.9),.035,seg=5,col=WHITE)
@prop
def commglass(p):
    for a,w,d in((0,3.9,1.36),(pi,3.9,1.36),(pi/2,2.7,1.96),(-pi/2,2.7,1.96)):
        c,s=math.cos(a),math.sin(a);f=lambda x,y,z:(c*x+s*z,y,-s*x+c*z);p.sheet([f(-w/2-.1,4.2,d+.17),f(w/2+.1,4.2,d+.17),f(w/2+.1,5.42,d+.17),f(-w/2-.1,5.42,d+.17)],double=True,col='#e9f2ea',rough=.08)
@prop
def compound(p): # what lies around the trucks: a generator, flight cases, cable ramps, a low fence with planting
    for i,(x,z,w) in enumerate(((0,0,1.3),(1.5,.2,1.0),(.3,1.0,.9))):p.box(w,.75,.75,(x,.42,z),(0,.15*i,0),col='#2b3032',rough=.5,bev=.03,sub=0);p.box(w+.02,.05,.77,(x,.42,z),(0,.15*i,0),col='#c9ccce',metal=.7,rough=.3,bev=0,sub=0)
    p.box(2.3,1.3,1.1,(-2.8,.75,.2),col=GREEN,rough=.4,bev=.05,sub=0);p.box(2.1,.5,1.14,(-2.8,.85,.2),col='#22332c',layer=METAL,bev=0,sub=0);p.cyl(.07,.07,.5,(-3.5,1.6,0),seg=7,col='#8d9091')
@prop
def dish(p): # uplink dish on a trailer
    p.box(2.4,.3,1.7,(0,.55,0),col='#c9ccce',metal=.4,rough=.5,bev=.03,sub=0);[p.cyl(.32,.32,.2,(0,.34,s*.9),(pi/2,0,0),seg=12,col=RUB) for s in(-1,1)];p.cyl(.18,.26,1.1,(0,1.2,0),seg=10,col=WHITE);V=(.55,0,0)
    p.lathe([(.06,0),(.8,.16),(1.45,.52),(1.85,.92),(1.9,.96),(1.82,.98),(1.4,.60),(.7,.24),(0,.12)],26,(0,1.9,.1),V,col='#f4f3ee',rough=.4);p.rod((0,1.9,.1),(0,3.35,1.0),.035,seg=5,col=WHITE);p.cyl(.12,.08,.25,(0,3.4,1.03),V,seg=8,col='#8d9091')
@prop
def led(p): # the big scoreboard: its face is drawn live
    for x in(-2.9,2.9):p.box(.28,6.4,.28,(x,3.2,-.1),col=WHITE,bev=.02,sub=0);p.rod((x,.2,-1.9),(x,4.6,-.2),.07,seg=6,col=WHITE);p.box(.5,.2,2.2,(x,.1,-1.),col='#8f866f',bev=0,sub=0)
    p.box(6.9,4.3,.24,(0,4.3,.05),col=GREEN,rough=.5,bev=.03,sub=0);p.box(6.6,4.0,.06,(0,4.3,.16),col='#0f2a20',rough=.5,bev=0,sub=0);p.box(7.1,.12,.34,(0,6.5,.05),col=GOLD,metal=.5,rough=.4,bev=0,sub=0);p.box(7.1,.12,.34,(0,2.1,.05),col=GOLD,metal=.5,rough=.4,bev=0,sub=0)
    hip(p,7.0,.7,6.55,.55,.2,GREEN,rough=.5);shield(p,0,7.1,.45,.62);hedge(p,5.2,.5,.5,0,0,.6,seed=3)
@prop
def rope(p): # four metres of gallery rope
    for x in(0.,):p.rod((x,0,0),(x,1.0,0),.035,seg=5,col=GREEN);p.sph(.06,(x,1.02,0),seg=6,ring=4,col=GOLD,metal=.8,rough=.3)
    p.tube([(t*4.,.92-.30*4*t*(1-t),0) for t in np.linspace(0,1,6)],.022,3,col='#f4ecd6',rough=.8)
@prop
def tuft(p): # fescue, gone gold
    r=np.random.default_rng(5)
    for i in range(13):
        a=r.uniform(0,6.28);q=r.uniform(.05,.75);h=r.uniform(.45,.85);x,z=math.cos(a)*q,math.sin(a)*q*.8;l=r.uniform(.10,.30);c=['#c9a75a','#b8944a','#d8bb74','#8f8a44','#a7924c'][int(r.integers(5))];p.tube([(x,0,z),(x+math.cos(a)*l*.4,h*.6,z+math.sin(a)*l*.4),(x+math.cos(a)*l,h,z+math.sin(a)*l)],[.055,.040,.010],3,col=c,rough=.9)
@prop
def teehedge(p): # behind a hedged tee: clipped hedge on three sides, stone steps, two urns. Play goes to +z
    hedge(p,6.4,.85,.7,0,0,-4.4,seed=1);[hedge(p,.7,.85,4.6,s*3.6,0,-2.2,seed=2+s) for s in(-1,1)]
    for i in range(3):p.box(1.5,.14,.42,(3.6,.05+i*.12,1.25-i*.36),col=STONE,layer=FLAG,bev=.01,sub=0)
    for s in(-1,1):p.box(.5,.16,.5,(s*3.6,.08,.55),col=STONE,bev=.02,sub=0);p.lathe([(.12,0),(.16,.1),(.28,.36),(.32,.42),(.26,.42)],12,(s*3.6,.16,.55),col=STONE);ball(p,.3,s*3.6,.78,.55,LEAF,10)
@prop
def teeback(p): # the championship tee: stone edge, plaque
    for z in(-2.75,2.75):p.box(7.2,.26,.22,(0,.05,z),col=STONE,layer=FLAG,bev=.02,sub=2.)
    for x in(-3.6,3.6):p.box(.22,.26,5.3,(x,.05,0),col=STONE,layer=FLAG,bev=.02,sub=2.)
    p.box(.9,.7,.34,(2.9,.35,-3.3),(-.12,0,0),col='#8f8a7f',layer=CONC,bev=.05,sub=0);p.box(.66,.44,.03,(2.9,.40,-3.11),(-.12,0,0),col=GOLD,metal=.7,rough=.35,bev=0,sub=0)
@prop
def teeset(p): # tournament tee: clock, bench, cooler in the club's colours
    p.cyl(.06,.10,2.6,(0,1.3,0),seg=10,col=GREEN,rough=.4);p.cyl(.34,.34,.16,(0,2.85,0),(pi/2,0,0),seg=20,col=GREEN,rough=.4);p.cyl(.29,.29,.18,(0,2.85,0),(pi/2,0,0),seg=20,col='#fbf7ea');[p.rod((0,2.85,s*.10),(0,3.04,s*.10),.014,seg=4,col=IRON) for s in(-1,1)];[p.rod((0,2.85,s*.10),(.13,2.85,s*.10),.014,seg=4,col=IRON) for s in(-1,1)];p.sph(.07,(0,3.24,0),seg=8,ring=5,col=GOLD,metal=.8,rough=.3)
    for i in range(4):p.box(1.9,.05,.12,(1.9,.48,-.2+i*.14),col=WOOD,layer=TIMBER,turn=True,bev=.01,sub=0);p.box(1.9,.12,.05,(1.9,.62+i*.15,-.3),col=WOOD,layer=TIMBER,turn=True,bev=.01,sub=0) if i<3 else 0
    for x in(1.05,2.75):p.box(.07,1.0,.07,(x,.5,-.3),col=GREEN,bev=0,sub=0);p.box(.07,.48,.07,(x,.24,.2),col=GREEN,bev=0,sub=0)
    p.box(.7,.5,.5,(3.6,.3,0),col=CREAM,rough=.5,bev=.05,sub=0);p.box(.74,.1,.54,(3.6,.58,0),col=GREEN,rough=.5,bev=.03,sub=0)
@prop
def sboard(p): # sponsor board, three metres, face drawn in the game
    p.box(3.1,.86,.10,(0,.55,0),col=CREAM,rough=.6,bev=.02,sub=0);[p.box(.08,.7,.3,(x,.3,-.1),col=GREEN,bev=0,sub=0) for x in(-1.3,1.3)];p.box(3.14,.07,.13,(0,1.0,0),col=GREEN,bev=0,sub=0)
@prop
def hoard(p): # sponsor board on posts, for the range
    [p.box(.16,3.6,.16,(x,1.8,-.06),col=WHITE,bev=.01,sub=0) for x in(-2.7,2.7)];p.box(6.,2.1,.12,(0,2.7,0),col=CREAM,rough=.6,bev=.02,sub=0);p.box(6.2,.12,.18,(0,3.8,0),col=GREEN,bev=0,sub=0);p.box(6.2,.12,.18,(0,1.62,0),col=GREEN,bev=0,sub=0)
@prop
def eventpole(p): # flagpole for the event; tinted per copy
    p.cyl(.05,.08,7.5,(0,3.75,0),seg=8,col='#ffffff',rough=.5);p.box(.95,3.0,.02,(.55,5.7,0),col='#ffffff',rough=.8,bev=0,sub=.8)
@prop
def podium(p): # prize-giving: carpet, table, a proper cup
    p.box(6.,.35,3.,(0,.17,0),col=GREEN,rough=.6,bev=.02,sub=0);p.box(5.9,.02,2.9,(0,.355,0),col='#7a2b26',bev=0,sub=0);p.box(1.3,.9,.7,(0,.8,-.3),col=CREAM,rough=.7,bev=.03,sub=0);p.box(1.36,.06,.76,(0,1.27,-.3),col=GREEN,bev=.01,sub=0);p.lathe([(.26,0),(.26,.10),(.10,.16),(.08,.42),(.18,.52),(.34,.78),(.37,1.06),(.33,1.08),(.0,1.02)],22,(0,1.3,-.3),col=GOLD,metal=.95,rough=.18)
    for s in(-1,1):p.tube([(s*.34,2.25,-.3),(s*.56,2.28,-.3),(s*.56,2.0,-.3),(s*.28,1.86,-.3)],.03,6,col=GOLD,metal=.95,rough=.18)
    p.box(6.4,2.8,.10,(0,1.75,-1.6),col=DEEP,rough=.7,bev=.02,sub=0);p.box(6.44,.08,.14,(0,3.18,-1.6),col=GOLD,metal=.5,rough=.4,bev=0,sub=0);shield(p,0,2.5,-1.5,.95)
    for x in(-2.5,2.5):p.cyl(.28,.22,.5,(x,.6,1.0),seg=12,col=STONE);flowers(p,.5,.5,x,.85,1.0,['#f3ead8','#d6637b','#f2c23a'],14,3,.14)
@prop
def airship(p): # it turns up for the majors
    p.sph(3.2,(0,0,0),seg=28,ring=18,sc=(3.1,1.,1.),col='#f7f3e6',rough=.45);
    for a in range(4):
        with at(p,-8.6,0,0):p.box(2.8,2.6 if a%2==0 else .14,.14 if a%2==0 else 2.6,(0,(1.9 if a==0 else -1.9) if a%2==0 else 0,(1.9 if a==1 else -1.9) if a%2 else 0),col=GREEN,rough=.5,bev=.04,sub=0)
    for s in(-1,1):p.box(9.,1.5,.05,(.6,.1,s*3.17),col=GREEN,rough=.5,bev=0,sub=1.5)
    p.box(3.4,1.0,1.3,(.6,-3.5,0),col=GREEN,rough=.4,bev=.18,sub=0);p.box(3.0,.4,1.34,(.7,-3.35,0),col=GLASS,rough=.1,bev=.05,sub=0);p.tube([(-9.6+i*.0,math.cos(t)*.0,0) for i,t in((0,0),(1,1))] if False else [(9.9,-.05,0),(9.95,0,0)],.3,8,col=GOLD)
