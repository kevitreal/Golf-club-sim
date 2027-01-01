# Trees for a high camera: leaf cards lie along the crown so they read from above. Two levels of detail each. Leaf atlas: broad A (0,.5) broad B (.5,.5) pine A (0,0) pine B (.5,0)
import numpy as np,math,json,base64,os
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../assets/')
Q=[(0,.5),(.5,.5),(0,0),(.5,0)]
class Tree:
    def __init__(s):s.V=[];s.N=[];s.U=[];s.C=[];s.F=[]
    def tube(s,P,R,n=6):
        P=[np.array(p,float) for p in P];b=len(s.V)
        for i,p in enumerate(P):
            d=P[min(i+1,len(P)-1)]-P[max(i-1,0)];d/=np.linalg.norm(d);a=np.cross(d,(.3,.05,.9));a/=np.linalg.norm(a);c=np.cross(d,a)
            for k in range(n+1):t=k*2*math.pi/n;o=a*math.cos(t)+c*math.sin(t);s.V.append(p+o*R[i]);s.N.append(o);s.U.append((k/n,i*.6));s.C.append((.75,0))
        for i in range(len(P)-1):
            for k in range(n):q=b+i*(n+1)+k;s.F+=[(q,q+1,q+n+2),(q,q+n+2,q+n+1)]
    def card(s,c,n,spin,L,W,q,ao,droop=.0,nn=None):
        n=n/np.linalg.norm(n);u=np.cross(n,(0,1,0) if abs(n[1])<.95 else (1,0,0));u/=np.linalg.norm(u);v=np.cross(n,u);d=u*math.cos(spin)+v*math.sin(spin);sd=np.cross(d,n);b=len(s.V);u0,v0=Q[q];nn=n if nn is None else nn
        for t in(0,1):
            for g in(-1,1):s.V.append(c+d*(t-.5)*L+sd*g*W/2-n*droop*abs(t-.5)*2*L*.25);k=nn*1.+(d*(t-.5)*.5+sd*g*.28);s.N.append(k/np.linalg.norm(k));s.U.append((u0+.25+g*.242,v0+.01+t*.48));s.C.append((ao,1))
        s.F+=[(b,b+1,b+3),(b,b+3,b+2)]
def broad(seed,H,R,RY,n,size,q0,trunk=.03,y0=.38,lobes=9):
    r=np.random.default_rng(seed);T=Tree();cy=H-RY*.96;L=r.normal(0,1,(lobes,3));L[:,1]=abs(L[:,1])*.8;L/=np.linalg.norm(L,axis=1,keepdims=True)
    T.tube([(0,-.3,0),(.02*H,H*.2,0),(.0,cy,.01*H)],[H*trunk*1.35,H*trunk,H*trunk*.55],7)
    for k in range(4):a=k*1.7+seed;T.tube([(0,H*.24,0),(math.cos(a)*R*.35,cy-.1*RY,math.sin(a)*R*.35),(math.cos(a)*R*.62,cy+.15*RY,math.sin(a)*R*.62)],[H*trunk*.6,H*trunk*.4,.03],5)
    for i in range(n):
        u=1-1.62*((i+.5)/n);a=i*2.39996+seed;sq=math.sqrt(max(0,1-u*u));o=np.array([math.cos(a)*sq,u,math.sin(a)*sq]);lump=.80+.26*max(0,(L@o).max()-.6)/.4;inn=1. if i%4 else .72;P=np.array([o[0]*R,o[1]*RY,o[2]*R])*lump*inn+np.array([0,cy,0]);nr=np.array([o[0],o[1]*1.1+.25,o[2]]);jit=nr+r.normal(0,.30,3);ao=(.42+.58*np.clip((lump*inn-.55)/.45,0,1))*(.62+.38*np.clip(u+.55,0,1));s=size*r.uniform(.85,1.2);T.card(P,jit,r.uniform(0,6.28),s,s,q0 if r.random()<.7 else 1-q0,ao,.5,nr/np.linalg.norm(nr))
    return T
