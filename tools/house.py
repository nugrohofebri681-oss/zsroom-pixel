"""The family house: sitting room, television corner, dining table and kitchen, in one long open space."""
import numpy as np
from core import *
import core,props
from props import *
W,D,WH=860,236,112;OX,OY=20,122;NAME='rumah'
g=G(900,372,OX,OY);use(g);TV,PEND,KIT,DIM,STOVE,STAND=4,2,3,6,5,7
KX=622  # kitchen starts here
# =============================================== shell
def wallm(X,V,lx,lv,w,h,w3=None):
    t=.05+.30*(vn(X*.02,V*.03,5)-.5)+.25*(vn(X*.2,V*.2,6)-.5)+np.where((X+V)%2==0,.05,-.05);r=full(X,'cream')
    # stencilled Pinto Aceh border under the ceiling
    q=(V>=178)&(V<202);a=np.abs(np.mod(X,48)-24);b=V-190;d=a*.55+np.abs(b);r,t=mix(r,t,q&(np.abs(d-9)<1),'terra',-.2);r,t=mix(r,t,q&(d<4.6),'maroon',.2);r,t=mix(r,t,q&(d<1.8),'gold',.6);r,t=mix(r,t,q&(np.abs(d-13.2)<.8),'sage',.3);r,t=mix(r,t,(np.abs(b)==12),'terra',-.3)
    return r,t-np.where(V>204,.5,0),0
def wains(X,V,lx,lv,w,h,w3=None):
    t=-.15+.3*(vn(X*.25,V*.02,6)-.5);p=np.mod(X,16);t=t+np.where(p==0,-1.5,np.where(p==1,.7,np.where(p==15,-.5,0)))+.3*S(p*.4);return full(X,'mint'),t,0
def splash(X,V,lx,lv,w,h,w3=None):
    s=20;a=np.mod(X,s);b=np.mod(V,s);i=X//s;j=V//s;r=full(X,'white');t=-.1+(h2(i,j,4)-.5)*.5-np.where((a==0)|(b==0),1.6,0)+np.where((a==1)|(b==1),.4,0)
    k=(i+j)%2==0;u=a-10.5;v=b-10.5;d=np.hypot(u,v);an=np.arctan2(v,u);pe=d<3.6+2.6*np.cos(an*4);r,t=mix(r,t,k&pe,'blue',-.4);r,t=mix(r,t,k&(d<1.7),'gold',.3);c=(np.minimum(a,s-a)+np.minimum(b,s-b))<4.5;r,t=mix(r,t,c&(a>0)&(b>0),'blue',-.7);return r,t,0
def floorm(X,Y,lx,lv,w,h,w3=None):
    r,t,_=tiles('tegel',24,-1.0,1.3,.3)(X,Y,lx,lv,w,h);s=48;a=np.mod(X,s)-24;b=np.mod(Y,s)-24;c=np.minimum(np.abs(a+.5),24)+0;p=np.hypot(24-np.abs(a+.5),24-np.abs(b+.5))
    # small cream cabochon where four tiles meet
    q=(24-np.abs(a+.5))+(24-np.abs(b+.5));r,t=mix(r,t,q<9,'cream',-1.3-.9*(q>7)+.3*(q<3));r,t=mix(r,t,q<3.2,'maroon',-.9);return r,t,0
def kitf(X,Y,lx,lv,w,h,w3=None):
    s=24;a=np.mod(X,s);b=np.mod(Y,s);i=X//s;j=Y//s;k=(i+j)%2==0;t=np.where(k,-1.35,-1.5)+(h2(i,j,8)-.5)*.35+.4*(vn(X*.07,Y*.07,9)-.5);r=np.where(k,R('cream'),R('mint'));t=np.where((a==0)|(b==0),-2.6,t)+np.where((a==1)|(b==1),.3,0);return r,t,0
