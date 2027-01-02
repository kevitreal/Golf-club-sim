# The range building: brick arcade, white orders above it, slate roof, and the pavilions in the middle and at the ends.
# One bay is 3 m wide with the tee edge at z=0; a storey is 3.93 m. What sits on a storey's walls starts from that storey's floor.
from arch import *
ALL={}
def prop(f):p=Prop(f.__name__);f(p);ALL[f.__name__]=p;return f
FACE=.18;BACK=-8.58;MID=-4.2;EAVE=4.06;RISE=2.75;HALF=4.72;ROOFC='#56625f';COP='#6f9c8a'
SL=math.atan2(RISE,HALF);LS=math.hypot(RISE,HALF)
SIDES=((FACE,1),(BACK,-1))
def archpts(a=1.24,y=2.46,r=.72,n=10):return [(-a*math.cos(t),y+r*math.sin(t)) for t in np.linspace(0,pi,n+1)]
@prop
def brickpier(p): # brick pier of the ground floor, stone base and impost, a lantern on the front
    for z,o in SIDES:
        c=z-o*.06
        p.box(.52,2.5,.42,(0,1.25,c),col=BRK2,layer=BRICK,bev=0,sub=1.3);p.box(.64,.44,.52,(0,.22,c),col=STONE,layer=CONC,bev=.02,sub=0);p.box(.60,.07,.48,(0,.475,c),col=LIME,bev=.015,sub=0)
        p.box(.62,.09,.50,(0,2.38,c),col=LIME,bev=.012,sub=0);p.box(.68,.07,.56,(0,2.455,c),col=LIME,bev=.012,sub=0);p.box(.50,.86,.34,(0,2.90,c),col=BRK2,layer=BRICK,bev=0,sub=0)
    p.rod((0,2.12,.15),(0,2.12,.36),.016,seg=4,col=IRON);p.rod((0,1.9,.16),(0,2.12,.34),.012,seg=4,col=IRON);lantern(p,0,1.90,.37,.17)
@prop
def arcade(p): # the arch between two of them
    P=archpts()
    for z,o in SIDES:
        y1=3.32;V=[];U=[];F=[]
        for x,y in P:V+=[(x,y,z),(x,y1,z)];U+=[(x/1.2,y/1.2),(x/1.2,y1/1.2)]
        for i in range(len(P)-1):q=2*i;F+=[(q,q+2,q+3),(q,q+3,q+1)]
        p.push(V,np.tile((0,0,o),(len(V),1)),U,F,BRK2,BRICK,1.,0,0,(0,0,0),(0,0,0))
        W=[(x,y,z-o*.30) for x,y in P];p.push([v for (x,y),w in zip(P,W) for v in((x,y1,z-o*.30),w)],np.tile((0,0,-o),(2*len(P),1)),[u for x,y in P for u in((x/1.2,y1/1.2),(x/1.2,y/1.2))],F,CREAM,PAINT,1.,0,0,(0,0,0),(0,0,0))
        # the stone ring, proud of the brick, and its soffit
        R=archpts(1.24,2.46,.72);S=archpts(1.24+.17,2.46,.72+.15);V=[];N=[];U=[];F=[];zf=z+o*.05
        for (x,y),(X,Y) in zip(R,S):V+=[(x,y,zf),(X,Y,zf)];N+=[(0,0,o)]*2;U+=[(x,y),(X,Y)]
        for i in range(len(R)-1):q=2*i;F+=[(q,q+2,q+3),(q,q+3,q+1)]
        b=len(V)
        for (x,y) in R:n=np.array((-x/1.24**2,-(y-2.46)/.72**2));n/=np.linalg.norm(n);V+=[(x,y,zf),(x,y,z-o*.30)];N+=[(*n,0)]*2;U+=[(x,y),(x,y+.3)]
        for i in range(len(R)-1):q=b+2*i;F+=[(q,q+2,q+3),(q,q+3,q+1)]
        p.push(V,N,np.array(U),F,LIME,CONC,.8,0,0,(0,0,0),(0,0,0))
        p.extrude([(-.10,3.08),(.10,3.08),(.15,3.42),(-.15,3.42)],.16,(0,0,z+o*.02),col=LIME,layer=CONC)
