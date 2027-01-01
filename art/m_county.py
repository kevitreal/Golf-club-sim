# The town round the first club: small, plain buildings meant to be seen from far off. A house is about two hundred triangles.
from kit import *
ALL={};NOGROUND=set();pi=math.pi
def prop(f):p=Prop(f.__name__);f(p);ALL[f.__name__]=p;return f
GL='#05070a';TRIM='#f3efe4';SLATE='#56616a';BROWN='#6a5140';TERRA='#9a5a40';DARK='#3b4044';GREENR='#4c5f52'
def quad(p,a,b,c,d,**k):p.sheet([a,b,c,d],**k)
def walls(p,x0,x1,z0,z1,y0,y1,**k):
    quad(p,(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1),**k);quad(p,(x1,y0,z0),(x0,y0,z0),(x0,y1,z0),(x1,y1,z0),**k)
    quad(p,(x1,y0,z1),(x1,y0,z0),(x1,y1,z0),(x1,y1,z1),**k);quad(p,(x0,y0,z0),(x0,y0,z1),(x0,y1,z1),(x0,y1,z0),**k)
def flat(p,x0,x1,z0,z1,y,**k):quad(p,(x0,y,z1),(x1,y,z1),(x1,y,z0),(x0,y,z0),**k)
def crate(p,x0,x1,z0,z1,y0,y1,top=None,**k):walls(p,x0,x1,z0,z1,y0,y1,**k);flat(p,x0,x1,z0,z1,y1,**(top or k))
def win(p,x,y,z,w=1.3,h=1.5,f='s',e=.5,col=GL,fr=TRIM):   # f: which way it faces, s n e w
    o=.05
    def at(a,b,q):return {'s':(x+a,y+b,z+q),'n':(x-a,y+b,z-q),'e':(x+q,y+b,z-a),'w':(x-q,y+b,z+a)}[f]
    for W,H,q,c,g in((w/2+.14,h/2+.14,o,fr,0),(w/2,h/2,o+.03,col,e)):
        if c:quad(p,at(-W,-H,q),at(W,-H,q),at(W,H,q),at(-W,H,q),col=c,emit=g,rough=.25 if g else .9)
def gable(p,x0,x1,z0,z1,y,rh,rc,wc,ax='x',ov=.5,lay=SIDING,th=.22):   # ridge along ax
    k=dict(col=rc,layer=ROOF);f=dict(col=TRIM)
    if ax=='x':
        zm=(z0+z1)/2;s=rh/((z1-z0)/2);a,b=x0-ov,x1+ov;zo,zi=z1+ov,z0-ov;yl=y-ov*s+th
        quad(p,(a,yl,zo),(b,yl,zo),(b,y+rh+th,zm),(a,y+rh+th,zm),**k);quad(p,(b,yl,zi),(a,yl,zi),(a,y+rh+th,zm),(b,y+rh+th,zm),**k)
        quad(p,(a,yl-th,zo),(b,yl-th,zo),(b,yl,zo),(a,yl,zo),**f);quad(p,(b,yl-th,zi),(a,yl-th,zi),(a,yl,zi),(b,yl,zi),**f)
        p.sheet([(x1,y,z1),(x1,y,z0),(x1,y+rh,zm)],col=wc,layer=lay);p.sheet([(x0,y,z0),(x0,y,z1),(x0,y+rh,zm)],col=wc,layer=lay)
        for X,q in((b,1),(a,-1)):
            for zz,d in((zo,1),(zi,-1)):
                P=[(X,yl-th,zz),(X,y+rh,zm),(X,y+rh+th,zm),(X,yl,zz)];p.sheet(P if q*d>0 else P[::-1],**f)
    else:
        xm=(x0+x1)/2;s=rh/((x1-x0)/2);a,b=z0-ov,z1+ov;xo,xi=x1+ov,x0-ov;yl=y-ov*s+th
        quad(p,(xo,yl,b),(xo,yl,a),(xm,y+rh+th,a),(xm,y+rh+th,b),**k);quad(p,(xi,yl,a),(xi,yl,b),(xm,y+rh+th,b),(xm,y+rh+th,a),**k)
        quad(p,(xo,yl-th,b),(xo,yl-th,a),(xo,yl,a),(xo,yl,b),**f);quad(p,(xi,yl-th,a),(xi,yl-th,b),(xi,yl,b),(xi,yl,a),**f)
        p.sheet([(x0,y,z1),(x1,y,z1),(xm,y+rh,z1)],col=wc,layer=lay);p.sheet([(x1,y,z0),(x0,y,z0),(xm,y+rh,z0)],col=wc,layer=lay)
        for Z,q in((b,1),(a,-1)):
            for xx,d in((xo,1),(xi,-1)):
                P=[(xx,yl-th,Z),(xx,yl,Z),(xm,y+rh+th,Z),(xm,y+rh,Z)];p.sheet(P if q*d>0 else P[::-1],**f)
