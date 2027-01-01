"""Jalan Utama: the fictional shopping street between home and the city."""
import numpy as np
from core import *
import core,props
from props import *
W,D=2000,290;OX,OY=20,246;NAME='utama'
g=G(2040,548,OX,OY);use(g);WIN_,LAMPH,SIGN,STRG,BULB=2,3,4,1,7
F=64;Hhi=np.zeros((D+40,W+40));Hlo=np.zeros((D+40,W+40))
SW0,SW1,GT1,RD1,KB1=112,146,154,252,260
exec(open('_townfn.py').read())
SOL=[];_solid=solid
def solid(*a): SOL.append(a);_solid(*a)
def plaster(rn,rn2,zb,d=0.,d2=0.):   # tall walls keep their colour all the way up
    def f(X,V,lx,lv,w,h,w3=None):
        z=V/K;t=d+.35*(vn(X*.03,V*.04,5)-.5)+.25*(h2(X,V,6)-.5);r=full(X,rn);r,t=mix(r,t,z<zb,rn2,d2+.3*(vn(X*.05,V*.05,8)-.5));st=(vn(X*.09,0*V,9)>.68)*np.clip(1-np.mod(z-108,52)/26,0,1)*.55*(z>108)
        return r,t-st-.55*np.clip((np.mod(z-108,52)-38)/14,0,1)*(z>108),0
    return f
