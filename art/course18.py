# The plan of the valley's eighteen: where every hole runs, its green, its bunkers, the lakes and the cart path. land.py and extra.py draw from it.
# x right, z towards the camera. Run on its own it draws a quick map: python art/course18.py out.png [claims.txt]
import numpy as np,json,math,os,subprocess
H_=os.path.dirname(os.path.abspath(__file__))
# The front nine goes once round the land east of the range and the back nine once round the land to the west. Both run along behind the range, and both come home to the clubhouse.
# par, points from tee to green, half the width of the fairway, green (half length, half width, turn), cart path side (1 is the right of play seen from above with z down)
# bunkers: ('g', bearing round the green from the front, half length, half width, kind) and ('f', how far along, side, half length, half width, kind)
HOLES=[
 (4,[(72,-25),(146,-31),(222,-60)],9.5,(9.5,7.2,.3),-1,[('g',60,5,2.3,2),('g',-100,4,2,0),('f',.56,1,6,2.6,2),('f',.64,1,3,1.9,0)]),
 (3,[(244,-77),(312,-106)],6.5,(10,7.5,-.5),1,[('g',35,4.6,2.1,2),('g',150,4.4,2.2,0),('g',-120,3.6,2,0)]),
 (4,[(334,-92),(325,-20),(336,76)],9.5,(9.5,8,.6),1,[('g',70,5.2,2.3,2),('g',-65,3.8,2,0),('f',.50,-1,6.5,2.7,2),('f',.60,-1,3.2,2,0)]),
 (4,[(342,98),(336,158),(286,199)],9,(8.6,7.4,.2),-1,[('g',50,3.2,2.2,1),('g',-50,3,2.1,1),('g',170,4.8,2,2),('f',.52,1,5.4,2.5,2)]),
 (5,[(262,211),(204,195),(142,206),(86,198),(30,200)],9.5,(9.5,7.6,0),1,[('g',75,5,2.2,2),('g',-60,3.8,2,0),('f',.34,1,6.4,2.7,2),('f',.62,-1,5.6,2.5,2),('f',.68,-1,3,1.9,0)]),
 (3,[(56,181),(84,117)],6.5,(8.4,7.6,1.2),1,[('g',20,3,2.2,1),('g',80,3.2,2.2,1),('g',-75,5,2.2,2)]),
 (5,[(82,95),(142,112),(212,150),(277,145)],9.5,(9.5,8,.4),-1,[('g',-70,5,2.3,2),('g',110,4,2,0),('f',.33,1,6.2,2.6,2),('f',.66,-1,5.6,2.5,2)]),
 (4,[(300,124),(283,58),(237,4)],9.5,(9.5,7.6,.9),-1,[('g',65,4.8,2.2,2),('g',-90,3.8,2,0),('f',.50,1,6,2.6,2)]),
 (4,[(221,-20),(152,10),(84,22)],9.5,(10.5,8,.1),1,[('g',-45,4.8,2.3,2),('g',75,4.2,2.1,2),('g',170,3.4,1.9,0),('f',.50,1,6,2.6,2),('f',.58,1,3,1.9,0)]),
 (4,[(-78,-31),(-150,-60),(-226,-65)],9.5,(9.5,7.4,-.2),-1,[('g',60,4.8,2.2,2),('g',-80,4,2.1,0),('f',.52,-1,6.4,2.7,2)]),
 (4,[(-246,-80),(-300,-109),(-341,-66)],9,(8.8,7.4,.8),-1,[('g',45,3.2,2.2,1),('g',-70,5,2.2,2),('f',.50,1,5.6,2.5,2),('f',.60,1,2.8,1.9,1)]),
 (3,[(-345,-43),(-328,25)],6.5,(9.2,8,.2),-1,[('g',90,4.6,2.1,2),('g',-100,4.2,2,2)]),
 (5,[(-345,44),(-342,118),(-306,180),(-268,198)],9.5,(9.5,8,.1),-1,[('g',65,4.8,2.2,2),('g',-85,4,2.1,0),('f',.32,1,6.2,2.6,2),('f',.60,-1,6,2.6,2),('f',.67,-1,3,1.9,0)]),
 (3,[(-250,211),(-196,192)],0,(9.4,8.2,.2),1,[('g',165,3.6,1.5,0)]),
 (4,[(-166,207),(-96,197),(-24,202)],9,(9,7.6,.4),-1,[('g',55,4.8,2.2,2),('g',-75,3.6,2,0),('f',.50,-1,6,2.6,2)]),
 (4,[(-52,183),(-88,146),(-98,86)],8.8,(9,7.4,-.6),-1,[('g',-60,4.4,2.1,2),('g',70,3.2,2.2,1),('f',.52,-1,5.8,2.5,2),('f',.63,-1,2.9,1.9,1)]),
 (5,[(-126,105),(-186,126),(-248,98),(-264,18)],9.5,(9.5,8,-.4),1,[('g',55,5,2.3,2),('g',-75,4,2.1,0),('f',.34,1,6.4,2.7,2),('f',.64,-1,6,2.6,2),('f',.71,-1,3,1.9,0)]),
 (4,[(-240,-11),(-146,25),(-84,16)],9.5,(11,8.5,0),-1,[('g',-55,5.2,2.3,2),('g',60,4.6,2.2,2),('g',-130,3.4,2,0),('f',.52,-1,6.4,2.7,2),('f',.60,-1,3,2,0)])]
