# The cliff club's buildings: a grand lodge of honey stone and cream plaster under steep slate roofs, and everything that stands round it. Every front faces +z, which is the sea side for the hotel.
from arch import *
from m_club import base,steps,portico
from m_play import lounger,club_chair,bulbs
from m_homes import pergola
ALL={};GLASS='#4a636f';CURT='#d5c8b0'
def prop(f):p=Prop(f.__name__);f(p);ALL[f.__name__]=p;return f
STN='#c7b08a';STN2='#b09a76';PLA='#f1e5cb';TRM='#f7f0df';BRZ='#3a2f27';SLT='#5b646b';SLT2='#4c545b';COP='#5f9482';CED='#8f6238';FLOOR='#d3c5a8';TEAL='#1f4f57';SEAG='#58a7b5';WARMW='#ffd999'
def mirror(q,name):
    V,N,U,C,L,F=q.arrays();p=Prop(name);p.V=[V*(-1,1,1)];p.N=[N*(-1,1,1)];p.U=[U];p.C=[C];p.L=[L];p.F=[F[:,::-1]];p.n=len(V);ALL[name]=p;return p
def ston(p,w,h,d,x,y,z,ry=0,col=STN,**k):p.box(w,h,d,(x,y+h/2,z),(0,ry,0),col=col,layer=FLAG,bev=0,sub=k.get('sub',1.8))
def plas(p,w,h,d,x,y,z,ry=0,col=PLA,**k):p.box(w,h,d,(x,y+h/2,z),(0,ry,0),col=col,bev=0,sub=k.get('sub',1.8),rough=.95)
def fw(p,x,y,z,w=1.5,h=2.2,ry=0,lit=.62,n=2,rows=2,trim=TRM,arch=False,frame=BRZ): # bronze window in a stone surround
    with at(p,x,y,z,ry):
        p.box(w,h,.06,(0,h/2,-.02),col=GLASS,rough=.12,emit=lit,bev=0,sub=0);[p.box(w*.15,h,.065,(s*w*.42,h/2,-.018),col=CURT,rough=.3,emit=lit,bev=0,sub=0) for s in(-1,1)];[p.box(.16,h+.1,.16,(s*(w/2+.06),h/2,.03),col=trim,bev=0,sub=0) for s in(-1,1)]
        if not arch:p.box(w+.5,.22,.22,(0,h+.10,.05),col=trim,bev=0,sub=0)
        else:
            a=[i*pi/8 for i in range(9)];p.extrude([(math.cos(t)*(w/2+.16),math.sin(t)*(w/2+.16)*.86) for t in a],.16,(0,h,.03),col=trim);p.extrude([(math.cos(t)*(w/2-.03),math.sin(t)*(w/2-.03)*.84) for t in a],.18,(0,h,.035),col=GLASS,rough=.12,emit=lit)
        p.box(w+.4,.12,.26,(0,-.05,.06),col=trim,bev=0,sub=0);[p.box(.06,h,.07,(-w/2+w*i/n,h/2,.02),col=frame,bev=0,sub=0) for i in range(1,n)];[p.box(w,.05,.07,(0,h*i/rows,.02),col=frame,bev=0,sub=0) for i in range(1,rows)]
def balc(p,x,y,z,w,d=1.35,ry=0,iron=True): # a stone slab on brackets and a light iron rail
    with at(p,x,y,z,ry):
        p.box(w,.2,d,(0,-.1,d/2),col=TRM,bev=0,sub=0);[p.box(.18,.42,.7,(s*(w/2-.3),-.38,.35),col=STN2,bev=0,sub=0) for s in(-1,1)];c=BRZ
        p.box(w,.07,.07,(0,1.02,d-.07),col=c,bev=0,sub=0);p.box(w,.05,.05,(0,.12,d-.07),col=c,bev=0,sub=0);[p.box(.07,.07,d-.1,(s*(w/2-.04),1.02,d/2),col=c,bev=0,sub=0) for s in(-1,1)];m=max(3,int(w/.34));[p.box(.035,.95,.035,(-w/2+.06+(w-.12)*i/m,.55,d-.07),col=c,bev=0,sub=0) for i in range(m+1)];[p.box(.035,.95,.035,(s*(w/2-.04),.55,d*.5),col=c,bev=0,sub=0) for s in(-1,1)]
def arches(p,x0,x1,n,z,y,h,t=.5,col=STN,back=3.2,lit=.5,r=.36): # a loggia: piers and arches with a lit room behind
    L=x1-x0;b=L/n;pw=b*r
    for i in range(n):
        c=x0+b*(i+.5);o=b/2-pw/2;sp=h-o*.9-.75;P=[(-b/2,sp),(-o,sp)]+[(-math.cos(a)*o,sp+math.sin(a)*o*.9) for a in np.linspace(0,pi,9)[1:-1]]+[(o,sp),(b/2,sp),(b/2,h),(-b/2,h)];p.extrude(P,t,(c,y,z-t/2),col=col,layer=FLAG);p.box(.34,.5,t+.1,(c,y+sp+o*.9+.16,z-t/2),col=TRM,bev=0,sub=0)
    for i in range(n+1):
        c=x0+b*i;w=pw if 0<i<n else pw/2;c+=pw/4 if i==0 else -pw/4 if i==n else 0;o=b/2-pw/2;sp=h-o*.9-.75;p.box(w,sp,t,(c,y+sp/2,z-t/2),col=col,layer=FLAG,bev=0,sub=1.8);p.box(w+.14,.16,t+.14,(c,y+sp-.05,z-t/2),col=TRM,bev=0,sub=0);p.box(w+.12,.34,t+.12,(c,y+.17,z-t/2),col=STN2,layer=FLAG,bev=0,sub=0)
    p.box(L,.14,back,((x0+x1)/2,y+.02,z-back/2),col=FLOOR,layer=FLAG,bev=0,sub=1.8);p.box(L,h,.1,((x0+x1)/2,y+h/2,z-back),col='#e9d2a6',emit=.16,bev=0,sub=1.8);[fw(p,x0+b*(i+.5),y+.1,z-back+.07,b*.5,h*.62,0,lit,2,2,CED) for i in range(n)]
def corn(p,w,d,x,y,z,o=.34,h=.42,col=TRM):p.box(w+o*2,h*.45,d+o*2,(x,y+h*.775,z),col=col,bev=0,sub=2.2);p.box(w+o,h*.55,d+o,(x,y+h*.275,z),col=col,bev=0,sub=2.2)
def dorm(p,x,y,z,w=1.7,h=1.9,ry=0,roof=SLT,rise=1.15,lit=.75,deep=2.6): # a dormer with its own little gable
    with at(p,x,y,z,ry):
        p.box(w,h,deep,(0,h/2,-deep/2),col=PLA,bev=0,sub=0);fw(p,0,.35,.03,w*.58,h*.64,0,lit,2,2)
        with at(p,0,0,-deep/2+.05,pi/2):gable(p,deep,w,h,rise,.24,roof,endcol=PLA,endlayer=PAINT,vent=False,th=.1)
def stack(p,x,y,z,h,w=1.5,d=1.0): # a tall stone chimney
    p.box(w,h,d,(x,y+h/2,z),col=STN,layer=FLAG,bev=0,sub=1.6);p.box(w+.3,.22,d+.3,(x,y+h-.1,z),col=TRM,bev=0,sub=0);p.box(w+.14,.16,d+.14,(x,y+h-.6,z),col=STN2,layer=FLAG,bev=0,sub=0);[p.cyl(.15,.19,.62,(x+s*w*.27,y+h+.3,z),seg=8,col='#a8633f',rough=.9) for s in(-1,1)]