def hip(p,x0,x1,z0,z1,y,rh,rc,ov=.55,f=.5,th=.2):
    x0-=ov;x1+=ov;z0-=ov;z1+=ov;zm=(z0+z1)/2;xm=(x0+x1)/2;w,d=x1-x0,z1-z0;k=dict(col=rc,layer=ROOF);walls(p,x0,x1,z0,z1,y-.02,y+th,col=TRIM);y+=th
    if w>=d:
        r=d/2;A,B=(x0+r,y+rh,zm),(x1-r,y+rh,zm);quad(p,(x0,y,z1),(x1,y,z1),B,A,**k);quad(p,(x1,y,z0),(x0,y,z0),A,B,**k);p.sheet([(x1,y,z1),(x1,y,z0),B],**k);p.sheet([(x0,y,z0),(x0,y,z1),A],**k)
    else:
        r=w/2;A,B=(xm,y+rh,z0+r),(xm,y+rh,z1-r);quad(p,(x1,y,z1),(x1,y,z0),A,B,**k);quad(p,(x0,y,z0),(x0,y,z1),B,A,**k);p.sheet([(x0,y,z1),(x1,y,z1),B],**k);p.sheet([(x1,y,z0),(x0,y,z0),A],**k)
def chimney(p,x,z,y0,y1,c='#8a5646'):crate(p,x-.45,x+.45,z-.45,z+.45,y0,y1,top=dict(col='#2a2522'),col=c,layer=BRICK)
def door(p,x,z,c,y=.15):win(p,x,y+1.1,z,1.05,2.1,'s',0,c);crate(p,x-1.,x+1.,z,z+1.1,0,.18,col='#c9c2b2',layer=CONC)
def garage(p,x,z,c='#e9e4d6',w=2.9):win(p,x,1.2,z,w,2.2,'s',0,c);[quad(p,(x-w/2,y,z+.1),(x+w/2,y,z+.1),(x+w/2,y+.06,z+.1),(x-w/2,y+.06,z+.1),col='#a8a293') for y in(.8,1.5)]
# the front of every house faces +z and stands on z=0 or behind it
@prop
def thouseA(p): # two floors under a long gable, garage wing on the right
    w='#efe7d4';walls(p,-7,2.6,-8.6,0,0,5.4,col=w,layer=SIDING);gable(p,-7,2.6,-8.6,0,5.4,2.9,SLATE,w);walls(p,2.6,7.6,-7.4,-.8,0,2.9,col=w,layer=SIDING);gable(p,2.6,7.6,-7.4,-.8,2.9,1.9,SLATE,w,'z')
    for x in(-5.2,.9):win(p,x,1.7,0,1.7,1.5)
    for x in(-5.2,-2.2,.9):win(p,x,4.1,0);win(p,x,4.1,-8.6,f='n');win(p,x,1.7,-8.6,1.6,f='n')
    win(p,-7,4.1,-4.3,f='w');win(p,-7,1.7,-4.3,f='w');door(p,-2.2,0,'#7c2a25');garage(p,5.1,-.8);chimney(p,-5.4,-6.,6,9.3)
@prop
def thouseB(p): # brick, hipped roof, a bay at the front
    w='#a5644e';walls(p,-6.4,5.4,-9,0,0,5.5,col=w,layer=BRICK);hip(p,-6.4,5.4,-9,0,5.5,3.,BROWN);walls(p,-5.6,-1.8,0,1.5,0,5.2,col=w,layer=BRICK);gable(p,-5.6,-1.8,-3,1.5,5.2,1.7,BROWN,'#efe7d4','z',.35)
    for y in(1.6,4.):win(p,-3.7,y,1.5,2.4,1.5);win(p,3.6,y,0,1.5);win(p,-4,y,-9,1.7,f='n');win(p,2.6,y,-9,1.7,f='n');win(p,5.4,y,-4.5,f='e');win(p,-6.4,y,-5,f='w')
    door(p,1.,0,'#1f3d31');win(p,1.,4.,0,1.1);chimney(p,4.2,-5.4,6.5,9.8,'#8a4e3c')
