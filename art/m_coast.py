# The second club, by the sea: floating greens, boats, the pier, beach huts, the harbour and the lighthouse. Boats and floats have the water line at y 0.
from arch import *
from m_range import wheel
ALL={};NOGROUND=set()
def prop(f=None,sea=False):
    def g(f):
        p=Prop(f.__name__);f(p);ALL[f.__name__]=p
        if sea:NOGROUND.add(f.__name__)
        return f
    return g(f) if f else g
SEAW='#f6f4ec';SAND='#e2d0a6';RED='#b3402f';CORAL='#e08a72';SKY='#8fb7c9';LEM='#f0d58a';TEAK='#b98a5c';GREYT='#a99c88';ROCK='#8d8578'
def mesh(p,V,F,UV,col,layer=0,rough=1.,metal=0.,emit=0.,flat=False):
    """free mesh with soft normals worked out from its faces"""
    V=np.array(V,float);F=np.array(F,int);UV=np.array(UV,float)
    if flat:UV=UV[F].reshape(-1,2);V=V[F].reshape(-1,3);F=np.arange(len(V)).reshape(-1,3)
    a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]];g=np.cross(b-a,c-a);N=np.zeros_like(V)
    for i in range(3):np.add.at(N,F[:,i],g)
    N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9);p.push(V,N,UV/TILE[layer],F,col,layer,rough,metal,emit,(0,0,0),(0,0,0))
def boulder(p,x,y,z,r,seed,col=ROCK,sc=(1,.7,1),n=17):
    import bmesh
    g=np.random.default_rng(seed);P=g.normal(0,1,(n,3));P/=np.linalg.norm(P,axis=1,keepdims=True);P*=g.uniform(.78,1.08,(n,1))*r*np.array(sc);bm=bmesh.new();[bm.verts.new(q) for q in P];R=bmesh.ops.convex_hull(bm,input=bm.verts);bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS');bmesh.ops.triangulate(bm,faces=bm.faces);bm.normal_update();bm.verts.index_update();V=np.array([v.co[:] for v in bm.verts]);F=[]
    for f in bm.faces:
        i=[v.index for v in f.verts];n_=np.cross(V[i[1]]-V[i[0]],V[i[2]]-V[i[0]]);F.append(i if n_@(V[i].mean(0))>0 else i[::-1])
    bm.free();V=V+np.array((x,y,z));U=np.c_[V[:,0]+V[:,1]*.5,V[:,2]+V[:,1]*.5];mesh(p,V,F,U,tint(col,g.uniform(.86,1.14)),CONC,flat=True)
def hull(p,L,B,F,D=.5,col=SEAW,boot='#7a2f27',tr=.82,bow=.42,sheer=.3,n=18,deck=None,inset=.06,stripe=None,open_=0.,inner='#d9cba8',rake=.12,cl=DECK):
    """a boat along z, bow at +z. L length, B beam, F freeboard, D draught; open_ is the depth of the inside below the gunwale"""
    def half(t):return B/2*(tr+(1-tr)*math.sin(min(1,t/.45)*pi/2))*(1-max(0,(t-bow)/(1-bow))**2.3)
    S=[];T=np.linspace(0,1,n);z=lambda t,k:-L/2+t*L+(k-1)*rake*L*max(0,t-.6)/.4*.9
    lev=[(-D,.0),(-D*.72,.62),(0,.9),(F*.5,.97),(F*.8,1.),(F,1.)]
    for t in T:
        b=half(t);h=1+sheer*t*t;q=max(0,(t-.5)/.5);S.append([(b*w*(1-.28*q*(1-i/5)),y*(h if y>0 else 1-.55*q*q),z(t,i/5)) for i,(y,w) in enumerate(lev)])
    S=np.array(S);m=len(lev)
    for lo,hi,c,r in((0,2,boot,.6),(2,4,col,.32),(4,5,stripe or col,.3)):
        for sg in(-1,1):
            V=[];U=[];k=hi-lo+1
            for i in range(n):
                for j in range(lo,hi+1):x,y,zz=S[i,j];V.append((x*sg,y,zz));U.append((zz,y))
            Fc=[]
            for i in range(n-1):
                for j in range(k-1):a=i*k+j;q=[(a,a+1,a+k+1),(a,a+k+1,a+k)];Fc+=q if sg>0 else [t_[::-1] for t_ in q]
            mesh(p,V,Fc,U,c,0,r)
    tr_=[(S[0,j,0],S[0,j,1],S[0,j,2]) for j in range(m)];P=[(-x,y,z_) for x,y,z_ in tr_[1:][::-1]]+[(0,-D,tr_[0][2])]+tr_[1:];p.sheet(P[::-1],col=stripe or col,rough=.35)
    top=S[:,5];V=[];U=[]
    k_=1-inset*2/B
    if open_:
        for i in range(n):
            x,y,zz=top[i];zz=min(zz,L/2-.25*L*.12*2) if i>n-2 else zz;V+=[(-x*k_*.86,F*.0+max(.06,F-open_),zz*.97),(x*k_*.86,max(.06,F-open_),zz*.97)];U+=[(-x,zz),(x,zz)]
        mesh(p,V,[q for i in range(n-1) for a in [i*2] for q in((a,a+2,a+3),(a,a+3,a+1))],U,inner,cl)
        for sg in(-1,1):
            V=[];U=[]
            for i in range(n):x,y,zz=top[i];V+=[(sg*x*k_*.97,y,zz*.985),(sg*x*k_*.86,max(.06,F-open_),zz*.97)];U+=[(zz,y),(zz,0)]
            q=[];[q.extend([(i*2,i*2+1,i*2+3),(i*2,i*2+3,i*2+2)]) for i in range(n-1)];mesh(p,V,q if sg>0 else [t_[::-1] for t_ in q],U,inner,0,.7)
        p.sheet([(-top[0,0]*.9,top[0,1],-L/2+.05),(-top[0,0]*.8,max(.06,F-open_),-L/2+.06),(top[0,0]*.8,max(.06,F-open_),-L/2+.06),(top[0,0]*.9,top[0,1],-L/2+.05)],col=inner)
    else:
        for i in range(n):x,y,zz=top[i];V+=[(-x*k_,y-.03,zz),(x*k_,y-.03,zz)];U+=[(-x,zz),(x,zz)]
        mesh(p,V,[q for i in range(n-1) for a in [i*2] for q in((a,a+2,a+3),(a,a+3,a+1))],U,deck or TEAK,cl)
    w=max(.03,B*.016);p.tube([(-x*.99,y+.01,zz) for x,y,zz in top]+[(x*.99,y+.01,zz) for x,y,zz in top[-2::-1]],w,6,col=TEAK if col!=TEAK else DARK,layer=0,rough=.5);p.rod((-top[0,0],top[0,1]+.01,-L/2),(top[0,0],top[0,1]+.01,-L/2),w,seg=6,col=TEAK,rough=.5)
    return lambda t:(half(t)*1.,F*(1+sheer*t*t),-L/2+t*L)
def saloon(p,w,l,h,y,z,col=SEAW,nose=.35,wh=.5,wy=.42,step=1.2,lit=.7,roof=None,over=.18,rc=SEAW,glass=True):
    """a deckhouse with a rounded front, a run of windows and a roof that overhangs"""
    W=w/2;Z0=-l/2;Z1=l/2;e=nose*w;A=[(-W,Z0),(W,Z0),(W,Z1-e)]+[(W*math.cos(a),Z1-e+e*math.sin(a)) for a in np.linspace(0,pi,9)[1:-1]]+[(-W,Z1-e)]
    def ring(P,h_,y_,c,**k):p.extrude([(x,-q) for x,q in P][::-1],h_,(0,y_,z),(-pi/2,0,0),col=c,**k)
    ring(A,h,y+h/2,col,rough=.4)
    if glass:
        B=[(x*1.012,Z0+.25+(q-Z0)*(l-.25+.02)/l) for x,q in A];ring(B,h*wh,y+h*(wy+wh/2-.02),GLASS,rough=.14,emit=lit)
        for i in range(int(l*.92/step)):
            q=Z0+.5+i*step
            if q>Z1-e*.6:break
            for s in(-1,1):p.box(.05,h*wh+.02,.10,(s*W*1.012,y+h*(wy+wh/2-.02),z+q),col=col,bev=0,sub=0)
    C=[(x+np.sign(x)*over,q+(over if q>0 else -over)) for x,q in A];ring(C,.10,y+h+.05,rc,rough=.5)
    return y+h+.10
