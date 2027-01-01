"""The prayer hall of the Islamic Center, seen from the women's rows (imagined interior)."""
import numpy as np
from core import *
import core,props
from props import *
W,D,WH=760,320,150;OX,OY=20,170;NAME='masjid'
g=G(800,506,OX,OY);use(g);WIN_,LAMPG,SGN=2,3,5;LAMPH=3;SIGN=5;BULB=3
Hhi=np.zeros((D+40,W+40));Hlo=Hhi.copy();F=0;C=380
exec(open('_townfn.py').read());exec(open('_shopfn.py').read());exec(open('_masfn.py').read())
SOL=[];solid=lambda *a:SOL.append(a)
def wallm(X,V,lx,lv,w,h,w3=None):
    z=V/K;r=full(X,'cream');t=.3+.25*(vn(X*.02,V*.03,5)-.5)+.15*(h2(X,V,3)-.5);q=z<34;st,ed,inn=bintang8(X,V,34);r=np.where(q,np.where(inn,R('gold'),np.where(st,R('teal'),R('white'))),r);t=np.where(q,np.where(st&~inn,-.1,.1)-np.where(ed,.8,0),t);e=(z>=34)&(z<36.5);r=np.where(e,R('gold'),r)
    b=(z>122)&(z<138);a=np.abs(np.mod(X/K,20)-10)+np.abs(z-130)*1.15;r=np.where(b,np.where(a<7,R('gold'),R('teal')),r);t=np.where(b,np.where(a<4,.9,np.where(a<7,.1,-.3))-np.where(np.abs(a-7)<.5,.8,0),t);r=np.where((np.abs(z-122)<.8)|(np.abs(z-138)<.8),R('gold'),r);return r,t,0
def karpet(rn,rn2):
    def f(X,Y,lx,lv,w,h,w3=None):
        sw,sh=52,68;u=np.mod(lx,sw)-sw/2;v=np.mod(lv,sh);a=np.abs(u);hw=19*np.clip(1-np.clip((26-v)/20,0,1)**1.8,0,1)**.6;ar=(a<hw)&(v>6)&(v<60);ed=(a<hw+2.2)&(v>4)&(v<62)&~ar;ga=(v<2)|(v>=66);r=full(X,rn);t=-1.25+.30*(h2(X,Y,4)-.5)+.22*((X+Y)%2)+.3*(vn(X*.02,Y*.03,5)-.5)
        r=np.where(ed|ga,R('gold'),r);t=np.where(ed,-1.7,np.where(ga,-1.0,t));r=np.where(ar,R(rn2),r);t=np.where(ar,t-.42,t);k=(np.abs(u)+np.abs(v-30)*.8<5)&ar;r=np.where(k,R('gold'),r);t=np.where(k,-1.4,t);return r,t,0
    return f
g.obj(0);g.front(0,W,0,WH,0,wallm,False);g.top(0,W,0,146,0,karpet('leaf','leaf'),False);g.top(0,W,146,D,0,karpet('leaf','leaf'),False);g.obj(2);g.cube(0,0,144,W,6,6,('white',.2),('gold',.3))
# arched windows
for x in(64,140,216,544,620,696): jend(x,46,82,1,38,'gold',.5,'gold',6.)
# =============================================== mihrab
sh=lengk(C,86,112);g.obj();g.front(C-62,C+62,0,128,4,lambda X,V,lx,lv,w,h,w3=None:(lambda st,ed,inn:(np.where(inn,R('gold'),np.where(st,R('teal'),R('white'))),.25-np.where(ed,.9,0)-.2*st,.0))(*bintang8(lx,lv,31)));g.obj();g.front(C-66,C+66,128,134,5,('gold',.2))
g.obj();g.paint(C-52,C+52,4-120,4,lambda X,V:(sh(X,4-V,5),'gold',4.3-np.where(sh(X,4-V,3.4),1.1,0)+.5*S(np.arctan2(4-V-50,X-C)*24)*(~sh(X,4-V,3.4)),.10),4.3,n=(0,1,0))
g.gr=LAMPG
def niche(X,V):
    z=4-V;u=(X-C)/43;m=sh(X,z,0);a=np.arcsin(np.clip(u,-1,1));A=a*9/pi*2;B=z*.14;d=np.abs(np.mod(A+B,2)-1)+np.abs(np.mod(A-B,2)-1);r=np.where(z>62,R('gold'),R('teal'));t=np.where(z>62,3.6-1.1*u+.9*np.cos(a*12),2.9-1.1*u+.7*(d-1));r=np.where(d<.42,R('gold'),r);e=.18+.34*np.exp(-np.abs(z-66)/26);q=np.abs(z-62)<1.2;return m,np.where(q,R('white'),r),np.where(q,4.6,t),e