@prop
def thouseC(p): # low ranch house, L-shaped
    w='#e3d3b4';walls(p,-8,8,-7.6,0,0,2.9,col=w,layer=SIDING);hip(p,-8,8,-7.6,0,2.9,2.2,TERRA);walls(p,-8,-2.6,-.1,3.6,0,2.9,col=w,layer=SIDING);gable(p,-8,-2.6,-3.8,3.6,2.9,1.9,TERRA,w,'z')
    garage(p,-5.3,3.6);door(p,-.9,0,'#2c4a5e')
    for x in(2.1,5.6):win(p,x,1.6,0,2.,1.4);win(p,x,1.5,-7.6,2.2,1.7,f='n')
    win(p,-4.6,1.6,-7.6,1.6,f='n');win(p,8,1.6,-3.8,f='e');chimney(p,4.,-4.4,3.6,6.2)
@prop
def thouseD(p): # farmhouse with a deep porch
    w='#c4d0bd';walls(p,-6,6,-9,-1.6,0,5.6,col=w,layer=SIDING);gable(p,-6,6,-9,-1.6,5.6,3.2,DARK,w);crate(p,-6.2,6.2,-1.6,.9,0,.35,col='#b6a58a',layer=DECK);quad(p,(-6.5,2.85,1.2),(6.5,2.85,1.2),(6.5,3.7,-1.6),(-6.5,3.7,-1.6),col=DARK,layer=ROOF);quad(p,(-6.5,2.65,1.2),(6.5,2.65,1.2),(6.5,2.85,1.2),(-6.5,2.85,1.2),col=TRIM)
    for x in(-5.9,-2,2,5.9):walls(p,x-.11,x+.11,.66,.88,.35,2.8,col=TRIM)
    for x in(-4.2,4.2):win(p,x,1.8,-1.6,1.9,1.6)
    for x in(-4.2,0,4.2):win(p,x,4.6,-1.6);win(p,x,4.3,-9,f='n');win(p,x,1.7,-9,1.5,f='n')
    win(p,0,1.45,-1.6,1.1,2.1,'s',0,'#8e2f28')
    for s,f in((-6,'w'),(6,'e')):win(p,s,4.3,-5.3,f=f);win(p,s,1.7,-5.3,f=f)
    chimney(p,-5.2,-5.3,6.6,10.2)
@prop
def thouseE(p): # gambrel roof, dormers, blue-grey
    w='#9fb0b8';walls(p,-6.2,6.2,-9,0,0,2.9,col=w,layer=SIDING);k=dict(col=BROWN,layer=ROOF);a,b=-6.6,6.6
    for s in(1,-1):
        z=lambda q:-4.5+s*q;P=[(a,2.8,z(4.9)),(b,2.8,z(4.9)),(b,5.6,z(3.3)),(a,5.6,z(3.3))];Q=[(a,5.6,z(3.3)),(b,5.6,z(3.3)),(b,7.3,z(0)),(a,7.3,z(0))]
        for R in(P,Q):p.sheet(R if s>0 else [R[1],R[0],R[3],R[2]],**k)
    for X,s in((6.2,1),(-6.2,-1)):P=[(X,2.9,0),(X,2.9,-9),(X,5.5,-7.7),(X,7.1,-4.5),(X,5.5,-1.3)];p.sheet(P if s>0 else P[::-1],col=w,layer=SIDING);win(p,X,4.5,-4.5,1.6,f='e' if s>0 else 'w');win(p,X,1.6,-4.5,1.6,f='e' if s>0 else 'w')
    for x in(-3.6,0,3.6):walls(p,x-.95,x+.95,-2.4,-.35,3.4,5.2,col=TRIM,layer=SIDING);win(p,x,4.35,-.35,1.2,1.2);gable(p,x-.95,x+.95,-2.8,-.35,5.2,.75,BROWN,TRIM,'z',.2,th=.1)
    for x in(-3.9,3.9):win(p,x,1.6,0,2.,1.5)
    for x in(-3.6,3.6):win(p,x,1.6,-9,2.,1.5,f='n')
    door(p,0,0,'#e0a52e');chimney(p,5.2,-4.5,6.4,8.9)
