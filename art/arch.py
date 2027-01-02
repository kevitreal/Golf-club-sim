# Building parts shared by the club models: frames, windows, doors, roofs, columns, railings, awnings, planting.
from kit import *
from contextlib import contextmanager
pi=math.pi
CREAM='#efe6cf';WHITE='#f8f5ec';GREEN='#1d4a35';DEEP='#12352a';MOSS='#3f6b4c';SLATE='#4b5654';GROOF='#3c5a4b';BRK='#8a4738';BRASS='#c29a52';OX='#7a2a28';WOOD='#9a6f4a';DARK='#4f3828';NAVY='#22324e';STONE='#d8ccb2';IRON='#1f2523';GLASS='#0e1518';WARM='#ffe2b0';LEAF='#3d6a34';LEAF2='#527f3d';GREY='#a9a49a';RUB='#1a1c1d'
def rgb(h):return tuple(int(h[i:i+2],16) for i in(1,3,5))
def tint(h,k):return '#%02x%02x%02x'%tuple(max(0,min(255,int(c*k))) for c in rgb(h))
def blend(a,b,t):return '#%02x%02x%02x'%tuple(int(x*(1-t)+y*t) for x,y in zip(rgb(a),rgb(b)))
@contextmanager
def at(p,x=0,y=0,z=0,ry=0.):
    M,o=p.M,p.off;p.off=o+M@np.array((x,y,z),float);p.M=M@rotm((0,ry,0));yield p;p.M,p.off=M,o
def wall(p,w,h,x,y,z,ry=0,col=CREAM,layer=SIDING,t=.18,**k):
    """wall facing +z in its own frame, base at y"""
    with at(p,x,y,z,ry):p.box(w,h,t,(0,h/2,-t/2),col=col,layer=layer,bev=0,sub=1.5,rough=k.get('rough',1.))
def window(p,x,y,z,w=1.1,h=1.5,ry=0,cols=2,rows=3,shut=None,trim=WHITE,lit=.45,sill=True,arch=False):
    """x,y,z is the bottom centre on the wall face"""
    with at(p,x,y,z,ry):
        p.box(w,h,.05,(0,h/2,.0),col=GLASS,rough=.16,emit=lit,bev=0,sub=0)
        f=.09
        for sx in(-1,1):p.box(f,h+2*f,.12,(sx*(w/2+f/2),h/2,.02),col=trim,bev=0,sub=0)
        p.box(w+2*f,f*1.3,.14,(0,h+f*.65,.025),col=trim,bev=0,sub=0)
        if sill:p.box(w+4*f,f,.20,(0,-f/2,.05),col=trim,bev=0,sub=0)
        for i in range(1,cols):p.box(.035,h,.03,(-w/2+w*i/cols,h/2,.035),col=trim,bev=0,sub=0)
        for i in range(1,rows):p.box(w,.035,.03,(0,h*i/rows,.035),col=trim,bev=0,sub=0)
        if arch:
            pts=[(math.cos(a)*(w/2+f),math.sin(a)*(w/2+f)*.55) for a in np.linspace(0,pi,9)];p.extrude(pts,.10,(0,h+f,.01),col=trim)
            pts=[(math.cos(a)*(w/2-.06),math.sin(a)*(w/2-.06)*.5) for a in np.linspace(0,pi,9)];p.extrude(pts,.12,(0,h+f+.05,.02),col=GLASS,rough=.16,emit=lit)
        if shut:
            for sx in(-1,1):
                p.box(w*.38,h+.12,.05,(sx*(w/2+f+w*.2),h/2,.03),col=shut,bev=0,sub=0)
                for r_ in(.27,.73):p.box(w*.28,h*.38,.02,(sx*(w/2+f+w*.2),h*r_,.06),col=tint(shut,1.25),bev=0,sub=0)
