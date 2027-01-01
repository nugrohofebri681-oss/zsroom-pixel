"""Inside D'Mentai: a long black and orange kitchen, a wide counter and a proper dining room."""
import numpy as np
from core import *
import core,props
from props import *
W,D,WH=780,310,122;OX,OY=20,134;NAME='mentai'
g=G(820,460,OX,OY);use(g);LANT,SGN=3,5
Hhi=np.zeros((D+40,W+40));Hlo=Hhi.copy();F=0
exec(open('_townfn.py').read());exec(open('_shopfn.py').read())
SOL=[];solid=lambda *a:SOL.append(a)
def wallm(X,V,lx,lv,w,h,w3=None):
    z=V/K;a=X+((V//14)%2)*14;r=full(X,'black');t=.15+(h2(a//28,V//14,4)-.5)*.5-np.where((a%28==0)|(V%14==0),1.1,0)+np.where((a%28==1)|(V%14==13),.45,0)   # glazed black tiles
    u=(z>82);r=np.where(u,R('cream'),r);t=np.where(u,-.9+.3*(vn(X*.03,V*.04,5)-.5)+np.where((X+V)%2==0,.05,-.05),t);r,t=mix(r,t,(z>79)&(z<82.5),'orange',.3);r,t=mix(r,t,(z>115),'walnut',.2);return r,t,0
def fl(X,Y,lx,lv,w,h,w3=None):
    s=44;a=np.mod(X,s);b=np.mod(Y,s);i=X//s;j=Y//s;t=-1.2+(h2(i,j,8)-.5)*.35+.3*(vn(X*.04,Y*.06,9)-.5)+.15*(h2(X,Y,3)-.5);r=full(X,'white');t=np.where((a==0)|(b==0),-2.5,t)+np.where((a==1)|(b==1),.3,0);d=(np.minimum(a,s-a)+np.minimum(b,s-b))<8;r,t=mix(r,t,d,'black',.5);kit=Y<84*K;k2=(X//18+Y//18)%2;r=np.where(kit,np.where(k2==0,R('metal'),R('black')),r);t=np.where(kit,np.where(k2==0,-.9,.3)-np.where((X%18==0)|(Y%18==0),.7,0),t);return r,t,0
g.obj(0);g.front(0,W,0,WH,0,wallm,False);g.top(0,W,0,D,0,fl,False);g.obj(2);g.cube(0,0,117,W,6,5,('walnut',.1),('oak',.4))
# ------------------------------------------------ signs over the kitchen
g.gr=SGN;board(78,222,82,113);letter("D'mentai",152,101,2,30,'orange',5.2,None,.75,OB);letter('— Dimsum & Gyoza —',150,87,2,11,'white',6,None,.5)
for i in range(3): g.line((92+i*2.6,2-99-i*1.2),(90+i*2.6,2-105-i*1.2),.8,'orange',5,2.2)
for i,(s,cs) in enumerate((('MENTAI',('orange','orange')),('CHEESE',('gold','gold')),('MIX',('orange','gold')))):
    x=240+i*66;board(x,x+62,82,113);letter(s,x+31,107,2,12,'white',6,None,.5);g.obj();g.front(x+10,x+52,85.5,88,2.6,('metal',.2));g.obj(3)
    for j in range(4):
        for k in range(2): g.ball(x+15+j*9.4+k*2,2-94+k*4,4,cs[(j+k)%2],4.5,2.8+k*.2,.15,sq=1.15)
        g.line((x+13+j*9.4,2-96),(x+19+j*9.4,2-95),.7,'leaf',2.5,3.2)
g.gr=0
# ------------------------------------------------ kitchen line
g.obj();g.cube(30,2,0,40,24,92,('metal',.1),('metal',.6));g.front(32,68,4,54,26.1,('metal',.4));g.front(32,68,57,89,26.1,('metal',.4));g.front(35,37,30,50,26.5,('black',.3),False);g.front(35,37,60,74,26.5,('black',.3),False);g.front(46,60,64,80,26.4,('white',.3));[g.front(48,58,67+i*3,68+i*3,26.6,('black',-.4),False) for i in range(4)];g.obj(3);g.ball(53,26-81,1.6,'orange',4.6,27);solid(30,70,0,26,92)
cabinet(76,2,44,36,'black',.3);steamer(88,12,36,4,9.5,8);steamer(109,13,36,3,9.5,8)
stove(126,2,86,34,2);steamer(148,13,37,3,12,8.5);steamer(190,13,37,2,12,8.5)
g.obj();g.cube(122,0,72,94,18,8,('metal',-.2),('metal',.3));g.front(126,212,73,75,18.1,('black',-.3),False)   # cooker hood
cabinet(218,2,66,35,'black',.3,3);g.obj(0);g.top(226,262,6,18,35.3,lambda X,Y,lx,lv,w,h,w3=None:(full(X,'metal'),-.9+.8*(lv/h)-np.where((lx<3)|(lv<3),1.1,0),0),False);g.obj(2);g.line((244,8-36),(244,8-50),1.5,'metal',4.6,8);g.line((244,8-50),(244,14-50),1.5,'metal',5,9)
for i,c in enumerate(('oak','metal','black','metal','oak')): g.line((268+i*2.4,12-36),(266+i*3.4,12-52),1.1,c,4.2,12+i*.1)
g.obj();g.sdf((262,284,6,18,35,46),[(cyl((273,12,35),5,9,.8,.8),('metal',.4),1.5)])
stove(290,2,44,34,1);g.obj();g.sdf((296,328,2,26,34,50),[(sub(cyl((312,13,36),11,8,1,.8),cyl((312,13,39),9.6,8,.6,.8)),('black',.6),1.5),(ell((312,13,41),(9.4,7.4,1.6)),('gold',.2),1)])
g.obj();g.front(340,392,0,76,3,('walnut',-1.4),False)
for x in(339,391): g.obj();g.cube(x,2,0,2.4,20,77,('walnut',.1),('oak',.4))
for i,z in enumerate((5,24,43,62)):
    g.obj();g.cube(340,2,z-2,52,20,2,wood('oak','x',.3))
    for j in range(3):
        x=349.5+j*16.5
        if i==1: [plate(x,13,z+k*1.8) for k in range(5)]
        elif i==3: g.obj();g.sdf((x-6,x+6,6,20,z,z+14),[(cyl((x,13,z),5,11,.8,.8),(('orange','black','gold')[j],.4),1.5),(cyl((x,13,z+11),5.3,1.8,.5,.8),('oak',.4),1.5)])
        else: g.obj();g.cube(x-6,7,z,12,12,6,('black',.5),('orange',.3));g.cube(x-5,8,z+6,10,10,5,('orange',.1),('black',.6))
g.obj();g.cube(338,2,76,56,20,2,wood('oak','x',.4));solid(340,392,0,22,78);solid(70,340,0,24,40)
for x in(396,): steamer(x+14,14,0,6,12,8.5);solid(x,x+28,2,24,52)
# ------------------------------------------------ doorway to the back room, with a split curtain
g.obj();g.cube(580,0,0,64,5,92,wood('walnut','z',.2));g.obj(0);g.front(586,638,0,84,5.1,('black',-1.6),False)
for i in range(3):
    x=586+i*17.4;g.obj();g.paint(x,x+17,7-84,7-34,lambda X,V:((X>x)&(X<x+16.8),'orange',3.6+.8*S((X-x)*.55)-.012*(V+70)),7)
g.obj(3);g.paint(601,623,7-72,7-50,lambda X,V:((np.hypot(X-612,V-7+61)<9.5)&((np.hypot(X-612,V-7+61)>8)|((np.hypot(X-612,(V-7+58.5))<5)&(V<7-57))),'white',5.4),7.4)
g.obj();g.front(584,640,84,92,7,('black',.2));letter('STAF',612,88,7.3,9,'orange',5.2)
# ------------------------------------------------ counter
C0,C1=30,520
def slat(X,V,lx,lv,w,h,w3=None): return full(X,'black'),.35-np.where(lx%12<2,1.3,0)+np.where(lx%12==2,.6,0)-.3*(1-lv/h),0
g.obj();g.cube(C0,88,0,C1-C0,20,30,slat,('black',.3));g.obj(0);g.front(C0,C1,25,29.5,108.2,('orange',.2),False);g.front(C0,C1,0,3,108.2,('orange',-.6),False);g.obj(2);g.cube(C0-2,85,30,C1-C0+4,25,3.4,('walnut',.4),wood('oak','x',.6));solid(C0-2,C1+2,85,109,33)
g.obj();g.front(92,148,6,24,108.4,('orange',.2));g.front(93.5,146.5,7.5,22.5,108.5,('black',-.6),False);letter("D'mentai",120,15,108.7,14,'orange',5.2,None,.3,OB)
steamer(52,97,33.5,4,10.5,8);plantpot(80,98,'black','band',11,6.5,33.5)
g.obj();g.front(100,126,34,52,103,('orange',.2));g.front(101.5,124.5,35.5,50.5,103.1,('black',-.6),False);letter('D',113,43,103.3,17,'orange',5.3,None,.5,OB)
for i,c in enumerate(('maroon','orange','walnut')): bottle(140+i*9,101,33.5,3,10,c,'black')
till(300,98,33.5);g.obj();g.cube(324,94,33.5,10,8,10,('white',.3),('black',.5));g.obj();g.front(262,280,34,54,101,('white',.4));letter('QRIS',271,49,101.3,7,'black',1.5);g.obj(0);g.front(265,277,35.5,45,101.3,lambda X,V,lx,lv,w,h,w3=None:(np.where(h2(lx//2,lv//2,7)>.5,R('black'),R('white')),0,0),False)
g.obj();g.cube(346,90,33.5,16,14,26,('black',.5),('metal',.3));g.front(349,359,45,55,104.2,('orange',.4));g.front(349,359,37,43,104.2,('black',-1),False)
# heated display case
g.obj();g.cube(384,86,33.5,120,22,4,('black',.5),('metal',.2));g.cube(384,86,37.5,120,3,30,('metal',-.2));g.obj(0)
for i,z in enumerate((38,52)):
    g.obj();g.cube(386,89,z,116,14-i*3,1.4,('metal',.7));g.obj(3)
    for j in range(5):
        x=398+j*23;c=('orange','gold','cream','orange','gold')[(j+i*2)%5]
        g.obj();g.cube(x-9,91,z+1.4,18,11-i*3,1.4,('black',.5));g.obj(3)
        for k in range(3): g.ball(x-5.4+k*5.4,100-i*3-z-5,2.9,c,4.5,101-i*3,.12,sq=1.15)
        g.line((x-6,100-i*3-z-6.6),(x+5,100-i*3-z-6.2),.7,'leaf',2.4,101.5-i*3)
g.obj();g.cube(382,84,67,124,24,3.4,('black',.5),('metal',.5))
for x in(383,443,503): g.front(x,x+1.8,37,67,107,('metal',.9),False)
g.obj(0);g.paint(386,502,107-66,107-38,lambda X,V:((np.abs(np.mod(X+V*.6,58)-18)<3)&(h2((X*2).astype(int),(V*2).astype(int),3)>.4),'white',5.2,.12),107.2)
solid(382,506,84,109,70)
# ------------------------------------------------ right-hand wall: photos, hand wash, condiment table
board(668,760,76,113);letter('dimsum mentai',714,106,2,11,'white',6);letter('dibakar dadakan',714,97,2,9,'orange',5.4,None,.3);g.obj();g.front(692,736,79.5,82,2.6,('metal',.2));g.obj(3);[g.ball(698+i*8,2.6-86,4,('orange','gold')[i%2],4.5,3) for i in range(5)]
for x,zz,kk in((676,40,'orange'),(700,44,'gold'),(726,40,'cream')): g.obj();g.front(x-9,x+9,zz,zz+24,2,wood('oak','x',.4));g.front(x-7,x+7,zz+2,zz+22,2.2,(kk,-.2),False);g.obj(3);g.ball(x,2-zz-10,4.6,'orange' if kk!='orange' else 'black',4.3,2.6)
cabinet(664,4,96,28,'walnut',.1,4,'oak',.5);[bottle(676+i*10,14,28,3,11,c,'black') for i,c in enumerate(('maroon','orange','gold','leaf'))];g.obj();g.cube(722,8,28,16,12,9,('white',.4),('orange',.2));g.obj();g.sdf((742,758,6,20,28,46),[(cyl((750,13,28),5,13,1,.8),('metal',.6),1.5)]);solid(664,760,0,24,32)
# ------------------------------------------------ dining room
def s1(x,y,z): jarsticks(x-4,y-7,z);bottle(x+5,y-7,z,2.3,7,'maroon','black');boxfood(x-12,y+5,z);plate(x+14,y+5,z,'black')
def s2(x,y,z): jarsticks(x,y-8,z);steamer(x+1,y+4,z,1,9,7)
def s3(x,y,z): jarsticks(x+2,y-8,z);bottle(x+12,y-7,z,2.3,7,'maroon','black')
TB=((110,190,s1),(236,244,s2),(560,186,s3),(678,240,s1))
for x,y,s in TB:
    for d in(-1,1): chair(x+d*40,y,'orange','black',d)
    diner(x,y,54,34,'oak','black',s)
for x,y,r,sd in((20,128,10,1),(762,126,10,5),(22,290,12,9),(758,290,12,13)): plantpot(x,y,'black','band',sd,r)
g.obj();g.cube(8,222,0,18,16,26,('black',.5),('metal',.4));g.front(11,23,18,23,238.1,('black',-1.2),False);letter('SAMPAH',17,12,238.4,5,'orange',5);solid(8,26,222,238,28)
g.obj();g.front(440,478,0,44,178,wood('walnut','z',.3));g.front(442,476,4,42,178.2,('black',-.5),False);letter('HARI INI',459,36,178.5,8,'orange',5.3);letter('Best Seller',459,27,178.5,8,'white',6);letter('25.000',459,18.5,178.5,10,'gold',5.6);letter('gratis chili oil',459,10,178.5,6,'white',5.6);solid(438,480,174,180,44)
kopitiam_mat(348,432,D-24,D-3,'black','orange',"SELAMAT DATANG",'orange')
frontwall(344,436,'black','orange')
# ------------------------------------------------ lanterns hang in front of everything
g.gr=LANT
for x,y in((36,40),(226,34),(456,34),(540,30)): lanternh(x,y,104,'orange',.95,128)
g.gr=0
MORE=[[0,0,W,10],[0,24,70,28]]
if __name__=='__main__':
    from PIL import Image
    g.ao();g.outline();c,a=g.color();c[~a]=(18,10,22);Image.fromarray(c).save('../out/mentai.png')