def rails(p,pts,y,h=.9,col=SEAW,closed=False,gap=1.2):
    """thin stanchions and two wires along points (x,z)"""
    P=[(x,0,z) for x,z in pts]
    for k in(.5,1.):p.tube([(x,y+h*k,z) for x,_,z in P],.02 if k<1 else .028,5,col=col,rough=.4,closed=closed)
    for (x0,_,z0),(x1,_,z1) in zip(P[:-1],P[1:]):
        L=math.hypot(x1-x0,z1-z0);n=max(1,int(round(L/gap)))
        for i in range(n):t=i/n;p.rod((x0+(x1-x0)*t,y,z0+(z1-z0)*t),(x0+(x1-x0)*t,y+h,z0+(z1-z0)*t),.02,seg=4,col=col,rough=.4)
def pile(p,x,z,y0,y1,r=.14,col='#7d6a55',cap=True):
    p.cyl(r,r*1.06,y1-y0,(x,(y0+y1)/2,z),seg=9,col=col,layer=TIMBER)
    if cap:p.cyl(.03,r*1.15,.14,(x,y1+.06,z),seg=9,col=SEAW)
def ringlamp(p,x,y,z,r=.38):   # lifebuoy
    for i in range(8):
        a,b=i*pi/4,(i+1)*pi/4;p.tube([(x+math.cos(t)*r,y+math.sin(t)*r,z) for t in np.linspace(a,b,4)],.075,6,col='#d8472f' if i%2 else SEAW,rough=.6,capends=False)
# ---------- out on the range
@prop(sea=True)
def isle(p): # a floating green, 7 m in radius before it is scaled
    R=lambda a:7*(1+.06*math.sin(a*3+.6)+.035*math.sin(a*5+1.9));n=56;A=np.linspace(0,2*pi,n+1)[:-1];r=np.random.default_rng(4)
    def band(k0,y0,k1,y1,c,layer,o0=0.,o1=0.,rough=1.):
        V=[];U=[]
        for a in A:
            for k,y,o in((k0,y0,o0),(k1,y1,o1)):q=R(a)*k+o;V.append((math.cos(a)*q,y,math.sin(a)*q));U.append((math.cos(a)*q,math.sin(a)*q) if abs(k0-k1)>.02 or o0 else (a*7,y))
        F=[];[F.extend([(i*2,(i*2+3)%(2*n),(i*2+2)%(2*n)),(i*2,i*2+1,(i*2+3)%(2*n))]) for i in range(n)];mesh(p,V,F,U,c,layer,rough)
    band(1.,-.5,1.,.18,'#6e5a46',TIMBER,.34,.34);band(1.,.18,1.,.18,'#a88a66',DECK,.34,0.);band(1.,.18,.985,.40,'#4f8738',TURF);band(.985,.40,.84,.56,'#4b8a38',TURF);band(.84,.56,.80,.58,'#5b9c42',TURF)
    V=[(0,.66,0)];U=[(0,0)];F=[];m=9   # the putting surface, mown in stripes
    for j in range(1,m+1):
        for a in A:q=R(a)*.80*j/m;V.append((math.cos(a)*q,.58+.08*math.cos(j/m*pi/2)+.03*math.sin(a*2+j*.4),math.sin(a)*q));U.append((math.cos(a)*q,math.sin(a)*q))
    for i in range(n):F.append((0,1+(i+1)%n,1+i))
    for j in range(m-1):
        for i in range(n):a=1+j*n+i;b=1+j*n+(i+1)%n;F+=[(a,b,b+n),(a,b+n,a+n)]
    V=np.array(V);U=np.array(U);F=np.array(F);c=V[F].mean(1);s=(np.floor((c[:,0]+c[:,2]*.25+40)/1.15)%2)>0
    for k,cc in((True,'#77b653'),(False,'#69a748')):
        f=F[s==k];ix=np.unique(f);mp=np.zeros(len(V),int);mp[ix]=np.arange(len(ix));mesh(p,V[ix],mp[f],U[ix],cc,TURF)
    for (x,z,a,b,t) in((-3.9,3.6,1.5,.95,.7),(4.5,2.7,1.35,.9,-.6)):  # bunkers
        P=[(x+math.cos(q)*a*math.cos(t)-math.sin(q)*b*math.sin(t),z+math.cos(q)*a*math.sin(t)+math.sin(q)*b*math.cos(t)) for q in np.linspace(0,2*pi,19)[:-1]];p.sheet([(u,.665,v) for u,v in P][::-1],col='#fff0cc',layer=CONC);p.tube([(u,.66,v) for u,v in P],.13,5,closed=True,col='#3f7a30',layer=TURF)
    for k in range(11):
        a=r.uniform(0,6.28) if k%2 else 3.5+r.normal(0,.5);q=R(a)*.92
        for j in range(7):b=r.uniform(0,6.28);p.tube([(math.cos(a)*q,.45,math.sin(a)*q),(math.cos(a)*q+math.cos(b)*.12,.85,math.sin(a)*q+math.sin(b)*.12),(math.cos(a)*q+math.cos(b)*.42,1.1*r.uniform(.8,1.1),math.sin(a)*q+math.sin(b)*.42)],[.03,.025,.006],3,col=['#a3a25a','#7f9a4a','#c2b06b'][j%3],capends=False)
    for a in(.4,2.,3.6,5.2):q=R(a)+.5;p.cyl(.16,.16,.5,(math.cos(a)*q,.15,math.sin(a)*q),seg=10,col='#e8a23a',rough=.5)
@prop(sea=True)
def ringfloat(p): # first targets: a striped ring on the water, 3 m across
    for i in range(16):
        a,b=i*pi/8,(i+1)*pi/8;p.tube([(math.cos(t)*2.,.12,math.sin(t)*2.) for t in np.linspace(a,b,4)],.24,8,col=RED if i%2 else SEAW,rough=.45,capends=False)
    for i in range(4):a=i*pi/2+.4;p.rod((0,.16,0),(math.cos(a)*1.9,.16,math.sin(a)*1.9),.05,seg=5,col=GREYT)
    p.cyl(.5,.6,.5,(0,.1,0),seg=14,col=NAVY,rough=.45);p.sheet([(math.cos(t)*1.85,.10,math.sin(t)*1.85) for t in np.linspace(0,2*pi,21)[:-1]][::-1],col='#e9e5d6',layer=MESH,double=True)
@prop(sea=True)
def buoy(p):p.sph(.34,(0,.08,0),seg=12,ring=8,col='#e8743a',rough=.45);p.cyl(.10,.14,.2,(0,.40,0),seg=8,col=SEAW,rough=.5);p.tube([(math.cos(t)*.09,.56,math.sin(t)*.09) for t in np.linspace(0,2*pi,9)[:-1]],.02,4,closed=True,col=IRON)
@prop(sea=True)
def dolphin(p): # three piles and a small platform that carries a lamp post
    for i in range(4):a=i*pi/2+pi/4;pile(p,math.cos(a)*1.0,math.sin(a)*1.0,-2.,1.5,.17)
    p.box(2.2,.16,2.2,(0,1.28,0),col=TEAK,layer=DECK,bev=.02);[p.box(.1,.12,2.0,(x,1.1,0),col=DARK,layer=TIMBER,bev=0) for x in(-.9,.9)];[p.box(.05,1.5,.05,(sx*.2,.5,1.16),col=IRON,bev=0,sub=0) for sx in(-1,1)];[p.box(.42,.04,.05,(0,y,1.16),col=IRON,bev=0,sub=0) for y in(0,.35,.7,1.05)];ringlamp(p,-.62,.72,1.2,.26)
