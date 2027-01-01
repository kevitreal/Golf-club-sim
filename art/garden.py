# Parts for the mini golf garden drawn in putt.py: lawn, paths, water, hill, hedges and planting. Used at home, by the sea and in the city.
from arch import *
from putt import *
import putt
FELT='#2f7d4a';WATER='#4f9db0';SAND='#dcc998';SOIL='#5a4130';ROCK='#8f8777'
PINKS=['#d6637b','#f3ead8','#e0b23f','#b04a5a','#c79bd0']
def mesh(p,V,F,UV,col,layer=0,rough=1.,flat=False):
    V=np.array(V,float);F=np.array(F,int);UV=np.array(UV,float)
    if flat:UV=UV[F].reshape(-1,2);V=V[F].reshape(-1,3);F=np.arange(len(V)).reshape(-1,3)
    a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]];g=np.cross(b-a,c-a);N=np.zeros_like(V)
    for i in range(3):np.add.at(N,F[:,i],g)
    N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9);p.push(V,N,UV/TILE[layer],F,col,layer,rough,0.,0.,(0,0,0),(0,0,0))
def boulder(p,x,y,z,r,seed,col=ROCK,sc=(1,.72,1),n=14):
    import bmesh
    g=np.random.default_rng(abs(seed)+1);P=g.normal(0,1,(n,3));P/=np.linalg.norm(P,axis=1,keepdims=True);P*=g.uniform(.82,1.08,(n,1))*r*np.array(sc);bm=bmesh.new();[bm.verts.new(q) for q in P];bmesh.ops.convex_hull(bm,input=bm.verts);bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS');bmesh.ops.triangulate(bm,faces=bm.faces);bm.verts.index_update();V=np.array([v.co[:] for v in bm.verts]);F=[]
    for f in bm.faces:
        i=[v.index for v in f.verts];n_=np.cross(V[i[1]]-V[i[0]],V[i[2]]-V[i[0]]);F.append(i if n_@(V[i].mean(0))>0 else i[::-1])
    bm.free();V=V+np.array((x,y,z));mesh(p,V,F,np.c_[V[:,0]+V[:,1]*.5,V[:,2]+V[:,1]*.5],tint(col,g.uniform(.88,1.14)),CONC,flat=True)
def flat(p,P,y,col,layer=TURF,rough=1.,th=.06):p.extrude([(a,-b) for a,b in P],th,(0,y-th/2,0),(-pi/2,0,0),col=col,layer=layer,rough=rough)
def sweep(p,line,prof,col,layer=0,rough=1.,closed=False,wob=0.,seed=1):
    """a cross-section (offset to the right of the line, height) drawn along a curve on the ground"""
    Q=np.array(line,float);n=len(Q);T=np.roll(Q,-1,0)-np.roll(Q,1,0) if closed else np.gradient(Q,axis=0);T/=np.maximum(np.linalg.norm(T,axis=1,keepdims=True),1e-9);M=np.c_[-T[:,1],T[:,0]];s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))];m=n if closed else n-1;t=TILE[layer]
    if closed:s=np.r_[s,s[-1]+np.linalg.norm(Q[0]-Q[-1])]
    V=[];N=[];U=[];F=[];acc=0
    for (a,ya),(b,yb) in zip(prof,prof[1:]):
        L=math.hypot(b-a,yb-ya);nu,nv=-(yb-ya)/L,(b-a)/L;o=len(V)
        for i in range(m+1):
            j=i%n
            for u,y,k in((a,ya,0),(b,yb,L)):q=Q[j]+M[j]*u;V.append((q[0],y,q[1]));N.append((M[j][0]*nu,nv,M[j][1]*nu));U.append(((acc+k)/t,s[i]/t))
        for i in range(m):k=o+2*i;F+=[(k,k+1,k+3),(k,k+3,k+2)]
        acc+=L
    V=np.array(V)
    if wob:V=V+np.sin(V@np.array([[7.1,3,5],[2,9,4.4],[6.3,1.7,8]])+seed)*wob*(V[:,1:2]>.05)
    p.push(V,N,U,F,col,layer,rough,0.,0.,(0,0,0),(0,0,0))