def turret(p,x,z,r,y0,h,cap,seg=18,stone=3.9,wn=7,a0=-1.9,a1=1.9,roof=SLT,fl=2): # a round tower with a witch's hat
    p.lathe([(r+.12,y0),(r+.12,y0+.5),(r,y0+.55),(r,y0+stone)],seg,(x,0,z),col=STN,layer=FLAG);p.lathe([(r+.1,y0+stone-.1),(r+.16,y0+stone),(r+.16,y0+stone+.24),(r,y0+stone+.3)],seg,(x,0,z),col=TRM);p.lathe([(r-.02,y0+stone+.3),(r-.02,y0+h)],seg,(x,0,z),col=PLA);p.lathe([(r,y0+h-.3),(r+.34,y0+h-.1),(r+.36,y0+h+.08),(0,y0+h+.08)],seg,(x,0,z),col=TRM)
    p.lathe([(r+.46,y0+h),(r+.30,y0+h+.28),(r*.52,y0+h+cap*.52),(.06,y0+h+cap)],seg,(x,0,z),col=roof,layer=ROOF);p.lathe([(.16,0),(.12,.2),(.05,.36),(.13,.5),(.03,.66),(0,1.3)],8,(x,y0+h+cap-.1,z),col=BRASS,metal=.9,rough=.3)
    hh=(h-stone-.6)/max(1,fl)
    for i in range(wn):
        a=a0+(a1-a0)*i/(wn-1);f=lambda q,w,y,hg,l:fw(p,x+math.sin(a)*q,y,z+math.cos(a)*q,w,hg,a,l);W=min(1.25,r*(a1-a0)/(wn-1)*.62);[f(r+.03,W,y0+stone+.55+k*hh,hh*.70,.7) for k in range(fl)];f(r+.05,W,y0+.95,stone*.55,.6)
def balus(p,P,y=0,h=.92,col=TRM,gap=.42,pier=3.4,closed=False): # a stone balustrade along a line
    P=[np.array(q,float) for q in P]+([np.array(P[0],float)] if closed else [])
    for a,b in zip(P[:-1],P[1:]):
        d=b-a;L=math.hypot(*d);ry=math.atan2(-d[1],d[0]);m=(a+b)/2
        with at(p,m[0],y,m[1],ry):
            p.box(L,.16,.34,(0,h,0),col=col,bev=0,sub=2.4);p.box(L,.16,.36,(0,.08,0),col=col,bev=0,sub=2.4);k=max(1,round(L/pier));[p.box(.44,h+.18,.44,(-L/2+L*i/k,(h+.18)/2,0),col=STN,layer=FLAG,bev=0,sub=0) for i in range(k+1)];n=int(L/gap)
            for i in range(n):p.lathe([(.06,.16),(.11,.34),(.05,.62),(.08,h-.06)],5,(-L/2+L*(i+.5)/n,0,0),col=col)
def urn(p,x,z,y=0,s=1.,fl=('#f3ead8','#c9577a')):p.lathe([(.22*s,0),(.22*s,.08*s),(.09*s,.16*s),(.10*s,.3*s),(.34*s,.52*s),(.42*s,.74*s),(.36*s,.74*s)],10,(x,y,z),col=TRM);ball(p,.38*s,x,y+.9*s,z,LEAF2,8);[p.sph(.08*s,(x+math.cos(a)*.3*s,y+(1.02+.1*(k%2))*s,z+math.sin(a)*.3*s),seg=5,ring=3,col=fl[k%2]) for k,a in enumerate((0,1.1,2.2,3.3,4.4,5.5))]
def firebowl(p,x,z,y=0,r=.75):p.lathe([(r*.5,0),(r*.55,.1),(r*.9,.4),(r,.5),(r*.8,.5),(r*.7,.42),(0,.42)],14,(x,y,z),col='#6a6259',layer=CONC);[p.lathe([(.13,0),(.16,.12),(.06,.38),(0,.52)],6,(x+math.cos(a)*q,y+.44,z+math.sin(a)*q),col='#ffae4a',emit=1.) for a,q in((0,0),(.6,.26),(2.7,.28),(4.6,.27))]
def water(p,w,d,x,y,z,col=SEAG):p.box(w,.04,d,(x,y,z),col=col,rough=.05,emit=.12,bev=0,sub=1.6)
# ---------- the hotel
@prop
def cxInn(p): # where it starts: a weathered two-storey inn of stone and cedar
    W=22.;D=10.5;base(p,W+.5,D+.5,0,0,.5,STN2,FLAG);ston(p,W,3.3,D,0,.4,0);C='#a98a63';p.box(W,2.7,D,(0,5.05,0),col=C,layer=SIDING,bev=0,sub=1.8);p.box(W+.2,.24,D+.2,(0,3.75,0),col=TRM,bev=0,sub=2)
    with at(p,0,0,0):gable(p,W,D,6.4,4.2,.7,SLT,endcol=C)
    for s in(-1,1):
        with at(p,s*7.2,0,2.6,pi/2):gable(p,7.4,5.4,6.4,3.1,.5,SLT,endcol=C)
        p.box(5.4,5.9,1.2,(s*7.2,3.35,5.6),col=C,layer=SIDING,bev=0,sub=1.8);ston(p,5.5,3.3,1.25,s*7.2,.4,5.6);fw(p,s*7.2,1.0,6.25,3.0,2.0,0,.6,4,2);fw(p,s*7.2,4.3,6.22,2.4,1.5,0,.6,3,2)
    slab(p,[(-4.4,3.2,8.0),(4.4,3.2,8.0),(4.4,4.0,5.2),(-4.4,4.0,5.2)],.12,SLT);p.box(8.6,.45,2.9,(0,.2,6.7),col=STN2,layer=FLAG,bev=0,sub=1.8);[post(p,x,7.75,2.85,.24,.4,CED) for x in(-4.,-1.4,1.4,4.)];steps(p,0,8.1,2.6,2,.42,STONE);door(p,0,.45,5.3,1.8,2.3,0,TEAL,TRM);[fw(p,x,1.1,5.27,1.1,1.7,0,.6) for x in(-3.1,3.1)];[dorm(p,x,7.0,3.9,1.6,1.7) for x in(-1.7,1.7)]
    [fw(p,x,y,-5.27,1.2,1.6,pi,.5) for x in(-9,-6,-3,3,6,9) for y in(1.1,4.3)];door(p,0,.45,-5.3,1.9,2.4,pi,TEAL,TRM);slab(p,[(3.,3.3,-7.6),(-3.,3.3,-7.6),(-3.,3.9,-5.2),(3.,3.9,-5.2)],.12,SLT);[post(p,x,-7.4,2.9,.22,.0,CED) for x in(-2.6,2.6)]
    for s in(-1,1):[fw(p,s*(W/2+.02),y,z,1.2,1.6,s*pi/2,.5) for z in(-2.6,2.) for y in(1.1,4.3)];stack(p,s*(W/2+.2),0,-.4,12.0,1.5,1.5)
    hedge(p,3.4,.6,.7,-3.,0,8.8 if 0 else 9.0,0,LEAF,2) if 0 else None;flowers(p,4.8,.6,-7.2,0,6.7,['#f3ead8','#c9577a','#e0a83c'],26,3,.34);flowers(p,4.8,.6,7.2,0,6.7,['#f3ead8','#7f8fd0','#c9577a'],26,5,.34);p.box(3.6,.7,.12,(0,4.5,8.02),col=TEAL,rough=.5,bev=.02);p.box(3.3,.05,.14,(0,4.24,8.03),col=BRASS,metal=.8,bev=0,sub=0)
