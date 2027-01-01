"""Inside the minimarket: coolers, shelves, till, freezer."""
import numpy as np
from core import *
import core,props
from props import *
W,D,WH=600,222,112;OX,OY=20,122;NAME='mart'
g=G(640,360,OX,OY);use(g);COOL,TUBE,SGN=2,3,5
Hhi=np.zeros((D+40,W+40));Hlo=Hhi.copy();F=0
exec(open('_townfn.py').read())
SOL=[];solid=lambda *a:SOL.append(a)
def wallm(X,V,lx,lv,w,h,w3=None):
    z=V/K;r=full(X,'white');t=.05+.2*(vn(X*.02,V*.03,5)-.5)+np.where((X+V)%2==0,.04,-.04);r,t=mix(r,t,(z>95)&(z<101),'blue',.2);r,t=mix(r,t,(z>101)&(z<103),'yellow',.4);r,t=mix(r,t,(z>93)&(z<95),'maroon',.3);return r,t,0
def fl(X,Y,lx,lv,w,h,w3=None):
    s=40;a=np.mod(X,s);b=np.mod(Y,s);i=X//s;j=Y//s;t=-1.15+(h2(i,j,8)-.5)*.22+.25*(vn(X*.04,Y*.06,9)-.5);r=full(X,'white');q=np.abs(np.mod(X+Y*1.3,170)-60)<16;t=t+q*.22;t=np.where((a==0)|(b==0),-2.1,t)+np.where((a==1)|(b==1),.25,0);d=(np.minimum(a,s-a)+np.minimum(b,s-b))<6;r,t=mix(r,t,d,'blue',-1.2);return r,t,0
g.obj(0);g.front(0,W,0,WH,0,wallm,False);g.top(0,W,0,D,0,fl,False);g.obj(2);g.cube(0,0,0,W,2,6,('blue',-.3),('white',.3));g.cube(0,0,107,W,6,5,('white',.1),('white',.4))
def goods2(x0,x1,z,Y,hm,seed,cols): goods(x0,x1,z,Y,hm,seed,cols)
# ------------------------------------------------ coolers
C0,C1=14,216
g.obj();g.cube(C0,0,0,C1-C0,22,94,('white',.1),('white',.4));g.obj(0);g.front(C0+4,C1-4,6,78,22.1,lambda X,V,lx,lv,w,h,w3=None:(full(X,'navy'),.6+1.3*(lv/h),.38),False)
for zz,sd in((8,1),(25,2),(42,3),(59,4)):
    g.obj(0);g.front(C0+5,C1-5,zz-1.6,zz,22.6,('metal',1.),False)
    rs=np.random.RandomState(sd+40);x=C0+7
    while x<C1-10:
        c=('leaf','orange','pink','blue','maroon','yellow','teal','oak','white')[rs.randint(9)];n=rs.randint(3,6)
        for _ in range(n):
            if x>C1-11: break
            h=13 if sd%2 else 11.5;X0=x
            def bt(X,V): z=(22.9-zz-V)/h*-1+0;u=np.abs(X-X0-2.2);q=(22.9-zz-V)/h;hw=np.where(q<.68,2.,np.where(q<.8,2.-.9*(q-.68)/.12,1.05));return (u<hw)&(q>0)&(q<1),np.where(q>.9,R('white'),np.where((q>.22)&(q<.5),R('white' if c!='white' else 'blue'),R(c))),4.3-.55*(X-X0-2.2)+.5*(np.abs(X-X0-1.3)<.4),.30
            g.obj(2);g.paint(x,x+4.6,22.9-zz-h,22.9-zz,bt,22.9);x+=4.9
        x+=1.2
for i in range(6):
    x=C0+3+i*(C1-C0-6)/5;g.obj();g.front(x-1.5,x+1.5,4,80,24,('metal',.7));
    if i<5: g.front(x+4,x+5.6,34,54,25,('metal',1.2),False)
g.obj();g.front(C0,C1,79,81,24,('metal',.5),False)
g.obj(0)
for i in range(5):
    x=C0+3+i*(C1-C0-6)/5;g.paint(x+2,x+37,24.2-78,24.2-6,lambda X,V:((np.abs(np.mod(X-x+(V+54)*.5,60)-20)<2.6)&(h2((X*2).astype(int),(V*2).astype(int),3)>.45),'blue',5.4,.2),24.2)