# the lakes: x, z, half length, half width, turn, and the bays that make them less round
LAKES=[(184,62,34,20,.25),(278,-94,14,9.5,-.4),(301,163,12,9.5,.7),(-162,62,34,16,-.1),(-196,192,21,19,0),(-339,-10,12.5,9.5,.3),(-299,139,18,12.5,.9)]
BAYS=[(156,82,17,11,-.5),(209,44,15,12,.5),(307,156,8,7,.2),(-192,68,16,13,.4),(-143,61,15,9,-.3),(-347,-4,8,7,0),(-290,126,10,9,.3),(-206,184,15,12,.6),(-184,202,14,11,.4)]
START,TURN,AWAY,HOME=(56,-14),(58,-6),(-66,-16),(-66,-8)
def spline(P,n=24):
    P=[np.array(p,float) for p in P];P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]];o=[]
    for i in range(1,len(P)-2):
        for t in np.arange(n)/n:a,b,c,d=P[i-1:i+3];o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    o.append(P[-2]);return np.array(o)
class Run: # one hole: its line of play, and places along it
    def __init__(s,h):
        s.par,s.P,s.hw,s.G,s.side,s.B=h;C=s.C=spline(s.P);s.seg=np.r_[0,np.cumsum(np.hypot(*np.diff(C,axis=0).T))];s.L=s.seg[-1]
    def at(s,t):
        C=s.C
        if t>1:return C[-1]+s.dir(1)*(t-1)*s.L
        return np.array([np.interp(t*s.L,s.seg,C[:,0]),np.interp(t*s.L,s.seg,C[:,1])])
    def dir(s,t):t=min(max(t,.01),.99);d=s.at(min(1,t+.02))-s.at(max(0,t-.02));return d/np.linalg.norm(d)
    def nrm(s,t):d=s.dir(t);return np.array([-d[1],d[0]])
RUNS=[Run(h) for h in HOLES]
def reach(k,ang): # how far the edge of green k is from its middle, along a heading
    a,b,t=RUNS[k].G;u,v=math.cos(ang-GT[k]),math.sin(ang-GT[k]);return 1/math.hypot(u/a,v/b)
GT=[math.atan2(*(r.C[-1]-r.C[-4])[::-1])+r.G[2] for r in RUNS]
def bunkers(): # [x,z,a,b,turn,seed,kind,bend], the hole, and the way its high face looks
    o=[]
    for k,r in enumerate(RUNS):
        for i,b in enumerate(r.B):
            if b[0]=='g':
                _,deg,a,w,kd=b;d=r.dir(1);f=math.atan2(-d[1],-d[0])+math.radians(deg);q=reach(k,f)+w+2.2;c=np.array(r.P[-1])+np.array([math.cos(f),math.sin(f)])*q;o.append(([*c,a,w,f+math.pi/2,k*31+i*7+3,kd,0 if kd==1 else .8],k,[-math.cos(f),-math.sin(f)]))
            else:
                _,t,sd,a,w,kd=b;n=r.nrm(t)*sd;d=r.dir(t);c=r.at(t)+n*(r.hw+w*.35);o.append(([*c,a,w,math.atan2(d[1],d[0])+.16*sd,k*31+i*7+3,kd,.5*sd],k,[*(d*.55+n*.8)]))
    return o
def shapes(L):
    return json.loads(subprocess.run(['node',os.path.join(H_,'shapes.mjs')],input=json.dumps([[float(v) for v in b] for b in L]),capture_output=True,text=True,check=True).stdout) if L else []
