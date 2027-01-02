"""Layers, vehicles and window frames for the travel films: python3 film.py lapis|benda|kabin (flat images, drawn by the 2D player)"""
import sys,ast,numpy as np
from core import *
import core,props
from props import *
from PIL import Image
A_=sys.argv[1];W=D=560;WH=150;F=0;BULBS=LAMPG=SGN=WIN_=SIGN=LAMPH=3;STRG=BULB=1
exec(open('_townfn.py').read());exec(open('_shopfn.py').read());exec(open('_udara.py').read())
Hhi=np.zeros((D+40,W+40));Hlo=Hhi.copy();solid=lambda *a:None;rs=np.random.RandomState(5)
_k=open('kampus.py').read();exec(_k[_k.index('def pinto'):_k.index('# =============================================== the gate')])
def kan(w,h,fn,ao=True,ol=True,dn=0):
    """paint fn on a w x h px canvas; world origin is the bottom-left corner"""
    global g;g=G(w//2,h//2,0,h//2-dn);use(g);fn(w/2,h/2)
    if ao: g.ao(rad=(2,4,8),nd=8)
    if ol: g.outline()
    c,a=g.color();a=a&(g.oid>-9)&(g.Z>-900);return np.dstack([c*a[...,None],a*255]).astype(np.uint8)
sv=lambda a,n:Image.fromarray(a).save('../site/art/'+n+'.webp',lossless=True,quality=95,method=5,exact=True)
def awan(w,h):
    for i,(x,z,r) in enumerate(((60,24,30),(190,40,22),(300,20,34),(400,44,20),(130,50,13),(350,54,11))):
        R_=np.random.RandomState(40+i);b=[(x+R_.uniform(-1.5,1.5)*r,z+R_.uniform(-.1,.42)*r,r*R_.uniform(.34,.62)) for _ in range(13)]
        def f(X,V):
            m=np.zeros(X.shape,bool);t=np.zeros(X.shape);q=np.full(X.shape,-9.)
            for bx,bz,br in b:
                d=np.hypot((X-bx)/br,(V+bz)/(br*.78));k=d<1;nz=np.sqrt(np.clip(1-d*d,0,1));l=3.9+1.5*((-(V+bz))/br)*.7-.5*(X-bx)/br+.7*nz;p=nz*br+bz*.15;up=k&(p>q);t=np.where(up,l,t);q=np.where(up,p,q);m|=k
            flat=(-V>z-r*.34);return m&flat,np.where(t>3.4,R('white'),np.where(t>2.6,R('lilac'),R('blue'))),np.where(t>3.4,np.clip(t+.9,4,6.4),np.where(t>2.6,t+2.3,t+2.6))+.3*(vn(X*.12,V*.16,8)-.5),0,(0,0,1)
        g.obj(0);g.paint(x-r*2.6,x+r*2.6,-z-r*1.5,-z+r*.4,f,0)
def punggung(w,b,a,sc,rn,t,Y,sd,rg=3): g.obj(0);g.paint(0,w,-200,0,lambda X,V:(-V<b+a*((vn(X*sc+sd,0*X,sd)-.3)+.3*(vn(X*sc*5,0*X,sd+1)-.5))+rg*(vn(X*.5,0*X,sd+2)-.5),rn,t+.9*(vn(X*.06,V*.09,sd+4)-.5)+.5*(vn(X*.35,V*.4,sd+5)-.5)+.012*(-V-b),0,(0,0,1)),Y)
def bukit(w,h): punggung(w,40,34,.012,'lilac',3.7,-9,11);punggung(w,24,24,.02,'teal',3.3,-8,12);punggung(w,12,14,.03,'leaf',2.7,-7,13,4)
def gunung(w,h):
    for xm,hh,ww in((140,84,150),(340,62,120)):
        def f(X,V): u=np.abs(X-xm)/ww;z=-V;e=hh*np.clip(1-u,0,1)**1.7+2.4*(vn(X*.09,0*X,4)-.5)*(u<.9);ash=z>hh*(.62+.5*(vn(X*.07,0*X,6)-.5));return (z<e)&~(z>hh*.98-1.5),np.where(ash,R('metal'),R('lilac')),3.8-.6*np.clip((X-xm)/ww*6,-1,1)*np.clip(z/hh*1.6,0,1)+.9*(vn((X-xm)*.05/(1.15-z/hh*.8),z*.012,7)-.5)+.4*ash,0,(0,0,1)
        g.obj(0);g.paint(0,w,-h,0,f,-9+xm*.001)
    g.obj(0);g.paint(140,186,-h,-76,lambda X,V:(vn((X-140)*.07+1,V*.11,9)*np.exp(-np.hypot((X-156)/22,(V+88+.3*(X-140))/8)**2)>.26,'white',4.6,0,(0,0,1)),-8.9);punggung(w,14,16,.025,'leaf',2.9,-8,23,4)
def kotajauh(w,h):
    punggung(w,16,12,.03,'sage',2.9,-9,31,4);x=-8;i=0
    while x<w:
        ww=rs.uniform(18,34);hh=rs.uniform(16,34)+(26 if i%6==2 else 0);c=('cream','white','mint','sand','pink','blue')[i%6]
        g.obj();g.front(x,x+ww,0,hh,-6+i*.01,lambda X,V,lx,lv,a,b,w3=None:(np.where((lx%10>3)&(lx%10<8)&(lv%14>5)&(lv%14<11),R('glow' if i%3 else 'navy'),R(c)),np.where((lx%10>3)&(lx%10<8)&(lv%14>5)&(lv%14<11),0 if i%3 else .6,-.3)-.5*(lx>a*.7)*((lx%10<=3)),0))
        if hh<40: rooftile(x-3,x+ww+3,hh,-5.9+i*.01,hh+9,-7,7,7,'terra',i)
        x+=ww+rs.uniform(-3,7);i+=1
    for i in range(22): leaves(i*21+rs.uniform(-6,6),-rs.uniform(4,8),12,8,-3+i*.01,'leaf' if i%3 else 'sage',22,4,1.8,2.8,90+i)
def laut(w,h):
    punggung(w,46,9,.02,'teal',3.9,-9,51,2)
    def f(X,V): z=-V/44.;q=S(V*(1.6-z*.9)+2.2*S(X*.05)+3*vn(X*.03,V*.2,5));return (-V<44),np.where(z>.55,R('blue'),np.where(z>.2,R('teal'),R('laut'))),3.4+.5*q-.7*(1-z)+1.6*(h2(X//3,V,7)>.985)*(z<.9),0,(0,0,1)
    g.obj(0);g.paint(0,w,-44,0,f,-8)
    for x,s in((110,1),(300,.7)): g.obj();g.paint(x-16*s,x+16*s,-30,-20,lambda X,V:((V>-26)&(V<-21)&(np.abs(X-x)<(12-(V+26)*1.)*s),'maroon',3.8),-4);g.paint(x-10*s,x+10*s,-30-22*s,-26,lambda X,V:((X>x-1)&(X-x<(V+26+22*s)*.45*1)|(np.abs(X-x+.5)<.7),'white',5),-4)
def sawah(w,h):
    def f(X,V):
        z=-V;r_=np.floor(z/7+.5*S(X*.016)+.3*vn(X*.01,0*X,3));q=(z/7+.5*S(X*.016)+.3*vn(X*.01,0*X,3))%1;ed=q<.16;c=np.mod(r_*3+np.floor((X+r_*37)/95),4);return z<32,np.where(ed,R('walnut'),np.where(c==0,R('grass'),np.where(c==1,R('leaf'),np.where(c==2,R('yellow'),R('blue'))))),np.where(ed,2.4,np.where(c==3,4.2,3.2+.7*S(X*1.6+r_)*.5+.5*(h2(X,V,4)-.5)-.5*(c==2))),0,(0,0,1)
    g.obj(0);g.paint(0,w,-34,0,f,-9)
    for x,hh,l,sd in((50,62,7,1),(76,50,-6,2),(214,66,-8,3),(330,58,8,4),(352,70,6,5)): palm(x,-5,hh,l,sd,.72,False,-5)
    for x in(140,404): g.obj();g.front(x-15,x+15,6,20,-5,('cream',-.1));g.front(x-4,x+4,6,16,-4.9,('walnut',0));rooftile(x-20,x+20,20,-4,32,-7,9,9,'terra',int(x))
    for i in range(16): leaves(i*29+rs.uniform(-8,8),-4,13,7,-2+i*.01,'leaf' if i%3 else 'sage',26,4,1.8,3.,150+i)
def jalanf(w,h):
    g.obj(0);g.front(0,w,0,30,-9,lambda X,V,lx,lv,a,b,w3=None:(np.where((lv>b-6)|(lv<5),R('white'),np.where((np.abs(lv-b*.48)<2)&(np.mod(X,100)<52),R('white'),R('road'))),np.where((lv>b-6)&(lv<=b)|(lv<5)|((np.abs(lv-b*.48)<2)&(np.mod(X,100)<52)),-.7,-1.7+.5*(vn(X*.03,V*.2,3)-.5)+.3*(h2(X,V,5)-.5)),0),False)
    g.obj(0);g.front(0,w,30,38,-9.1,('grass',-.6),False)
    for i in range(int(w/50)+1): g.obj();g.cube(i*50+4,-9,32,3,2,11,('white',.2));g.front(i*50+4,i*50+7,38,41,-6.9,('maroon',.3),False)
    g.obj();g.cube(0,-8,38,w,1.6,3,('metal',.3),('metal',.8))
def rel(w,h):
    def f(X,V,lx,lv,a,b,w3=None): return np.where(h2(X//3,V//2,4)>.5,R('metal'),R('paving')),-.9+1.1*(h2(X//3,V//2,7)-.5)-.5*(lv<8),0
    g.obj(0);g.front(0,w,0,20,-9,f,False)
    for i in range(int(w/16)+1): g.obj();g.cube(i*16,-8.8,7,8,3,3,('walnut',-.2),('walnut',.2))
    for z in(11,15): g.obj();g.cube(0,-5,z,w,1.5,2,('metal',.2),('white',.2))
    for i in range(int(w/112)+1): x=i*112+20;g.obj();g.front(x-1.2,x+1.2,18,h-2,-12,('metal',-.3));g.front(x,x+20,h-9,h-7.4,-12,('metal',-.1))
    g.obj(0);g.front(0,w,h-5,h-4.3,-12.1,('ink',2),False)
def sungai(w,h): pass
def hutan(w,h):
    punggung(w,96,40,.016,'teal',2.3,-9,71,5);punggung(w,66,34,.022,'leaf',1.7,-8,72,5)
    R_=np.random.RandomState(77)
    for i in range(15): x=i*31+R_.uniform(-9,9);hh=R_.uniform(54,92);g.obj();g.front(x-1.8,x+1.8,4,hh,-6.5+i*.01,('walnut',-.4),False);[leaves(x+R_.uniform(-13,13),-hh+q*9,24-q*3,15,-6+i*.03+q*.01,'leaf' if (i+q)%3 else 'sage',30,4,2.,3.3,200+i*5+q) for q in range(3)]
    for x,hh,l,sd in((40,66,7,1),(128,78,-6,2),(236,60,8,3),(318,82,-7,4),(410,64,6,5)): palm(x,-5,hh,l,sd,.8,False,-5)
    for i in range(22): leaves(i*21+R_.uniform(-7,7),-R_.uniform(4,10),17,10,-3+i*.01,('leaf','grass','sage')[i%3],28,4,1.8,3.1,300+i)
def objek(fn,w,h,y0=8): return lambda a,b:fn(a/2,y0)
def kereta(w,h):
    y=6
    for k in range(3):
        x0=6+k*150;x1=x0+146
        def b(X,V,lx,lv,a,b_,w3=None):
            q=lv/b_;wi=(q>.48)&(q<.78)&(lx>34)&(lx<a-30)&(np.mod(lx-34,38)<31);dr=((lx>8)&(lx<28)|(lx>a-26)&(lx<a-6))&(q>.16)&(q<.84);r=np.where(wi|(dr&(q>.48)&(q<.78)&(np.mod(lx,20)>4)),R('navy'),np.where((q>.30)&(q<.38),R('orange'),np.where(q<.30,R('teal'),R('white'))));return r,np.where(wi,.6+1.1*(np.mod(lx+lv*.8,44)<12),.35-.5*(q>.93)-.8*(dr&((lx%2)<0))-np.where((np.abs(lx-8)<1)|(np.abs(lx-28)<1)|(np.abs(lx-a+26)<1)|(np.abs(lx-a+6)<1),.9,0)),.5*wi
        g.obj();nose=k==2
        g.cube(x0,y-14,9,(146 if not nose else 112),16,43,b,('metal',.3))
        if nose:
            def n(X,V): u=(X-x0-112)/36;z=(-(V-y-2)-9)/43;e=np.clip(1-u**2.2,0,1)**.5;m=(u>=0)&(u<1)&(z>0)&(z<.25+.75*e);gl=(z>.46)&(z<.86*e+.05)&(u>.22)&(u<.86);return m,np.where(gl,R('navy'),np.where((z>.30)&(z<.38),R('orange'),np.where(z<=.30,R('teal'),R('white')))),np.where(gl,3.4+1.2*(np.mod(X*2+V*2,18)<5),4.3-.9*u),0
            g.obj();g.paint(x0+112,x0+150,y-60,y,n,y+2);g.gr=3;g.ball(x0+142,y-16,2.4,'glow',6,y+3,1);g.gr=0
        for u in(22,40,104,(122 if not nose else 96)): g.obj();g.sdf((x0+u-9,x0+u+9,y-4,y+6,0,16),[(torus((x0+u,y,6.5),4.4,1.9,1),('black',.3),1),(ell((x0+u,y+.4,6.5),(2.2,1.4,2.2)),('metal',.5),2)])
        g.obj();g.front(x0+12,x0+134,4,9,y-1,('black',0))
def kapal(w,h):
    x=w/2;y=6
    def hull(X,V): z=-(V-y);u=(X-x);m=(z>0)&(z<30)&(u>-104+(30-z)*.3)&(u<98+z*.55);return m,np.where(z<9,R('maroon'),np.where((z>22)&(z<25),R('blue'),R('white'))),4.3-.5*(u>60)-.3*(np.mod(X,26)<.7)+.2*(z/30),0
    g.obj();g.paint(x-120,x+124,y-30,y,hull,y)
    for a,b,z0,z1 in((-88,70,30,46),(-76,52,46,61),(10,48,61,74)):
        g.obj();g.cube(x+a,y-10,z0,b-a,9,z1-z0,lambda X,V,lx,lv,w_,h_,w3=None:(np.where((lv>h_*.34)&(lv<h_*.74)&(np.mod(lx,17)<11)&(lx>6)&(lx<w_-6),R('navy'),R('white')),np.where((lv>h_*.34)&(lv<h_*.74)&(np.mod(lx,17)<11),.9,.3),0),('blue',.6))
    g.obj();g.cube(x-50,y-9,61,20,8,20,('blue',.1),('black',.3));g.front(x-50,x-30,71,75,y-.9,('yellow',.3),False);g.line((x+26,y-76),(x+26,y-98),1.3,'metal',4,y);g.front(x+27,x+39,90,97,y,lambda X,V,lx,lv,a,b,w3=None:(np.where(lv>b/2,R('maroon'),R('white')),.3,0),False);letter('KMP ANEUK LAOT',x+10,16,y+.4,11,'navy',2)
def jeep(x,y):
    rn='leaf';B=(x-70,x+70,y-16,y+18,0,58)
    g.obj();g.sdf(B,[(smin(3,box((x,y,24),(50,13,9),3),box((x+34,y,27),(20,12.6,8),3)),lambda X,V,lx,lv,w,h,w3:(np.where(w3[2]<17,R('black'),R(rn)),.2,0),2),(box((x-14,y,50),(34,12.6,2),1.4),(rn,.5),1.5),(box((x+55,y,16),(2.6,13,2.6),1.4),('black',.3),1.5),(ell((x+54,y+8,26),(2.4,3.4,3.4)),'glow',2),(torus((x-54,y+2,28),7.4,3.2,0),('black',.2),1)]+[(torus((x+u,y+11,11),7.6,3.6,1),('black',.1),1) for u in(-32,34)]+[(ell((x+u,y+12.5,11),(5,2,5)),('metal',.5),2) for u in(-32,34)],110)
    for a in(-46,-22,2,18): g.obj();g.sdf(B,[(cap((x+a,y+12,32),(x+a-(0 if a<18 else -4)*.0-(4 if a==18 else 0),y+12,50),1.3),(rn,.1),2)])
def mobilf(a,b): mobil_(a/2,16,'white',1,'mpv',1.12)
def kabin(kind):
    """inside of a plane, car or train, seen from the next seat: a wall with openings"""
    def fn(w,h):
        cx=w/2
        if kind=='pesawat': op=[(cx+d,92,27,35,.0) for d in(-124,0,124)]
        if kind=='mobil': op=[(cx-74,98,66,31,0),(cx+84,98,70,31,0)]
        if kind=='kereta': op=[(cx,92,96,40,0),(cx-190,92,74,40,0),(cx+190,92,74,40,0)]
        ex=2.6 if kind=='pesawat' else 6.
        def d(X,V):
            m=np.full(X.shape,9.)
            for ox,oz,ow,oh,_ in op: m=np.minimum(m,(np.abs((X-ox)/ow)**ex+np.abs((-V-oz)/oh)**ex)**(1/ex))
            return m
        sc=min(o[2] for o in op);wl={'pesawat':'cream','mobil':'black','kereta':'white'}[kind]
        def wall(X,V):
            q=d(X,V);z=-V;fr=q<1+4.5/sc;fr2=q<1+9./sc
            if kind=='pesawat': r=np.where(fr2,R('white'),np.where(z<46,R('blue'),R('cream')));t=np.where(fr,3.2,np.where(fr2,5.1,4.4-.5*(z<46)+.25*(vn(X*.04,V*.05,3)-.5)-np.where(np.abs(np.mod(X-cx,124)-62)<.7,1.,0)-.02*np.clip(60-z,0,60)))
            elif kind=='mobil': r=np.where(fr2,R('black'),np.where(z>134,R('cream'),np.where(z<62,R('walnut'),R('black'))));t=np.where(fr,2.2,np.where(z>134,3.7,np.where(z<62,3.0+.3*(vn(X*.3,V*.3,4)-.5)-np.where(np.abs(z-58)<.8,1.,0),3.1)))
            else: r=np.where(fr2,R('metal'),np.where(z<44,R('teal'),np.where(z>138,R('metal'),R('white'))));t=np.where(fr,3.,np.where(fr2,4.8,4.5-.8*(z<44)+.2*(vn(X*.04,V*.05,3)-.5)-np.where(np.abs(z-44)<.7,1.,0)))
            return q>1,r,t,0,(0,0,1)
        g.obj();g.paint(0,w,-h,0,wall,0)
        if kind=='pesawat':
            for ox,oz,ow,oh,_ in op: g.obj();g.paint(ox-ow,ox+ow,-oz-oh,-oz-oh*.55,lambda X,V:((np.abs((X-ox)/ow)**2.6+np.abs((-V-oz)/oh)**2.6<1)&(-V>oz+oh*(.72 if ox!=cx else .9)),'white',4.2-np.where(np.abs(-V-oz-oh*.75)<1,1,0)),.5)
            g.obj();g.cube(0,0,136,w,16,20,('white',.0),('white',.4));[ (g.obj(),g.front(cx-170+i*85,cx-120+i*85,139,149,16.2,('metal',.2))) for i in range(5)];g.gr=3
            for i in range(5): g.obj(3);g.ball(cx-145+i*85,16-144-0,2.,'glow',6,17,1)
            g.gr=0
        if kind=='mobil':
            g.obj();g.cube(cx+1,0,58,8,3,80,('black',.2));g.obj();g.cube(cx-150,1,40,64,6,9,('black',.3),('black',.6));g.cube(cx+62,1,40,64,6,9,('black',.3),('black',.6));g.obj();g.sdf((cx-40,cx-10,0,10,30,60),[(box((cx-25,3,46),(10,2.2,3),1.6),('metal',.5),2)]);g.obj();g.cube(0,0,138,w,10,14,('cream',-.3),('cream',.2))
        if kind=='kereta':
            g.obj();g.cube(0,0,138,w,18,4,('metal',.2),('metal',.8))
            for i in range(9): koper_(30+i*52+rs.uniform(-9,9),12,('maroon','teal','navy','orange','walnut','pink')[i%6],8+rs.uniform(0,3),22,142) if i%2==0 else None
            for s in(-1,1): g.obj();g.paint(cx+s*100-15,cx+s*100+15,-136,-48,lambda X,V:(np.abs(X-cx-s*100)<13-3*S(np.clip((V+136)/88,0,1)*pi),'maroon',3.6+.9*S(X*1.1)-.3*S(V*.05)),2)
            g.obj();g.cube(cx-34,0,46,68,15,3,wood('oak','x',.3),wood('oak','x',.7));cup(cx-16,10,49);g.obj();g.sdf((cx+6,cx+22,4,16,49,62),[(box((cx+14,10,52),(6,4,3),1),('yellow',.4),2)])
        # seat backs along the bottom edge
        rn={'pesawat':'navy','mobil':'walnut','kereta':'teal'}[kind]
        for s in(-1,1):
            x=cx+s*62;g.obj();g.sdf((x-40,x+40,0,24,-30,96),[(smin(5,box((x,10,14),(36,6,56),12),box((x,11,76),(23,6,13),7)),lambda X,V,lx,lv,a,b,w3:(np.where(w3[2]>66,R('white'),R(rn)),.2-.6*(np.abs(np.abs(w3[0]-x)-26)<.7),0),1.5)])
    return fn
if A_=='lapis':
    L=[('awan',130,awan),('bukit',150,bukit),('gunung',210,gunung),('kota',150,kotajauh),('laut',116,laut),('sawah',170,sawah),('jalan',90,jalanf),('rel',150,rel),('hutan',230,hutan)];o=[];y=0
    for n,h,f in L: a=kan(900,h,f,f not in(awan,bukit,gunung,laut),f not in(awan,bukit,gunung,laut));o.append(a);print("%s:[0,%d,900,%d],"%(n,y,h),end='');y+=h
    sv(np.vstack(o),'film_lapis')
if A_=='benda':
    fl=dict(door=False,sh=False,gear=False);tk=dict(door=False,sh=False)
    L=[('atr',580,300,lambda a,b:pesawat(a/2,20,'atr',18,1.1,1,'white','maroon','maroon','ACEH AIR',**fl)),('atrg',580,300,lambda a,b:pesawat(a/2,20,'atr',18,1.1,1,'white','maroon','maroon','ACEH AIR',**tk)),
       ('jet',680,330,lambda a,b:pesawat(a/2,20,'jet',24,1.04,1,'white','blue','blue','NUSANTARA',**fl)),('jetg',680,330,lambda a,b:pesawat(a/2,20,'jet',20,1.04,1,'white','blue','blue','NUSANTARA',**tk)),
       ('mobil',320,170,mobilf),('kereta',920,150,kereta),('kapal',520,270,kapal),('jeep',300,190,lambda a,b:jeep(a/2,18))];o=[];y=0
    for n,w,h,f in L: a=kan(w,h,f,True,True,30 if n!='kereta' else 12);b=np.zeros((h,920,4),np.uint8);b[:,:w]=a;o.append(b);print("%s:[0,%d,%d,%d],"%(n,y,w,h),end='');y+=h
    sv(np.vstack(o),'film_benda')
if A_=='kabin': sv(np.vstack([kan(900,300,kabin(k)) for k in('pesawat','mobil','kereta')]),'film_kabin')
im=Image.open('../site/art/film_'+A_+'.webp');b=Image.new('RGB',im.size,(120,170,225));b.paste(im,(0,0),im);b.save('../out/film_'+A_+'.png')