def door(p,x,y,z,w=1.6,h=2.3,ry=0,col=GREEN,trim=WHITE,glass=True,fan=True):
    with at(p,x,y,z,ry):
        n=2 if w>1.2 else 1;lw=w/n
        for i in range(n):
            cx=-w/2+lw*(i+.5);p.box(lw-.03,h,.07,(cx,h/2,.0),col=col,rough=.45,bev=0,sub=0)
            if glass:p.box(lw*.62,h*.52,.09,(cx,h*.64,.0),col=GLASS,rough=.15,emit=.5,bev=0,sub=0);p.box(.03,h*.52,.1,(cx,h*.64,.005),col=col,bev=0,sub=0);p.box(lw*.62,.03,.1,(cx,h*.64,.005),col=col,bev=0,sub=0)
            p.box(lw*.6,h*.2,.09,(cx,h*.19,.0),col=tint(col,1.25),bev=0,sub=0);p.sph(.035,(cx+(lw*.38 if i==0 else -lw*.38),h*.44,.07),seg=6,ring=4,col=BRASS,rough=.3,metal=.9)
        f=.13
        for sx in(-1,1):p.box(f,h+f,.16,(sx*(w/2+f/2),h/2+f/2,.02),col=trim,bev=0,sub=0)
        p.box(w+2*f+.1,f*1.3,.2,(0,h+f*.6,.03),col=trim,bev=0,sub=0)
        if fan:
            pts=[(math.cos(a)*(w/2+.06),math.sin(a)*(w/2+.06)*.6) for a in np.linspace(0,pi,11)];p.extrude(pts,.1,(0,h+f*1.3,.02),col=trim);pts=[(math.cos(a)*(w/2-.08),math.sin(a)*(w/2-.08)*.55) for a in np.linspace(0,pi,11)];p.extrude(pts,.12,(0,h+f*1.3+.03,.03),col=GLASS,rough=.15,emit=.6)
def slab(p,P,th,col,layer=ROOF,**k):
    """roof plane: P counter-clockwise from outside, first edge along the eave; th thickness"""
    P=np.array(P,float);n=np.cross(P[1]-P[0],P[2]-P[0]);n/=np.linalg.norm(n)
    # split along the slope so baked shade has somewhere to live
    m=len(P)
    if m==4:
        nu=max(1,int(np.linalg.norm(P[1]-P[0])/2.2));nv=max(1,int(np.linalg.norm(P[3]-P[0])/2.2))
        x=(P[1]-P[0])/np.linalg.norm(P[1]-P[0]);y=np.cross(n,x);V=[];U=[];F=[]
        for j in range(nv+1):
            for i in range(nu+1):
                a=P[0]+(P[1]-P[0])*i/nu;b=P[3]+(P[2]-P[3])*i/nu;q=a+(b-a)*j/nv;V.append(q);U.append(((q-P[0])@x,(q-P[0])@y))
        for j in range(nv):
            for i in range(nu):a=j*(nu+1)+i;F+=[(a,a+1,a+nu+2),(a,a+nu+2,a+nu+1)]
        t=TILE[layer];p.push(V,np.tile(n,(len(V),1)),np.array(U)/t,F,col,layer,k.get('rough',1.),k.get('metal',0.),0.,(0,0,0),(0,0,0))
    else:p.sheet(P,col=col,layer=layer,**k)
    B=P-n*th;p.sheet(B[::-1],col=WHITE)
    for i in range(m):
        a,b=P[i],P[(i+1)%m];p.sheet([a-n*th,b-n*th,b,a],col=k.get('edge',WHITE))
def gable(p,w,d,y,rise,over=.45,col=SLATE,th=.14,ridge=None,ends=True,endcol=CREAM,endlayer=SIDING,vent=True,**k):
    """ridge along x, centred on the origin; w along x, d along z"""
    W=w/2+over;D=d/2+over*.9;e=rise*(over*.9)/(d/2);y0=y-e
    slab(p,[(-W,y0,D),(W,y0,D),(W,y+rise,0),(-W,y+rise,0)],th,col,**k);slab(p,[(W,y0,-D),(-W,y0,-D),(-W,y+rise,0),(W,y+rise,0)],th,col,**k)
    p.box(2*W+.04,.10,.26,(0,y+rise+.03,0),col=ridge or tint(col if isinstance(col,str) else SLATE,.8),bev=.02,sub=0,rough=.8)
    if ends:
        for sx in(-1,1):
            tri=[(-d/2,0),(d/2,0),(0,rise-.02)]
            with at(p,sx*(w/2-.09),y-.02,0,pi/2*sx):
                p.extrude(tri,.18,(0,0,0),col=endcol,layer=endlayer)
                if vent and rise>1.1:p.cyl(.24,.24,.1,(0,rise*.42,.1),(pi/2,0,0),seg=14,col=GLASS,rough=.4,emit=.3);p.tube([(math.cos(a)*.27,rise*.42+math.sin(a)*.27,.13) for a in np.linspace(0,2*pi,15)[:-1]],.035,5,closed=True,col=WHITE)
                # bargeboards
                L=math.hypot(D,rise+e);an=math.atan2(rise+e,D)
                for s_ in(-1,1):p.box(L,.2,.06,(s_*D/2,(rise-e)/2-.02,over+.10),(0,0,-s_*an),col=WHITE,bev=0,sub=0)