@prop
def thouseF(p): # narrow and tall, with a turret
    w='#d9b9a2';walls(p,-5,4.6,-9.4,0,0,5.9,col=w,layer=SIDING);gable(p,-5,4.6,-9.4,0,5.9,3.7,GREENR,w,'z')
    p.cyl(1.9,1.9,7.2,(-4.3,3.6,-.6),seg=8,cap=False,col='#f0e6d2',layer=SIDING);p.cyl(.05,2.2,2.6,(-4.3,8.5,-.6),seg=8,cap=False,col=GREENR,layer=ROOF)
    for y in(1.7,4.4,6.):win(p,-4.3,y,1.18,1.2,1.3);win(p,-4.3,y,1.18,1.2,1.3)
    for y in(1.7,4.5):win(p,2.7,y,0,1.6);win(p,-2.2,y,-9.4,1.4,f='n');win(p,2.2,y,-9.4,1.4,f='n');win(p,4.6,y,-3,f='e');win(p,4.6,y,-6.4,f='e');win(p,-5,y,-5.4,f='w')
    win(p,0,7.6,0,1.3);door(p,0,0,'#3a2c4f');quad(p,(-1.6,2.7,1.7),(1.6,2.7,1.7),(1.6,3.2,0),(-1.6,3.2,0),col=GREENR,layer=ROOF);[walls(p,x-.09,x+.09,1.4,1.58,0,2.7,col=TRIM) for x in(-1.4,1.4)]
def shop(p,x0,x1,d,h,c,lay,aw,sign,up=2):   # one shop in a terrace: big window, awning, sign, rooms above
    crate(p,x0,x1,-d,0,0,h,top=dict(col='#8b8a82',layer=CONC),col=c,layer=lay);w=x1-x0;m=(x0+x1)/2;walls(p,x0,x1,-.35,.12,h-.1,h+.7,col=c,layer=lay);flat(p,x0-.05,x1+.05,-.4,.25,h+.72,col=TRIM)
    win(p,m-.7,1.5,0,w-3.2,2.3,e=.8,fr=sign);win(p,x1-1.2,1.3,0,1.1,2.4,e=.3,fr=sign);quad(p,(x0+.3,3.,.14),(x1-.3,3.,.14),(x1-.3,3.7,.14),(x0+.3,3.7,.14),col=sign,emit=.12)
    n=max(3,int(w/1.1))
    for i in range(n):a=x0+.3+(w-.6)*i/n;b=x0+.3+(w-.6)*(i+1)/n;quad(p,(a,2.35,1.7),(b,2.35,1.7),(b,3.,.16),(a,3.,.16),col=aw if i%2 else '#f4efe2')
    for y in np.arange(5.,h-.8,2.9):
        for i in range(up):X=x0+w*(i+.5)/up;win(p,X,y,0,1.3,1.6);win(p,X,y,-d,1.3,1.6,f='n')
    win(p,m,1.3,-d,1.4,2.2,'n',0,'#50483e')
@prop
def tshopsA(p): # four shops, 30 m
    shop(p,-15,-7.2,11,6.8,'#b0705a',BRICK,'#7c2a25','#23412f');shop(p,-7.2,-.4,11,9.6,'#e6dcc4',PAINT,'#2c5a4a','#7c2a25');shop(p,-.4,7.4,11,6.9,'#8d9aa0',PAINT,'#c98a2b','#1d2a3c');shop(p,7.4,15,11,8.4,'#9a5a48',BRICK,'#27466b','#3d2d22')
@prop
def tshopsB(p): # three shops and a corner cafe with a round tower, 30 m
    shop(p,-15,-6,11,7.,'#d8c7a6',PAINT,'#4d5a4a','#5b2a2a',3);shop(p,-6,2,11,9.7,'#a86a52',BRICK,'#7c2a25','#f0e0b0');shop(p,2,10.6,11,6.8,'#dfe2d8',SIDING,'#3a5a78','#23412f',3)
    c='#e9dfc8';p.cyl(4.2,4.2,9.2,(11,4.6,-4.2),seg=12,cap=False,col=c,layer=PAINT);p.cyl(.1,4.7,3.6,(11,11.,-4.2),seg=12,cap=False,col='#48685c',layer=ROOF);p.sph(.35,(11,12.9,-4.2),seg=6,ring=4,col='#d8b25a')
    for i in range(7):
        a=-.5+i*.52;x,z=11+math.sin(a)*4.22,-4.2+math.cos(a)*4.22;t=(math.cos(a),0,-math.sin(a));o=(math.sin(a)*.08,0,math.cos(a)*.08)
        for y,w,h,e in((1.6,.9,2.1,.8),(5.2,.6,1.7,.5),(8.,.6,1.3,.5)):quad(p,*[(x+t[0]*s*w+o[0],y+q*h/2,z+t[2]*s*w+o[2]) for s,q in((-1,-1),(1,-1),(1,1),(-1,1))],col=GL,emit=e,rough=.3)
