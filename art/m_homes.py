# Homes along the fairways. Every house fronts +z with z=0 at the pavement; the garden runs back to z=-26.
from arch import *
from m_club import base,room,steps
from m_play import pool
ALL={}
def prop(f):p=Prop(f.__name__);f(p);ALL[f.__name__]=p;return f
DRV='#a9a292';SHIN='#8d8578';TAUPE='#b9a888';BLUE='#5f7488';RED='#8f4a3a'
FL=[['#f3ead8','#d6637b','#c79bd0'],['#f3ead8','#e9b44c','#d6637b'],['#c79bd0','#f3ead8','#8fa8d8']]
def drive(p,x,w,z0,z1=2.9,col=DRV):
    p.box(w,.09,z1-z0,(x,.0,(z0+z1)/2),col=col,layer=CONC,bev=.01,sub=1.6);[p.box(.16,.11,z1-z0,(x+s*w/2,.0,(z0+z1)/2),col=BRK,layer=BRICK,bev=0,sub=2) for s in(-1,1)]
def path(p,x,w,z0,z1=.2):p.box(w,.08,z1-z0,(x,.0,(z0+z1)/2),col='#c9bda2',layer=FLAG,bev=.01,sub=1.6)
def gdoor(p,x,y,z,w=2.6,h=2.2,col=WHITE,ry=0):
    with at(p,x,y,z,ry):
        p.box(w+.3,h+.16,.1,(0,(h+.16)/2,-.01),col=WHITE,bev=0,sub=0);p.box(w,h,.09,(0,h/2,.03),col=col,bev=0,sub=0)
        for j in range(1,4):p.box(w,.03,.02,(0,h*j/4,.08),col=tint(col,.72),bev=0,sub=0)
        n=int(w/.65)
        for i in range(n):p.box(w/n*.72,h*.15,.03,(-w/2+w*(i+.5)/n,h*.87,.075),col=GLASS,rough=.2,emit=.35,bev=0,sub=0)
def garage(p,x,z,w,d,h,col,layer,roof,cars=1,dcol=WHITE,rise=1.7,front=None):
    room(p,w,d,h,x,z,.06,col,layer)
    with at(p,x,0,z,pi/2):gable(p,d,w,h+.16,rise,.35,roof,endcol=col,endlayer=layer,vent=False)
    f=z+d/2+.02
    for i in range(cars):gdoor(p,x+(i-(cars-1)/2)*2.95,.08,f,2.5,2.15,dcol)
    for sx in(-1,1):lantern(p,x+sx*(w/2-.22),2.1,f+.14,.16)
def dormer(p,x,y,z,w,h,rise,roof,col=WHITE,layer=SIDING,ry=0,shut=None):
    with at(p,x,y,z,ry):
        p.box(w,h,2.6,(0,h/2,-1.3),col=col,layer=layer,bev=0,sub=1.5);window(p,0,.28,.01,w*.55,h*.66,0,2,3,shut,lit=.7)
        with at(p,0,0,-1.25,pi/2):gable(p,2.6,w,h,rise,.22,roof,endcol=col,vent=False)
def mail(p,x,z):p.box(.09,1.0,.09,(x,.5,z),col=WHITE,bev=0,sub=0);p.box(.2,.2,.42,(x,1.08,z),col=GREEN,bev=.03,sub=0);p.box(.02,.14,.05,(x+.11,1.2,z),col=OX,bev=0,sub=0)
def patio(p,x,z,w,d,c1=GREEN,sun=True):
    p.box(w,.1,d,(x,.02,z),col='#d3c6aa',layer=FLAG,bev=.02,sub=1.5);table(p,x,z,.5,.07);[chair(p,x+math.sin(a)*.95,z+math.cos(a)*.95,a+pi,.07,WHITE,c1) for a in(.5,2.1,3.7,5.3)]
    if sun:umbrella(p,x,z,1.45,2.4,.07,c1,CREAM)
def grill_(p,x,z):p.box(1.1,.85,.6,(x,.45,z),col='#54585a',rough=.4,metal=.5,bev=.02,sub=0);p.cyl(.3,.3,1.0,(x,.95,z),(0,0,pi/2),seg=12,col='#2b2e2f',rough=.35,metal=.5)
def swing(p,x,z,ry=0): # a garden swing for the children
    with at(p,x,0,z,ry):
        for s in(-1,1):p.rod((s*1.5,0,-.8),(s*1.3,2.2,0),.05,seg=6,col=WOOD);p.rod((s*1.5,0,.8),(s*1.3,2.2,0),.05,seg=6,col=WOOD)
        p.rod((-1.5,2.2,0),(1.5,2.2,0),.055,seg=6,col=WOOD)
        for a in(-.6,.6):p.box(.5,.05,.25,(a,.55,0),col=OX,bev=0,sub=0);[p.rod((a+s*.22,.55,0),(a+s*.22,2.2,0),.012,seg=4,col=IRON) for s in(-1,1)]