def hip(p,w,d,y,rise,over=.5,col=SLATE,th=.14,**k):
    W=w/2+over;D=d/2+over;e=rise*over/(d/2);y0=y-e;r=max(0.,w/2-d/2);T=y+rise
    if r>.05:
        slab(p,[(-W,y0,D),(W,y0,D),(r,T,0),(-r,T,0)],th,col,**k);slab(p,[(W,y0,-D),(-W,y0,-D),(-r,T,0),(r,T,0)],th,col,**k);p.box(2*r+.3,.10,.26,(0,T+.02,0),col=tint(col,.8),bev=.02,sub=0)
    else:
        slab(p,[(-W,y0,D),(W,y0,D),(0,T,0)],th,col,**k);slab(p,[(W,y0,-D),(-W,y0,-D),(0,T,0)],th,col,**k)
    slab(p,[(W,y0,D),(W,y0,-D),(r,T,0)],th,col,**k);slab(p,[(-W,y0,-D),(-W,y0,D),(-r,T,0)],th,col,**k)
    for sx in(-1,1):
        for sz in(-1,1):p.rod((sx*W,y0+.04,sz*D),(sx*r,T+.05,0),.075,seg=5,col=tint(col,.8))
def column(p,x,z,h,r=.16,y=0,col=WHITE,seg=12):
    p.box(r*2.9,.12,r*2.9,(x,y+.06,z),col=col,bev=.01,sub=0);p.lathe([(r*1.25,.12),(r*1.25,.2),(r,.26),(r*.98,h*.4),(r*.84,h-.24),(r*1.1,h-.2),(r*1.1,h-.12)],seg,(x,y,z),col=col);p.box(r*2.7,.12,r*2.7,(x,y+h-.06,z),col=col,bev=.01,sub=0)
def post(p,x,z,h,s=.14,y=0,col=WHITE):p.box(s,h,s,(x,y+h/2,z),col=col,bev=.012,sub=2.);p.box(s*1.7,.1,s*1.7,(x,y+.05,z),col=col,bev=.01,sub=0);p.box(s*1.7,.1,s*1.7,(x,y+h-.05,z),col=col,bev=.01,sub=0)
def rail(p,x0,x1,z,y=0,h=.95,col=WHITE,gap=.17,ry=0):
    with at(p,0,0,0,ry):
        L=x1-x0;c=(x0+x1)/2;p.box(L,.07,.11,(c,y+h,z),col=col,bev=.015,sub=2.);p.box(L,.06,.07,(c,y+.12,z),col=col,bev=0,sub=2.);n=max(1,int(L/gap))
        for i in range(n):p.box(.04,h-.16,.04,(x0+L*(i+.5)/n,y+h/2+.03,z),col=col,bev=0,sub=0)
def xrail(p,x0,x1,z,y=0,h=.95,col=WHITE,n=None):
    """Chippendale railing: crossed braces between posts"""
    L=x1-x0;n=n or max(1,round(L/1.3));p.box(L,.07,.12,((x0+x1)/2,y+h,z),col=col,bev=.015,sub=2.);p.box(L,.06,.07,((x0+x1)/2,y+.10,z),col=col,bev=0,sub=2.)
    for i in range(n):
        a=x0+L*i/n;b=x0+L*(i+1)/n
        for s_ in(0,1):p.rod((a,y+(.13 if s_ else h-.03),z),(b,y+(h-.03 if s_ else .13),z),.022,seg=4,col=col)
        p.box(.08,h,.08,(a,y+h/2,z),col=col,bev=0,sub=0)
    p.box(.08,h,.08,(x1,y+h/2,z),col=col,bev=0,sub=0)
