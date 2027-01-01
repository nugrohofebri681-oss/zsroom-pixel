"""Kampus: the university grounds at the far end of the main street (an adaptation, not a survey)."""
import numpy as np,ast
from core import *
import core,props
from props import *
W,D=2000,340;OX,OY=20,246;NAME='kampus'
g=G(2040,598,OX,OY);use(g);WIN_,LAMPH,SIGN,STRG,BULB=2,3,4,1,7
F=64;Hhi=np.zeros((D+40,W+40));Hlo=np.zeros((D+40,W+40))
SW0,SW1,GT1,RD1,KB1=158,194,202,300,308
exec(open('_townfn.py').read())
SOL=[];_solid=solid
def solid(*a): SOL.append(a);_solid(*a)
# the drawing helpers of the main street, without the street itself
_s=open('mainst.py').read().replace('for q in(430,1770)','for q in(460,1310)')
for n in ast.parse(_s).body:
    if isinstance(n,ast.FunctionDef) and n.name not in('solid','sh','mie','kel','cart'): exec(ast.get_source_segment(_s,n))
cut=lambda a,b:_s[_s.index(a):_s.index(b)]
OB='/usr/share/fonts/truetype/freefont/FreeSansBoldOblique.ttf'
rs=np.random.RandomState(9)
# =============================================== ground: lawns with paths between them
g.obj(0);g.top(-20,W+20,-46,D+14,0,grass,False)
def plaza(x0,x1,y0,y1): g.obj(0);g.top(x0,x1,y0,y1,.12,lambda X,Y,lx,lv,w,h,w3=None:conblock(X,Y,lx,lv,w,h,rn='paving',d=-.8),False)
g.top(-20,W+20,SW0,SW1,.2,pave,False);g.top(-20,W+20,SW1-9,SW1-4,.3,guide,False)
g.top(-20,W+20,SW1,GT1-2,.1,slab,False);g.obj(2);g.front(-20,W+20,0,2,GT1,kerb,False);g.top(-20,W+20,GT1-3,GT1,2,kerb,False)
g.obj(0);g.top(-20,W+20,GT1,RD1,0,road2,False);g.obj(2);g.top(-20,W+20,RD1+2,RD1+5,2,kerb,False);g.front(-20,W+20,0,2,RD1+5.01,kerb,False)
g.obj(0);g.top(196,304,-46,SW0,.1,lambda X,Y,lx,lv,w,h,w3=None:(np.where((lx<5)|(lx>w-6),R('white'),R('road')),np.where((lx<5)|(lx>w-6),-.9,-2.0+.5*(vn(X*.05,Y*.06,3)-.5)+.5*(h2(X,Y,5)-.5)),0),False)
for a in((-20,62,F,SW0),(430,520,118,SW0),(500,880,F,112),(640,740,F,SW0),(906,1150,104,SW0),(1180,1440,F,118),(1250,1370,F,SW0),(1470,1730,F,SW0),(1750,1935,F,112),(1795,1885,F,SW0),(1940,2020,F,SW0)): plaza(*a)
# =============================================== sky, hills, woods
g.gr=GLASS;g.obj(0);g.paint(-20,W+20,-OY,-70,lambda X,V:(V<-50,'blue',4.,0,(0,1,0)),-60);g.gr=9
ridge(168,30,.005,'lilac',3.3,-59,33);ridge(150,24,.010,'teal',3.,-58,39)
# the rectorate, far away at the end of the drive
g.obj(0);g.front(156,344,0,96,-54,lambda X,V,lx,lv,w,h,w3=None:(np.where((lx%22>6)&(lx%22<17)&(lv%48>14)&(lv%48<40),R('navy'),R('cream')),-.7+np.where((lx%22>6)&(lx%22<17)&(lv%48>14)&(lv%48<40),1.1,0)-np.where(lv%48<3,.8,0),0),False)
g.paint(146,354,-54-132,-54-94,lambda X,V:(np.abs(X-250)<104-(-V-148)*1.7,'terra',3.0+.5*S(X*1.5)-.3*S(V*1.6)),-53.8);g.front(228,272,0,110,-53.7,('white',-.4),False);g.paint(216,284,-54-142,-54-108,lambda X,V:(np.abs(X-250)<30-(-V-162)*.95,'leaf',2.9+.4*S(X*1.6)),-53.6)
for i in range(4): g.front(238,262,8+i*25,24+i*25,-53.6+.01,('navy',-.1),False)
def skip(x): return 176<x<324
for i in range(74):
    x=-15+i*28+rs.uniform(-8,8)
    if not skip(x): leaves(x,-rs.uniform(66,104),28,25,-46+i*.01,'leaf' if i%3 else 'sage',56,7,2.5,2.3+.3*(i%2),3200+i)