@prop
def tinn(p): # the pub: black and white, steep roofs, lanterns
    w='#f1ead8';b='#3a2d24';walls(p,-10,10,-9.5,0,0,5.6,col=w);gable(p,-10,10,-9.5,0,5.6,4.2,BROWN,w,lay=0)
    for x in(-6.4,6.4):walls(p,x-2.9,x+2.9,-3,1.4,0,5.6,col=w);gable(p,x-2.9,x+2.9,-5,1.4,5.6,3.4,BROWN,w,'z',.4,0);[quad(p,(x+a-.12,2.9,1.46),(x+a+.12,2.9,1.46),(x+a+.12,5.6,1.46),(x+a-.12,5.6,1.46),col=b) for a in(-2.7,-1.2,1.2,2.7)];quad(p,(x-2.9,2.8,1.47),(x+2.9,2.8,1.47),(x+2.9,3.05,1.47),(x-2.9,3.05,1.47),col=b);win(p,x,1.5,1.4,2.6,1.5,e=.8,fr=b);win(p,x,4.3,1.4,1.6,1.4,fr=b)
    for x in(-2.4,2.4):win(p,x,1.5,0,1.6,1.5,e=.8,fr=b);win(p,x,4.3,0,1.3,1.4,fr=b)
    for x in(-7,-2.4,2.4,7):win(p,x,4.2,-9.5,1.3,1.4,f='n',fr=b);win(p,x,1.5,-9.5,1.5,1.5,f='n',fr=b)
    win(p,0,1.3,0,1.3,2.2,'s',0,'#22382c',b);quad(p,(-1.5,3.1,.3),(1.5,3.1,.3),(1.5,3.8,.3),(-1.5,3.8,.3),col='#1f3a2c',emit=.15);chimney(p,-8.6,-4.7,8,12.);chimney(p,3.6,-4.7,8.6,12.)
@prop
def ttownhall(p): # pale stone, columns and a clock tower
    s='#e8dfc9';crate(p,-14,14,-14,0,0,9.6,top=dict(col='#8f9088',layer=CONC),col=s,layer=CONC);walls(p,-14.4,14.4,-14.4,.4,8.6,9.3,col=TRIM);flat(p,-14.4,14.4,-14.4,.4,9.3,col=TRIM);walls(p,-13.6,13.6,-13.6,-.4,9.3,10.2,col=s);hip(p,-12.6,12.6,-12.6,-1.4,9.6,2.6,'#5f7f72')
    crate(p,-6.4,6.4,0,3.4,0,1.1,col='#d3cab5',layer=CONC);[crate(p,-5.2,5.2,3.4,3.4+1.6-.5*i,0,.85-.28*i,col='#d3cab5',layer=CONC) for i in range(3)]
    for x in(-5.4,-3.2,-1.1,1.1,3.2,5.4):p.cyl(.42,.36,6.3,(x,4.2,2.6),seg=8,cap=False,col='#f4eddb')
    walls(p,-6.3,6.3,0,3.3,7.3,8.4,col=TRIM);gable(p,-6.3,6.3,-2,3.3,8.4,2.,'#5f7f72',TRIM,'z',.3,0)
    for x in(-11.6,-8.8,8.8,11.6):[win(p,x,y,0,1.5,h) for y,h in((2.4,2.3),(6.2,2.))]
    for x in(-3.2,0,3.2):win(p,x,2.9,0,1.5,3.4,e=.7)
    for x in(-10,-5,0,5,10):[win(p,x,y,-14,1.6,2.1,f='n') for y in(2.6,6.4)]
    for X,f in((-14,'w'),(14,'e')):[win(p,X,y,z,1.5,2.1,f=f) for y in(2.6,6.4) for z in(-3,-7,-11)]
    walls(p,-2.9,2.9,-9.6,-3.8,10,18.2,col=s,layer=CONC);walls(p,-3.3,3.3,-10,-3.4,17.6,18.5,col=TRIM);flat(p,-3.3,3.3,-10,-3.4,18.5,col=TRIM)
    for f,x,z in(('s',0,-3.8),('n',0,-9.6),('e',2.9,-6.7),('w',-2.9,-6.7)):
        win(p,x,13.3,z,1.1,2.2,f);o={'s':(0,0,1),'n':(0,0,-1),'e':(1,0,0),'w':(-1,0,0)}[f];u=(o[2],0,-o[0]);c=np.array((x,16.,z))+np.array(o)*.1
        for r,cc,e,q in((1.35,'#3b3226',0,0),(1.15,'#fff3d0',.5,.03)):p.sheet([tuple(c+np.array(o)*q+np.array(u)*r*math.cos(a)+np.array((0,1,0))*r*math.sin(a)) for a in np.linspace(0,2*pi,13)[:-1]],col=cc,emit=e)
    p.cyl(2.2,2.2,2.6,(0,19.8,-6.7),seg=8,cap=False,col=TRIM);p.cyl(.1,2.7,3.4,(0,22.8,-6.7),seg=8,cap=False,col='#5f7f72',layer=ROOF);p.tube([(0,24.3,-6.7),(0,27,-6.7)],.08,5,col='#d8b25a')
