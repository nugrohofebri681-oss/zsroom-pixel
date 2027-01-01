"""Lecture room R.103."""
import numpy as np
from core import *
import core,props
from props import *
W,D,WH=640,286,126;OX,OY=20,136;NAME='kelas'
g=G(680,438,OX,OY);use(g);COOL,LAMPG,SGN=2,3,5
Hhi=np.zeros((D+40,W+40));Hlo=Hhi.copy();F=0
exec(open('_townfn.py').read());exec(open('_shopfn.py').read());exec(open('_kls.py').read())
SOL=[];solid=lambda *a:SOL.append(a)
def wallm(X,V,lx,lv,w,h,w3=None):
    z=V/K;r=full(X,'cream');t=.35+.25*(vn(X*.02,V*.03,5)-.5)+.12*(h2(X,V,3)-.5);r,t=mix(r,t,z<34,'leaf',-.5+.2*(vn(X*.03,V*.04,7)-.5));r,t=mix(r,t,(z>=34)&(z<37),'oak',.3);r,t=mix(r,t,z>118,'white',.3);return r,t,0
g.obj(0);g.front(0,W,0,WH,0,wallm,False);g.top(0,W,0,D,0,tiles('tegel',30,-.75,1.1,.35,4),False);g.obj(2);g.cube(0,0,121,W,6,5,('white',.2),('white',.5))
# lecture stage
g.obj();g.cube(150,0,0,330,74,5,wood('walnut','x',.1),wood('oak','x',.3));g.obj(0)
# whiteboard with today's notes, projector screen
g.obj();g.front(196,372,48,108,2,('metal',.6));g.obj(0);g.front(199,369,51,105,2.3,lambda X,V,lx,lv,w,h,w3=None:(full(X,'white'),.55-.15*(vn(X*.02,V*.02,4)>.6),.05),False)
letter('METODE PENELITIAN',284,97,2.6,10.5,'navy',2);g.line((214,2.6-91),(354,2.6-91),.9,'maroon',3,2.7)
for i,s in enumerate(('1. latar belakang','2. rumusan masalah','3. kajian pustaka')): letter(s,246,83-i*9.5,2.6,8.6,'blue',2)
g.obj(3)
for (a,b,c,d) in((318,82,318,56),(318,56,360,56)): g.line((a,2.6-b),(c,2.6-d),1,'leaf',2.6,2.7)
for i,h in enumerate((8,14,11,20)): g.front(323+i*9,329+i*9,57,57+h,2.7,(('maroon','blue','orange','leaf')[i],.3),False)
g.obj();g.cube(196,2,44,176,5,3,('metal',.5));[g.front(210+i*11,218+i*11,47,49,7.2,(c,.2),False) for i,c in enumerate(('navy','maroon','leaf'))]
g.gr=SGN;g.obj();g.cube(392,1,108,84,4,6,('white',.3),('white',.5));g.obj(0);g.front(396,472,50,108,3,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv>h-26,R('teal'),R('white')),np.where(lv>h-26,.2,.6),.5),False);letter('PERTEMUAN 7',434,101,3.3,8.4,'white',6);letter('Cara baca jurnal',434,88,3.3,7,'navy',2.4);letter('tanpa nangis',434,79,3.3,7,'navy',2.4);g.obj(3)
for i in range(3): g.front(404,404+(50,38,58)[i],56+i*6,58+i*6,3.3,('teal',0),False)
g.gr=0
for x0,x1 in((30,118),(520,608)): jendela(x0,x1,48,106)
jam(160,98);acin(128,64) if 0 else None
# lecturer's desk, chair, bag
g.obj();g.cube(212,34,5,92,26,26,wood('oak','x',.2),wood('oak','x',.6));g.obj();g.front(216,300,9,27,60.2,wood('walnut','x',.3));solid(212,304,34,62,31)
g.obj();g.cube(228,42,31,22,13,1.6,('metal',.6),('metal',1));g.obj(2);g.front(228,250,32,47,42,('metal',.4));g.obj();g.cube(266,42,31,15,11,5,('maroon',.2),('maroon',.5));g.cube(267,43,36,13,9,4,('teal',.2),('teal',.5));mug(290,48,31,2.6,5,'leaf')
# rows of chairs
RX=(96,160,224,354,418,482);RY=(128,184,240);k=0
for j,y in enumerate(RY):
    for i,x in enumerate(RX): k+=1;kuliah(x,y,('navy','maroon')[j%2] if 0 else 'navy',(k*7%5) if k%3 else 0)
# bookshelf, bin, flag, plants
g.obj();g.cube(566,4,0,58,18,42,wood('walnut','z',.1),wood('oak','x',.5));[(g.obj(0),g.front(569,621,z,z+15,22.1,('black',-.6),False),goods(570,620,z,22.3,13,int(z)+7,('maroon','navy','leaf','oak','teal','gold'))) for z in(4,23)];pot(594,12,42,6,8,'terra','band');bush(594,12,50,12,16,3.4,'leaf',1.1,5,3.4,.8);solid(566,624,0,24,42)
g.obj();g.cube(14,20,0,18,15,26,('leaf',0),('leaf',.5));solid(14,32,20,35,26)
for x,y,s in((136,24,2),(498,26,5),(20,268,9),(622,268,11)): plantpot(x,y,'terra','zig',s,8)
# poster
g.obj();g.front(500,514,60,60,1.5,('white',0)) if 0 else None
kopitiam_mat(282,358,D-22,D-4,'leaf','cream','R.103');frontwall(278,362,'leaf','white')
g.gr=LAMPG
g.gr=0
MORE=[[0,0,W,10]]
if __name__=='__main__':
    from PIL import Image
    g.ao();g.outline();c,a=g.color();c[~a]=(18,10,22);Image.fromarray(c).save('../out/kelas.png')