rs=np.random.RandomState(5)
# =============================================== ground
g.obj(0);g.top(-20,W+20,-10,D+14,0,grass,False)
def pave(X,Y,lx,lv,w,h,w3=None):
    s=28;a=X%s;b=Y%(s//2);i=X//s;j=Y//(s//2);r=np.where((i+j)%2==0,R('paving'),R('metal'));t=np.where((i+j)%2==0,-.9,-.1)+(h2(i,j,4)-.5)*.5+.25*(h2(X,Y,8)-.5)-np.where((a==0)|(b==0),1.3,0)+np.where((a==1)|(b==1),.4,0);return r,t,0
g.top(-20,W+20,F-2,SW0,.1,conblock,False);g.top(-20,W+20,SW0,SW1,.2,pave,False)
def guide(X,Y,lx,lv,w,h,w3=None): return full(X,'yellow'),-1.+np.where((lx%8>2)&(lx%8<6)&(lv%6>1)&(lv%6<5),.7,-.3)-np.where(lx%32==0,1,0),0
g.top(-20,W+20,SW1-9,SW1-4,.3,guide,False)
g.top(-20,W+20,SW1,GT1-2,.1,slab,False);g.obj(2);g.front(-20,W+20,0,2,GT1,kerb,False);g.top(-20,W+20,GT1-3,GT1,2,kerb,False)
def road2(X,Y,lx,lv,w,h,w3=None):
    r,t,_=asphalt(X,Y,lx,lv,w,h);x=X/K;e=(lv>8)&(lv<12)|(lv>h-12)&(lv<h-8);r,t=mix(r,t,e&(h2(X,Y,25)>.05),'white',-1.4)
    for q in(430,1770): z=(np.abs(x-q)<26)&(np.mod(Y-16,24)<13)&(lv>14)&(lv<h-14);r,t=mix(r,t,(np.abs(x-q)<30),'road',-2.2+.5*(h2(X,Y,23)-.5));r,t=mix(r,t,z&(h2(X,Y,26)>.08),'white',-1.2-.5*(h2(X//3,Y//2,3)>.75))
    return r,t,0
g.obj(0);g.top(-20,W+20,GT1,RD1,0,road2,False);g.obj(2);g.top(-20,W+20,RD1+2,RD1+5,2,kerb,False);g.front(-20,W+20,0,2,RD1+5.01,kerb,False)
# =============================================== sky, hills, far town
g.gr=GLASS;g.obj(0);g.paint(-20,W+20,-OY,-70,lambda X,V:(V<-50,'blue',4.,0,(0,1,0)),-60);g.gr=9
ridge(172,30,.005,'lilac',3.3,-59,23);ridge(160,22,.010,'teal',3.,-58,29)
def dome0(xc,zb,r,h,Y,rn,dt=0.):
    def f(X,V): z=(Y-V-zb)/h;u=(X-xc)/r;pr=np.where(z<.45,1.0+.16*S(z/.45*pi),np.clip(1-((z-.45)/.55),0,1)**.62);q=np.abs(u)/np.maximum(pr,.01);a=np.arcsin(np.clip(u/np.maximum(pr,.01),-1,1));return (q<1)&(z>0)&(z<1),rn,3.2+dt-1.2*u+.5*(.5-z)+.5*S(a*9+.5),0,(u*.8,.6,.3)
    g.obj();g.paint(xc-r*1.3,xc+r*1.3,Y-zb-h-1,Y-zb,f,Y);g.line((xc,Y-zb-h+2),(xc,Y-zb-h-8),1.,'gold',5,Y+.1);g.ball(xc,Y-zb-h-3,1.5,'gold',5,Y+.2)
# the big mosque of the city, far away behind the park
MX=1282;g.obj(0);g.front(MX-74,MX+74,0,118,-54,lambda X,V,lx,lv,w,h,w3=None:(np.where((lx%28>7)&(lx%28<21)&(lv<190)&(lv>110),R('teal'),R('white')),-.5+np.where((lx%28>7)&(lx%28<21)&(lv<190)&(lv>110),-1.2,0)+.3*(h2(X,V,2)-.5)-np.where(lv%40==0,.6,0),np.where((lx%28>7)&(lx%28<21)&(lv<190)&(lv>110),.0,0)),False)
dome0(MX,118,34,46,-53,'teal');dome0(MX-52,118,13,20,-53,'teal');dome0(MX+52,118,13,20,-53,'teal')
for x in(MX-92,MX+92):
    g.obj(0);g.front(x-5,x+5,0,158,-54,lambda X,V,lx,lv,w,h,w3=None:(full(X,'white'),-.5-.06*(lx-w/2)-np.where(lv%36<2,.9,0),0),False);g.front(x-8,x+8,138,143,-53.5,('white',.1),False);dome0(x,158,6.5,14,-53,'teal')
for i in range(46):  # flat-roofed houses in the distance
    x=-20+i*45+rs.uniform(-8,8);w=rs.uniform(34,58);h=rs.uniform(54,82)+(22 if i%7==3 else 0)
    if abs(x+w/2-MX)<150: continue
    c=('cream','mint','pink','white','terra')[i%5];g.obj(0);g.front(x,x+w,0,h,-52+.01*i,lambda X,V,lx,lv,ww,hh,w3=None:(np.where(lv>hh-15,R('tegel' if i%3 else 'metal'),np.where((lx%26>7)&(lx%26<17)&(lv%40>14)&(lv%40<30),R('navy'),R(c))),np.where(lv>hh-15,-.9+.5*S(lx*.9),-1.0+np.where((lx%26>7)&(lx%26<17)&(lv%40>14)&(lv%40<30),1.2,0)+.3*(vn(X*.05,V*.05,3)-.5)-.5*(lv>hh-20)),0),False)
for i in range(74): x=-15+i*28+rs.uniform(-8,8);leaves(x,-rs.uniform(54,78),25,21,-46+i*.01,'leaf' if i%3 else 'sage',50,7,2.5,2.4+.3*(i%2),1200+i)
for i in range(74): x=-25+i*28+rs.uniform(-8,8);leaves(x,-rs.uniform(14,36),25,20,-44+i*.01,'leaf' if i%4 else 'grass',50,7,2.5,2.9+.3*(i%2),1400+i)
g.obj(0);g.paint(-20,W+20,-62,-4,lambda X,V:(V>-60,'leaf',1.1+.9*vn(X*.14,V*.14,8)),-49)
for x,h,l,s in((62,104,10,1),(576,112,-9,2),(1192,108,9,3),(1376,112,-9,4),(1612,110,10,5),(1950,104,-9,6)): palm(x,-8,h+34,l,s,1.1,False,-40)
g.gr=0
# =============================================== shophouses
def back(wallr,d=-1.9,em=.34,line=18):
    def f(X,V,lx,lv,w,h,w3=None):
        z=lv/h;fl=z<.16;r=np.where(fl,R('tegel'),R(wallr));t=np.where(fl,-1.6+1.2*(.16-z)/.16,d+1.0*z+.25*(vn(X*.05,V*.05,3)-.5)-np.where((lv-int(.16*h))%(line*2)==0,.3,0));side=np.minimum(lx,w-1-lx);t=t-1.1*np.clip(1-side/14,0,1);return r,t,em*(.55+.6*z)
    return f
def glazing(x0,x1,z0,z1,Y,n=3,rn='metal'):
    """mullions and soft reflections over whatever stands behind"""
    g.obj(0)
    for i in range(n+1): x=x0+(x1-x0)*i/n;g.front(x-.9,x+.9,z0,z1,Y,(rn,.6),False)
    for z in(z0+.8,z1-1): g.front(x0,x1,z-.8,z+.8,Y,(rn,.5),False)
    def rf(X,V): q=np.mod(X+(V-Y)*-.0+(Y-V)*.75,64);return ((q<5)|((q>9)&(q<11)))&(h2((X*2).astype(int),(V*2).astype(int),4)>.52),'blue',5.2,.1
    g.paint(x0+1,x1-1,Y-z1+2,Y-z0-2,rf,Y-.02)
def ac(x,z,Y): g.obj();g.cube(x,Y,z,15,6,10,('white',-.1),('white',.3));g.paint(x+1,x+10,Y+6-z-9,Y+6-z-1,lambda X,V:(np.hypot(X-x-5.5,V-Y-6+z+5)<4,'metal',2.2+1.2*(np.hypot(X-x-5.5,V-Y-6+z+5)%1.4<.6)),Y+6.1);solid(x,x+15,Y,Y+6,z+10,z)
def tank(x,Y,z,rn='orange'):
    for a in(-8,8): g.obj();g.front(x+a-1,x+a+1,z,z+12,Y+5,('metal',-.3))
    g.obj();g.sdf((x-14,x+14,Y-12,Y+12,z+10,z+38),[(smin(2,cyl((x,Y,z+12),10.5,17,3,.9),ell((x,Y,z+29),(8,7,3.5))),lambda X,V,lx,lv,w,h,w3:(full(w3[0],rn),.1+.6*S(w3[2]*1.5),0),1.5)])
def dish(x,Y,z): g.obj();g.line((x,Y-z),(x,Y-z-12),1.3,'metal',3.5,Y);g.paint(x-10,x+10,Y-z-26,Y-z-8,lambda X,V:(np.hypot((X-x)/8.5,(V-Y+z+17)/7.5)<1,'metal',4.6-.14*(X-x)-.15*(V-Y+z+17)-1.6*(np.abs(np.hypot((X-x)/8.5,(V-Y+z+17)/7.5)-.55)<.05)),Y+1)
def rail(x0,x1,z,Y,rn='black'):
    g.obj(0);g.front(x0,x1,z+13,z+14.6,Y,(rn,.5),False)
    for x in np.arange(x0,x1,4): g.front(x,x+.8,z,z+13,Y,(rn,.3),False)
def ruko(x0,x1,wall,trim,sign,sc,sbg,floors=1,px=20,inside=None,cur=('yellow','mint'),top='tank',sub=None,font=None):
    w=x1-x0;xc=(x0+x1)/2;H=108+52*floors+4;body(x0,x1,H,plaster(wall,trim,20,-.05,-.3));g.obj()
    for a in(x0,x1-6): g.obj();g.cube(a,F,0,6,3,H,(trim,.1),(trim,.3),);
    for f in range(floors):
        zb=108+52*f;g.obj();g.cube(x0-1,F,zb-4,w+2,6,4,(trim,.3),(trim,.5));n=2 if w<135 else 3;ww=26
        for i in range(n): c=x0+w*(i+.5)/n;wind(c-ww/2,c+ww/2,zb+13,zb+42,F,'white',cur[(i+f)%len(cur)])
        if f==0: rail(x0+8,x1-8,zb,F+6)
        if f==floors-1: ac(x1-26,zb+2,F+1)
    g.obj();g.cube(x0-3,F-4,H,w+6,9,6,(trim,.4),(trim,.6));g.obj();g.cube(xc-22,F-4,H+6,44,7,8,(trim,.2),(trim,.5));solid(x0,x1,F-4,F+3,H+8)
    for i in range(7): g.front(xc-18+i*5.4,xc-15+i*5.4,H+8,H+12,F+3.1,(wall,-.6),False)
    if top=='tank': tank(x1-26,F-22,H-6)
    if top=='tankb': tank(x0+26,F-22,H-6,'blue')
    if top=='dish': dish(x0+24,F-16,H)
    g.gr=WIN_;g.obj(0);g.front(x0+8,x1-8,0,72,F+.2,back(inside or 'cream'),False);g.gr=0
    porch(x0,x1,F,F+10,3,'tegel')
    g.obj();g.cube(x0-2,F,74,w+4,18,4,(trim,-.1),(trim,.2));solid(x0-2,x1+2,F,F+18,78,74)
    g.obj();g.cube(x0+6,F,79,w-12,5,24,(sbg,.0),(sbg,.4));g.obj(0);g.front(x0+8,x1-8,80.5,101.5,F+5.05,lambda X,V,lx,lv,ww,h,w3=None:(full(X,sbg),.2-.3*(lv/h)+np.where((lx<2)|(lv<2)|(lx>ww-3)|(lv>h-3),.9,0),0),False)
    g.gr=SIGN;letter(sign,xc,91 if not sub else 94,F+5.3,px,sc,5.8,'ink',.7);g.gr=0
    if sub: letter(sub,xc,84,F+5.3,10,'white',5.8)
# -- photocopy
ruko(92,204,'mint','white','FOTOKOPI ATK','yellow','navy',1,17,'cream',('yellow','white'),'tankb','print · jilid · laminating')
for i,z in enumerate((40,54)): g.obj();g.cube(106,F,z-2,54,4,1.8,wood('oak','x',.2));goods(108,158,z,F+4.1,10,31+i,('white','blue','yellow','pink','leaf'))
g.obj();g.cube(108,F+1,3,40,9,26,('metal',.3),('white',.5));g.obj();g.cube(112,F+2,29,30,8,8,('white',.2),('black',.6));g.front(114,124,31,35,F+10.1,('blue',1.2),False);g.obj(3);g.ball(136,F+10-33,1,'leaf',5,F+10.3)
for i in range(4): g.obj();g.cube(160+i*.5,F+2,3+i*6,24,8,5.5,('white',.3-.1*i),('white',.5))
g.obj();g.cube(158,F,38,32,3,22,('teal',-.6));[g.front(160+i*10,168+i*10,41,57,F+3.1,(c,.2),False) for i,c in enumerate(('pink','yellow','blue'))]
# -- laundry
ruko(204,316,'pink','cream','LAUNDRY WANGI','white','teal',2,16,'blue',('mint','pink'),'tank','cuci · setrika · 1 hari')
for j in range(2):
    for i in range(3):
        x=216+i*23;z=4+j*26;g.obj();g.cube(x,F+1,z,22,7,25,('white',.2),('white',.5));g.paint(x+2,x+20,F+8-z-21,F+8-z-3,lambda X,V:(np.hypot(X-x-11,V-F-8+z+11)<7.8,np.where(np.hypot(X-x-11,V-F-8+z+11)<5.8,R('blue'),R('metal')),np.where(np.hypot(X-x-11,V-F-8+z+11)<5.8,2.4+1.2*S((X-x)*.9+(V-F)*.7+i),4.6-.1*(X-x-11))),F+8.1);g.front(x+3,x+12,z+21,z+23.5,F+8.1,('teal',0),False);g.front(x+15,x+18,z+21,z+23.5,F+8.1,('pink',.2),False)
g.obj(3);g.line((288,F+6-64),(306,F+6-64),1,'metal',5,F+6)
for i,c in enumerate(('pink','white','teal','yellow')): x=289+i*5;g.paint(x-3,x+3,F+6-63,F+6-36,lambda X,V:(np.abs(X-x)<2.2+.02*(V-F+57),c,3.6+S((X-x)*1.5)*.6-.3*(X>x)),F+6.1+i*.1)
g.obj();g.sdf((286,308,F+1,F+12,3,20),[(sub(cyl((297,F+7,3),8,12,1,.6,9),cyl((297,F+7,9),7.6,9,1,.6)),lambda X,V,lx,lv,w,h,w3:(full(w3[0],'oak'),.5*S(w3[0]*1.6)*S(w3[2]*1.8),0)),(ell((297,F+7,14),(7.6,4.6,4)),cloth('white',.3))])
# -- minimarket
I0,I1=340,572;Ic=(I0+I1)/2
body(I0,I1,116,lambda X,V,lx,lv,w,h,w3=None:(full(X,'white'),.1+.3*(vn(X*.03,V*.04,5)-.5)-np.where(lx%56==0,.8,0),0));g.obj();g.cube(I0-3,F-4,116,I1-I0+6,9,5,('blue',-.2),('white',.3));solid(I0,I1,F-4,F+4,121)
g.gr=WIN_;g.obj(0);g.front(I0+10,I1-10,2,70,F+.2,back('white',-.6,.62,30),False);g.gr=0
for x0,x1 in((I0+14,Ic-30),(Ic+30,I1-14)):
    for z in(6,20,34,48): g.obj();g.cube(x0,F,z-2,x1-x0,4,1.6,('metal',.5));goods(x0+1,x1-1,z,F+4.2,10.5,int(x0+z))
g.obj(0);g.front(Ic-24,Ic+24,2,66,F+.4,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv<20,R('white'),R('blue')),np.where(lv<20,-.6,.9+.5*(lv/h)),.5),False)
glazing(I0+10,Ic-26,2,70,F+6,3);glazing(Ic+26,I1-10,2,70,F+6,3);glazing(Ic-24,Ic,2,68,F+6,1,'blue');glazing(Ic,Ic+24,2,68,F+6,1,'blue')
for x in(Ic-3,Ic+2): g.front(x-.6,x+.8,26,42,F+6.6,('metal',1),False)
for x,c,s in((I0+30,'maroon','PROMO'),(I1-52,'yellow','DISKON')): g.obj();g.front(x,x+26,40,62,F+6.3,(c,.3));letter(s,x+13,55,F+6.5,9,'white' if c=='maroon' else 'maroon',5.8 if c=='maroon' else 3);letter('2 GRATIS 1',x+13,47,F+6.5,7,'white' if c=='maroon' else 'maroon',5.6 if c=='maroon' else 3)
g.obj();g.cube(I0-6,F,72,I1-I0+12,20,5,('white',.3),('white',.5));solid(I0-6,I1+6,F,F+20,77,72)
g.gr=SIGN;g.obj();g.cube(I0,F+2,77,I1-I0,16,31,('blue',-.3),('white',.3));g.obj(0)
g.front(I0+1,I1-1,78,107,F+18.05,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv<7,R('maroon'),np.where(lv<14,R('yellow'),np.where(lv>h-7,R('maroon'),R('blue')))),.3-.3*(lv/h)-np.where((lv>=14)&(lv<=h-7),.7,0),.28),False);letter('INDOMARET',Ic,94.5,F+18.4,34,'white',6.2,'ink',.8);g.gr=0;solid(I0,I1,F,F+18,108,77)
g.obj();g.top(I0,I1,F,F+22,3,tiles('white',18,-.6,1.2,.25,5));g.front(I0,I1,0,3,F+22,('metal',.2))
g.obj();g.sdf((I0+6,I0+34,F+2,F+22,3,50),[(box((I0+20,F+12,26),(11,8,22),2),('blue',.1),1)]);g.front(I0+11,I0+29,30,42,F+20.3,('blue',1.6));g.front(I0+12,I0+28,16,26,F+20.3,('metal',.3));letter('ATM',I0+20,46,F+20.5,10,'white',6)   # cash machine
g.obj();g.cube(I1-34,F+6,3,28,13,22,('white',.3),('blue',.8));letter('ES',I1-20,14,F+19.3,14,'pink',3.6)
for x in(Ic-44,Ic+44): g.obj();g.sdf((x-4,x+4,F+24,F+32,0,20),[(cyl((x,F+28,0),2.6,17,1.2,.85),lambda X,V,lx,lv,w,h,w3:(np.where(np.floor(w3[2]/4)%2==0,R('yellow'),R('black')),.3,0),1.5)]);solid(x-2,x+2,F+26,F+30,18)
scooter(I0+44,F+40,'teal',1);scooter(I1-44,F+40,'black',-1)
# pylon sign
g.obj();g.front(326,330,0,150,F+34,('metal',.2));g.obj();g.cube(312,F+31,150,32,5,36,('blue',-.3),('white',.3));g.gr=SIGN;g.front(314,342,152,184,F+36.1,('blue',-.6),False);letter('24',328,173,F+36.3,20,'yellow',6,'ink',.8);letter('JAM',328,159,F+36.3,12,'white',6,None,.8);g.gr=0;solid(326,330,F+32,F+36,150)
# -- pharmacy
ruko(596,706,'white','leaf','APOTEK','white','leaf',1,24,'white',('white','mint'),'dish')
for z in(22,36,50): g.obj();g.cube(608,F,z-2,86,4,1.6,('white',.4));goods(610,692,z,F+4.2,10,70+z,('white','leaf','teal','pink','blue'))
g.obj();g.cube(610,F+2,3,80,9,15,('leaf',.2),('white',.5));g.obj(3);g.paint(640,662,F-4,F+12,lambda X,V:(((np.abs(X-650)<2)|(np.abs(V-F-3.5)<2))&(np.abs(X-650)<6)&(np.abs(V-F-3.5)<6),'white',5.6),F+11.2)
g.gr=SIGN;g.obj();g.cube(700,F,116,4,20,4,'metal');g.paint(694,714,F+20-136,F+20-112,lambda X,V:(((np.abs(X-704)<3)|(np.abs(V-F-20+124)<3))&(np.abs(X-704)<9)&(np.abs(V-F-20+124)<9),'leaf',5.,.9),F+20.2);g.gr=0
# -- clothes
def gown(x,z,rn,Y,h=30):
    def f(X,V): q=(V-(Y-z-h))/h;hw=np.where(q<.34,3.4-1.5*np.abs(q-.05),2.6+7*np.clip(q-.34,0,1)**.9);return (np.abs(X-x)<hw)&(q>0)&(q<1),rn,3.7+1.1*S((X-x)*(1.7-.7*q)*1.2)-.5*(X>x)*.8+.6*(np.abs(q-.34)<.03)
    g.obj();g.paint(x-12,x+12,Y-z-h,Y-z,f,Y);g.ball(x,Y-z-h-4,3.4,'skin',4.4,Y+.1);g.line((x,Y-z),(x,Y-3),1.,'black',3,Y-.1)