@prop
def tchurch(p): # white boards, tall windows and a spire. The door faces +z
    w='#f1ece0';walls(p,-5,5,-20,0,0,6.2,col=w,layer=SIDING);gable(p,-5,5,-20,0,6.2,5.4,SLATE,w,'z',.45)
    for z in(-3.4,-7.2,-11,-14.8):
        for X,f in((-5,'w'),(5,'e')):win(p,X,3.3,z,1.2,3.4,f,.6)
    walls(p,-2.3,2.3,-.6,4,0,13,col=w,layer=SIDING);walls(p,-2.6,2.6,-.9,4.3,12.5,13.3,col=TRIM);flat(p,-2.6,2.6,-.9,4.3,13.3,col=TRIM)
    walls(p,-1.7,1.7,0,3.4,13.3,16.4,col=w);[win(p,x,14.9,z,1.5,2.2,f,0,'#3c423f') for f,x,z in(('s',0,3.4),('n',0,0),('e',1.7,1.7),('w',-1.7,1.7))]
    for a,b in(((-1,1),(1,1)),((1,1),(1,-1)),((1,-1),(-1,-1)),((-1,-1),(-1,1))):p.sheet([(a[0]*2.05,16.3,1.7+a[1]*2.05),(b[0]*2.05,16.3,1.7+b[1]*2.05),(0,27,1.7)],col=SLATE,layer=ROOF)
    p.box(.16,2.,.16,(0,27.6,1.7),col='#d8b25a',bev=0,sub=0);p.box(1.1,.16,.16,(0,27.9,1.7),col='#d8b25a',bev=0,sub=0);win(p,0,1.6,4,1.9,3.2,'s',0,'#6a2f25');win(p,0,7.6,4,1.5,2.6,e=.6);win(p,0,4.4,-20,2.6,4.6,'n',.6)
@prop
def tschool(p): # long brick school with two wings and a bell turret, 52 m
    b='#a8674f'
    for x0,x1,z0,z1,h in((-26,-14,-22,4,7.2),(14,26,-22,4,7.2),(-14,14,-14,0,7.2)):crate(p,x0,x1,z0,z1,0,h,top=dict(col='#9c9a90',layer=CONC),col=b,layer=BRICK);walls(p,x0-.15,x1+.15,z0-.15,z1+.15,h-.5,h+.3,col=TRIM)
    for y in(1.9,5.2):
        for x in(-11.5,-8,-4.6,4.6,8,11.5):win(p,x,y,0,2.5,1.7)
        for s in(-1,1):
            for x in(-3.2,3.2):win(p,s*20+x,y,4,3.2,1.7);win(p,s*20+x,y,-22,3.2,1.7,f='n')
            for z in(-18,-13,-8,-3,1):win(p,s*26,y,z,2.8,1.7,f='e' if s>0 else 'w')
        for x in(-10,-5,0,5,10):win(p,x,y,-14,2.8,1.7,f='n')
    walls(p,-2.6,2.6,-1,1.2,0,8.6,col='#e8dfc9',layer=CONC);gable(p,-2.6,2.6,-3,1.2,8.6,1.9,SLATE,'#e8dfc9','z',.25,0);win(p,0,1.6,1.2,2.4,2.6,e=.6);win(p,0,5.6,1.2,1.8,2.2)
    walls(p,-1.3,1.3,-8.3,-5.7,7.3,10.8,col=TRIM);hip(p,-1.3,1.3,-8.3,-5.7,10.8,2.4,SLATE,.3)