def pergola(p,x,z,w,d,y=0,h=2.5,col=WHITE):
    for sx in(-1,1):
        for sz in(-1,1):post(p,x+sx*(w/2-.15),z+sz*(d/2-.15),h,.16,y,col)
    for sz in(-1,1):p.box(w+.5,.18,.1,(x,y+h+.05,z+sz*(d/2-.15)),col=col,bev=0,sub=0)
    n=int(w/.5)
    for i in range(n+1):p.box(.07,.15,d+.5,(x-w/2+.1+(w-.2)*i/n,y+h+.2,z),col=col,bev=0,sub=0)
def beds(p,L,c=0): # flower beds along a wall: x,z,width
    for i,(x,z,w) in enumerate(L):flowers(p,w,.6,x,.0,z,FL[(c+i)%3],int(w*5),i+2,.34)
def wins(p,X,y,z,w,h,ry=0,shut=None,cols=2,rows=3,lit=.6,**k):[window(p,x,y,z,w,h,ry,cols,rows,shut,lit=lit,**k) for x in X]
def side(p,x,Z,y,w,h,shut=None,lit=.5):[window(p,x,y,z,w,h,pi/2 if x>0 else -pi/2,2,3,shut,lit=lit) for z in Z]
def lounge(p,x,z,c=CREAM,y=.08):
    p.box(.62,.07,1.25,(x,y+.3,z-.15),col=c,bev=.02,sub=0);p.box(.62,.07,.7,(x,y+.5,z+.7),(-.7,0,0),col=c,bev=.02,sub=0);[p.box(.05,.3,.05,(x+a*.26,y+.15,z+b_*.6-.1),col=WOOD,bev=0,sub=0) for a in(-1,1) for b_ in(-1,1)]
@prop
def cottA(p): # white clapboard, green roof, deep porch. Garage on the right
    W,D,Z=9.,7.2,-8.6;f=Z+D/2;b=Z-D/2;base(p,W+.2,D+.2,0-1.6,Z,.45,STONE,FLAG);room(p,W,D,2.85,-1.6,Z,.4,WHITE,SIDING)
    with at(p,-1.6,0,Z):gable(p,W,D,3.37,3.1,.5,GROOF,endcol=WHITE)
    for x in(-3.9,.7):dormer(p,x,3.75,f-.55,1.7,1.5,.75,GROOF)
    dormer(p,-1.6,3.75,b+.55,4.2,1.5,.9,GROOF,ry=pi)
    p.box(W,.4,2.2,(-1.6,.2,f+1.1),col=BRK,layer=BRICK,bev=0,sub=1.5);p.box(W+.2,.07,2.3,(-1.6,.42,f+1.1),col='#a58563',layer=DECK,bev=.02);slab(p,[(-1.6-W/2-.3,2.75,f+2.5),(-1.6+W/2+.3,2.75,f+2.5),(-1.6+W/2+.3,3.45,f-.1),(-1.6-W/2-.3,3.45,f-.1)],.1,GROOF);p.box(W+.3,.2,.12,(-1.6,2.64,f+2.05),col=WHITE,bev=0)
    for x in(-5.85,-3.0,-.2,2.65):post(p,x,f+2.0,2.15,.15,.44)
    xrail(p,-5.8,-3.05,f+2.,.44,.75);xrail(p,-.15,2.6,f+2.,.44,.75);steps(p,-1.6,f+2.2,2.2,2,.42);door(p,-1.6,.45,f+.02,1.1,2.1,0,OX,WHITE,True,False);wins(p,(-4.3,1.1),.95,f+.02,1.5,1.5,0,GREEN)
    chair(p,-4.6,f+1.1,.3,.46,WHITE,GREEN);chair(p,.9,f+1.1,-.3,.46,WHITE,GREEN);table(p,-3.8,f+1.1,.28,.46)
    garage(p,5.3,-9.6,4.3,6.2,2.6,WHITE,SIDING,GROOF,1,CREAM);drive(p,5.3,3.,-6.5);path(p,-1.6,1.4,f+2.9)
    door(p,-1.6,.45,b-.02,1.7,2.1,pi,GREEN,WHITE,True,False);wins(p,(-4.5,1.3),.95,b-.02,1.4,1.45,pi,GREEN);side(p,-1.6-W/2-.02,(Z-1.6,Z+1.6),.95,1.1,1.45,GREEN);chimney(p,-4.8,4.3,Z-.9,2.9,.9,.75)
    patio(p,-1.6,b-2.7,5.6,4.6,GREEN);grill_(p,2.3,b-1.4);beds(p,[(-4.9,f+2.9,2.6),(1.5,f+2.9,2.4),(-4.9,b-.5,2.2),(5.3,-13.2,3.4)]);swing(p,5.2,-18.5,.5);mail(p,3.2,1.0)