ruko(706,832,'lilac','white','BUTIK SEULANGA','gold','plum',2,16,'rose',('pink','lilac'),'tankb')
for x,c in((726,'maroon'),(748,'white'),(770,'teal'),(792,'pink'),(812,'navy')): gown(x,20,c,F+6)
g.obj();g.cube(716,F+1,3,106,10,8,wood('oak','x',.3))
fairy([714,770,824],70,4,F+12)
# -- dimsum shop
def steamer(x,y,z,n=3,r=9):
    for i in range(n): g.obj();g.sdf((x-r-1,x+r+1,y-r,y+r,z+i*6,z+i*6+8),[(cyl((x,y,z+i*6),r,5.4,.8,.72),lambda X,V,lx,lv,w,h,w3:(np.where(np.abs(w3[2]-z-i*6-2.7)<.6,R('walnut'),R('oak')),.5+.5*S(np.arctan2(w3[1]-y,w3[0]-x)*26),0),1.5)])
    zt=z+n*6-.6
    for a,b in((-4,0),(4,0),(0,3),(0,-3)): g.obj();g.sdf((x+a-4,x+a+4,y+b-4,y+b+4,zt-1,zt+6),[(disp(ell((x+a,y+b*.7,zt+1),(3.6,3,3)),lambda P:.35*S(np.arctan2(P[1]-y-b*.7,P[0]-x-a)*9)),('cream',.6),1.5),(ell((x+a,y+b*.7,zt+4),(1.1,1,.9)),'orange',2)])