@prop(sea=True)
def dinghy(p): # the first ball boat: rowed, with a net on the stern
    hull(p,3.6,1.5,.42,.25,SEAW,boot='#2f4a5c',open_=.3,inner=TEAK,sheer=.35,stripe=NAVY);[p.box(1.25,.05,.28,(0,.34,z),col=TEAK,layer=TIMBER,turn=True,bev=.01) for z in(-.5,.55)]
    [p.rod((sx*.55,.44,-.1),(sx*1.9,.12,-.55),.028,seg=6,col=TEAK) for sx in(-1,1)];[p.box(.34,.03,.16,(sx*2.0,.08,-.58),(0,sx*.3,sx*-.2),col=SEAW,bev=0,sub=0) for sx in(-1,1)];p.lathe([(.30,.18),(.36,.58),(.38,.6)],12,(0,0,-1.15),col=GREYT,layer=MESH);p.cyl(.33,.33,.03,(0,.5,-1.15),seg=12,col='#fff',layer=BALLS)
    p.tube([(-.9,.1,-2.),(0,.05,-2.35),(.9,.1,-2.)],.035,5,col='#d89a3a');p.sheet([(-.9,.12,-2.),(-.4,.02,-2.9),(.4,.02,-2.9),(.9,.12,-2.)],double=True,col='#e9e5d6',layer=MESH)
@prop(sea=True)
def skiff(p): # motor skiff pushing a wide scoop
    hull(p,5.2,2.0,.62,.3,SEAW,boot='#2f4a5c',open_=.42,inner='#c9bd9f',sheer=.35,stripe=GREEN)
    p.box(.9,.75,.5,(0,.62,-.2),col=SEAW,rough=.4,bev=.05);p.box(.8,.34,.05,(0,1.15,.0),(-.35,0,0),col=GLASS,rough=.15,bev=.01,sub=0);p.tube([(math.cos(t)*.17,.98+math.sin(t)*.12,-.5-math.sin(t)*.10) for t in np.linspace(0,2*pi,11)[:-1]],.02,4,closed=True,col=RUB);p.box(.75,.12,.4,(0,.62,-1.0),col=NAVY,bev=.04);[p.box(.05,.3,.05,(sx*.3,.42,-1.),col=IRON,bev=0,sub=0) for sx in(-1,1)]
    p.box(.36,.55,.34,(0,.72,-2.75),col='#22282c',rough=.35,bev=.07);p.box(.12,.7,.12,(0,.15,-2.8),col='#22282c',bev=.02,sub=0)
    for sx in(-1,1):p.lathe([(.27,.0),(.31,.5),(.33,.52)],12,(sx*.48,.22,1.0),col=GREYT,layer=MESH);p.cyl(.29,.29,.03,(sx*.48,.66,1.0),seg=12,col='#fff',layer=BALLS)
    [p.rod((sx*.7,.72,1.7),(sx*1.5,.2,3.1),.04,seg=6,col=RED) for sx in(-1,1)];p.rod((-1.7,.2,3.1),(1.7,.2,3.1),.06,seg=7,col=RED);p.sheet([(-1.7,.16,3.1),(1.7,.16,3.1),(1.35,-.06,2.2),(-1.35,-.06,2.2)][::-1],double=True,col='#e9e5d6',layer=MESH);[p.cyl(.18,.18,.42,(sx*1.72,.12,2.9),(pi/2,0,0),seg=9,col='#e8743a',rough=.5) for sx in(-1,1)]
    [p.rod((sx*.84,.66,-1.5),(sx*.84,2.1,-1.5),.022,seg=5,col=IRON) for sx in(-1,1)];[p.rod((sx*.74,.72,.5),(sx*.74,2.1,.5),.022,seg=5,col=IRON) for sx in(-1,1)];p.box(1.9,.05,2.3,(0,2.13,-.5),col=GREEN,rough=.8,bev=.02);p.box(1.94,.10,2.34,(0,2.07,-.5),col=CREAM,rough=.8,bev=.02)
    p.sheet([(-.94,.9,-1.6),(-.94,.9,.6),(-.90,2.04,.5),(-.90,2.04,-1.5)],double=True,col='#30382f',layer=MESH);p.sheet([(.94,.9,-1.6),(.94,.9,.6),(.90,2.04,.5),(.90,2.04,-1.5)],double=True,col='#30382f',layer=MESH)
@prop(sea=True)
def skimmer(p): # robot catamaran with a belt between its floats
    for sx in(-1,1):p.tube([(sx*.72,.10,-1.35),(sx*.72,.12,.7),(sx*.72,.16,1.25),(sx*.72,.26,1.6)],[.24,.27,.2,.05],10,col=SEAW,rough=.3);p.box(.26,.03,1.5,(sx*.72,.37,-.3),col=GREEN,rough=.4,bev=.01)
    p.box(1.5,.28,1.5,(0,.55,-.35),col=SEAW,rough=.35,bev=.10,sub=0);p.box(1.0,.12,1.0,(0,.74,-.4),col='#15222e',rough=.2,bev=.03,sub=0);[p.box(.02,.13,.96,(x,.745,-.4),col='#4a6070',bev=0,sub=0) for x in(-.25,0,.25)];p.sheet([(-.45,-.06,1.35),(.45,-.06,1.35),(.45,.46,.35),(-.45,.46,.35)],double=True,col='#e9e5d6',layer=MESH);p.box(.8,.05,.02,(0,.58,.41),col='#9ff0be',emit=1.,bev=0);p.cyl(.02,.02,.5,(.5,.95,-.8),seg=6,col=IRON);p.sph(.07,(.5,1.22,-.8),seg=8,ring=5,col='#ffb648',emit=1.);p.cyl(.36,.36,.03,(0,.56,-1.0),seg=12,col='#fff',layer=BALLS)
@prop(sea=True)
def barge(p): # builders' barge with a small crane
    p.box(6.4,1.0,11.,(0,.25,0),col='#8a3b2c',rough=.7,bev=.06);p.box(6.2,.1,10.8,(0,.78,0),col=GREYT,layer=DECK,bev=0);[p.box(.4,.3,.9,(sx*3.2,.5,z),col=RUB,bev=.05,sub=0) for sx in(-1,1) for z in(-3.6,0,3.6)]
    p.box(1.9,1.5,2.2,(-.6,1.6,-3.0),col='#e0a33a',rough=.45,bev=.06);p.box(1.95,.6,1.4,(-.6,1.95,-2.5),col=GLASS,rough=.15,bev=.02);p.cyl(.5,.6,.7,(1.2,1.1,-2.2),seg=14,col=IRON)
    a=(1.2,1.4,-2.2);b=(.6,8.2,3.6)
    for dx,dy in((-.25,0),(.25,0),(0,.35)):p.rod((a[0]+dx,a[1]+dy,a[2]),(b[0]+dx*.4,b[1]+dy*.4,b[2]),.05,seg=5,col='#e0a33a')
    for i in range(9):
        f=lambda t,dx,dy:(a[0]+(b[0]-a[0])*t+dx*(1-.6*t),a[1]+(b[1]-a[1])*t+dy*(1-.6*t),a[2]+(b[2]-a[2])*t);t,u=i/9,(i+1)/9;p.rod(f(t,-.25,0),f(u,.25,0),.022,seg=4,col='#e0a33a');p.rod(f(t,.25,0),f(u,0,.35),.022,seg=4,col='#e0a33a');p.rod(f(t,0,.35),f(u,-.25,0),.022,seg=4,col='#e0a33a')
    p.rod(b,(.6,2.9,3.6),.02,seg=4,col=IRON);p.box(1.8,.24,1.8,(.6,2.7,3.6),(0,.3,0),col=TEAK,layer=DECK,bev=.02)
    for i in range(5):p.cyl(.16,.16,4.4,(-2.1+i*.36,1.0,2.6),(pi/2,0,0),seg=8,col='#7d6a55',layer=TIMBER)
    for x,z,s in((-1.9,-.4,.9),(-1.0,-.2,.7),(2.1,.8,.8)):p.box(s,s*.8,s,(x,.83+s*.4,z),(0,z,0),col=TEAK,layer=TIMBER,bev=.02)