def awning(p,x,y,z,w,out=1.1,drop=.5,c1=GREEN,c2=CREAM,ry=0,n=None):
    with at(p,x,y,z,ry):
        n=n or max(3,int(w/.32));n|=1
        for i in range(n):
            a=-w/2+w*i/n;b=-w/2+w*(i+1)/n;c=c1 if i%2==0 else c2;p.sheet([(a,-drop,out),(b,-drop,out),(b,0,0),(a,0,0)],col=c,rough=.95);p.sheet([(a,0,0),(b,0,0),(b,-drop,out),(a,-drop,out)],col=tint(c,.6),rough=.95)
            m=(a+b)/2;p.sheet([(a,-drop-.17,out),(m,-drop-.24,out),(b,-drop-.17,out),(b,-drop,out),(a,-drop,out)],double=True,col=c,rough=.95)
        for sx in(-1,1):p.rod((sx*w/2,-drop,out),(sx*w/2,-drop,0),.018,seg=4,col=IRON)
def chimney(p,x,y,z,h,w=.95,d=.75,col=BRK):
    p.box(w,h,d,(x,y+h/2,z),col=col,layer=BRICK,bev=0,sub=1.2);p.box(w+.18,.16,d+.18,(x,y+h-.14,z),col=STONE,layer=CONC,bev=.02);p.box(w+.08,.12,d+.08,(x,y+h-.36,z),col=col,layer=BRICK,bev=0)
    for sx in(-.22,.22):p.cyl(.11,.13,.34,(x+sx*w,y+h+.1,z),seg=9,col='#b0683f',rough=.9)
def cupola(p,x,y,z,s=1.3,roof=GREEN,vane=True):
    p.box(s*1.12,.5,s*1.12,(x,y+.2,z),col=WHITE,bev=.02,sub=0);p.box(s,s*.95,s,(x,y+.45+s*.47,z),col=WHITE,bev=.02,sub=0)
    for i in range(4):
        with at(p,x,y,z,i*pi/2):
            p.box(s*.56,s*.62,.05,(0,.48+s*.46,s/2),col=GLASS,rough=.2,emit=.9,bev=0,sub=0)
            for k in range(3):p.box(s*.58,.03,.04,(0,.48+s*(.28+.18*k),s/2+.025),col=WHITE,bev=0,sub=0)
            p.box(.035,s*.62,.04,(0,.48+s*.46,s/2+.03),col=WHITE,bev=0,sub=0)
    t=y+.45+s*.95;p.box(s*1.24,.12,s*1.24,(x,t+.04,z),col=WHITE,bev=.02,sub=0)
    pr=[(s*.74,.08),(s*.70,.16),(s*.52,.42),(s*.30,.60),(s*.12,.72),(.04,.98),(0,1.0)];p.lathe(pr,8,(x,t,z),(0,pi/8,0),col=roof,rough=.45,metal=.35)
    if vane:
        T=t+.95;p.rod((x,T,z),(x,T+.95,z),.022,seg=5,col=BRASS,metal=.9,rough=.3);p.rod((x-.4,T+.6,z),(x+.42,T+.6,z),.018,seg=4,col=BRASS,metal=.9,rough=.3);p.extrude([(.42,-.1),(.66,0),(.42,.1)],.02,(x,T+.6,z),col=BRASS,metal=.9,rough=.3);p.sph(.07,(x,T+.05,z),seg=8,ring=5,col=BRASS,metal=.9,rough=.3)
        p.extrude([(-.52,-.14),(-.34,-.02),(-.34,.02),(-.52,.14)],.02,(x,T+.6,z),col=BRASS,metal=.9,rough=.3)