@prop
def cottB(p): # grey shingle with a red brick chimney and a bay window. Garage on the left
    W,D,Z=9.4,7.,-8.4;X=1.7;f=Z+D/2;b=Z-D/2;C=blend('#a7aeae',BLUE,.25);base(p,W+.2,D+.2,X,Z,.45,BRK,BRICK);room(p,W,D,2.85,X,Z,.4,C,SIDING)
    with at(p,X,0,Z):gable(p,W,D,3.37,2.8,.5,SLATE,endcol=C)
    with at(p,X+2.4,0,f-1.1,pi/2):gable(p,4.6,4.0,3.37,2.5,.4,SLATE,endcol=WHITE,endlayer=SIDING,vent=False)
    room(p,4.0,1.3,2.85,X+2.4,f+.55,.4,C,SIDING);p.box(4.0,.45,1.3,(X+2.4,.2,f+.55),col=BRK,layer=BRICK,bev=0)
    window(p,X+2.4,.95,f+1.22,2.3,1.6,0,4,3,NAVY,lit=.7);window(p,X+2.4,3.6,f+1.18,.9,1.0,0,2,2,lit=.7);dormer(p,X-2.5,3.7,f-.6,1.7,1.45,.75,SLATE)
    p.box(4.6,.4,1.7,(X-2.3,.2,f+.85),col=BRK,layer=BRICK,bev=0);p.box(4.7,.07,1.8,(X-2.3,.42,f+.85),col='#a58563',layer=DECK,bev=.02);slab(p,[(X-4.9,2.75,f+1.95),(X+.35,2.75,f+1.95),(X+.35,3.35,f-.1),(X-4.9,3.35,f-.1)],.1,SLATE);p.box(4.9,.2,.12,(X-2.3,2.64,f+1.6),col=WHITE,bev=0);[post(p,x,f+1.55,2.15,.15,.44) for x in(X-4.5,X-2.9,X-.2)];xrail(p,X-4.45,X-2.95,f+1.55,.44,.75);steps(p,X-1.55,f+1.7,1.8,2,.42)
    door(p,X-1.6,.45,f+.02,1.1,2.1,0,NAVY,WHITE,True,False);wins(p,(X-3.6,),.95,f+.02,1.2,1.5,0,NAVY)
    garage(p,-5.6,-9.4,4.2,6.,2.6,C,SIDING,SLATE,1,WHITE);drive(p,-5.6,3.,-6.4);path(p,X-1.55,1.4,f+2.4)
    door(p,X+1.2,.45,b-.02,1.7,2.1,pi,NAVY,WHITE,True,False);wins(p,(X-2.4,X+3.5),.95,b-.02,1.4,1.45,pi,NAVY);[dormer(p,x,3.7,b+.6,1.6,1.45,.7,SLATE,ry=pi) for x in(X-2.2,X+2.2)];side(p,X+W/2+.02,(Z-1.6,Z+1.4),.95,1.1,1.45,NAVY);chimney(p,X+W/2+.35,0,Z-.2,7.2,1.0,.8)
    pergola(p,X+1.2,b-2.0,5.,3.4);patio(p,X+1.2,b-2.,5.6,4.2,NAVY,False);beds(p,[(X+2.4,f+1.75,3.4),(X-3.8,f+2.2,2.2),(X-3.2,b-.5,3.),(X+4.6,b-4.6,2.6)],1);grill_(p,X-2.6,b-1.6);mail(p,-3.6,1.0);[(p.box(2.6,.4,1.1,(-5.2,.18,z_),col=WOOD,layer=TIMBER,bev=.01,sub=1.5),hedge(p,2.4,.5,.9,-5.2,.1,z_,0,LEAF2,int(-z_))) for z_ in(-16.4,-18.1,-19.8)]
