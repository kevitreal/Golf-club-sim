# The mini golf garden: eighteen winding lanes round a rock hill, a stream and a lagoon. Measured from the middle of the
# garden in metres, x to the right, z towards the viewer. Run it to check that nothing overlaps and to print the numbers the game needs.
import math,numpy as np
pi=math.pi
def smooth(P,n=6,closed=False):
    P=[np.array(q,float) for q in P];N=len(P);o=[]
    for i in range(N if closed else N-1):
        if closed:a,b,c,d=P[i-1],P[i],P[(i+1)%N],P[(i+2)%N]
        else:a=P[i-1] if i else 2*P[0]-P[1];b,c=P[i],P[i+1];d=P[i+2] if i+2<N else 2*P[-1]-P[-2]
        for k in range(n):t=k/n;o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not closed:o.append(P[-1])
    return o
# each lane: centre line from the tee to the cup, how much it widens at the cup, how much in the middle
L=[
 ([(.6,-25.2),(-2.2,-26.0),(-5.0,-25.1),(-7.2,-22.9)],.9,0),
 ([(-8.2,-19.9),(-8.6,-17.4),(-8.6,-15.0),(-8.4,-12.6)],.5,0),
 ([(-8.4,-9.9),(-9.3,-7.6),(-7.7,-5.2),(-8.6,-2.5)],.6,0),
 ([(-3.6,-3.2),(-4.1,-6.0),(-3.3,-8.8),(-3.9,-11.5)],.2,0),
 ([(-3.1,-14.2),(-3.0,-17.4),(-1.5,-20.0),(1.2,-20.6)],.5,0),
 ([(7.2,-24.4),(7.9,-21.9),(7.9,-19.6),(7.9,-17.0)],.4,.55),
 ([(8.2,-14.1),(8.6,-11.4),(7.9,-9.0),(8.3,-6.3)],.8,0),
 ([(3.6,-2.9),(4.1,-5.6),(3.5,-8.4),(3.9,-11.0)],.2,0),
 ([(3.3,-13.4),(2.8,-15.2),(1.5,-16.5),(-.2,-16.9)],.6,0),
 ([(-8.55,1.0),(-8.55,3.4),(-8.55,5.6),(-8.55,8.0)],.95,0),
 ([(-8.6,11.5),(-9.3,13.9),(-7.9,16.4),(-8.7,18.9)],.5,0),
 ([(-7.8,22.1),(-6.2,24.9),(-3.0,26.5),(.3,26.2)],.7,0),
 ([(3.0,26.2),(6.0,26.5),(8.8,25.0),(10.1,22.2)],.6,0),
 ([(10.6,19.0),(10.7,16.4),(10.6,14.2),(10.6,11.8)],.5,.6),
 ([(10.6,8.9),(10.1,5.4),(8.1,2.9),(5.3,1.9)],.4,0),
 ([(4.3,6.9),(5.3,9.0),(4.7,11.2),(5.2,13.5)],.4,0),
 ([(4.9,17.0),(2.9,16.2),(.9,14.4),(-.6,12.3)],.7,0),
 ([(3.2,21.9),(.6,21.3),(-2.0,22.0),(-4.1,19.9)],.5,0)]