H0,H1,H2=.7,4.7,3.45 # terrace height, ground floor, upper floors
def cells(a,b,n):return [a+(b-a)*(i+.5)/n for i in range(n)]
@prop
def cxMain(p): # the lodge: a great hall with a window like a ship's, two round towers, an arcade to the terrace and the arrival porch behind
    W=38.;D=16.;E=H0+H1+2*H2;ston(p,W+.6,H0+.1,D+.6,0,-.1,0,col=STN2);ston(p,W,H1,D-3.6,0,H0,-1.8);plas(p,W,2*H2,D,0,H0+H1,0);corn(p,W,D,0,H0+H1-.3,0,.2,.45);corn(p,W,D,0,E-.3,0,.55,.6)
    with at(p,0,0,0):hip(p,W,D,E+.2,7.0,.9,SLT,th=.16)
    for s in(-1,1): # arcade, balconies above
        x0,x1=sorted((s*7.2,s*(W/2-2.2)));arches(p,x0,x1,3,D/2+.01,H0,H1,.6,back=3.4)
        for i,x in enumerate(cells(x0,x1,3)):
            for k in(0,1):y=H0+H1+.25+k*H2;fw(p,x,y,D/2+.03,1.7,2.45,0,[.7,.45,.62][(i+k)%3]);balc(p,x,y,D/2,2.7,1.3)
        [dorm(p,x,E+1.1,D/2-1.5,1.9,2.0) for x in cells(x0,x1,3)[::1]];turret(p,s*(W/2-.4),D/2-.6,3.0,0,E+.9,6.2,18,H0+H1,6,-1.2 if s>0 else -2.1,2.1 if s>0 else 1.2)
        [fw(p,s*(W/2+.03),y,z,1.4,2.2,s*pi/2,.5) for z in(-5.4,-1.8,1.6) for y in(H0+H1+.5,H0+H1+H2+.5)];stack(p,s*13.,E+2.,-4.4,7.6,1.9,1.2);stack(p,s*5.2,E+3.4,-3.6,6.0,1.7,1.1)
    # the great hall comes forward under its own gable
    G=12.8;F=D/2+3.4;ston(p,G,H0+H1+2*H2+.2,F,0,0,F/2)
    with at(p,0,0,F/2-.4,pi/2):gable(p,F+1.6,G,E+.2,6.2,.7,SLT,endcol=STN,endlayer=FLAG,vent=False)
    a=np.linspace(0,pi,17);R=3.9;Y=H0+5.6;p.extrude([(-R-.45,0),(R+.45,0)]+[(math.cos(t)*(R+.45),Y-H0+math.sin(t)*(R+.45)) for t in a],.34,(0,H0,F+.06),col=TRM);p.extrude([(-R,0),(R,0)]+[(math.cos(t)*R,Y-H0+math.sin(t)*R) for t in a],.36,(0,H0+.1,F+.10),col=GLASS,rough=.1,emit=.85)
    [p.box(.14,Y-H0+math.sqrt(max(0,R*R-x*x)),.16,(x,H0+(Y-H0+math.sqrt(max(0,R*R-x*x)))/2,F+.26),col=BRZ,bev=0,sub=0) for x in(-2.34,-.78,.78,2.34)];[p.box(2*R,.13,.18,(0,y,F+.26),col=BRZ,bev=0,sub=0) for y in(H0+2.7,H0+4.15,Y)];p.tube([(math.cos(t)*2.1,Y+math.sin(t)*2.1,F+.28) for t in np.linspace(0,pi,11)],.07,4,col=BRZ);p.box(3.0,2.5,.2,(0,H0+1.35,F+.3),col=CED,layer=TIMBER,bev=0,sub=0);p.box(2.6,2.1,.24,(0,H0+1.35,F+.31),col=GLASS,rough=.1,emit=.9,bev=0,sub=0);p.box(.14,2.5,.28,(0,H0+1.35,F+.31),col=CED,bev=0,sub=0)
    [(fw(p,s*5.4,H0+.9,F+.03,1.1,2.4,0,.6),fw(p,s*5.4,H0+H1+1.,F+.03,1.1,2.4,0,.6)) for s in(-1,1)];quoins(p,-G/2,F,H0,E,.7,.7,.5,-1,1,TRM);quoins(p,G/2,F,H0,E,.7,.7,.5,1,1,TRM);p.cyl(1.0,1.0,.12,(0,E+2.6,F+.12),(pi/2,0,0),seg=18,col=TRM);p.cyl(.86,.86,.14,(0,E+2.6,F+.13),(pi/2,0,0),seg=18,col='#fff3d6',emit=.5);[p.box(.07,.5,.05,(math.sin(t)*.22,E+2.6+math.cos(t)*.22,F+.24),(0,0,-t),col=BRZ,bev=0,sub=0) for t in(.9,4.2)]
    # the arrival side: a broad stone porch for cars
    for x in cells(-W/2+1.5,W/2-1.5,11):
        for k,(y,h) in enumerate(((H0+1.2,2.4),(H0+H1+.8,2.1),(H0+H1+H2+.8,2.0))):
            if abs(x)<5.4 and k==0:continue
            fw(p,x,y,-D/2-.03 if k else -D/2+.0-.03,1.35,h,pi,[.55,.35,.7][(int(x)+k)%3])
    ston(p,W,H1,3.2,0,H0,-D/2+1.6);[dorm(p,x,E+1.1,-D/2+1.5,1.9,2.0,pi) for x in(-14,-9.3,9.3,14)]
    with at(p,0,0,-D/2-1.2,pi/2):gable(p,5.4,11.,E+.2,5.2,.6,SLT,endcol=PLA,endlayer=PAINT,vent=False)
    plas(p,11.,2*H2+.2,2.2,0,H0+H1,-D/2-1.);[fw(p,x,H0+H1+.9,-D/2-2.13,1.6,3.4,pi,.75,2,3,arch=True) for x in(-3.2,0,3.2)]
    Zp=-D/2-7.2;p.box(13.6,.5,11.6,(0,H0+H1+.25,Zp),col=TRM,bev=0,sub=2);corn(p,13.6,11.6,0,H0+H1+.3,Zp,.3,.5);p.box(13.2,.1,11.2,(0,H0+H1-.02,Zp),col=CED,layer=TIMBER,bev=0,sub=2);p.box(14.,.16,11.8,(0,.04,Zp),col=FLOOR,layer=FLAG,bev=0,sub=2)
    for x in(-5.9,-2.0,2.0,5.9):
        for z in(Zp-5.,Zp+.4):
            if abs(x)<3 and z>Zp:continue
            ston(p,1.25,H0+H1,1.25,x,0,z);p.box(1.5,.24,1.5,(x,H0+H1-.4,z),col=TRM,bev=0,sub=0)
    balus(p,[(-6.4,Zp+5.),(-6.4,Zp-5.4),(6.4,Zp-5.4),(6.4,Zp+5.)],H0+H1+.75,.8,pier=4.2);door(p,0,H0,-D/2-2.15,3.0,3.1,pi,CED,TRM);steps_=[p.box(5.-i*.0,H0/3*(i+1),.4,(0,H0/6*(i+1),-D/2-3.3+i*.4),col=STONE,layer=FLAG,bev=0,sub=2) for i in range(3)];[lantern(p,x,H0+H1-1.0,Zp,.42) for x in(-3.,3.)]
    [urn(p,s*3.4,-D/2-2.9,H0-.6,1.3) for s in(-1,1)];cupola(p,0,E+6.6,0,2.0,COP)
@prop
def cxTower(p): # the crown: a square belvedere on the ridge with a copper roof, and a winter garden of glass in front of the great hall
    E=H0+H1+2*H2;y=E+3.0;S_=7.2;ston(p,S_,3.2,S_,0,y,-1.6);plas(p,S_-.3,5.6,S_-.3,0,y+3.2,-1.6);corn(p,S_,S_,0,y+3.0,-1.6,.2,.4);corn(p,S_,S_,0,y+8.7,-1.6,.6,.6)
    for k in range(4):
        with at(p,0,y,-1.6,k*pi/2):[fw(p,x,3.9,S_/2-.12,1.35,3.2,0,.8,2,3,arch=True) for x in(-2.1,0,2.1)];balus(p,[(-S_/2-.35,S_/2+.35),(S_/2+.35,S_/2+.35)],9.25,.8,pier=3.9)
    p.lathe([(2.9,0),(2.9,2.4),(3.3,2.6),(3.3,2.8)],8,(0,y+9.2,-1.6),(0,pi/8,0),col=TRM,smooth=False);[fw(p,math.sin(a)*2.72,y+9.5,-1.6+math.cos(a)*2.72,1.2,1.7,a,.95) for a in [i*pi/4 for i in range(8)]];p.lathe([(3.5,0),(3.3,.5),(2.7,1.9),(1.5,3.2),(.5,3.9),(.3,4.8),(.06,7.2)],16,(0,y+12.,-1.6),col=COP,rough=.5,metal=.25);p.sph(.28,(0,y+17.,-1.6),seg=8,ring=6,col=BRASS,metal=.9,rough=.25)