@prop
def order(p): # a pier of the upper floors: brick behind, and in front a pedestal and a white half column
    for z,o in SIDES:
        c=z-o*.13;p.box(.40,3.34,.34,(0,1.67,c),col=BRK2,layer=BRICK,bev=0,sub=1.7)
        p.box(.44,.86,.20,(0,.50,z+o*.01),col=WHITE,bev=.012,sub=0);p.box(.50,.07,.26,(0,.955,z+o*.01),col=WHITE,bev=.012,sub=0);p.box(.50,.10,.26,(0,.11,z+o*.01),col=WHITE,bev=.012,sub=0)
        with at(p,0,0,z,0 if o>0 else pi):
            p.lathe([(.165,.99),(.165,1.04),(.135,1.09),(.14,1.6),(.118,2.98),(.14,3.0),(.14,3.04)],8,(0,0,0),(0,-pi/2,0),col=WHITE,arc=pi,rough=.7)
            p.box(.36,.07,.24,(0,3.26,.05),col=WHITE,bev=.01,sub=0);p.box(.28,.16,.17,(0,3.14,.05),col=WHITE,bev=0,sub=0);[p.cyl(.065,.065,.20,(s*.14,3.15,.06),(pi/2,0,0),seg=8,col=WHITE) for s in(-1,1)]
        for s in(-1,1):p.extrude([(0,0),(0,-.52),(.06,-.48),(.14,-.30),(.30,-.10),(.44,-.04),(.44,0)][::-1] if s>0 else [(0,0),(0,-.52),(-.06,-.48),(-.14,-.30),(-.30,-.10),(-.44,-.04),(-.44,0)],.08,(s*.20,3.31,z-o*.10),col=WHITE)
@prop
def endwall(p): # one storey of the wall that closes the end of the row, at x=0 facing +x: brick, two tall arched windows, stone courses
    p.box(.30,3.34,8.5,(.0,1.67,MID),col=BRK2,layer=BRICK,bev=0,sub=1.5);p.box(.40,.42,8.66,(.0,.21,MID),col=STONE,layer=CONC,bev=.02,sub=2.)
    for z in(-2.2,-6.3):window(p,.15,.95,z,1.35,1.55,pi/2,cols=3,rows=3,arch=True,lit=.6);p.box(.10,.16,.24,(.17,3.02,z),col=LIME,layer=CONC,bev=0,sub=0)
    for z,s in((FACE+.05,1),(BACK-.05,-1),(MID+.25,1),(MID-.25,-1)):p.box(.44,3.34,.34,(.0,1.67,z-s*.17),col=BRK2,layer=BRICK,bev=0,sub=1.7);p.box(.50,.10,.40,(.0,3.25,z-s*.17),col=LIME,bev=.01,sub=0)
    with at(p,.12,0,MID,pi/2):entab(p,9.02,0,.10,1,True)
@prop
def roofu(p): # slate, one 3 m unit: cornice, gutter, both slopes, a roof light, and the boarded ceiling with its lamps
    for z,o in SIDES:entab(p,3.,0,z,o,o>0)
    for o in(1,-1):
        z0=MID+o*HALF;a=[(-1.5,EAVE,z0),(1.5,EAVE,z0),(1.5,EAVE+RISE,MID),(-1.5,EAVE+RISE,MID)];a=a if o>0 else [a[1],a[0],a[3],a[2]]
        slab(p,a,.10,ROOFC)if 0 else None
        P=np.array(a);n=np.cross(P[1]-P[0],P[2]-P[0]);n/=np.linalg.norm(n);V=[];U=[];F=[];nu,nv=2,3
        for j in range(nv+1):
            for i in range(nu+1):q=P[0]+(P[1]-P[0])*i/nu+(P[3]-P[0])*j/nv;V.append(q);U.append((i*3./nu/1.8,LS*j/nv/1.8))
        for j in range(nv):
            for i in range(nu):k=j*(nu+1)+i;F+=[(k,k+1,k+nu+2),(k,k+nu+2,k+nu+1)]
        p.push(V,np.tile(n,(len(V),1)),U,F,ROOFC,ROOF,1.,0,0,(0,0,0),(0,0,0))
        mould(p,[(-.06,EAVE-.03),(.06,EAVE-.03),(.10,EAVE+.03),(.10,EAVE+.08),(.02,EAVE+.08),(-.03,EAVE+.03)],3.,0,z0,o,col=GREEN,rough=.45,metal=.35)
    p.box(3.,.12,.30,(0,EAVE+RISE+.02,MID),col=GREEN,rough=.45,metal=.35,bev=.02,sub=1.5);p.cyl(.05,.05,3.,(0,EAVE+RISE+.11,MID),(0,0,pi/2),seg=6,col=GREEN,rough=.45,metal=.35,cap=False)
    with at(p,0,EAVE+RISE*.40,MID+HALF*.60):
        c,s=math.cos(SL),math.sin(SL)
        p.box(.92,.14,1.02,(0,.05,0),(SL,0,0),col=IRON,rough=.5,bev=.02,sub=0);p.box(.76,.02,.86,(0,.05+.075*c,.075*s),(SL,0,0),col=GLASS,rough=.08,emit=.9,bev=0,sub=0);p.box(.035,.03,.86,(0,.05+.08*c,.08*s),(SL,0,0),col=IRON,bev=0,sub=0)
    p.box(3.,.06,8.5,(0,3.66,MID),col='#e9dfc6',layer=TIMBER,turn=True,bev=0,sub=1.5)
    for z in(-1.7,-5.1,-7.2):p.cyl(.15,.17,.04,(0,3.61,z),seg=10,col=BRASS,metal=.7,rough=.35);p.cyl(.11,.11,.02,(0,3.585,z),seg=8,col=WARM,emit=1.)