def hedge(p,w,h,d,x,y,z,ry=0,col=LEAF,seed=1):
    """clipped box hedge with slightly uneven faces"""
    r=np.random.default_rng(seed);i=len(p.V)
    with at(p,x,y,z,ry):p.box(w,h,d,(0,h/2,0),col=col,layer=HEDGE,bev=.07,sub=.55)
    for v in range(i,len(p.V)):p.V[v]=p.V[v]+np.sin(p.V[v]@np.array([[7.1,3,5],[2,9,4.4],[6.3,1.7,8]])+seed)*.022
def ball(p,r,x,y,z,col=LEAF,seg=14,sc=(1,1,1)):p.sph(r,(x,y,z),seg=seg,ring=9,sc=sc,col=col,layer=HEDGE)
def flowers(p,w,d,x,y,z,cols,n,seed=1,h=.32,ry=0,s=.09):
    r=np.random.default_rng(seed)
    with at(p,x,y,z,ry):
        i=len(p.V);p.box(w,h*.8,d,(0,h*.4,0),col=LEAF2,layer=HEDGE,bev=.06,sub=.5)
        for v in range(i,len(p.V)):p.V[v]=p.V[v]+np.sin(p.V[v]*9+seed)*.02
        for k in range(n):
            a,b=r.uniform(-w/2+.05,w/2-.05),r.uniform(-d/2+.05,d/2-.05);q=s*r.uniform(.75,1.25);c=cols[int(r.integers(len(cols)))];y1=h*.78+r.uniform(0,.12);p.lathe([(q*.25,0),(q,q*.45),(q*.7,q*.7),(0,q*.55)],6,(a,y1,b),(r.uniform(-.4,.4),0,r.uniform(-.4,.4)),col=c,rough=.9)
def chair(p,x,z,ry,y=0,col=WHITE,seat=GREEN):
    with at(p,x,y,z,ry):
        p.box(.46,.05,.44,(0,.45,0),col=seat,bev=.02,sub=0)
        for sx in(-1,1):
            for sz in(-1,1):p.rod((sx*.2,0,sz*.19),(sx*.19,.45,sz*.18),.017,seg=4,col=col)
            p.rod((sx*.19,.45,-.18),(sx*.21,.9,-.24),.017,seg=4,col=col)
        for k in range(3):p.box(.40,.05,.02,(0,.6+k*.13,-.205-k*.012),col=col,bev=0,sub=0)
def table(p,x,z,r=.45,y=0,col=WHITE,top=None):p.cyl(r,r,.04,(x,y+.74,z),seg=18,col=top or col,rough=.4);p.cyl(.035,.035,.72,(x,y+.37,z),seg=8,col=col);p.cyl(.05,.26,.05,(x,y+.03,z),seg=12,col=col)
def umbrella(p,x,z,r=1.35,h=2.35,y=0,c1=GREEN,c2=CREAM,seg=8):
    p.cyl(.025,.025,h,(x,y+h/2,z),seg=7,col=WOOD,layer=TIMBER)
    for i in range(seg):
        a,b=2*pi*i/seg,2*pi*(i+1)/seg;f=lambda t,q,yy:(x+math.cos(t)*q,y+yy,z+math.sin(t)*q);c=c1 if i%2==0 else c2;m=(a+b)/2
        for (q0,h0),(q1,h1) in(((r,h-.38),(r*.55,h-.10)),((r*.55,h-.10),(.02,h+.06))):p.sheet([f(b,q0,h0),f(a,q0,h0),f(a,q1,h1),f(b,q1,h1)],col=c,rough=.95);p.sheet([f(a,q0,h0),f(b,q0,h0),f(b,q1,h1),f(a,q1,h1)],col=tint(c,.55),rough=.95)
        p.sheet([f(b,r,h-.55),f(a,r,h-.55),f(a,r,h-.38),f(b,r,h-.38)],double=True,col=c,rough=.95)
    p.sph(.05,(x,y+h+.09,z),seg=7,ring=5,col=BRASS,metal=.8,rough=.3)
def lantern(p,x,y,z,s=.2,hang=False):
    p.box(s,s*1.35,s,(x,y,z),col='#ffe7bd',emit=1.,bev=0,sub=0)
    for sx in(-1,1):
        for sz in(-1,1):p.box(.022,s*1.4,.022,(x+sx*s/2,y,z+sz*s/2),col=IRON,bev=0,sub=0)
    p.lathe([(s*.86,0),(s*.8,.03),(s*.2,s*.55),(0,s*.6)],4,(x,y+s*.68,z),(0,pi/4,0),col=IRON,smooth=False);p.box(s*1.1,.03,s*1.1,(x,y-s*.7,z),col=IRON,bev=0,sub=0)
