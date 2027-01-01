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
def skirt(p,w,d,h,z,c=GREEN,back=True):
    for s in(-1,1):p.box(.06,h,d,(s*w/2,h/2,z),col=c,rough=.8,bev=0,sub=3.)
    if back:p.box(w,h,.06,(0,h/2,z-d/2),col=c,rough=.8,bev=0,sub=3.);p.box(w,.12,.08,(0,h*.97,z-d/2-.01),col=CREAM,bev=0,sub=3.);p.box(w,.12,.08,(0,.12,z-d/2-.01),col=CREAM,bev=0,sub=3.)
def pennant(p,x,y,z,h=1.6,c=OX,L=.9):p.rod((x,y,z),(x,y+h,z),.03,seg=6,col=WHITE);p.sph(.06,(x,y+h,z),seg=7,ring=5,col=GOLD,metal=.8,rough=.3);p.box(L,.42,.02,(x+L/2+.03,y+h-.28,z),(0,.18,.05),col=c,rough=.8,bev=0,sub=.5)
def shield(p,x,y,z,s=1.,ry=0.):
    with at(p,x,y,z,ry):p.cyl(.62*s,.62*s,.06,(0,0,0),(pi/2,0,0),seg=22,col=GOLD,metal=.6,rough=.35);p.cyl(.54*s,.54*s,.08,(0,0,.01),(pi/2,0,0),seg=22,col=DEEP,rough=.5);p.rod((-.22*s,-.3*s,.06),(.22*s,.3*s,.06),.03*s,seg=5,col=CREAM);p.rod((.22*s,-.3*s,.06),(-.22*s,.3*s,.06),.03*s,seg=5,col=CREAM);p.sph(.08*s,(0,.34*s,.06),seg=8,ring=5,col=WHITE)
@prop
def gs1(p): # open bleacher, six rows
    rows(p,10.,6,2.2,.45,aisles=(0,));skirt(p,10.,5.1,1.9,-.1);xrail(p,-5,5,-2.55,2.45,.95);[p.box(.1,3.4,.1,(x,1.7,-2.55),col=WHITE,bev=0,sub=0) for x in(-5,-2.5,0,2.5,5)];p.box(10.2,.5,.08,(0,.35,2.68),col=CREAM,bev=.01,sub=3.);p.box(10.2,.08,.10,(0,.62,2.69),col=GREEN,bev=0,sub=3.);[pennant(p,s*4.9,3.4,-2.55,1.5,c) for s,c in((-1,OX),(1,GREEN))]
    for s in(-1,1):
        with at(p,s*5.02,0,0,pi/2):xrail(p,-2.4,2.4,0,1.5,.8)
@prop
def gs2(p): # covered stand, ten rows under glass
    rows(p,18.,10,4.5,.7,aisles=(-4.5,4.5));skirt(p,18.,9.6,2.6,.2);p.box(18.1,2.2,.1,(0,3.7,-4.55),col=CREAM,layer=SIDING,bev=0,sub=2.5);[p.box(18.3,.14,.18,(0,y,-4.58),col=WHITE,bev=0,sub=3.) for y in(2.6,4.82)];shield(p,0,3.75,-4.66,1.35,pi)
    [p.box(1.1,1.0,.06,(x,3.7,-4.63),col=GLASS,rough=.1,bev=0,sub=0) for x in(-7.5,-5.5,-3.5,3.5,5.5,7.5)];p.box(18.2,.62,.1,(0,.45,5.0),col=CREAM,bev=.01,sub=3.);p.box(18.2,.10,.13,(0,.80,5.0),col=GREEN,bev=0,sub=3.)
    for x in(-9,-4.5,0,4.5,9):p.rod((x,0,-4.5),(x,7.5,-4.5),.10,seg=8,col=WHITE);p.rod((x,7.5,-4.5),(x,7.0,3.8),.075,seg=6,col=WHITE);p.rod((x,5.4,-4.5),(x,7.15,0.4),.05,seg=6,col=WHITE)
    for z,y in((-4.5,7.5),(-.4,7.25),(3.8,7.0)):p.rod((-9.2,y,z),(9.2,y,z),.075,seg=6,col=WHITE)
    p.box(18.6,.34,.06,(0,6.93,3.9),col=GREEN,rough=.7,bev=0,sub=3.);p.box(18.6,.06,.08,(0,6.76,3.9),col=GOLD,metal=.5,rough=.4,bev=0,sub=3.);[pennant(p,x,7.5,-4.5,1.9,c,1.2) for x,c in((-9,OX),(-4.5,GREEN),(0,NAVY),(4.5,GREEN),(9,OX))]
    for s in(-1,1):
        for i in range(7):p.box(1.3,.12,.42,(s*9.75,.24+i*.34,2.9-i*.5),col='#cfc3a6',layer=DECK,bev=0,sub=0)
        p.rod((s*10.4,1.1,3.0),(s*10.4,3.3,-.2),.035,seg=5,col=WHITE);p.rod((s*10.4,.1,3.0),(s*10.4,1.1,3.0),.03,seg=5,col=WHITE);p.rod((s*10.4,2.2,-.2),(s*10.4,3.3,-.2),.03,seg=5,col=WHITE)