W=.72;KERB=.1
width=lambda t,b,m=0:W+b*max(0,(t-.55)/.45)**.8*.7+m*math.exp(-((t-.5)/.17)**2) # m: a wide waist with something standing in it
# the garden's edge, the hill, the water, the paths
EDGE=smooth([(1.5,-27.9),(-3,-28.2),(-7.2,-26.4),(-9.3,-22.6),(-10.5,-17.5),(-10,-13),(-10.5,-7.5),(-10.1,-1.5),(-10.5,4),(-10.7,8.5),(-10.6,14),(-10.2,20),(-8.6,24.6),(-5,27.8),(-.5,28.6),(4,28.5),(8,27.8),(11,25),(12.2,21),(12.9,16),(12.3,11),(12.2,7),(10.6,2.8),(9.5,-1),(9.9,-6),(9.9,-12),(9.5,-17),(9.8,-22),(8.2,-26),(5,-27.6)],5,True)
HILL=smooth([(-1.9,-5.2),(-2.1,-8),(-1.9,-11),(-.3,-12.8),(1.5,-12.1),(2.1,-9.6),(2.0,-6.8),(1.6,-4.6),(0,-3.9)],4,True)
STREAM=[(.1,-4.4),(.3,-2.2),(-.9,-.3),(-2.2,1.6),(-1.6,4.0),(.3,5.6),(.2,7.6)];SW=.62
POND=smooth([(-1.5,6.6),(.9,6.9),(2.6,8.4),(3.0,10.6),(2.5,13.0),(1.6,15.4),(-.6,17.4),(-3.2,17.5),(-4.4,15.2),(-4.6,12.2),(-4.1,9.2),(-3.1,7.4)],5,True)
ISLE=smooth([(-.6,10.1),(.9,10.9),(1.2,12.6),(.5,14.3),(-.8,14.5),(-2.1,13.4),(-2.2,11.5)],4,True)
PATHS=[
 [(4.4,-27.4),(4.3,-24.9),(5.0,-21.5),(5.1,-17.5),(5.8,-13),(5.9,-8.5),(5.8,-4.2),(5.9,-.8),(3.9,0),(1.6,.3),(-.9,.2),(-3.6,-.3),(-5.6,-2.2),(-5.8,-6.2),(-6.0,-10.5),(-6.3,-15),(-5.6,-19.4),(-3.4,-22.3),(-.4,-23.1),(2.4,-23.1),(4.4,-23.9)],
 [(-4.2,-.5),(-5.9,1.9),(-6.3,5.5),(-6.3,10.5),(-6.2,15),(-6.2,18),(-6.1,20.6),(-4.2,23.3),(-1,24),(2,24),(5,23.9),(7.2,21.8),(8,18.5),(8,14),(7.8,10),(7.3,7.2),(5.5,4.9),(3.0,3.2),(1.9,.5)],
 [(7.9,17.6),(6.7,17.6)],[(7.1,22.1),(5.1,20.1)]]
PWD=.62
def outline(P,b,m_=0):
    Q=smooth(P,4);n=len(Q);l=[];r=[]
    for i,c in enumerate(Q):
        d=Q[min(n-1,i+1)]-Q[max(0,i-1)];d=d/np.linalg.norm(d);m=np.array([-d[1],d[0]]);w=width(i/(n-1),b,m_);l.append(c+m*w);r.append(c-m*w)
    d=Q[-1]-Q[-2];d=d/np.linalg.norm(d);m=np.array([-d[1],d[0]]);w=width(1,b);cap=[Q[-1]+m*w*math.cos(a)+d*w*math.sin(a) for a in np.linspace(0,pi,7)[1:-1]];return Q,l+cap+r[::-1]
def inside(P,x,z):
    k=False;n=len(P)
    for i in range(n):
        a,b=P[i],P[i-1]
        if (a[1]>z)!=(b[1]>z) and x<(b[0]-a[0])*(z-a[1])/(b[1]-a[1])+a[0]:k=not k
    return k
def within(P,M):  # inside() for many points at once
    A=np.array(P,float);B=np.roll(A,1,0);x,z=M[:,0:1],M[:,1:2]
    with np.errstate(divide='ignore',invalid='ignore'):h=((A[:,1]>z)!=(B[:,1]>z))&(x<(B[:,0]-A[:,0])*(z-A[:,1])/(B[:,1]-A[:,1])+A[:,0])
    return h.sum(1)%2==1
def segd(P,x,z,closed=False):
    q=np.array((x,z));m=9e9
    for i in range(len(P)-(0 if closed else 1)):
        a,b=np.array(P[i]),np.array(P[(i+1)%len(P)]);d=b-a;t=np.clip(np.dot(q-a,d)/(np.dot(d,d) or 1),0,1);m=min(m,np.linalg.norm(a+d*t-q))
    return m
def gap(P,x,z):  # signed distance to a closed shape, negative inside
    return segd(P,x,z,True)*(-1 if inside(P,x,z) else 1)