g.obj(2);g.paint(C-43,C+43,4-113,4,niche,4.6,n=(0,1,0));g.gr=0;solid(C-62,C+62,0,6,128)
g.line((C,4-108),(C,4-88),.7,'gold',5,6);g.gr=LAMPG;g.obj();g.ball(C,4-83,5.5,'glow',5.6,7,.95);g.gr=0
g.obj(0);g.top(C-22,C+22,10,44,.3,lambda X,Y,lx,lv,w,h,w3=None:(np.where((lx<4)|(lx>w-5)|(lv<4)|(lv>h-5),R('gold'),R('maroon')),-1.1+.3*((lx+lv)%2),0),False)
# =============================================== minbar
def minbar(x,y):
    for i in range(5): g.obj();g.cube(x+i*9,y,0,9.4,26,9+i*9,lambda X,V,lx,lv,w,h,w3=None:(full(X,'walnut'),.1+np.where((np.abs(np.mod(V,18)-9)+np.abs(lx-w/2))<5,.9,0)-np.where(V%18==0,.8,0),0),('maroon',.4))
    a=x+45;g.obj();g.cube(a,y-1,0,26,28,50,wood('walnut','z',.1),('maroon',.3));g.obj();g.cube(a,y+25,50,26,2,13,wood('oak','x',.5),('gold',.3))
    for dx in(0,23):
        for dy in(0,25): g.obj();g.cube(a+dx,y+dy,50,2.6,2.6,48,wood('oak','z',.5))
    g.obj();g.cube(a-3,y-3,98,32,34,5,('gold',-.1),('gold',.3));kubah(a+13,103,15,22,y+22,'teal',0,n=6);solid(x,a+28,y,y+27,50)
minbar(470,12)
# wall clock and digital board
g.obj();g.front(252,304,92,112,1.5,('walnut',.2));g.obj(0);g.front(254,302,94,110,1.8,('black',-.5),False);g.gr=SGN;letter('WAKTU SALAT',278,106,2,6,'leaf',6,None,.7);letter('LHOKSEUMAWE',278,98.5,2,5.6,'orange',5.6,None,.7);g.gr=0
# =============================================== marble columns
def tiang(x,y):
    g.obj();g.cube(x-15,y-11,0,30,22,10,('white',-.1),('white',.5));g.obj();g.sdf((x-14,x+14,y-11,y+11,8,150),[(cyl((x,y,10),9.5,128,1,.8),lambda X,V,lx,lv,w,h,w3:(lambda ve:(np.where(np.mod(w3[2],44)<2.4,R('gold'),R('white')),np.where(ve,-.5,.15)+.2*S(np.arctan2(w3[1]-y,w3[0]-x)*10),0))(np.abs(vn(w3[0]*.16+w3[2]*.05,w3[2]*.07+w3[1]*.1,9)-.5)<.025),2),(cyl((x,y,10),12.5,5,1,.8),('gold',-.1),1.5),(cyl((x,y,128),12.5,9,1,.8,15),('gold',0),1.5)]);solid(x-13,x+13,y-9,y+10,140)
for x in(150,610): tiang(x,84)
# =============================================== low lattice screen between the rows, with a fabric top
def sekat(x0,x1,y):
    g.obj(2)
    def f(X,V,lx,lv,w,h,w3=None):
        a=np.mod(lx,12)-6;b=np.mod(lv,12)-6;s8=np.minimum(np.maximum(np.abs(a),np.abs(b)),(np.abs(a)+np.abs(b))*.7071);L_=(np.abs(s8-3.8)<.9)|(lv<5)|(lv>h-8)|(lx%150<6);return np.where(L_,R('oak'),R('teal')),np.where(L_,.5+np.where(lv>h-3,.6,0),-1.9),0
    g.front(x0,x1,0,24,y,f);g.top(x0,x1,y-4,y,24,wood('oak','x',.9));solid(x0,x1,y-5,y+1,26)
sekat(0,344,150);sekat(416,W,150);g.obj();g.front(344,416,0,24,149,lambda X,V,lx,lv,w,h,w3=None:(full(X,'leaf'),-.2+.8*S(lx*.35+.7*S(lx*.06)),0));g.top(344,416,145,149,24,('gold',.2));solid(344,416,145,151,26)
# =============================================== women's side: shelves, mukena rack, study circle, infaq box
def rak(x,y,w=74):
    g.obj();g.cube(x,y,0,w,18,64,wood('walnut','z',.1),wood('walnut','x',.7));g.obj(0)
    for i in range(3):
        z=5+i*19;g.front(x+3,x+w-3,z,z+16,y+18.1,('black',-.1),False);a=x+4;rs=np.random.RandomState(i+int(x))
        while a<x+w-8:
            bw=rs.choice([4,5,6]);c=('leaf','maroon','navy','teal','walnut')[rs.randint(5)];hh=rs.uniform(11,14.5);g.obj(0);g.front(a,a+bw-.5,z,z+hh,y+18.4,(c,.3));g.front(a+.8,a+bw-1.3,z+hh*.55,z+hh*.7,y+18.6,('gold',.6),False);a+=bw
    g.obj();g.front(x+w/2-18,x+w/2+18,66,76,y+12,('leaf',-.2));letter('AL-QURAN',x+w/2,71,y+12.3,7.4,'yellow',6);solid(x,x+w,y,y+18,64)