@prop
def gs2glass(p):p.box(18.3,.03,8.4,(0,7.3,-.35),(.060,0,0),col='#e9f2ea',rough=.1,bev=0,sub=0)
@prop
def gs3(p): # the great stand: two decks with glass boxes between
    rows(p,24.,8,5.9,.7,aisles=(-6,6));skirt(p,24.,13.,3.4,-.1)
    p.box(24.2,.3,5.6,(0,4.05,-3.7),col=CREAM,top=DECK,tcol='#b08a62',bev=.02,sub=3.);p.box(24.3,.5,.12,(0,4.0,-.88),col=GREEN,bev=0,sub=3.);p.box(24.3,.07,.16,(0,4.28,-.88),col=GOLD,metal=.5,rough=.4,bev=0,sub=3.)
    for i in range(8):x=-10.5+i*3;p.box(2.7,1.9,.06,(x,2.95,-1.15),col='#24302e',rough=.1,emit=.35,bev=0,sub=0);p.box(.14,2.1,.14,(x+1.5,2.95,-1.1),col=WHITE,bev=0,sub=0)
    k=len(p.V)
    rows(p,24.,7,1.0,4.9,dy=.48,aisles=(-6,6),alt=(CREAM,GREEN))
    p.box(24.1,4.4,.1,(0,6.3,-5.1),col=CREAM,layer=SIDING,bev=0,sub=2.5);p.box(24.2,4.,.08,(0,2.1,-6.55),col=BRK,layer=BRICK,bev=0,sub=2.5);[p.box(1.2,2.2,.08,(x,1.6,-6.6),col=GLASS,rough=.1,emit=.3,bev=0,sub=0) for x in np.linspace(-10.5,10.5,8)];p.box(24.3,.16,1.7,(0,4.05,-5.9),col=STONE,bev=.01,sub=3.);xrail(p,-12,12,-6.6,4.15,1.)
    shield(p,0,6.9,-5.2,1.9,pi);[p.box(1.2,1.3,.06,(x,6.7,-5.18),col=GLASS,rough=.1,bev=0,sub=0) for x in(-10.5,-8,-5.5,-3,3,5.5,8,10.5)]
    for x in(-12,-6,0,6,12):p.rod((x,0,-5.1),(x,11.6,-5.1),.14,seg=8,col=WHITE);p.rod((x,11.6,-5.1),(x,10.8,2.4),.10,seg=6,col=WHITE);p.rod((x,9.0,-5.1),(x,11.1,-.6),.06,seg=6,col=WHITE)
    for z,y in((-5.1,11.6),(-1.3,11.2),(2.4,10.8)):p.rod((-12.2,y,z),(12.2,y,z),.09,seg=6,col=WHITE)
    p.box(24.8,.5,.08,(0,10.72,2.5),col=GREEN,rough=.7,bev=0,sub=3.);p.box(24.8,.08,.10,(0,10.46,2.5),col=GOLD,metal=.5,rough=.4,bev=0,sub=3.);p.box(24.2,.62,.1,(0,.45,6.4),col=CREAM,bev=.01,sub=3.);p.box(24.2,.10,.13,(0,.80,6.4),col=GREEN,bev=0,sub=3.)
    [pennant(p,x,11.6,-5.1,2.3,c,1.5) for x,c in((-12,OX),(-6,GREEN),(0,NAVY),(6,GREEN),(12,OX))]
    for s in(-1,1):
        p.box(.1,4.4,4.6,(s*12.,6.3,-2.8),col=CREAM,layer=SIDING,bev=0,sub=2.5)
