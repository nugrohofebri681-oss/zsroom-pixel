"""Inside the ice cream and tea shop: red, white and a big friendly cone."""
import numpy as np
from core import *
import core,props
from props import *
W,D,WH=580,262,118;OX,OY=20,128;NAME='mixue'
g=G(620,406,OX,OY);use(g);COOL,LAMPG,SGN=2,3,5
Hhi=np.zeros((D+40,W+40));Hlo=Hhi.copy();F=0
exec(open('_townfn.py').read());exec(open('_shopfn.py').read())
SOL=[];solid=lambda *a:SOL.append(a)
def wallm(X,V,lx,lv,w,h,w3=None):
    z=V/K;r=full(X,'white');t=.1+.2*(vn(X*.02,V*.03,5)-.5)+np.where((X+V)%2==0,.04,-.04);st=(X//24)%2==0;r,t=mix(r,t,(z<52)&st,'maroon',.9);t=np.where((z<52)&(X%24==0),t-.8,t);r,t=mix(r,t,(z>=52)&(z<55),'maroon',.3);r,t=mix(r,t,(z>110),'maroon',.5);return r,t,0
def fl(X,Y,lx,lv,w,h,w3=None):
    s=40;a=np.mod(X,s);b=np.mod(Y,s);i=X//s;j=Y//s;c=(i+j)%2;t=np.where(c==0,-1.1,.75)+(h2(i,j,8)-.5)*.2+.25*(vn(X*.04,Y*.06,9)-.5);r=np.where(c==0,R('white'),R('pink'));t=np.where((a==0)|(b==0),t-.9,t)+np.where((a==1)|(b==1),.3,0);return r,t,0
g.obj(0);g.front(0,W,0,WH,0,wallm,False);g.top(0,W,0,D,0,fl,False);g.obj(2);g.cube(0,0,113,W,6,5,('maroon',.3),('white',.4))
def cone(x,y,z,s,body='white',dots=None):
    """swirled ice cream in a waffle cone"""
    g.obj();g.sdf((x-14*s,x+14*s,y-12*s,y+12*s,z-2,z+46*s),[(lambda P:np.maximum((np.hypot(P[0]-x,(P[1]-y)/.9)-(2+.38*(P[2]-z)))*.85,np.maximum(z-P[2],P[2]-z-19*s)),lambda X,V,lx,lv,w,h,w3:(full(w3[0],'oak'),.6-np.where((np.mod(w3[0]-x+w3[2],5*s)<.8*s)|(np.mod(w3[0]-x-w3[2],5*s)<.8*s),1.3,0),0),1.5)]+[(torus((x,y,z+(20+i*5.6)*s),(8.4-i*2.1)*s,(4.2-i*.5)*s,2,(1,.9,1)),(body,.3-.1*i),2) for i in range(4)]+[(ell((x,y,z+41*s),(2.6*s,2.4*s,4*s)),(body,.3),2)])
def icecup(x,y,z,c,top='white'):
    g.obj();g.sdf((x-5,x+5,y-5,y+5,z,z+17),[(cyl((x,y,z),3,9,.5,.8,3.7),lambda X,V,lx,lv,w,h,w3:(np.where(w3[2]<z+2.4,R('walnut'),R(c)),.6,0),2),(ell((x,y,z+10),(3.6,3,2.8)),(top,.5),2),(cap((x+1,y,z+11),(x+2.4,y,z+16.5),.6),'maroon',2)])
# ------------------------------------------------ glowing menu screens
g.gr=SGN;board(28,128,80,109,1.6,'maroon','white',.3);letter('MIXUE',78,95,2,34,'white',6.2,'ink',.7)
for i,(s,c,k) in enumerate((('ES KRIM','cream','c'),('SUNDAE','pink','s'),('MILK TEA','yellow','t'))):
    x=138+i*70;board(x,x+66,69,109,1.6,'white','maroon',.2)
    for j in range(3):
        a=x+13+j*20
        if k=='c': g.obj(3);g.paint(a-6,a+6,2-102,2-80,lambda X,V:(((np.hypot(X-a,(V+93)*1.05)<5)|((np.abs(X-a)<(-79.5-V)*.42)&(V>-92))|(np.hypot(X-a,V+98)<2.6)),np.where(V<-90.5,R(('white','pink','oak')[j]),R('oak')),4.3-.25*(X-a)+.5*S(V*1.6)),2.2)
        else: g.obj(3);g.paint(a-6,a+6,2-102,2-80,lambda X,V:((np.abs(X-a)<4.6-.1*(V+80)*-.0-.06*(V+98))&(V>-97)&(V<-80.5)|(np.hypot((X-a),(V+97)*1.3)<4.6),np.where(V<-95,R('white'),np.where((V>-85)&(k=='t'),R('black'),R((('walnut','oak','pink') if k=='s' else ('oak','gold','orange'))[j]))),4.2-.25*(X-a)),2.2)
    letter(s,x+33,75.5,2.3,8,'maroon',3)
g.gr=0
# ------------------------------------------------ machines at the back
cabinet(28,2,330,34,'white',.1,9,'metal',.7)
for i,x in enumerate((36,76)):   # soft-serve machines
    g.obj();g.cube(x,3,34,34,17,42,('metal',.5),('white',.5));g.front(x+2,x+32,62,74,20.2,('maroon',.5));letter('SOFT ICE',x+17,68,20.5,7,'white',6);g.front(x+4,x+30,36,46,20.2,('black',-.3),False);[(g.obj(),g.cube(x+6+j*8,19,50,5,4,8,('metal',1),('metal',1.2)),g.ball(x+8.5+j*8,24-60,1.5,'maroon',4.6,24.5)) for j in range(3)];g.cube(x+6,18,35,22,7,2,('metal',.8))
for i in range(5): x=124+i*15;g.obj();g.sdf((x-7,x+7,4,20,34,58),[(cyl((x,12,34),6,17,.8,.8),(('walnut','gold','orange','pink','leaf')[i],.3),1.5),(cyl((x,12,51),6.3,2.4,.6,.8),('white',.4),1.5),(cap((x,17,39),(x,20,39),1),'black',2)])
g.obj();g.cube(202,4,34,36,16,30,('black',.6),('metal',.3));g.front(205,228,38,60,20.2,('navy',.2));g.front(230,236,40,58,20.3,('metal',.5),False)
for i in range(4):
    for j in range(3): g.obj();g.sdf((246+i*11-5,246+i*11+5,6,18,34+j*7,34+j*7+9),[(cyl((246+i*11,12,34+j*7),3.4,7.4,.3,.8,4.4),('white',.3),1.5)])
g.obj();g.cube(296,4,34,58,16,40,('white',.2),('white',.5));g.gr=COOL;g.obj(0);g.front(299,351,37,71,20.2,('blue',1.2),False)
for z in(38,55): goods(301,350,z,20.5,11,70+z,('orange','yellow','pink','leaf','white'))
g.gr=0;solid(28,358,0,22,70)
# ------------------------------------------------ counter
C0,C1=28,386
g.obj();g.cube(C0,84,0,C1-C0,20,30,lambda X,V,lx,lv,w,h,w3=None:(np.where((lx//22)%2==0,R('maroon'),R('white')),np.where((lx//22)%2==0,.7,.1)-np.where(lx%22==0,.8,0),0),('white',.3));g.obj(0);g.front(C0,C1,25,29,104.2,('maroon',.2),False);g.obj(2);g.cube(C0-2,82,30,C1-C0+4,24,3.2,('maroon',.4),('white',.4));solid(C0-2,C1+2,82,106,33)
g.obj();g.front(54,112,7,23,104.5,('white',.5));letter('PESAN DI SINI',83,15,104.8,8,'maroon',3)
till(190,94,33.2,'maroon');[icecup(44+i*13,97,33.2,c,t) for i,(c,t) in enumerate((('walnut','white'),('oak','cream'),('pink','white')))]
g.obj();g.cube(216,90,33.2,10,8,9,('white',.3),('black',.5));g.obj();g.front(150,168,34,54,98,('white',.4));letter('QRIS',159,49,98.3,7,'maroon',2.5);g.obj(0);g.front(153,165,35.5,45,98.3,lambda X,V,lx,lv,w,h,w3=None:(np.where(h2(lx//2,lv//2,9)>.5,R('black'),R('white')),0,0),False)
g.gr=COOL;g.obj();g.cube(262,84,33.2,112,20,4,('maroon',.4),('white',.3));g.cube(262,84,37,112,3,26,('white',0))
for i in range(6): x=274+i*17.6;g.obj();g.cube(x-7.6,88,37,15.2,13,4,('metal',.6),('metal',.9));g.obj(3);[g.ball(x-3.6+j*3.6,94+(j%2)*3-44,3.6,('pink','white','walnut','leaf','gold','lilac')[i],4.4,97) for j in range(3)]
g.gr=0;g.obj();g.cube(260,82,61,116,22,3,('maroon',.4),('white',.6))
for x in(261,317,373): g.front(x,x+1.8,37,61,104.6,('white',.5),False)
g.obj(0);g.paint(264,372,105-60,105-38,lambda X,V:((np.abs(np.mod(X+V*.6,54)-18)<3)&(h2((X*2).astype(int),(V*2).astype(int),3)>.4),'white',5.4,.12),104.8);solid(260,378,82,106,64)
# ------------------------------------------------ right side: mascot cone, poster, sofa
def mascot(x,y):
    g.obj();g.sdf((x-20,x+20,y-14,y+14,0,8),[(cyl((x,y,0),17,5,1.5,.75),('maroon',.5),1)]);cone(x,y,5,1.75)
    Y=y+14;g.obj(3)
    for s in(-1,1): g.ball(x+s*5,Y-54,1.7,'black',2,Y+1);g.ball(x+s*5-.5,Y-54.8,.6,'white',6,Y+1.2);g.ball(x+s*9,Y-50,2,'pink',4.4,Y+1)
    g.paint(x-4,x+4,Y-52,Y-46,lambda X,V:((np.abs(np.hypot(X-x,V-Y+51.5)-2.8)<.55)&(V>Y-51),'maroon',2.6),Y+1);solid(x-17,x+17,y-12,y+13,70)
mascot(440,34)
g.obj();g.front(486,552,58,106,1.6,('maroon',.3));g.obj(0);g.front(488,550,60,104,1.7,('white',.3),False)
for i,s in enumerate(('es krim,','teh, dan','kamu')): letter(s,519,98-i*10,2,11,'maroon',3)
g.obj(3);g.paint(511,527,2-72,2-58,lambda X,V:(np.minimum(np.hypot(np.abs(X-519)-2.6,V+64.5)-2.6,np.abs(X-519)+np.abs(V+62.4)-3.8)<0,'maroon',3.6),2.3)
g.obj();g.cube(486,6,0,74,20,14,('maroon',.2),('rose',.5));g.cube(486,4,14,74,6,20,('maroon',.4),('rose',.7));[g.front(487+i*18.4,504+i*18.4,15,33,10.3,('maroon',.6)) for i in range(4)];solid(486,560,0,26,16)
# ------------------------------------------------ seats
def t1(x,y,z): icecup(x-10,y-2,z,'walnut');icecup(x+9,y+3,z,'oak','cream')
def t2(x,y,z): icecup(x,y-3,z,'pink');g.obj();g.cube(x+8,y+1,z,9,6,3,('white',.3))
def t3(x,y,z): icecup(x-8,y,z,'orange');icecup(x+6,y-5,z,'gold')
TB=((104,182,t1),(430,138,t2),(480,216,t3))
for x,y,s in TB:
    for d in(-1,1): chair(x+d*38,y,'pink','white',d)
    diner(x,y,50,30,'cream','maroon',s)
for x in(232,290): g.obj();g.sdf((x-7,x+7,116,130,0,36),[(cyl((x,123,0),5.4,2.6,.6,.8),('metal',.6),1.5),(cap((x,123,2),(x,123,30),1.3),('metal',.8),1.5),(ell((x,123,32.5),(2.4,2.2,2.4)),'gold',2)]);solid(x-4,x+4,119,127,32)
g.obj(2)
for i in range(30): u=i/29;x=232+58*u;g.ball(x,123-28+10*u*(1-u)*4*.9,1.7,'maroon',4.2,123.5)
for x,y,sd in((16,122,3),(564,118,7),(20,244,11),(562,246,15)): plantpot(x,y,'white','dot',sd,9)
g.obj();g.cube(6,184,0,18,16,26,('white',.1),('maroon',.5));g.front(9,21,18,23,200.1,('black',-1.2),False);solid(6,24,184,200,28)
kopitiam_mat(252,328,D-22,D-3,'maroon','white','SELAMAT DATANG');frontwall(248,332,'maroon','white')
g.gr=LAMPG
for x in(398,): g.line((x,30-128),(x,30-110),.8,'black',3,30);g.obj();g.sdf((x-13,x+13,20,42,94,112),[(np.array,0)][:0]+[(sub(ell((x,30,98),(12,10,10)),lambda P:P[2]-98),('maroon',.5),1.5),(sub(ell((x,30,99),(11.5,9.6,11)),lambda P:99-P[2]),('maroon',.7),1.5)]);g.ball(x,30+9-97,3,'glow',6,42,1.)
g.gr=0
MORE=[[0,0,W,10]]
if __name__=='__main__':
    from PIL import Image
    g.ao();g.outline();c,a=g.color();c[~a]=(18,10,22);Image.fromarray(c).save('../out/mixue.png')
