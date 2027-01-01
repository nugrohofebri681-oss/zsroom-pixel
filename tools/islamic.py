"""Islamic Center: the great mosque and its courtyard (an adaptation: one large dome, eight small ones; the rest is imagined)."""
import numpy as np,ast
from core import *
import core,props
from props import *
W,D=1600,340;OX,OY=20,292;NAME='islamic'
g=G(1640,644,OX,OY);use(g);WIN_,LAMPH,SIGN,STRG,BULB=2,3,4,1,7
F=18;Hhi=np.zeros((D+40,W+40));Hlo=np.zeros((D+40,W+40))
SW0,SW1,GT1,RD1,KB1=158,194,202,300,308
exec(open('_townfn.py').read());exec(open('_masfn.py').read())
SOL=[];_solid=solid
def solid(*a): SOL.append(a);_solid(*a)
_s=open('mainst.py').read()
for n in ast.parse(_s).body:
    if isinstance(n,ast.FunctionDef) and n.name not in('solid','sh'): exec(ast.get_source_segment(_s,n))
cut=lambda a,b:_s[_s.index(a):_s.index(b)]
rs=np.random.RandomState(33);C=800
# =============================================== ground
g.obj(0);g.top(-20,W+20,-46,D+14,0,grass,False)
g.top(300,1300,-30,SW0,.12,marmer,False)
for a,b in((296,304),(1296,1304)): g.top(a,b,-30,SW0,.3,('teal',-.9),False)
for a in((60,240),(1360,1540)): g.top(*a,104,SW0,.12,lambda X,Y,lx,lv,w,h,w3=None:conblock(X,Y,lx,lv,w,h,rn='paving',d=-.8),False)
g.top(240,300,118,SW0,.12,lambda X,Y,lx,lv,w,h,w3=None:conblock(X,Y,lx,lv,w,h,rn='paving',d=-.8),False);g.top(1300,1360,118,SW0,.12,lambda X,Y,lx,lv,w,h,w3=None:conblock(X,Y,lx,lv,w,h,rn='paving',d=-.8),False)
g.top(-20,W+20,SW0,SW1,.2,pave,False);g.top(-20,W+20,SW1-9,SW1-4,.3,guide,False)
g.top(-20,W+20,SW1,GT1-2,.1,slab,False);g.obj(2);g.front(-20,W+20,0,2,GT1,kerb,False);g.top(-20,W+20,GT1-3,GT1,2,kerb,False)
g.obj(0);g.top(-20,W+20,GT1,RD1,0,road2,False);g.obj(2);g.top(-20,W+20,RD1+2,RD1+5,2,kerb,False);g.front(-20,W+20,0,2,RD1+5.01,kerb,False)
# zebra crossing in front of the pool
g.obj(0)
for i in range(7): g.top(C-46+i*14,C-38+i*14,GT1+6,RD1-6,.1,('white',-1.),False)
# =============================================== sky, far trees
g.gr=GLASS;g.obj(0);g.paint(-20,W+20,-OY,-30,lambda X,V:(V<-30,'blue',4.,0,(0,1,0)),-60);g.gr=9
ridge(96,24,.006,'lilac',3.2,-59,41);ridge(78,20,.011,'teal',2.9,-58,47)
for i in range(60):
    x=-15+i*28+rs.uniform(-8,8);leaves(x,-rs.uniform(44,74),27,24,-46+i*.01,'leaf' if i%3 else 'sage',56,7,2.5,2.2+.3*(i%2),6200+i)
for i in range(60):
    x=-25+i*28+rs.uniform(-8,8);leaves(x,-rs.uniform(8,26),26,21,-44+i*.01,'leaf' if i%4 else 'grass',54,7,2.5,2.8+.3*(i%2),6400+i)