def path(runs,start,end,sand=()): # a cart path that keeps beside the play, never on it, and has no corners in it
    W=[start]
    for i,r in enumerate(runs):
        sd=r.side;W+=[r.at(t)+r.nrm(t)*sd*(7 if t<.02 else r.hw+7.5) for t in ((0,.22,.42,.62,.8) if r.par>3 else (0,.45))];g=max(r.G[0],r.G[1]);W+=[r.at(1)-r.dir(1)*3+r.nrm(1)*sd*(g+7)]
        if i+1<len(runs):
            q=runs[i+1].at(0)
            if np.linalg.norm(r.at(1)+r.dir(1)*(g+6)-q)<np.linalg.norm(r.at(1)-q)+4:W+=[r.at(1)+r.dir(1)*(g+5)+r.nrm(1)*sd*g*.7]
    W+=[end];P=spline(W,10);S=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=int(S[-1]/3);P=np.c_[np.interp(np.linspace(0,S[-1],n),S,P[:,0]),np.interp(np.linspace(0,S[-1],n),S,P[:,1])];own=P.copy()
    lines=[(r.C,(r.hw if r.par>3 else 4)+3.6) for r in RUNS];E=[(r.P[-1],max(r.G[:2])+3.4) for r in RUNS]+[(r.P[0],5.2) for r in RUNS]+[(c,q) for c,q in sand]
    for it in range(260):
        Q=P.copy();Q[1:-1]+=.20*(P[:-2]+P[2:]-2*P[1:-1]);Q[2:-2]+=.035*(-(P[:-4]+P[4:])+4*(P[1:-3]+P[3:-1])-6*P[2:-2]);Q+=.012*(own-P)
        for C,w in lines:
            C=C[2:];D=Q[:,None]-C[None];d=np.hypot(D[...,0],D[...,1]);i=d.argmin(1);m=d[np.arange(len(Q)),i];hit=m<w;v=D[np.arange(len(Q)),i][hit];
            if hit.any():Q[hit]+=v/np.maximum(m[hit],.3)[:,None]*(w-m[hit])[:,None]*.35
        for c,w in E:
            v=Q-np.array(c,float);m=np.hypot(*v.T);h=m<w
            if h.any():Q[h]+=v[h]/np.maximum(m[h],.3)[:,None]*(w-m[h])[:,None]*.4
        for x,z,a,b,t in LAKES+BAYS:
            c,s=math.cos(t),math.sin(t);u=(Q[:,0]-x)*c+(Q[:,1]-z)*s;v=-(Q[:,0]-x)*s+(Q[:,1]-z)*c;k=np.hypot(u/(a+4),v/(b+4));h=k<1
            if h.any():g=np.maximum(k[h],.1);u2,v2=u[h]/g,v[h]/g;Q[h]+=.3*(np.c_[x+u2*c-v2*s,z+u2*s+v2*c]-Q[h])
        Q[0],Q[-1]=start,end;P=Q
    return P
if __name__=='__main__':
    import sys
    from PIL import Image,ImageDraw
    K=2;X0,Z0=-360,-170;I=Image.new('RGB',(720*K,400*K),(128,148,84));d=ImageDraw.Draw(I);P=lambda x,z:((x-X0)*K,(z-Z0)*K)
    if len(sys.argv)>2:
        for j,l in enumerate(open(sys.argv[2])):
            for i,c in enumerate(l.strip()):
                if c=='1':d.rectangle([i*2*K,j*2*K,i*2*K+2*K,j*2*K+2*K],fill=(176,150,110))
    d.rectangle([*P(-46,0),*P(46,175)],fill=(96,150,70));d.rectangle([*P(-75,-92),*P(66,-2)],fill=(120,110,100))
    def el(x,z,a,b,t,c):d.polygon([P(x+a*math.cos(q)*math.cos(t)-b*math.sin(q)*math.sin(t),z+a*math.cos(q)*math.sin(t)+b*math.sin(q)*math.cos(t)) for q in np.arange(0,6.28,.15)],fill=c)
    for l in LAKES+BAYS:el(*l,(60,110,150))
    for r in RUNS:
        for a,t in zip(r.C,r.seg/r.L):
            if r.hw and t>(.16 if r.par>3 else .5):u,v=P(*a);w=r.hw*K;d.ellipse([u-w,v-w,u+w,v+w],fill=(110,170,70))
    for k,r in enumerate(RUNS):
        el(*r.P[-1],r.G[0]+3,r.G[1]+3,GT[k],(110,170,70));el(*r.P[-1],*r.G[:2],GT[k],(160,215,110));u,v=P(*r.P[0]);d.rectangle([u-6,v-6,u+6,v+6],fill=(150,200,90))
    B=bunkers();
    for p in shapes([b[0] for b in B]):d.polygon([P(*q) for q in p],fill=(240,226,190))
    S=[((b[0][0],b[0][1]),b[0][2]+2.4) for b in B]
    for a,b,s,e in((0,9,START,TURN),(9,18,AWAY,HOME)):d.line([P(*q) for q in path(RUNS[a:b],s,e,S)],fill=(225,214,188),width=5)
    for k,r in enumerate(RUNS):u,v=P(*r.P[0]);d.text((u-4,v-5),str(k+1),fill=(0,0,0))
    I.save(sys.argv[1]);Y=[round(r.L*2.65) for r in RUNS];print(Y,sum(Y[:9]),sum(Y[9:]),sum(r.par for r in RUNS[:9]),sum(r.par for r in RUNS[9:]),len(B))
    for i in range(18):
        for j in range(i+1,18):
            D=np.hypot(RUNS[i].C[:,None,0]-RUNS[j].C[None,:,0],RUNS[i].C[:,None,1]-RUNS[j].C[None,:,1]);m=D.min()
            if m<24 and j-i>1 or m<15:print('close',i+1,j+1,round(m,1))