@prop
def roofc(p): # the same length as a winter garden: painted ribs over the suites. Its panes are roofglass
    for z,o in SIDES:entab(p,3.,0,z,o,o>0)
    y=EAVE
    for o in(1,-1):
        zc=MID+o*HALF/2
        for x in(-1.5,-.75,0,.75,1.5):w=.10 if abs(x)==1.5 else .055;p.box(w,.13 if abs(x)==1.5 else .09,LS,(x,y+RISE/2+.02,zc),(o*SL,0,0),col=WHITE,bev=0,sub=0,rough=.55)
        for t in(.03,.35,.67):p.box(3.,.07,.07,(0,y+RISE*t+.03,MID+o*HALF*(1-t)),(o*SL,0,0),col=WHITE,bev=0,sub=1.5,rough=.55)
        mould(p,[(-.06,y-.03),(.06,y-.03),(.10,y+.03),(.10,y+.08),(.02,y+.08),(-.03,y+.03)],3.,0,MID+o*HALF,o,col=GREEN,rough=.45,metal=.35)
    p.box(3.,.16,.24,(0,y+RISE+.03,MID),col=GREEN,bev=.03,rough=.45,metal=.35,sub=1.5)
    for x in(-1.5,0):p.lathe([(.05,0),(.08,.04),(.03,.10),(.05,.22),(0,.42)],6,(x,y+RISE+.10,MID),col=GREEN,rough=.45,metal=.35)
    p.box(.14,.20,8.5,(-1.5,3.62,MID),col=WHITE,bev=0,sub=1.7)
@prop
def roofglass(p): # the panes of the roof above
    for o in(1,-1):
        z=MID+o*HALF;P=[(-1.5,EAVE+.05,z),(1.5,EAVE+.05,z),(1.5,EAVE+RISE+.05,MID),(-1.5,EAVE+RISE+.05,MID)];p.sheet(P if o>0 else [P[1],P[0],P[3],P[2]],col='#dcece6',rough=.1)
@prop
def roofend(p): # the gable at the end of a roof, at x=0 facing +x: a brick parapet with stone coping and a round window
    T=EAVE+RISE+.42;B=5.02
    with at(p,.0,0,MID,pi/2):
        p.extrude([(-B,3.30),(B,3.30),(B,EAVE+.30),(0,T),(-B,EAVE+.30)],.34,(0,0,0),col=BRK2,layer=BRICK);entab(p,2*B,0,.14,1,True)
        L=math.hypot(B+.1,T-EAVE-.30);a=math.atan2(T-EAVE-.30,B)
        for s in(-1,1):p.box(L+.1,.14,.52,(s*(B/2+.02),(EAVE+.30+T)/2+.07,0),(0,0,-s*a),col=LIME,layer=CONC,bev=.02,sub=1.6);p.box(.62,.34,.58,(s*(B-.18),EAVE+.22,0),col=LIME,layer=CONC,bev=.03,sub=0);p.sph(.20,(s*(B-.18),EAVE+.62,0),seg=10,ring=7,col=LIME,layer=CONC)
        p.box(.46,.34,.56,(0,T+.10,0),col=LIME,layer=CONC,bev=.02,sub=0);p.lathe([(.10,0),(.17,.08),(.07,.20),(.16,.36),(.13,.52),(.03,.66),(0,.70)],10,(0,T+.26,0),col=LIME,layer=CONC)
        y=EAVE+.92;p.cyl(.52,.52,.06,(0,y,.18),(pi/2,0,0),seg=20,col=GLASS,rough=.12,emit=.6);p.tube([(math.cos(t)*.58,y+math.sin(t)*.58,.20) for t in np.linspace(0,2*pi,21)[:-1]],.08,6,closed=True,col=LIME)
        for t in(0,pi/2):p.box(1.04,.04,.03,(0,y,.22),(0,0,t),col=WHITE,bev=0,sub=0)