@prop
def villaA(p): # cream stucco on two floors, hipped slate roofs, columns and a pool. Double garage on the left
    W,D,Z=10.5,8.4,-10.;X=2.4;f=Z+D/2;b=Z-D/2;C='#efe3c6';base(p,W+.25,D+.25,X,Z,.5,STONE,FLAG);room(p,W,D,5.7,X,Z,.45,C,PAINT);p.box(W+.2,.16,D+.2,(X,3.25,Z),col=WHITE,bev=0,sub=1.5)
    with at(p,X,0,Z):hip(p,W,D,6.25,2.3,.65,SLATE)
    room(p,4.2,1.6,5.7,X+2.9,f+.7,.45,C,PAINT)
    with at(p,X+2.9,0,f-.6,0):hip(p,4.2,4.2,6.25,1.7,.5,SLATE)
    window(p,X+2.9,1.0,f+1.52,2.2,1.8,0,4,3,GREEN,lit=.7,arch=True);wins(p,(X+2.9,),4.0,f+1.52,1.9,1.5,0,GREEN,3)
    wins(p,(X-4.,),1.0,f+.02,1.3,1.8,0,GREEN);wins(p,(X-4.,X-1.2),4.0,f+.02,1.3,1.5,0,GREEN);door(p,X-1.2,.5,f+.03,1.5,2.35,0,OX)
    p.box(3.6,.5,2.,(X-1.2,.22,f+1.),col=STONE,layer=FLAG,bev=.02);[column(p,X-1.2+s*1.35,f+1.65,2.75,.15,.47) for s in(-1,1)];p.box(3.7,.34,2.1,(X-1.2,3.38,f+1.0),col=WHITE,bev=.02);rail(p,X-2.9,X+.5,f+1.95,3.55,.6);steps(p,X-1.2,f+2.,2.4,2,.46)
    garage(p,-6.6,-9.6,6.4,6.6,2.9,C,PAINT,SLATE,2,GREEN,1.9);drive(p,-6.6,5.6,-6.3);path(p,X-1.2,1.6,f+2.6)
    wins(p,(X-3.4,X+3.4),4.0,b-.02,1.5,1.5,pi,GREEN);wins(p,(X,),4.0,b-.02,2.2,1.5,pi,GREEN,4);door(p,X,.5,b-.03,2.3,2.35,pi,WHITE,WHITE);wins(p,(X-3.6,X+3.6),1.0,b-.02,1.6,1.8,pi,GREEN,3)
    side(p,X+W/2+.02,(Z-2.2,Z+2.),1.0,1.2,1.7);side(p,X+W/2+.02,(Z-2.2,Z+2.),4.0,1.2,1.5);side(p,X-W/2-.02,(Z-2.4,Z+2.2),4.0,1.2,1.5);chimney(p,X+W/2-1.3,6.6,Z-1.4,2.9,1.1,.85)
    p.box(11.,.14,7.6,(X,.02,b-3.8),col='#ddd0b2',layer=FLAG,bev=.02,sub=1.5);pool(p,X+1.6,b-4.9,6.2,3.1);patio(p,X-3.2,b-2.2,3.6,3.4,GREEN);[lounge(p,X+x,b-2.2) for x in(.4,1.9,3.4)];beds(p,[(X-4.,f+.5,2.2),(X+2.9,f+2.,3.4),(X-4.6,b-6.9,1.8),(X+4.9,b-7.0,1.6)]);[ball(p,.42,X-1.2+s*2.1,.42,f+2.2) for s in(-1,1)];mail(p,-3.,1.0);hedge(p,11.4,.9,.55,X,0,b-8.,0,LEAF,4)