@prop
def tmarket(p): # supermarket: glass front, a big sign and things on the roof
    crate(p,-22,22,-26,0,0,7.,top=dict(col='#c9c7bd',layer=CONC),col='#ddd4bf',layer=CONC);walls(p,-22.1,22.1,-26.1,.1,6.,7.5,col='#2c5a43');walls(p,-8,8,-2,2.6,0,8.6,col='#efe8d6');flat(p,-8,8,-2,2.6,8.6,col='#c9c7bd')
    win(p,0,2.,2.6,12,3.2,e=.9,fr='#2c5a43');[win(p,x,2.,0,8,2.8,e=.8,fr='#2c5a43') for x in(-15,15)];quad(p,(-5.4,4.9,2.68),(5.4,4.9,2.68),(5.4,7.7,2.68),(-5.4,7.7,2.68),col='#2c5a43');quad(p,(-4.4,5.6,2.74),(4.4,5.6,2.74),(4.4,7.,2.74),(-4.4,7.,2.74),col='#ffe9b0',emit=.8)
    for x,z in((-14,-14),(-4,-18),(8,-12),(15,-19)):crate(p,x-1.6,x+1.6,z-1.2,z+1.2,7.,8.6,col='#aeb2ad',layer=METAL)
@prop
def tflats(p): # three floors of flats with balconies, 26 m
    w='#d8c8ae';crate(p,-13,13,-12,0,0,9.6,top=dict(col='#98968c',layer=CONC),col=w,layer=BRICK);walls(p,-13.15,13.15,-12.15,.15,9.1,10.,col=TRIM)
    for k,y in enumerate((1.7,4.8,7.9)):
        for x in(-10.6,-6.2,-2.4,2.4,6.2,10.6):
            win(p,x,y,0,1.7,1.7);win(p,x,y,-12,1.5,1.6,f='n')
            if k and abs(x) in(6.2,):crate(p,x-1.7,x+1.7,0,1.5,y-1.35,y-.35,col='#5b6a62')
        for z in(-3.4,-8.6):win(p,13,y,z,f='e');win(p,-13,y,z,f='w')
    win(p,0,1.3,0,1.8,2.4,e=.8);crate(p,-2.2,2.2,0,1.8,2.9,3.2,col='#3b4a42');crate(p,-2,2,-8,-4,9.6,12,col='#c8b89c',layer=BRICK)
@prop
def tworks(p): # a small works with a saw-tooth roof
    c='#b7a58c';walls(p,-16,16,-20,0,0,5.6,col=c,layer=BRICK)
    for i in range(4):
        x=-16+i*8;quad(p,(x,5.6,0),(x+8,8.4,0),(x+8,8.4,-20),(x,5.6,-20),col='#77807f',layer=METAL);quad(p,(x+8,5.6,0),(x+8,5.6,-20),(x+8,8.4,-20),(x+8,8.4,0),col=GL,emit=.35,rough=.3);p.sheet([(x,5.6,0),(x+8,5.6,0),(x+8,8.4,0)],col=c,layer=BRICK);p.sheet([(x+8,5.6,-20),(x,5.6,-20),(x+8,8.4,-20)],col=c,layer=BRICK)
    for x in(-10,10):win(p,x,2.1,0,5,3.8,'s',0,'#4f6660')
    for x in(-3.4,0,3.4):win(p,x,2.6,0,2.2,1.9)
    for x in(-12,-6,0,6,12):win(p,x,2.8,-20,3,1.8,f='n')
    p.cyl(.9,.6,15,(12,7.5,-15),seg=8,col='#8a5646',layer=BRICK)
@prop
def tbarn(p): # red barn, silo and a lean-to
    r='#8c3a30';walls(p,-7,7,-18,0,0,4.6,col=r,layer=SIDING);k=dict(col='#6d7470',layer=METAL)
    for s in(1,-1):
        P=[(s*7.5,4.4,.5),(s*7.5,4.4,-18.5),(s*4.6,7.8,-18.5),(s*4.6,7.8,.5)];Q=[(s*4.6,7.8,.5),(s*4.6,7.8,-18.5),(0,9.8,-18.5),(0,9.8,.5)]
        for R in(P,Q):p.sheet(R if s>0 else R[::-1],**k)
    for z,s in((0,1),(-18,-1)):P=[(-7,4.6,z),(7,4.6,z),(4.5,7.7,z),(0,9.7,z),(-4.5,7.7,z)];p.sheet(P if s>0 else P[::-1],col=r,layer=SIDING)
    win(p,0,2.1,0,4.4,4.2,'s',0,'#5f2620');win(p,0,7.2,0,1.5,1.5,'s',.2);p.cyl(2.5,2.5,11,(11,5.5,-8),seg=12,cap=False,col='#cfcabb',layer=METAL);p.lathe([(2.55,0),(2.2,1.1),(1.2,1.9),(0,2.1)],12,(11,11,-8),col='#8f9690',metal=.3,rough=.5)