OUT=[outline(*q) for q in L]
ROADS=[smooth(P) for P in PATHS];BROOK=smooth(STREAM,5)
def numbers():
    o=[]
    for Q,_ in OUT:
        n=len(Q);t=Q[0]+(Q[1]-Q[0])*.9;o.append([round(float(v),2) for v in(*t,*Q[n//3],*Q[2*n//3],*Q[-1])])
    return o
def far(P,M,closed=False):  # the same as segd for many points at once
    A=np.array(P,float);B=np.roll(A,-1,0)
    if not closed:A,B=A[:-1],B[:-1]
    d=B-A;q=M[:,None]-A[None];t=np.clip((q*d).sum(2)/np.maximum((d*d).sum(1),1e-9),0,1);return np.sqrt(((q-d*t[...,None])**2).sum(2)).min(1)
def room(M):  # how big a plant could stand at each of these points
    M=np.array(M,float);ins=within(EDGE,M);r=np.where(ins,far(EDGE,M,True)-.55,-1)
    for _,O in OUT:r=np.minimum(r,far(O,M,True)-.2)
    for R in ROADS:r=np.minimum(r,far(R,M)-PWD-.16)
    for S,k in((HILL,0.),(POND,.3)):r=np.minimum(r,np.where(within(S,M),-1,far(S,M,True)-k))
    r=np.minimum(r,far(BROOK,M)-SW-.3)
    for O in OUT:r=np.where(within(O[1],M),-1,r)
    return r
def spots(keep=(),z0=-99,z1=99,rmax=1.5,rmin=.42):  # the gaps in the plan, biggest first, as circles. keep: circles to leave alone
    X,Z=np.meshgrid(np.arange(-10.8,13,.3),np.arange(-28.5,29,.3));M=np.c_[X.ravel(),Z.ravel()];M=M[(M[:,1]>z0)&(M[:,1]<z1)];r=room(M);k=r>rmin;M,r=M[k],r[k];o=[]
    for x,z,q in keep:r=np.minimum(r,np.hypot(M[:,0]-x,M[:,1]-z)-q)
    while len(r) and r.max()>rmin:
        i=int(r.argmax());q=min(rmax,r[i]);o.append((round(float(M[i,0]),2),round(float(M[i,1]),2),round(float(q),2)));r=np.minimum(r,np.hypot(M[:,0]-M[i,0],M[:,1]-M[i,1])-q-.05)
    return o
if __name__=='__main__':
    import sys
    bad=0
    def say(*a):
        global bad;bad+=1;print('  close:',*a)
    for i,(Q,O) in enumerate(OUT):
        for j in range(i):
            m=min(gap(OUT[j][1],*q) for q in O)
            if m<.42:say('lane',i+1,'lane',j+1,round(m,2))
        for k,R in enumerate(ROADS):
            m=min(segd(R,*q) for q in O)-PWD
            if m<.16:say('lane',i+1,'path',k,round(m,2),'near',[round(float(v),1) for v in min(O,key=lambda q:segd(R,*q))])
        m=min(gap(HILL,*q) for q in O)
        if m<-.1:say('lane',i+1,'hill',round(m,2))
        if i!=16:
            m=min(gap(POND,*q) for q in O)
            if m<.25:say('lane',i+1,'pond',round(m,2))
        m=min(segd(BROOK,*q) for q in O)-SW
        if m<.25:say('lane',i+1,'brook',round(m,2))
        m=max(gap(EDGE,*q) for q in O)
        if m>-.3:say('lane',i+1,'edge',round(m,2),[round(float(v),1) for v in max(O,key=lambda q:gap(EDGE,*q))])
    print('lanes',numbers());print('lengths',[round(sum(np.linalg.norm(Q[i+1]-Q[i]) for i in range(len(Q)-1)),1) for Q,_ in OUT]);print('walk',[round(float(np.linalg.norm(OUT[(i+1)%18][0][0]-OUT[i][0][-1])),1) for i in range(18)])
    print('edge',min(q[0] for q in EDGE),max(q[0] for q in EDGE),min(q[1] for q in EDGE),max(q[1] for q in EDGE),'problems',bad)
    from PIL import Image,ImageDraw
    S=18;f=lambda q:((q[0]+14)*S,(q[1]+30)*S);im=Image.new('RGB',(28*S,60*S),'#7f8f4a');d=ImageDraw.Draw(im)
    d.polygon([f(q) for q in EDGE],fill='#8aa552',outline='#ffffff')
    for R in ROADS:
        for q in R:x,y=f(q);r=PWD*S;d.ellipse([x-r,y-r,x+r,y+r],fill='#c98a74')
        d.line([f(q) for q in R],fill='#c98a74',width=int(PWD*2*S))
    d.polygon([f(q) for q in HILL],fill='#9a917f');d.line([f(q) for q in BROOK],fill='#58a6c0',width=int(SW*2*S));d.polygon([f(q) for q in POND],fill='#58a6c0');d.polygon([f(q) for q in ISLE],fill='#8aa552')
    for i,(Q,O) in enumerate(OUT):
        d.polygon([f(q) for q in O],fill='#1f6a3a',outline='#fff');x,y=f(Q[0]);d.text((x-5,y-5),str(i+1),fill='#fff');x,y=f(Q[-1]);d.ellipse([x-3,y-3,x+3,y+3],fill='#000')
    for k,(x,z,r) in enumerate(spots(rmax=2)):a=f((x-r,z-r));b=f((x+r,z+r));d.ellipse([*a,*b],outline='#402a20');d.text((f((x,z))[0]-5,f((x,z))[1]-5),str(k),fill='#402a20') if k<40 else None
    print(list(enumerate(spots(rmax=2)))[:30])
    im.save(sys.argv[1] if len(sys.argv)>1 else '/tmp/mg/plan.png')