@prop
def gs3glass(p):p.box(24.4,.03,7.7,(0,11.25,-1.35),(.1063,0,0),col='#e9f2ea',rough=.1,bev=0,sub=0)
def peak(p,x,z,w,d,y,h,c='#fbf8ef'): # a tent roof with a swooping point
    n=8;G=np.linspace(-1,1,2*n+1);V=[];U=[];F=[];m=len(G)
    f=lambda a,b:y+h*(1-max(abs(a),abs(b)))**1.9+.10*(1-min(1,abs(abs(a)-abs(b))*3))*max(abs(a),abs(b))
    for b in G:
        for a in G:V.append((x+a*w/2,f(a,b),z+b*d/2));U.append((a*w/2/2.,b*d/2/2.))
    V=np.array(V);N=np.zeros_like(V)
    for j in range(m-1):
        for i in range(m-1):q=j*m+i;F+=[(q,q+m,q+1),(q+1,q+m,q+m+1)]
    for t in F:
        e=np.cross(V[t[1]]-V[t[0]],V[t[2]]-V[t[0]]);
        for v in t:N[v]+=e
    N/=np.linalg.norm(N,axis=1,keepdims=True);p.push(V,N,U,F,c,0,.75,0.,.06,(0,0,0),(0,0,0))
def valance(p,x0,x1,z,y,c1=GREEN,c2=CREAM,ry=0.,x=0,zz=0):
    with at(p,x,0,zz,ry):
        n=max(4,int((x1-x0)/.5));w=(x1-x0)/n
        for i in range(n):p.box(w*1.0,.34,.03,(x0+w*(i+.5),y-.16,z),col=c1 if i%2 else c2,rough=.8,bev=0,sub=0)
@prop
def mq(p): # hospitality marquee: two peaks, clear walls, a little lawn in front
    p.box(12.6,.16,8.4,(0,.04,0),col='#cfc3a6',layer=DECK,bev=.01,sub=3.)
    for x in(-3.,3.):peak(p,x,-.4,6.1,7.,3.0,2.5);pennant(p,x,5.5,-.4,.9,OX if x<0 else GREEN,.6)
    for s,z in((1,3.1),(-1,-3.9)):valance(p,-6.05,6.05,z,3.05)
    for s in(-1,1):valance(p,-3.5,3.5,0,3.05,ry=pi/2,x=s*6.05,zz=-.4)
    for x in(-6,-3,0,3,6):
        for z in(3.05,-3.85):p.rod((x,0,z),(x,3.05,z),.06,seg=6,col=WHITE)
    p.box(12.,2.9,.05,(0,1.55,-3.85),col='#f4efe0',rough=.8,bev=0,sub=3.)
    for s in(-1,1):p.box(.05,2.9,6.9,(s*6.02,1.55,-.4),col='#f4efe0',rough=.8,bev=0,sub=3.)
    for x in(-4.5,-1.5,1.5,4.5):
        if x!=1.5:p.box(2.7,2.1,.04,(x,1.5,3.02),col='#33443f',rough=.08,emit=.35,bev=0,sub=0);[p.box(.05,2.1,.06,(x+q,1.5,3.04),col=WHITE,bev=0,sub=0) for q in(-.9,0,.9)];p.box(2.8,.35,.06,(x,.35,3.03),col=CREAM,bev=0,sub=0)
    p.box(1.9,.03,2.0,(1.5,.13,4.3),col='#7a2b26',bev=0,sub=0)
    for x in(.3,2.7):p.cyl(.26,.20,.5,(x,.35,3.7),seg=12,col=STONE);ball(p,.34,x,.88,3.7,LEAF,12)
    for x in(-4.4,-1.9):table(p,x,3.9,.36,.12,top=CREAM);[p.sph(.05,(x+dx,.93,3.9+dz),seg=6,ring=4,col=c) for dx,dz,c in((.1,.05,'#e6b84a'),(-.12,.02,'#d6637b'),(0,-.12,'#f3ead8'))]
