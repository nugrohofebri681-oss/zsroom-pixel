"""The proposal seminar room."""
import numpy as np
from core import *
import core,props
from props import *
W,D,WH=640,288,130;OX,OY=20,140;NAME='seminar'
g=G(680,444,OX,OY);use(g);COOL,LAMPG,SGN=2,3,5
Hhi=np.zeros((D+40,W+40));Hlo=Hhi.copy();F=0
exec(open('_townfn.py').read());exec(open('_shopfn.py').read());exec(open('_kls.py').read())
SOL=[];solid=lambda *a:SOL.append(a)
_s=open('kampus.py').read();exec(_s[_s.index('def pinto('):_s.index('# =============================================== the gate')])
def wallm(X,V,lx,lv,w,h,w3=None):
    z=V/K;r=full(X,'cream');t=.25+.25*(vn(X*.02,V*.03,5)-.5);q=z<46;u=np.mod(X,80);r=np.where(q,R('walnut'),r);t=np.where(q,.25+.5*(vn(X*.3,V*.02,4)-.5)+np.where((u<2),-1,0)+np.where((u==12)|(u==67),.6,0)+np.where((np.abs(V-14)<1)|(np.abs(V-80)<1),.5,0),t);r,t=mix(r,t,(z>=46)&(z<49),'gold',.1);r,t=mix(r,t,z>122,'maroon',.1);return r,t,0
def carpet(X,Y,lx,lv,w,h,w3=None):
    a=np.mod(X+Y,44)-22;b=np.mod(X-Y,44)-22;q=(np.abs(a)+np.abs(b)<5);r=full(X,'maroon');t=-1.75+.35*(h2(X,Y,4)-.5)+.3*(vn(X*.03,Y*.04,5)-.5);r,t=mix(r,t,q,'gold',-2.4);return r,t,0
g.obj(0);g.front(0,W,0,WH,0,wallm,False);g.top(0,W,0,D,0,carpet,False);g.obj(2);g.cube(0,0,125,W,6,5,('maroon',.2),('gold',.3))
# the screen and the banner above it
g.obj();g.front(204,436,92,118,2,('leaf',-.7));g.obj(0);g.front(207,433,94,116,2.2,('leaf',-.3),False);letter('SEMINAR PROPOSAL',320,105,2.5,17,'yellow',6,'ink')
for s in(-1,1): pinto(320+s*132,104,2,.9)
g.gr=SGN;g.obj();g.cube(238,2,88,164,5,5,('white',.3),('white',.5));g.obj(0);g.front(244,396,24,88,4,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv>h-9,R('maroon'),np.where(lv<7,R('gold'),R('white'))),np.where(lv>h-9,.2,.6),.52),False);letter('Proposal Skripsi',320,68,4.3,13,'maroon',2);letter('oleh: Zila',320,54,4.3,10,'navy',2.4);letter('Universitas Malikussaleh',320,41,4.3,7.6,'leaf',2.4);g.gr=0;solid(238,402,0,7,90)
for x0,x1 in((28,116),(524,612)): jendela(x0,x1,58,112)
for xl,rr in((22,'maroon'),(112,'maroon'),(518,'maroon'),(608,'maroon')):
    g.obj();g.paint(xl-3,xl+15,4-118,4-50,lambda X,V:(np.abs(X-xl-6)<7.5-1.5*np.abs(S((V+84)*.03)),rr,3.4+.9*S((X-xl)*1.5)),4)