@prop
def cxGarden(p): # the winter garden: iron and glass, palms inside
    R=7.4;p.lathe([(R+.5,0),(R+.5,H0),(R,H0),(0,H0)],20,arc=pi,at=(0,0,0),rot=(0,-pi/2,0),col=STN2,layer=FLAG);n=10;A=np.linspace(-pi/2,pi/2,n+1);h=4.4
    f=lambda a,r,y:(math.sin(a)*r,y,math.cos(a)*r)
    for i,(a,b) in enumerate(zip(A[:-1],A[1:])):
        p.sheet([f(a,R,H0+.7),f(b,R,H0+.7),f(b,R,H0+h),f(a,R,H0+h)],col='#31545a',rough=.06,emit=.34);p.sheet([f(a,R,H0+h),f(b,R,H0+h),f(b,R*.56,H0+h+2.3),f(a,R*.56,H0+h+2.3)],col='#4a7a80',rough=.06,emit=.28);p.sheet([f(a,R*.56,H0+h+2.3),f(b,R*.56,H0+h+2.3),(0,H0+h+3.5,0)],col='#5b8d92',rough=.06,emit=.26);p.sheet([f(a,R+.04,H0),f(b,R+.04,H0),f(b,R+.04,H0+.72),f(a,R+.04,H0+.72)],col=STN,layer=FLAG)
        m=(a+b)/2;p.rod(f(m,R+.03,H0+.7),f(m,R+.03,H0+h),.04,seg=4,col=WHITE)
    for a in A:p.rod(f(a,R,H0),f(a,R,H0+h),.09,seg=5,col=WHITE);p.tube([f(a,R,H0+h),f(a,R*.56,H0+h+2.3),(0,H0+h+3.55,0)],.07,4,col=WHITE)
    for r,y in((R,h),(R,2.9),(R*.56,h+2.3),(R*.79,h+1.15)):p.tube([f(a,r+.03,H0+y) for a in np.linspace(-pi/2,pi/2,21)],.06,4,col=WHITE)
    p.lathe([(.7,0),(.5,.3),(.5,.9),(.62,1.),(.1,1.5),(0,2.4)],8,(0,H0+h+3.3,0),col=COP,rough=.5,metal=.3);p.box(2.6,2.7,.3,(0,H0+1.35,R),col=WHITE,bev=0,sub=0);p.box(2.1,2.4,.36,(0,H0+1.25,R),col='#2c4a4e',rough=.1,emit=.7,bev=0,sub=0);steps(p,0,R+.1,3.2,3,H0,STONE)
def wing(p,L=40.,D=13.,end=True): # guest rooms: from x=0 outwards, a balcony for each on the sea side, a round tower at the far corner
    E=H0+H1+H2;ston(p,L+.4,H0+.1,D+.4,L/2,-.1,0,col=STN2);ston(p,L,H1,D,L/2,H0,0);plas(p,L,H2,D,L/2,H0+H1,0);corn(p,L,D,L/2,H0+H1-.3,0,.18,.42);corn(p,L,D,L/2,E-.25,0,.5,.55)
    with at(p,L/2,0,0):hip(p,L,D,E+.2,6.0,.85,SLT,th=.16)
    n=8;X=cells(1.6,L-4.2,n)
    for i,x in enumerate(X):
        fw(p,x,H0+.15,D/2+.03,2.0,2.9,0,[.62,.4,.7][i%3],2,2,arch=True);fw(p,x,H0+H1+.25,D/2+.03,1.8,2.45,0,[.45,.7,.55][i%3]);balc(p,x,H0+H1+.25,D/2,3.2,1.45)
        if i%2==0:dorm(p,x+2.1,E+.85,D/2-1.5,2.3,2.1)
        fw(p,x,H0+1.1,-D/2-.03,1.3,2.0,pi,.4);fw(p,x,H0+H1+.7,-D/2-.03,1.3,1.9,pi,.5)
        if i%2:dorm(p,x-2.1,E+.85,-D/2+1.5,1.9,2.0,pi)
        # a small garden terrace for each ground-floor room
        p.box(3.6,.3,2.6,(x,H0-.45,D/2+1.3),col=FLOOR,layer=FLAG,bev=0,sub=1.8);hedge(p,.45,.75,2.3,x+2.05,H0-.3 if 0 else .1,D/2+1.3,0,LEAF,i)
    for x in(X[2]+2.1,X[5]+2.1):stack(p,x,E+1.6,-2.2,6.8,1.7,1.1)
    with at(p,X[3]+2.1,0,D/2-2.2,pi/2):gable(p,6.6,6.4,E+.2,4.4,.5,SLT,endcol=PLA,endlayer=PAINT,vent=False)
    plas(p,6.4,H2+.3,1.1,X[3]+2.1,H0+H1,D/2+.4);ston(p,6.4,H0+H1,1.1,X[3]+2.1,0,D/2+.4);fw(p,X[3]+2.1,H0+H1+.3,D/2+.98,3.6,2.5,0,.75,4,2);fw(p,X[3]+2.1,H0+.3,D/2+.98,3.4,2.5,0,.6,4,2,arch=True);fw(p,X[3]+2.1,E+1.2,D/2+.98,1.5,1.7,0,.8,2,2,arch=True);balc(p,X[3]+2.1,H0+H1+.25,D/2+.95,5.2,1.3)
    turret(p,L-.6,D/2-.8,3.1,0,E+1.3,6.2,18,H0+H1,7,-.9,2.5,fl=1);[fw(p,L+.03,y,z,1.4,2.1,pi/2,.5) for z in(-4.2,-1.) for y in(H0+1.1,H0+H1+.7)]
@prop
def cxWingE(p):wing(p)
mirror(ALL['cxWingE'],'cxWingW')
@prop
def cxTerrace(p): # the sea terrace: stone floor, balustrade, stairs down to the lawn, tables under parasols. z=0 at the front of the hotel
    W=60.;D=15.;p.box(W,.9,D,(0,-.2,D/2),col=STN2,layer=FLAG,bev=0,sub=2.4,top=FLAG,tcol=FLOOR);y=.26;balus(p,[(-W/2+.3,.5),(-W/2+.3,D-.3),(-6.,D-.3)],y);balus(p,[(6.,D-.3),(W/2-.3,D-.3),(W/2-.3,.5)],y)
    for i in range(4):p.box(11.2-.0,.9-.22*i-.02,.5,(0,(.9-.22*i)/2-.65,D+.25+i*.5),col=STONE,layer=FLAG,bev=0,sub=2)
    [urn(p,s*6.3,D-.3,y+1.05,1.15) for s in(-1,1)];[urn(p,s*(W/2-.3),D-.3,y+1.05,1.15) for s in(-1,1)]
    for s in(-1,1):
        for i,(x,z) in enumerate(((10.5,4.),(14.5,8.6),(18.5,4.),(22.5,8.6),(26.3,4.))):
            table(p,s*x,z,.55,y,BRZ,CREAM);[chair(p,s*x+math.sin(a)*1.0,z+math.cos(a)*1.0,a+pi,y,BRZ,TEAL) for a in(.5,2.07,3.64,5.2)];umbrella(p,s*x,z,1.75,2.7,y,CREAM,CREAM if i%2 else '#e4d6b4')
        firebowl(p,s*9.2,11.8,y,.8);[club_chair(p,s*9.2+math.sin(a)*2.1,11.8+math.cos(a)*1.75,a+pi,y,'#b89b72') for a in(1.0,2.2,4.1,5.3)]
@prop
def cxPool(p): # an infinity pool along the lawn, loungers and striped cabanas either side. 34 x 15
    W=34.;p.box(W,.5,15.,(0,-.08,0),col=FLOOR,layer=FLAG,bev=0,sub=2.4);P=[(-12,-2.4),(-10.6,-4.2),(10.6,-4.2),(12,-2.4),(12,3.2),(-12,3.2)];p.extrude([(a,-b) for a,b in P][::-1] if 0 else [(a,-b) for a,b in P[::-1]],.12,(0,.16,0),(-pi/2,0,0),col=SEAG,rough=.05,emit=.14);[p.tube([(a[0],.24,a[1]),(b[0],.24,b[1])],.16,4,col=TRM,capends=False) for a,b in zip(P,P[1:]+P[:1])]
    for s in(-1,1):
        for i in range(4):x=s*(2.1+i*2.7);lounger(p,x,-5.9,0,.17,CREAM);
        for i in range(2):
            x=s*14.6;z=-4.+i*6.2
            with at(p,x,.17,z,-s*pi/2):[post(p,a,b,2.5,.12,0,TRM) for a in(-1.5,1.5) for b in(-1.2,1.2)];hip(p,3.1,2.5,2.55,.9,.2,'#efe6d2',layer=PAINT);p.box(3.0,2.3,.05,(0,1.2,-1.2),col='#e8dcc0',bev=0,sub=0);p.box(2.1,.35,1.5,(0,.25,0),col=CREAM,bev=.05,sub=0);p.box(2.1,.14,.3,(0,.5,-.55),col=TEAL,bev=.04,sub=0);p.box(3.1,.3,.05,(0,2.4,1.24),col=TEAL,bev=0,sub=0)
    [umbrella(p,s*x,-6.2,1.3,2.5,.17,TEAL,CREAM) for s in(-1,1) for x in(3.45,8.85)];[urn(p,s*12.9,5.6,.17,1.1) for s in(-1,1)]