@prop
def twater(p): # water tower, 24 m
    for a in range(4):t=a*pi/2+pi/4;p.rod((math.cos(t)*4.2,0,math.sin(t)*4.2),(math.cos(t)*2.9,16,math.sin(t)*2.9),.22,seg=5,col='#dfe3df')
    for y,r in((5.5,3.75),(11,3.3)):
        for a in range(4):t=a*pi/2+pi/4;q=t+pi/2;p.rod((math.cos(t)*r,y,math.sin(t)*r),(math.cos(q)*r,y,math.sin(q)*r),.1,seg=4,col='#dfe3df')
    p.rod((0,0,0),(0,16,0),.4,seg=6,col='#dfe3df');p.lathe([(0,15.4),(2.6,16),(4.1,17.6),(4.3,19),(4.3,21),(3.8,22.4),(2.2,23.6),(0,24.2)],14,col='#dce5dd');p.lathe([(4.33,19.2),(4.33,20.5)],14,col='#2c5a43')
@prop
def tband(p): # bandstand in the park
    p.cyl(3.6,3.6,.7,(0,.35,0),seg=8,col='#d8cdb2',layer=CONC);[p.rod((math.cos(a)*3.1,.7,math.sin(a)*3.1),(math.cos(a)*3.1,3.5,math.sin(a)*3.1),.09,seg=4,col=TRIM) for a in np.arange(8)*pi/4+pi/8];p.cyl(.2,4.,2.2,(0,4.6,0),seg=8,cap=False,col='#4c6f62',layer=ROOF);p.cyl(3.9,3.9,.2,(0,3.45,0),seg=8,col='#fff0c8',emit=.35)
@prop
def tcar(p): # a car of sixty triangles. Drives to +z; the body takes its colour from each copy
    c='#ffffff';crate(p,-.9,.9,-2.15,2.15,.35,.92,col=c,rough=.3,metal=.1);k=dict(col='#0d1216',rough=.2)
    a,b=(-.82,.92,-1.9),(.82,.92,1.0);T=[(-.68,1.45,-1.35),(.68,1.45,-1.35),(.68,1.45,.2),(-.68,1.45,.2)];B=[(-.84,.92,-1.95),(.84,.92,-1.95),(.84,.92,1.05),(-.84,.92,1.05)]
    quad(p,B[3],B[2],T[2],T[3],**k);quad(p,B[1],B[0],T[0],T[1],**k);quad(p,B[2],B[1],T[1],T[2],**k);quad(p,B[0],B[3],T[3],T[0],**k);quad(p,T[3],T[2],T[1],T[0],col=c,rough=.3)
    for s in(-1,1):
        for z in(-1.35,1.35):p.box(.24,.62,.62,(s*.82,.31,z),col='#15171a',bev=0,sub=0)
        quad(p,(s*.62-.2,.6,2.17),(s*.62+.2,.6,2.17),(s*.62+.2,.78,2.17),(s*.62-.2,.78,2.17),col='#fff2cf',emit=1.);quad(p,(s*.62+.2,.62,-2.17),(s*.62-.2,.62,-2.17),(s*.62-.2,.78,-2.17),(s*.62+.2,.78,-2.17),col='#c8261c',emit=.8)
@prop
def tlamp(p): # street lamp
    p.tube([(0,0,0),(0,5.6,0),(0,6.1,.5),(0,6.2,1.3)],.07,4,col='#3c4744');p.box(.3,.12,.7,(0,6.16,1.5),col='#3c4744',bev=0,sub=0);quad(p,(-.13,6.08,1.2),(.13,6.08,1.2),(.13,6.08,1.8),(-.13,6.08,1.8),col='#ffe2a6',emit=1.)
@prop
def thedge(p): # a length of garden hedge, 10 m, and not more than that
    crate(p,-5,5,-.45,.45,0,1.35,col='#37582a',layer=HEDGE)