def hedgeline(p,line,w=.5,h=.62,col=LEAF,seed=1):
    a=w/2;sweep(p,line,[(-a,0),(-a,h-.09),(-a+.1,h),(a-.1,h),(a,h-.09),(a,0)],col,HEDGE,wob=.03,seed=seed)
    for q in(line[0],line[-1]):ball(p,a*1.35,q[0],h*.55,q[1],col,10,(1,1.05,1))
def paths(p,R,col='#b39a78',layer=FLAG,kerb='#efe6cf',y=.05):
    for k,L in enumerate(R):
        sweep(p,L,[(-PWD-.11,0),(-PWD-.11,y-.005),(PWD+.11,y-.005),(PWD+.11,0)],kerb,CONC,.9)
    for k,L in enumerate(R):sweep(p,L,[(-PWD,y+.004*k+.006),(PWD,y+.004*k+.006)],col,layer,.95)
def dome(p,x,y,z,r,hk=.62,col=LEAF,seg=7):p.lathe([(r,0),(r*.86,r*hk*.55),(r*.48,r*hk*.9),(0,r*hk)],seg,(x,y-.01,z),col=col,layer=HEDGE)
def orb(p,r,x,y,z,col=LEAF,seg=8,sc=(1,1,1)):p.sph(r,(x,y,z),seg=seg,ring=5,sc=sc,col=col,layer=HEDGE)
def clump(p,x,z,r,cols,seed=1,y=.05,leaf=LEAF2):   # a low cushion of leaves with flower heads on it
    g=np.random.default_rng(seed);dome(p,x,y,z,r,.66,tint(leaf,g.uniform(.86,1.12)));n=int(4+r*10)
    for k in range(n):
        a,q=g.uniform(0,2*pi),math.sqrt(g.uniform(0,1))*r*.9;h=.66*math.sqrt(max(0,r*r-q*q))+.02;s=g.uniform(.08,.13);c=np.array((x+math.cos(a)*q,y+h,z+math.sin(a)*q));u=g.uniform(0,2);tx,tz=math.cos(a)*q/r*.7,math.sin(a)*q/r*.7;p.sheet([tuple(c+np.array((math.cos(t)*s,-(math.cos(t)*tx+math.sin(t)*tz)*s,math.sin(t)*s))) for t in -(np.arange(4)*pi/2+u)],col=cols[int(g.integers(len(cols)))],rough=.9)
def grass(p,x,z,r=.3,h=.7,seed=1,col='#a8a860'):   # a tuft of tall ornamental grass
    g=np.random.default_rng(seed)
    for k in range(9):a=g.uniform(0,2*pi);q=g.uniform(.5,1)*r;c,s=math.cos(a),math.sin(a);H=h*g.uniform(.7,1.1);w=.035;p.sheet([(x-s*w,.03,z+c*w),(x+s*w,.03,z-c*w),(x+c*q,H,z+s*q)],double=True,col=tint(col,g.uniform(.8,1.15)),rough=1.)
def cloudtree(p,x,z,r=1.,h=2.6,seed=1,col=LEAF):   # a small clipped tree: bent trunk, round cushions of leaves
    g=np.random.default_rng(seed);a=g.uniform(0,2*pi);b=(x+math.cos(a)*.18,h*.55,z+math.sin(a)*.18);p.tube([(x,0,z),(x-math.cos(a)*.08,h*.3,z-math.sin(a)*.08),b],[.1,.075,.055],6,col='#6f5640',rough=.95)
    for k in range(5):
        t=a+k*2.4;q=0 if k==0 else r*.58;y=h*.80 if k==0 else h*(.56+.07*(k%3));R=r*(.66 if k==0 else g.uniform(.44,.56));p.sph(R,(b[0]+math.cos(t)*q,y,b[2]+math.sin(t)*q),seg=8,ring=5,sc=(1,.78,1),col=tint(col,g.uniform(.88,1.14)),layer=HEDGE)
        if k:p.rod(b,(b[0]+math.cos(t)*q,y-.1,b[2]+math.sin(t)*q),.035,seg=5,col='#6f5640')