@prop
def dormer(p): # on the front slope of the roof, at x=0
    f=-.28;y=EAVE+.42
    p.box(1.36,1.36,2.2,(0,y+.68,f-1.1),col=WHITE,bev=0,sub=0);window(p,0,y+.30,f,.84,.86,0,2,2,arch=True,lit=.8)
    for s in(-1,1):p.box(.14,1.36,.10,(s*.61,y+.68,f+.03),col=WHITE,bev=.01,sub=0);p.box(.20,.12,.16,(s*.61,y+1.36,f+.03),col=WHITE,bev=.01,sub=0)
    with at(p,0,0,f-1.0,pi/2):gable(p,2.3,1.5,y+1.42,.62,.16,ROOFC,vent=False,th=.10,endcol=WHITE,endlayer=PAINT,ridge=GREEN)
@prop
def stack(p): # a pair of chimneys on the ridge
    chimney(p,0,EAVE+RISE-.9,MID-1.1,2.75,1.35,.85,BRK2)
@prop
def turret(p): # the top of an end pavilion, x 0 to 4: brick, stone corners, arched lights on three sides and a steep slate roof
    y0=EAVE-.02;h=2.7;x0,x1,z0,z1=-.20,4.20,-4.45,.28;cx,cz=2.,(z0+z1)/2;w,d=x1-x0,z1-z0
    p.box(w,h,d,(cx,y0+h/2,cz),col=BRK2,layer=BRICK,bev=0,sub=1.5);p.box(w+.14,.22,d+.14,(cx,y0+.11,cz),col=LIME,layer=CONC,bev=.02,sub=2.)
    for sx,X in((1,x1),(-1,x0)):
        for sz,Z in((1,z1),(-1,z0)):quoins(p,X+sx*.03,Z+sz*.03,y0+.22,y0+h,.52,.52,.35,sx,sz)
    for i in range(4):
        with at(p,cx,0,cz,i*pi/2):
            D=(d if i%2==0 else w)/2;W=w if i%2==0 else d
            for x in(-1.,0,1.):window(p,x,y0+.66,D+.005,.66,1.15,0,2,3,arch=True,lit=.85)
            mould(p,[(a,b-3.30+y0+h-.02) for a,b in ENT],W+.66,0,D-.0,1,sub=3.)
            for k in range(int(W/.25)):p.box(.13,.085,.10,(-W/2+(k+.5)*W/int(W/.25),y0+h+.48,D+.13),col=WHITE,bev=0,sub=0)
            p.sph(.0001,(0,y0,0),seg=3,ring=2) if 0 else None
    t=y0+h+.74;R=w/2+.40;Q=d/2+.40
    p.box(2*R-.1,.10,2*Q-.1,(cx,t-.03,cz),col=WHITE,bev=0,sub=0)
    V=lambda k,y:[(cx-k*R,y,cz+k*Q),(cx+k*R,y,cz+k*Q),(cx+k*R,y,cz-k*Q),(cx-k*R,y,cz-k*Q)]
    L=[(1.,t),(.80,t+.42),(.62,t+1.05),(.16,t+3.0)]
    for (k0,a),(k1,b) in zip(L[:-1],L[1:]):
        A,B=V(k0,a),V(k1,b)
        for i in range(4):j=(i+1)%4;p.sheet([A[i],A[j],B[j],B[i]],col=ROOFC,layer=ROOF)
    for i in range(4):p.tube([V(k,y+.03)[i] for k,y in L],.06,5,col=GREEN,rough=.45,metal=.35)
    p.box(.95,.16,.95,(cx,t+3.05,cz),col=GREEN,rough=.45,metal=.35,bev=.02,sub=0);p.lathe([(.30,0),(.34,.10),(.10,.30),(.16,.50),(.05,.72),(.03,1.5),(0,1.55)],8,(cx,t+3.1,cz),col=BRASS,metal=.85,rough=.32)