for i in range(74):
    x=-25+i*28+rs.uniform(-8,8)
    if not skip(x): leaves(x,-rs.uniform(18,44),26,23,-44+i*.01,'leaf' if i%4 else 'grass',54,7,2.5,2.9+.3*(i%2),3400+i)
g.obj(0);g.paint(-20,W+20,-62,-4,lambda X,V:(((V>-60)&((X<180)|(X>320))),'leaf',1.1+.9*vn(X*.14,V*.14,8)),-49)
for i,(x,y) in enumerate(((180,-30),(320,-30),(168,6),(332,6))): palm(x,y,92-i*3,6 if x<250 else -6,10+i,.8,False,y-8)
for x,h,l,s in((470,150,-9,2),(1166,150,9,3),(1458,146,-9,4),(1744,150,10,5)): palm(x,-8,h,l,s,1.1,False,-40)
for i in range(86):   # clipped hedge closing off the back lawn
    x=-18+i*24+rs.uniform(-4,4)
    if not 180<x<320: leaves(x,-34+rs.uniform(-2,2),17,17,-18+i*.005,'leaf' if i%3 else 'grass',44,6,2.5,2.5+.3*(i%2),3700+i)
g.gr=0
def pinto(xc,z,Y,s=1.,rn='gold',t=4.8):
    """the Pinto Aceh curl, drawn as a flat ornament"""
    def f(X,V):
        u=np.abs(X-xc)/s;v=(Y-V-z)/s;a=np.abs(np.hypot(u-4.6,v-1)-3.4)<.75;b=(np.abs(np.hypot(u-8.4,v-6)-2.4)<.7);c=(u+np.abs(v-10)*.75<2.6);d=(u<.8)&(v>-5)&(v<12);e=(np.abs(np.hypot(u,v+6)-8.5)<.7)&(v<-1);return a|b|c|d|e,rn,t+.3*S(X*2)
    g.paint(xc-13*s,xc+13*s,Y-z-15*s,Y-z+16*s,f,Y+.1,n=(0,1,0))