def bag(p,x,z,ry=0,col=GREEN,y=0,lean=.12,clubs=True):
    with at(p,x,y,z,ry):
        n=len(p.V);p.lathe([(0,0),(.12,0),(.125,.06),(.115,.4),(.125,.62),(.135,.84),(.10,.86)],10,(0,0,0),(-lean,0,0),col=col,rough=.75);p.box(.16,.3,.08,(0,.33,.12),(-lean,0,0),col=tint(col,.75),bev=.02,sub=0);p.box(.14,.18,.07,(0,.62,.15),(-lean,0,0),col=tint(col,.8),bev=.02,sub=0)
        p.tube([(-.10,.75,-.06),(-.17,.6,-.16),(-.15,.35,-.12)],.012,4,col=RUB)
        if clubs:
            for i in range(6):
                a=i*1.05;c=(math.cos(a)*.06,.8,math.sin(a)*.06-.1);t=(math.cos(a)*.1,1.08+.05*(i%3),math.sin(a)*.09-.15);p.rod(c,t,.008,seg=4,col='#c9ccce',metal=.8,rough=.3)
                if i<2:p.sph(.05,t,seg=7,ring=5,sc=(1.1,.8,1.3),col=[RUB,OX][i%2],rough=.4)
                else:p.box(.05,.07,.02,t,(0,a,0),col='#c9ccce',metal=.8,rough=.3,bev=0,sub=0)
LIME='#efe7d3';BRK2='#8f4b3a' # dressed limestone, and the brick of the range building
def mould(p,prof,w,x,z,o=1,col=LIME,layer=PAINT,sub=1.5,**k):
    """a moulding that runs along x: prof is (how far out, height) from bottom to top; o says which way is out. Open at the ends, where the next length carries on"""
    n=max(1,int(math.ceil(w/sub)));P=np.array(prof,float);t=TILE[layer];acc=0.
    for a,b in zip(P[:-1],P[1:]):
        d=b-a;L=math.hypot(*d)
        if L<1e-6:continue
        nz,ny=d[1]/L,-d[0]/L;V=[];U=[];F=[]
        for i in range(n+1):
            X=x-w/2+w*i/n;V+=[(X,a[1],z+o*a[0]),(X,b[1],z+o*b[0])];U+=[((X)/t,acc/t),((X)/t,(acc+L)/t)]
        for i in range(n):q=2*i;F+=[(q,q+2,q+3),(q,q+3,q+1)]
        acc+=L;p.push(V,np.tile((0,ny,o*nz),(len(V),1)),U,F,col,layer,k.get('rough',.72),k.get('metal',0.),k.get('emit',0.),(0,0,0),(0,0,0))
ENT=[(-.14,3.30),(.05,3.30),(.05,3.40),(.08,3.40),(.08,3.50),(.03,3.53),(.03,3.72),(.09,3.75),(.09,3.83),(.25,3.86),(.25,3.94),(.33,4.0),(.33,4.055),(-.10,4.06)]
def entab(p,w,x=0,z=.18,o=1,dent=True,ent=ENT): # architrave, frieze, a row of dentils and the cornice
    mould(p,ent,w,x,z,o)
    if dent:
        n=int(round(w/.25))
        for i in range(n):p.box(.13,.085,.10,(x-w/2+(i+.5)*w/n,ent[8][1]-.03,z+o*.13),col=WHITE,bev=0,sub=0)
def quoins(p,x,z,y0,y1,w=.5,d=.5,h=.34,sx=1,sz=1,col=LIME): # long and short stones up a corner; the corner is at x,z and the wall runs away from it
    n=int((y1-y0)/h)
    for i in range(n):a,b=(w,d*.62) if i%2 else (w*.62,d);p.box(a,h-.03,b,(x-sx*(a/2-.03),y0+h*(i+.5),z-sz*(b/2-.03)),col=col,layer=CONC,bev=.01,sub=0)