# ---------- the pier: 19 m wide where it leaves the front, a neck, and a broad head. Origin where the front meets it, deck at y 0
@prop(sea=True)
def pier(p):
    D=-5.0;C='#b9a382'
    def deck(x0,x1,z0,z1):
        p.box(x1-x0,.16,z1-z0,((x0+x1)/2,-.07,(z0+z1)/2),col=C,layer=DECK,bev=0,sub=2.);n=int((z1-z0)/2.4)+1
        for i in range(n):z=z0+.25+(z1-z0-.5)*i/(n-1);p.box(x1-x0-.1,.3,.24,((x0+x1)/2,-.30,z),col='#7a6852',layer=TIMBER,turn=True,bev=0,sub=2.)
        m=max(2,int((x1-x0)/3.2)+1)
        for i in range(0,n):
            z=z0+.25+(z1-z0-.5)*i/(n-1)
            for j in range(m):
                x=x0+.3+(x1-x0-.6)*j/(m-1)
                if j in(0,m-1) or i==n-1 or i%2==0:p.cyl(.15,.17,4.9,(x,D/2-.1,z),seg=7,col='#6c5b48',layer=TIMBER,cap=False)
        for i in range(0,n-1,2):
            for x in(x0+.3,x1-.3):z=z0+.25+(z1-z0-.5)*i/(n-1);z2=z0+.25+(z1-z0-.5)*(i+1)/(n-1);p.rod((x,-.5,z),(x,-3.4,z2),.07,seg=5,col='#6c5b48');p.rod((x,-3.4,z),(x,-.5,z2),.07,seg=5,col='#6c5b48')
    deck(-9.5,9.5,0,16.);deck(-3.6,3.6,16.,23.);deck(-9.5,9.5,23.,39.)
    f=lambda a,b:xr(p,a,b)
    def xr(p,a,b):
        L=math.hypot(b[0]-a[0],b[1]-a[1]);ry=-math.atan2(b[1]-a[1],b[0]-a[0])
        with at(p,a[0],0,a[1],ry):xrail(p,0,L,0,.02,.95)
    for a,b in(((-9.4,.4),(-9.4,15.9)),((9.4,.4),(9.4,15.9)),((-9.4,15.9),(-3.5,15.9)),((3.5,15.9),(9.4,15.9)),((-3.5,15.9),(-3.5,23.1)),((3.5,15.9),(3.5,23.1)),((-9.4,23.1),(-3.5,23.1)),((3.5,23.1),(9.4,23.1)),((-9.4,23.1),(-9.4,38.9)),((9.4,23.1),(9.4,38.9)),((-9.4,38.9),(9.4,38.9))):f(a,b)
    for x,z in((-9.3,15.8),(9.3,15.8),(-3.5,19.5),(3.5,19.5),(-9.3,23.2),(9.3,23.2),(-9.3,38.8),(9.3,38.8),(0,38.8),(-9.3,31.),(9.3,31.)):p.cyl(.05,.07,2.5,(x,1.25,z),seg=8,col=GREEN,rough=.4,metal=.3);lantern(p,x,2.75,z,.26)
    for x,z,r in((-7.4,30.,pi/2),(7.4,30.,-pi/2),(-6.2,37.4,0),(6.2,37.4,0)):
        with at(p,x,.02,z,r):[p.box(1.8,.05,.11,(0,.45,-.14+k*.14),col=TEAK,bev=.01,sub=0) for k in range(3)];[p.box(1.8,.11,.05,(0,.62+k*.15,-.26-k*.02),col=TEAK,bev=.01,sub=0) for k in range(2)];[p.box(.06,.45,.42,(sx*.8,.22,0),col=IRON,bev=0,sub=0) for sx in(-1,1)]
    ringlamp(p,-9.55,.6,6.,.34);ringlamp(p,9.55,.6,33.,.34);[p.box(.07,3.6,.07,(-9.7,-1.4,10.+k*.55),col=IRON,bev=0,sub=0) for k in(0,1)];[p.box(.05,.05,.5,(-9.7,-2.9+k*.36,10.27),col=IRON,bev=0,sub=0) for k in range(9)]
# ---------- rocks and plants
@prop
def rockA(p):
    for x,y,z,r,s in((0,.2,0,2.1,1),(1.9,-.1,.9,1.5,2),(-1.8,-.2,.7,1.4,3),(.6,-.3,2.0,1.2,4),(-.9,-.2,-1.7,1.5,5),(2.6,-.4,-1.2,1.0,6),(-2.9,-.5,-.6,.9,7),(.1,-.5,3.1,.7,8)):boulder(p,x,y,z,r,s,sc=(1,.62,1))
@prop
def rockB(p):
    for x,y,z,r,s in((0,.3,0,1.5,11),(1.3,-.1,.6,1.0,12),(-1.2,-.1,-.5,1.05,13),(-.3,-.25,1.4,.8,14)):boulder(p,x,y,z,r,s,tint(ROCK,1.08),(1,.7,1))
@prop
def rockC(p):
    for x,y,z,r,s in((0,1.2,0,2.6,21),(1.6,.4,1.6,1.7,22),(-1.7,.3,1.1,1.8,23),(.2,2.6,-.2,1.6,24),(0,-.2,2.8,1.2,25),(-2.6,-.2,-1.2,1.3,26),(2.7,-.2,-.6,1.2,27)):boulder(p,x,y,z,r,s,tint(ROCK,.94),(1,.95,1),20)
def tuft(p,x,z,s,r,cols=('#a8a860','#869c4e','#c4b474')):
    for j in range(13):b=r.uniform(0,6.28);l=r.uniform(.5,1.)*s;q=r.uniform(.02,.14)*s;p.tube([(x+math.cos(b)*q,0,z+math.sin(b)*q),(x+math.cos(b)*(q+l*.22),l*.62,z+math.sin(b)*(q+l*.22)),(x+math.cos(b)*(q+l*.62),l*.92,z+math.sin(b)*(q+l*.62))],[.028*s,.024*s,.005],3,col=cols[j%3],capends=False)
@prop
def dune(p): # a clump of dune grass, 2.4 m
    r=np.random.default_rng(9);[tuft(p,x,z,s,r) for x,z,s in((0,0,1.2),(.8,.3,.9),(-.7,.45,1.),(.25,-.75,.85),(-.5,-.5,.7))]
@prop
def iceplant(p): # low cushions of pink flowers that hang over the edge of the rocks
    r=np.random.default_rng(5)
    for i in range(7):a=i*.9;q=.75*(i%3)*.8;x,z=math.cos(a)*q*1.3,math.sin(a)*q;p.sph(r.uniform(.45,.7),(x,.02,z),seg=10,ring=6,sc=(1.2,.36,1),col=['#5f8a4a','#6f9a50'][i%2],layer=HEDGE)
    for i in range(46):a=r.uniform(0,6.28);q=math.sqrt(r.uniform(0,1));x,z=math.cos(a)*q*1.75,math.sin(a)*q*1.3;p.lathe([(.02,0),(.085,.045),(.05,.065),(0,.05)],6,(x,.17+.10*(1-q),z),(r.uniform(-.4,.4),0,r.uniform(-.4,.4)),col=['#d9578f','#e27aa6','#f0c9d6'][i%3],rough=.9)
@prop
def searail(p): # post and rope fence, 3 m along x
    for x in(-1.5,0):p.cyl(.07,.08,1.0,(x,.5,0),seg=8,col=SEAW);p.sph(.085,(x,1.02,0),seg=8,ring=5,col=SEAW)
    for y in(.48,.84):
        for a in(-1.5,0):p.tube([(a+1.5*t,y-.16*4*t*(1-t)*.5,0) for t in np.linspace(0,1,6)],.022,5,col='#cdb98d',capends=False)