g.gr=COOL;g.obj();g.cube(C0-2,0,81,C1-C0+4,25,14,('blue',.1),('white',.5));g.front(C0,C1,82,94,25.1,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv<4,R('yellow'),R('blue')),np.where(lv<4,.5,.1),.35),False);letter('MINUMAN DINGIN',(C0+C1)/2,89,25.4,14,'white',6.2,'ink',.8);g.gr=0;solid(C0,C1,0,25,95)
# ------------------------------------------------ wall shelves with noodles and snacks
S0,S1=226,404
g.obj();g.cube(S0,0,0,S1-S0,16,6,('metal',0),('metal',.3));g.front(S0,S1,6,82,2,('metal',-.9),False)
for i,z in enumerate((6,25,44,63)):
    g.obj();g.cube(S0,2,z-2,S1-S0,13,2,('white',.2),('metal',.3));g.obj(0);g.front(S0,S1,z-3.6,z-.2,15.3,lambda X,V,lx,lv,w,h,w3=None:(np.where((lx%26>3)&(lx%26<17),R('yellow'),R('white')),.4-np.where((lx%26>5)&(lx%26<15)&(lv%3==1),1.8,0),0),False)
    if i==1:   # instant noodles
        for j,x in enumerate(np.arange(S0+2,S1-12,12.6)):
            for k in range(2): c=('maroon','leaf','orange','yellow')[(j//3)%4];g.obj(2);g.front(x,x+11.6,z+k*7,z+k*7+6.6,13+k*.1,lambda X,V,lx,lv,w,h,w3=None:(np.where(np.hypot((lx-w*.62)/7,(lv-h*.45)/4)<1,R('cream'),np.where((lx<7)&(lv>3)&(lv<9),R('white'),R(c))),.35+.3*S(lx*.3)+.5*S(lx*1.3+lv)*(np.hypot((lx-w*.62)/7,(lv-h*.45)/4)<1),0))
    elif i==2: # puffed snack bags
        for j,x in enumerate(np.arange(S0+8,S1-4,13)):
            c=('yellow','pink','teal','orange','lilac','leaf')[(j//2)%6]
            def bg(X,V): u=(X-x)/6.1;q=(13.4-z-V)/15.5;e=np.abs(u)-(.86+.12*np.cos((q-.5)*5));return (e<0)&(q>0)&(q<1),np.where((np.hypot((X-x)/3.6,(q-.42)*15.5/3.2)<1),R('white'),np.where((q<.07)|(q>.93),R('metal'),R(c))),4.3-1.3*u*u-.6*u+.8*((np.abs(u+.45)<.12)&(q>.2)&(q<.8)),0
            g.obj(2);g.paint(x-7,x+7,13.4-z-16,13.4-z,bg,13.4)
    else: goods(S0+2,S1-2,z,13.5,15,80+i,('maroon','yellow','leaf','blue','pink','white','orange'))
g.obj();g.front(S0-2,S0+1,0,84,16,('metal',.3));g.front(S1-1,S1+2,0,84,16,('metal',.3));g.gr=SGN;g.obj();g.cube(S0-2,0,82,S1-S0+4,15,12,('maroon',.2),('white',.5));letter('MI INSTAN & CAMILAN',(S0+S1)/2,88,15.3,13,'yellow',6,'ink',.7);g.gr=0;solid(S0,S1,0,17,94)
# ------------------------------------------------ till
T0_,T1_=440,566
g.obj();g.cube(430,0,0,156,12,40,('white',0),('white',.4));[g.front(433+i*30.4,461+i*30.4,3,36,12.1,('blue',.2)) for i in range(5)];[g.front(458+i*30.4,459.5+i*30.4,18,26,12.4,('metal',1),False) for i in range(5)]
g.obj();g.front(430,586,48,86,2,('blue',-.9),False)
for z in(48,67): g.obj();g.cube(430,0,z-2,156,10,2,('white',.3));goods(433,584,z,10.4,13,60+z,('white','teal','pink','maroon','gold','blue'))
g.gr=SGN;letter('KASIR',506,91.5,3,15,'maroon',3);g.gr=0
def coffee(x):
    g.obj();g.cube(x,1,40,26,10,24,('black',.5),('metal',.3));g.front(x+3,x+23,54,62,11.1,('blue',1.4),False);g.obj(2);g.front(x+5,x+21,42,50,11.2,('black',-1),False);g.obj();g.sdf((x+8,x+18,8,18,40,50),[(cyl((x+13,13,40.4),2.6,6,.5,.8,3.2),('white',.5),2)])
coffee(548)
CY=92;g.obj();g.cube(T0_,70,0,T1_-T0_,CY-70,29,('white',.1),('white',.5));g.obj(0);g.front(T0_+3,T1_-3,3,26,CY+.1,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv<9,R('maroon'),np.where(lv<16,R('yellow'),R('blue'))),.1+.3*(lv/h),0),False);letter('SELAMAT BELANJA',(T0_+T1_)/2,17.6,CY+.4,13,'white',6,'ink');g.obj(2);g.cube(T0_-2,68,29,T1_-T0_+4,CY-66,3,('oak',.5),wood('oak','x',.7))
g.obj();g.cube(456,76,32,24,8,3,('black',.4));g.sdf((450,486,72,88,32,58),[(box((468,79,47),(13,1.8,9),1.4),('black',.7),2),(cap((468,78,33),(468,78,40),1.6),'black',1)]);g.front(457,479,40,54,81.2,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv>h-7,R('blue'),R('white')),np.where((lv%4==0)&(lx>4)&(lx<w*.6)|((lx>w*.7)&(lv%8<4)),-.8,1),.45),False)
g.obj();g.sdf((526,546,74,90,31,46),[(box((536,82,34),(6,5,2.4),1.2),'metal',1),(cap((536,80,35),(534,85,42),1.5),'black',2),(box((533.6,86,42.5),(2.6,3.4,2),1),'black',2)])
for i,c in enumerate(('pink','yellow','teal','maroon')): g.obj();g.cube(486+i*9,82,32,8,7,6,('white',.2),(c,.4));[g.ball(488+i*9+j*2.6,86-38.5,1.3,c,4.6,89.4+j*.1) for j in range(3)]
solid(T0_-2,T1_+2,68,CY,32);solid(428,588,0,14,86)
# ------------------------------------------------ islands
def island(x0,x1,y,sign,c,kind):
    g.obj();g.cube(x0,y-22,0,x1-x0,22,6,('blue',-.4),('metal',.2));g.cube(x0,y-16,6,x1-x0,10,38,('metal',-.3),('white',.3))
    for i,z in enumerate((6,20,34)):
        g.obj();g.cube(x0,y-14,z-2,x1-x0,13,1.8,('white',.3),('metal',.3))
        if kind=='oil' and i<2:
            for j,x in enumerate(np.arange(x0+6,x1-3,9.6)):
                c2=('gold','gold','leaf','blue','pink')[int((x-x0)//36)%5];g.obj();g.sdf((x-5,x+5,y-10,y,z,z+14),[(cyl((x,y-5,z),3.9,8.6,1,.7),(c2,.5),2),(cyl((x,y-5,z+8.4),1.5,2.8,.4,.8),'maroon' if c2=='gold' else 'white',2)]);g.front(x-2.6,x+2.6,z+2.4,z+6.4,y-1.6,('white',.4),False)
        elif kind=='roti' and i<2:
            for j,x in enumerate(np.arange(x0+8,x1-5,14)):
                g.obj();g.sdf((x-8,x+8,y-11,y+1,z,z+11),[(smin(1.5,box((x,y-5,z+3.4),(5.6,4,3.2),1.6),ell((x,y-5,z+6.6),(6,4,2.6))),lambda X,V,lx,lv,w,h,w3,j=j:(np.where(w3[2]>z+4.8,R('oak'),R('cream' if j%3 else 'rose')),.5,0),2)])
        else: goods(x0+1,x1-1,z,y-1.4,10.5,int(x0+y+z),('white','pink','lilac','blue','leaf','gold') if kind=='roti' else ('white','teal','yellow','maroon','leaf'))
    g.obj();g.cube(x0-3,y-20,0,3,20,46,('blue',0),('white',.3));g.cube(x1,y-20,0,3,20,46,('blue',0),('white',.3))
    xc=(x0+x1)/2;g.obj();g.front(xc-1,xc+1,44,50,y-10,('metal',0));g.front(xc-36,xc+36,46,57,y-9,(c,.2));letter(sign,xc,51.3,y-8.7,10,'white' if c!='yellow' else 'maroon',6 if c!='yellow' else 3);solid(x0-3,x1+3,y-22,y,46)
island(46,196,112,'DAPUR','maroon','oil');island(246,390,112,'ROTI & PERAWATAN','teal','roti')
# ------------------------------------------------ freezer, baskets, plants, mats
g.obj();g.cube(398,168,0,88,26,26,('white',.1),('white',.4));g.obj(0);g.front(401,483,4,22,194.1,lambda X,V,lx,lv,w,h,w3=None:(np.where(np.abs(lv-h*.5-5*S(lx*.09))<4,R('white'),R('pink')),.3,0),False);letter('ES KRIM',442,13,194.4,16,'maroon',3.3);g.obj(0)
g.top(402,482,171,191,26.2,lambda X,Y,lx,lv,w,h,w3=None:(np.where((lx%16<13)&(lv%14<11),np.array([R(c) for c in('pink','oak','leaf','blue','yellow','white','maroon')])[((lx//16)+(lv//14)*3)%7],R('blue')),np.where((lx%16<13)&(lv%14<11),.2+.5*((lx%16<3)|(lv%14<2)),-1.5)+.9*(np.abs(np.mod(lx+lv,70)-20)<3),.12),False)
g.obj(2);g.top(440,444,171,191,26.5,('metal',.5));solid(398,486,168,194,27)
for i in range(4): z=i*4.4;g.obj();g.sdf((208,238,176,198,z,z+14),[(sub(box((223,187,z+5),(12-i*.3,8,4.5),2),box((223,187,z+8),(10.6,6.8,6),1.5)),lambda X,V,lx,lv,w,h,w3:(np.where((np.mod(w3[0],3)<1)&(w3[2]<z+8),R('navy'),R('blue')),.4,0),1.5)]+([(cap((212,187,z+9),(223,187,z+14),.8),'black',1),(cap((223,187,z+14),(234,187,z+9),.8),'black',1)] if i==3 else []))
solid(208,238,178,196,24)
pot(28,206,0,11,15,'blue','dot');bush(28,206,15,18,36,5,'leaf',1.1,51,3.4,.8);solid(18,38,198,212,30)
pot(572,206,0,11,15,'white','band');bush(572,206,15,18,36,5,'leaf',1.1,61,3.4,.8);solid(562,582,198,212,30)
def newsp(x,y): g.obj();g.cube(x,y-10,0,38,10,5,('metal',-.2));g.front(x-1,x+39,5,48,y-8,('navy',.2));[ (g.front(x+1,x+37,6+i*13,16+i*13,y-3+i*-2,lambda X,V,lx,lv,w,h,w3=None:(np.where((lx%26)>23,R('metal'),np.where(lv>h*.62,R(('maroon','pink','blue')[(i)%3]),np.where((lx%26<12)&(lv>4),R('teal'),R('white')))),.3-np.where((lv%4==0)&(lx%26>13),1.2,0),0),False)) for i in range(3)];solid(x,x+38,y-10,y,44)
newsp(84,204)
g.obj(0);g.top(262,338,200,220,.6,lambda X,Y,lx,lv,w,h,w3=None:(np.where(np.minimum(np.minimum(lx,w-1-lx),np.minimum(lv,h-1-lv))<4,R('yellow'),R('navy')),-.9+.35*((lx+lv)%2)+.3*((lx//2)%2),0),False)
t=text('DATANG',13);
tx=text('SELAMAT DATANG',11)>0;hh,ww=tx.shape
g.top(300-ww/4,300+ww/4,210-hh/4,210+hh/4,.8,lambda X,Y,lx,lv,w,h,w3=None:(np.where(tx[np.clip(lv,0,hh-1),np.clip(lx,0,ww-1)],R('white'),R('navy')),np.where(tx[np.clip(lv,0,hh-1),np.clip(lx,0,ww-1)],.3,-.8),0),False)
g.obj();g.cube(0,D-2,0,258,4,3,('blue',0),('white',.3));g.cube(342,D-2,0,W-342,4,3,('blue',0),('white',.3))
def poster(x,z,w,h,rn,a,b,c='white'): g.obj();g.front(x,x+w,z,z+h,1.5,(rn,.3));letter(a,x+w/2,z+h*.64,1.8,11,c,6 if c=='white' else 3);letter(b,x+w/2,z+h*.3,1.8,8,c,6 if c=='white' else 3)
poster(407,50,20,28,'yellow','HEMAT','tiap hari','maroon')
MORE=[[0,0,600,12]]
if __name__=='__main__':
    from PIL import Image
    g.ao();g.outline();c,a=g.color();c[~a]=(18,10,22);Image.fromarray(c).save('../out/mart.png')