def pine(seed,H,W,tiers,per,q=2):
    r=np.random.default_rng(seed);T=Tree();T.tube([(0,-.3,0),(0,H*.5,0),(0,H*.97,0)],[H*.018,H*.012,.03],6);k=0
    for t in range(tiers):
        f=t/(tiers-1);y=H*(.14+.80*f);R=W*(1-f)**.85*(1 if t%2==0 else .84)+.35;n=max(3,int(per*(1-.55*f)))
        for i in range(n):
            k+=1;a=k*2.39996+r.normal(0,.1);d=np.array([math.cos(a),0,math.sin(a)]);dn=-.32+.25*f;dr=np.array([d[0],dn,d[2]]);dr/=np.linalg.norm(dr);nr=np.array([d[0]*.35,1.,d[2]*.35]);nr/=np.linalg.norm(nr);b=len(T.V);sd=np.cross(nr,dr);sd/=np.linalg.norm(sd);L=R*r.uniform(.92,1.1);w=L*.78+.3;u0,v0=Q[q];ao=.55+.45*f
            for tt in(0,1):
                for g in(-1,1):T.V.append(np.array([0,y,0])+dr*L*tt+sd*g*w/2-np.array([0,.16*abs(g)*w*.4,0]));m=nr+d*.55*tt+sd*g*.3;T.N.append(m/np.linalg.norm(m));T.U.append((u0+.25+g*.242,v0+.01+tt*.48));T.C.append((ao*(.62+.38*tt),1))
            T.F+=[(b,b+1,b+3),(b,b+3,b+2)]
    for a in(0,1.57):
        b=len(T.V);u0,v0=Q[q]
        for tt in(0,1):
            for g in(-1,1):T.V.append(np.array([math.cos(a)*g*.45,H*(.90+.13*tt),math.sin(a)*g*.45]));T.N.append(np.array([0,1.,0]));T.U.append((u0+.25+g*.242,v0+.01+tt*.48));T.C.append((1,1))
        T.F+=[(b,b+1,b+3),(b,b+3,b+2)]
    return T
def mont(seed,H,R,RY,n,size):   # sea cypress: bent by the wind, with flat shelves of green
    r=np.random.default_rng(seed);T=Tree();T.tube([(0,-.3,0),(.35,H*.25,.1),(1.1,H*.5,.15),(1.9,H*.78,0)],[H*.05,H*.038,H*.028,H*.014],7);S=[(1.9,H*.86,0,R*.72),(-.6,H*.74,1.1,R*.56),(3.6,H*.72,-.6,R*.6),(1.4,H*.66,-2.0,R*.5),(2.6,H*.62,2.0,R*.48)]
    for x,y,z,q in S[1:]:T.tube([(.7,H*.40,.1),((x+.7)/2,(y+H*.40)/2-.1,z/2),(x,y-.15,z)],[H*.022,H*.015,.04],5)
    w=np.array([s[3]**2 for s in S]);w/=w.sum()
    for k,(x,y,z,q) in enumerate(S):
        m=int(n*w[k]+.5)
        for i in range(m):a=i*2.39996+seed;f=math.sqrt((i+.5)/m);P=np.array([x+math.cos(a)*q*f*1.12,y+RY*(1-f*f)*.55+r.normal(0,.12),z+math.sin(a)*q*f]);o=np.array([math.cos(a)*f*.7,1.,math.sin(a)*f*.7]);s=size*r.uniform(.85,1.2);T.card(P,o+r.normal(0,.22,3),r.uniform(0,6.28),s,s*.9,2+i%2 if i%3 else 1,(.66+.34*(1-f*.5))*(.74+.26*(k==0)),.5,o/np.linalg.norm(o))
    return T
def column(seed,H,R,n,size):
    r=np.random.default_rng(seed);T=Tree();T.tube([(0,-.2,0),(0,H*.3,0)],[.14,.1],6)
    for i in range(n):
        f=(i+.5)/n;y=H*(.06+.93*f);a=i*2.39996;rad=R*min(1,2.6*(1-f)**.75)*min(1,.62+f*2.2);o=np.array([math.cos(a),.18+.6*f*f,math.sin(a)]);P=np.array([math.cos(a)*rad*.72,y,math.sin(a)*rad*.72]);T.card(P,o+r.normal(0,.12,3),math.pi/2+r.normal(0,.25),size*1.25,size,2+i%2,.6+.4*f,.3,o/np.linalg.norm(o))
    return T
def tiny(seed,H,R,RY,n,size,q0,y0=.5):   # for the town far outside the club: about forty triangles
    r=np.random.default_rng(seed);T=Tree();cy=H-RY;T.tube([(0,-.3,0),(0,cy,0)],[H*.035,H*.022],4)
    for i in range(n):
        u=1-1.5*((i+.5)/n);a=i*2.39996+seed;sq=math.sqrt(max(0,1-u*u));o=np.array([math.cos(a)*sq,u,math.sin(a)*sq]);P=np.array([o[0]*R*.74,o[1]*RY*.8+cy,o[2]*R*.74]);nr=o+np.array([0,.35,0]);s=size*r.uniform(.9,1.15);T.card(P,nr+r.normal(0,.16,3),r.uniform(0,6.28),s,s,q0 if r.random()<.7 else 1-q0,.5+.5*np.clip(u+.55,0,1),.6,nr/np.linalg.norm(nr))
    return T