rak(16,158);rak(98,158)
def gantung(x,y):
    for a in(0,70): g.obj();g.cube(x+a,y,0,3,3,62,('gold',.1));g.cube(x+a-5,y-4,0,13,12,3,('gold',-.2))
    g.obj();g.cube(x,y,60,73,3,3,('gold',.4))
    for i,c in enumerate(('white','pink','cream','lilac','white','rose')):
        u=x+8+i*11;g.obj();g.paint(u-7,u+7,y+2-58,y+2-12,lambda X,V:(np.abs(X-u)<5.2+1.1*(V-y+56)/44,c,3.8+.9*S((X-u)*1.1+.4*S(V*.2))-np.where(V>y+2-14,.5,0)),y+3+i*.1,n=(0,1,.1))
    solid(x-4,x+78,y-3,y+6,62)
gantung(664,172)
g.obj();letter('MUKENA',700,70,176,7.4,'maroon',3.)
def lekar(x,y,c='leaf'):
    for s in(-1,1): g.obj();g.line((x-7,y-1),(x+7*0+5*s,y-13),2.2,'oak',4,y+2);g.line((x+7,y-1),(x+5*s,y-13),2.2,'oak',3.6,y+2.2)
    g.obj();g.paint(x-9,x+9,y-20,y-11,lambda X,V:((V>y-19+np.abs(X-x)*.25)&(V<y-12+np.abs(X-x)*.25)&(np.abs(X-x)<8.5),'white',np.where(np.abs(X-x)<.7,2.5,np.where((V.astype(int)%2==0)&(np.abs(X-x)<7)&(np.abs(X-x)>1.5),4.,5.2))),y+3,n=(0,.6,.8));solid(x-8,x+8,y-5,y+2,14)
lekar(208,250);lekar(262,262);lekar(470,226)
g.obj();g.cube(622,214,0,34,20,34,('leaf',-.1),('leaf',.3));g.front(625,653,8,28,234.1,('gold',.1));g.obj(0);g.front(627,651,10,26,234.2,('leaf',-.5),False);letter('INFAQ',639,20,234.4,8.4,'yellow',6);g.front(633,645,11,12.4,234.4,('black',0),False);g.obj(0);g.top(632,646,222,225,34.1,('black',-.5),False);solid(622,656,214,234,34)
for x,y in((604,252),(674,252)): pass
plantpot(22,300,'teal','zig',9,8);plantpot(738,300,'teal','zig',13,8);plantpot(318,20,'teal','zig',15,7)
# =============================================== chandeliers
def lampu(x,y,z,r=36):
    g.obj(0);g.line((x,y-z-60),(x,y-z),1.1,'gold',4,y+40);g.obj();
    for rr,dz,n in((r,0,14),(r*.58,13,9)):
        for i in range(60): a=i/60*2*pi;g.ball(x+np.cos(a)*rr,y-z-dz+np.sin(a)*rr*.30,1.5,'gold',4.4-1.2*np.sin(a)*-.4,y+38+np.sin(a)*2)
        g.gr=LAMPG
        for i in range(n): a=(i+.5)/n*2*pi;X=x+np.cos(a)*rr;V=y-z-dz+np.sin(a)*rr*.30;g.ball(X,V-3.6,2.3,'glow',5.8,y+41+np.sin(a)*2,.95)
        g.gr=0
    for s in(-1,1): g.line((x+s*r,y-z),(x,y-z-30),.7,'gold',4,y+38)
    g.ball(x,y-z+9,3.4,'gold',5,y+42);g.ball(x,y-z+4,4.6,'gold',4.4,y+41.5)
lampu(268,70,104);lampu(492+60,70,104) if 0 else lampu(566,76,104,34)
kopitiam_mat(330,430,D-20,D-4,'leaf','gold','ASSALAMUALAIKUM');frontwall(326,434,'white','gold')
MORE=[[0,0,W,10]]
if __name__=='__main__':
    from PIL import Image
    g.ao();g.outline();c,a=g.color();c[~a]=(18,10,22);Image.fromarray(c).save('../out/masjid.png')