# ---------- on the beach
def bh(p,c):
    p.box(2.3,.14,2.6,(0,.28,0),col=TEAK,layer=DECK,bev=.01);[p.box(.14,.3,.14,(sx*1.,.1,sz*1.1),col=GREYT,layer=TIMBER,bev=0,sub=0) for sx in(-1,1) for sz in(-1,1)];p.box(2.1,1.9,2.0,(0,1.3,-.25),col=c,layer=SIDING,bev=0)
    with at(p,0,0,-.25,pi/2):gable(p,2.0,2.1,2.25,.85,.22,SEAW,th=.08,endcol=c,vent=False)
    [p.box(.10,1.95,.10,(sx*1.03,1.3,.74),col=SEAW,bev=0,sub=0) for sx in(-1,1)];p.box(1.2,1.72,.06,(0,1.24,.78),col=SEAW,bev=0,sub=0);[p.box(.54,1.6,.05,(sx*.29,1.24,.82),col=tint(c,.82),layer=SIDING,bev=0,sub=0) for sx in(-1,1)];p.sph(.04,(.07,1.2,.87),seg=6,ring=4,col=BRASS,metal=.9,rough=.3);p.cyl(.22,.22,.06,(0,2.52,.99),(pi/2,0,0),seg=14,col=SEAW);p.cyl(.14,.14,.07,(0,2.52,1.),(pi/2,0,0),seg=12,col=NAVY)
    p.box(1.3,.12,.5,(0,.1,1.5),col=TEAK,layer=DECK,bev=.01)
@prop
def bhutA(p):bh(p,'#5d86a8')
@prop
def bhutB(p):bh(p,CORAL)
@prop
def bhutC(p):bh(p,LEM)
@prop
def bhutD(p):bh(p,'#8fbfa6')
def dchair(p,x,z,ry,c,c2=SEAW):
    with at(p,x,0,z,ry):
        for sx in(-1,1):p.rod((sx*.34,.02,.52),(sx*.34,1.05,-.62),.028,seg=5,col=TEAK);p.rod((sx*.30,.02,-.48),(sx*.30,.62,.42),.026,seg=5,col=TEAK)
        pts=[(.60,.44),(.34,.22),(.44,-.14),(.78,-.44),(1.04,-.62)]
        for (y0,z0),(y1,z1) in zip(pts[:-1],pts[1:]):
            for i in range(5):a=-.29+i*.116;p.sheet([(a,y0,z0),(a+.116,y0,z0),(a+.116,y1,z1),(a,y1,z1)],double=True,col=c if i%2==0 else c2,rough=.95)
@prop
def deckset(p): # two deckchairs on the sand
    dchair(p,-.55,0,.14,RED);dchair(p,.55,0,-.14,NAVY);p.box(.5,.04,.34,(0,.4,-.35),col=TEAK,bev=.01,sub=0);[p.rod((sx*.2,0,-.35),(sx*.2,.4,-.35),.02,seg=4,col=TEAK) for sx in(-1,1)];p.cyl(.05,.04,.13,(.08,.48,-.35),seg=8,col='#f2b33a');p.box(1.0,.015,1.5,(-1.9,.01,.5),(0,.2,0),col=SKY,bev=0,sub=0);p.cyl(.16,.20,.22,(1.6,.11,.8),seg=10,col='#e0502e',rough=.5)
@prop
def loungeset(p): # two loungers under one umbrella
    for sx in(-1,1):
        with at(p,sx*.62,0,0,-sx*.06):p.box(.66,.07,1.7,(0,.30,.3),col=TEAK,layer=TIMBER,turn=True,bev=.01);p.box(.60,.10,1.6,(0,.38,.35),col=SEAW,bev=.03);p.box(.60,.10,.75,(0,.60,-.66),(.72,0,0),col=SEAW,bev=.03);p.box(.40,.09,.2,(0,.80,-.82),(.72,0,0),col=NAVY,bev=.03,sub=0);p.box(.56,.03,.5,(0,.45,.82),col=NAVY,bev=.01,sub=0);[p.box(.06,.3,.06,(k*.27,.15,sz),col=TEAK,bev=0,sub=0) for k in(-1,1) for sz in(-.3,1.)]
    umbrella(p,0,-.85,1.55,2.5,0,NAVY,SEAW);table(p,0,-.3,.22,-.3,SEAW,TEAK)
@prop
def cabana(p): # four posts, white curtains, a daybed
    p.box(3.2,.14,3.0,(0,.07,0),col=TEAK,layer=DECK,bev=.02);[p.box(.12,2.5,.12,(sx*1.45,1.3,sz*1.3),col=SEAW,bev=.01) for sx in(-1,1) for sz in(-1,1)]
    with at(p,0,0,0):hip(p,2.9,2.6,2.55,.75,.18,NAVY,th=.07,rough=.9)
    for sx in(-1,1):
        for sz in(-1,1):
            for k in range(5):p.cyl(.07,.09,2.2,(sx*1.42,1.3,sz*(1.2-k*.11)),seg=6,col='#fbf8f0',cap=False)
    for k in range(20):p.cyl(.07,.085,2.2,(-1.3+k*.137,1.3,-1.3),seg=6,col='#fbf8f0',cap=False)
    p.box(1.9,.30,1.6,(0,.30,-.3),col=TEAK,layer=TIMBER,bev=.02);p.box(1.84,.20,1.54,(0,.52,-.3),col=SEAW,bev=.06);[p.box(.5,.34,.16,(x,.78,-.95),(-.25,0,0),col=c,bev=.06) for x,c in((-.6,NAVY),(0,LEM),(.6,NAVY))];table(p,1.15,.75,.22,.14,SEAW,TEAK);p.cyl(.09,.08,.2,(1.15,1.0,.75),seg=10,col='#c9cdd0',metal=.8,rough=.25)
@prop
def guard(p): # the lifeguard's chair
    for sx in(-1,1):
        for sz in(-1,1):p.rod((sx*.75,0,sz*.75),(sx*.5,2.1,sz*.45),.06,seg=6,col=SEAW)
    p.box(1.2,.09,1.1,(0,2.1,0),col=SEAW,layer=TIMBER,bev=.01);p.box(1.0,.1,.7,(0,2.55,-.05),col=RED,bev=.02);p.box(1.0,.7,.09,(0,2.95,-.42),(-.15,0,0),col=RED,bev=.02);[p.box(.09,.45,.7,(sx*.52,2.5,-.05),col=SEAW,bev=.01,sub=0) for sx in(-1,1)];[p.rod((-.42,y,.70-.13*y/1.),(.42,y,.70-.13*y/1.),.035,seg=5,col=SEAW) for y in(.4,.85,1.3,1.75)];p.rod((.62,2.1,-.5),(.62,4.3,-.5),.03,seg=6,col=SEAW);p.sheet([(.62,3.6,-.5),(1.6,3.7,-.5),(1.6,4.2,-.5),(.62,4.25,-.5)],double=True,col='#e8433a');ringlamp(p,0,1.3,.68,.3)
@prop
def beachbar(p): # the Beach Club's own bar
    p.box(7.4,.16,5.0,(0,.08,0),col=TEAK,layer=DECK,bev=.02);[p.box(.16,2.6,.16,(sx*x,1.4,sz*1.7),col=SEAW,bev=.01) for sx in(-1,1) for x in(1.1,3.2) for sz in(-1,1)]
    with at(p,0,0,0):hip(p,6.6,3.6,2.7,1.3,.5,'#b9a77f',th=.2,rough=1.)
    p.box(4.6,1.0,.6,(0,.66,.9),col=SEAW,layer=SIDING,bev=.01);p.box(4.9,.08,.8,(0,1.2,.92),col=TEAK,layer=TIMBER,turn=True,bev=.02);p.box(4.4,1.5,.4,(0,.95,-1.5),col=SEAW,bev=.02);[p.box(4.2,.05,.34,(0,y,-1.42),col=TEAK,bev=0,sub=0) for y in(.8,1.2,1.6)];[p.cyl(.05,.05,.26,(-1.9+i*.24,y+.15,-1.35),seg=6,col=c,rough=.25) for y in(.82,1.22) for i,c in enumerate(['#3c6b4a','#c98a3a','#efe6cf','#8a2f2a']*4)]
    for i in range(5):x=-1.8+i*.9;p.cyl(.2,.2,.06,(x,.9,1.75),seg=12,col=NAVY);p.rod((x,.16,1.75),(x,.88,1.75),.03,seg=6,col=BRASS,metal=.8,rough=.3)
    [lantern(p,x,2.45,1.2,.2) for x in(-2.2,0,2.2)];[umbrella(p,sx*5.2,1.4,1.5,2.5,0,CORAL,SEAW) for sx in(-1,1)];[chair(p,sx*5.2+a,1.4,-a*1.7,0,SEAW,NAVY) for sx in(-1,1) for a in(-.8,.8)];[table(p,sx*5.2,1.4,.4,0,SEAW,TEAK) for sx in(-1,1)]