def cone(p,x,z,h=1.5,r=.42,col=LEAF):p.cyl(.05,.05,.2,(x,.1,z),seg=6,col='#6f5640');p.lathe([(r*.8,.14),(r,.28),(r*.62,h*.55),(.05,h),(0,h)],9,(x,0,z),col=col,layer=HEDGE)
def spiral(p,x,z,h=1.6,col=LEAF):   # three balls on one stem
    p.cyl(.05,.05,h,(x,h/2,z),seg=6,col='#6f5640')
    for y,r in((.34,.36),(.86,.28),(1.28,.2)):orb(p,r*h/1.5,x,y*h/1.5+.05,z,col,10)
def bed(p,x,z,r,seed=1,cols=PINKS,tree=True,leaf=LEAF):
    g=np.random.default_rng(seed);a0=g.uniform(0,6);R=lambda t:r*(.92+.10*math.sin(2*t+a0)+.05*math.sin(3*t+2*a0));flat(p,[(x+math.cos(t)*R(t),z+math.sin(t)*R(t)) for t in np.linspace(0,2*pi,max(9,int(r*14)))[:-1]],.055,SOIL,0,1.,.05);c=[cols[seed%len(cols)],cols[(seed+2)%len(cols)]];at_=lambda q,t:(x+math.cos(t)*q,z+math.sin(t)*q)
    if r>1.05:
        if tree:cloudtree(p,x,z,min(1.25,r*.8),2.2+.5*r,seed,leaf)
        else:orb(p,.55,x,.42,z,leaf,11)
        n=int(5+r*2)
        for k in range(n):
            q=at_(r*.66,a0+k*2*pi/n)
            if k%3==2:orb(p,r*.25,q[0],.2,q[1],[LEAF,LEAF2,'#6b8f4a'][(k+seed)%3],9)
            else:clump(p,*q,r*.27,c if k%3 else c[:1],seed*7+k)
    elif r>.66:
        s=seed%4
        if s==0:spiral(p,x,z,1.35,leaf)
        elif s==1:cone(p,x,z,1.5,.36,leaf)
        elif s==2:orb(p,r*.5,x,.34,z,leaf,10)
        else:boulder(p,x,.14,z,r*.5,seed);grass(p,x+r*.3,z-r*.3,.28,.8,seed)
        n=4 if r<.85 else 5
        for k in range(n):clump(p,*at_(r*.62,a0+k*2*pi/n),r*.28,c,seed*5+k)
    elif seed%3==0:boulder(p,x,.08,z,r*.6,seed);clump(p,x+r*.4,z+r*.35,r*.42,c,seed);grass(p,x-r*.3,z-r*.3,.24,.62,seed)
    else:
        for k in range(3):clump(p,*at_(r*.42,a0+k*2.1),r*.48,c if k else c[:1],seed*3+k,leaf=[LEAF2,'#6b8f4a',LEAF][k])
def ribbon(p,L,w,y=.065):sweep(p,L,[(-w,y),(w,y)],WATER,0,.07)
def banks(p,line,w,seed=1,step=.62,r=.2,closed=False,skip=()):   # stones along the water
    Q=np.array(line);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))];i=0
    for d in np.arange(.2,s[-1],step):
        k=min(len(Q)-2,int(np.searchsorted(s,d))-1 if d>0 else 0);k=max(0,k);t=(d-s[k])/max(1e-6,s[k+1]-s[k]);c=Q[k]+(Q[k+1]-Q[k])*t;v=Q[k+1]-Q[k];v=v/np.linalg.norm(v);m=np.array([-v[1],v[0]])
        for e in((1,) if closed else (-1,1)):
            i+=1;q=c+m*e*w;h=math.sin(i*12.9898+seed)*43758.5;h-=math.floor(h)
            if any(math.hypot(q[0]-x,q[1]-z)<b for x,z,b in skip):continue
            boulder(p,q[0]+(h-.5)*.16,.05,q[1]+(h-.5)*.12,r*(.75+.65*h),i+seed,n=11)