@prop
def villaB(p): # red brick Georgian with a glass garden room. Double garage on the right
    W,D,Z=10.8,8.,-9.8;X=-2.6;f=Z+D/2;b=Z-D/2;base(p,W+.25,D+.25,X,Z,.5,STONE,FLAG);room(p,W,D,5.7,X,Z,.45,BRK,BRICK);p.box(W+.1,.14,D+.1,(X,3.25,Z),col=STONE,bev=0,sub=1.5)
    with at(p,X,0,Z):gable(p,W,D,6.27,2.7,.45,SLATE,endcol=BRK,endlayer=BRICK,vent=False)
    wins(p,(X-4.,X-2.,X+2.,X+4.),1.0,f+.02,1.15,1.75,0,DEEP);wins(p,(X-4.,X-2.,X,X+2.,X+4.),4.0,f+.02,1.1,1.5,0,DEEP);door(p,X,.5,f+.03,1.2,2.3,0,DEEP)
    p.box(3.,.5,1.5,(X,.22,f+.75),col=STONE,layer=FLAG,bev=.02);[column(p,X+s*1.1,f+1.2,2.65,.13,.47) for s in(-1,1)];p.box(2.9,.3,1.6,(X,3.27,f+.72),col=WHITE,bev=.02)
    with at(p,X,0,f+.7,pi/2):gable(p,1.6,2.9,3.42,.85,.1,SLATE,endcol=WHITE,endlayer=PAINT,vent=False)
    steps(p,X,f+1.45,2.,2,.46);[dormer(p,X+x,6.45,f-.8,1.35,1.3,.65,SLATE) for x in(-3.,0,3.)];[dormer(p,X+x,6.45,b+.8,1.35,1.3,.65,SLATE,ry=pi) for x in(-2.2,2.2)];[chimney(p,X+s*(W/2-.35),6.4,Z-.2,3.6,.95,1.3) for s in(-1,1)]
    garage(p,7.,-9.6,6.2,6.4,2.9,BRK,BRICK,SLATE,2,WHITE,1.9);drive(p,7.,5.6,-6.4);path(p,X,1.5,f+2.2)
    # garden room
    G=X-2.4;p.box(5.,.5,3.2,(G,.25,b-1.6),col=BRK,layer=BRICK,bev=0,sub=1.5)
    for s in(-1,1):window(p,G+s*2.42,.55,b-1.6,2.6,2.0,s*pi/2,4,2,lit=.8,sill=False)
    wins(p,(G-1.6,G,G+1.6),.55,b-3.12,1.35,2.0,pi,None,2,2,.8);slab(p,[(G+2.8,2.75,b-3.5),(G-2.8,2.75,b-3.5),(G-2.8,3.5,b+.05),(G+2.8,3.5,b+.05)],.08,'#8fb3b4',PAINT,rough=.12,metal=.1);[p.rod((G+a,2.8,b-3.45),(G+a,3.56,b),.035,seg=4,col=WHITE) for a in(-2.7,-1.35,0,1.35,2.7)]
    door(p,X+1.6,.5,b-.03,1.8,2.3,pi,WHITE,WHITE,True,False);wins(p,(X+4.,),1.0,b-.02,1.3,1.75,pi,DEEP);wins(p,(X-4.,X-1.4,X+1.4,X+4.),4.0,b-.02,1.15,1.5,pi,DEEP);side(p,X-W/2-.02,(Z-2.,Z+2.),1.0,1.1,1.7);side(p,X-W/2-.02,(Z-2.,Z+2.),4.0,1.1,1.5);side(p,X+W/2+.02,(Z-2.,Z+2.),4.0,1.1,1.5)
    patio(p,X+2.9,b-3.,5.4,5.2,OX);p.box(1.5,.12,6.,(X+2.9,.01,b-8.4),col='#d3c6aa',layer=FLAG,bev=.01,sub=1.5)
    for s in(-1,1):hedge(p,4.6,.6,.5,X+2.9+s*3.4,0,b-7.,0,LEAF,s+3);flowers(p,4.2,1.2,X+2.9+s*3.3,0,b-8.3,FL[1],22,s+5,.36);hedge(p,4.6,.6,.5,X+2.9+s*3.4,0,b-9.6,0,LEAF,s+6)
    beds(p,[(X-3.,f+.5,3.6),(X+3.,f+.5,3.6)],2);[ball(p,.45,X+s*1.9,.45,f+2.1) for s in(-1,1)];mail(p,3.6,1.0)