D0,D1=838,1022;Dc=(D0+D1)/2;OB='/usr/share/fonts/truetype/freefont/FreeSansBoldOblique.ttf'
def char(X,V,lx,lv,w,h,w3=None): z=V/K;a=X+((V//12)%2)*13;return full(X,'black'),.25+(h2(a//26,V//12,4)-.5)*.5-np.where((a%26==0)|(V%12==0),.9,0)+.3*(vn(X*.03,V*.04,5)-.5),0
body(D0,D1,196,char)
g.gr=WIN_;g.obj(0);g.front(D0+10,D1-10,2,76,F+.2,back('oak',-1.2,.30),False);g.gr=0
# what you can see through the glass: counter, steamers and tables
for x0,x1 in((D0+14,Dc-28),(Dc+28,D1-14)):
    g.obj();g.cube(x0,F,3,x1-x0,4,20,lambda X,V,lx,lv,w,h,w3=None:(full(X,'black'),.3-np.where(lx%9<2,1,0),0),wood('oak','x',.6));g.obj();g.front(x0,x1,44,62,F+.6,('orange',-.1));g.front(x0+1.5,x1-1.5,45.5,60.5,F+.7,('black',-.5),False);g.obj(3);[g.ball(x,F-50,3.2,c,4.6,F+1.2,.25) for x,c in zip(np.arange(x0+9,x1-5,9),('orange','gold','orange','gold','orange'))]
steamer(D0+26,F+3,23,3,8);steamer(D0+46,F+3,23,2,8);steamer(D1-28,F+3,23,3,8)
g.obj(0);g.front(Dc-24,Dc+24,2,70,F+.5,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv<16,R('cream'),R('oak')),np.where(lv<16,-.5,-1+1.2*(lv/h)),.42),False)
glazing(D0+10,Dc-26,2,76,F+6,2,'black');glazing(Dc+26,D1-10,2,76,F+6,2,'black');glazing(Dc-24,Dc,2,72,F+6,1,'black');glazing(Dc,Dc+24,2,72,F+6,1,'black')
for x in(Dc-4,Dc+3): g.front(x-.8,x+.8,24,44,F+6.8,('orange',.6),False)
g.obj();g.front(Dc+6,Dc+21,48,57,F+6.6,('orange',.1));letter('BUKA',Dc+13.5,52.5,F+6.9,8,'black',1.4)
awning(D0-3,D1+3,82,99,F,F+18,'black','orange',23)
# the big sign
g.obj();g.cube(D0+12,F-2,100,D1-D0-24,7,38,('orange',-.1),('orange',.5));g.obj(0);g.front(D0+14.5,D1-14.5,102.5,135.5,F+5.1,('black',-.7),False);g.gr=SIGN;letter("D'mentai",Dc+2,122.5,F+5.4,40,'orange',5.3,None,.85,OB);letter('— Dimsum & Gyoza —',Dc,107.5,F+5.4,12,'white',6,None,.6)
for i in range(3): g.line((D0+27+i*3,F+5-122-i*1.6),(D0+24+i*3.4,F+5-129-i*1.6),1,'orange',5.2,F+5.5,.7)
g.gr=0;solid(D0,D1,-20,F+5,138)
# upstairs dining room behind tall windows, with a slim balcony
g.obj();g.cube(D0-2,F,139,D1-D0+4,9,4,('walnut',.2),('oak',.5))
for i in range(4):
    c=D0+27+i*43.4;wind(c-15,c+15,150,186,F,'black','orange');