# ---------- the star restaurant on its point: a stone dining room first, then the round glass one over the sea, then the wine tower and the chef's terrace
@prop
def cxStar1(p):
    W=13.;D=8.5;base(p,W+.5,D+.5,0,0,.6,STN2,FLAG);ston(p,W,3.9,D,0,.5,0);corn(p,W,D,0,4.3,0,.4,.5)
    with at(p,0,0,0):hip(p,W,D,4.75,3.6,.7,SLT)
    [fw(p,x,.75,D/2+.03,2.0,2.5,0,.85,2,2,arch=True) for x in(-4.5,-1.5,1.5,4.5)];[fw(p,s*(W/2+.03),.9,z,1.5,2.4,s*pi/2,.8) for s in(-1,1) for z in(-2,1.4)];door(p,0,.55,-D/2-.05,1.9,2.5,pi,TEAL,TRM);steps(p,0,D/2+3.6,3.4,2,.45,STONE)
    with at(p,0,0,-D/2-.9,pi/2):gable(p,2.6,3.6,3.6,1.7,.3,SLT,endcol=STN,endlayer=FLAG,vent=False)
    [post(p,s*1.5,-D/2-2.,3.1,.22,.4,CED) for s in(-1,1)];p.box(W+1.,.45,3.4,(0,.2,D/2+1.9),col=FLOOR,layer=FLAG,bev=0,sub=2);stack(p,-4.4,5.4,-1.2,4.6,1.4,1.);stack(p,4.4,5.4,-1.2,4.6,1.4,1.)
    for x in(-5.2,-2.6,2.6,5.2):table(p,x,D/2+1.9,.45,.43,BRZ,'#fbf7ea');[chair(p,x+s*.8,D/2+1.9,-s*pi/2,.43,BRZ,TEAL) for s in(-1,1)];p.sph(.07,(x,1.25,D/2+1.9),seg=6,ring=4,col='#ffd08a',emit=1.)
@prop
def cxStar2(p): # the round room: nothing but glass between the table and the sea. Stands in front of cxStar1
    R=8.2;p.lathe([(R+1.,-2.5),(R+1.,.45),(R+.9,.55),(0,.55)],30,col=STN2,layer=FLAG);p.lathe([(R,.55),(R,1.0)],30,col=STN,layer=FLAG);n=20
    for i in range(n):
        a,b=2*pi*i/n,2*pi*(i+1)/n;f=lambda t,r,y:(math.sin(t)*r,y,math.cos(t)*r);p.sheet([f(a,R-.04,1.),f(b,R-.04,1.),f(b,R-.04,4.5),f(a,R-.04,4.5)],col='#33474f',rough=.04,emit=.95);p.rod(f(a,R,.9),f(a,R,4.6),.10,seg=5,col=BRZ);p.rod(f((a+b)/2,R,3.5),f(a,R,3.5),.04,seg=4,col=BRZ);p.rod(f((a+b)/2,R,3.5),f(b,R,3.5),.04,seg=4,col=BRZ)
        t=(a+b)/2;p.box(.3,.10,1.3,f(t,R+.7,4.62),(0,t,0),col=CED,bev=0,sub=0)
    p.lathe([(R+1.34,4.5),(R+1.38,4.78),(R+1.1,4.86)],30,col=COP,rough=.5,metal=.22);p.lathe([(R+1.15,4.82),(R*.66,6.5),(R*.35,7.35)],30,col=SLT,layer=ROOF);[p.tube([(math.sin(t)*(R+1.14),4.88,math.cos(t)*(R+1.14)),(math.sin(t)*R*.66,6.58,math.cos(t)*R*.66),(math.sin(t)*R*.35,7.42,math.cos(t)*R*.35)],.07,4,col=COP,capends=False) for t in np.linspace(0,2*pi,11)[:-1]];p.lathe([(R*.35,7.3),(R*.35,7.95)],24,col='#3a4d55',rough=.05,emit=1.)
    p.lathe([(R*.41,7.9),(R*.41,8.05),(R*.2,8.8),(.1,9.2),(.05,10.6)],24,col=COP,rough=.5,metal=.22);p.extrude([(math.cos(k*pi/4)*(.55 if k%2==0 else .2),math.sin(k*pi/4)*(.55 if k%2==0 else .2)) for k in range(8)],.08,(0,10.9,0),col=BRASS,metal=.9,rough=.25)
    balus(p,[(math.sin(a)*(R+3.4),math.cos(a)*(R+3.4)) for a in np.linspace(-1.75,1.75,15)],.28,.8,pier=9);p.cyl(R+3.8,R+3.9,.5,(0,.05,0),seg=34,col=FLOOR,layer=FLAG)
    for a in np.linspace(-1.5,1.5,6):x,z=math.sin(a)*(R+2.1),math.cos(a)*(R+2.1);table(p,x,z,.42,.3,BRZ,'#fbf7ea');[chair(p,x+math.cos(a)*s*.8,z-math.sin(a)*s*.8,a-s*pi/2,.3,BRZ,TEAL) for s in(-1,1)];p.sph(.07,(x,1.12,z),seg=6,ring=4,col='#ffd08a',emit=1.)
@prop
def cxStar3(p): # the wine tower, and the chef's table under a vine pergola. Stands beside cxStar1, to its left
    turret(p,0,0,3.0,0,9.6,5.0,18,4.6,6,-2.2,2.2,SLT,1);p.box(7.,.5,7.6,(-5.6,.2,.6),col=FLOOR,layer=FLAG,bev=0,sub=2);pergola(p,-5.6,.6,6.2,6.6,.4,2.9,CED);p.box(3.6,.09,1.15,(-5.6,1.18,.6),col=WOOD,layer=TIMBER,turn=True,bev=.02);[p.box(.14,.75,.9,(-5.6+s*1.4,.8,.6),col=DARK,bev=0,sub=0) for s in(-1,1)];[chair(p,-5.6+x,.6+s*.95,0 if s<0 else pi,.43,CED,CREAM) for x in(-1.35,-.45,.45,1.35) for s in(-1,1)];[p.sph(.09,(-5.6+x,1.35,.6),seg=6,ring=4,col='#ffd08a',emit=1.) for x in(-1,0,1)]
    r=np.random.default_rng(3);[ball(p,r.uniform(.4,.7),-5.6+r.uniform(-3,3),3.55,.6+r.uniform(-3.2,3.2),LEAF2,7,(1.2,.45,1.2)) for _ in range(20)];[p.sph(.10,(-5.6+r.uniform(-3,3),3.2,.6+r.uniform(-3,3)),seg=5,ring=4,col='#5b3f78') for _ in range(18)]
# ---------- the golf club
@prop
def cxClubA(p): # the first golf shop: a stone cottage with a deep porch
    W=11.;D=7.5;base(p,W+.4,D+.4,0,0,.5,STN2,FLAG);ston(p,W,3.3,D,0,.4,0)
    with at(p,0,0,0):gable(p,W,D,3.75,3.1,.6,SLT,endcol=CED,endlayer=SIDING)
    p.box(W+.6,.42,3.,(0,.2,D/2+1.5),col=FLOOR,layer=FLAG,bev=0,sub=2);slab(p,[(-W/2-.6,2.9,D/2+3.2),(W/2+.6,2.9,D/2+3.2),(W/2+.6,3.8,D/2-.2),(-W/2-.6,3.8,D/2-.2)],.12,SLT);[post(p,x,D/2+2.8,2.5,.24,.4,CED) for x in(-5.3,-1.8,1.8,5.3)];door(p,0,.45,D/2+.03,1.8,2.3,0,GREEN,TRM);[fw(p,x,1.0,D/2+.03,1.9,1.9,0,.6) for x in(-3.5,3.5)];[dorm(p,x,4.1,D/2-1.1,1.7,1.6) for x in(-2.6,2.6)];stack(p,-W/2-.1,0,-.5,8.2,1.5,1.4);[bag(p,x,D/2+2.2,.2,c,.42) for x,c in((-3.6,NAVY),(-3.1,OX),(3.3,GREEN))];[fw(p,x,1.0,-D/2-.03,1.3,1.6,pi,.5) for x in(-3.5,0,3.5)];p.box(3.4,.6,.1,(0,3.2,D/2+3.22),col=GREEN,rough=.5,bev=.02)