@prop
def pav(p): # the Patrons' Pavilion: two floors of glass and white timber
    W=17.;Dp=9.;p.box(W+1.6,.2,Dp+3.4,(0,.05,.6),col=STONE,layer=FLAG,bev=.02,sub=3.)
    for y in(0.,3.5):
        p.box(W,3.2,Dp-.2,(0,y+1.75,-.8),col='#2a3a36',rough=.08,emit=.42,bev=0,sub=4.)
        for x in np.linspace(-W/2,W/2,13):p.box(.14,3.3,.14,(x,y+1.75,Dp/2-.85),col=WHITE,bev=0,sub=0);p.box(.14,3.3,.14,(x,y+1.75,-Dp/2-.75),col=WHITE,bev=0,sub=0)
        for z in np.linspace(-Dp/2-.75,Dp/2-.85,7):[p.box(.14,3.3,.14,(s*W/2,y+1.75,z),col=WHITE,bev=0,sub=0) for s in(-1,1)]
        p.box(W+.3,.1,.16,(0,y+2.6,Dp/2-.83),col=WHITE,bev=0,sub=4.)
    p.box(W+1.2,.3,Dp+2.6,(0,3.5,.5),col=CREAM,top=DECK,tcol='#b08a62',bev=.02,sub=3.);p.box(W+1.3,.09,Dp+2.7,(0,3.3,.5),col=GOLD,metal=.5,rough=.4,bev=0,sub=4.);xrail(p,-W/2-.5,W/2+.5,Dp/2+1.7,3.65,1.,n=11)
    for s in(-1,1):
        with at(p,s*(W/2+.5),0,Dp/2+.4,pi/2):xrail(p,-1.3,1.3,0,3.65,1.,n=2)
    hip(p,W+.4,Dp+.4,7.05,1.9,.5,GROOF);cupola(p,0,8.6,-.8,1.15,GREEN,True);p.box(W+1.5,.34,.12,(0,6.95,Dp/2+.02),col=WHITE,bev=0,sub=4.)
    for x in(-7.4,-3.7,3.7,7.4):column(p,x,Dp/2+1.3,3.3,.16,.12)
    for x in(-6.3,-2.2,2.2,6.3):table(p,x,Dp/2+.65,.42,3.65,top=CREAM);[chair(p,x+math.sin(a)*.72,Dp/2+.65+math.cos(a)*.62,a+pi,3.65) for a in(.9,3.2,5.1)]
    for x in(-4.3,4.3):umbrella(p,x,Dp/2+.6,1.25,2.3,3.65)
    shield(p,0,5.6,Dp/2-.7,1.0);[pennant(p,s*8.7,7.1,Dp/2-.2,1.8,c,1.1) for s,c in((-1,OX),(1,NAVY))]
@prop
def cam(p): # camera tower
    for x in(-1,1):
        for z in(-1,1):p.rod((x*.9,0,z*.9),(x*.8,5.6,z*.8),.05,seg=6,col='#c9ccce',metal=.6,rough=.4)
    for y in(.2,1.9,3.7):
        for a in range(4):
            with at(p,0,0,0,a*pi/2):w=.88-y*.017;p.rod((-w,y,w),(w,y,w),.03,seg=4,col='#c9ccce',metal=.6,rough=.4);p.rod((-w,y,w),(w,y+1.7,w*.98),.025,seg=4,col='#c9ccce',metal=.6,rough=.4)
    p.box(1.95,.1,1.95,(0,5.55,0),col=WOOD,layer=DECK,bev=0);
    for a in range(4):
        with at(p,0,0,0,a*pi/2):p.box(1.95,.72,.05,(0,5.95,.96),col=GREEN,rough=.8,bev=0,sub=0);p.box(1.95,.06,.07,(0,6.34,.96),col=CREAM,bev=0,sub=0)
    [p.rod((x*.9,5.6,z*.9),(x*.9,7.5,z*.9),.03,seg=5,col=WHITE) for x in(-1,1) for z in(-1,1)];p.lathe([(1.55,0),(1.5,.04),(.02,.75)],4,(0,7.45,0),(0,pi/4,0),col=CREAM,rough=.8,smooth=False)
    p.rod((.2,5.6,.3),(.2,6.5,.3),.06,seg=6,col=IRON);p.box(.34,.36,.8,(.2,6.72,.3),col=IRON,rough=.4,bev=.03,sub=0);p.cyl(.15,.17,.4,(.2,6.74,.88),(pi/2,0,0),seg=12,col='#15191a',rough=.3);p.box(.1,.1,.02,(.05,6.92,.72),col='#e2402c',emit=1.,bev=0,sub=0)