rail(D0+4,D1-4,143,F+8)
g.obj();g.cube(D0-4,F-5,196,D1-D0+8,13,6,('orange',0),('black',.6));g.cube(D0-2,F-4,202,D1-D0+4,9,5,('black',.3),('black',.8));solid(D0,D1,F-5,F+8,207)
g.obj();steamer(Dc,F-10,206,3,30)
g.gr=LAMPH
for x in(D0+8,Dc-32,Dc+32,D1-8): g.line((x,F+22-84),(x,F+22-76),.7,'black',3,F+22);g.obj();g.sdf((x-7,x+7,F+16,F+29,58,78),[(ell((x,F+22,68),(6,5,7)),lambda X,V,lx,lv,w,h,w3:(np.where(np.abs(w3[2]-68)>5.6,R('black'),R('orange')),.9+.6*S(np.arctan2(w3[1]-F-22,w3[0]-x)*9),np.where(np.abs(w3[2]-68)>5.6,0,.8)),1.5)]);g.line((x,F+22-61),(x,F+22-54),1.,'orange',4.5,F+28)
g.gr=0;porch(D0,D1,F,F+8,3,'black')
for x in(D0+8,D1-8): pot(x,F+18,0,6,9,'black','band');shrub(x,F+19,9,12,'leaf',710+int(x),50,None,4,8)
# -- ice cream and tea shop
M0,M1=1030,1168;Mc=(M0+M1)/2
body(M0,M1,122,lambda X,V,lx,lv,w,h,w3=None:(np.where((lx//14)%2==0,R('maroon'),R('white')),np.where((lx//14)%2==0,.5,.1)+.2*(vn(X*.05,V*.05,2)-.5),0));g.gr=WIN_;g.obj(0);g.front(M0+10,M1-10,2,72,F+.2,back('white',-1.2,.26),False);g.gr=0
for s in(0,1):
    x0=(M0+14,Mc+26)[s];g.obj();g.cube(x0,F,3,30,5,19,(('maroon',.5) if s==0 else ('white',.3)),('white',.5));[(g.obj(),g.sdf((x-4,x+4,F,F+6,22,36),[(cyl((x,F+3,22),2.6,9,.5,.8,3.2),(c,.5),2),(ell((x,F+3,31.6),(3.2,2.6,2.4)),('white',.5),2)])) for x,c in zip((x0+6,x0+15,x0+24),(('walnut','oak','pink'),('gold','orange','leaf'))[s])];g.obj(0);g.front(x0,x0+30,42,66,F+.6,(('pink',.2),('cream',.2))[s]);g.obj(3);g.paint(x0+7,x0+23,F-65,F-43,lambda X,V:((np.hypot(X-x0-15,(V-F+59)*1.1)<5)|(np.hypot(X-x0-15,V-F+64)<2.6)|((np.abs(X-x0-15)<(F-44.5-V)*.45)&(V>F-58)),np.where(V<F-56,R('white' if s==0 else 'walnut'),R('oak')),4.3-.25*(X-x0-15)+.5*S(V*1.5)),F+1)
g.obj(0);g.front(Mc-20,Mc+20,2,68,F+.5,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv<16,np.where(((lx//10)+(lv//6))%2==0,R('white'),R('rose')),R('white')),np.where(lv<16,-.5,-.9+1.2*(lv/h)),.34),False)
glazing(M0+10,Mc-22,2,72,F+6,1,'maroon');glazing(Mc+22,M1-10,2,72,F+6,1,'maroon');glazing(Mc-20,Mc,2,70,F+6,1,'white');glazing(Mc,Mc+20,2,70,F+6,1,'white')
for x in(Mc-4,Mc+3): g.front(x-.8,x+.8,24,42,F+6.8,('maroon',.5),False)
awning(M0-4,M1+4,82,97,F,F+12,'maroon','white',18)
g.obj();g.cube(M0+10,F-2,97,M1-M0-20,5,30,('maroon',.3),('white',.5));g.gr=SIGN;letter('MIXUE',Mc,112,F+3.4,34,'white',6.3,'ink',.85);g.gr=0;solid(M0,M1,-20,F+3,128)
g.obj();cx,cy,zz=Mc,F-12,127;g.sdf((cx-24,cx+24,cy-20,cy+20,zz-6,zz+62),[(lambda P:np.maximum((np.hypot(P[0]-cx,(P[1]-cy)/.9)-(4+.5*(P[2]-zz)))*.85,np.maximum(zz-P[2],P[2]-zz-24)),lambda X,V,lx,lv,w,h,w3:(full(w3[0],'oak'),.5-np.where((np.mod(w3[0]-cx+w3[2],6)<.9)|(np.mod(w3[0]-cx-w3[2],6)<.9),1.3,0),0),1.5)]+[(torus((cx,cy,zz+25+i*7.5),11-i*2.9,5.4-i*.7,2,(1,.9,1)),('white',.3-.1*i),2) for i in range(4)]+[(ell((cx,cy,zz+50),(3.4,3.2,6)),('white',.5),2)],100)
porch(M0,M1,F,F+8,3,'maroon')
# -- little park
P0,P1=1186,1384;g.obj(0);g.top(P0,P1,0,SW0,.15,hexa,False)
for a,b in((P0,P0+56),(P1-56,P1)): g.obj();g.cube(a,F-16,0,b-a,30,6,('white',.1),('leaf',-.6));[shrub(a+9+i*13,F+8-(i%2)*8,9,8,'leaf',500+int(a)+i,40,(('pink','yellow','white','maroon')[i%4],9,2.2,'rose'),4,5) for i in range(4)];solid(a,b,F-16,F+14,12)
def fountain(x,y):
    st=('white',0.);g.obj();g.sdf((x-36,x+36,y-28,y+28,0,54),[(sub(cyl((x,y,0),32,9,1.5,.7),cyl((x,y,4),29,9,1,.7)),st,1),(cap((x,y,0),(x,y,26),3.4,2.6),st,1.5),(sub(cyl((x,y,24),7,5,1,.75,13),cyl((x,y,27),7,5,.6,.75,11.6)),st,1.5),(cap((x,y,28),(x,y,40),2,1.4),st,1.5),(ell((x,y,43),(3.4,3.2,3.8)),'gold',2)])
    g.obj(0)
    def wt(X,V): d=np.hypot(X-x,(V-y+5)/.7);return d<28.6,'blue',3.4+.9*S(d*.9)-.5*(d>27)+.5*(h2((X*2).astype(int),(V*2).astype(int),3)>.93),0,(0,.1,1)
    g.paint(x-30,x+30,y-27,y+17,wt,y-20)
    for a in np.linspace(0,2*pi,13)[:-1]:
        for q in np.linspace(0,1,12): px,py=x+np.cos(a)*(12+9*q),y+np.sin(a)*.72*(12+9*q);z=29-4*q-20*q*q;g.ball(px,py-z,.9,'blue',5.4,py+1)
    solid(x-32,x+32,y-22,y+22,9);solid(x-5,x+5,y-5,y+5,44)
fountain(MX+2,F+2);bench(P1-34,F+34,44,'oak')
tree(P0+12,30,62,34,28,'leaf',25,230);tree(P1-12,30,62,34,28,'leaf',26,230)
# -- motorcycle repair, bakery
ruko(1400,1506,'yellow','maroon','BENGKEL','white','black',1,22,'metal',('white','yellow'),'dish')
for i in range(4): x=1418+i*9;g.obj(3);g.paint(x-11,x+11,F+4-66,F+4-44,lambda X,V:((np.abs(np.hypot(X-x,V-F-4+55)-7.5)<2.6),'black',2.8+.15*(x-X)+.5*(np.mod(np.arctan2(V-F+51,X-x)*9,1)<.4)),F+4+i*.2)
g.obj();g.cube(1462,F+1,3,32,9,26,('maroon',.3),('maroon',.5));[g.front(1464,1492,6+i*6,11+i*6,F+10.1,('maroon',.7),False) for i in range(4)];[g.ball(1478,F+10-8.5-i*6,.9,'metal',5,F+10.4) for i in range(4)];g.obj(3);[g.line((1462+i*6,F+2-62),(1462+i*6,F+2-46),1.2,'metal',4.6,F+2) for i in range(6)]
scooter(1434,F+12,'yellow',1)
ruko(1506,1622,'cream','rose','KUE KHAS ACEH','maroon','yellow',2,16,'pink',('rose','white'),'tank','timphan · keukarah · meuseukat')
for i in range(3): z=36+i*12;g.obj();g.cube(1520,F,z-2,86,5,1.6,wood('oak','x',.5));[ (g.obj(),g.sdf((x-5,x+5,F,F+8,z,z+9),[(cyl((x,F+3.5,z),4,(4,5.5,3)[(i+j)%3],.9,.7),(('gold','rose','leaf','cream')[(i*2+j)%4],.4),1.5),(ell((x,F+3.5,z+(4,5.5,3)[(i+j)%3]+.8),(1.2,1.1,1)),('maroon',.5),2)])) for j,x in enumerate(np.arange(1527,1604,11.2))]
g.obj();g.cube(1518,F+2,3,90,12,26,wood('rose','z',.2,7,3),('white',.5));g.front(1522,1604,8,24,F+14.1,lambda X,V,lx,lv,w,h,w3=None:(np.where(np.hypot(np.mod(lx,15)-7,np.mod(lv,16)-7)<5,np.where((lx//15)%2==0,R('leaf'),R('gold')),R('walnut')),np.where(np.hypot(np.mod(lx,15)-7,np.mod(lv,16)-7)<5,.3,-1.9),.1),False)
# -- beauty studio
Z0,Z1=1642,1786;Zc=(Z0+Z1)/2
body(Z0,Z1,158,plaster('pink','rose',22,.1,0));g.obj();g.cube(Z0-3,F-4,158,Z1-Z0+6,9,6,('white',.3),('white',.5));solid(Z0,Z1,F-4,F+4,164)
for c in(Z0+32,Z1-32): wind(c-13,c+13,125,149,F,'gold','rose')
g.obj();flowerx=Zc
def sh(xc,w,h): return lambda X,z,e:(np.abs(X-xc)<w/2+e)&(z>0)&(z<h-np.clip((np.abs(X-xc)/(w/2+e))**2.1,0,2)*h*.26+e)
for xc,w in((Z0+38,54),(Z1-38,54)):
    q=sh(xc,w,68);g.obj();g.paint(xc-w/2-4,xc+w/2+4,F-76,F-3,lambda X,V:(q(X,F-V-3,3),'gold',4.2+.4*S(X)),F+.5,n=(0,1,0));g.gr=WIN_;g.obj(2);g.paint(xc-w/2,xc+w/2,F-72,F-3,lambda X,V:(q(X,F-V-3,0),'rose',2.2+.02*(F-V)+.5*S(X*.5),.42),F+.8,n=(0,1,0));g.gr=0
g.gr=BULB
for xc in(Z0+38,Z1-38):   # dressing mirrors ringed with bulbs
    g.obj();g.paint(xc-15,xc+15,F+2-62,F+2-26,lambda X,V:(np.hypot((X-xc)/13,(V-F-2+44)/16)<1,np.where(np.hypot((X-xc)/13,(V-F-2+44)/16)<.84,R('blue'),R('white')),np.where(np.hypot((X-xc)/13,(V-F-2+44)/16)<.84,4.4+.9*(np.abs(np.mod(X+V,15)-6)<1.6),5),.1),F+2)
    for a in np.arange(12)*pi/6: g.ball(xc+np.cos(a)*13,F+2-44+np.sin(a)*16,1.2,'glow',6,F+2.4,.9)
g.gr=0
for xc in(Z0+38,Z1-38): g.obj();g.cube(xc-20,F+2,3,40,10,20,('white',.3),('rose',.6));[g.ball(xc-14+i*5,F+12-25,1.8,c,4.6,F+12.5,sq=1.5) for i,c in enumerate(('maroon','gold','pink','teal','lilac','maroon'))]
fdoor(Zc,70,F,'rose',3);awning(Z0-4,Z1+4,82,99,F,F+22,'rose','white',18)
g.obj();g.cube(Z0+14,F-1,99,Z1-Z0-28,4,17,('white',.3),('white',.5));g.gr=SIGN;letter('BEAUTY STUDIO',Zc,107.5,F+3.4,17,'maroon',3.4,None,.15);g.gr=0
for x in(Z0+6,Z1-6): pot(x,F+18,0,6,9,'white','band');shrub(x,F+19,9,11,'leaf',700+int(x),50,('pink',10,2.4,'white'),4,8)
porch(Z0,Z1,F,F+8,3,'rose')
# -- bus shelter
H0,H1=1822,1936;Hc=(H0+H1)/2
def post(x,y,h): g.obj();g.front(x-1.5,x+1.5,0,h,y,('teal',-.3));solid(x-2,x+2,y-2,y+2,h)
for x in(H0+4,H1-4): post(x,F+12,80);post(x,F+40,80)
g.obj(0);g.front(H0+8,H1-8,12,66,F+12,lambda X,V,lx,lv,w,h,w3=None:(full(X,'blue'),.5+.5*(lv/h)+.5*(np.mod(lx+lv,60)<10)-np.where(lx%49==0,1.6,0),0),False);g.front(H0+14,H0+56,20,60,F+12.5,('white',.2));g.front(H0+16,H0+54,22,58,F+12.7,lambda X,V,lx,lv,w,h,w3=None:(np.where((np.abs(lv-h*.3-8*S(lx*.09))<2)|(np.abs(lx-w*.45-6*S(lv*.08))<2),R('maroon'),np.where(vn(X*.06,V*.06,4)>.56,R('leaf'),np.where(lv>h*.78,R('blue'),R('cream')))),.1,0),False)
letter('RUTE KOTA',H0+35,62.5,F+12.9,8,'white',6)
g.front(H1-46,H1-14,20,60,F+12.5,('pink',.3));letter('sanger',H1-30,50,F+12.9,11,'maroon',3);letter('dulu, baru',H1-30,40,F+12.9,8,'maroon',3);letter('skripsi',H1-30,31,F+12.9,11,'maroon',3)
awning(H0-6,H1+6,78,90,F+4,F+50,'teal','teal',18,False,True);g.obj();g.front(H0-6,H1+6,72,81,F+50,('teal',-.3));g.gr=SIGN;letter('HALTE',Hc,76.5,F+50.3,12,'white',6.2,None,.5);g.gr=0;bench(Hc,F+20,70,'oak')
signpost(1968,F+44,(('KAMPUS',14),('pantai · kota',11)),62)
signpost(36,F+44,(('GAMPONG',13),('pulang',11)),66)
tree(44,26,58,36,30,'leaf',27,230);tree(1966,24,58,34,30,'leaf',28,220)
# =============================================== pavement life
def cart(x,y,sign,body_,roof,roof2,items):
    for a in(-20,20): g.obj();g.sdf((x+a-9,x+a+9,y,y+12,0,18),[(torus((x+a,y+9,8.4),7,1.5,1),'black',1),(ell((x+a,y+9,8.4),(2,1.6,2)),'metal',2)]+[(cap((x+a+np.cos(t)*6,y+9,8.4+np.sin(t)*6),(x+a-np.cos(t)*6,y+9,8.4-np.sin(t)*6),.5),'metal',1) for t in(0,pi/3,2*pi/3)])
    g.obj();g.cube(x-31,y-10,12,62,18,17,wood(body_,'x',.3),wood('oak','x',.5));g.obj(0);g.front(x-28,x+28,14,27,y+8.05,lambda X,V,lx,lv,w,h,w3=None:(full(X,body_),.3+np.where((lx<2)|(lv<2)|(lx>w-3)|(lv>h-3),.6,0),0),False);letter(sign,x,20.5,y+8.3,13,'yellow',6,'ink')
    for a in(-29,29): g.obj();g.front(x+a-1,x+a+1,29,70,y+6,wood('oak','z',.4));g.front(x+a-1,x+a+1,29,70,y-9,wood('oak','z',.2))
    items(x,y);awning(x-36,x+36,68,80,y-12,y+13,roof,roof2,12);solid(x-31,x+31,y-10,y+8,30)
def mie(x,y):
    g.obj();g.cube(x-26,y-8,29,24,13,14,('blue',.7),('blue',1.1));g.obj(0);g.front(x-24,x-4,30.5,41.5,y+5.1,lambda X,V,lx,lv,w,h,w3=None:(np.where(np.hypot(np.mod(lx,13)-6.5,lv-7)<5.4,R('yellow'),R('walnut')),np.where(np.hypot(np.mod(lx,13)-6.5,lv-7)<5.4,.2+.8*S(lx*1.7+lv*2.1),-1.6),0),False)
    g.obj();g.sdf((x+2,x+28,y-10,y+10,29,42),[(sub(ell((x+15,y,35),(11,8.4,6)),ell((x+15,y,37.5),(10,7.6,6))),'black',2),(sub(ell((x+15,y,34.4),(8.8,6.6,3)),lambda P:P[2]-35.2),lambda X,V,lx,lv,w,h,w3:(np.where(h2(np.floor(w3[0]/1.5),np.floor(w3[1]/1.5),4)>.72,R('maroon'),np.where(h2(np.floor(w3[0]/1.5),np.floor(w3[1]/1.5),9)>.8,R('leaf'),R('orange'))),.3+.6*S(w3[0]*2+w3[1]*3),0),1)]);g.gr=STRG;g.ball(x,y+4-62,2.4,'glow',6,y+5,1.);g.gr=0
def kel(x,y):
    for i in range(3):
        for j in range(5-i): a=x-22+j*9.6+i*4.8;zz=33+i*7;g.obj();g.sdf((a-6,a+6,y-7,y+7,zz-6,zz+8),[(ell((a,y,zz),(5.2,4.6,5)),('leaf',.5-.2*((i+j)%2)),1.5),(cyl((a,y,zz+3.4),2.6,1.8,.4,.8),('cream',.5),2)])
    g.obj();g.sdf((x+22,x+30,y-4,y+5,29,44),[(cyl((x+26,y,29),2.6,9,.5,.8,3),lambda X,V,lx,lv,w,h,w3:(np.where(w3[2]<35,R('white'),R('blue')),.5,0),2),(cap((x+26,y,36),(x+28,y,44),.6),'pink',2)]);g.gr=STRG;g.ball(x+8,y+4-62,2.4,'glow',6,y+5,1.);g.gr=0
cart(662,F+38,'MIE ACEH','maroon','yellow','maroon',mie);cart(1216,F+42,'KELAPA MUDA','leaf','leaf','white',kel)
for x,c in((628,'blue'),(606,'maroon')): stool(x,F+44,c)
for x,c in((306,'leaf'),(1010,'blue'),(1376,'leaf'),(1792,'blue')): g.obj();g.sdf((x-8,x+8,96,112,0,24),[(cyl((x,104,0),5.6,18,1,.85,6.6),(c,0),1.5),(cyl((x,104,18),7.2,2.6,1,.85),(c,.4),1.5)]);solid(x-5,x+5,99,109,20)
for x in(330,1632): pot(x,F+26,0,9,12,'terra','zig');bush(x,F+26,12,16,30,4,'leaf',1.1,80+x,3.5,.7)
def planter(x,y,sd): g.obj();g.cube(x-20,y-5,0,40,10,9,('white',.1),('walnut',-1));[shrub(x-13+i*13,y+2,8,7,'leaf',sd+i,34,(('pink','white','yellow')[i%3],8,2.1,'rose'),4,7) for i in range(3)];solid(x-20,x+20,y-5,y+5,14)
for i,x in enumerate((262,770,884,1452,1564,1772)): planter(x,SW0+10,800+i*7)
# street lamps with banners, poles and wires
LX=(206,590,844,1022,1394,1806)
for i,x in enumerate(LX):
    yy=SW1-10;g.obj();g.sdf((x-26,x+26,yy-5,yy+14,0,142),[(cap((x,yy,0),(x,yy,132),2.,1.4),('teal',-.9),1.5),(cyl((x,yy,0),4,10,1,.9),('teal',-.9),1.5),(cap((x,yy,132),(x-16,yy+3,137),1.2),('teal',-.9),1.5),(cap((x,yy,132),(x+16,yy+3,137),1.2),('teal',-.9),1.5)]);g.gr=LAMPH
    for s in(-1,1): g.obj();g.sdf((x+s*18-9,x+s*18+9,yy-4,yy+12,126,140),[(ell((x+s*18,yy+4,133),(7,5,3)),lambda X,V,lx,lv,w,h,w3:(np.where(w3[2]<133.5,R('glow'),R('metal')),np.where(w3[2]<133.5,.9,.2),np.where(w3[2]<133.5,1.,0)),1.5)])
    g.gr=0;g.obj();c=('maroon','teal','plum')[i%3];g.front(x+2.4,x+17,82,118,yy+.5,lambda X,V,lx,lv,w,h,w3=None:(np.where(np.hypot(lx-w/2,(lv-h*.56)*.8)<9,R('gold'),R(c)),.2+.5*S(lx*.25)-np.where(np.hypot(lx-w/2,(lv-h*.56)*.8)<6,.9,0),0));solid(x-2,x+2,yy-2,yy+2,136)
PX=(78,578,1176,1633)
for x in PX:
    yy=SW0+4;g.obj();g.paint(x-4,x+4,yy-226,yy,lambda X,V:(np.abs(X-x)<2.4-.004*(yy-V),'metal',3.6-.7*(X-x)+.7*(vn(X*.9,V*.2,4)-.5)),yy,n=(0,1,0));solid(x-2,x+2,yy-2,yy+2,96)
    for z in(212,202): g.obj();g.front(x-17,x+17,z,z+3,yy+.5,wood('walnut','x',.4));[g.ball(x+a,yy-z-5,1.7,'white',4.6,yy+1,sq=1.3) for a in(-14,-5,5,14)]
def wire2(x0,x1,z,sag):
    k=g.K;X=np.arange(int(max(-20,x0)*k),int(min(W+20,x1)*k));u=(X/k-x0)/(x1-x0);zz=z-sag*4*u*(1-u);g.put(X,((SW0+4-zz)*k).astype(int),zz,(0,1,0),R('ink'),1.8)
g.obj(0)
for a,b in zip((-400,)+PX,PX+(2140,)):
    for j,(dx,z) in enumerate(((-14,217),(-5,217),(5,207),(14,207))): wire2(a+dx,b+dx,z,13+j*1.4)
# =============================================== near side
for i in range(170): tuft(rs.uniform(-10,W+10),rs.uniform(KB1+6,D+4),6,rs.uniform(6,11),'grass',2000+i)
for i in range(40): shrub(i*51+rs.uniform(-10,10),D+6+rs.uniform(-3,4),rs.uniform(14,23),rs.uniform(8,12),'leaf' if i%3 else 'sage',2300+i,56,((('white',9,2.1,'yellow'),('pink',9,2.2,'rose'),('yellow',9,2.,'gold'),None)[i%4]),4.6)
for i in range(110): g.obj(0);x=rs.uniform(0,W);y=rs.uniform(92,RD1);g.leaf(x,y,rs.uniform(0,6.3),2.6,1.1,('grass','terra','gold')[i%3],3.4+rs.uniform(-.5,.8),y+.2,0,False)
# counters and displays that stand in front of the shop windows
MORE=[[106,60,190,77],[212,60,312,77],[345,60,375,87],[536,60,568,84],[608,60,692,76],[714,60,824,76],[838,76,856,90],[1004,76,1022,90],[1040,60,1076,70],[1122,60,1158,70],[1460,60,1496,74],[1516,60,1612,79],[1656,60,1700,77],[1728,60,1772,77],[322,86,338,96],[1624,86,1640,96],[74,112,82,120],[574,112,582,120],[1172,112,1180,120],[1629,112,1637,120],[0,104,76,112],[1932,104,2000,112]]
if __name__=='__main__':
    from PIL import Image
    g.outline();c,a=g.color();im=Image.fromarray(c);w=im.width//3
    for i in range(3): im.crop((i*w,0,i*w+w,im.height)).save(f'../out/main_{i}.png')