@prop
def cxClubB(p): # the clubhouse proper: a long verandah, two gables and a clock tower. Pro shop left, lockers right
    W=26.;D=11.;E=4.9;base(p,W+.5,D+.5,0,0,.6,STN2,FLAG);ston(p,W,4.4,D,0,.5,0);corn(p,W,D,0,4.5,0,.4,.5)
    with at(p,0,0,0):hip(p,W,D,E,4.9,.8,SLT)
    for s in(-1,1):
        x=s*9.2;ston(p,6.6,4.6,2.2,x,.5,D/2+1.)
        with at(p,x,0,D/2-1.3,pi/2):gable(p,7.,6.6,E+.1,3.9,.5,SLT,endcol=CED,endlayer=SIDING,vent=False)
        fw(p,x,.95,D/2+2.13,4.2,2.6,0,.75,4,2);fw(p,x,5.5,D/2+2.18,1.7,1.5,0,.7,2,2);[fw(p,s*(W/2+.03),1.1,z,1.4,2.1,s*pi/2,.5) for z in(-3,0,3)];stack(p,s*5.5,6.6,-1.6,5.4,1.6,1.);hedge(p,5.6,.7,.7,x,0,D/2+2.8,0,LEAF,3)
    p.box(11.8,.55,4.2,(0,.25,D/2+2.),col=FLOOR,layer=FLAG,bev=0,sub=2);slab(p,[(-5.9,3.3,D/2+4.1),(5.9,3.3,D/2+4.1),(5.9,4.6,D/2-.2),(-5.9,4.6,D/2-.2)],.14,SLT);[post(p,x,D/2+3.7,2.85,.26,.5,CED) for x in(-5.5,-2.,2.,5.5)];steps(p,0,D/2+4.1,4.,2,.5,STONE);door(p,0,.55,D/2+.03,2.3,2.6,0,GREEN,TRM);[fw(p,x,.9,D/2+.03,2.1,2.3,0,.65) for x in(-3.6,3.6)]
    [(club_chair(p,x,D/2+2.2,.2 if x<0 else -.2,.52,'#7a5136')) for x in(-4.3,-2.9,2.9,4.3)];[dorm(p,x,E+1.,D/2-1.3,1.8,1.8) for x in(-3.2,3.2)];[fw(p,x,1.1,-D/2-.03,1.4,2.1,pi,.5) for x in(-10,-7,-4,4,7,10)];door(p,0,.55,-D/2-.05,2.2,2.5,pi,GREEN,TRM)
    ston(p,4.,4.,4.,0,E+1.9,-.6);corn(p,4.,4.,0,E+5.6,-.6,.35,.4)
    for k in range(4):
        with at(p,0,E+4.3,-.6,k*pi/2):p.cyl(1.15,1.15,.1,(0,0,2.03),(pi/2,0,0),seg=20,col=TRM);p.cyl(1.0,1.0,.12,(0,0,2.05),(pi/2,0,0),seg=20,col='#fff3d6',emit=.5);[p.box(.08,l,.05,(math.sin(t)*l/2,math.cos(t)*l/2,2.13),(0,0,-t),col=BRZ,bev=0,sub=0) for t,l in((.9,.55),(4.6,.8))]
    p.lathe([(3.2,0),(2.9,.4),(1.2,2.6),(.1,4.4),(.05,5.6)],4,(0,E+6.,-.6),(0,pi/4,0),col=SLT,layer=ROOF,smooth=False);p.sph(.16,(0,E+11.5,-.6),seg=7,ring=5,col=BRASS,metal=.9,rough=.3)
@prop
def cxClubC(p): # the members' wing: a library, a bar for old whisky and a cigar terrace round a fire. Stands at the left end of cxClubB
    W=12.;D=9.;ston(p,W+.3,.6,D+.3,0,0,0,col=STN2);ston(p,W,7.6,D,0,.5,0);corn(p,W,D,0,8.0,0,.5,.5)
    with at(p,0,0,0):hip(p,W,D,8.4,4.2,.7,SLT)
    for x in(-3.6,0,3.6):fw(p,x,.9,D/2+.03,2.,2.7,0,.8,2,2,arch=True);fw(p,x,5.0,D/2+.03,1.7,2.2,0,.6);balc(p,x,5.,D/2,2.8,1.2)
    [fw(p,-W/2-.03,y,z,1.4,2.1,-pi/2,.55) for z in(-2.4,1.4) for y in(1.1,5.)];[fw(p,x,y,-D/2-.03,1.4,2.1,pi,.5) for x in(-3.6,0,3.6) for y in(1.1,5.)];stack(p,-3.6,10.,-1.4,4.4,1.7,1.1)
    p.box(W,.5,6.4,(0,.2,D/2+3.3),col=FLOOR,layer=FLAG,bev=0,sub=2);balus(p,[(-W/2+.2,D/2+.4),(-W/2+.2,D/2+6.2),(W/2-.2,D/2+6.2)],.44,.75,pier=3.);firebowl(p,0,D/2+3.4,.45,.9);[club_chair(p,math.sin(a)*2.5,D/2+3.4+math.cos(a)*2.1,a+pi,.45,'#6b3a26') for a in(.6,1.7,2.6,3.7,4.6,5.7)]
# ---------- spa, pools by the sea, chapel
@prop
def cxSpa(p): # a low cloister of pale stone round a warm pool
    for x,w in((-10.,7.),(10.,7.)):
        ston(p,w,3.6,15.,x,.4,0,col='#d6c8ab');corn(p,w,15.,x,3.9,0,.35,.4)
        with at(p,x,0,0,pi/2):hip(p,15.,w,4.25,2.3,.55,SLT)
        s=1 if x>0 else -1;[fw(p,x-s*(w/2+.03),.7,z,1.9,2.5,-s*pi/2,.7,2,2,arch=True) for z in(-4.6,-1.4,1.8,5.)];[fw(p,x+s*(w/2+.03),1.,z,1.2,1.8,s*pi/2,.5) for z in(-5,-1.7,1.7,5)];fw(p,x,.8,7.53,3.0,2.5,0,.75,3,2)
    ston(p,13.4,4.6,7.,0,.4,-4.,col='#d6c8ab');corn(p,13.4,7.,0,4.9,-4.,.4,.45)
    with at(p,0,0,-4.):hip(p,13.4,7.,5.3,2.8,.6,SLT)
    arches(p,-6.,6.,4,-.3,.4,4.3,.5,'#d6c8ab',2.4,.6);cupola(p,0,7.6,-4.,1.8,COP,False);p.box(28.,.44,16.5,(0,.18,.3),col=FLOOR,layer=FLAG,bev=0,sub=2.2);P=[(-4.6,2.2),(4.6,2.2),(4.6,6.6),(-4.6,6.6)];p.extrude([(a,-b) for a,b in P[::-1]],.1,(0,.44,0),(-pi/2,0,0),col=SEAG,rough=.05,emit=.2);[p.tube([(a[0],.5,a[1]),(b[0],.5,b[1])],.16,4,col=TRM,capends=False) for a,b in zip(P,P[1:]+P[:1])];[lounger(p,x,7.7 if 0 else 1.1,0,.40,CREAM) for x in(-4.,-2.4,2.4,4.)]
    door(p,0,.45,-7.6,2.,2.5,pi,'#5b7f78',TRM);[urn(p,s*5.6,7.4,.4,1.1) for s in(-1,1)];[p.lathe([(.5,0),(.62,.6),(.55,2.2),(.3,4.2),(0,5.2)],8,(s*14.4,0,z),col=LEAF,layer=HEDGE) for s in(-1,1) for z in(-5.5,-1.5,2.5,6.5)]