# ---------- the lighthouse
def lh(p,wall_,band,trim,roof,lit,fresh):
    p.lathe([(4.6,-.3),(4.5,.5),(4.3,.55)],28,col=STONE if fresh else '#9a9282',layer=FLAG);p.lathe([(0,.55),(4.3,.55)][::-1],28,col=STONE if fresh else '#9a9282',layer=FLAG)
    H=15.;R0=2.9;R1=1.75;r=lambda y:R1+(R0-R1)*(1-y/H)**1.25;Y=[0,.6,3.4,3.41,6.4,6.41,9.4,9.41,12.2,12.21,15.]
    for i,(a,b) in enumerate(((0,3.4),(3.4,6.6),(6.6,9.8),(9.8,13.),(13.,15.))):ys=np.linspace(a,b,5);p.lathe([(r(y),.55+y) for y in ys],30,col=band if i%2 else wall_,layer=CONC,rough=.8)
    p.lathe([(R1+.05,15.3),(R1+.8,15.7),(R1+.95,15.75),(R1+.95,15.95),(0,15.95)],30,col=trim,layer=0,rough=.6);rails(p,[(math.cos(a)*(R1+.85),math.sin(a)*(R1+.85)) for a in np.linspace(0,2*pi,17)],15.95,.95,IRON if fresh else '#6b6258',gap=.9)
    p.lathe([(1.25,15.95),(1.25,16.5),(1.2,16.5)],20,col=trim,rough=.6);p.lathe([(1.18,16.5),(1.18,18.1)],20,col=GLASS if fresh else '#3a4646',rough=.1,emit=.35 if lit else 0);[p.rod((math.cos(a)*1.2,16.5,math.sin(a)*1.2),(math.cos(a)*1.2,18.1,math.sin(a)*1.2),.035,seg=4,col=trim) for a in np.linspace(0,2*pi,11)[:-1]];p.lathe([(1.5,18.05),(1.5,18.2),(1.0,18.75),(.35,19.15),(.28,19.4),(0,19.5)],20,col=roof,rough=.45,metal=.3);p.sph(.24,(0,19.6,0),seg=10,ring=6,col=BRASS if fresh else '#7a6a48',metal=.8,rough=.35);p.rod((0,19.7,0),(0,20.8,0),.03,seg=5,col=IRON)
    for y,a in((3.2,.0),(7.2,.5),(11.,-.4)):
        with at(p,math.sin(a)*(r(y)-.04),.55+y,math.cos(a)*(r(y)-.04),a):window(p,0,0,0,.62,1.05,0,2,2,trim=trim,lit=.6 if fresh else 0,sill=True)
    with at(p,0,0,R0-.05):p.box(2.0,2.9,1.0,(0,1.9,.1),col=wall_,bev=.02);gable_(p,trim,roof);door(p,0,.55,.62,1.1,2.1,0,NAVY if fresh else '#6d6a5c',trim,True,False);[p.box(1.8,.55/3,.34*(3-i),(0,.55/3*(i+.5),.62+.17*(3-i)),col=STONE,layer=FLAG,bev=.01) for i in range(3)]
    with at(p,-7.2,0,-1.0,.12):   # the keeper's cottage
        W=6.4;D=4.6;base(p,W,D,.35,STONE);p.box(W,2.6,D,(0,1.65,0),col=wall_,layer=SIDING,bev=0,sub=1.5);gable(p,W,D,2.95,1.9,.35,roof if fresh else '#6d6a5c',endcol=wall_);door(p,0,.4,D/2+.03,1.0,2.05,0,NAVY if fresh else '#6d6a5c',trim,True,False);[window(p,x,1.1,D/2+.02,1.0,1.15,0,2,2,shut=NAVY if fresh else None,trim=trim,lit=.5 if fresh else 0) for x in(-2.0,2.0)];[window(p,sx*W/2,1.1,0,1.,1.15,sx*pi/2,2,2,trim=trim,lit=.5 if fresh else 0) for sx in(-1,1)];chimney(p,-2.1,3.6,-.6,2.0,.7,.6)
        if fresh:flowers(p,2.2,.5,-1.9,0,D/2+.45,['#f3ead8','#d6637b','#8fb0e0'],18,3);flowers(p,2.2,.5,1.9,0,D/2+.45,['#f3ead8','#d6637b','#8fb0e0'],18,4)
        else:[p.box(1.1,.14,.05,(x,1.6+k*.3,D/2+.1),(0,0,.12*(1-k*2)),col=GREYT,layer=TIMBER,bev=0,sub=0) for x in(-2.,2.) for k in(0,1)]
def base(p,w,d,h,col):p.box(w+.2,h,d+.2,(0,h/2,0),col=col,layer=FLAG,bev=0)
def gable_(p,trim,roof):
    with at(p,0,0,.1,pi/2):gable(p,1.1,2.1,3.3,.7,.14,roof,endcol=trim,endlayer=PAINT,vent=False)
@prop
def lhouse0(p):lh(p,'#c9c2b0','#a88d7c','#b5ad9a','#6b5f54',0,0)
@prop
def lhouse(p):lh(p,SEAW,'#2a4a6e',SEAW,'#8f2f27',1,1)
# ---------- the harbour
@prop(sea=True)
def dock7(p): # 7 m of floating walkway along z, 2.2 m wide
    p.box(2.2,.16,7.,(0,.52,0),col='#b9a382',layer=DECK,bev=.01,sub=2.);p.box(2.3,.18,7.,(0,.40,0),col=SEAW,bev=0,sub=2.);[p.box(1.9,.5,1.8,(0,.1,z),col='#56646c',rough=.7,bev=.05) for z in(-2.3,0,2.3)];pile(p,1.28,3.1,-2.,2.2,.15);pile(p,-1.28,-3.1,-2.,2.2,.15);p.box(.24,.95,.24,(.85,1.05,0),col=SEAW,bev=.02);p.box(.25,.1,.25,(.85,1.42,0),col='#ffe7bd',emit=.9,bev=0)
@prop(sea=True)
def finger(p): # a finger berth, 8 m along +x
    p.box(8.,.14,1.1,(5.1,.52,0),col='#b9a382',layer=DECK,turn=True,bev=.01,sub=2.);p.box(8.,.16,1.16,(5.1,.42,0),col=SEAW,bev=0,sub=2.);[p.box(1.4,.4,.9,(x,.12,0),col='#56646c',rough=.7,bev=.05) for x in(2.4,5.,7.8)];pile(p,9.2,0,-2.,2.0,.14);[p.box(.3,.08,.08,(x,.64,s*.45),col=IRON,bev=.01,sub=0) for x in(3.,7.) for s in(-1,1)]
@prop(sea=True)
def gangway(p): # from the quay down to the floating dock, along z, quay at -z
    p.sheet([(-.8,.60,2.6),(.8,.60,2.6),(.8,3.02,-3.2),(-.8,3.02,-3.2)],col='#b9a382',layer=DECK,double=True)
    for sx in(-1,1):
        for k in(0,1):p.rod((sx*.82,.62+k*.95,2.6),(sx*.82,3.04+k*.95,-3.2),.045,seg=6,col=SEAW)
        for i in range(8):t=i/7;y=.62+2.42*t;z=2.6-5.8*t;p.rod((sx*.82,y,z),(sx*.82,y+.95,z),.03,seg=5,col=SEAW)