# =============================================== the gate
GY=92
for x in(128,328):
    g.obj();g.cube(x,GY-13,0,44,26,106,lambda X,V,lx,lv,w,h,w3=None:(full(X,'cream'),.15+.3*(vn(X*.05,V*.05,3)-.5)-np.where((lv%22==0)|((lx+((lv//22)%2)*22)%44==0),.7,0),0),('white',.3));g.obj();g.cube(x-4,GY-16,0,52,32,12,('tegel',-.2),('tegel',.4));g.cube(x-3,GY-15,98,50,30,8,('leaf',-.2),('leaf',.4));g.obj();g.front(x+8,x+36,24,88,GY+13.2,('leaf',-1.));g.obj(0);g.front(x+10,x+34,26,86,GY+13.3,('leaf',-.4),False);pinto(x+22,64,GY+13.4,.95);pinto(x+22,38,GY+13.4,.6);solid(x-4,x+48,GY-16,GY+16,106)
g.obj();g.cube(128,GY+3,102,244,8,30,('cream',.2),('terra',-.6));g.obj(0);g.front(133,367,104.5,127.5,GY+11.1,('leaf',-1.1),False);g.gr=SIGN;letter('UNIVERSITAS MALIKUSSALEH',250,116,GY+11.4,15.2,'yellow',6,None,.7);g.gr=0
rooftile(112,388,140,GY+17,172,GY-4,54,54,'terra',5);g.obj()
for s in(-1,1): g.line((250+s*84,GY-4-172),(250+s*98,GY-4-184),2.6,'gold',4.6,GY+1);g.ball(250+s*99,GY-4-185.5,2.2,'gold',5,GY+2)
pinto(250,158,GY+17.5,.95,'gold')
for a,b in((60,126),(374,404)): fence(a,b,GY,'cream','leaf',38,15)
g.obj();g.cube(64,GY+8,0,58,7,30,('white',.2),('white',.5));letter('UNIMAL',93,22,GY+15.3,15,'leaf',2.4)
for i in range(4): shrub(70+i*16,GY+22,8,7,'leaf',3500+i,34,(('pink','white','yellow','rose')[i%4],8,2.1,'rose'),4)
# security post
P0,P1=406,458
g.obj();g.cube(P0,F+14,0,P1-P0,26,70,plaster('cream','leaf',22,.1,-.3),('leaf',-1.6));g.gr=WIN_;g.obj();g.front(P0+7,P1-7,30,58,F+40.4,('white',.3));g.front(P0+9,P1-9,32,56,F+40.6,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv<7,R('oak'),R('cream')),np.where(lv<7,0,-.9+1.1*(lv/h)),.45),False);g.gr=0;g.obj();g.cube(P0+4,F+40,27,P1-P0-8,7,3,('walnut',.3),('oak',.6));mug(P0+16,F+44,30,2.6,4.6,'maroon')
rooftile(P0-9,P1+9,72,F+50,96,F+24,20,20,'leaf',8);letter('SATPAM',(P0+P1)/2,64,F+40.8,11,'leaf',2.6);solid(P0,P1,F+14,F+44,72)
# =============================================== lecture building
C0,C1=506,874;Cc=(C0+C1)/2
body(C0,C1,178,plaster('cream','leaf',0,.05,0))
g.gr=WIN_;g.obj(0);g.front(C0+6,C1-6,5,80,F+.2,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv<34,R('leaf'),R('cream')),np.where(lv<34,-1.,-.9)+.5*(lv/h)-np.where(np.abs(lv-34)<1,.9,0),.16+.16*(lv/h)),False);g.gr=0
for x in np.linspace(C0+44,C1-44,7):
    if abs(x-Cc)<24: continue
    if int((x-C0)/52)%2==0: wind(x-17,x+17,32,66,F,'white')
    else:
        g.obj();g.front(x-13,x+13,5,68,F+1,('white',.2));g.obj();g.front(x-11,x+11,5,66,F+1.3,wood('walnut','z',.5));g.front(x-7,x+7,42,60,F+1.5,('blue',.6));g.obj(3);g.ball(x+8,F+1-34,1.4,'gold',5,F+2)
        g.obj(0);g.front(x-10,x+10,70,77,F+1.2,('leaf',-.8),False);letter('R.%d'%(101+int((x-C0)/52)),x,73.5,F+1.5,8,'white',6)
# upstairs corridor
g.obj();g.cube(C0-4,F,86,C1-C0+8,22,6,('white',.1),('white',.4));solid(C0-4,C1+4,F,F+22,92,86)
for i in range(6): x=C0+34+i*60;wind(x-16,x+16,112,148,F,'white',('yellow','mint')[i%2])
rail(C0,C1,92,F+21,'leaf');g.obj();g.front(C0,C1,105,108,F+21.2,('leaf',.2))
for x in np.arange(C0+2,C1+1,60.7):
    if abs(x-Cc)>30: pillar(x,F+19,4,178,'white',4.2)
porch(C0-6,C1+6,F,F+24,5,'tegel')
rooftile(C0-18,C1+18,180,F+30,226,F-20,66,66,'terra',21)
# portico with the curved gable
for s in(-1,1): pillar(Cc+s*37,F+36,4,98,'cream',5.4)
porch(Cc-48,Cc+48,F,F+42,5,'tegel');g.obj();g.cube(Cc-50,F+20,98,100,22,18,('cream',.2),('white',.4));g.obj(0);g.front(Cc-47,Cc+47,100.5,113.5,F+42.1,('leaf',-1.1),False);g.gr=SIGN;letter('GEDUNG KULIAH',Cc,107,F+42.4,12.4,'yellow',6,None,.6);g.gr=0;solid(Cc-50,Cc+50,F+20,F+42,160,98)
def gable(xc,z0,w,h,Y,rn,ed,base):
    f=lambda e:(lambda X,V:(np.abs(X-xc)<(w/2+e)*np.clip(1-(Y-V-z0)/(h+e),0,1)**.82)&(Y-V-z0>-e*.5))
    g.obj();g.paint(xc-w/2-8,xc+w/2+8,Y-z0-h-9,Y-z0+5,lambda X,V:(f(6)(X,V),ed,3.9+.5*S((X-V)*1.1)),Y,n=(0,1,0));g.obj(2);g.paint(xc-w/2,xc+w/2,Y-z0-h,Y-z0,lambda X,V:(f(0)(X,V),base,2.8+.6*S(V*1.3)-.2*(Y-V-z0)/h),Y+.2,n=(0,1,0))
gable(Cc,116,112,52,F+42.3,'terra','terra','walnut');pinto(Cc,136,F+42.8,1.15)
g.gr=WIN_;g.obj(0);g.front(Cc-19,Cc+19,5,74,F+1,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv<18,R('tegel'),R('cream')),np.where(lv<18,-.9,-.8+1.1*(lv/h)),.5),False);g.gr=0;glazing(Cc-19,Cc,5,74,F+2,1,'walnut');glazing(Cc,Cc+19,5,74,F+2,1,'walnut')
for x in(Cc-3,Cc+3): g.front(x-.7,x+.7,28,46,F+2.8,('gold',.6),False)
for x in(C0+14,C0+110,C1-110,C1-14): pot(x,F+36,0,7,10,'white','band');shrub(x,F+37,11,13,'leaf',3600+int(x),56,('pink',10,2.3,'white'),4,9)
# notice board
def mading(x,y):
    for a in(-27,25): g.obj();g.cube(x+a,y-1,0,2.4,3,66,wood('walnut','z',.3))
    g.obj();g.front(x-28,x+28,24,62,y+2,wood('walnut','x',.3));g.obj(0);g.front(x-26,x+26,26,60,y+2.2,('sage',-.5),False);rooftile(x-34,x+34,66,y+9,78,y-6,10,10,'terra',31)
    for i,(a,b,w,h,c) in enumerate(((-23,42,13,15,'white'),(-8,40,16,17,'yellow'),(10,44,13,13,'pink'),(-22,28,16,11,'blue'),(-4,28,11,10,'white'),(9,28,15,13,'cream'))):
        g.obj();g.front(x+a,x+a+w,b,b+h,y+2.4,lambda X,V,lx,lv,ww,hh,w3=None:(np.where((lv%5==2)&(lx>3)&(lx<ww-4)&(lv<hh-7),R('ink'),R(c)),.3-.5*((lv%5==2)&(lx>3)&(lx<ww-4)&(lv<hh-7)),0));g.obj(3);g.ball(x+a+w/2,y+2.4-b-h+2,1.1,'maroon',5,y+3)
    solid(x-28,x+28,y-2,y+4,66)
mading(928,F+48)
for x,y,h,r,sd in((100,18,80,42,71),(392,14,84,44,72),(470,30,70,34,73),(1016,6,92,48,74),(1462,20,82,36,75),(1738,10,84,34,76)): tree(x,y,h,r,r*.86,'leaf',sd,300)
for i in range(16): shrub(892+i*17,24+(i*37)%22,13,10,'leaf' if i%3 else 'sage',3550+i,50,(None,('pink',9,2.2,'white'),('yellow',8,2.1,'gold'),('white',9,2.1,'yellow'))[i%4],4.4)
# =============================================== the garden
tree(900,30,84,46,40,'leaf',41,330);tree(1144,28,86,46,40,'leaf',42,330)
def gazebo(x,y):
    for a in(-44,44): pillar(x+a,y-22,12,84,'walnut',2.6)
    g.obj();g.cube(x-52,y-28,0,104,50,13,lambda X,V,lx,lv,w,h,w3=None:(full(X,'cream'),.1-np.where(lx%26==0,.7,0),0),wood('oak','x',.5));solid(x-52,x+52,y-28,y+22,14)
    g.obj();g.cube(x-46,y-26,13,92,7,13,('leaf',0),('leaf',.4));g.obj();g.sdf((x-24,x+24,y-12,y+14,13,34),[(cyl((x,y,26),19,2.4,.8,.62),('oak',.5),1.5),(cyl((x,y,13),4,13,.6,.8),('walnut',.2),1.5)]);book(x-12,y-4,28.6,12,8,2.6,'maroon');g.obj();g.cube(x+2,y-5,28.6,13,9,1.4,('metal',.6),('white',.5));g.obj(2);g.front(x+2,x+15,30,39,y-5.2,('navy',.3))
    for a in(-45,45): pillar(x+a,y+18,12,80,'walnut',2.8)
    rooftile(x-66,x+66,82,y+30,124,y-6,58,58,'terra',51);g.obj();g.ball(x,y-6-127,3.2,'gold',5,y);g.line((x,y-6-129),(x,y-6-138),1.2,'gold',5,y)
    g.obj();g.front(x-30,x+30,69,79,y+23,wood('walnut','x',.4));letter('BALAI BACA',x,74,y+23.3,10,'yellow',6);step(x-20,x+20,y+22,7,9)
gazebo(1014,F+44)
def pond(x,y,rx,ry):
    def f(X,V): q=np.hypot((X-x)/rx,(V-y)/ry);a=np.arctan2(V-y,X-x);return q<1,np.where(q>.86,R('paving'),np.where(vn(X*.06,V*.1,7)>.62,R('teal'),R('blue'))),np.where(q>.86,2.7+.9*(np.mod(a*9,1)>.12)-.5*(V>y)*(q>.94),2.5+.5*S(V*.7+1.5*S(X*.1))+.7*(vn(X*.15,V*.4,4)>.72)-.6*(q>.78))
    g.obj(2)
    for k in range(int(2*ry)+1): v=y-ry+k;g.paint(x-rx,x+rx,v,v+1,f,v+1.4,n=(0,.1,1))
    rr=np.random.RandomState(3)
    for i in range(7): a=rr.uniform(0,6.3);q=rr.uniform(.25,.7);u,v=x+np.cos(a)*q*rx,y+np.sin(a)*q*ry;g.obj(3);g.paint(u-5,u+5,v-3,v+3,lambda X,V:((np.hypot((X-u)/4.6,(V-v)/2.5)<1)&~((np.abs(V-v)<.9)&(X>u)),'leaf',3.6-.3*(V-v)),v+6);(i%3==0) and flower(u,v-1.5,2.4,'pink',v+7,'gold',5,4.8)
    for i,(u,v) in enumerate(((-15,5),(9,-4),(18,6))): g.paint(x+u-5,x+u+6,y+v-2,y+v+2,lambda X,V:((np.hypot((X-x-u)/3.8,(V-y-v)/1.5)<1)|((X>x+u+3)&(X<x+u+6)&(np.abs(V-y-v)<(X-x-u-3)*.6)),'orange',4.1-.4*(V-y-v)),y+v+5)
    g.obj();g.sdf((x-11,x+11,y-8,y+8,0,30),[(cyl((x,y,0),4,16,1,.8),('white',.2),1.5),(sub(ell((x,y,19),(10,7.6,4)),ell((x,y,21.5),(8.6,6.4,3.4))),('white',.4),1.5),(cap((x,y,19),(x,y,26),1.1),('blue',1),1.5)]);solid(x-rx*.95,x+rx*.95,y-ry*.9,y+ry*.9,7)
pond(1104,F+62,34,16)
bench(1104,F+22,50,'oak')
for x,y in((962,150),(1060,150)): planter(x,y,int(x))
# =============================================== library
L0,L1=1176,1446;Lc=(L0+L1)/2
body(L0,L1,186,lambda X,V,lx,lv,w,h,w3=None:(full(X,'white'),.1+.25*(vn(X*.03,V*.04,5)-.5)-np.where((lv%62==0)|(lx%90==0),.6,0),0))
g.gr=WIN_;g.obj(0);g.front(L0+12,L1-12,4,164,F+.2,back('oak',-1.1,.42,40),False);g.gr=0
for z0 in(8,100):
    for x0,x1 in((L0+16,Lc-36),(Lc+36,L1-16)) if z0<50 else ((L0+16,L1-16),):
        for k in range(3): z=z0+k*19;g.obj();g.cube(x0,F,z-2,x1-x0,4,2,wood('walnut','x',.3));goods(x0+1,x1-1,z,F+4.2,14.5,int(x0+z),('maroon','navy','leaf','oak','teal','plum','gold','cream'))
g.obj();g.cube(L0+6,F,82,L1-L0-12,9,10,('white',.2),('white',.5))
for x0,x1,z0,z1,n in((L0+12,Lc-30,4,82,2),(Lc+30,L1-12,4,82,2),(L0+12,L1-12,92,164,6)): glazing(x0,x1,z0,z1,F+6,n,'teal')
for x in np.linspace(L0+6,L1-6,7):
    if abs(x-Lc)>24: g.obj();g.cube(x-3,F,0,6,15,176,('white',.3),('white',.5))
g.obj();g.cube(L0-8,F-4,170,L1-L0+16,24,9,('leaf',-.1),('leaf',.5));g.cube(L0-4,F-4,179,L1-L0+8,18,12,('white',.2),('white',.5));solid(L0-8,L1+8,F-4,F+20,191,168)
g.obj();g.cube(Lc-74,F+14,176,148,5,30,('leaf',-.8),('leaf',.3));g.gr=SIGN;letter('PERPUSTAKAAN',Lc,191,F+19.3,20,'white',6.2,None,.7);g.gr=0
g.gr=WIN_;g.obj(0);g.front(Lc-27,Lc+27,6,80,F+.6,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv<20,R('tegel'),R('cream')),np.where(lv<20,-.8,-.7+1.1*(lv/h)),.5),False);g.gr=0;glazing(Lc-27,Lc,6,78,F+7,1,'teal');glazing(Lc,Lc+27,6,78,F+7,1,'teal')
for x in(Lc-4,Lc+4): g.front(x-.8,x+.8,28,48,F+7.8,('gold',.6),False)
g.obj();g.cube(Lc-44,F,80,88,36,5,('white',.1),('teal',-.3));[pillar(Lc+s*40,F+32,4,80,'white',3) for s in(-1,1)];solid(Lc-44,Lc+44,F,F+36,85,80)
porch(L0,L1,F,F+17,4,'tegel');step(Lc-36,Lc+36,F+34,4,8)
for x in(L0+18,L0+62,L1-62,L1-18): shrub(x,F+32,17,10,'leaf' if x<Lc else 'sage',3700+int(x),60,('white',10,2.1,'yellow'),4.4)
# book drop
g.obj();g.cube(Lc+50,F+32,0,18,12,30,('maroon',.2),('maroon',.6));g.front(Lc+53,Lc+65,20,23,F+44.1,('black',-.6),False);letter('BUKU',Lc+59,13,F+44.3,7,'white',6);solid(Lc+50,Lc+68,F+32,F+44,30)
# =============================================== canteen: open front, three stalls
K0,K1=1484,1716;Kc=(K0+K1)/2
body(K0,K1,128,plaster('mint','leaf',26,.2,-.2));g.gr=WIN_;g.obj(0);g.front(K0+5,K1-5,0,104,F+.2,back('cream',-1.,.36,18),False);g.gr=0
def stall(x0,x1,name,c,stuff):
    g.obj();g.cube(x0,F+4,0,x1-x0,17,30,lambda X,V,lx,lv,w,h,w3=None:(np.where((lx//9)%2==0,R(c),R('white')),.2-np.where(lx%9==0,.5,0),0),wood('oak','x',.6));g.obj();g.front(x0+3,x1-3,7,22,F+21.2,(c,-.4));letter(name,(x0+x1)/2,14.5,F+21.5,10,'white',6.2,'ink');stuff((x0+x1)/2);solid(x0,x1,F,F+21,31)
def nasi(x):
    g.obj();g.cube(x-26,F+6,30,52,13,3,('metal',.5),('metal',.9))
    for i,c in enumerate(('yellow','maroon','orange','leaf')): a=x-19+i*12.6;g.obj();g.sdf((a-6,a+6,F+6,F+19,32,41),[(sub(cyl((a,F+12,33),5.4,4.4,.5,.85),cyl((a,F+12,35),4.6,4,.4,.85)),('metal',.9),1),(ell((a,F+12,35),(4.5,3.8,2.2)),lambda X,V,lx,lv,w,h,w3:(full(w3[0],c),.5+.7*S(w3[0]*3+w3[1]*4),0),1)])
    g.obj();g.cube(x-28,F+5,44,56,1,1.5,('metal',.8));g.front(x-28,x+28,34,56,F+21,(lambda X,V,lx,lv,w,h,w3=None:(full(X,'blue'),full(X,'blue')*0+.9,0)),False) if 0 else None
def gor(x):
    g.obj();g.sdf((x-26,x-4,F+4,F+20,30,40),[(sub(ell((x-15,F+12,35),(10,7.4,5)),ell((x-15,F+12,37.5),(9,6.6,5))),'black',2),(ell((x-15,F+12,34),(8,5.6,2)),('gold',.4),1)]);g.obj();g.cube(x+2,F+6,30,24,13,2,('metal',.6),('white',.5));g.obj(3);[g.ball(x+6+(i%4)*5.3,F+9+(i//4)*4.4-34,2.9,('gold','oak','orange')[i%3],4.3,F+12+i*.1,sq=.8) for i in range(12)]
def es(x):
    for i,c in enumerate(('leaf','orange','pink')): a=x-17+i*14;g.obj();g.sdf((a-6,a+6,F+6,F+18,30,50),[(cyl((a,F+12,30),5,15,.8,.8),lambda X,V,lx,lv,w,h,w3:(np.where(w3[2]>43,R('white'),R(c)),.8+.5*(h2(np.floor(w3[0]),np.floor(w3[2]),4)>.85),0),1.5),(cyl((a,F+12,45),5.4,2,.6,.8),('metal',.6),1.5)])
    for i in range(3): icex=x+20+i*4;g.obj();g.cube(icex,F+8,30,3.4,5,9-i,('white',.6),('white',.9))
stall(K0+8,K0+76,'NASI GURIH','leaf',nasi);stall(Kc-34,Kc+34,'GORENGAN','maroon',gor);stall(K1-76,K1-8,'ES TIMUN','teal',es)
for x in(K0+4,Kc-38,Kc+38,K1-4): g.obj();g.front(x-2,x+2,0,108,F+40,('leaf',0));solid(x-2,x+2,F+37,F+41,106)
awning(K0-10,K1+10,106,134,F-2,F+48,'tin','tin',18,False,True);g.obj();g.cube(Kc-72,F+44,103,144,4,20,('leaf',-.9),('leaf',.3));g.gr=SIGN;letter('KANTIN BUK IDA',Kc,113,F+48.3,15,'yellow',6,None,.6);g.gr=0
g.gr=BULB
for i in range(15): x=K0+6+i*15.7;g.ball(x,F+47-100+2.5*abs(S(i*.9)),1.5,'glow',6,F+49,.9)
g.gr=0
def ktable(x,y,c,stuff):
    for d in(-1,1): stool(x+d*36,y,c)
    g.obj();g.cube(x-9,y-4,0,18,9,2,('black',.3));g.cube(x-2,y-1,2,4,4,20,('black',.5));g.obj();g.cube(x-25,y-13,22,50,26,3,('white',.1),lambda X,Y,lx,lv,w,h,w3=None:(np.where(((lx//7)+(lv//7))%2==0,R(c),R('white')),.3+0*lx,0));solid(x-25,x+25,y-13,y+13,25);stuff(x,y)
def bowl(x,y,z,c): g.obj();g.sdf((x-8,x+8,y-7,y+7,z,z+7),[(sub(cyl((x,y,z),6,4,.8,.8),cyl((x,y,z+2),5.2,4,.4,.8)),('white',.5),1),(ell((x,y,z+2.4),(5,4,2)),lambda X,V,lx,lv,w,h,w3:(full(w3[0],c),.5+.7*S(w3[0]*3+w3[1]*4),0),1)])
ktable(1536,142,'leaf',lambda x,y:(bowl(x-9,y+1,25,'yellow'),bottle(x+9,y-4,25,2,8,'maroon')));ktable(1664,142,'maroon',lambda x,y:(bowl(x+9,y+2,25,'orange'),cup(x-9,y+2,25)))
# =============================================== seminar hall: a wooden Aceh house on a white base
S0,S1=1756,1930;Sc=(S0+S1)/2
body(S0,S1,120,lambda X,V,lx,lv,w,h,w3=None:(np.where(V/K<30,R('white'),R('walnut')),np.where(V/K<30,.1-np.where(lx%40==0,.6,0),.3+.5*S(V*.9)*(h2(V//7,0*X,3)>.3)-np.where(V%7==0,1.,0)+.4*(vn(X*.02,V*.5,6)-.5)),0))
for c in(S0+36,S1-36): wind(c-17,c+17,44,82,F,'gold','maroon',None)
for i in range(7): x=S0+14+i*24.4;pinto(x,104,F+.4,.55)
g.obj();g.cube(S0-4,F,29,S1-S0+8,7,4,('gold',-.1),('gold',.5));g.cube(S0-4,F,92,S1-S0+8,5,3,('gold',-.1),('gold',.5))
g.gr=WIN_;g.obj(0);g.front(Sc-20,Sc+20,10,84,F+1,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv<18,R('maroon'),R('cream')),np.where(lv<18,-.3,-.7+1.1*(lv/h)),.5),False);g.gr=0
for s in(-1,1):   # carved double doors, half open
    x0=Sc+min(0,s*24)+(0 if s>0 else 0);g.obj();g.front(x0+(12 if s>0 else 0),x0+(24 if s>0 else 12),8,84,F+3,wood('oak','z',.3));pinto(x0+(18 if s>0 else 6),50,F+3.3,.42)
gable(Sc,122,214,92,F+12,'terra','gold','walnut');pinto(Sc,164,F+12.6,2.0);pinto(Sc-44,138,F+12.6,1.);pinto(Sc+44,138,F+12.6,1.)
g.obj();g.cube(Sc-62,F+12,112,124,4,19,('maroon',-.3),('maroon',.4));g.gr=SIGN;letter('RUANG SEMINAR',Sc,121.5,F+16.3,14.5,'yellow',6,None,.6);g.gr=0
for i in range(3): g.obj();g.cube(Sc-32-i*3,F+i*8,0,64+i*6,9,9-i*3,('paving',.3),('paving',.7))
solid(Sc-32,Sc-26,F,F+16,24);solid(Sc+26,Sc+32,F,F+16,24)
for s in(-1,1): g.obj();g.cube(Sc+s*33-3,F,0,6,22,20,('white',.2),('white',.5));pot(Sc+s*58,F+28,0,8,11,'maroon','zig');shrub(Sc+s*58,F+29,12,15,'leaf',3800+s,60,('yellow',9,2.2,'gold'),4,10)
# =============================================== street furniture
tree(40,26,76,40,34,'leaf',43,280);tree(1968,26,78,40,34,'leaf',44,280)
signpost(34,F+60,(('JALAN UTAMA',11),('pulang · kota',10)),74);signpost(1966,F+60,(('PANTAI',14),('Ujong Blang',10)),66)
for x,c in((484,'leaf'),(894,'blue'),(1462,'leaf'),(1740,'blue')): g.obj();g.sdf((x-8,x+8,130,146,0,24),[(cyl((x,138,0),5.6,18,1,.85,6.6),(c,0),1.5),(cyl((x,138,18),7.2,2.6,1,.85),(c,.4),1.5)]);solid(x-5,x+5,133,143,20)
for x in(560,600,790,830): bench(x,136,38,'walnut') if x in(580,810) else None
bench(580,F+72,46,'walnut');bench(800,F+72,46,'walnut')
for i,(x,y) in enumerate(((548,142),(616,142),(768,142),(836,142),(1216,136),(1400,136),(1232,140),(1384,140))): shrub(x,y,13,9,'leaf' if i%2 else 'sage',3900+i,56,(('pink','yellow','white','rose')[i%4],9,2.2,'white'),4.4)
for x in(530,856): tree(x,F+66,56,24,22,'leaf',60+x,170,'yellow' if x<600 else None)
exec(cut("LX=(","PX=(").replace("LX=(206,590,844,1022,1394,1806)","LX=(186,480,752,892,1160,1462,1738)").replace("range(82,118)","range(82,118)"))
for i in range(60): x=rs.uniform(0,W);y=rs.uniform(F+4,SW0-4);(not(1470<x<1730 or 640<x<740 or 190<x<310)) and tuft(x,y,5,rs.uniform(4,8),'grass',4000+i)
for i in range(190): tuft(rs.uniform(-10,W+10),rs.uniform(KB1+6,D+4),6,rs.uniform(6,11),'grass',4200+i)
for i in range(40): shrub(i*51+rs.uniform(-10,10),D+6+rs.uniform(-3,4),rs.uniform(14,23),rs.uniform(8,12),'leaf' if i%3 else 'sage',4300+i,56,((('white',9,2.1,'yellow'),('pink',9,2.2,'rose'),('yellow',9,2.,'gold'),None)[i%4]),4.6)
for i in range(150): g.obj(0);x=rs.uniform(0,W);y=rs.uniform(F+6,RD1);g.leaf(x,y,rs.uniform(0,6.3),2.6,1.1,('grass','terra','gold')[i%3],3.4+rs.uniform(-.5,.8),y+.2,0,False)
MORE=[[172,60,328,86],[60,60,126,106],[0,112,70,128],[1930,112,2000,128]]
if __name__=='__main__':
    from PIL import Image
    g.outline();c,a=g.color();im=Image.fromarray(c);w=im.width//3
    for i in range(3): im.crop((i*w,0,i*w+w,im.height)).save(f'../out/kam_{i}.png')
