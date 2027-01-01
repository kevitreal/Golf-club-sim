# The city round the third club: towers, apartment houses, lofts, shops, a church, the railway and everything that stands or drives on the streets. Every building fronts +z.
from arch import *
from m_range import wheel
from m_club import car
ALL={};NOGROUND=set()
def prop(f=None,air=False):
    def g(f):
        p=Prop(f.__name__);f(p);ALL[f.__name__]=p
        if air:NOGROUND.add(f.__name__)
        return f
    return g(f) if f else g
LIME='#cfc4ad';LIMED='#b8ab92';BR1='#8a4738';BR2='#a0614a';BR3='#6c3a31';BR4='#b58a66';BR5='#7c5a48';GRAV='#7d786f';TAR_='#4c4a47';STEEL='#3a4046';COPPER='#79a894';PANE='#0e1518';CURT='#15242c';GREYC='#b4afa5'
AWN=['#8f2f2a','#23412f','#1f3350','#c9962e','#efe6cf','#5a3a5e']
RW=np.random.default_rng(77)
def panes(p,w,d,y0,fh,ny,nx,nz,ww,wh,x=0,z=0,col=PANE,rough=.14,emit=.8,off=.03,sides=(0,1,2,3),up=.5,metal=0.):
    """rows of windows on the sides of a box w by d: nx across the front and back, nz down the sides, ny floors of fh from y0"""
    for s in sides:
        n=nx if s%2==0 else nz;L=w if s%2==0 else d;q=(d if s%2==0 else w)/2+off
        if n<1:continue
        V=[];U=[];F=[]
        for j in range(ny):
            cy=y0+fh*(j+up)
            for i in range(n):
                cx=-L/2+L*(i+.5)/n;b=len(V);V+=[(cx-ww/2,cy-wh/2,q),(cx+ww/2,cy-wh/2,q),(cx+ww/2,cy+wh/2,q),(cx-ww/2,cy+wh/2,q)];U+=[(0,0),(ww,0),(ww,wh),(0,wh)];F+=[(b,b+1,b+2),(b,b+2,b+3)]
        with at(p,x,0,z,s*pi/2):p.push(V,np.tile((0,0,1.),(len(V),1)),U,F,col,0,rough,metal,emit,(0,0,0),(0,0,0));p.C[-1][:,3]=np.repeat(RW.integers(40,90,len(V)//4),4)/255.   # every window its own roughness: the game reads it as the window's number
def mass(p,w,h,d,x=0,y=0,z=0,col=BR1,layer=BRICK,sub=6.,top=CONC,tcol=GRAV):p.box(w,h,d,(x,y+h/2,z),col=col,layer=layer,bev=0,sub=sub,top=top,tcol=tcol)
def parapet(p,w,d,x,y,z,h=.9,t=.35,col=LIME,layer=CONC):
    for sx in(-1,1):p.box(t,h,d,(x+sx*(w/2-t/2),y+h/2,z),col=col,layer=layer,bev=0,sub=0);p.box(w-2*t,h,t,(x,y+h/2,z+sx*(d/2-t/2)),col=col,layer=layer,bev=0,sub=0)
def bands(p,w,d,ys,x=0,z=0,out=.14,h=.35,col=LIME):
    for y in ys:p.box(w+2*out,h,d+2*out,(x,y,z),col=col,layer=CONC,bev=0,sub=0)
def cornice(p,w,d,y,x=0,z=0,out=.55,h=.5,col=LIME):
    p.box(w+out,h*.6,d+out,(x,y-h*.9,z),col=col,layer=CONC,bev=0,sub=0);p.box(w+2*out,h,d+2*out,(x,y-h*.1,z),col=col,layer=CONC,bev=0,sub=0)
def tank(p,x,y,z,s=1.,col='#7a5a40'):
    for a in range(4):p.rod((x+math.cos(a*pi/2+.78)*1.25*s,y,z+math.sin(a*pi/2+.78)*1.25*s),(x+math.cos(a*pi/2+.78)*1.1*s,y+2.2*s,z+math.sin(a*pi/2+.78)*1.1*s),.09*s,seg=4,col=STEEL)
    p.cyl(1.6*s,1.6*s,.16*s,(x,y+2.2*s,z),seg=12,col=STEEL);p.cyl(1.45*s,1.52*s,2.9*s,(x,y+3.7*s,z),seg=14,col=col,layer=TIMBER);p.lathe([(1.7*s,0),(.9*s,.75*s),(0,1.15*s)],14,(x,y+5.1*s,z),col='#4a3a30',rough=.9)
    for k in(.9,1.9,2.6):p.cyl(1.53*s,1.53*s,.06*s,(x,y+(2.3+k)*s,z),seg=14,col=STEEL)
def ac(p,x,y,z,n=1,ry=0):
    with at(p,x,y,z,ry):
        for i in range(n):p.box(1.7,1.1,1.7,(i*2.1,.6,0),col='#b9bab5',rough=.5,metal=.3,bev=0,sub=0);p.cyl(.6,.6,.05,(i*2.1,1.17,0),seg=10,col='#22272a');p.box(.9,.12,.12,(i*2.1,1.21,0),col='#8a8f90',bev=0,sub=0)
def bulk(p,x,y,z,w=3.,d=2.6,h=2.6,col=BR3,ry=0):
    with at(p,x,y,z,ry):p.box(w,h,d,(0,h/2,0),col=col,layer=BRICK,bev=0,sub=0,top=CONC,tcol=TAR_);p.box(1.,2.,.06,(0,1.,d/2),col=STEEL,bev=0,sub=0);p.box(w+.3,.14,d+.3,(0,h,0),col=GREYC,layer=CONC,bev=0,sub=0)
def vents(p,pts,y):
    for x,z in pts:p.cyl(.2,.2,.9,(x,y+.45,z),seg=7,col='#9a9c98',metal=.4,rough=.5);p.lathe([(.34,0),(.1,.24),(0,.26)],7,(x,y+.95,z),col='#9a9c98',metal=.4,rough=.5)
def green(p,w,d,x,y,z,seed=1,n=5,wood=True):   # roof garden
    r=np.random.default_rng(seed);p.box(w,.18,d,(x,y+.09,z),col='#4f8738',layer=TURF,bev=0,sub=0)
    if wood:p.box(w*.42,.1,d*.8,(x-w*.22,y+.22,z),col='#b48a5e',layer=DECK,bev=0,sub=0)
    for i in range(n):a,b=x+r.uniform(.05,.45)*w,z+r.uniform(-.42,.42)*d;s=r.uniform(.6,1.1);p.sph(s,(a,y+s*.8,b),seg=8,ring=5,col=[LEAF,LEAF2][i%2],layer=HEDGE)
def store(p,w,zf,h=3.9,n=3,seed=0,x=0,ry=0,base='#3a3732'):
    """shops along the street: big lit windows, doors, striped awnings and a sign band"""
    r=np.random.default_rng(seed+11)
    with at(p,x,0,0,ry):
        p.box(w-.3,.7,.2,(0,h-.25,zf+.06),col=base,bev=0,sub=0);W=w/n
        for i in range(n):
            cx=-w/2+W*(i+.5);p.box(W-.9,h-1.5,.06,(cx-.3,(h-1.5)/2+.45,zf+.02),col='#fff0cf' if r.random()<.0 else PANE,rough=.12,emit=1.,bev=0,sub=0);p.box(W-.6,.4,.12,(cx,.2,zf+.05),col=base,bev=0,sub=0)
            p.box(.9,2.3,.08,(cx+W/2-.75,1.2,zf+.05),col=tint(AWN[int(r.integers(6))],.8),bev=0,sub=0);p.box(.55,1.3,.1,(cx+W/2-.75,1.5,zf+.06),col=PANE,emit=.9,rough=.12,bev=0,sub=0);p.box(.28,h-.7,.26,(cx-W/2+.14,(h-.7)/2,zf+.05),col=base,bev=0,sub=0)
            k=int(r.integers(6));c=AWN[k];ww=W-.9;m=5
            for q in range(m):a=cx-.3-ww/2+ww*q/m;b=a+ww/m;cc=c if q%2==0 or i%3==1 else CREAM;p.sheet([(a,h-1.35,zf+1.35),(b,h-1.35,zf+1.35),(b,h-.65,zf+.1),(a,h-.65,zf+.1)],col=cc,rough=.95);p.sheet([(a,h-1.6,zf+1.35),(b,h-1.6,zf+1.35),(b,h-1.35,zf+1.35),(a,h-1.35,zf+1.35)],col=cc,rough=.95,double=True)
            p.box(W*.5,.34,.05,(cx-.3,h-.25,zf+.2),col=['#f3e9cf','#e0b23f','#f4f1e6'][k%3],emit=.55,bev=0,sub=0)
def escape(p,x,zf,y0,n,fh,w=3.4):   # iron fire escape
    for i in range(n):
        y=y0+i*fh;p.box(w,.07,1.1,(x,y,zf+.6),col=STEEL,bev=0,sub=0);p.box(w,.05,.05,(x,y+.95,zf+1.12),col=STEEL,bev=0,sub=0);p.box(w,.05,.05,(x,y+.5,zf+1.12),col=STEEL,bev=0,sub=0)
        for sx in(-1,1):p.box(.05,.95,.05,(x+sx*w/2,y+.47,zf+1.12),col=STEEL,bev=0,sub=0);p.box(.05,.05,1.1,(x+sx*w/2,y+.95,zf+.6),col=STEEL,bev=0,sub=0)
        if i<n-1:
            s=1 if i%2 else -1
            for q in(.25,.95):p.rod((x-s*1.3,y,zf+q),(x+s*1.3,y+fh,zf+q),.045,seg=4,col=STEEL)
# ---------- houses and lofts
@prop
def rowA(p): # three narrow houses in different brick, with stoops and a fire escape. 17 x 18
    for i,(c,h,t) in enumerate(((BR1,16.2,LIME),(BR4,17.4,'#5a3b30'),(BR3,15.4,LIME))):
        x=-5.7+i*5.7;mass(p,5.66,h,17.4,x,0,-.3,c);f=17.4/2-.3;panes(p,5.66,17.4,4.2,3.1,4,2,0,1.15,1.9,x,-.3,sides=(0,2));bands(p,1.3,.1,[],x)
        for j in range(4):[p.box(1.5,.2,.2,(x+s*1.42,4.2+3.1*j+.45,f+.05),col=t,layer=CONC,bev=0,sub=0) for s in(-1,1)]
        p.box(5.9,.9,.7,(x,h-.35,f+.3),col=t,layer=CONC,bev=0,sub=0);p.box(5.66,.4,.5,(x,h+.2,f+.2),col=tint(t,.9),layer=CONC,bev=0,sub=0);parapet(p,5.66,17.4,x,h,-.3,.6,.3,tint(c,.9),BRICK)
        for k in range(4):p.box(1.5,.28,.5,(x+1.2,.14+k*.28,f+2.-k*.45),col='#8d8375',layer=CONC,bev=0,sub=0)
        p.box(1.1,2.4,.1,(x+1.2,2.4,f+.04),col=['#1f3350','#7a2a28','#23412f'][i],rough=.4,bev=0,sub=0);p.box(1.6,.3,.5,(x+1.2,3.75,f+.2),col=t,layer=CONC,bev=0,sub=0);p.box(1.3,1.9,.06,(x-1.3,2.2,f+.04),col=PANE,emit=.9,rough=.14,bev=0,sub=0)
        bulk(p,x+.6,h,-5.5,2.2,2.6,2.2,tint(c,.85));vents(p,[(x-1.6,1.5),(x-1.5,-2.)],h)
    escape(p,0,8.4,7.3,4,3.1,3.6);tank(p,5.6,15.4,2.,.72);ac(p,-5.,16.2,3.5);green(p,4.2,5.,0,17.4,4.6,3,4)
    panes(p,17.1,17.4,4.2,3.1,3,0,3,1.1,1.7,0,-.3,sides=(1,3),off=.01)
@prop
def rowB(p): # limestone apartment house with bay windows and a garden on the roof. 20 x 18
    h=21.;mass(p,20,h,18,col=LIME,layer=CONC);mass(p,20.3,4.2,18.3,col='#8d8375',layer=CONC);store(p,20,9.16,3.9,4,1)
    for s in(-1,1):
        x=s*5.6;mass(p,4.2,15.,1.5,x,4.2,9.5,LIMED,CONC,tcol=COPPER);panes(p,4.2,1.5,4.4,2.95,5,2,0,1.35,1.9,x,9.5,sides=(0,));panes(p,4.2,1.5,4.4,2.95,5,0,1,.9,1.9,x,9.5,sides=(1,3));p.box(4.7,.4,2.,(x,19.3,9.6),col=COPPER,rough=.7,bev=0,sub=0)
    panes(p,20,18,4.4,2.95,5,3,5,1.3,1.9,sides=(0,1,2,3),off=.04);bands(p,20,18,[4.3,10.2,18.9],col=LIMED,out=.2);cornice(p,20,18,h,col=LIMED);parapet(p,20.6,18.6,0,h,0,1.,.4,LIMED);green(p,11,10,-3,h,2.5,5,8);bulk(p,5.5,h,-4,4,4,3.,LIMED);ac(p,-7.5,h,-6.5,2);vents(p,[(8,3),(8,6),(2,-7)],h)
    for x in(-7.2,-3.2):p.box(.16,2.6,.16,(x,h+1.5,5.6),col='#8a6a48',bev=0,sub=0);p.box(.16,2.6,.16,(x,h+1.5,.2),col='#8a6a48',bev=0,sub=0)
    for k in range(7):p.box(4.6,.12,.14,(-5.2,h+2.85,.1+k*.93),col='#8a6a48',bev=0,sub=0)
@prop
def loft(p): # cast-iron loft building with a water tower. 24 x 24
    h=26.;mass(p,24,h,24,col=BR3);panes(p,24,24,4.8,4.15,5,7,7,2.5,3.1);f=12.
    for i in range(8):p.box(.55,h-4.4,.5,(-12+24*i/7 if 0<i<7 else (-11.75 if i==0 else 11.75),(h+4.4)/2-.2,f+.12),col='#d9cfba',layer=CONC,bev=0,sub=0)
    for j in range(5):p.box(24.3,.5,.6,(0,4.6+4.15*j,f+.14),col='#d9cfba',layer=CONC,bev=0,sub=0)
    store(p,24,12.,4.4,4,2);p.box(25.2,.7,1.3,(0,h-.2,f+.4),col='#d9cfba',layer=CONC,bev=0,sub=0);p.box(24.6,.5,.9,(0,h-.8,f+.25),col='#c9bda6',layer=CONC,bev=0,sub=0);parapet(p,24,24,0,h,0,1.1,.4,BR3,BRICK);tank(p,-6.2,h,-5.,1.25);tank(p,-1.2,h,-7.4,1.);bulk(p,6.5,h,-6,5,4.4,3.4,BR3);ac(p,-7.,h,5.5,3);vents(p,[(2,8),(4,8),(9,4),(9,1)],h)
    for i in range(3):p.box(3.4,.9,2.6,(1.5+i*3.9,h+.45,2.4),(0,0,0),col=STEEL,bev=0,sub=0);p.sheet([(0+i*3.9,h+.95,3.6),(3.+i*3.9,h+.95,3.6),(3.+i*3.9,h+1.4,1.2),(0+i*3.9,h+1.4,1.2)],col=PANE,rough=.1,emit=.7)
    escape(p,0,f+.3,9.0,4,4.15,4.6)
@prop
def beaux(p): # eight floors of stone with a mansard roof in old copper. 22 x 22
    h=25.;mass(p,22,h,22,col='#d9cdb4',layer=CONC);mass(p,22.4,5.,22.4,col='#b9ad95',layer=CONC);store(p,22,11.2,4.4,3,4);panes(p,22,22,5.2,3.25,6,6,6,1.35,2.15);bands(p,22,22,[5.1,11.6,21.5],out=.25,col='#c6b99d');cornice(p,22,22,h,out=.9,h=.7,col='#c6b99d')
    for i in range(7):
        for s in range(4):
            with at(p,0,0,0,s*pi/2):p.box(.4,h-6.4,.22,(-10.8+21.6*i/6,(h+5.)/2,11.08),col='#c6b99d',layer=CONC,bev=0,sub=0)
    a,b=11.1,8.7;y0,y1=h+.3,h+4.4
    for s in range(4):
        with at(p,0,0,0,s*pi/2):
            p.sheet([(-a,y0,a),(a,y0,a),(b,y1,b),(-b,y1,b)],col=COPPER,layer=ROOF,rough=.8)
            for i in range(3):x=-6+6*i;p.box(1.7,2.5,1.5,(x,y0+1.5,a-.9),col='#c6b99d',layer=CONC,bev=0,sub=0);p.box(1.1,1.7,.06,(x,y0+1.5,a-.13),col=PANE,emit=.8,rough=.14,bev=0,sub=0);p.cyl(.95,.95,1.5,(x,y0+2.75,a-.9),(pi/2,0,0),seg=10,col=COPPER,rough=.8)
    p.box(2*b,.4,2*b,(0,y1+.1,0),col='#c6b99d',layer=CONC,bev=0,sub=0,top=CONC,tcol=GRAV);parapet(p,2*b,2*b,0,y1+.3,0,.5,.3,'#c6b99d');bulk(p,3.,y1+.3,-3,4,4,2.6,'#a89a80');ac(p,-5.5,y1+.3,3.,3);vents(p,[(5,5),(-4,-5)],y1+.3)
    for sx in(-1,1):chimney(p,sx*7.4,y1-.6,-7.4,2.8,1.1,.9,'#a89a80')
@prop
def prewar(p): # fifteen floors stepping back to terraces and a penthouse. 26 x 26
    mass(p,26,31,26,col=BR2);mass(p,26.4,6.4,26.4,col=LIME,layer=CONC);store(p,26,13.2,4.4,4,6);panes(p,26,26,6.6,3.05,8,7,7,1.3,1.85);bands(p,26,26,[6.5,12.8,30.6],out=.22);parapet(p,26,26,0,31,0,1.,.4,LIME)
    mass(p,20,9.2,20,0,31,-1,BR2);panes(p,20,20,31.,3.05,3,5,5,1.3,1.85,0,-1);parapet(p,20,20,0,40.2,-1,.9,.4,LIME);bands(p,20,20,[40.],0,-1,.2)
    mass(p,13,6.6,13,0,40.2,-2,BR2);panes(p,13,13,40.4,3.05,2,3,3,1.5,1.9,0,-2);parapet(p,13,13,0,46.8,-2,.8,.35,LIME);tank(p,0,46.8,-2.4,1.25);ac(p,-4,46.8,2,1);ac(p,3.4,46.8,2.2,1)
    for x,z,w,d,y,s in((-7.,10.6,10,2.6,31,2),(7.6,10.6,7,2.6,31,3),(11.3,-2,2.6,14,31,4),(-8.1,-2,2.4,10,40.2,5),(8.1,-2,2.4,10,40.2,6)):green(p,w,d,x,y,z,s,6,False)
    p.box(5.,.3,2.6,(0,4.9,14.3),col='#23412f',bev=.05,sub=0);[p.rod((s*2.3,0,15.4),(s*2.3,4.8,15.4),.06,seg=6,col=BRASS,metal=.8,rough=.3) for s in(-1,1)]
@prop
def theatre(p): # an old picture palace: curved marquee with rows of bulbs and a tall sign. 26 x 26
    h=15.;mass(p,26,h,26,col=BR4);mass(p,14,h+3.4,3.,0,0,12.2,'#d8cbaf',CONC,tcol=GRAV);p.extrude([(-7.4,0),(7.4,0),(7.4,.8),(4.6,1.1),(2.4,2.6),(-2.4,2.6),(-4.6,1.1),(-7.4,.8)],3.4,(0,h+3.2,12.2),col='#c6b892',layer=CONC)
    for x in(-4.2,0,4.2):p.box(2.,7.4,.08,(x,11.2,13.74),col=PANE,emit=1.,rough=.14,bev=0,sub=0);p.cyl(1.,1.,.08,(x,14.9,13.74),(pi/2,0,0),seg=14,col=PANE,emit=1.,rough=.14)
    for x in(-6.4,-2.1,2.1,6.4):p.box(.7,12,.4,(x,10.6,13.8),col='#e6dabd',layer=CONC,bev=0,sub=0)
    P=[(-9,0),(9,0),(9,2.6),(6,4.4),(0,5.2),(-6,4.4),(-9,2.6)];p.extrude([(a,-b) for a,b in P][::-1],1.5,(0,5.1,13.7),(-pi/2,0,0),col='#7a2a28',rough=.5)
    for a,b in zip(P[2:],P[3:]+[P[1]]):
        for k in range(7):
            t=(k+.5)/7;x=a[0]+(b[0]-a[0])*t;z=13.7+a[1]+(b[1]-a[1])*t
            for y in(4.5,5.7):p.sph(.14,(x,y,z+.05),seg=5,ring=4,col='#ffdf9e',emit=1.)
    p.box(9.,.9,.1,(0,5.1,18.84),col='#fff4d8',emit=.8,bev=0,sub=0);p.box(.9,9.5,2.1,(10.6,11.4,14.2),col='#7a2a28',rough=.5,bev=.05,sub=0)
    for k in range(9):
        for s in(-1,1):p.sph(.16,(10.6+s*.5,7.2+k*1.05,15.2),seg=5,ring=4,col='#ffdf9e',emit=1.)
    p.box(14,3.3,.1,(0,1.75,13.72),col=PANE,emit=1.,rough=.12,bev=0,sub=0);parapet(p,26,26,0,h,0,.9,.4,LIME);[p.box(24.8,.5,1.,(0,h+.2,-10+i*5.),col=GREYC,layer=CONC,bev=0,sub=0) for i in range(4)];ac(p,-9,h,-7,3);bulk(p,7.,h,-7,5,4,3.,BR4);cornice(p,26,23,h,0,-1.5,.3,.4)
@prop
def shops(p): # a single row of little shops. 28 x 12
    h=5.2;mass(p,28,h,12,col=BR5,tcol=TAR_);store(p,28,6.,4.,5,9);p.box(28.5,.5,.8,(0,h-.1,6.1),col=LIME,layer=CONC,bev=0,sub=0);parapet(p,28,12,0,h,0,.8,.3,BR5,BRICK);ac(p,-9,h,-1,2);ac(p,7,h,-2,1);vents(p,[(-3,1),(0,-2),(3,2),(11,0)],h);p.sheet([(-1.5,h+1.1,1.),(1.5,h+1.1,1.),(1.5,h+1.1,-2.),(-1.5,h+1.1,-2.)],col=PANE,rough=.1,emit=.6);p.box(3.2,1.,3.2,(0,h+.5,-.5),col=STEEL,bev=0,sub=0);p.box(4.4,2.2,.3,(9,h+2.,5.),col='#22282c',bev=.03,sub=0);p.box(4.1,1.9,.06,(9,h+2.,5.18),col='#c9503a',emit=.7,bev=0,sub=0);[p.box(.15,1.2,.15,(9+s*1.6,h+.5,5.),col=STEEL,bev=0,sub=0) for s in(-1,1)]
@prop
def ware(p): # brick warehouse with a sawtooth roof. 30 x 24
    h=8.;mass(p,30,h,24,col=BR5,tcol=TAR_);panes(p,30,24,2.6,4.4,1,6,5,3.1,2.9,sides=(0,1,2,3))
    for i in range(5):
        z=9.6-i*4.8;p.sheet([(-15,h,z+2.4),(15,h,z+2.4),(15,h+2.6,z-2.),(-15,h+2.6,z-2.)],col='#6a6a66',layer=ROOF);p.sheet([(15,h,z-2.3),(-15,h,z-2.3),(-15,h+2.6,z-2.),(15,h+2.6,z-2.)],col=PANE,rough=.12,emit=.8)
        for s in(-1,1):q=[(s*15,h,z+2.4),(s*15,h,z-2.3),(s*15,h+2.6,z-2.)];p.sheet(q if s>0 else q[::-1],col=BR5,layer=BRICK)
    for x in(-9,9):p.box(4.2,4.4,.2,(x,2.2,12.06),col='#5a6a62',rough=.6,bev=0,sub=0);[p.box(4.2,.06,.24,(x,.5+k*.55,12.08),col='#48554f',bev=0,sub=0) for k in range(7)]
    chimney(p,12.6,0,-9.6,17,1.7,1.7,BR5);p.box(30.3,.4,.5,(0,h,12.1),col=LIME,layer=CONC,bev=0,sub=0)
@prop
def church(p): # stone church with a tall steeple. 16 x 32
    wall_='#a89c86';mass(p,11,9.5,24,0,0,-3,wall_,CONC)
    with at(p,0,9.5,-3,pi/2):gable(p,24,11,0,7.2,.5,'#4b5654',endcol=wall_,endlayer=CONC,vent=False)
    for s in(-1,1):
        mass(p,2.6,5.2,22,s*6.6,0,-3,wall_,CONC);p.sheet([(s*8,5.1,8) if s>0 else (-8,5.1,-14),(s*8,5.1,-14) if s>0 else (-8,5.1,8),(s*5.4,7.2,-14) if s>0 else (-5.4,7.2,8),(s*5.4,7.2,8) if s>0 else (-5.4,7.2,-14)],col='#4b5654',layer=ROOF)
        for i in range(5):
            with at(p,s*7.92,0,5.4-i*4.2,s*pi/2):window(p,0,1.2,0,1.1,2.4,0,2,3,None,'#c6bba4',.9,True,True)
            p.box(.7,5.6,.8,(s*8.1,2.8,7.5-i*4.2),col='#978b75',layer=CONC,bev=0,sub=0)
    mass(p,6.4,19,6.4,0,0,10.6,wall_,CONC);bands(p,6.4,6.4,[9.4,13.4,19.],0,10.6,.25,.4,'#c6bba4');door(p,0,0,13.84,2.2,3.,0,'#5a2f24','#c6bba4',False,True);p.cyl(1.25,1.25,.1,(0,11.3,13.84),(pi/2,0,0),seg=18,col=PANE,emit=.9,rough=.14)
    for s in range(4):
        with at(p,0,0,10.6,s*pi/2):p.box(1.7,3.6,.1,(0,16.2,3.22),col='#2a2a26',bev=0,sub=0);[p.box(1.8,.14,.16,(0,14.8+k*.7,3.25),col='#c6bba4',bev=0,sub=0) for k in range(5)]
    p.lathe([(4.3,0),(3.1,1.2),(1.3,9),(.12,17.),(0,17.)],8,(0,19.2,10.6),(0,pi/8,0),col='#5d7f78',layer=ROOF,smooth=False)
    for a in range(4):p.lathe([(.5,0),(.46,1.6),(0,3.4)],6,(math.cos(a*pi/2+.785)*4.1,19.2,10.6+math.sin(a*pi/2+.785)*4.1),col='#c6bba4')
    p.box(.16,2.2,.16,(0,37.,10.6),col=BRASS,metal=.9,rough=.3,bev=0,sub=0);p.box(1.1,.16,.16,(0,37.3,10.6),col=BRASS,metal=.9,rough=.3,bev=0,sub=0)
# ---------- towers
@prop
def deco(p): # limestone tower with setbacks, piers and a lit crown. 30 x 30, 104 m
    C='#cdbf9f';S=[(30,30,0,20),(25,25,20,38),(19.5,19.5,58,26),(13,13,84,10)]
    for i,(w,d,y,h) in enumerate(S):
        mass(p,w,h,d,0,y,0,C,CONC,7.);n=[7,6,5,3][i];panes(p,w,d,y+(5. if i==0 else .6),3.6,int((h-(5.4 if i==0 else 1.))/3.6),n,n,w/n*.46,2.3)
        for s in range(4):
            with at(p,0,0,0,s*pi/2):[p.box(w/n*.26,h+(1.4 if k%2==0 else .5),.5,(-w/2+w*k/n if 0<k<n else (-w/2+.4 if k==0 else w/2-.4),y+h/2+.5,w/2+.1),col='#ddd0b2',layer=CONC,bev=0,sub=0) for k in range(n+1)]
        parapet(p,w,d,0,y+h,0,.9,.5,'#ddd0b2')
    for s in range(4):
        with at(p,0,0,0,s*pi/2):
            p.box(6.,7.5,.3,(0,4.2,15.2),col='#8a744a',metal=.5,rough=.4,bev=0,sub=0);p.box(4.6,6.4,.1,(0,3.6,15.4),col=PANE,emit=1.,rough=.12,bev=0,sub=0)
            for k in range(3):p.box(2.6-k*.8,1.6,.2,(0,95.4+k*1.8,5.+(-k*.9)),col='#ffe2b0',emit=.8,bev=0,sub=0)
    for k,(w,h) in enumerate(((10.4,2.4),(7.6,2.4),(4.8,2.6))):p.box(w,h,w,(0,94+1.2+k*2.4,0),col='#8fa79a',rough=.5,metal=.4,bev=0,sub=0)
    p.lathe([(1.3,0),(.9,2.),(.5,3.),(.14,9.),(0,13.)],8,(0,101.6,0),col='#c9ccc6',metal=.7,rough=.3)
    for x,z in((11.6,0),(-11.6,2),(0,11.6)):ac(p,x-1,20+38,z,1)
    store(p,30,15.,4.6,5,12)
@prop
def glass(p): # blue glass tower with a sloped top. 28 x 28, 110 m
    H=100.;mass(p,28,H,28,col='#8fa0a8',layer=PAINT,sub=8.,tcol=GRAV);panes(p,28,28,6.5,3.75,24,7,7,3.55,3.25,col=CURT,rough=.06,emit=.55,off=.05);mass(p,20,6.2,20,0,0,0,'#2a2f33',PAINT)
    for s in range(4):
        with at(p,0,0,0,s*pi/2):p.box(26.,5.,.1,(0,3.2,14.06),col=PANE,emit=1.,rough=.1,bev=0,sub=0);[p.box(.35,H-6,.35,(-14+.18 if k==0 else 14-.18 if k==7 else -14+4*k,H/2+3,14.14),col='#c9d0d2',metal=.5,rough=.35,bev=0,sub=0) for k in range(8)]
    p.box(29,.6,29,(0,6.3,0),col='#c9d0d2',metal=.5,rough=.35,bev=0,sub=0)
    for s in(-1,1):p.sheet([(s*14,H,14),(s*14,H,-14),(s*14,H+12,-14)] if s>0 else [(-14,H,-14),(-14,H,14),(-14,H+12,-14)],col=CURT,rough=.06,emit=.5,double=True)
    p.sheet([(14,H,-14),(-14,H,-14),(-14,H+12,-14),(14,H+12,-14)],col=CURT,rough=.06,emit=.5,double=True);p.sheet([(-14,H+.05,14),(14,H+.05,14),(14,H+12,-14),(-14,H+12,-14)],col='#20343e',rough=.05,emit=.0)
    for k in range(1,7):t=k/7;p.box(28.2,.18,.18,(0,H+12*t+.06,14-28*t),col='#c9d0d2',metal=.5,rough=.35,bev=0,sub=0)
    for k in range(8):p.rod((-14+4*k,H+.1,14),(-14+4*k,H+12.1,-14),.12,seg=4,col='#c9d0d2',metal=.5,rough=.35)
@prop
def slab(p): # a sixties office slab on a podium. 38 x 18, 62 m
    mass(p,38,5.5,24,0,0,1,'#6f7377',CONC);store(p,38,13.,4.6,6,15);parapet(p,38,24,0,5.5,1,.7,.3,'#8b8f92');mass(p,36,56,15,0,5.5,-2,'#b9b6ac',CONC,7.);panes(p,36,15,6.2,3.65,15,12,5,2.1,2.35,0,-2,col=CURT,emit=.7)
    for s in(0,2):
        with at(p,0,0,-2,s*pi/2):[p.box(.34,55,.5,(-18+3*k,33.6,7.66),col='#d3cfc3',layer=CONC,bev=0,sub=0) for k in range(13)]
    parapet(p,36,15,0,61.5,-2,1.,.4,'#d3cfc3');p.box(14,3.6,8,(0,63.3,-2.5),col='#8b8f92',layer=CONC,bev=0,sub=0);ac(p,-13,61.5,-2,2);ac(p,10,61.5,-3,3);p.rod((4,65,-2),(4,77,-2),.12,seg=5,col='#c9503a');green(p,26,5,2,5.5,10.,8,9,False)
@prop
def homes_(p): # apartment tower with planted balconies. 26 x 26, 74 m
    r=np.random.default_rng(8);H=70.;mass(p,23,H,23,col='#e4ddcd',layer=CONC,sub=7.);panes(p,23,23,5.,3.25,20,5,5,2.9,2.3,col=PANE);store(p,23,11.5,4.3,3,16)
    for j in range(20):
        y=5.+3.25*j
        for s in range(4):
            k=(j+s)%3
            with at(p,0,0,0,s*pi/2):
                x=-7.2+7.2*k;p.box(7.4,.24,2.3,(x,y+.12,12.5),col='#f1ecdf',layer=CONC,bev=0,sub=0);p.box(7.4,.95,.06,(x,y+.72,13.6),col='#9fb8b4',rough=.1,metal=.2,bev=0,sub=0)
                if (j*3+s)%2==0:q=x+r.uniform(-2.4,2.4);p.box(1.7,.5,.6,(q,y+.5,13.1),col='#8a6a48',bev=0,sub=0);p.sph(.72,(q,y+1.15,13.1),seg=6,ring=4,col=[LEAF,LEAF2][j%2],layer=HEDGE,sc=(1.3,.8,.7))
    parapet(p,23,23,0,H,0,1.,.35,'#f1ecdf');green(p,13,17,-3.5,H,0,10,11);p.box(5.,.3,9.5,(7.6,H+.3,1.),col='#e9e4d4',layer=CONC,bev=0,sub=0);p.box(4.2,.06,8.6,(7.6,H+.47,1.),col='#3fa3b4',rough=.07,bev=0,sub=0);bulk(p,7.4,H,-7.6,5,4,3.2,'#d3cbb8')
@prop
def pencil(p): # a very thin, very tall one. 18 x 18, 128 m
    H=120.;mass(p,16.5,H,16.5,col='#3f464b',layer=PAINT,sub=8.);panes(p,16.5,16.5,5.5,4.1,27,3,3,4.5,3.4,col=CURT,rough=.06,emit=.6,off=.05)
    for s in range(4):
        with at(p,0,0,0,s*pi/2):[p.box(.7,H+3,.7,(x,H/2+1.5,8.35),col='#c7b28a',metal=.55,rough=.35,bev=0,sub=0) for x in(-8.0,-2.75,2.75,8.0)];[p.box(16.5,.7,.6,(0,y,8.35),col='#c7b28a',metal=.55,rough=.35,bev=0,sub=0) for y in(5.2,38.,71.,104.,H+2.8)]
    p.box(9,4,9,(0,H+2.,0),col='#565d62',bev=0,sub=0);ac(p,-1,H+4,0,1);p.rod((2,H+4,2),(2,H+12,2),.1,seg=5,col='#c9503a');p.sph(.3,(2,H+12.2,2),seg=6,ring=4,col='#ff5a3a',emit=1.)
@prop
def office(p): # broad modern offices with a green roof. 34 x 28, 42 m
    H=38.;mass(p,34,H,28,col='#8d5a44',layer=BRICK,sub=7.);panes(p,34,28,5.6,4.,8,6,5,4.9,2.8,col=CURT,rough=.08,emit=.75);bands(p,34,28,[5.3+4.*k for k in range(9)],out=.10,h=.3,col='#6b4536');store(p,34,14.,4.6,5,19);parapet(p,34,28,0,H,0,1.1,.4,'#6b4536');green(p,18,20,-6,H,1,13,14);mass(p,10,4.2,12,10,H,-3,'#5d6468',PAINT);ac(p,7.2,H+4.2,-5,2);ac(p,7.2,H+4.2,-1,2)
    for k in range(6):p.box(1.9,.08,3.4,(12.4-0*k,H+.9,-12+k*0),col='#1c2a3a',rough=.15,bev=0,sub=0) if k==0 else None
    for i in range(3):
        for j in range(2):p.box(2.6,.08,1.7,(5.8+i*3.2,H+1.05,7+j*2.6),(-.28,0,0),col='#16243a',rough=.12,bev=0,sub=0);p.rod((5.8+i*3.2,H,6.6+j*2.6),(5.8+i*3.2,H+1.2,6.6+j*2.6),.05,seg=4,col=STEEL)
# ---------- the railway: brick arches, and the trains that run over them
@prop
def viaduct(p): # one arch, 12 m long along x, 9 m deep; rails at 7.1
    from math import cos,sin
    R=4.4;Y=2.0;out=[(-6,0),(-R,0),(-R,Y)]+[(-R*cos(a),Y+R*.86*sin(a)) for a in np.linspace(0,pi,13)[1:-1]]+[(R,Y),(R,0),(6,0),(6,6.9),(-6,6.9)]
    p.extrude(out[::-1] if sum(out[i][0]*out[(i+1)%len(out)][1]-out[(i+1)%len(out)][0]*out[i][1] for i in range(len(out)))<0 else out,8.6,(0,0,0),col=BR2,layer=BRICK)
    for s in(-1,1):p.box(12,.5,.5,(0,6.7,s*4.45),col=LIME,layer=CONC,bev=0,sub=0);p.box(12,1.,.35,(0,7.4,s*4.35),col=BR2,layer=BRICK,bev=0,sub=3.);p.box(12,.18,.55,(0,7.95,s*4.35),col=LIME,layer=CONC,bev=0,sub=0);p.box(1.3,6.6,.3,(-6+.65,3.3,s*4.4),col=BR1,layer=BRICK,bev=0,sub=0)
    p.box(12,.3,7.9,(0,6.95,0),col='#6a645a',layer=CONC,bev=0,sub=0)
    for z in(-2.9,-1.5,1.5,2.9):p.box(12,.16,.12,(0,7.24,z),col='#a89a8c',metal=.7,rough=.3,bev=0,sub=0)
    for i in range(10):
        for z in(-2.2,2.2):p.box(.3,.1,2.3,(-5.4+i*1.2,7.12,z),col='#4a3a2e',bev=0,sub=0)
@prop(air=True)
def train(p): # one carriage, 17 m, drives towards +z; wheels on y 0
    p.box(2.8,2.5,16.6,(0,2.15,0),col='#c9ced0',metal=.55,rough=.35,bev=.18,sub=0);p.box(2.7,.35,16.4,(0,3.5,0),col='#8f979b',metal=.5,rough=.4,bev=.14,sub=0);p.box(2.3,.7,15.4,(0,.6,0),col='#2a2f33',bev=0,sub=0);p.box(2.84,.34,16.3,(0,1.35,0),col='#b04a2c',rough=.5,bev=0,sub=0)
    for s in(-1,1):
        for i in range(8):p.box(.05,1.,1.35 if i not in(2,5) else .7,(s*1.41,2.55,-7.+i*2.),col=PANE,emit=1.,rough=.12,bev=0,sub=0)
        for z in(-3.,3.):p.box(.06,2.,1.3,(s*1.41,2.05,z+.0),col='#a9b0b3',metal=.5,rough=.4,bev=0,sub=0)
        p.box(.6,.25,.05,(s*.9,1.1,8.32),col='#fff6dc',emit=1.,bev=0,sub=0);p.box(.4,.2,.05,(s*.9,1.1,-8.32),col='#d23a2a',emit=1.,bev=0,sub=0)
    for z in(-1,1):p.box(1.7,1.,.05,(0,2.6,z*8.32),col=PANE,rough=.1,emit=.6,bev=0,sub=0)
    for i in range(3):p.box(1.5,.3,2.2,(0,3.8,-5+i*5),col='#a9b0b3',metal=.3,rough=.5,bev=.05,sub=0)
# ---------- on the pavement
@prop
def stlamp(p): # cast-iron street lamp with two lanterns
    p.lathe([(.26,0),(.26,.2),(.14,.5),(.11,.9),(.075,1.1),(.065,5.1),(.10,5.2),(.04,5.5)],9,col=IRON,rough=.45,metal=.4)
    for s in(-1,1):p.tube([(0,4.9,0),(s*.4,5.35,0),(s*.85,5.2,0)],.03,5,col=IRON);p.lathe([(.10,0),(.20,.1),(.16,.46),(.05,.56)],8,(s*.85,4.6,0),col='#ffe7bd',emit=1.);p.lathe([(.24,0),(.1,.14),(0,.18)],8,(s*.85,5.12,0),col=IRON)
@prop
def signal(p): # traffic lights on a mast arm reaching out along +x
    p.cyl(.07,.11,5.6,(0,2.8,0),seg=8,col='#2a2f31');p.tube([(0,5.3,0),(1.8,5.55,0),(4.4,5.6,0)],.055,6,col='#2a2f31')
    for x in(2.6,4.3):p.box(.34,.95,.3,(x,5.1,0),col='#d6a52c',bev=.03,sub=0);[p.cyl(.10,.10,.03,(x,5.4-k*.28,.16),(pi/2,0,0),seg=8,col=c,emit=1.) for k,c in enumerate(('#e04a34','#3a2f16','#1e3a26'))]
    p.box(.3,.5,.14,(0,2.6,.14),col='#2a2f31',bev=0,sub=0);p.box(.2,.2,.02,(0,2.7,.22),col='#ffb45a',emit=1.,bev=0,sub=0)
@prop
def hydrant(p):p.lathe([(.16,0),(.16,.06),(.11,.1),(.11,.55),(.15,.6),(.1,.74),(.03,.82)],9,col='#b8402c',rough=.5);p.cyl(.05,.05,.38,(0,.42,0),(0,0,pi/2),seg=7,col='#b8402c',rough=.5)
@prop
def mailbox(p):p.box(.55,.9,.5,(0,.65,0),col='#1f3a66',rough=.45,bev=.03,sub=0);p.cyl(.25,.25,.55,(0,1.1,0),(0,0,pi/2),seg=12,col='#1f3a66',rough=.45);[p.box(.06,.25,.06,(sx*.22,.12,sz*.2),col=IRON,bev=0,sub=0) for sx in(-1,1) for sz in(-1,1)];p.box(.34,.05,.03,(0,1.05,.27),col='#dfe4ea',bev=0,sub=0)
@prop
def kiosk_(p): # a newsstand
    p.box(3.,2.3,1.5,(0,1.2,-.2),col='#23412f',rough=.6,bev=.03,sub=0);p.box(2.6,1.2,.05,(0,1.5,.56),col='#2a221a',bev=0,sub=0);p.box(2.9,.1,.7,(0,.85,.8),col=WOOD,layer=TIMBER,bev=.01,sub=0);p.box(3.5,.14,2.5,(0,2.45,.1),col='#1a3326',bev=.03,sub=0);p.box(2.5,.34,.05,(0,2.18,.6),col='#fff0cf',emit=.9,bev=0,sub=0)
    r=np.random.default_rng(2);[p.box(.24,.32,.03,(-1.15+.29*i,1.15+.42*j,.6),(-.2,0,0),col=['#c9503a','#e0b23f','#3e7fd0','#f4f1e6','#7a5a8a'][int(r.integers(5))],bev=0,sub=0) for i in range(9) for j in range(2)]
@prop
def shelter(p): # bus stop
    p.box(4.2,.08,1.5,(0,2.5,-.2),col='#2a2f33',bev=.02,sub=0);[p.box(.08,2.5,.08,(sx*2.,1.25,-.85),col='#2a2f33',bev=0,sub=0) for sx in(-1,0,1)];p.box(4.,1.9,.03,(0,1.35,-.85),col='#a9c4c4',rough=.06,metal=.2,bev=0,sub=0);p.box(.12,2.,1.2,(2.,1.3,-.2),col='#1a1f22',bev=0,sub=0);[p.box(.02,1.7,1.,(2.+s*.07,1.35,-.2),col='#e9c36a',emit=.8,bev=0,sub=0) for s in(-1,1)];p.box(2.6,.06,.4,(-.4,.5,-.5),col=WOOD,bev=.01,sub=0);[p.box(.06,.5,.3,(x,.25,-.5),col=IRON,bev=0,sub=0) for x in(-1.5,.7)]
@prop
def ironfence(p): # brick pier and 6 m of iron railings along x, pier at the left
    p.box(.62,2.2,.62,(-3,1.1,0),col=BR1,layer=BRICK,bev=0,sub=0);p.box(.8,.16,.8,(-3,2.27,0),col=LIME,layer=CONC,bev=0,sub=0);p.sph(.2,(-3,2.5,0),seg=8,ring=5,col=LIME,layer=CONC);p.box(5.4,.45,.36,(0,.22,0),col=BR1,layer=BRICK,bev=0,sub=0)
    for y in(.62,1.72):p.box(5.4,.05,.05,(0,y,0),col=IRON,bev=0,sub=0)
    for i in range(14):p.box(.035,1.5,.035,(-2.5+i*.385,1.2,0),col=IRON,bev=0,sub=0)
@prop
def planter(p):p.box(1.9,.55,1.9,(0,.27,0),col='#8f8a80',layer=CONC,bev=.03,sub=0);p.box(1.6,.1,1.6,(0,.55,0),col='#4f8738',layer=TURF,bev=0,sub=0)
# ---------- on the road. Everything drives towards +z
@prop
def taxi(p):
    car(p,4.7,1.85,1.48,'#e9a91c',(-1.8,1.,-1.1,.25));p.box(.72,.2,.28,(0,1.62,-.4),col='#fff4d8',emit=.9,bev=.03,sub=0);[p.box(.02,.14,2.6,(s*.935,.82,-.1),col='#1a1c1d',bev=0,sub=0) for s in(-1,1)]
@prop
def bus(p): # city bus, 11 m
    p.box(2.5,2.5,11.,(0,1.75,0),col='#e9e6dc',rough=.35,bev=.14,sub=0);p.box(2.54,.5,10.8,(0,.9,0),col='#22466e',rough=.4,bev=0,sub=0);p.box(2.56,1.05,9.9,(0,2.15,.2),col=PANE,rough=.1,emit=.85,bev=0,sub=0);p.box(2.2,1.3,.06,(0,2.,5.5),col=PANE,rough=.1,emit=.5,bev=0,sub=0);p.box(1.6,.3,.06,(0,2.82,5.52),col='#ffb648',emit=1.,bev=0,sub=0);[p.box(1.5,.25,2.2,(0,3.1,z),col='#c9ccc6',bev=.05,sub=0) for z in(-3,1.5)];[p.box(.04,1.9,1.1,(1.27,1.55,z),col='#2c3236',rough=.3,bev=0,sub=0) for z in(4.,-.6)]
    for s in(-1,1):[wheel(p,s*1.12,.46,z,.46,.3,'#9aa0a2') for z in(3.3,-3.3)];p.box(.4,.2,.05,(s*.85,.85,5.52),col='#fff6dc',emit=.5,bev=0,sub=0);p.box(.3,.25,.05,(s*.95,1.,-5.52),col='#b52a22',emit=.5,bev=0,sub=0)
@prop
def van(p): # delivery van
    p.box(2.,1.9,3.9,(0,1.5,-.7),col='#f1ede2',rough=.4,bev=.08,sub=0);p.box(1.95,1.05,1.3,(0,1.,1.8),col='#f1ede2',rough=.4,bev=.12,sub=0);p.sheet([(-.9,1.5,2.1),(.9,1.5,2.1),(.85,2.35,1.3),(-.85,2.35,1.3)],col=PANE,rough=.08);p.box(2.03,.5,1.,(0,1.95,1.05),col=PANE,rough=.08,bev=0,sub=0);p.box(2.03,.5,2.8,(0,1.35,-.9),col='#b5482f',rough=.5,bev=0,sub=0)
    for s in(-1,1):[wheel(p,s*.9,.36,z,.36,.24,'#c9ccce') for z in(1.5,-1.8)];p.box(.3,.2,.05,(s*.7,1.05,2.46),col='#fff6dc',emit=.4,bev=0,sub=0);p.box(.16,.4,.05,(s*.9,1.1,-2.66),col='#b52a22',emit=.4,bev=0,sub=0)
@prop
def bike(p): # a courier's bicycle, leaning on its stand
    for z in(-.55,.55):p.tube([(0,.34+math.cos(a)*.33,z+math.sin(a)*.33) for a in np.linspace(0,2*pi,13)[:-1]],.025,4,closed=True,col=RUB)
    for a,b in(((0,.34,-.55),(0,.85,-.2)),((0,.85,-.2),(0,.8,.4)),((0,.34,.0),(0,.85,-.2)),((0,.34,0),(0,.8,.4)),((0,.34,-.55),(0,.34,0)),((0,.34,.55),(0,1.0,.38))):p.rod(a,b,.025,seg=5,col='#b5482f')
    p.box(.5,.03,.05,(0,1.02,.36),col=IRON,bev=0,sub=0);p.box(.14,.06,.26,(0,.92,-.24),col=RUB,bev=.02,sub=0);p.box(.5,.45,.42,(0,1.,-.6),col='#2a7a5a',bev=.03,sub=0)