g.obj(0);g.paint(-20,W+20,-50,0,lambda X,V:(V>-44,'leaf',1.1+.9*vn(X*.14,V*.14,8)),-49);g.gr=0
# =============================================== the mosque, from back to front
g.gr=LAMPH
# back pair of small domes, then the drum and the great dome
for s in(-1,1): g.obj();g.front(C+s*150-32,C+s*150+32,86,146,-24,dind('cream',.0,7,.24,60));kubah(C+s*150,146,31,46,-24,'teal',.30)
g.obj();g.front(C-104,C+104,90,134,-16,dind('cream',.1,8,.28,60))
def drum(X,V,lx,lv,w,h,w3=None):
    u=(lx-w/2)/(w/2);a=np.arcsin(np.clip(u,-1,1));z=lv/h;q=np.abs(np.mod(a*11/pi+.5,1)-.5);o=(q<.26)&(z>.18)&(z<.80-.9*np.maximum(0,q-.06));r=np.where(o,R('gold'),R('cream'));r=np.where(z>.9,R('gold'),r);return r,np.where(o,.5,.25-1.1*u*.6),np.where(o,.62,.30)
g.obj();g.front(C-92,C+92,134,154,-14,drum);kubah(C,152,90,106,-14,'teal',.36,n=13,tip=.8)
# upper storey with a row of arched windows
g.obj();g.front(C-226,C+226,84,112,-4,dind('cream',.2,7,.30,50))
for i in range(-7,8):
    if abs(i)>2: jend(C+i*28,13,17,-4,86,'gold',.55,'gold',4.)
for s in(-1,1):
    for dx,r,h,zb in((92,27,38,112),(196,27,38,112)): g.obj();g.front(C+s*dx-r-2,C+s*dx+r+2,zb-2,zb+6,-3,dind('gold',-.2,None,.3));kubah(C+s*dx,zb+6,r,h,-3,'teal',.32)
# main body: an arcade either side of the portal
g.obj();g.front(C-360,C+360,0,86,F-4,dind('cream',.25,9,.34,40));g.obj();g.front(C-364,C+364,86,91,F-3,('white',.3));solid(C-360,C+360,-28,F,86)
for i in range(-20,21):
    g.obj(2);x=C+i*17.6;g.paint(x-7,x+7,F-3-103,F-3-90,lambda X,V:((np.abs(X-x)<6.4*np.clip((F-3-V-91)/11*-1+1,0,1)**.55),'white',4.2-.5*(X>x),.16),F-2.9)
for s in(-1,1): g.obj();g.front(C+s*330-27,C+s*330+27,90,98,F-4,dind('cream',.1,5,.3,60));kubah(C+s*330,98,26,37,F-4,'teal',.32)
for s in(-1,1):
    for k in range(5): jend(C+s*(108+k*54),38,64,F-4,4,'gold',.46,'gold',6.)
for s in(-1,1):
    for k in range(6): x=C+s*(81+k*54);g.obj();g.front(x-3.6,x+3.6,0,74,F-2.5,dind('white',.2,None,.34,40));g.obj();g.front(x-5,x+5,70,75,F-2,dind('gold',0,None,.3));g.front(x-5,x+5,0,5,F-2,dind('gold',-.4,None,.4))
# portal
g.obj();g.front(C-70,C+70,0,106,F+1,dind('white',.1,10,.36,50));g.obj();g.front(C-73,C+73,106,111,F+2,('gold',.2));solid(C-70,C+70,0,F+2,106)
for s in(-1,1): g.obj();g.front(C+s*62-7,C+s*62+7,0,118,F+3,dind('cream',.3,6,.34,50));kubah(C+s*62,118,8,14,F+3,'gold',.3,n=5)
sh=lengk(C,84,90);g.obj();g.paint(C-50,C+50,F+1-98,F+1,lambda X,V:(sh(X,F+1-V,4),'teal',3.2+np.where((np.mod(np.arctan2(F+1-V-44,X-C)*9,1)<.5),.7,-.3),.28),F+1.3,n=(0,1,0));g.paint(C-46,C+46,F+1-94,F+1,lambda X,V:(sh(X,F+1-V,1),'gold',4.4-np.where(sh(X,F+1-V,0),1.4,0),.3),F+1.4,n=(0,1,0))
def dalam(X,V):   # looking in through the open door
    z=F+1-V;u=(X-C)/42;m=sh(X,z,0);fl=z<15;r=np.where(fl,R('leaf'),R('cream'));t=np.where(fl,2.6-.5*(np.abs(np.mod((X-C)/(1-z*.03),9)-4.5)<.7),3.5-.9*np.abs(u));e=np.full(X.shape,.44);p=(np.abs(np.abs(X-C)-24)<2.6)&(z>=15)&(z<56);r=np.where(p,R('white'),r);t=np.where(p,4.2,t)
    mi=(np.abs(X-C)<10*np.clip(1-((z-38)/12)**2*(z>38),0,1)**.5)&(z>=15)&(z<50);r=np.where(mi,R('teal'),r);t=np.where(mi,2.6,t);l=(np.hypot(X-C,(z-64)*1.6)<9);r=np.where(l,R('glow'),r);t=np.where(l,5.6,t);e=np.where(l,.9,e);return m,r,t,e