@prop
def harbour(p): # the harbour master
    W=6.;D=4.4;base(p,W,D,.3,STONE);p.box(W,2.7,D,(0,1.65,0),col=SEAW,layer=SIDING,bev=0,sub=1.5);hip(p,W,D,3.0,1.3,.45,'#3f5870');door(p,-1.6,.35,D/2+.03,1.0,2.1,0,NAVY,SEAW,True,False);window(p,1.1,1.05,D/2+.02,2.6,1.3,0,4,2);[window(p,sx*W/2,1.05,0,1.6,1.25,sx*pi/2,3,2) for sx in(-1,1)]
    p.box(2.3,1.5,2.3,(.9,4.5,0),col=SEAW,bev=.02)
    for i in range(4):
        with at(p,.9,0,0,i*pi/2):p.box(2.0,.85,.05,(0,4.65,1.16),col=GLASS,rough=.15,emit=.8,bev=0,sub=0);[p.box(.05,.85,.06,(x,4.65,1.18),col=SEAW,bev=0,sub=0) for x in(-.5,0,.5)]
    with at(p,.9,0,0):hip(p,2.3,2.3,5.25,.7,.3,'#3f5870')
    p.cyl(.04,.07,6.5,(-3.9,3.25,1.8),seg=8,col=SEAW);p.rod((-4.9,4.9,1.8),(-2.9,4.9,1.8),.035,seg=5,col=SEAW)
    for i,c in enumerate(['#e8433a','#f2c23a','#3e7fd0',SEAW,'#22324e']):t=i/5;p.sheet([(-3.85+t*1.1,6.3-t*1.5,1.8),(-3.85+t*1.1,5.95-t*1.5,1.8),(-3.45+t*1.1,5.6-t*1.5,1.8),(-3.45+t*1.1,5.95-t*1.5,1.8)],double=True,col=c)
    for i in range(4):pile(p,-4.3+i*.4,2.9,-.2,.9,.14)
    for x,z,c in((3.9,1.7,'#e0a33a'),(4.5,1.1,'#3e7fd0'),(4.1,.5,RED)):p.cyl(.3,.3,.8,(x,.4,z),seg=12,col=c,rough=.6)
@prop
def beacon(p): # green light on the end of the breakwater
    p.cyl(.9,1.3,.8,(0,.4,0),seg=14,col=STONE,layer=CONC);p.cyl(.35,.55,3.2,(0,2.4,0),seg=14,col='#2f7d5a',rough=.5);p.cyl(.6,.6,.1,(0,4.0,0),seg=14,col=SEAW);p.cyl(.26,.26,.5,(0,4.3,0),seg=10,col='#9ff0be',emit=1.);p.lathe([(.4,4.55),(.1,4.85),(0,4.9)],12,col=SEAW)