@prop
def manorA(p): # white country house: portico, two wings, a long pool and a parterre
    W,D,Z=13.,9.,-10.6;f=Z+D/2;b=Z-D/2;base(p,W+.3,D+.3,0,Z,.6,STONE,FLAG);room(p,W,D,6.3,0,Z,.5,'#f4ecd8',PAINT)
    with at(p,0,0,Z):hip(p,W,D,6.9,2.6,.7,SLATE)
    for s in(-1,1):
        base(p,6.6,7.2,s*9.4,Z-.6,.6,STONE,FLAG);room(p,6.4,7.,3.3,s*9.4,Z-.6,.5,'#f4ecd8',PAINT)
        with at(p,s*9.4,0,Z-.6):hip(p,6.4,7.,3.9,1.7,.5,SLATE)
        wins(p,(s*9.4-1.6,s*9.4+1.6),1.1,Z-.6+3.52,1.3,1.9,0,GREEN);wins(p,(s*9.4-1.6,s*9.4+1.6),1.1,Z-.6-3.52,1.4,1.9,pi,GREEN);side(p,s*(9.4+3.22),(Z-2.4,Z+1.2),1.1,1.2,1.8);chimney(p,s*5.6,6.8,Z-.4,3.5,1.1,.9)
    wins(p,(-5.,-3.,3.,5.),1.1,f+.02,1.15,2.,0,GREEN);wins(p,(-5.,-3.,0,3.,5.),4.5,f+.02,1.15,1.6,0,GREEN);door(p,0,.55,f+.03,1.9,2.6,0,DEEP)
    p.box(7.,.56,2.9,(0,.26,f+1.45),col=STONE,layer=FLAG,bev=.02);[column(p,x,f+2.4,5.85,.24,.52,seg=16) for x in(-3.,-1.05,1.05,3.)];p.box(7.,.5,3.,(0,6.6,f+1.4),col=WHITE,bev=.02,sub=1.5)
    with at(p,0,0,f+.9,pi/2):gable(p,4.4,7.,6.85,1.7,.25,SLATE,endcol=WHITE,endlayer=PAINT)
    steps(p,0,f+2.9,5.,3,.54);drive(p,0,3.4,-.5);p.lathe([(0,-.03),(4.6,-.03),(4.6,.06),(0,.06)],40,(0,0,-1.9),col=DRV,layer=CONC,smooth=False);p.lathe([(0,0),(1.5,0),(1.5,.3),(1.35,.34),(0,.34)],24,(0,0,-1.9),col=STONE,layer=FLAG,smooth=False);ball(p,.7,0,.9,-1.9);flowers(p,1.9,1.9,0,.1,-1.9,FL[0],24,3,.3)
    door(p,0,.55,b-.03,2.4,2.6,pi,WHITE,WHITE);wins(p,(-4.6,-2.6,2.6,4.6),1.1,b-.02,1.25,2.,pi,GREEN);wins(p,(-4.6,-2.2,0,2.2,4.6),4.5,b-.02,1.2,1.6,pi,GREEN);p.box(8.6,.14,2.2,(0,3.5,b-1.1),col=WHITE,bev=.02,sub=1.5);[column(p,x,b-1.95,3.,.15,.48) for x in(-4.,-2.,2.,4.)];rail(p,-4.2,4.2,b-2.15,3.57,.7)
    p.box(20.,.3,4.4,(0,.06,b-2.2),col='#ddd0b2',layer=FLAG,bev=.02,sub=1.6);pool(p,0,b-7.0,11.,3.4,.06);[lounge(p,x,b-4.9,CREAM,.1) for x in(-4.5,-3.2,3.2,4.5)];[patio(p,s*7.4,b-2.4,3.4,3.2,GREEN) for s in(-1,1)]
    for s in(-1,1):
        for z_ in(b-5.4,b-9.4):hedge(p,4.6,.55,.5,s*9.4,0,z_,0,LEAF,int(z_*-3))
        for x_ in(-2.3,2.3):hedge(p,.5,.55,4.,s*9.4+x_,0,b-7.4,0,LEAF,7)
        flowers(p,3.6,2.9,s*9.4,0,b-7.4,FL[1 if s>0 else 2],46,9+s,.36);ball(p,.6,s*9.4,.75,b-7.4);ball(p,.5,s*4.2,.5,f+1.2)
    beds(p,[(-5.,f+.5,2.6),(5.,f+.5,2.6),(-9.4,Z+3.4,5.),(9.4,Z+3.4,5.)]);mail(p,5.4,1.0)