acin(150,98) if 0 else None;acin(150,76);jam(470,96)
# podium on the left of the screen
g.obj();g.cube(178,28,0,34,20,38,wood('walnut','z',.2),wood('oak','x',.6));pinto(195,18,48.2,.75);g.obj();g.cube(176,24,38,38,26,3,wood('oak','x',.4),wood('oak','x',.8));g.line((205,36-41),(201,36-56),1,'black',4,40);g.ball(200,36-57,1.9,'black',3.4,41);g.obj();g.cube(184,32,41,15,10,1.2,('white',.4),('white',.8));solid(176,214,24,50,41)
# examiners' long table on the right, angled as two tables
def mejaU(x0,x1,y,names):
    w=x1-x0;g.obj();g.cube(x0,y,0,w,24,27,lambda X,V,lx,lv,ww,h,w3=None:(np.where(lv>h-10,R('gold'),R('leaf')),np.where(lv>h-10,.2,-.3)+.6*S(lx*.22+.6*S(lx*.05))*(lv<h-10)-np.where(lv==h-10,1,0),0),('white',.5));g.cube(x0-2,y-2,27,w+4,28,2.4,('leaf',-.2),('white',.7));solid(x0-2,x1+2,y-2,y+26,30)
    n=len(names)
    for i,s in enumerate(names):
        x=x0+w*(i+.5)/n;g.obj();g.cube(x-15,y+16,29.4,30,4,8,('white',.4),('white',.7));letter(s,x,33.5,y+20.3,6.6,'maroon',2.4);bottle(x+20,y+8,29.4,2,9,'blue','white');g.obj();g.cube(x-12,y+3,29.4,14,10,1.4,('white',.3),('white',.7));g.line((x-10,y+6-31),(x-2,y+10-31),.9,'navy',3,y+14)
mejaU(424,600,64,('PENGUJI 1','PEMBIMBING','PENGUJI 2'))
for i in range(3):
    x=424+176*(i+.5)/3;g.obj();g.cube(x-12,37,16,24,3,36,('black',.3),('black',.8));g.cube(x-10,39,14,20,12,4,('black',.4),('black',.8));solid(x-10,x+10,37,52,18)
# microphone and flowers on the table
pot(600-176/2-30,70,29.4,3.6,5,'gold','band')
for i in range(6): a=i/6*2*pi;flower(600-118+np.cos(a)*5,70-42+np.sin(a)*3,2.8,('white','yellow','pink')[i%3],82+i*.1,'gold',5,4.7)
# presenter's table in the middle
g.obj();g.cube(262,100,0,72,24,26,wood('walnut','x',.2),wood('oak','x',.6));solid(262,334,100,124,27);g.obj();g.cube(284,106,26,22,13,1.6,('metal',.6),('metal',1));g.obj(2);g.front(284,306,27,42,106,('pink',.4));g.obj();g.cube(314,106,26,14,11,4,('maroon',.2),('maroon',.5))
# audience chairs, two rows, seen from behind
AX=(92,150,208,390,448,506);AY=(184,238)
for y in AY:
    for x in AX:
        for a in(-7,6): g.obj();g.cube(x+a,y-8,0,1.6,1.6,14,('gold',-.2));g.cube(x+a,y+5,0,1.6,1.6,14,('gold',0))
        g.obj();g.cube(x-9,y-9,14,18,15,3.6,('maroon',.3),('maroon',.7));g.obj();g.cube(x-9,y+5,15,18,2.4,21,('maroon',.2),('gold',.3));solid(x-9,x+9,y-9,y+8,20)
# snack table and plants
g.obj();g.cube(20,128,0,40,30,24,('white',.1),('white',.5));g.cube(18,126,14,44,34,10,('rose',.1),('white',.6));solid(18,62,126,160,26)
for i in range(3): g.obj();g.cube(24+i*11,132,24,9,7,5,('gold',.3),('cream',.6));cup(28+i*12,150,24)
letter('SNACK',40,8,158.4,8,'maroon',3)
for x,y,s in((136,22,2),(504,20,5),(16,60,7),(624,130,9),(18,272,11),(622,272,13)): plantpot(x,y,'maroon','zig',s,8)
kopitiam_mat(280,360,D-22,D-4,'maroon','gold','SEMANGAT');frontwall(276,364,'walnut','gold')
g.gr=LAMPG
g.gr=0
MORE=[[0,0,W,10]]
if __name__=='__main__':
    from PIL import Image
    g.ao();g.outline();c,a=g.color();c[~a]=(18,10,22);Image.fromarray(c).save('../out/seminar.png')
