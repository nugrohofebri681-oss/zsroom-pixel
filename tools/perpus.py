"""The library: tall shelves, green lamps, a window seat."""
import numpy as np
from core import *
import core,props
from props import *
W,D,WH=720,300,138;OX,OY=20,148;NAME='perpus'
g=G(760,464,OX,OY);use(g);COOL,LAMPG,SGN=2,3,5
Hhi=np.zeros((D+40,W+40));Hlo=Hhi.copy();F=0
exec(open('_townfn.py').read());exec(open('_shopfn.py').read());exec(open('_kls.py').read())
SOL=[];solid=lambda *a:SOL.append(a)
BK=('maroon','navy','leaf','oak','teal','plum','gold','cream','walnut','sage')
def wallm(X,V,lx,lv,w,h,w3=None):
    z=V/K;r=full(X,'cream');t=.1+.3*(vn(X*.02,V*.03,5)-.5)+np.where((X//26)%2==0,.12,0);r2=wood('walnut','z',.1)(X,V,lx,lv,w,h)
    q=z<40;u=np.mod(X,64);r=np.where(q,R('walnut'),r);t=np.where(q,.0+.5*(vn(X*.3,V*.02,4)-.5)+np.where((u==0)|(u==1),-1,0)+np.where((u==10)|(u==54),.6,0),t);r,t=mix(r,t,(z>=40)&(z<43),'oak',.4);r,t=mix(r,t,z>130,'walnut',.3);return r,t,0
g.obj(0);g.front(0,W,0,WH,0,wallm,False)
g.top(0,W,0,D,0,lambda X,Y,lx,lv,w,h,w3=None:(full(X,'walnut'),.55+.55*(vn(X*.012,(Y//13)*3.7,6)-.5)+.5*(vn(X*.06,Y*.9,3)-.5)-np.where(Y%13==0,1.1,0)-np.where((X+((Y//13)*97)%190)%190==0,1,0),0),False);g.obj(2);g.cube(0,0,133,W,6,5,('walnut',.2),('oak',.5))
# tall shelves along the back
def rakb(x0,x1,h,y=0,d=18,lab=None,n=5,sd=0):
    g.obj();g.cube(x0,y,0,x1-x0,d,h,wood('walnut','z',.0),wood('oak','x',.4));st=(h-8)/n
    for i in range(n): z=4+i*st;g.obj(0);g.front(x0+3,x1-3,z,z+st-3,y+d+.1,('black',-.8),False);goods(x0+4,x1-4,z,y+d+.3,st-5,sd+i*3,BK);g.obj();g.front(x0,x1,z-3,z,y+d+.6,wood('oak','x',.3))
    for x in(x0,x1-3): g.obj();g.front(x,x+3,0,h,y+d+.8,wood('walnut','z',.5))
    if lab: g.obj();g.front((x0+x1)/2-22,(x0+x1)/2+22,h-1,h+10,y+d+1,('leaf',-.6));letter(lab,(x0+x1)/2,h+4.5,y+d+1.3,8.5,'yellow',6)
    solid(x0,x1,y,y+d+1,h)
rakb(24,112,104,0,18,'000-199',5,1);rakb(116,204,104,0,18,'200-399',5,21);rakb(340,428,104,0,18,'400-599',5,41);rakb(432,520,104,0,18,'600-899',5,61)
jendela(222,322,50,118);g.obj();g.cube(214,2,0,116,20,17,wood('walnut','x',.1),('leaf',.2));[g.front(217+i*38,252+i*38,3,13,22.2,wood('oak','x',.3)) for i in range(3)]
for x,c in((226,'maroon'),(318,'gold')): pillow(x,13,17,15,6,13,c,.1,8 if x<280 else -8)
solid(214,330,0,23,19)
g.obj();g.front(534,596,56,116,2,wood('oak','x',.3));g.obj(0);g.front(537,593,59,113,2.3,('cream',.5),False);letter('Membaca',565,101,2.6,11,'maroon',2);letter('itu pelan',565,88,2.6,10,'maroon',2);letter('juga boleh',565,76,2.6,10,'maroon',2);jam(620,104)
# librarian's desk on the right
g.obj();g.cube(560,70,0,132,24,31,lambda X,V,lx,lv,w,h,w3=None:(np.where((lx%66<5)|(lv<5)|(lv>h-6),R('oak'),R('walnut')),.3+.3*(vn(X*.25,V*.02,3)-.5),0),wood('oak','x',.7));g.obj(2);g.cube(557,67,31,138,30,3,wood('oak','x',.4),wood('oak','x',.8));solid(557,695,67,98,34);letter('SIRKULASI',626,17,94.4,11,'yellow',6)
g.obj();g.cube(576,76,34,20,11,2,('black',.5),('black',1));g.obj(2);g.front(573,599,38,55,77,('black',.4));g.obj(0);g.gr=SGN;g.front(575,597,40,53,77.3,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv%6<2,R('navy'),R('blue')),.9,.35),False);g.gr=0
for i,c in enumerate(('maroon','teal','gold','navy')): g.obj();g.cube(660-i,78,34+i*3.4,24-i,13,3.2,(c,.2),(c,.5))
g.obj();g.cube(686,80,34,4,8,9,('white',.4)) if 0 else None;pot(648,78,34,4.,5,'white','band');bush(648,78,39,10,12,3,'leaf',1.1,9,3.4,.8)
g.obj();g.cube(632,2,0,70,18,46,wood('walnut','z',.1),wood('oak','x',.5))
for i in range(4):
    for j in range(3): g.obj();g.front(635+i*16.4,649+i*16.4,4+j*14,16+j*14,20.3,wood('oak','x',.4));g.obj(3);g.ball(642+i*16.4,20.6-9-j*14,1,'gold',5,21)
solid(632,702,0,21,46);letter('KATALOG',667,52,2,9,'maroon',1.4)
# low double shelves in the middle
def rend(x0,x1,y,lab,sd): rakb(x0,x1,46,y,18,None,2,sd);g.obj();g.front((x0+x1)/2-19,(x0+x1)/2+19,18.5,26,y+19.4,('leaf',-.6));letter(lab,(x0+x1)/2,22.2,y+19.7,7.4,'yellow',6);[bk() for bk in ()];book(x0+14,y+5,46,13,9,3,'maroon');book(x0+34,y+4,46,12,9,2.6,'teal')
rend(40,160,84,'JURNAL',101);rend(204,324,84,'SKRIPSI',121)
# reading tables with green lamps
def blamp(x,y,z):
    g.obj();g.sdf((x-9,x+9,y-6,y+6,z,z+17),[(cyl((x,y,z),3.6,1.4,.5,.8),('gold',.3),1.5),(cap((x,y,z+1),(x,y,z+10),.8),('gold',.5),1.5)]);g.gr=LAMPG;g.obj();g.sdf((x-9,x+9,y-6,y+6,z+8,z+17),[(box((x,y,z+12.4),(7.4,3.2,2.2),1.8),lambda X,V,lx,lv,w,h,w3:(full(w3[0],'leaf'),.9-.0*w3[0],.5),1.5)]);g.gr=0
def rtable(x,y,w=118):
    for a in(-w/2+4,w/2-8): g.obj();g.cube(x+a,y-12,0,4,4,22,wood('walnut','z',.2));g.cube(x+a,y+10,0,4,4,22,wood('walnut','z',.3))
    g.obj();g.cube(x-w/2,y-17,22,w,34,3.4,wood('walnut','x',.3),wood('oak','x',.6));solid(x-w/2,x+w/2,y-17,y+17,26)
    blamp(x-w*.25,y-8,25.4);blamp(x+w*.25,y-8,25.4);g.obj();g.cube(x-6,y-2,25.4,15,11,1.3,('white',.3),lambda X,Y,lx,lv,ww,h,w3=None:(np.where((lv%4==1)&(np.abs(lx-ww/2)>2)&(lx>3)&(lx<ww-3),R('ink'),R('white')),.7-np.where(np.abs(lx-ww/2)<1,.9,0),0));book(x+w*.36-6,y-1,25.4,12,9,3,'navy')
RT=((470,166),(150,196),(330,228))
def kursi(x,y,rn='leaf',f=1): chair(x,y,rn,'walnut',f)
for x,y in RT:
    for d in(-1,1): kursi(x+d*74,y,'leaf',d)
# globe, plants, rug
g.obj();g.sdf((612,644,150,178,0,46),[(cyl((628,164,0),8,2,.6,.8),('walnut',.3),1.5),(cap((628,164,1),(628,164,24),1.3),('gold',.3),1.5),(ell((628,164,33),(11,9.6,11)),lambda X,V,lx,lv,w,h,w3:(np.where(vn(w3[0]*.16+3,w3[2]*.16,9)>.52,R('leaf'),R('blue')),.5,0),1.5),(torus((628,164,33),12.6,.7,1),'gold',1.5)]);solid(618,638,157,171,40)
for x in RT: rtable(*x)
for x,y,s in((208,10,2),(334,10,4),(526,14,6),(16,130,8),(704,120,10),(18,284,12),(702,284,14)): plantpot(x,y,'terra','band',s,8)
g.obj();g.cube(672,186,0,20,46,40,('walnut',.1),wood('oak','x',.5));solid(672,692,186,232,40);book(675,192,40,13,10,3,'plum');book(675,210,40,13,10,3,'gold')
kopitiam_mat(320,400,D-22,D-4,'leaf','gold','HARAP TENANG');frontwall(316,404,'walnut','oak')
g.gr=LAMPG
g.gr=0
MORE=[[0,0,W,10]]
if __name__=='__main__':
    from PIL import Image
    g.ao();g.outline();c,a=g.color();c[~a]=(18,10,22);Image.fromarray(c).save('../out/perpus.png')