W2=6.38;PZ=1.02;PR=3.05
@prop
def pediment(p): # the gable over the middle four bays, front and back, x -6 to 6, with the cross roof behind it
    E=[(-.9,3.30),(.05,3.30),(.05,3.42),(.09,3.42),(.09,3.52),(.03,3.56),(.03,4.10),(.10,4.14),(.10,4.24),(.30,4.28),(.30,4.38),(.40,4.46),(.40,4.53),(-.9,4.54)]
    for z,o in((PZ-.12,1),(-8.40-PZ+.12,-1)):
        mould(p,E,2*W2,0,z,o)
        n=48
        for i in range(n):p.box(.15,.10,.13,(-W2+(i+.5)*2*W2/n,4.19,z+o*.16),col=WHITE,bev=0,sub=0)
        for s in(-1,1): # the returns at the sides
            with at(p,s*W2,0,z-o*.6,s*pi/2):mould(p,[(a,b) for a,b in E[1:-1]],1.9,0,0,1,sub=3.)
        y0=4.54;T=y0+PR
        m=12;V=[];U=[];F=[]
        for i in range(m+1):x=-W2+2*W2*i/m;V+=[(x,y0,z+o*.03),(x,y0+(PR-.10)*(1-abs(x)/W2),z+o*.03)];U+=[(x/1.2,y0/1.2),(x/1.2,V[-1][1]/1.2)]
        for i in range(m):q=2*i;F+=[(q,q+2,q+3),(q,q+3,q+1)]
        p.push(V,np.tile((0,0,o),(len(V),1)),U,F,LIME,PAINT,.8,0,0,(0,0,0),(0,0,0))
        L=math.hypot(W2+.42,PR*(W2+.42)/W2);a=math.atan2(PR,W2)
        for s in(-1,1): # the sloping cornice, in lengths so that it can follow a curve
            for k in range(4):
                t=(k+.5)/4;x=s*(W2+.42)*(1-t);y=y0+PR*(1-abs(x)/W2)
                p.box(L/4+.03,.16,.62,(x,y+.16,z+o*.20),(0,0,-s*a),col=LIME,bev=0,sub=0);p.box(L/4+.02,.10,.46,(x,y+.03,z+o*.14),(0,0,-s*a),col=WHITE,bev=0,sub=0)
                for j in range(4):t=(k+(j+.5)/4)/4;X=s*(W2+.1)*(1-t);p.box(.15,.09,.13,(X,y0+PR*(1-abs(X)/W2)-.07,z+o*.10),(0,0,-s*a),col=WHITE,bev=0,sub=0)
        yc=y0+PR*.40;p.cyl(.98,.98,.12,(0,yc,z+o*.06),(pi/2,0,0),seg=32,col=GREEN,rough=.45);p.tube([(math.cos(t)*1.02,yc+math.sin(t)*1.02,z+o*.14) for t in np.linspace(0,2*pi,33)[:-1]],.075,6,closed=True,col=BRASS,metal=.8,rough=.32)
        for s in(-1,1): # laurel sprays beside the crest
            P=[(s*(1.22+.30*i),yc-.66+.05*i+.008*i*i,z+o*.08) for i in range(7)];p.tube(P,.035,5,col=BRASS,metal=.7,rough=.4)
            for i in range(1,7):
                for q in(-1,1):p.sph(.10,(P[i][0]-s*.05,P[i][1]+q*.11,P[i][2]),seg=6,ring=4,sc=(1.5,.7,.5),col=BRASS,metal=.7,rough=.4)
    y0=4.54;X=W2+.44;e=PR*.44/W2;zf,zb=PZ+.38,-8.40-PZ-.38;nz=6
    for s in(-1,1):
        P=[(s*X,y0-e+.20,zf),(s*X,y0-e+.20,zb),(0,y0+PR+.20,zb),(0,y0+PR+.20,zf)];P=P if s>0 else [P[1],P[0],P[3],P[2]];slab(p,P,.12,ROOFC)
    p.box(.28,.12,zf-zb-.5,(0,y0+PR+.24,(zf+zb)/2),col=GREEN,rough=.45,metal=.35,bev=.02,sub=2.)
    for z in(zf-.25,zb+.25):p.lathe([(.16,0),(.24,.06),(.24,.14),(.10,.24),(.24,.50),(.20,.74),(.05,.95),(0,1.0)],10,(0,y0+PR+.26,z),col=LIME,layer=CONC)
    p.box(12.3,.08,1.4,(0,3.33,.35),col='#e9dfc6',layer=TIMBER,bev=0,sub=1.5)
    for x in(-4.5,-1.5,1.5,4.5):p.cyl(.16,.16,.03,(x,3.28,.45),seg=10,col=WARM,emit=1.)
