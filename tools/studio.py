"""Inside the beauty studio: bulb mirrors, cosmetics, dresses and a photo corner."""
import numpy as np
from core import *
import core,props
from props import *
W,D,WH=620,262,120;OX,OY=20,130;NAME='studio'
g=G(660,408,OX,OY);use(g);BULBS,LAMPG,SGN=2,3,5
Hhi=np.zeros((D+40,W+40));Hlo=Hhi.copy();F=0
exec(open('_townfn.py').read());exec(open('_shopfn.py').read())
SOL=[];solid=lambda *a:SOL.append(a)
def wallm(X,V,lx,lv,w,h,w3=None):
    z=V/K;r=full(X,'pink');t=.55+.2*(vn(X*.02,V*.03,5)-.5)+np.where((X+V)%2==0,.05,-.05)+np.where((X//20)%2==0,.18,0);a=np.mod(X,60)-30;b=np.mod(V+30*((X//60)%2),60)-30;q=(np.abs(a)+np.abs(b)*.8<5)&(z>44);r,t=mix(r,t,q,'white',.4);low=z<40;r=np.where(low,R('white'),r);u=np.mod(X,52);t=np.where(low,.1+np.where((u<2)|(z<5),-.5,0)+np.where((u>7)&(u<9)|(u>43)&(u<45),.35,0),t);r,t=mix(r,t,(z>=40)&(z<43),'gold',.2);r,t=mix(r,t,z>112,'white',.4);return r,t,0
def fl(X,Y,lx,lv,w,h,w3=None):
    r=full(X,'white');v=vn(X*.018+2*vn(X*.03,Y*.05,3),Y*.03,12);s=72;i=X//s;j=Y//(s//2);a=np.mod(X+(j%2)*36,s);b=np.mod(Y,s//2);t=-.95+.5*(v-.5)-np.where(np.abs(v-.52)<.006,.9,0)+(h2(i,j,4)-.5)*.15;t=np.where((a==0)|(b==0),-1.9,t)+np.where((a==1)|(b==1),.25,0);r,t=mix(r,t,(np.minimum(a,s-a)<3)&(np.minimum(b,s//2-b)<3),'rose',.1);return r,t,0
g.obj(0);g.front(0,W,0,WH,0,wallm,False);g.top(0,W,0,D,0,fl,False);g.obj(2);g.cube(0,0,115,W,6,5,('white',.2),('gold',.3))
# ------------------------------------------------ dressing tables with bulb mirrors
DX=(70,166)
for n,xc in enumerate(DX):
    g.obj();g.cube(xc-38,2,0,76,24,30,('white',.1),('white',.5));[g.front(a,b,6,25,26.1,('pink',.2)) for a,b in((xc-36,xc-14),(xc+14,xc+36))];[g.ball(x,26-16,1.4,'gold',5,26.6) for x in(xc-25,xc+25)];g.obj(0);g.front(xc-12,xc+12,0,25,26.2,('rose',-1.),False)
    g.obj();g.front(xc-27,xc+27,36,96,3,('white',.4));g.obj(0);g.front(xc-22,xc+22,41,91,3.3,lambda X,V,lx,lv,w,h,w3=None:(full(X,'blue'),.7+.6*(lv/h)+.9*(np.abs(np.mod(lx+lv*.8,70)-26)<6)+.5*(np.abs(np.mod(lx+lv*.8,70)-40)<2),.12),False);g.gr=BULBS
    for i in range(5):
        for x in(xc-24.5,xc+24.5): g.ball(x,3.6-42-i*12,1.9,'glow',6,4,1.)
    for i in range(1,4): g.ball(xc-24.5+i*12.2,3.6-93.5,1.9,'glow',6,4,1.)
    g.gr=0
    for i,c in enumerate(('maroon','gold','rose','lilac') if n==0 else ('teal','maroon','pink','gold')): bottle(xc-31+i*6.4,10+i%2*4,30,2.2,7+i%3*2,c,'gold' if i%2 else 'white')
    g.obj();g.sdf((xc+12,xc+24,8,20,30,46),[(cyl((xc+18,14,30),3.6,7,.5,.8),('pink',.4),1.5)]+[(cap((xc+18+a*.5,14,35),(xc+18+a*1.3,14+b,43),.6),('oak' if a else 'walnut',.4),2) for a,b in((-2,0),(0,.8),(2,-.3))]);g.obj();g.cube(xc+24,9,30,12,9,1.6,('black',.4),('rose',.6));[g.ball(xc+27+i*3,13-32,1.1,c,4.6,18.2) for i,c in enumerate(('pink','maroon','gold'))]
    solid(xc-38,xc+38,0,26,31)
    # salon chair
    y=48;g.obj();g.sdf((xc-14,xc+14,y-12,y+13,0,20),[(cyl((xc,y,0),9,2,.8,.8),('metal',.8),1.5),(cap((xc,y,2),(xc,y,12),1.8),('metal',.9),1.5),(box((xc,y,14.6),(10,8.4,2.6),1.6),('rose',.5),1.5)]);solid(xc-10,xc+10,y-8,y+8,17)
# ------------------------------------------------ cosmetics wall
S0,S1=226,352
g.gr=LAMPG;g.obj();g.front(S0,S1,4,98,2,('white',.3));g.gr=0
for i,z in enumerate((6,28,50,72)):
    g.obj();g.cube(S0,2,z-2,S1-S0,14-i,2,('white',.4),('gold',.3))
    if i%2==0:
        for j,x in enumerate(np.arange(S0+6,S1-3,8)): c=('maroon','rose','pink','terra','plum')[(j//2+i)%5];g.obj();g.sdf((x-3,x+3,6,14,z,z+14),[(cyl((x,10,z),2.1,5.6,.3,.85),('black',.5) if i else ('gold',.5),2),(cyl((x,10,z+5.6),1.6,2,.2,.85),'gold',2),(cyl((x,10,z+7.4),1.3,3.8,.8,.85),(c,.3),2)])
    else:
        for j,x in enumerate(np.arange(S0+8,S1-5,12)): bottle(x,9,z,3.4,9+(j%3)*3,('pink','lilac','cream','teal','rose')[(j+i)%5],('gold','white')[j%2])
for x in(S0-2,S1): g.obj();g.cube(x,1,0,3,15,99,('white',.1),('gold',.4))
g.gr=SGN;g.obj();g.cube(S0-2,1,96,S1-S0+5,14,12,('rose',.2),('gold',.4));letter('KOSMETIK',(S0+S1)/2,102,15.4,12,'white',6.2,None,.6);g.gr=0;solid(S0-2,S1+3,0,17,98)
# ------------------------------------------------ dress rack and fitting curtain
def dress(x,z,rn,Y,h):
    def f(X,V): q=(V-(Y-z-h))/h;hw=np.where(q<.3,3.6-1.2*np.abs(q-.05),2.7+6.6*np.clip(q-.3,0,1)**.9);return (np.abs(X-x)<hw)&(q>0)&(q<1),rn,3.8+1.1*S((X-x)*(1.7-.7*q)*1.2)-.4*(X>x)+.6*(np.abs(q-.3)<.03)
    g.obj();g.paint(x-12,x+12,Y-z-h,Y-z,f,Y)
for x in(372,458): g.obj();g.sdf((x-5,x+5,8,22,0,80),[(cap((x,15,1),(x,15,76),1.3),('gold',.4),1.5),(cap((x,9,1),(x,21,1),1.2),('gold',.3),1.5)])
g.obj();g.line((372,15-76),(458,15-76),1.8,'gold',4.8,15.2)
for i,c in enumerate(('maroon','pink','cream','blue','white','plum','rose')): x=383+i*11;g.line((x,15-76),(x,15-70),.8,'metal',5,15.3);dress(x,24+(i%3)*4,c,15.5+i*.05,44-(i%3)*4)
solid(370,460,8,22,76)
g.obj();g.cube(480,0,92,58,16,4,('gold',.3),('white',.5))
for i in range(6): x=482+i*9.2;g.obj();g.paint(x,x+9.4,15-92,15-2,lambda X,V:(np.abs(X-x-4.7)<4.9,'rose',3.5+1.*S((X-x)*.66)-.25*(X>x+7)),15+.1*(i%2))
solid(480,538,0,17,92)
# ------------------------------------------------ photo corner
g.gr=LAMPG;g.obj();g.front(552,612,2,106,1.5,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv>h*.62,R('lilac'),np.where(lv>h*.3,R('pink'),R('cream'))),.3+.3*(vn(X*.03,V*.03,2)-.5),.12),False);g.gr=0
for i in range(26): a=i/25*pi;x=582+np.cos(a)*28;v=1.8-58-np.sin(a)*44;flower(x,v,2.6+(i%3)*.5,('pink','white','rose')[i%3],3+i*.01,'gold',5,4.7)
letter('cantik itu',582,66,2,10,'maroon',3);letter('kamu',582,55,2,15,'maroon',3)
g.obj(0);g.top(550,614,2,62,.5,lambda X,Y,lx,lv,w,h,w3=None:(full(X,'rose'),.1+.5*(h2(X,Y,3)-.5)-np.where(np.minimum(np.minimum(lx,w-1-lx),np.minimum(lv,h-1-lv))<4,-.6,0),0),False)
def ringlight(x,y):
    g.obj();g.sdf((x-12,x+12,y-9,y+9,0,50),[(cap((x,y,46),(x,y,18),1),('black',.5),1.5)]+[(cap((x,y,20),(x+a,y+b,.6),.9),('black',.5),1.5) for a,b in((-9,4),(9,4),(0,-7))]);g.gr=BULBS;g.obj(3);g.paint(x-14,x+14,y+1-74,y+1-46,lambda X,V:(np.abs(np.hypot(X-x,V-y-1+60)-10)<2.4,'glow',6,.9),y+1);g.gr=0;g.obj();g.cube(x-3,y,55,6,1.5,10,('black',.5));solid(x-6,x+6,y-5,y+5,70)
ringlight(534,70)
# ------------------------------------------------ reception
g.obj();g.cube(404,122,0,118,20,30,lambda X,V,lx,lv,w,h,w3=None:(np.where((lx<6)|(lx>w-7)|(lv<5)|(lv>h-6),R('gold'),R('rose')),.4+.4*S(lx*.26),0),('white',.5));g.obj(2);g.cube(401,119,30,124,25,3,('gold',.2),('white',.5));solid(401,525,119,144,33)
letter('Beauty Studio',463,16,142.4,12,'white',6.2,None,.2,OB);till(500,134,33,'white');g.obj();g.cube(412,126,33,20,12,4,('pink',.3),('white',.4));pot(446,131,33,5,7,'white','band')
for i in range(7): a=i/7*2*pi;flower(446+np.cos(a)*6,133-52+np.sin(a)*4,3,('pink','white','maroon')[i%3],140+i*.1,'gold',5,4.7)
g.line((446,131-40),(446,133-50),1,'leaf',3,139)
# ------------------------------------------------ waiting sofa, table
g.obj();g.cube(40,186,0,104,26,15,('rose',.1),('pink',.5));g.cube(40,180,0,104,9,34,('rose',.3),('pink',.6));[g.cube(x,182,0,9,31,24,('rose',.2),('pink',.6)) for x in(36,139)];[g.top(51+i*44.5,93+i*44.5,190,211,15.6,('pink',.6)) for i in range(2)];solid(36,148,180,213,18)
pillow(62,196,16,15,7,13,'white',0,0,'gold') if False else None
g.obj();g.sdf((170,216,186,212,0,22),[(cyl((192,199,16),19,2.4,.8,.65),('white',.5),1.5),(cap((192,199,1),(192,199,16),1.6),('gold',.4),1.5),(cyl((192,199,0),9,1.6,.6,.7),('gold',.3),1.5)]);mug(185,198,18.6,2.8,5,'pink');g.obj();g.cube(194,194,18.6,13,9,1.6,('maroon',.4),('rose',.8));solid(174,210,188,211,20)
for x,y,sd in((18,96,3),(604,110,7),(18,246,11),(602,246,15)): plantpot(x,y,'white','band',sd,9)
kopitiam_mat(272,348,D-22,D-3,'rose','gold','SELAMAT DATANG');frontwall(268,352,'rose','white')
g.gr=LAMPG
for x in(118,): lanternh(x,40,104,'white',.9,126)
g.gr=0
MORE=[[0,0,W,10]]
if __name__=='__main__':
    from PIL import Image
    g.ao();g.outline();c,a=g.color();c[~a]=(18,10,22);Image.fromarray(c).save('../out/studio.png')