g.obj(2);g.gr=WIN_;g.paint(C-42,C+42,F+1-92,F+1,dalam,F+1.6,n=(0,1,0));g.gr=LAMPH
g.obj(0);g.front(C-56,C+56,96,105,F+1.5,dind('leaf',-.9,None,.3),False);g.gr=SIGN;letter('ISLAMIC CENTER',C,100.5,F+2,10.5,'yellow',6,None,.7);g.gr=LAMPH
# the two towers
def menara(x,Y):
    for w,z0,z1 in((21,0,66),(17,70,142),(13.5,148,196)):
        g.obj();g.front(x-w,x+w,z0,z1,Y,dind('cream',.25,7,.34 if z0==0 else .26,70));solid(x-w,x+w,Y-20,Y,196) if z0==0 else None
        for d in(-1,1): g.front(x+d*(w-2)-1.4,x+d*(w-2)+1.4,z0,z1-7,Y+.3,dind('gold',.1,None,.3,80),False)
        jend(x,w*.9,(z1-z0)*.52,Y+.2,z0+(z1-z0)*.18,'gold',.55,'gold',4.4)
    for z,w in((66,25),(142,21),(196,17.5)):
        g.obj();g.front(x-w,x+w,z,z+3,Y+2,dind('gold',.1,None,.5));g.obj(0)
        for k in np.arange(-w+1.5,w,3.4): g.front(x+k,x+k+1.,z+3,z+9,Y+2,('white',.5),False)
        g.front(x-w,x+w,z+9,z+10.4,Y+2.2,('gold',.3),False)
    g.obj();g.front(x-9,x+9,199,212,Y,dind('white',.2,None,.4,60));kubah(x,212,12,22,Y,'teal',.36,n=6)
menara(C-402,30);menara(C+402,30)
g.gr=0
# side gardens with hedges and palms
for i,(x,y,h,l) in enumerate(((60,60,112,14),(168,44,128,-12),(262,66,116,10),(1340,66,118,-12),(1436,46,130,12),(1548,62,112,-14))): palm(x,y,h,l,i+3,1.05)
for s in(0,1):
    for i in range(9): x=(56+i*23) if s==0 else 1352+i*23;shrub(x,92,13,13,'leaf',6600+i+s*50,70,(('white',9,2.2,'yellow'),None,('pink',9,2.3,'rose'))[i%3])