@prop
def gbase(p): # a tall column of the middle pavilion in three parts: base, shaft (one metre, stretched) and capital
    p.box(.98,.34,.98,(0,.17,0),col=STONE,layer=CONC,bev=.02,sub=0);p.box(.86,.10,.86,(0,.39,0),col=LIME,layer=CONC,bev=.015,sub=0);p.lathe([(.42,.44),(.44,.50),(.42,.57),(.35,.60),(.35,.64),(.39,.68),(.37,.74),(.315,.78),(.305,.84)],18,col=WHITE,rough=.7)
@prop
def gped(p): # a storey of brick under one of them
    p.box(.94,3.66,.94,(0,1.83,0),col=BRK2,layer=BRICK,bev=0,sub=1.9);p.box(1.06,.40,1.06,(0,.20,0),col=STONE,layer=CONC,bev=.02,sub=0);p.box(1.04,.10,1.04,(0,3.36,0),col=LIME,layer=CONC,bev=.015,sub=0);p.box(1.14,.27,1.14,(0,3.80,0),col=LIME,layer=CONC,bev=.03,sub=0)
@prop
def gshaft(p):
    n=40;V=[];N=[];U=[];F=[]
    for j in range(2):
        for i in range(n+1):a=2*pi*i/n;r=.305-(.028 if i%2 else 0);V.append((r*math.sin(a),j,r*math.cos(a)));N.append((math.sin(a),0,math.cos(a)));U.append((a*.3,j))
    for i in range(n):F+=[(i,i+1,n+1+i+1),(i,n+1+i+1,n+1+i)]
    p.push(V,N,U,F,WHITE,PAINT,.7,0,0,(0,0,0),(0,0,0))
@prop
def gcap(p): # hangs down from y=0
    p.lathe([(.305,-.66),(.34,-.64),(.34,-.60),(.29,-.58),(.30,-.40),(.38,-.16),(.40,-.12)],16,col=WHITE,rough=.7);p.box(.92,.12,.92,(0,-.06,0),col=WHITE,bev=.02,sub=0)
    for k,(y,r,n,h) in enumerate(((-.56,.31,10,.20),(-.38,.34,10,.20))):
        for i in range(n):a=2*pi*(i+.5*k)/n;p.box(.13,h,.05,(math.sin(a)*(r+.03),y+h/2,math.cos(a)*(r+.03)),(0,a,0),col=WHITE,bev=.015,sub=0)
    for i in range(4):a=pi/4+i*pi/2;p.cyl(.10,.10,.13,(math.sin(a)*.46,-.20,math.cos(a)*.46),(pi/2,a,0) if 0 else (0,a,pi/2),seg=10,col=WHITE)