@prop
def manorB(p): # shingled lodge with a round tower, three gables and a pool house
    W,D,Z=14.,8.6,-10.4;X=1.2;f=Z+D/2;b=Z-D/2;C='#8b8171';base(p,W+.3,D+.3,X,Z,.6,STONE,FLAG);room(p,W,D,5.8,X,Z,.5,C,SIDING)
    with at(p,X,0,Z):gable(p,W,D,6.42,3.2,.55,'#4d4a46',endcol=C)
    for x,w in((X-3.6,4.2),(X+3.8,4.6)):
        room(p,w,1.6,5.8,x,f+.7,.5,C,SIDING);p.box(w,.6,1.6,(x,.28,f+.7),col=STONE,layer=FLAG,bev=0)
        with at(p,x,0,f-1.,pi/2):gable(p,5.,w,6.42,2.5,.4,'#4d4a46',endcol=WHITE)
        wins(p,(x,),1.1,f+1.52,2.2,1.9,0,None,4);wins(p,(x,),4.3,f+1.52,1.9,1.6,0,None,3);window(p,x,6.7,f+1.5,.8,1.,0,2,2,lit=.6)
    # the tower
    T=X+W/2+.5;p.lathe([(2.3,0),(2.3,.6),(2.15,.6),(2.15,7.1),(2.45,7.2),(2.45,7.35)],20,(T,0,f-.6),col=C,layer=SIDING);p.lathe([(2.7,7.3),(1.4,9.3),(.1,11.2),(0,11.2)],20,(T,0,f-.6),col='#4d4a46',layer=ROOF);p.sph(.14,(T,11.4,f-.6),seg=8,ring=5,col=BRASS,metal=.9,rough=.3)
    for a in(-.75,.0,.75,1.5,2.25):
        for y in(1.1,4.5):window(p,T+math.sin(a)*2.17,y,f-.6+math.cos(a)*2.17,1.,1.6,a,2,3,lit=.65)
    p.box(4.2,.5,2.4,(X+.1,.25,f+1.2),col=STONE,layer=FLAG,bev=.02);slab(p,[(X-1.7,3.3,f+2.7),(X+1.7,3.3,f+2.7),(X+1.7,4.1,f),(X-1.7,4.1,f)],.12,'#4d4a46');[post(p,X+.05+s*1.35,f+2.2,2.75,.24,.5) for s in(-1,1)];door(p,X+.05,.55,f+.03,1.5,2.4,0,OX);wins(p,(X+.05,),4.4,f+.02,1.3,1.5);steps(p,X+.05,f+2.4,2.4,3,.5)
    garage(p,-10.2,-9.4,6.4,6.6,3.,C,SIDING,'#4d4a46',2,WHITE,2.3);p.box(1.9,2.6,4.,(X-W/2-.95,1.3,Z-.6),col=C,layer=SIDING,bev=0,sub=1.5);slab(p,[(X-W/2-2.,2.5,Z+1.9),(X-W/2+.1,2.5,Z+1.9),(X-W/2+.1,3.4,Z-.6),(X-W/2-2.,3.4,Z-.6)],.1,'#4d4a46');drive(p,-10.2,5.6,-6.1);path(p,X+.05,1.7,f+3.)
    [chimney(p,X+x,6.6,Z-1.1,3.9,1.1,.9) for x in(-5.2,3.)];[dormer(p,X+x,6.7,b+.9,1.8,1.5,.8,'#4d4a46',C,ry=pi) for x in(-4.4,0,4.4)];door(p,X,.55,b-.03,2.4,2.4,pi,WHITE,WHITE);wins(p,(X-5.,X-2.8,X+2.8,X+5.),1.1,b-.02,1.4,1.9,pi);wins(p,(X-5.,X-2.,X+2.,X+5.),4.4,b-.02,1.4,1.5,pi)
    p.box(16.,.34,4.6,(X,.08,b-2.3),col='#a58563',layer=DECK,bev=.02,sub=1.6);pergola(p,X-5.,b-2.3,5.4,3.8,.25,2.5,'#e9dfc8');patio(p,X-5.,b-2.3,4.2,3.2,OX,False);patio(p,X+5.,b-2.3,3.6,3.2,OX);pool(p,X+1.5,b-7.6,9.,3.6,.06);[lounge(p,X+x,b-5.3,CREAM,.1) for x in(-1.,.3,1.6,2.9)]
    # pool house
    room(p,4.2,3.,2.5,-10.,b-6.6,.06,WHITE,SIDING)
    with at(p,-10.,0,b-6.6):hip(p,4.2,3.,2.56,1.2,.4,'#4d4a46')
    door(p,-7.88,.08,b-6.6,1.6,2.1,pi/2,GREEN,WHITE,True,False);beds(p,[(X+.1,b-10.2,8.),(X-3.6,f+2.,3.4),(X+3.8,f+2.,3.6)],1);[hedge(p,.5,.9,8.,s*13.,0,b-5.,0,LEAF,8) for s in(-1,1)];mail(p,-6.6,1.0)