# keep the floodlights gentle: colour first, glare last
_m=g.sp==LAMPH;g.em[_m]*=.50;_m=g.sp==WIN_;g.em[_m]*=.62
# =============================================== reflecting pool
PX0,PX1,PY0,PY1=596,1004,72,142
g.obj();g.cube(PX0-7,PY0-5,0,PX1-PX0+14,5,6,('white',.1),('white',.6));g.cube(PX0-7,PY0,0,7,PY1-PY0,6,('white',-.2),('white',.5));g.cube(PX1,PY0,0,7,PY1-PY0,6,('white',-.2),('white',.5))
KOLAM=np.zeros((g.H,g.W),bool)
def cermin():
    k=K;y0,y1=int((PY0+OY)*k),int((PY1+OY)*k);x0,x1=int((PX0+OX)*k),int((PX1+OX)*k);X=np.arange(x0,x1);rows=[]
    for y in range(y0,y1):
        z=(y-y0)/k;src=int((F-z*3.95+OY)*k);src=max(2,src);sx=np.clip(X+(1.4*S(y*.9)+1.1*S(y*.37+2)).astype(int) if hasattr(1.4*S(y*.9),'astype') else X+int(round(float(1.4*np.sin(y*.9)+1.1*np.sin(y*.37+2)))),0,g.W-1);rows.append((y,g.rid[src,sx].copy(),g.t[src,sx].copy(),g.em[src,sx].copy(),g.sp[src,sx].copy()))
    for y,r,t,e,s in rows:
        sk=(s==10)|(s==9);r=np.where(sk,R('blue'),r);t=np.where(sk,2.9+.6*(y-y0)/(y1-y0),t-.55)+.35*((y//2)%3==0)-.12;s=np.where(sk,0,s)
        g.rid[y,x0:x1]=r;g.t[y,x0:x1]=t;g.em[y,x0:x1]=np.where(sk,0,e*1.15);g.sp[y,x0:x1]=s;g.Z[y,x0:x1]=.1;g.N[y,x0:x1]=(0,0,1);g.oid[y,x0:x1]=99999;g.ol[y,x0:x1]=0;KOLAM[y,x0:x1]=True
cermin()
ZP=g.Z.copy()
g.obj();g.cube(PX0-9,PY1,0,PX1-PX0+18,8,7,lambda X,V,lx,lv,w,h,w3=None:(np.where((np.abs(np.mod(lx/K,16)-8)+np.abs(lv/K-3.5)*1.6)<4.2,R('teal'),R('white')),0*X-.1,0),('white',.7));solid(PX0-9,PX1+9,PY0-6,PY1+8,7)
# fountain bowl, lit from inside the basin
g.gr=LAMPH;g.obj();g.sdf((C-30,C+30,88,122,0,34),[(cyl((C,106,0),22,5,1,.7),('white',.2,.10),1.5),(cyl((C,106,5),4,12,.8,.8),('white',.1,.09),1.5),(cyl((C,106,16),13,3,1.,.7),('white',.4,.12),1.5),(cyl((C,106,19),2.6,8,.8,.8),('gold',.1,.4),1.5),(ell((C,106,28),(3.2,2.8,3.2)),('gold',.4,.5),1.5)]);g.gr=0
# pots along the pool, lanterns on the rim
for x in(PX0-26,PX1+26):
    for y in(84,136): pot(x,y,0,8,11,'teal','zig');bush(x,y,11,15,26,4.6,'leaf',1.1,int(x+y),3.4,.8);solid(x-8,x+8,y-6,y+6,30)
def lentera(x,y,z=0):
    g.obj();g.cube(x-4,y-3,z,8,6,2,('gold',0));g.obj();g.cube(x-4,y-3,z+12,8,6,2,('gold',.2));g.ball(x,y-z-15.5,2.2,'gold',5,y+3);o=g.gr;g.gr=LAMPH;g.obj(0);g.front(x-3,x+3,z+2,z+12,y+3,('glow',-.3,.9) if 0 else (lambda X,V,lx,lv,w,h,w3=None:(R('glow')+0*X,-.5+.8*(np.abs(lx-w/2)<2),.9)),False);g.gr=o
    for d in(-3.6,2.8): g.front(x+d,x+d+.9,z+2,z+12,y+3.2,('gold',0),False)
for x in(PX0-3,PX0+96,PX1-96,PX1+3): lentera(x,PY1+4,7)
# =============================================== left: wudu taps and sandal rack; right: prayer times and infaq
def wudu(x0,x1,y):
    g.obj();g.cube(x0,y-8,0,x1-x0,8,40,lambda X,V,lx,lv,w,h,w3=None:(lambda st,ed,inn:(np.where(inn,R('gold'),np.where(st,R('teal'),R('white'))),.1-np.where(ed,.8,0)-np.where((lx%16==0)|(lv%16==0),.35,0),0))(*bintang8(lx,lv,32)),('white',.5));solid(x0,x1,y-8,y,40)
    g.obj();g.top(x0-2,x1+2,y,y+16,.5,('metal',-.9),True);n=int((x1-x0)/22)
    for i in range(n):
        x=x0+(i+.5)*(x1-x0)/n;g.obj();g.cube(x-2,y,22,4,5,3,('metal',.9));g.cube(x-1,y+4,17,2,2,6,('metal',.5));g.obj();g.cube(x-7,y+8,0,14,8,7,('teal',.1),('white',.5))
    solid(x0,x1,y,y+14,8);g.obj();g.front(x0+14,x1-14,44,56,y-3,('leaf',-.3));solid(x0,x1,y-8,y-6,56);g.gr=SIGN;letter('TEMPAT WUDU',(x0+x1)/2,50,y-2.8,9,'yellow',6,None,.5);g.gr=0
wudu(452,560,62)
g.obj();g.cube(606,32,0,66,12,30,wood('walnut','x',.1),wood('oak','x',.6));g.front(609,669,3,27,44.2,('black',.2),False);g.front(609,669,14,16,44.4,wood('oak','x',.4),False);solid(606,672,32,44,30)
for i in range(7):
    for z in(3.5,16.5): c=('maroon','teal','walnut','pink','navy','oak')[(i*3+int(z))%6];g.obj(0);[g.paint(613+i*8+d-1.5,613+i*8+d+1.5,44-z-4,44-z,lambda X,V:(np.hypot((X-613-i*8-d)/1.5,(V-44+z+2)/2.2)<1,c,4.1),44.6) for d in(0,3.2)]
g.obj();g.front(626,652,34,44,40,('leaf',-.3));letter('SANDAL',639,39,40.3,7.4,'white',5.6,None,0)
def jadwal(x,y):
    for a in(-24,22): g.obj();g.front(x+a,x+a+2.4,0,66,y,('metal',.3))
    g.obj();g.front(x-30,x+30,22,70,y+.6,('teal',.2));g.obj(0);g.front(x-28,x+28,24,60,y+.8,('black',-.4),False);letter('JADWAL SALAT',x,65,y+1,7.6,'yellow',6);g.gr=SIGN
    for i,(a,b) in enumerate((('SUBUH','05.10'),('ZUHUR','12.35'),('ASAR','15.50'),('MAGRIB','18.35'),('ISYA','19.45'))): letter(a,x-12,55.5-i*6.8,y+1,6.4,'leaf',6,None,.7);letter(b,x+15,55.5-i*6.8,y+1,6.4,'orange',5.6,None,.7)
    g.gr=0;solid(x-30,x+30,y-1,y+1,70,22)
jadwal(1000,50)
bench(1092,58,54,'walnut');bench(1166,58,54,'walnut')
# =============================================== evening stalls on both wings
def bandrek(x,y):
    g.obj();g.cube(x-29,y-9,29,58,16,2,('oak',.3),('oak',.7))
    g.obj();g.sdf((x-24,x-4,y-8,y+8,31,52),[(cyl((x-14,y,31),8.5,13,1,.8),('metal',.3),2),(cyl((x-14,y,44),7,2.2,1,.8),('metal',.8),1.5),(ell((x-14,y,48),(1.8,1.6,1.6)),('black',.4),1)])
    for i in range(4): cup(x+2+i*7,y-3+(i%2)*6,31)
    for i in range(3): jar_(x+4+i*8,y-6,('orange','gold','terra')[i])
def jar_(x,y,c): g.obj();g.sdf((x-4,x+4,y-4,y+4,31,44),[(cyl((x,y,31),3,7,.6,.8),(c,.4),1.5),(cyl((x,y,38),3.2,2,.6,.8),('maroon',.3),1)])
cart(150,112,'BANDREK','walnut','teal','cream',bandrek)
def kacang(x,y):
    g.obj();g.cube(x-29,y-9,29,58,16,2,('oak',.3),('oak',.7))
    for c,d in(('oak',-18),('yellow',0),('terra',18)):
        g.obj();g.cube(x+d-8,y-7,31,15,12,3,('metal',.3),('metal',.7))
        for i in range(11): g.obj(3);g.ball(x+d-6+(i%4)*4,y-5-34-(i//4)*1.5+(i//4)*3.4,2.1,c,4.,y-4+(i//4)*3+.2)
cart(1450,112,'KACANG · JAGUNG','walnut','maroon','cream',kacang)
for x,y in((76,136),(244,138),(1352,138),(1520,136)): table(x,y);stool(x-32,y,'maroon' if x<800 else 'teal');stool(x+32,y,'maroon' if x<800 else 'teal')
# =============================================== strings of lights between the towers and the garden poles
for x in(304,1296): post(x,120,104);g.gr=LAMPH;g.obj(0);g.ball(x,120-106,3.4,'glow',6,121,1.);g.gr=0
def rangkai(x0,y0,z0,x1,y1,z1,sag,n):
    o=g.gr;P=lambda u:(x0+(x1-x0)*u,(y0+(y1-y0)*u)-(z0+(z1-z0)*u)+sag*4*u*(1-u),y0+(y1-y0)*u)
    for i in range(n*2): a,b=P(i/n/2),P((i+1)/n/2);g.obj(0);g.line(a[:2],b[:2],.55,'black',2.6,a[2]+.1)
    g.gr=BULB
    for i in range(1,n): a=P(i/n);g.ball(a[0],a[1]+2.2,1.7,'glow',6,a[2]+.4,.95)
    g.gr=o
rangkai(304,121,104,398,31,142,16,11);rangkai(1296,121,104,1202,31,142,16,11);rangkai(60,62,96,304,121,104,20,20);rangkai(1548,64,96,1296,121,104,20,20)
# =============================================== street furniture
signpost(1560,SW0-10,(('GAMPONG',14),('rumah · kota',10)),70)
g.obj();g.cube(330,128,0,110,10,24,('white',.1),('white',.5));g.obj(0);g.front(334,436,3,21,138.2,('leaf',-.4),False);g.gr=SIGN;letter('MASJID AGUNG',385,15.5,138.5,8.4,'yellow',6,None,.6);letter('LHOKSEUMAWE',385,7.,138.5,7.2,'white',6,None,.5);g.gr=0;solid(330,440,128,138,24)
for i in range(6): shrub(340+i*18,126,10,8,'leaf',6900+i,44,(('white',8,2.,'yellow'),('pink',8,2.1,'rose'))[i%2],4,0)
for x,c in((318,'leaf'),(1262,'leaf')): g.obj();g.sdf((x-8,x+8,134,150,0,24),[(cyl((x,142,0),5.6,18,1,.85,6.6),(c,0),1.5),(cyl((x,142,18),7.2,2.6,1,.85),(c,.4),1.5)]);solid(x-5,x+5,137,147,20)
exec(cut("LX=(","PX=(").replace("LX=(206,590,844,1022,1394,1806)","LX=(250,436,546,1054,1222,1350)"))
for i in range(120): tuft(rs.uniform(-10,W+10),rs.uniform(KB1+6,D+4),6,rs.uniform(6,11),'grass',7200+i)
for i in range(32): shrub(i*51+rs.uniform(-10,10),D+6+rs.uniform(-3,4),rs.uniform(14,23),rs.uniform(8,12),'leaf' if i%3 else 'sage',7300+i,56,((('white',9,2.1,'yellow'),('pink',9,2.2,'rose'),('yellow',9,2.,'gold'),None)[i%4]),4.6)
KOLAM&=(g.oid==99999);MINY=21;MORE=[[0,0,1600,20]]
if __name__=='__main__':
    from PIL import Image
    g.outline();c,a=g.color();im=Image.fromarray(c);im.save('../out/isl.png')
    c2=c*.16*np.array([.7,.8,1.3]);L=np.isin(g.sp,(1,2,3,4,7));e=np.clip(g.em,0,1)[...,None]*L[...,None];al=(c/255.)**2.2;o=(c2/255.)**2.2+al*(1.2+al*2.2)*1.9*e;Image.fromarray((np.clip(o/(1+o*.35),0,1)**(1/2.2)*255).astype(np.uint8)).save('../out/isl_n.png')