@prop
def rotunda(p): # the lantern over the middle: eight sides, arched lights between white columns, a copper dome and a gilt finial. Stands on y=0 at the ridge
    p.box(4.3,1.5,4.3,(0,-.1,0),col=BRK2,layer=BRICK,bev=0,sub=1.5);p.box(4.6,.20,4.6,(0,.72,0),col=LIME,bev=.03,sub=0);k=1/math.cos(pi/8)
    o8=lambda r,y0,y1,col,**q:p.lathe([(0,y0),(r*k,y0),(r*k,y1),(0,y1)],8,(0,0,0),(0,pi/8,0),col=col,smooth=False,**q)
    o8(2.02,.80,1.0,LIME);o8(1.62,1.0,3.3,WHITE);o8(2.0,3.3,3.48,LIME);o8(2.1,3.48,3.62,WHITE);o8(2.22,3.62,3.74,LIME)
    for i in range(8):
        a=i*pi/4
        with at(p,0,0,0,a):window(p,0,1.28,1.625,.78,1.30,0,2,3,arch=True,lit=1.,sill=False)
        b=a+pi/8;r=1.86;x,z=math.sin(b)*r,math.cos(b)*r;p.cyl(.095,.115,2.02,(x,2.20,z),seg=10,col=WHITE);p.cyl(.16,.16,.10,(x,1.10,z),seg=10,col=WHITE);p.cyl(.17,.12,.14,(x,3.23,z),seg=10,col=WHITE)
        p.box(.18,.18,.18,(x*1.13,3.84,z*1.13),(0,b,0),col=LIME,bev=.02,sub=0);p.sph(.11,(x*1.13,4.02,z*1.13),seg=8,ring=6,col=BRASS,metal=.85,rough=.3)
    D=[(1.92,3.74),(1.92,3.86),(1.80,4.25),(1.55,4.80),(1.15,5.30),(.66,5.62),(.48,5.68)];p.lathe(D,24,col=COP,rough=.55,metal=.35)
    for i in range(16):a=i*pi/8;p.tube([(math.sin(a)*(r+.01),y+.01,math.cos(a)*(r+.01)) for r,y in D[1:]],.028,4,col=tint(COP,.86),rough=.55,metal=.35,capends=False)
    p.cyl(.58,.62,.14,(0,5.74,0),seg=16,col=LIME);p.cyl(.40,.40,.72,(0,6.14,0),seg=12,col='#ffe7bd',emit=1.)
    for i in range(6):a=i*pi/3;p.cyl(.05,.05,.74,(math.sin(a)*.45,6.15,math.cos(a)*.45),seg=6,col=WHITE)
    p.lathe([(.58,6.50),(.58,6.58),(.42,6.84),(.14,7.02),(.06,7.08)],14,col=COP,rough=.55,metal=.35);p.sph(.15,(0,7.20,0),seg=10,ring=7,col=BRASS,metal=.9,rough=.28);p.cyl(.02,.05,1.1,(0,7.85,0),seg=6,col=BRASS,metal=.9,rough=.28);p.sph(.07,(0,8.42,0),seg=8,ring=5,col=BRASS,metal=.9,rough=.28)
@prop
def apron(p): # the stone edge in front of the tees, one bay
    p.box(3.,.13,.62,(0,-.0,.34),col=STONE,layer=FLAG,bev=0,sub=1.5)
@prop
def sillbox(p): # flowers along the edge of an upper floor, kept low and clear of the middle of the bay. Stands on the cornice
    for s in(-1,1):p.box(.86,.17,.20,(s*.80,.165,.34),col=WHITE,bev=.01,sub=0);flowers(p,.80,.17,s*.80,.22,.35,['#f3ead8','#d6637b','#c43d4b','#e8b9c4'],9,7+s,.14,0,.055)
@prop
def finefloor(p): # oak boards behind the tees and pale stone under them, laid over the concrete of the ground floor
    p.box(3.,.012,2.7,(0,.077,-1.38),col='#d9cfba',layer=FLAG,bev=0,sub=1.5);p.box(3.,.012,5.6,(0,.077,-5.55),col='#b58a5e',layer=DECK,bev=0,sub=1.5);p.box(3.,.016,.07,(0,.079,-2.74),col=BRASS,metal=.7,rough=.4,bev=0,sub=0)
@prop
def urn(p): # a stone urn with a clipped ball and flowers round it
    p.box(.62,.14,.62,(0,.07,0),col=STONE,layer=CONC,bev=.02,sub=0);p.lathe([(.16,.14),(.20,.18),(.11,.28),(.13,.36),(.33,.56),(.40,.78),(.46,.82),(.46,.88),(.36,.86)],14,col=LIME,layer=CONC);ball(p,.40,0,1.20,0)
    r=np.random.default_rng(5)
    for i in range(14):a=i*.45;p.sph(.07,(math.sin(a)*.38,.92+r.uniform(0,.08),math.cos(a)*.38),seg=6,ring=4,col=['#d6637b','#f3ead8','#c43d4b'][i%3])
NOGROUND={'roofu','roofc','roofend','dormer','stack','turret','pediment','gcap','rotunda'}