def spruce(H,R,n=7):   # a fir for the town: three skirts of needles, one over the other
    T=Tree();T.tube([(0,-.3,0),(0,H*.3,0)],[H*.022,H*.018],4);u0,v0=Q[1]
    for t,(a,b,r) in enumerate(((.10,.50,1.),(.32,.76,.78),(.58,1.,.5))):
        for i in range(n):
            A=[(i+k)*2*math.pi/n+t*.4 for k in(0,.5,1)];ring=[np.array([math.cos(q)*R*r*w,H*a-(.35 if w>.9 else 0),math.sin(q)*R*r*w]) for q,w in zip(A,(1.,.80,1.))];top=np.array([0,H*b,0]);c=len(T.V);d=np.array([math.cos(A[1]),.75,math.sin(A[1])]);d/=np.linalg.norm(d)
            for p,(x,y),ao in((ring[0],(-.10,-.1),.52+.1*t),(ring[1],(0,-.13),.46+.1*t),(ring[2],(.10,-.1),.52+.1*t),(top,(0,.12),.88+.06*t)):T.V.append(p);T.N.append(d);T.U.append((u0+.25+x,v0+.25+y));T.C.append((ao,1))
            T.F+=[(c,c+3,c+1),(c+1,c+3,c+2)]
    return T
S={'oakA':broad(3,10.5,5.2,3.9,190,2.7,0),'oakB':broad(8,12.5,5.6,4.7,215,2.9,1),'oakC':broad(5,8.6,4.7,3.2,160,2.4,0,lobes=7),'orn':broad(11,5.2,2.5,1.9,150,1.55,0,.028,.4),'pineA':pine(1,15,3.9,13,9,2),'pineB':pine(4,18.5,4.2,15,9,3),'pineC':pine(7,11.5,3.3,11,8,2),'cyp':column(2,7.4,.95,110,1.0),'mont':mont(6,8.2,5.4,2.2,170,2.1),
 'oakA_':broad(3,10.5,5.2,3.9,54,4.7,0),'oakB_':broad(8,12.5,5.6,4.7,58,5.1,1),'oakC_':broad(5,8.6,4.7,3.2,48,4.3,0,lobes=7),'orn_':broad(11,5.2,2.5,1.9,44,2.5,0,.028,.4),'pineA_':pine(1,15,3.9,7,6,2),'pineB_':pine(4,18.5,4.2,8,6,3),'pineC_':pine(7,11.5,3.3,6,6,2),'cyp_':column(2,7.4,.95,34,1.75),'mont_':mont(6,8.2,5.4,2.2,48,3.9),
 'elmA':tiny(21,9.5,4.4,3.6,17,5.6,0),'elmB':tiny(22,11.5,4.6,4.5,19,6.,1),'elmC':tiny(23,6.2,3.2,2.5,14,4.2,0),'firA':spruce(12.5,3.1)}
buf=bytearray();H={}
def put(a):
    while len(buf)%4:buf.append(0)
    o=len(buf);buf.extend(a.tobytes());return o
for k,t in S.items():
    V=np.array(t.V);N=np.array(t.N);U=np.array(t.U);C=np.array(t.C);F=np.array(t.F);n=len(V);N/=np.linalg.norm(N,axis=1,keepdims=True)
    lf=C[:,1]>0;a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]];g=np.cross(b-a,c-a);bad=(g*N[F].sum(1)).sum(1)<0;F[bad]=F[bad][:,::-1];sc=float(np.abs(V).max())*1.001;um=float(np.abs(U).max());bark=np.array([.30,.235,.175])
    col=np.c_[np.tile(np.sqrt(bark**2.2),(n,1)),np.full(n,.95)];lay=np.c_[np.where(lf,255,2),np.zeros(n),np.zeros(n),np.round(np.clip(C[:,0],0,1)*255)]
    H[k]=dict(n=n,i=int(F.size),s=round(sc,5),u=round(um,5),b=0,pos=put(np.c_[np.round(V/sc*32767),np.zeros(n)].astype(np.int16)),nrm=put(np.c_[np.round(N*127),np.zeros(n)].astype(np.int8)),uv=put(np.round(U/um*32767).astype(np.int16)),col=put(np.round(col*255).astype(np.uint8)),lay=put(lay.astype(np.uint8)),ix=put(F.ravel().astype(np.uint16)));print(k,n,len(F))
json.dump({'h':H,'b':base64.b64encode(buf).decode()},open(A+'trees.json','w'),separators=(',',':'));print(len(buf))