@prop
def cxSpa2(p): # the thermal garden: round pools, steam and a glass sauna looking out to sea
    p.cyl(7.6,7.6,.4,(0,.1,0),seg=34,col=FLOOR,layer=FLAG)
    for x,z,r,c in((-2.9,1.2,2.6,SEAG),(3.1,-.6,2.1,'#7cc4c4'),(1.7,4.2,1.5,'#9ad4cf'),(-2.3,-3.9,1.3,'#4f8fb0')):p.lathe([(r+.34,.3),(r+.34,.72),(r,.72),(r,.5)],22,(x,0,z),col=STN,layer=FLAG);p.cyl(r,r,.04,(x,.62,z),seg=20,col=c,rough=.05,emit=.25)
    p.box(3.2,.3,2.6,(3.6,.3,-5.),col=STN2,layer=FLAG,bev=0);p.box(3.,2.5,2.4,(3.6,1.6,-5.),col=CED,layer=SIDING,bev=0);p.box(2.6,1.9,.1,(3.6,1.6,-3.78),col='#1b282e',rough=.05,emit=.9,bev=0);p.box(3.6,.2,3.,(3.6,2.95,-5.),col=SLT2,bev=.02);r=np.random.default_rng(5);[ball(p,r.uniform(.5,.9),math.sin(a)*7.9,.4,math.cos(a)*7.9,LEAF if k%2 else LEAF2,7,(1.1,.8,1.1)) for k,a in enumerate(np.linspace(-2.2,2.2,17))];[lantern(p,x,.75,z,.26) for x,z in((-6.2,0),(6.3,1.4),(-.1,-6.),(-4.9,5.))]
@prop
def cxOcean(p): # warm salt-water pools set in the rocks, one spilling into the next. Water at y=0..1.2
    r=np.random.default_rng(9);Q=[(-7.5,-1.5,4.2,3.0,1.3),(.5,-.5,4.6,3.2,.75),(8.3,1.2,3.8,2.8,.25)]
    for k,(x,z,a,b,y) in enumerate(Q):
        pts=[(x+math.cos(t)*a*(1+.10*math.sin(3*t+k)),z+math.sin(t)*b*(1+.12*math.sin(2*t+k*2))) for t in np.linspace(0,2*pi,23)[:-1]];p.extrude([(u,-v) for u,v in pts[::-1]],1.6,(0,y-.75,0),(-pi/2,0,0),col='#8d8271',layer=CONC);p.extrude([(x+(u-x)*.88,-(z+(v-z)*.88)) for u,v in pts[::-1]],.06,(0,y+.08,0),(-pi/2,0,0),col=['#79c4c2','#5fb3bb','#4a9fb0'][k],rough=.05,emit=.2)
        for i,(u,v) in enumerate(pts):q=r.uniform(.45,.85);p.sph(q,(u,y-.05,v),seg=7,ring=5,sc=(r.uniform(.9,1.4),r.uniform(.5,.9),r.uniform(.9,1.3)),col=tint('#8f8472',r.uniform(.8,1.15)),layer=CONC)
    [p.sheet([(x-.7,y0,z+.3),(x+.7,y0,z+.3),(x+.6,y1,z-.2),(x-.6,y1,z-.2)][::1],double=True,col='#e4f2f2',emit=.1) for x,z,y0,y1 in((-3.4,.2,.8,1.32),(4.6,1.2,.3,.8))];p.box(20.,.16,2.8,(0,1.3,-5.2),col='#a58563',layer=DECK,bev=.02);[lounger(p,x,-5.2,0,1.38,CREAM) for x in(-7,-5.3,-1.,.7,5.,6.7)];[umbrella(p,x,-5.4,1.3,2.4,1.36,TEAL,CREAM) for x in(-6.1,-.1,5.9)];[lantern(p,x,1.7,-4.,.24) for x in(-9,-3,3,9)]
@prop
def cxStairs(p): # timber stairs that zigzag down the cliff: top at (0,0,0), foot at y=-22
    n=6;h=22./n;W=8.;p.box(2.2,.14,7.2,(-5.,.02,-2.6),col='#a5805a',layer=DECK,bev=0,sub=0);[p.tube([(-5.+s*1.05,1.1,-6.2),(-5.+s*1.05,1.1,1.)],.05,4,col=CED) for s in(-1,1)];[p.box(.09,1.1,.09,(-5.+s*1.05,.55,z),col=CED,bev=0,sub=0) for s in(-1,1) for z in(-6.1,-3.7,-1.4,.9)]
    for k in range(n):
        s=1 if k%2==0 else -1;y=-k*h;z=.8+k*1.9;a=(-s*W/2,y,z);b=(s*W/2,y-h,z);L=math.hypot(W,h)
        for o in(-.65,.65):p.box(L,.28,.1,(0,y-h/2+.02,z+o),(0,0,-s*math.atan2(h,W)),col=CED,bev=0,sub=0);p.tube([(a[0],a[1]+1.05,z+o),(b[0],b[1]+1.05,z+o)],.05,4,col=CED);[p.box(.07,1.05,.07,(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t+.5,z+o),col=CED,bev=0,sub=0) for t in(.25,.5,.75)]
        m=13
        for i in range(m):t=(i+.5)/m;p.box(W/m*1.02,.06,1.25,(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t+.1,z),col='#a5805a',layer=TIMBER,bev=0,sub=0)
        p.box(2.,.12,3.4,(b[0]+s*.9,b[1]+.04,z+.95),col='#a5805a',layer=DECK,bev=0,sub=0);[p.box(.2,6.,.2,(b[0]+s*(.9+e*.9),b[1]-3.,z+.95+q*1.5),col=DARK,bev=0,sub=0) for e in(-1,1) for q in(-1,1)];p.box(.07,.07,3.4,(b[0]+s*1.85,b[1]+1.08,z+.95),col=CED,bev=0,sub=0)
@prop
def cxChapel(p): # a little chapel: stone gable, a wall of glass to the sea, a bell
    W=8.;D=14.;base(p,W+.6,D+.6,0,0,.5,STN2,FLAG);[ston(p,.6,4.2,D,s*(W/2-.3),.4,0) for s in(-1,1)]
    with at(p,0,0,0,pi/2):gable(p,D,W,4.55,6.2,.6,SLT,ends=False,th=.16)
    for z,g in((D/2-.1,1),(-D/2+.1,0)):
        if g:P=[(-W/2+.5,0),(W/2-.5,0),(W/2-.5,4.1),(0,10.),(-W/2+.5,4.1)];p.extrude(P,.1,(0,.5,z),col='#22343b',rough=.05,emit=.9);[p.box(.13,.1+(4.1+5.9*(1-abs(x)/(W/2-.5))),.2,(x,.5+(4.1+5.9*(1-abs(x)/(W/2-.5)))/2,z+.05),col=CED,bev=0,sub=0) for x in(-2.3,-1.15,0,1.15,2.3)];[p.box(W-1.,.12,.2,(0,y,z+.05),col=CED,bev=0,sub=0) for y in(2.8,4.6)];p.box(4.4,.12,.2,(0,7.2,z+.05),col=CED,bev=0,sub=0)
        else:p.extrude([(-W/2+.3,0),(W/2-.3,0),(W/2-.3,4.1),(0,10.2),(-W/2+.3,4.1)],.5,(0,.45,z),col=STN,layer=FLAG);door(p,0,.5,z-.28,2.,2.9,pi,CED,TRM);p.cyl(1.1,1.1,.1,(0,6.2,z-.27),(pi/2,0,0),seg=18,col=TRM);p.cyl(.95,.95,.12,(0,6.2,z-.28),(pi/2,0,0),seg=18,col='#35506a',emit=.8)
    [fw(p,s*(W/2+.03),1.1,z,1.0,2.3,s*pi/2,.8,2,2,arch=True) for s in(-1,1) for z in(-4.4,-1.5,1.4,4.3)];[p.box(.4,2.4,.4,(s*.6,11.5,-D/2+.8),col=STN,layer=FLAG,bev=0,sub=0) for s in(-1,1)];p.lathe([(.3,0),(.26,.3),(.12,.5),(0,.55)],10,(0,11.4,-D/2+.8),col=BRASS,metal=.9,rough=.3)
    with at(p,0,0,-D/2+.8,pi/2):gable(p,1.2,1.7,12.6,.8,.2,SLT,endcol=STN,vent=False)