def mast(p,z,h,y):p.cyl(.035,.06,h,(0,y+h/2,z),seg=7,col='#d8d4c8',metal=.5,rough=.35);[p.rod((-.5,y+h*q,z),(.5,y+h*q,z),.02,seg=4,col='#d8d4c8') for q in(.5,.75)]
def slooper(p,col,stripe,up):
    g=hull(p,9.2,2.9,1.0,.5,col,'#7a2f27',tr=.7,bow=.35,stripe=stripe,sheer=.3);saloon(p,1.7,3.2,.5,.98,.6,SEAW,.5,.45,.4,.8);p.box(1.5,.06,2.0,(0,.92,-2.6),col='#5f4a38',layer=DECK,bev=0);[p.box(.3,.34,2.1,(sx*.85,1.1,-2.6),col=TEAK,layer=TIMBER,bev=.02) for sx in(-1,1)];p.tube([(math.cos(t)*.42,1.5+math.sin(t)*.42,-3.1) for t in np.linspace(0,2*pi,15)[:-1]],.025,5,closed=True,col='#c9cdd0',metal=.8,rough=.25)
    mast(p,1.1,11.,1.5);p.rod((0,2.45,1.0),(0,2.35,-3.0),.05,seg=6,col='#d8d4c8');[p.rod((0,12.4,1.1),(x,1.0+(.3 if z>4 else 0),z),.012,seg=3,col='#b9bdbd') for x,z in((0,4.5),(-1.35,.8),(1.35,.8),(0,-4.4))];rails(p,[(-1.3,-4.4),(-1.42,-1.),(-1.3,1.6),(-.1,4.45)],1.05,.55,'#c9cdd0',gap=1.6);rails(p,[(1.3,-4.4),(1.42,-1.),(1.3,1.6),(.1,4.45)],1.05,.55,'#c9cdd0',gap=1.6)
    if up:
        n=7
        for k in range(2):
            T,A,B=[((0,12.2,1.0),(0,2.6,.95),(.55,2.5,-3.0)),((0,11.3,1.25),(.0,1.6,4.3),(.7,1.7,1.5))][k];T,A,B=map(np.array,(T,A,B));V=[];U=[]
            for i in range(n+1):
                for j in range(i+1):u=i/n;v=j/i if i else 0;q=T+(A-T)*u+(B-A)*u*v;q=q+np.array([.55*math.sin(pi*v)*math.sin(pi*u*.9),0,0]);V.append(q);U.append((q[2],q[1]))
            F=[];[F.append((i*(i+1)//2+j,(i+1)*(i+2)//2+j,(i+1)*(i+2)//2+j+1)) for i in range(n) for j in range(i+1)];[F.append((i*(i+1)//2+j,(i+1)*(i+2)//2+j+1,i*(i+1)//2+j+1)) for i in range(1,n) for j in range(i)];mesh(p,V,F,U,'#fbf8ee',0,.9);mesh(p,V,[f[::-1] for f in F],U,'#f1ecdc',0,.9)
    else:p.tube([(0,2.66,.9),(0,2.72,-1.),(0,2.6,-2.9)],[.16,.19,.11],7,col=NAVY,rough=.9)
@prop(sea=True)
def sloop(p):slooper(p,SEAW,NAVY,0)
@prop(sea=True)
def sloop2(p):slooper(p,'#27405c',SEAW,0)
@prop(sea=True)
def sailing(p):slooper(p,SEAW,RED,1)
@prop(sea=True)
def cruiser(p): # a motor boat, 8.5 m
    hull(p,8.4,2.9,1.05,.45,SEAW,'#22324e',tr=.92,bow=.45,stripe='#22324e',sheer=.25);saloon(p,2.1,3.0,.95,1.0,.6,SEAW,.55,.55,.34,.9);p.box(2.2,.07,2.6,(0,2.35,-.4),col=SEAW,rough=.4,bev=.02);[p.rod((sx*.95,1.1,-1.6),(sx*.95,2.35,-1.5),.03,seg=5,col='#c9cdd0',metal=.7,rough=.3) for sx in(-1,1)];p.box(2.0,.32,.55,(0,1.2,-3.5),col='#e9dfc8',bev=.06);p.box(1.9,.04,2.2,(0,1.02,-2.4),col=TEAK,layer=DECK,bev=0);rails(p,[(-1.2,.6),(-.9,2.4),(0,4.0),(.9,2.4),(1.2,.6)],1.2,.6,'#c9cdd0',gap=1.1)
@prop(sea=True)
def yacht(p): # 15 m, for the deep berths
    hull(p,15.,4.3,1.7,.7,SEAW,'#22324e',tr=.9,bow=.42,stripe=SEAW,sheer=.28,n=22);y=saloon(p,3.2,7.6,1.5,1.7,-.6,SEAW,.55,.5,.38,1.3);y2=saloon(p,2.5,4.0,1.3,y,-.6,SEAW,.55,.5,.38,1.1);p.box(3.3,.08,2.6,(0,y+.02,-3.3),col=TEAK,layer=DECK,bev=0);[p.box(.9,.36,.8,(sx*.9,y+.2,-3.6),col='#e9dfc8',bev=.08) for sx in(-1,1)];p.box(3.4,.05,2.9,(0,1.74,-5.7),col=TEAK,layer=DECK,bev=0);p.box(2.6,.42,.7,(0,1.95,-6.6),col='#e9dfc8',bev=.08);rails(p,[(-1.9,-2.),(-1.75,2.5),(-1.1,5.2),(0,7.1),(1.1,5.2),(1.75,2.5),(1.9,-2.)],1.95,.75,'#c9cdd0',gap=1.3);[p.rod((sx*1.0,y2,-.9),(sx*.3,y2+1.2,-1.4),.05,seg=5,col=SEAW) for sx in(-1,1)];p.cyl(.5,.5,.12,(0,y2+1.25,-1.4),seg=14,col=SEAW,rough=.4)
@prop(sea=True)
def launch(p): # the old launch: varnished, with a striped canopy, 14 m
    hull(p,14.,3.8,1.25,.6,'#8a4f2a','#22324e',tr=.72,bow=.4,stripe='#c98f55',sheer=.35,open_=.7,inner='#b98a5c',n=20);[p.box(.5,.42,7.6,(sx*1.25,.8,-1.2),col='#a5673a',layer=TIMBER,bev=.02) for sx in(-1,1)];[p.box(1.1,.42,.5,(0,.8,-4.2+i*1.9),col='#a5673a',layer=TIMBER,turn=True,bev=.02) for i in range(4)]
    [p.rod((sx*1.5,1.2,z),(sx*1.45,3.0,z),.035,seg=6,col=BRASS,metal=.8,rough=.3) for sx in(-1,1) for z in(-5.2,-2.4,.4,2.6)];n=17
    for i in range(n):
        a,b=-5.6+8.6*i/n,-5.6+8.6*(i+1)/n;c=NAVY if i%2==0 else SEAW
        for s in(-1,1):P=[(s*1.75,2.98,b),(s*1.75,2.98,a),(0,3.35,a),(0,3.35,b)];p.sheet(P[::s],double=True,col=c,rough=.9);p.sheet([(s*1.75,2.75,a),(s*1.75,2.75,b),(s*1.75,2.98,b),(s*1.75,2.98,a)],double=True,col=c,rough=.9)
    p.box(1.3,.9,.8,(0,1.5,3.4),col='#8a4f2a',layer=TIMBER,bev=.04);p.box(1.2,.5,.05,(0,2.15,3.7),(-.3,0,0),col=GLASS,rough=.1,bev=0);p.cyl(.16,.18,1.2,(0,1.6,4.7),seg=12,col=BRASS,metal=.85,rough=.25);[p.sph(.07,(s*1.72,2.68,-5.2+i*.95),seg=5,ring=4,col='#ffdf9e',emit=1.) for s in(-1,1) for i in range(9)];p.rod((0,1.2,-6.8),(0,2.6,-7.2),.03,seg=5,col=TEAK);p.sheet([(0,1.9,-7.0),(0,1.8,-7.9),(0,2.4,-8.),(0,2.55,-7.15)],double=True,col=RED)
def windowsrow(p):pass
@prop(sea=True)
def dinner(p): # the dinner yacht, 25 m
    hull(p,25.,6.2,2.1,.9,SEAW,'#22324e',tr=.86,bow=.5,stripe='#22324e',sheer=.25,n=24);y=saloon(p,5.0,16.,2.2,2.1,-1.6,SEAW,.45,.55,.28,1.6,lit=1.);p.box(5.3,.06,16.2,(0,y+.02,-1.7),col=TEAK,layer=DECK,bev=0);rails(p,[(-2.5,-9.6),(-2.5,3.6),(-1.6,5.7),(0,6.3),(1.6,5.7),(2.5,3.6),(2.5,-9.6),(-2.5,-9.6)],y+.05,.95,SEAW,gap=1.5);y2=saloon(p,3.4,5.0,2.0,y+.05,2.6,SEAW,.5,.5,.34,1.1,lit=.8);p.cyl(.5,.62,1.7,(0,y2+.7,1.0),seg=16,col=NAVY,rough=.45);p.cyl(.52,.52,.3,(0,y2+1.2,1.0),seg=16,col=BRASS,metal=.6,rough=.4);mast(p,3.6,4.,y2)
    for i in range(6):x=(-1.5,1.5)[i%2];z=-8.4+(i//2)*3.0;table(p,x,z,.5,y+.05,SEAW,SEAW);[chair(p,x+a,z,-a*1.9,y+.05,SEAW,NAVY) for a in(-.85,.85)]
    for s in(-1,1):[p.sph(.08,(s*2.45,y+2.0-.3*math.sin(pi*((i%4)+.5)/4),-9.4+i*.85),seg=5,ring=4,col='#ffdf9e',emit=1.) for i in range(12)];[p.rod((s*2.45,y,z),(s*2.45,y+2.1,z),.03,seg=5,col=SEAW) for z in(-9.6,-6.2,-2.8,.6)]
    p.box(4.9,.06,2.6,(0,2.14,-11.),col=TEAK,layer=DECK,bev=0);rails(p,[(-2.5,-9.8),(-2.4,-12.2),(2.4,-12.2),(2.5,-9.8)],2.15,.9,SEAW);rails(p,[(-2.7,4.5),(-1.9,8.5),(0,12.),(1.9,8.5),(2.7,4.5)],2.5,.8,SEAW,gap=1.6)
@prop(sea=True)
def marguerite(p): # three decks, two funnels, a band: 38 m
    hull(p,38.,8.4,2.6,1.1,'#22324e','#8f2f27',tr=.84,bow=.55,stripe=SEAW,sheer=.22,n=28);y=saloon(p,7.2,27.,2.4,2.6,-1.8,SEAW,.4,.55,.28,1.7,lit=1.);Y=[y]
    w=7.2
    for k,(l,ww) in enumerate(((21.,6.2),(11.,4.6))):
        p.box(w+.5,.06,l+6.5,(0,y+.03,-2.4),col=TEAK,layer=DECK,bev=0);h=l/2+3.2;q=w/2+.15;rails(p,[(-q,-2.4-h),(-q,-2.4+h-2.5),(-q*.6,-2.4+h),(q*.6,-2.4+h),(q,-2.4+h-2.5),(q,-2.4-h),(-q,-2.4-h)],y+.05,.95,SEAW,gap=1.7);[p.sph(.09,(s*q,y+1.9-.25*math.sin(pi*((i%4)+.5)/4),-2.4-h+.5+i*(2*h-3.5)/24),seg=5,ring=4,col='#ffdf9e',emit=1.) for s in(-1,1) for i in range(24)];[p.rod((s*q,y,z),(s*q,y+2.05,z),.035,seg=5,col=SEAW) for s in(-1,1) for z in np.linspace(-2.4-h,-2.4+h-2.5,7)];y=saloon(p,ww,l,2.2,y+.05,-1.6-k*.4,SEAW,.4,.55,.28,1.6,lit=1.);w=ww
    for z in(-5.2,-.8):p.cyl(.75,.95,3.4,(0,y+1.5,z),(-.10,0,0),seg=18,col='#c98f3a',rough=.5);p.cyl(.78,.78,.7,(0,y+2.9,z-.13),(-.10,0,0),seg=18,col='#1c2430',rough=.5)
    mast(p,4.6,6.5,y-.3);mast(p,-9.,6.,y-2.4);p.tube([(0,y+6.,4.6),(0,y+4.9,-2.),(0,y+3.4,-9.),(0,5.,-18.5)],.015,3,col=SEAW);p.tube([(0,y+6.,4.6),(0,4.2,17.)],.015,3,col=SEAW)
    for i in range(22):t=i/21;c=['#e8433a','#f2c23a','#3e7fd0',SEAW][i%4];z=4.6+12.2*t;yy=y+6.-(y+1.8)*t;p.sheet([(0,yy,z),(0,yy-.45,z+.1),(0,yy-.05,z+.42)],double=True,col=c)
    for s in(-1,1):
        for i in range(4):p.tube([(s*3.5,7.6,-11.5+i*4.4),(s*3.7,7.3,-10.+i*4.4),(s*3.5,7.6,-8.6+i*4.4)],[.1,.42,.1],8,col=SEAW,rough=.5)
    for i in range(4):p.cyl(.42,.42,.06,(s_:=(-1)**i*2.,Y[0]+.8,-14.+(i//2)*1.6),seg=14,col=SEAW)
    rails(p,[(-3.6,-15.4),(-3.3,-18.3),(3.3,-18.3),(3.6,-15.4)],2.7,.9,SEAW);rails(p,[(-3.9,9.),(-2.6,14.2),(0,18.),(2.6,14.2),(3.9,9.)],3.3,.9,SEAW,gap=1.8)