g.obj(0);g.front(0,W,34,104,0,wallm,False);g.front(0,W,0,34,0,wains,False);g.front(KX,W,34,92,.05,splash,False)
g.top(0,KX,0,D,0,floorm,False);g.top(KX,W,0,D,0,kitf,False)
def edge(X,Y,lx,lv,w,h,w3=None): return full(X,'maroon'),-1.2+.5*((Y//6)%2)-(lx==0)*.8+(lx==1)*.5,0
g.top(KX-3,KX+1,0,D,.05,edge,False)
g.obj(2);g.cube(0,0,0,W,2.5,5,wood('oak','x',-.2));g.cube(0,0,5,W,1.5,1.2,('oak',.3));g.cube(0,0,32.5,W,1.5,1,('cream',-.3));g.cube(0,0,33.5,W,3,2,('cream',.2))
g.cube(0,0,102,W,2,1.5,('cream',-.3));g.cube(0,0,103.5,W,4,3.5,('cream',0));g.front(0,W,104,106,4.1,dent,False);g.cube(0,0,107,W,6.5,5,wood('oak','x',.3))
# post and beam between the dining corner and the kitchen
g.obj();g.cube(KX-5,0,0,8,8,104,wood('oak','z',.3));g.obj(2);g.cube(KX-7,0,0,12,10,7,wood('oak','x',0));g.cube(KX-7,0,97,12,10,7,wood('oak','x',.4))
# =============================================== windows
WIN=[(56,168,50,98),(706,790,56,96)]
def window(x0,x1,z0,z1,rn,vl,sill=True):
    g.obj(2);g.front(x0-6,x1+6,z0-4,z1+6,1.2,wood('oak','x',.2));g.front(x0-3,x1+3,z0-2,z1+3,1.5,wood('oak','x',-.5));g.gr=GLASS;g.obj(0);g.front(x0,x1,z0,z1,1.55,('blue',0),False);g.gr=0;g.obj(2);w=x1-x0
    for u in(1/3,2/3): x=x0+w*u-1;g.front(x,x+2.4,z0,z1,2.4,wood('oak','z',.3))
    # wrought iron grille, as on most houses here
    for i in range(1,int(w/8)): g.front(x0+i*8-.2,x0+i*8+.4,z0,z1,2.1,('black',.2),False)
    zc=(z0+z1)/2;g.obj(0)
    for i in range(3):
        cx=x0+w*(i+.5)/3
        g.paint(cx-9,cx+9,2.1-zc-9,2.1-zc+9,lambda X,V:((np.abs(np.hypot((X-cx)/1.,(V-2.1+zc))-6.5)<.35)|(np.abs(np.abs(X-cx)+np.abs(V-2.1+zc)-6.5)<.45),'black',3.2),2.15)
    if sill: g.obj();g.cube(x0-10,0,z0-7,w+20,8,3.5,wood('oak','x',.15))
window(*WIN[0],'sage',1);window(*WIN[1],'rose',1)
curtain(34,76,False,36,103,'mint',Y=8,lace='white');curtain(148,190,True,36,103,'mint',Y=8,lace='white',seed=2);valance(36,188,102,9.5,'mint',6,7)
g.obj();g.sdf((24,200,3,12,98,108),[(cap((30,7,103),(194,7,103),1.2),'gold',2),(ell((28.5,7,103),(3,3,3)),'gold',2),(ell((195.5,7,103),(3,3,3)),'gold',2)])
valance(698,798,99,6.5,'rose',8,6)
# =============================================== pictures, clock, calendar
def pinto(X,V,lx,lv,w,h,w3=None):
    u=np.abs(lx-w/2+.5);v=lv-h/2+.5;r=full(X,'plum');t=-1.3+.2*(vn(X*.2,V*.2,2)-.5);d=np.hypot(u/1.15,v)
    for q in(np.abs(d-15)<1.1,(np.abs(u*.9+np.abs(v)-11)<1.1),np.abs(np.hypot(u-9,v-5)-4.2)<.8,np.abs(np.hypot(u-9,v+5)-4.2)<.8,(u<1)&(np.abs(v)<17),(np.hypot(u,v)<3.4),np.abs(np.hypot(u-4,v-11)-3)<.7): r,t=mix(r,t,q,'gold',.3+.03*v-.03*(lx-w/2))
    return r,t,0
def pframe(x,z,w,h,rn,fill,Y=2.4): g.obj();g.front(x,x+w,z,z+h,Y,wood(rn,'x',.3));g.front(x+1.5,x+w-1.5,z+1.5,z+h-1.5,Y+.05,('gold',0));g.front(x+2.5,x+w-2.5,z+2.5,z+h-2.5,Y+.1,fill,False)
def family(X,V,lx,lv,w,h,w3=None):
    u=lx/w;v=lv/h;r=full(X,'teal');t=3.4-1.6+1.*v+.4*S(u*5)
    for cx,top,sk,hd,cl in((.24,.66,.10,'plum','maroon'),(.52,.74,.11,'fhair','navy'),(.78,.58,.095,'hair','pink')):
        q=(np.abs(u-cx)<.15-.08*np.clip(v-top+.2,0,1))&(v<top-.12);r,t=mix(r,t,q,cl,-.6+.6*S(lx*.9+cx*9)-(u>cx+.06)*.7);d=np.hypot((u-cx)*w,(v-top)*h);r,t=mix(r,t,d<sk*w*1.35,hd,-1.2);r,t=mix(r,t,(d<sk*w)&(v<top+.05),'skin',.3);r,t=mix(r,t,(np.abs(np.abs(u-cx)*w-2)<.8)&(np.abs((v-top)*h+.5)<1),'hair',-3)
    return r,t,0
pframe(206,66,30,26,'walnut',family);pframe(14,70,15,20,'gold',scene('sea'));pframe(14,46,15,18,'gold',scene('candi'))
pframe(456,62,30,34,'gold',pinto)
def clock(x,z,Y=3):
    def f(X,SY):
        u=X-x;v=Y-SY-z;d=np.hypot(u,v);a=np.arctan2(v,u);r=np.where(d>9,R('walnut'),R('white'));t=np.where(d>9,3.2+.05*(v-u)*3+np.where(np.abs(d-9.4)<.4,-1.6,0),5.6-.3*d/9);tk=(d>6.7)&(d<8.3)&(np.abs(np.mod(a*6/pi+.5,1)-.5)*d<.45);r,t=mix(r,t,tk,'maroon',2)
        def hand(an,l): p=u*np.cos(an)+v*np.sin(an);q=-u*np.sin(an)+v*np.cos(an);return (p>-1)&(p<l)&(np.abs(q)<.5)
        r,t=mix(r,t,hand(2.2,5)|hand(.35,7),'ink',.8);r,t=mix(r,t,d<1,'gold',5);return d<11.5,r,t
    g.obj();g.paint(x-13,x+13,Y-z-13,Y-z+13,f,Y,n=(0,1,0))
clock(501,84)
def cal(X,V,lx,lv,w,h,w3=None):
    r=full(X,'white');t=.1-.2*(lv/h);q=lv>h*.56;r,t=mix(r,t,q,'teal',.2+1.5*(lv/h-.5)+.5*S(lx*.5));m=q&(lv<h*.56+5+5*np.abs(S(lx*.16)));r,t=mix(r,t,m,'leaf',-1);s=np.hypot(lx-w*.7,lv-h*.84)<3.5;r,t=mix(r,t,s,'glow',1.5)
    c=(~q)&(lv>3)&(lv<h*.44)&(lv%4<2)&(lx%5<3)&(lx>3)&(lx<w-3);r,t=mix(r,t,c,'navy',-1);r,t=mix(r,t,c&(lx>w-8),'maroon',-.2);r,t=mix(r,t,(~q)&(lv>=h*.46),'maroon',-.5);return r,t,0
g.obj();g.front(578,598,54,88,2,('walnut',-.5));g.front(579,597,54,87,2.3,cal,False);g.obj(3);g.ball(588,2.4-88.5,1.1,'gold',5,3)
# =============================================== bedroom door with Zila's name on it
def door(xc,rn,trim,Y=3.2,H=92):
    def d(X,SY):
        z=Y-SY;u=X-xc;r=full(X,rn);t=wood(rn,'z',3.6,0,0,.5)((X*K).astype(int),(z*K).astype(int),0,0,0,0)[1]
        for a,b in((7,38),(44,84)):
            for cx in(-10.5,10.5): e=np.minimum(8.5-np.abs(u-cx),np.minimum(z-a,b-z));tl=((b-z)<=e+.01)|((u-cx+8.5)<=e+.01);t=t+np.where((e>0)&(e<.55),np.where(tl,-1.9,1.1),0)+np.where((e>.55)&(e<1.1),np.where(tl,-.8,.5),0)+np.where((e>2.4)&(e<3.),np.where(tl,1.,-1.1),0)+np.where(e>3,.25,0)
        return (np.abs(u)<22.5)&(z<H)&(z>0),r,t
    def fr(X,SY): z=Y-SY;u=X-xc;q=np.maximum(np.abs(u)-22.5,z-H);return (q<5.5)&(z>0)&(z<H+6),trim,4.1+np.where(q<.6,-2.2,0)+np.where((q>1.2)&(q<1.8),.9,0)+np.where((q>3.2)&(q<3.7),-1.3,0)+np.where((q>3.7)&(q<4.3),.8,0)+np.where(q>5,-1.,0)
    g.obj();g.paint(xc-30,xc+30,Y-H-8,Y,fr,Y,n=(0,1,0));g.obj(2);g.paint(xc-24,xc+24,Y-H-2,Y,d,Y+.2,n=(0,1,0));g.obj(3);g.ball(xc+17.5,Y-44,1.9,'gold',5,5);g.ball(xc+17.5,Y-38,.5,'ink',0,5)
door(282,'rose','cream')
g.obj();g.front(268,296,66,78,4,('white',.3));letter('ZILA',282,72,4.1,13,'maroon',3.6)
g.obj(3);g.line((270,4-78),(282,4-85),.5,'gold',4,4);g.line((294,4-78),(282,4-85),.5,'gold',4,4)
for x,c in((267,'pink'),(297,'pink'),(282,'white')): flower(x,4-79+(c=='white')*-6,2.6,c,5)
g.leaf(270,4-77,2.6,6,1.6,'leaf',3.6,4.6);g.leaf(294,4-77,.5,6,1.6,'leaf',3.9,4.6)
door(545,'teal','cream')
g.obj();g.front(533,557,66,77,4,('white',.3));letter('MANDI',545,71.5,4.1,9,'teal',2.6);g.obj(3);g.line((535,4-77),(545,4-83),.5,'gold',4,4);g.line((555,4-77),(545,4-83),.5,'gold',4,4)
# =============================================== carved teak sofa
def cush(x,y,z,w,d,h,rn,pat=True,t=0):
    def f(P): X,Y,Z=(P[0]-x)/w,(P[1]-y)/d,(P[2]-z)/h;return box((x,y,z),(w,d,h),min(h,d)*.8)(P)-.7*np.cos(np.clip(X,-1,1)*pi/2)*np.cos(np.clip(Y if d>h else Z,-1,1)*pi/2)
    def m(A,B,lx,lv,ww,hh,w3):
        a,b,c,n=w3;v=(b if d>h else c);r=full(a,rn);tt=t+np.where((A+B)%2==0,.07,-.07)
        if pat:
            i=np.floor(a/9);j=np.floor((v+4.5*(i%2))/9);u=np.mod(a,9)-4.5;q=np.mod(v+4.5*(i%2),9)-4.5;dd=np.hypot(u,q);an=np.arctan2(q,u);r,tt=mix(r,tt,dd<2.1+.9*np.cos(an*5+i),'cream',-.1-.4*(dd>1.8));r,tt=mix(r,tt,dd<.8,'gold',.3);r,tt=mix(r,tt,(np.hypot(np.abs(u)-3.2,q-2.4)<.9),'sage',-.4)
        e=np.maximum(np.abs(a-x)/w,np.maximum(np.abs(b-y)/d,np.abs(c-z)/h));return r,tt,0
    g.obj();g.sdf((x-w-2,x+w+2,y-d-2,y+d+2,z-h-2,z+h+3),[(f,m,.5)],110)
def sofa(x0,x1,y0,rn='maroon'):
    w=x1-x0;c=(x0+x1)/2;wd=wood('walnut','x',.6);g.obj()
    g.sdf((x0-4,x1+4,y0-2,y0+6,8,64),[(lambda P:np.maximum(box((c,y0+2,32),(w/2,2,26),1.2)(P),(P[2]-(50+6.5*np.cos(np.clip((P[0]-c)/(w/2),-1,1)*pi/2)+1.6*np.abs(S((P[0]-c)*pi/21))))*.8),wd,.8)])
    g.obj(3)
    for i in range(-2,3): flower(c+i*13,y0+4-51-5*np.cos(i*.5),1.9,'gold',y0+6,'walnut',6,4.2)
    g.obj();g.cube(x0+2,y0+4,7,w-4,30,7,wood('walnut','x',.3));g.obj(2);g.front(x0+6,x1-6,8.5,12.5,y0+34.1,wood('walnut','x',-.6))
    n=3;cw=(w-16)/n
    for i in range(n): cush(x0+8+cw*(i+.5),y0+8.5,33,cw/2-.5,4.2,12.5,rn)
    for i in range(n): cush(x0+8+cw*(i+.5),y0+20,17.5,cw/2-.3,14,4.2,rn)
    for x in(x0+3,x1-3):
        g.obj();g.sdf((x-6,x+6,y0,y0+42,0,40),[(cap((x,y0+5,31),(x,y0+34,31),2.6),wd,1),(ell((x,y0+36,31),(3.6,3.4,3.6)),wd,1.2),(cap((x,y0+35,1),(x,y0+35,30),2.4,2.),wd,1),(ell((x,y0+35,16),(3.3,3.2,2.6)),wd,1),(ell((x,y0+35,2),(3,3,2)),wd,1),(cap((x,y0+12,12),(x,y0+12,30),1.3),wd,1),(cap((x,y0+20,12),(x,y0+20,30),1.3),wd,1),(cap((x,y0+28,12),(x,y0+28,30),1.3),wd,1)])
sofa(44,180,10);heart(66,31,29,7.5,'pink');cush(160,28,30,8.5,3.4,8,'gold',True)
def armch(x,y,s):  # rattan chair seen from three quarters
    def wv(X,V,lx,lv,w,h,w3): a,b,c,n=w3;return full(a,'oak'),.1+.7*S((a+b)*2.1+pi*np.floor(c/1.7))*np.abs(S(c/1.7*pi)),0
    g.obj();g.sdf((x-20,x+20,y-22,y+16,0,46),[(sub(cyl((x,y-4,3),16,38,2,.85,17.5),inter(cyl((x,y-4,15),13.5,40,1.5,.85,15),lambda P:-9-P[2]*0)),wv,.5) if 0 else (lambda P:np.maximum(sub(cyl((x,y-4,3),16.5,40,2,.85,17.5),cyl((x,y-4,15),13.6,40,2,.85,14.6))(P),(P[2]-(25+16*np.clip(.55-((P[1]-y+4)/14),0,1)**.8))*.8),wv,.5)],110);cush(x,y-2,17.5,12,10,3.2,'mint',True);cush(x,y-11,29,10,3,8,'mint',True)
armch(214,62,1)
g.obj();lampx=20
g.sdf((8,34,4,30,0,80),[(cyl((lampx,18,0),7,2,.8,.75),'walnut',1.5),(cap((lampx,18,1),(lampx,18,64),1.1),'gold',2),(ell((lampx,18,22),(2,2,2)),'gold',2)]);g.gr=STAND;g.obj()
def shade(X,V,lx,lv,w,h,w3): a,b,c,n=w3;u=(c-62)/18;q=(a-lampx)/(12.5-4*u);r=full(a,'glow');t=-1.6+.5*np.cos(np.arcsin(np.clip(q,-1,1))*13)-1.9*q*q-1.5*(u-.4)**2*3;b1=(u<.08)|(u>.93);return np.where(b1,R('maroon'),r),np.where(b1,-.3,t),np.where(b1,.4,.9)
g.sdf((4,36,4,32,58,84),[(cyl((lampx,18,62),12.5,18,.6,.75,8),shade)]);g.gr=0
# coffee table: glass jars of biscuits, as on every sitting room table in the holidays
CT=(76,150,82,112);g.obj(0);
def carpet(X,Y,lx,lv,w,h,w3=None):
    r=full(X,'teal');t=-1.5+.18*np.where((lx+lv)%2==0,1,-1)+.4*(vn(X*.05,Y*.05,61)-.5);e=np.minimum(np.minimum(lx,w-1-lx),np.minimum(lv,h-1-lv));cx=np.abs(lx-w/2+.5);cy=np.abs(lv-h/2+.5)
    for lo,hi,rn,tt in((0,3,'maroon',-1.6),(3,5,'gold',-1.3),(5,22,'maroon',-1.3),(22,24,'gold',-1.4)): r,t=mix(r,t,(e>=lo)&(e<hi),rn,tt+.15*np.where((lx+lv)%2==0,1,-1))
    a=np.where(np.minimum(lx,w-1-lx)<np.minimum(lv,h-1-lv),lv,lx);p=np.abs(np.mod(a,20)-10);q=(e>6)&(e<21)&(p*.8+np.abs(e-13.5)<7);r,t=mix(r,t,q,'cream',-1.3);r,t=mix(r,t,q&(p*.8+np.abs(e-13.5)<4),'teal',-1.4)
    d=cx*.45+cy
    for lo,hi,rn,tt in((34,37,'gold',-1.4),(20,34,'maroon',-1.3),(18,20,'gold',-1.4),(8,18,'cream',-1.5),(0,8,'maroon',-1.1)): r,t=mix(r,t,(d>=lo)&(d<hi)&(e>24),rn,tt+.15*np.where((lx+lv)%2==0,1,-1))
    gx=np.mod(lx,26)-13;gy=np.mod(lv+13*((lx//26)%2),26)-13;f=np.hypot(gx,gy)<3.2+1.6*np.cos(np.arctan2(gy,gx)*5);r,t=mix(r,t,f&(d>40)&(e>26),'rose',-1.3);return r,t,0
g.top(40,192,62,134,1,carpet,False)
for y in np.arange(62.5,134,1.5):
    for s,x in((-1,40),(1,192)): g.line((x,y-1),(x+s*(2.8+.5*S(y*5)),y-.7),.6,'cream',4.2+.6*S(y*7),y+.5)
legs((80,146),(86,108),14,'walnut',2.2);g.obj();g.sdf((70,156,76,118,13,21),[(box((113,97,17),(39,17.5,2),1.5),wood('walnut','x',.5,13,2),.7)])
tz=19
g.obj(0);g.top(94,132,86,109,tz+.1,lambda X,V,lx,lv,w,h,w3=None:(np.where(np.minimum(np.minimum(lx,w-1-lx),np.minimum(lv,h-1-lv))<5,R('white'),R('rose')),np.where(np.minimum(np.minimum(lx,w-1-lx),np.minimum(lv,h-1-lv))<5,-.3-1.5*((lx%4<2)&(lv%4<2)),-.2+np.where((lx//4+lv//4)%2==0,.3,-.1)),0),False)
def jar(x,y,z,r,h,rn,lid):
    def m(X,V,lx,lv,w,hh,w3):
        a,b,c,n=w3;u=(c-z)/h;q=u<.72;i=np.floor((a-x)/2.3+.5*np.floor((c-z)/2));bl=np.hypot(np.mod(a-x+1.15*np.floor((c-z)/2),2.3)-1.15,np.mod(c-z,2)-1);rr=np.where(q,R(rn),R('blue'));t=np.where(q,.4-.9*(bl>.95)+.3*h2(i,np.floor((c-z)/2),3),.9);t=np.where(np.abs(a-x+r*.5)<.5,6-4.2,t);rr=np.where(np.abs(a-x+r*.5)<.5,R('white'),rr);return rr,t,0
    g.obj();g.sdf((x-r-1,x+r+1,y-r,y+r,z,z+h+5),[(cyl((x,y,z),r,h,.9,.8),m,1.5),(cyl((x,y,z+h-.4),r+.3,2.,.6,.8),lid,2),(ell((x,y,z+h+2.4),(1.2,1.1,1.2)),lid,2)])
jar(86,94,tz,4.6,9,'gold','maroon');jar(86,106,tz,4.4,7.5,'walnut','maroon');jar(140,105,tz,4.6,9,'cream','maroon')
pot(113,94,tz,4,6.5,'blue','dot');g.obj(3)
for a,l,c in((-2.2,11,'pink'),(-1.85,15,'white'),(-1.5,17,'maroon'),(-1.2,14,'pink'),(-.9,11,'white')): ex,ey=113+np.cos(a)*l,94-tz-6+np.sin(a)*l;g.line((113,94-tz-6),(ex,ey),.7,'leaf',3,94);flower(ex,ey,2.6,c,96)
for a in(-2.7,-.4): g.leaf(113,94-tz-6,a,9,2,'leaf',3.5,95)
cup(104,106,tz)
pot(198,18,0,9,13,'cream','zig');bush(198,18,13,17,36,4.6,'leaf',1.0,41,3.4,.7,split=7,stem=.35)
# =============================================== television corner
VX0,VX1=320,440
g.obj();g.cube(VX0,6,5,VX1-VX0,26,23,wood('walnut','x',.25));legs((VX0+5,VX1-5),(28,),6,'walnut',2.2);g.obj();g.sdf((VX0-5,VX1+5,0,38,26,33),[(box(((VX0+VX1)/2,19,29.6),((VX1-VX0)/2+3,15,1.8),1.5),wood('walnut','x',.7,12,1),.7)])
drawer(VX0+4,VX0+34,8,25,32,'walnut');drawer(VX1-34,VX1-4,8,25,32,'walnut');g.obj(0);g.front(VX0+38,VX1-38,8,25,32.05,lambda X,V,lx,lv,w,h,w3=None:(full(X,'walnut'),-3.+.4*(lv/h),0),False)
g.obj();g.cube(364,24,9,26,8,4,('black',.2));g.obj(3);g.ball(386,32-11,.8,'neon',5,33);g.obj();g.sdf((392,402,24,34,8,20),[(box((396.5,29,13),(4.2,2.4,4.2),1),cloth('teal'),.8)])
vz=31.2
g.obj();g.sdf((360,400,10,26,vz-1,vz+8),[(box((380,18,vz+.8),(17,5.5,.8),.6),'black',1.5),(cap((380,17,vz),(380,17,vz+6),2),'black',1)])
g.obj();g.front(346,414,vz+4,vz+46,20,('black',.4));g.front(347.5,412.5,vz+6,vz+44.5,20.05,('black',-2),False);g.gr=TV
def prog(X,V,lx,lv,w,h,w3=None):  # a cartoon kampung evening: sea, hill, sun, boat
    u=lx/w;v=lv/h;r=full(X,'orange');t=6.6-3.2*v+.25*S(lx*.1+lv*.4);s=np.hypot(lx-w*.68,lv-h*.56);r,t=mix(r,t,s<9,'glow',6.);m=v<.46+.12*S(u*7+1)+.05*S(u*19);r,t=mix(r,t,m,'lilac',2.6+1.4*v);r,t=mix(r,t,v<.36,'teal',2.8+2*v+.6*S(lx*.5+lv*1.7));r,t=mix(r,t,(v<.36)&(np.abs(lx-w*.68)<7-12*(.36-v)+2*S(lv*1.3)),'glow',4.4);r,t=mix(r,t,v<.14+.04*S(u*9),'leaf',3.)
    bx=lx-w*.3;by=lv-h*.24;r,t=mix(r,t,(np.abs(bx)<12-.5*np.abs(by-3))&(by>0)&(by<5),'walnut',2.6);r,t=mix(r,t,(bx>-1)&(bx<11-.55*by)&(by>6)&(by<22),'white',5.6);r,t=mix(r,t,(np.abs(bx+1.5)<1)&(by>4)&(by<24),'walnut',2);return r,t,.75
g.front(348,412,vz+6.5,vz+44,20.1,prog,False);g.gr=0
pframe(326,vz-.2,13,15,'gold',scene('us'),30) if 0 else None
g.obj();g.front(324,337,vz,vz+15,26,wood('oak','x',.3));g.front(325.5,335.5,vz+1.5,vz+13.5,26.1,scene('bromo'),False)
pot(427,21,vz,5,7,'pink','band');bush(427,21,vz+7,12,13,2.2,'sage',1.3,15)
# woven pandan mat with cushions, for lying around in front of the television
def tikar(X,Y,lx,lv,w,h,w3=None):
    a=(lx//4+lv//4)%2;r=full(X,'oak');t=np.where(a==0,-.55+.35*((lv%4)==1),-1.0+.3*((lx%4)==1))+.35*(vn(X*.05,Y*.07,3)-.5);e=np.minimum(np.minimum(lx,w-1-lx),np.minimum(lv,h-1-lv));k=lx//4;j=lv//4;cx=np.abs(np.mod(k,18)-9);cy=np.abs(np.mod(j,14)-7);d=cx+cy
    for q,rn,tt in(((d==7),'maroon',-.9),((d==5),'leaf',-1.),((d<2),'maroon',-.7)): r,t=mix(r,t,q&(e>14),rn,tt+.25*(a==0))
    for lo,hi,rn in((4,8,'maroon'),(8,12,'leaf')): r,t=mix(r,t,(e>=lo)&(e<hi)&(a==0),rn,-.8)
    return r,t-np.where(e<2,1,0),0
g.obj(0);g.top(312,452,92,164,.8,tikar,False)
cushion(342,126,'rose','gold');cushion(412,122,'sage','gold')
g.obj();g.cube(372,124,1,20,13,1.1,lambda X,V,lx,lv,w,h,w3=None:(np.where((lx>w*.1)&(lx<w*.9)&(lv>h*.2)&(lv<h*.5),R('maroon'),R('yellow')),-.2+0*lx,0));g.obj();g.sdf((384,394,110,120,0,6),[(box((389,115,2),(4,2.2,1.4),.8),'black',1.5)])
def fan(x,y):
    g.obj();g.sdf((x-14,x+14,y-10,y+10,0,62),[(cyl((x,y,0),9.5,2.4,1,.75),'mint',2),(cap((x,y,2),(x,y,42),1.5),'white',2),(box((x,y+1,14),(3.4,2.4,4),1),'mint',1.5),(ell((x,y-1,50),(5,6,5)),'mint',2)]);Y=y+6;cz=50
    def f(X,SY):
        u=X-x;v=Y-SY-cz;d=np.hypot(u,v);a=np.arctan2(v,u);b=(np.mod(a*3/(2*pi)+.06*d,1)<.55)&(d<11.5)&(d>2);m=(d<14.3);r=np.where(b,R('teal'),R('blue'));t=np.where(b,3.6+.8*S(a*3+1),2.6-.05*d);w_=(np.abs(np.mod(a*24/pi,1)-.5)*d/7.6<.17)|(np.abs(d-9)<.3);r,t=mix(r,t,w_,'white',5.);r,t=mix(r,t,d>13,'mint',4.6+.12*v-.12*u);r,t=mix(r,t,d<2.9,'gold',4.6+.3*v-.3*u);return m,r,t
    g.obj();g.paint(x-16,x+16,Y-cz-16,Y-cz+16,f,Y,n=(0,1,0))
fan(464,30)
# =============================================== dining table
TX,TY=526,146
def chair(x,y,back=True,front=False):
    wd=wood('oak','z',.3)
    if front:  # seen from behind: backrest nearest to us
        g.obj();g.sdf((x-13,x+13,y-22,y+4,0,23),[(box((x,y-9,19.5),(11.5,10,1.6),1.2),wood('oak','x',.3),.8)]+[(cap((x+a*10,y+b,19),(x+a*10.5,y+b*1.05,1),1.5,1.1),wd,.8) for a in(-1,1) for b in(-16,-1)])
        g.obj();g.sdf((x-13,x+13,y-4,y+4,18,48),[(cap((x-10.5,y,19),(x-11,y+1,45),1.6,1.3),wd,1),(cap((x+10.5,y,19),(x+11,y+1,45),1.6,1.3),wd,1),(box((x,y+.8,42.5),(11,1.2,3.4),1.1),wood('oak','x',.5),1),(box((x,y+.4,27),(11,1,1.5),.9),wood('oak','x',.3),1)]+[(cap((x+a*4.2,y+.4,27),(x+a*4.4,y+.8,41),1),wd,1) for a in(-1.35,-.45,.45,1.35)])
    else:
        g.obj();g.sdf((x-13,x+13,y-16,y-8,18,50),[(cap((x-10.5,y-12,19),(x-11,y-13,46),1.6,1.3),wd,1),(cap((x+10.5,y-12,19),(x+11,y-13,46),1.6,1.3),wd,1),(box((x,y-13,43.5),(11,1.2,3.6),1.1),wood('oak','x',.5),1)]+[(cap((x+a*4.2,y-12,20),(x+a*4.4,y-13,42),1),wd,1) for a in(-1.35,-.45,.45,1.35)])
        g.obj();g.sdf((x-13,x+13,y-14,y+10,0,24),[(box((x,y-2,19.5),(11.5,10,1.6),1.2),wood('oak','x',.3),.8)]+[(cap((x+a*10,y+b,19),(x+a*10.5,y+b*1.05,1),1.5,1.1),wd,.8) for a in(-1,1) for b in(-10,6)]);cush(x,y-2,22,9.5,7.5,1.6,'mint',True)
chair(500,114);chair(552,114)
def oil(X,Y,lx,lv,w,h,w3=None):  # wipe-clean floral tablecloth
    s=26;i=lx//s;gx=np.mod(lx,s)-13;gy=np.mod(lv+13*(i%2),s)-13;d=np.hypot(gx,gy);a=np.arctan2(gy,gx);r=full(X,'cream');t=-.2+.3*(vn(X*.05,Y*.06,2)-.5);c=((lx//6)+(lv//6))%2;t=t-.18*c;r,t=mix(r,t,d<4.5+2.*np.cos(a*5+i),'maroon',.2-.1*d);r,t=mix(r,t,d<1.8,'gold',.5);r,t=mix(r,t,(np.hypot(np.abs(gx)-7,gy-3)<2),'leaf',-.1);return r,t,0
g.obj();legs((488,566),(132,166),26,'oak',2.3)
def skirtm(X,V,lx,lv,w,h,w3=None):
    u=S(X*.16)*.5+S(X*.37+1)*.3;r,t,_=oil(X,V,lx,lv+20,w,h);t=t+u*1.1;k=lv<4;r,t=mix(r,t,k,'white',.2+u-1.3*((lx%6<3)&(lv<2)));return r,t-.3,0
g.obj();g.top(TX-48,TX+48,TY-22,TY+24,30,oil);
k=g.K
for xi in range((TX-48)*k,(TX+48)*k):
    z0=int((18+1.6*S(xi*.16)+1.*S(xi*.37+1))*k);V=np.arange(z0,30*k);X=np.full(V.shape,xi);r,t,_=oil(X,V,X-(TX-48)*k,V,0,0);u=np.cos(xi*.16)*.5+np.cos(xi*.37+1)*.3;t=light(u*.5,.9,.1)+t+S(xi*.16)*.5;l=V<z0+5;r=np.where(l,R('white'),r);t=np.where(l,4.9+u-1.5*((xi%5<2)&(V<z0+3)),t);g.put(X,int((TY+24)*k)-V-1,(V+.5)/k,(u*.6,.9,.1),r,t)
tb=30.2
# tudung saji: the red food cover
def saji(x,y,z,r=17,h=15):
    def m(X,V,lx,lv,w,hh,w3):
        a,b,c,n=w3;th=np.arctan2((b-y)/.7,a-x);u=(c-z)/h;p=S(th*22+u*6);q=S(th*22-u*6);rr=full(a,'maroon');t=.75+.45*p*q-np.where(p*q>.62,1.5,0);b1=(u<.14)|((u>.5)&(u<.6));rr,t=mix(rr,t,b1,'yellow',.2+.3*S(th*40));return rr,t,0
    g.obj();g.sdf((x-r-2,x+r+2,y-r,y+r,z,z+h+6),[(inter(ell((x,y,z),(r,r*.7,h)),lambda P:z-P[2]),m,1.2),(ell((x,y,z+h+1),(2,1.8,1.8)),'yellow',2)])
saji(TX+4,TY-2,tb)
def plate(x,y,z,r=6.5,rn='white'): g.obj();g.sdf((x-r-1,x+r+1,y-r,y+r,z,z+3),[(cyl((x,y,z),r,1.1,.5,.7),lambda X,V,lx,lv,w,h,w3:(np.where(np.abs(np.hypot(w3[0]-x,(w3[1]-y)/.7)-r*.78)<.45,R('teal'),R(rn)),-.35*(np.hypot(w3[0]-x,(w3[1]-y)/.7)<r*.55),0),1)])
plate(TX-30,TY-12,tb);plate(TX-28,TY+12,tb);plate(TX+34,TY+12,tb);plate(TX+34,TY-12,tb)
def jug(x,y,z): g.obj();g.sdf((x-6,x+8,y-5,y+5,z,z+16),[(cyl((x,y,z),3.6,12,.9,.8,4.1),lambda X,V,lx,lv,w,h,w3:(np.where(w3[2]-z<8,R('orange'),R('blue')),.5+np.where(np.abs(w3[0]-x+1.8)<.5,1.4,0),0),2),(torus((x+4.6,y,z+6.5),3,.7,1),('blue',.6),2),(cyl((x,y,z+11.4),4.3,1.2,.4,.8),('mint',.4),1.5)])
jug(TX-16,TY-4,tb)
def glassc(x,y,z,rn='orange'): g.obj();g.sdf((x-3,x+3,y-3,y+3,z,z+7),[(cyl((x,y,z),1.9,5.6,.4,.8,2.3),lambda X,V,lx,lv,w,h,w3:(np.where(w3[2]-z<3.6,R(rn),R('blue')),.7+np.where(np.abs(w3[0]-x+.9)<.3,1.3,0),0),2)])
glassc(TX-21,TY+13,tb);glassc(TX+26,TY+14,tb,'terra')
chair(500,196,front=True);chair(552,196,front=True)
def pendant(x,y,z,grp=PEND):
    g.obj(3);g.line((x,y-112),(x,y-z-10),.7,'black',2.5,y);g.gr=grp;g.obj();g.sdf((x-14,x+14,y-12,y+12,z-4,z+12),[(sub(cyl((x,y,z),12,9,1,.75,3.5),cyl((x,y,z-3),11,6,.6,.75,8)),lambda X,V,lx,lv,w,h,w3:(full(w3[0],'oak'),.2+.6*S(np.arctan2(w3[1]-y,w3[0]-x)*20+pi*np.floor(w3[2]/1.6)),.35),1),(ell((x,y+1,z+.5),(4.6,4,4)),lambda X,V,lx,lv,w,h,w3:(full(w3[0],'glow'),1.2,1.))]);g.gr=0
# =============================================== kitchen
CX0,CX1,CD,CH=668,850,34,33
# lower cabinets, with an open bay for the gas cylinder
g.obj(2);g.front(CX0,CX1,0,CH,6,('walnut',-3.2),False)
for a,b in((668,710),(750,850)): g.obj();g.cube(a,4,4,b-a,CD-4,CH-6,wood('mint','x',.1,0,0,.35));g.obj(0);g.front(a,b,0,4,CD-3,('black',-1.6),False)
def cdoor(x0,x1,z0,z1,Y,rn='mint',hl=True):
    def m(X,V,lx,lv,w,h,w3=None):
        r,t,_=wood(rn,'z',.35,0,2,.4)(X,V,lx,lv,w,h);e=np.minimum(np.minimum(lx,w-1-lx),np.minimum(lv,h-1-lv));tl=(h-1-lv==e)|(lx==e);t=t+np.where(e==0,np.where(tl,-1.5,-1.9),0)+np.where(e==1,np.where(tl,.9,-.4),0)+np.where(e==7,np.where(tl,-1.2,.9),0)+np.where(e==8,np.where(tl,-.5,.4),0)+np.where(e>8,.1,0)
        if hl: q=(e>9)&(lv%5<1);t=t-np.where(q,.7,0)
        return r,t,0
    g.front(x0,x1,z0,z1,Y+.05,m,False)
for a,b in((669,689),(690,709),(751,775),(776,800),(801,825),(826,849)): cdoor(a,b,5,CH-3,CD)
for x in(686.5,693,772.5,779,822.5,829): g.obj(3);g.ball(x,CD-22,1.3,'gold',5,CD+1)
g.obj();g.cube(708,4,0,3,CD-4,CH-2,('mint',0));g.cube(749,4,0,3,CD-4,CH-2,('mint',0))
def lpg(x,y):  # the three-kilo green cylinder
    def m(X,V,lx,lv,w,h,w3): a,b,c,n=w3;r=full(a,'leaf');t=.5+0*a;q=np.abs(c-9)<1.1;r,t=mix(r,t,q&(np.abs(a-x)<5),'white',.2);return r,t,0
    g.obj();g.sdf((x-11,x+11,y-9,y+9,0,26),[(smin(2,ell((x,y,9.5),(9,7.4,8.8)),cyl((x,y,2),8.6,13,3,.82)),m,2),(torus((x,y,20),4.8,.9,2,(1,.8,1)),('leaf',.6),1.5),(cap((x-4,y+2,17),(x-4.6,y+2,20),.8),('leaf',.3)),(cap((x+4,y+2,17),(x+4.6,y+2,20),.8),('leaf',.3)),(cyl((x,y,17),1.7,5,.5),'gold',2)]);g.obj(3);g.line((x,y-22),(x+12,y-31),1.1,'orange',3.4,y+1)
lpg(730,22)
def counter(X,V,lx,lv,w,h,w3): a,b,c,n=w3;q=vn(a*.5,b*.6+c,3);r=full(a,'white');t=-.35+.5*(vn(a*.08,b*.1,4)-.5)-np.where(q>.78,1.,0)+np.where(q<.14,.5,0);return r,t,0
g.obj();g.sdf((CX0-4,CX1+4,0,42,CH-3,CH+4),[(box(((CX0+CX1)/2,19,CH+.2),((CX1-CX0)/2+1,18.5,1.9),1.3),counter,.7)])
cz=CH+2.1
# stove, pan and steaming pot
g.obj();g.cube(708,10,cz,46,20,4.5,('metal',.5),('metal',.2));g.obj(3)
for x in(716,746): g.ball(x,30-cz-2,1.5,'black',3,31);g.ball(x-.3,30-cz-2.6,.5,'white',6,31.2)
for x in(720,743): g.obj();g.sdf((x-8,x+8,12,28,cz+4,cz+7),[(torus((x,20,cz+5),5.6,.7,2,(1,.75,1)),'black',1.5),(cap((x-7,20,cz+5.6),(x+7,20,cz+5.6),.6),'black',1)])
g.gr=STOVE
g.obj(0);g.paint(736,750,24-cz-9,24-cz-4,lambda X,V:((np.abs(X-743)<5.5)&(V>24-cz-5.2-1.5*np.abs(S(X*2.2))),'blue',6.3,1.),24.5);g.gr=0
g.obj();g.sdf((728,758,8,32,cz+6,cz+24),[(cyl((743,20,cz+6.5),10,11,1.4,.78),lambda X,V,lx,lv,w,h,w3:(full(w3[0],'tin'),.2+.8*np.cos((w3[0]-743)*.55)*.6,0),2.5),(cyl((743,20,cz+17),10.5,1.6,.6,.78),('tin',.6),2),(ell((743,20,cz+18.5),(9.3,7,2.6)),('tin',.4),2.5),(ell((743,20,cz+21.6),(1.5,1.4,1.3)),'black',2),(cap((731.5,20,cz+14),(734,20,cz+14),1.2),'black'),(cap((752,20,cz+14),(754.5,20,cz+14),1.2),'black')])
g.obj();g.sdf((704,738,8,40,cz+5,cz+16),[(sub(ell((720,20,cz+11),(12,9.4,6)),ell((720,20,cz+13.5),(11,8.5,6.2))),('black',.3),2.5),(sub(ell((720,20,cz+10),(9.6,7.4,3)),lambda P:P[2]-cz-11),lambda X,V,lx,lv,w,h,w3:(np.where(h2(np.floor(w3[0]/1.7),np.floor(w3[1]/1.7),4)>.5,R('maroon'),np.where(h2(np.floor(w3[0]/1.7),np.floor(w3[1]/1.7),9)>.5,R('leaf'),R('orange'))),.3,0),1.5),(cap((712,27,cz+12),(706,36,cz+13),1.1),'walnut',1)])
# sink
g.obj(0);g.top(770,800,12,31,cz+.15,lambda X,V,lx,lv,w,h,w3=None:(full(X,'tin'),np.where(np.minimum(np.minimum(lx,w-1-lx),np.minimum(lv,h-1-lv))<2,.6,-2.0+1.4*(lv/h)-.6*(lx<7)),0),False);g.ball(785,22-cz,1.6,'black',1.5,23,force=True)
g.obj();g.sdf((778,796,4,24,cz,cz+18),[(cyl((785,9,cz),2.4,2,.5,.8),'metal',2),(cap((785,9,cz+1),(785,9,cz+13),1.1),'metal',2),(cap((785,9,cz+13),(785,16,cz+14.5),1.1),'metal',2),(cap((785,16,cz+14.5),(785,18,cz+11),1.1),'metal',2),(cap((789,9,cz+3),(792,10,cz+5),.9),'metal',2)])
bottle(803,13,cz,2.4,8,'yellow','leaf');g.obj();g.sdf((803,812,20,28,cz,cz+4),[(box((807,24,cz+1.4),(3.4,2.3,1.3),.8),lambda X,V,lx,lv,w,h,w3:(np.where(w3[2]>cz+1.9,R('leaf'),R('yellow')),.2,0),.5)])
# dish rack
g.obj(3)
for i in range(6): x=818+i*3.6;g.paint(x-7,x+7,20-cz-13,20-cz+1,lambda X,V:(np.hypot((X-x)/2.6,(V-20+cz+6.6)/6.4)<1,'white' if i%2 else 'blue',5.2-.5*(X-x)-.25*(V-20+cz+6)),20+i*.1)
for x in np.arange(814,844,4): g.line((x,26-cz-1),(x,26-cz-7),.6,'metal',5,26)
g.line((813,26-cz-7),(843,26-cz-7),.8,'metal',5.6,26.1);g.line((813,26-cz-1),(843,26-cz-1),.8,'metal',5,26.1)
# rice cooker
g.obj();g.sdf((676,704,8,34,cz,cz+22),[(smin(1.5,cyl((690,20,cz+.5),10,13,2.5,.8),ell((690,20,cz+13),(10,8,5))),lambda X,V,lx,lv,w,h,w3:(np.where((w3[2]-cz>4)&(w3[2]-cz<9.5),R('rose'),R('white')),.2+np.where((np.hypot(np.mod(w3[0]-690,5)-2.5,w3[2]-cz-6.8)<1.1),1.,0),0),1.5),(cap((684,20,cz+18),(696,20,cz+18),1.1),'rose',1.5),(box((690,28,cz+4.8),(3,.8,2),.5),'black',1)]);g.obj(3);g.ball(690,29.5-cz-4.6,.7,'neon',5,31)
# wall: rail with ladles, spice shelf
g.obj();g.cube(706,0,86,1,1,1,'metal') if 0 else None
g.obj();g.cube(800,0,62,50,9,2.2,wood('oak','x',.4));g.cube(800,0,80,50,9,2.2,wood('oak','x',.4))
for i,(rn,lid) in enumerate((('maroon','gold'),('gold','maroon'),('leaf','gold'),('walnut','maroon'),('cream','gold'))): jar(805.5+i*9.6,5,64.3,3.6,8.5,rn,lid)
for i,(rn,c,h) in enumerate((('teal','gold',9),('terra','white',11),('yellow','maroon',8),('rose','white',10.5))): bottle(806+i*9.6,5,82.3,2.8,h,rn,c)
succ(845,5,85,4.4);pot(845,5,82.3,2.6,4,'white')
g.obj(3);g.line((638,3-94),(700,3-94),1.2,'metal',5,3.2)
for i,(x,k_) in enumerate(((674,'ladle'),(682,'spat'),(690,'strain'),(697.5,'whisk'))):
    Y=4;g.line((x,Y-92),(x,Y-76),.9,'metal' if i%2 else 'walnut',4.8,Y)
    if k_=='ladle': g.ball(x,Y-73.5,2.8,'metal',4.5,Y+.3,sq=.9)
    if k_=='spat': g.paint(x-3,x+3,Y-76,Y-68,lambda X,V:(np.abs(X-x)<2.3,'metal',4.8+.5*(X<x)-.8*(np.mod(X-x,1.5)<.5)),Y+.3)
    if k_=='strain': g.paint(x-4,x+4,Y-77,Y-68,lambda X,V:(np.hypot(X-x,V-Y+72.6)<3.6,'tin',4.6-1.4*((np.mod(X,1.2)<.5)|(np.mod(V,1.2)<.5))*(np.hypot(X-x,V-Y+72.6)<2.8)),Y+.3)
    if k_=='whisk': g.paint(x-3,x+3,Y-77,Y-66,lambda X,V:((np.abs(np.abs((X-x)/(2.4*np.abs(S((V-Y+77)/11*pi))+.1))-.8)<.3)|(np.abs(X-x)<.3),'metal',5),Y+.3)
# fridge with magnets
def fridge(x,y,w=34,d=30,h=84):
    c=x+w/2
    def m(X,V,lx,lv,ww,hh,w3):
        a,b,cc,n=w3;r=full(a,'mint');t=.35+.15*S(a*.3)+np.where(np.abs(cc-56)<.6,-2.3,0)+np.where(np.abs(cc-57)<.5,.9,0);return r,t,0
    g.obj();g.sdf((x-2,x+w+2,y-2,y+d+2,0,h+2),[(box((c,y+d/2,h/2+1.5),(w/2,d/2,h/2-1.5),3.2),m,1.2)],120);Y=y+d+.3;g.obj();g.sdf((x+3,x+8,Y-1,Y+4,36,76),[(cap((x+5.5,Y+1.4,40),(x+5.5,Y+1.4,52),1),'metal',2),(cap((x+5.5,Y+1.4,60),(x+5.5,Y+1.4,72),1),'metal',2)])
    g.obj();g.front(x+14,x+26,38,50,Y+.2,('white',.3));g.front(x+15,x+25,41,49,Y+.25,scene('es'),False);g.obj();g.front(x+13,x+22,24,34,Y+.2,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv%4==2,R('navy'),R('yellow')),np.where(lv%4==2,-1.5,.2)+0*lx,0),False)
    g.obj(3)
    for a,b,r in((x+20,51,'maroon'),(x+17,34.6,'pink'),(x+27,66,'gold'),(x+22,69,'pink'),(x+16,66,'blue')): g.ball(a,Y-b,1.5,r,4.8,Y+.4)
    flower(x+27,Y-27,2.6,'white',Y+.5)
fridge(628,4)
g.obj();g.sdf((630,662,6,32,83,100),[(cyl((638,19,84.5),5.4,10,1,.8),lambda X,V,lx,lv,w,h,w3:(np.where(np.mod(w3[2],3.4)<1.2,R('maroon'),R('white')),.1,0),1.5),(box((653,19,88.5),(6,5.5,4),1),cloth('terra'),.5)])
# water dispenser and broom on the right end
def galon(x,y):
    g.obj();g.sdf((x-9,x+9,y-9,y+9,0,70),[(box((x,y,20),(8,7.5,20),2),'white',1),(ell((x,y,51),(7.5,6.6,10)),lambda X,V,lx,lv,w,h,w3:(full(w3[0],'blue'),.9+.7*S(w3[2]*.9)*.6+np.where(np.abs(w3[0]-x+3.5)<.7,1.,0),0),2),(cyl((x,y,40),4,4,.5,.8),('blue',0),1)]);Y=y+8.2;g.obj(0);g.front(x-5.5,x+5.5,22,31,Y,('black',-1.2),False);g.obj(3);g.ball(x-2.5,Y-29,1.2,'maroon',4.6,Y+1);g.ball(x+2.5,Y-29,1.2,'blue',4.6,Y+1)
galon(657,22)
# low prep table with vegetables
legs((770,826),(128,146),20,'oak',2);g.obj();g.sdf((762,836,120,156,19,26),[(box((798,137,22),(33,14,1.8),1.3),wood('oak','x',.5,9,4),.7)]);pz=23.9
g.obj();g.cube(782,130,pz,24,14,1.3,wood('cream','x',-.6));g.obj();g.sdf((786,804,132,142,pz+1,pz+6),[(ell((790+i*4.,137,pz+2.6),(2.2,2.2,1.4)),('orange',.4+.2*(i%2)),1.5) for i in range(3)]);g.obj(3);g.line((806,142-pz-1),(815,139-pz-1),1.5,'metal',5.6,143);g.line((815,139-pz-1),(821,137-pz-1),2,'walnut',3,143)
def wv(x,y): return lambda X,V,lx,lv,w,h,w3:(full(w3[0],'oak'),.6*S((np.arctan2(w3[1]-y,w3[0]-x)*11)*2.4+pi*np.floor(w3[2]/1.8))*np.abs(S(w3[2]/1.8*pi))+.1,0)
g.obj();g.sdf((764,784,124,144,pz,pz+14),[(sub(cyl((774,134,pz),7,7,.8,.75,8.6),cyl((774,134,pz+4),7,5,.4,.75)),wv(774,134)),(ell((771,133,pz+7),(3.2,3,3)),('maroon',.6),2),(ell((777,135,pz+7),(3.2,3,3)),('maroon',.3),2),(ell((774,130,pz+8),(3.1,3,3)),('orange',.3),2)]);g.obj(3)
for a in(-2.,-1.6,-1.2): g.leaf(778,131-pz-8,a,10,2.2,'leaf',3.8,138,split=5)
g.obj();g.sdf((814,830,126,142,pz,pz+9),[(sub(cyl((822,134,pz),5,5,.9,.75,6),cyl((822,134,pz+2.5),5.2,5,.4,.75)),('tin',.2),2),(ell((822,134,pz+3),(4.6,3.4,2.2)),lambda X,V,lx,lv,w,h,w3:(full(w3[0],'leaf'),.3+.9*(vn(X*.9,V*.9,4)-.5),0))])
# =============================================== front edge: shoe rack, mat, plants
def capm(X,V,lx,lv,w,h,w3=None): e=np.minimum(np.minimum(lx,w-1-lx),np.minimum(lv,h-1-lv));return full(X,'terra'),-3.3+.35*(vn(X*.06,V*.06,3)-.5)+np.where(e==0,-1.,0)+np.where(e==1,1.1,0)+np.where(e==2,.5,0),0
DX0,DX1=236,300
g.obj(2);g.top(-10,0,-113,D+12,0,capm,False);g.top(W,W+10,-113,D+12,0,capm,False);g.top(-10,DX0,D,D+12,.2,capm,False);g.top(DX1,W+10,D,D+12,.2,capm,False)
def sillm(X,Y,lx,lv,w,h,w3=None): return full(X,'paving'),-.2-.9*(lv/h)+.4*(h2(X,Y,3)-.5)-np.where(lx%24==0,1.2,0),0
g.obj(0);g.top(DX0,DX1,D,D+12,0,sillm,False)
def matm(X,Y,lx,lv,w,h,w3=None):
    e=np.minimum(np.minimum(lx,w-1-lx),np.minimum(lv,h-1-lv));r=full(X,'maroon');t=-1.3+.6*(h2(X,Y,4)-.5)+.3*((lx//2+lv//2)%2);r,t=mix(r,t,(e>=3)&(e<5),'gold',-1.1);return r,t-(e==0),0
g.obj(0);g.top(242,294,212,233,1,matm,False);
mk=text('DATANG',13);h_,w_=mk.shape;yy,xx=np.nonzero(mk);g.put(268*2-w_//2+xx,222*2-2-h_//2+yy,1.05,(0,0,1),R('cream'),4.6)
g.obj();g.cube(176,218,0,48,14,20,wood('oak','x',.3));g.obj(0);g.front(178,222,2,9.5,232.05,('walnut',-3),False);g.front(178,222,11,18,232.05,('walnut',-3),False)
def shoe(x,z,rn,Y=232.3): 
    for d in(0,5.2): g.obj();g.sdf((x+d-3,x+d+3,Y-7,Y+2,z,z+6),[(smin(1,ell((x+d,Y-1.5,z+1.5),(2.2,3,1.5)),ell((x+d,Y-4,z+2.4),(2.1,2.6,2.2))),(rn,.2),1.5)])
for x,z,c in((182,2.2,'rose'),(195,2.2,'black'),(209,2.2,'navy'),(182,11.2,'maroon'),(196,11.2,'white'),(210,11.2,'oak')): shoe(x,z,c)
pot(188,224,20,4.6,6,'mint','dot');bush(188,224,26,12,12,2.,'leaf',1.3,8);g.obj();g.sdf((204,220,218,230,20,26),[(box((212,224,21.8),(6,4,1.6),1),'gold',1.5)])
g.obj(3);g.ball(210,229-22,1.2,'metal',5,231);g.line((211,228-22),(216,227-22),1,'metal',5.4,231)   # the key tray
pot(834,206,0,11,15,'terra','zig');bush(834,206,15,21,40,5.6,'leaf',1.1,51,3.4,.8,split=8,stem=.35)
pot(606,208,0,8,11,'blue','dot');bush(606,208,11,16,24,2.6,'sage',1.2,52,3.5,.7)
# sewing corner: Mamak's treadle machine
SX,SY=404,222
g.obj(0);g.paint(SX-26,SX+26,SY-26,SY,lambda X,V:((np.abs(np.mod((X-SX)*.5+(V-SY)*.35,6)-3)<.5)|(np.abs(np.mod((X-SX)*.5-(V-SY)*.35,6)-3)<.5)|(np.abs(np.abs(X-SX)-24)<1)|(np.abs(V-SY+2)<1),'black',3.),SY-2)
for a in(-25,25): g.obj();g.sdf((SX+a-4,SX+a+4,SY-22,SY+3,0,28),[(cap((SX+a,SY-19,0),(SX+a,SY-12,26),1.5),'black',2),(cap((SX+a,SY,0),(SX+a,SY-7,26),1.5),'black',2)])
g.obj();g.sdf((SX-36,SX+36,SY-28,SY+3,26,32),[(box((SX,SY-12,29),(33,12.5,1.8),1.3),wood('walnut','x',.5,5,3),.8)])
sz=30.9
g.obj();g.sdf((SX-22,SX+24,SY-22,SY-4,sz,sz+26),[(box((SX,SY-12,sz+1.6),(18,5.5,1.5),1),'black',2),(smin(3,cap((SX+13,SY-12,sz+2),(SX+13,SY-12,sz+15),3.8),cap((SX+13,SY-12,sz+16),(SX-12,SY-12,sz+16.5),3.6)),lambda X,V,lx,lv,w,h,w3:(np.where(np.abs(w3[2]-sz-16.3)<.5,R('gold'),R('black')),.5+0*w3[0],0),2.5),(cap((SX-13,SY-12,sz+3),(SX-13,SY-12,sz+15),1.4),'metal',2),(torus((SX+19.5,SY-12,sz+15),4.4,1.,0),'gold',2),(cap((SX+5,SY-12,sz+19),(SX+5,SY-12,sz+23.5),1.3),'maroon',1.5)])
g.obj();g.sdf((SX-34,SX-4,SY-14,SY+6,8,sz+5),[(disp(box((SX-19,SY-6,sz+1),(11,6,1.3),1.1),lambda P:.5*S(P[0]*.8+P[1])),cloth('rose',.2)),(disp(box((SX-20,SY+1.6,sz-7),(8.5,1.2,9),1.),lambda P:.8*S(P[0]*.9)),cloth('rose',.2))]);g.obj(3)
for i,c in enumerate(('teal','gold','maroon')): g.ball(SX+24+i*3.6,SY-8-sz-1.5,1.7,c,4.6,SY-3+i*.1)
g.obj();g.sdf((SX-10,SX+14,SY-44,SY-24,0,20),[(cyl((SX+1,SY-34,15),9,3,1.2,.8),wood('oak','x',.5),1)]+[(cap((SX+1+a*6,SY-34+b,15),(SX+1+a*8,SY-34+b*1.3,1),1.5),wood('oak','z'),1) for a in(-1,1) for b in(-4,4)])
# rice sack, mortar, Oyen's bowls
g.obj();g.sdf((812,848,44,68,0,30),[(disp(box((830,56,11),(14,9,11),5),lambda P:.9*S(P[0]*.35+P[2]*.3)),lambda X,V,lx,lv,w,h,w3:(np.where((np.abs(w3[2]-11)<4.5)&(np.abs(w3[0]-830)<8),R('leaf'),R('white')),np.where((np.floor(w3[0]/.9)+np.floor(w3[2]/.9))%2==0,.15,-.3),0),.5),(disp(ell((830,56,23),(8,5.5,3.5)),lambda P:.8*S(P[0]*1.3)),cloth('white',-.2))]);letter('BERAS',830,11,66.2,9,'white',5.6)
g.obj();g.sdf((788,812,206,224,0,12),[(sub(ell((800,215,5),(9.5,7.6,5.2)),ell((800,215,9),(8,6.2,4.5))),('metal',-.9),1),(cap((797,213,5),(806,211,11),1.8,1.3),('metal',-.6),1.5),(ell((800,216,4.6),(5,3.6,1)),('maroon',.5),1)])
for x,c,f in((640,'rose','walnut'),(655,'blue','blue')): g.obj();g.sdf((x-8,x+8,206,220,0,6),[(sub(cyl((x,213,0),6.5,4.4,.9,.75,5.4),cyl((x,213,2.4),4.4,4,.4,.75)),(c,.2),2),(cyl((x,213,0),4.6,3,.3,.75),lambda X,V,lx,lv,w,h,w3,f=f:(full(w3[0],f),(.2+1.2*(vn(X*.8,V*.8,3)-.5)) if f=='walnut' else 1.2+0*w3[0],0))])
if __name__=='__main__':
    from PIL import Image
    g.ao();g.outline();c,a=g.color();c[~a]=(18,10,22);Image.fromarray(c).save('../out/house.png')