@prop
def cxLawn(p): # the wedding lawn: an arch of roses over the sea, white chairs, a petal aisle
    p.box(1.8,.05,13.,(0,.03,-1.),col='#f5efe2',bev=0,sub=2.4);R=1.9;[p.tube([(math.cos(a)*R,max(0,1.6+math.sin(a)*R) if 0<a<pi else 0,6.2+o) for a in np.linspace(-.5,pi+.5,15)],.06,5,col=WHITE) for o in(-.35,.35)];r=np.random.default_rng(8)
    for a in np.linspace(-.35,pi+.35,26):q=(math.cos(a)*R,1.6+math.sin(a)*R,6.2);ball(p,r.uniform(.22,.38),*q,LEAF2,6);[p.sph(.11,(q[0]+r.uniform(-.3,.3),q[1]+r.uniform(-.25,.3),q[2]+r.uniform(-.1,.45)),seg=5,ring=4,col=['#f6eee2','#e9b9c2','#f4dcc8'][k%3]) for k in range(4)]
    for i in range(6):[chair(p,s*(1.6+j*.78),2.6-i*1.45,0,0,WHITE,WHITE) for j in range(5) for s in(-1,1)];[p.sph(.14,(s*1.1,.5,2.6-i*1.45),seg=6,ring=4,col='#e9b9c2') for s in(-1,1)]
    [urn(p,s*1.5,4.3,0,.9,('#f6eee2','#e9b9c2')) for s in(-1,1)]
# ---------- villas
@prop
def cxVillaA(p): # a garden villa: two suites in stone and cedar with a shared hearth
    W=13.;D=8.;base(p,W+.4,D+.4,0,0,.5,STN2,FLAG);ston(p,W,3.3,D,0,.4,0)
    with at(p,0,0,0):gable(p,W,D,3.75,3.4,.7,SLT,endcol=CED,endlayer=SIDING)
    for s in(-1,1):
        with at(p,s*3.9,0,1.6,pi/2):gable(p,6.,4.6,3.75,2.5,.45,SLT,endcol=CED,endlayer=SIDING,vent=False)
        ston(p,4.6,3.35,1.2,s*3.9,.4,4.);fw(p,s*3.9,.5,4.63,2.8,2.5,0,.7,3,2);p.box(4.8,.4,3.,(s*3.9,.18,6.1),col=FLOOR,layer=FLAG,bev=0,sub=2);lounger(p,s*3.,6.2,0,.38,CREAM);lounger(p,s*4.7,6.2,0,.38,CREAM);hedge(p,.5,1.1,2.8,s*1.35,.1,6.1,0,LEAF,2);hedge(p,.5,.9,2.8,s*6.5,.1,6.1,0,LEAF,4);fw(p,s*(W/2+.03),1.1,-1.,1.3,1.8,s*pi/2,.5);fw(p,s*3.6,1.1,-D/2-.03,1.6,1.7,pi,.5);door(p,s*1.4,.45,-D/2-.03,1.0,2.2,pi,TEAL,TRM,True,False)
    stack(p,0,4.,0,5.4,1.9,1.1);flowers(p,2.,.6,0,0,4.5,['#f3ead8','#c9577a'],14,2,.35);[lantern(p,s*2.2,2.3,-D/2-.14,.18) for s in(-1,1)]
@prop
def cxVillaB(p): # a taller villa for a family: an upstairs balcony and a plunge pool
    W=9.5;D=8.5;base(p,W+.4,D+.4,0,0,.5,STN2,FLAG);ston(p,W,3.4,D,0,.4,0);plas(p,W-.1,2.9,D-.1,0,3.8,0);p.box(W+.2,.25,D+.2,(0,3.85,0),col=TRM,bev=0,sub=2)
    with at(p,0,0,0):hip(p,W,D,6.75,3.2,.7,SLT)
    fw(p,-2.1,.5,D/2+.03,3.2,2.6,0,.75,3,2,arch=False);fw(p,2.4,.5,D/2+.03,2.4,2.6,0,.65);balc(p,0,4.1,D/2,8.6,1.6);[fw(p,x,4.15,D/2+.03,1.9,2.2,0,.6) for x in(-2.9,0,2.9)];[fw(p,s*(W/2+.03),y,z,1.3,1.7,s*pi/2,.5) for s in(-1,1) for z in(-2.2,1.4) for y in(1.1,4.5)];[fw(p,x,y,-D/2-.03,1.3,1.7,pi,.5) for x in(-3.,3.) for y in(1.1,4.5)];door(p,0,.45,-D/2-.03,1.2,2.3,pi,TEAL,TRM);stack(p,-3.2,7.6,-1.,4.2,1.5,1.)
    p.box(W+1.,.4,5.2,(0,.17,D/2+2.6),col=FLOOR,layer=FLAG,bev=0,sub=2);water(p,4.4,2.5,1.8,.40,D/2+3.3);[p.box(4.8,.14,.2,(1.8,.42,D/2+3.3+s*1.35),col=TRM,bev=0,sub=0) for s in(-1,1)];[p.box(.2,.14,2.9,(1.8+s*2.3,.42,D/2+3.3),col=TRM,bev=0,sub=0) for s in(-1,1)];[lounger(p,x,D/2+3.2,0,.37,CREAM) for x in(-3.7,-2.2)];umbrella(p,-2.95,D/2+2.6,1.2,2.4,.37,TEAL,CREAM);[hedge(p,.5,.9,4.8,s*(W/2+.4),.1,D/2+2.6,0,LEAF,3) for s in(-1,1)]
@prop
def cxVillaC(p): # a cliff villa: long, low and mostly glass, with a pool at the edge of the world
    W=17.;D=8.;base(p,W+.6,D+.6,0,0,.5,STN2,FLAG);ston(p,W,3.6,D,0,.4,-.6);p.box(W-1.,3.1,.14,(0,2.1,D/2-.55),col='#1b282e',rough=.05,emit=.85,bev=0,sub=2);[p.box(.16,3.3,.3,(x,2.1,D/2-.5),col=BRZ,bev=0,sub=0) for x in np.linspace(-8,8,9)];ston(p,.9,3.6,1.4,-W/2+.2,.4,D/2);ston(p,.9,3.6,1.4,W/2-.2,.4,D/2);ston(p,1.1,3.6,1.5,1.9,.4,D/2)
    with at(p,-2.6,0,-.2):hip(p,12.8,D+1.4,4.1,2.5,1.0,SLT)
    with at(p,5.6,0,0,pi/2):gable(p,D+2.6,6.6,4.1,3.0,.7,SLT,endcol=CED,endlayer=SIDING,vent=False)
    fw(p,5.6,4.4,D/2+1.36,2.0,1.4,0,.8,3,1);stack(p,1.9,4.3,-.8,5.,2.,1.2);p.box(W+2.,.42,7.4,(0,.18,D/2+3.6),col=FLOOR,layer=FLAG,bev=0,sub=2.2);water(p,9.6,3.,-2.2,.42,D/2+5.2);[p.box(10.,.14,.2,(-2.2,.44,D/2+5.2+s*1.6),col=TRM,bev=0,sub=0) for s in(-1,)];[lounger(p,x,D/2+2.,0,.4,CREAM) for x in(-6.,-4.3,-1.4,.3)];[umbrella(p,x,D/2+1.9,1.3,2.5,.4,CREAM,'#e4d6b4') for x in(-5.15,-.55)];firebowl(p,6.3,D/2+4.3,.4,.7);[club_chair(p,6.3+math.sin(a)*1.8,D/2+4.3+math.cos(a)*1.6,a+pi,.4,'#b89b72') for a in(.8,2.4,3.9,5.4)]
    [fw(p,x,1.1,-D/2-.63,1.3,1.8,pi,.5) for x in(-6.5,-3.5,3.,6.5)];door(p,0,.45,-D/2-.63,1.5,2.4,pi,CED,TRM,True,False)