def hill(p,top=2.0,seed=3,col=ROCK,green=True):   # a hill of rock with plants in the cracks and a flat top at (0,-8.8)
    g=np.random.default_rng(seed);C=[(0,-8.8)]
    flat(p,HILL,.08,tint(SOIL,1.1),0,1.,.08);B=[(x*.92+.0,z+(-8.3-z)*.08) for x,z in HILL[::2]]
    for i,(x,z) in enumerate(B):
        if abs(x-.1)<.75 and z>-6:continue
        boulder(p,x,.28,z,g.uniform(.5,.78),i+seed,sc=(1,.85,1),col=col)
    for i,(x,z) in enumerate(HILL[1::3]):
        if abs(x*.62-.1)<.9 and z>-6.5:continue
        boulder(p,x*.62,.8,z+(-8.5-z)*.32,g.uniform(.66,.9),i+40+seed,sc=(1,.9,1),col=tint(col,1.05))
    for i,(x,z) in enumerate(((-.5,-9.7),(.6,-9.4),(-.6,-8.1),(.55,-7.9),(-.75,-6.9),(.85,-6.8),(0,-10.6))):boulder(p,x,top-.75,z,.95,i+70+seed,sc=(1,.78,1),col=tint(col,1.08),n=18)
    p.cyl(1.35,1.6,.5,(0,top-.24,-8.8),seg=14,col=tint(col,1.05),layer=CONC)
    if green:
        for i,(x,y,z,r) in enumerate(((-1.35,.95,-10.9,.42),(1.25,1.0,-10.6,.4),(-1.5,1.0,-7.0,.36),(1.45,1.0,-7.3,.38),(-.9,.8,-5.5,.34),(1.0,.75,-5.3,.3),(.1,1.35,-11.6,.4),(-1.75,.6,-9.,.3),(1.8,.55,-8.9,.3))):
            if i%2:orb(p,r,x,y,z,[LEAF,LEAF2][i%4//2],9,(1,.8,1))
            else:clump(p,x,z,r,[PINKS[i%5],PINKS[(i+1)%5]],i+5,y)
def pads(p,P):   # lily pads, some in flower
    for i,(x,z,r) in enumerate(P):
        p.cyl(r,r,.012,(x,.078,z),(0,i,0),seg=9,col=['#4f8a4a','#5f9a4f','#3f7a44'][i%3],rough=.6)
        if i%3==0:p.lathe([(.05,0),(.12,.07),(.05,.06),(0,.03)],7,(x+r*.2,.08,z),col=['#f6e6ea','#eeb3c4'][i%2],rough=.7)
def gazebo(p,x,z,r=1.25,roof=GREEN):
    with at(p,x,0,z):
        p.cyl(r+.1,r+.14,.16,(0,.1,0),seg=8,col=STONE,layer=CONC);p.cyl(r,r,.02,(0,.19,0),seg=8,col='#b08a5e',layer=TIMBER)
        for i in range(8):
            a=pi/8+i*pi/4;q=(math.cos(a)*(r-.08),math.sin(a)*(r-.08));p.box(.09,2.0,.09,(q[0],1.2,q[1]),(0,-a,0),col=WHITE,bev=0,sub=0)
            if i not in(1,2):b=a+pi/4;e=(math.cos(b)*(r-.08),math.sin(b)*(r-.08));[p.rod((q[0],y,q[1]),(e[0],y,e[1]),.025,seg=4,col=WHITE) for y in(.45,.85)]
        p.tube([(math.cos(pi/8+i*pi/4)*(r-.02),2.2,math.sin(pi/8+i*pi/4)*(r-.02)) for i in range(8)],.06,4,closed=True,col=WHITE);p.lathe([(r+.22,2.2),(r*.62,2.62),(.22,3.02),(.16,3.05)],8,(0,0,0),(0,pi/8,0),col=roof,layer=ROOF,smooth=False);p.sph(.13,(0,3.14,0),seg=8,ring=6,col=BRASS,metal=.85,rough=.3)
def rosearch(p,x,z,ry,w=.95,h=2.3,seed=1,cols=('#d6637b','#f3c6cf','#f3ead8'),d=.3):   # white hoop smothered in roses, walk through along z
    g=np.random.default_rng(seed)
    with at(p,x,0,z,ry):
        P=[(-w,0),(-w,h-w)]+[(-w*math.cos(a),h-w+w*math.sin(a)) for a in np.linspace(0,pi,9)[1:-1]]+[(w,h-w),(w,0)]
        for s in(-d,d):p.tube([(a,b,s) for a,b in P],.03,5,col=WHITE)
        for i in range(13):
            t=i/12;k=t*(len(P)-1);j=min(len(P)-2,int(k));f=k-j;a=P[j][0]+(P[j+1][0]-P[j][0])*f;b=P[j][1]+(P[j+1][1]-P[j][1])*f;r=g.uniform(.17,.25);p.sph(r,(a,max(.16,b),g.uniform(-.08,.08)),seg=6,ring=4,sc=(1,1,1.5),col=tint(LEAF2,g.uniform(.85,1.1)),layer=HEDGE)
            for q in range(3):u,v=g.uniform(0,6),g.uniform(-1,1);p.sph(.07,(a+math.cos(u)*r*.9,max(.2,b+abs(math.sin(u))*r*.9),v*r*1.2),seg=4,ring=2,col=cols[int(g.integers(len(cols)))])
def seat(p,x,z,ry):   # white garden bench
    with at(p,x,0,z,ry):p.box(1.3,.05,.4,(0,.42,0),col=WHITE,bev=.01,sub=0);p.box(1.3,.34,.05,(0,.7,-.19),(-.12,0,0),col=WHITE,bev=.01,sub=0);[p.box(.06,.42,.38,(s*.55,.21,0),col=WHITE,bev=0,sub=0) for s in(-1,1)]
def along(i,t):   # a point on lane i (from 1) at t of its length, and which way it runs
    Q=OUT[i-1][0];k=t*(len(Q)-1);j=min(len(Q)-2,int(k));c=Q[j]+(Q[j+1]-Q[j])*(k-j);d=Q[min(len(Q)-1,j+1)]-Q[max(0,j-1)];return float(c[0]),float(c[1]),math.atan2(d[0],d[1])
def rim(step=.5):   # the garden's edge as evenly spaced points, starting left of the entrance and ending right of the kiosk
    Q=np.array(EDGE+EDGE[:1]);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))];d=np.arange(0,s[-1],step);P=np.c_[np.interp(d,s,Q[:,0]),np.interp(d,s,Q[:,1])];k=int(np.argmin(np.hypot(P[:,0]-2.9,P[:,1]+27.8)));P=np.roll(P,-k,0);e=int(np.argmin(np.hypot(P[:,0]-8.6,P[:,1]+25.5)));return P[:e+1]
def border(p,P,seed=1,col=LEAF,cols=PINKS,runs=(19,23,17,26,21)):   # hedge in long curves with flowers in the breaks
    i=0;k=seed
    while i<len(P)-4:
        n=min(runs[k%len(runs)],len(P)-1-i);hedgeline(p,P[i:i+n+1],col=col,seed=k);i+=n
        for j in(1,2.4):
            if i+j<len(P)-1:q=P[i+int(j)]+(P[i+int(j)+1]-P[i+int(j)])*(j%1);clump(p,q[0],q[1],.45,[cols[(k+int(j))%len(cols)],cols[(k+2)%len(cols)]],k*3+int(j))
        i+=3;k+=1