@prop
def hframe(p): # a house going up: slab, studs, rafters and scaffolding
    W,D,Z=10.,7.6,-9.4;L='#c79a62';p.box(W+.5,.34,D+.5,(0,.12,Z),col='#a8a296',layer=CONC,bev=.02,sub=1.6)
    def studs(x0,x1,z,y,h,ry=0):
        n=max(2,int(abs(x1-x0)/.62));[p.box(.07,h,.13,(x0+(x1-x0)*i/n,y+h/2,z) if not ry else (z,y+h/2,x0+(x1-x0)*i/n),col=tint(L,.9+.2*((i*7)%5)/5),layer=TIMBER,bev=0,sub=0) for i in range(n+1)]
        for q in(0,h):p.box(*((abs(x1-x0),.1,.16) if not ry else (.16,.1,abs(x1-x0))),((x0+x1)/2,y+q,z) if not ry else (z,y+q,(x0+x1)/2),col=L,layer=TIMBER,bev=0,sub=0)
    for lv,y in enumerate((.3,3.1)):
        for s in(-1,1):studs(-W/2,W/2,Z+s*D/2,y,2.6);studs(Z-D/2,Z+D/2,s*W/2,y,2.6,1)
        studs(-W/2,W/2,Z,y,2.6)
        if not lv:p.box(W*.62,.06,D,(-W*.19,3.,Z),col='#d2ae7c',layer=TIMBER,bev=0,sub=1.6)
    p.box(W*.5,2.5,.05,(-W*.25,1.6,Z+D/2+.1),col='#cfae82',layer=TIMBER,bev=0,sub=1.5);p.box(.05,2.5,D*.6,(W/2+.1,1.6,Z-.6),col='#cfae82',layer=TIMBER,bev=0,sub=1.5)
    for i in range(12):
        x=-W/2+W*i/11
        for s in(-1,1):p.rod((x,5.8,Z+s*(D/2+.3)),(x,8.3,Z),.055,seg=4,col=L)
        p.rod((x,5.8,Z-D/2),(x,5.8,Z+D/2),.045,seg=4,col=L)
    p.box(W+.4,.2,.07,(0,8.3,Z),col=L,layer=TIMBER,bev=0,sub=0)
    for x in np.linspace(-W/2,W/2,5):
        for z in(Z+D/2+.9,Z+D/2+1.9):p.rod((x,0,z),(x,5.9,z),.035,seg=5,col='#8d9498',metal=.7,rough=.4)
        for y in(2.,4.):p.rod((x,y,Z+D/2+.9),(x,y,Z+D/2+1.9),.03,seg=5,col='#8d9498',metal=.7,rough=.4)
    for y in(2.,4.):p.box(W,.06,1.,(0,y+.06,Z+D/2+1.4),col='#b8935f',layer=DECK,bev=0,sub=1.6);p.rod((-W/2,y+1.,Z+D/2+1.9),(W/2,y+1.,Z+D/2+1.9),.03,seg=5,col='#8d9498',metal=.7,rough=.4)
    for i in range(4):p.box(3.,.16,1.2-.1*i,(-7.6,.1+.17*i,-4.4),col=tint(L,.95+.05*(i%2)),layer=TIMBER,bev=0,sub=0)
    p.box(3.4,1.1,1.8,(7.6,.6,-4.),col='#3c6a52',bev=.04,sub=1.5);p.box(3.2,.1,1.6,(7.6,1.1,-4.),col='#6d5a44',bev=0);p.box(1.1,2.2,1.1,(9.,1.1,-8.6),col='#2f6a8a',bev=.05);p.box(1.2,.12,1.2,(9.,2.26,-8.6),col=WHITE,bev=.03);p.box(3.,.05,9.,(0,.0,-1.6),col='#7a6248',layer=CONC,bev=0,sub=1.6)
@prop
def lotsign(p): # a hanging board on a white post
    p.box(.16,2.3,.16,(-.95,1.15,0),col=WHITE,bev=.012,sub=0);p.box(2.1,.11,.11,(.05,2.1,0),col=WHITE,bev=.012,sub=0);p.sph(.13,(-.95,2.38,0),seg=8,ring=5,col=BRASS,metal=.8,rough=.35);p.box(1.66,1.1,.07,(.14,1.4,0),col=CREAM,bev=.012,sub=0);[p.box(1.74,.06,.09,(.14,1.4+s*.55,0),col=GREEN,bev=0,sub=0) for s in(-1,1)];[p.box(.06,1.1,.09,(.14+s*.84,1.4,0),col=GREEN,bev=0,sub=0) for s in(-1,1)];[p.rod((.14+s*.6,1.95,0),(.14+s*.6,2.06,0),.014,seg=4,col=IRON) for s in(-1,1)]
@prop
def stake(p):p.box(.06,.8,.06,(0,.4,0),col=WOOD,bev=0,sub=0);p.box(.3,.18,.015,(.17,.7,0),col='#e2703a',bev=0,sub=0)
@prop
def lanewall(p): # brick entrance wall with a name panel and flowers
    p.box(5.4,1.25,.5,(0,.62,0),col=BRK,layer=BRICK,bev=.01,sub=1.5);p.box(5.6,.14,.66,(0,1.3,0),col=STONE,layer=FLAG,bev=.02);p.box(3.9,.78,.08,(0,.72,.26),col='#1f4a38',bev=.01,sub=0);[p.box(4.,.05,.1,(0,.72+s*.4,.265),col=BRASS,metal=.6,rough=.4,bev=0,sub=0) for s in(-1,1)]
    for s in(-1,1):p.box(.85,1.9,.85,(s*3.,.95,0),col=BRK,layer=BRICK,bev=.01,sub=1.5);p.box(1.02,.15,1.02,(s*3.,1.94,0),col=STONE,layer=FLAG,bev=.02);p.sph(.33,(s*3.,2.32,0),seg=12,ring=8,col=STONE,layer=FLAG)
    flowers(p,5.,.8,0,0,.85,FL[0],34,3,.36)
@prop
def gardenhedge(p):hedge(p,.6,.95,24.,0,0,-13.4,0,LEAF,2) # along the side of a garden