@prop
def trk(p): # broadcast truck
    p.box(9.,2.6,2.5,(-1.,2.25,0),col=WHITE,rough=.35,bev=.06,sub=0);p.box(9.02,.5,2.54,(-1.,1.55,0),col=GREEN,rough=.35,bev=.01,sub=0);p.box(9.02,.08,2.55,(-1.,1.84,0),col=GOLD,metal=.5,rough=.4,bev=0,sub=0);p.box(2.1,2.3,2.35,(4.75,1.75,0),col=GREEN,rough=.35,bev=.14,sub=0);p.box(.9,.9,2.38,(5.25,2.25,0),col=GLASS,rough=.1,bev=.05,sub=0);p.box(9.,.25,1.6,(-.5,.8,0),col='#33383a',bev=0,sub=0)
    for x in(-4.6,-3.5,2.6,4.9):
        for s in(-1,1):p.cyl(.5,.5,.3,(x,.5,s*1.05),(pi/2,0,0),seg=16,col=RUB,rough=.9);p.cyl(.24,.24,.32,(x,.5,s*1.06),(pi/2,0,0),seg=10,col='#c9ccce',metal=.6,rough=.4)
    for i in range(4):p.box(1.1,.08,.7,(-4.2+i*1.9,3.6,0),col='#dfe1dc',bev=.02,sub=0)
    p.cyl(.06,.08,.5,(1.8,3.8,0),seg=8,col='#c9ccce');p.lathe([(.05,0),(.5,.12),(.85,.38),(.9,.42)],18,(1.8,4.0,0),(.7,.5,0),col=WHITE,rough=.4)
    p.box(1.4,.9,.05,(-4.4,1.9,1.29),col='#1c2724',bev=0,sub=0);[p.box(.8,.14,.3,(-1.8,.25+i*.22,1.7-i*.2),col='#8d9091',bev=0,sub=0) for i in range(3)]
@prop
def dish(p): # uplink dish on a trailer
    p.box(2.4,.3,1.7,(0,.55,0),col='#c9ccce',metal=.4,rough=.5,bev=.03,sub=0);[p.cyl(.32,.32,.2,(0,.34,s*.9),(pi/2,0,0),seg=12,col=RUB) for s in(-1,1)];p.cyl(.18,.26,1.1,(0,1.2,0),seg=10,col=WHITE);V=(.55,0,0)
    p.lathe([(.06,0),(.8,.16),(1.45,.52),(1.85,.92),(1.9,.96),(1.82,.98),(1.4,.60),(.7,.24),(0,.12)],26,(0,1.9,.1),V,col='#f4f3ee',rough=.4);p.rod((0,1.9,.1),(0,3.35,1.0),.035,seg=5,col=WHITE);p.cyl(.12,.08,.25,(0,3.4,1.03),V,seg=8,col='#8d9091')
@prop
def media(p): # media centre
    p.box(15.,.16,9.,(0,.04,0),col='#b9b2a2',layer=CONC,bev=0,sub=3.);p.box(14.,3.6,7.,(0,1.9,-.6),col=CREAM,layer=SIDING,bev=0,sub=2.2);p.box(14.4,.5,7.4,(0,3.85,-.6),col=GREEN,rough=.6,bev=.03,sub=0);p.box(13.4,.1,6.4,(0,4.12,-.6),col='#8f9a92',layer=METAL,bev=0,sub=3.);p.box(14.5,.08,7.5,(0,3.62,-.6),col=GOLD,metal=.5,rough=.4,bev=0,sub=0)
    for x in(-5.6,-3.4,-1.2,3.2,5.4):p.box(1.9,1.9,.06,(x,1.9,2.93),col='#2a3a36',rough=.08,emit=.45,bev=0,sub=0);p.box(2.06,.09,.1,(x,2.9,2.94),col=WHITE,bev=0,sub=0);p.box(2.06,.09,.1,(x,.92,2.94),col=WHITE,bev=0,sub=0)
    door(p,1.,.1,2.92,1.1,2.3,0,GREEN,fan=False);awning(p,1.,2.9,2.95,2.,1.2,.4);[p.box(1.5,.7,1.1,(x,4.5,-1.5),col='#c6c9c4',layer=METAL,bev=.04,sub=0) for x in(-4,0,4)]
    for x in(-6,6):p.cyl(.05,.06,4.2,(x,6.2,-2.4),seg=6,col='#c9ccce',metal=.6,rough=.4);[p.rod((x-.5+j*.1,7.2+j*.35,-2.4),(x+.5-j*.1,7.2+j*.35,-2.4),.02,seg=4,col='#c9ccce') for j in range(3)]
    for x in(-6.4,6.4):p.box(1.6,.5,.5,(x*.95,.3,3.6),col=WHITE,bev=.03,sub=0);hedge(p,1.4,.4,.36,x*.95,.5,3.6,seed=2)
@prop
def led(p): # the big scoreboard: its face is drawn live
    for x in(-2.9,2.9):p.box(.28,6.4,.28,(x,3.2,-.1),col=WHITE,bev=.02,sub=0);p.rod((x,.2,-1.9),(x,4.6,-.2),.07,seg=6,col=WHITE);p.box(.5,.2,2.2,(x,.1,-1.),col='#8f866f',bev=0,sub=0)
    p.box(6.9,4.3,.24,(0,4.3,.05),col=GREEN,rough=.5,bev=.03,sub=0);p.box(6.6,4.0,.06,(0,4.3,.16),col='#0f2a20',rough=.5,bev=0,sub=0);p.box(7.1,.12,.34,(0,6.5,.05),col=GOLD,metal=.5,rough=.4,bev=0,sub=0);p.box(7.1,.12,.34,(0,2.1,.05),col=GOLD,metal=.5,rough=.4,bev=0,sub=0)
    hip(p,7.0,.7,6.55,.55,.2,GREEN,rough=.5);shield(p,0,7.1,.45,.62);hedge(p,5.2,.5,.5,0,0,.6,seed=3)
@prop
def comm(p): # commentary box on stilts
    for x in(-1.9,1.9):
        for z in(-1.3,1.3):p.rod((x,0,z),(x,3.2,z),.08,seg=6,col=WHITE)
    for z in(-1.3,1.3):p.rod((-1.9,.3,z),(1.9,3.1,z),.04,seg=5,col=WHITE);p.rod((1.9,.3,z),(-1.9,3.1,z),.04,seg=5,col=WHITE)
    p.box(4.4,.2,3.2,(0,3.2,0),col=WOOD,layer=DECK,bev=0);p.box(4.1,.8,2.9,(0,3.7,0),col=GREEN,rough=.6,bev=.02,sub=0);p.box(4.0,1.5,2.8,(0,4.8,0),col='#2a3a36',rough=.06,emit=.4,bev=0,sub=0);[p.box(.12,1.6,.12,(x*2.0,4.8,z*1.4),col=WHITE,bev=0,sub=0) for x in(-1,1) for z in(-1,1)];p.box(.1,1.6,.1,(0,4.8,1.42),col=WHITE,bev=0,sub=0);p.box(4.7,.2,3.5,(0,5.68,0),col=CREAM,bev=.03,sub=0);p.box(4.74,.07,3.54,(0,5.58,0),col=GOLD,metal=.5,rough=.4,bev=0,sub=0);p.cyl(.03,.03,1.6,(1.6,6.5,-1.),seg=5,col='#c9ccce')
    for i in range(9):p.box(.9,.06,.3,(-2.6,.3+i*.34,1.4-i*.3),col='#c9ccce',metal=.3,rough=.5,bev=0,sub=0)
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
    for s in(-1,1):p.box(.5,.16,.5,(s*3.6,.08,.55),col=STONE,bev=.02,sub=0);p.lathe([(.12,0),(.16,.1),(.28,.36),(.32,.42),(.26,.42)],12,(s*3.6,.16,.55),col=STONE);ball(p,.25,s*3.6,.72,.55,'#c9556a' if s>0 else '#e7c35a',10)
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
