import numpy as np
from core import *
import core
W,D,WH=600,222,112
OX,OY=20,122
FAIRY,BED,VAN,LAP,CAND,NEON,DESK,GLASS,MIRR=1,2,3,4,5,6,7,10,11
g=G(640,360,OX,OY);S=np.sin;pi=np.pi
full=lambda X,r:np.full(np.shape(X),R(r))
def mix(r,t,m,rn,tt): return np.where(m,R(rn),r),np.where(m,tt,t)
# =============================================== shell
SPRIG=["......o.......","....ooOoo.....","...oO.@.Oo....","....oo@oo.....","..l...o...l...","..ll..s..ll...","...ll.s.ll....","....lls.l.....","......sll.....","......s.......","....l.s.......","....lls.......","......s.......",".......s......"]
SP=np.array([[{'.':0,'o':1,'O':2,'@':3,'l':4,'s':5}[c] for c in r] for r in SPRIG])
def paper(X,V,lx,lv,w,h,w3=None):
    t=np.full(X.shape,.25)+.22*(vn(X*.03,V*.03,5)-.5)+np.where((X+V)%2==0,.05,-.05)
    st=np.mod(X,48);t+=np.where(st<24,0,-.42)+np.where((st==0)|(st==24),-.45,0)+np.where((st==1)|(st==25)|(st==23)|(st==47),.28,0)
    c=X//24;yy=np.mod(V+np.where(c%2==0,0,17),34);xx=np.mod(X,24)-5;q=(xx>=0)&(xx<14)&(yy<14)
    k=np.where(q,SP[13-np.clip(yy,0,13),np.clip(xx,0,13)],0)
    r=full(X,'wall');t=t+np.choose(k,[0,.8,1.3,.4,0,0]);r,t=mix(r,t,k==4,'sage',1.4);r,t=mix(r,t,k==5,'sage',.5);r,t=mix(r,t,k==3,'gold',1.4)
    return r,t-np.where(V>192,.5*(V-192)/16,0),0
def panel(X,V,lx,lv,w,h,w3=None):
    t=np.full(X.shape,-.25)+.35*(vn(X*.25,V*.02,6)-.5);p=np.mod(X,80)
    e=np.minimum(np.minimum(p-9,70-p),np.minimum(V-17,56-V));up=(V>=55)|(p<=10)
    lit=(p>=69)|(V<=18)
    for k,a,b in((0,-1.7,1.),(1,-.9,.5),(4,.8,-.9),(5,.35,-.4)): t=t+np.where(e==k,np.where((p-9==k)|(56-V==k),a,b),0)
    t=t+np.where(e>5,.2,0)+np.where(p==0,-1.3,0)+np.where(p==1,.6,0);return full(X,'cream'),t,0
def planks(X,Y,lx,lv,w,h,w3=None):
    x=X/K;y=Y/K;row=np.floor(y/11);off=np.floor(h2(row,0*row,3)*90);seg=np.floor((x+off)/88);e=np.mod(X+off*K,88*K)
    sd=row*13.7+seg*5.13;t=(h2(row,seg,7)-.5)*1.25-1.45
    u=x*.028+sd;q=y+6*vn(u,y*.10+sd,8)+1.8*vn(u*3.3,y*.3,9);gg=S(q*1.9)+.5*S(q*4.3+1)
    t+=.30*gg-np.where(gg<-1.0,.45,0)+np.where(gg>1.15,.25,0);f2=vn(x*.25+sd,y*2.1,11);t-=np.where(f2>.8,.45,0)
    kx=h2(row,seg,21)*70+8;ky=3+h2(row,seg,22)*5;kd=np.hypot((e/K-kx)/1.9,(np.mod(y,11)-ky));t+=np.where((h2(row,seg,23)>.55)&(kd<2.6),np.where(kd<1,-1.9,.55*S(kd*5)-.4),0)
    m=np.mod(Y,11*K);t+=np.where(m==0,-2.2,0)+np.where(m==1,-.5,0)+np.where(m==2,.7,0)+np.where(m==21,-.3,0)+np.where(e==0,-2.0,0)+np.where(e==1,.5,0)
    n=((e==7)|(e==88*K-8))&((m==6)|(m==16));t-=np.where(n,1.6,0);n=((e==7)|(e==88*K-8))&((m==5)|(m==15));t+=np.where(n,.5,0)
    return full(X,'floor'),t,0
g.obj(0);g.front(0,W,34,104,0,paper,False);g.front(0,W,0,34,0,panel,False);g.top(0,W,0,D,0,planks,False)
g.obj(2);g.cube(0,0,0,W,2.5,5,('cream',-.3));g.cube(0,0,5,W,1.5,1.5,('cream',.1))
g.cube(0,0,32.5,W,1.5,1.,('cream',-.3));g.cube(0,0,33.5,W,3,2,('cream',.2))
g.cube(0,0,102,W,2,1.5,('cream',-.3));g.cube(0,0,103.5,W,4,3.5,('cream',0));
def dent(X,V,lx,lv,w,h,w3=None): return full(X,'cream'),np.where(np.mod(X,12)<7,.1,-1.9)+np.where(np.mod(X,12)==0,.7,0),0
g.front(0,W,104,106,4.1,dent,False);g.cube(0,0,107,W,6.5,5,('cream',.25))
# =============================================== window
WX0,WX1,WZ0,WZ1=170,290,46,98
g.obj(2);g.front(WX0-6,WX1+6,WZ0-4,WZ1+6,1.2,wood('oak','x',.2));g.front(WX0-3,WX1+3,WZ0-2,WZ1+3,1.5,wood('oak','x',-.5))
g.gr=GLASS;g.obj(0);g.front(WX0,WX1,WZ0,WZ1,1.55,('blue',0),False);g.gr=0;g.obj(2)
for x in(WX0+38.5,WX0+78.5): g.front(x,x+3,WZ0,WZ1,2.4,wood('oak','z',.3))
g.front(WX0,WX1,WZ0+34,WZ0+36,2.3,wood('oak','x',.4));g.front(WX0,WX1,WZ1-1.5,WZ1,2.4,('oak',-2.6),False);g.front(WX0,WX0+1,WZ0,WZ1,2.4,('oak',-2.6),False)
for x in(WX0+19,WX0+59.5,WX0+100): g.front(x,x+1,WZ0,WZ1,2.2,('oak',-.3),False)
g.obj();g.cube(WX0-10,0,WZ0-8,WX1-WX0+20,9,4,wood('oak','x',.15));g.obj(2);g.cube(WX0-8,0,WZ0-10.5,WX1-WX0+16,6,2.5,wood('oak','x',-.5))
for x in(WX0-2,WX1-3): g.sdf((x-2,x+8,0,8,26,37),[(cap((x+2.5,1,28),(x+2.5,5,36),1.4,2.4),wood('oak','z'))])
# =============================================== curtains (deep folds, lace hem, tassels)
def curtain(xl,xr,flip,zb=30):
    g.obj();k=g.K;full_=xr-xl
    Zs=np.arange(int(zb*k),int(103*k))
    for zi in Zs:
        z=(zi+.5)/k;pinch=np.exp(-((z-61)/9.5)**2);low=1/(1+np.exp((z-58)/3.))
        wd=full_*(1-.60*pinch-.20*low*(1-pinch));wd+=.6*S(z*.25);n=int(round(wd*k));x=np.arange(n);u=(x+.5)/n
        ph=u*2*pi*5.1+.7*S(z*.045+.5)+(1.1*S(z*.10+u*5))*low+.35*S(u*13+z*.03);amp=.65+.35*np.cos(u*7+z*.05)
        nx=np.cos(ph)*amp;s1=S(ph)*amp;t=light(nx*.75,np.sqrt(1-.5*nx*nx)*.8,.15)+.85*s1+.3*S(ph*2+1)-.35
        t+=-.5*(s1<-.6)+np.where((x+zi)%2==0,.06,-.06)
        t-=1.1*np.exp(-np.abs(z-61)/3.5)*(np.abs(s1)>.3)*.6
        rn=np.full(n,R('pink'))
        # small printed blossoms
        xx=np.mod(u*full_+2*S(ph)*.3,9)-4.5;zz=np.mod(z+np.floor(u*full_/9)%2*5,10)-5;d=np.hypot(xx,zz);t=np.where(d<1.1,t+1.,t);t=np.where(d<.45,t-1.6,t)
        edge=(1-u)*wd
        if z<zb+5:
            sc=zb+1.1+1.1*np.abs(S(u*full_*.9));keep=z>sc;rn[:]=R('white');t=t*.55+2.6-1.5*((np.hypot(np.mod(u*full_,3)-1.5,z-zb-3.2)<.55))
            t=np.where(np.abs(z-zb-4.7)<.4,1.8,t)
        else: keep=np.ones(n,bool)
        if 59<=z<63:
            v=(z-61)/2;tt=4.3+1.6*v+.6*S(u*wd*2.6+v*2);rn[:]=R('gold');t=tt
        else: rn=np.where((edge<1.6)&(z>=zb+5),R('white'),rn);t=np.where((edge<1.6)&(z>=zb+5),t*.5+2.5,t)
        sx=(int(xl*k)+x) if not flip else (int(xr*k)-1-x)
        g.put(sx[keep],np.full(keep.sum(),int(7*k)-zi-1),z,(nx[keep]*.7*(-1 if flip else 1),.75,.15),rn[keep],t[keep])
curtain(146,188,False);curtain(272,314,True)
for x,sg in((161,1),(299,-1)):
    g.obj(3);g.ball(x,8-58,1.7,'gold',5,8.5)
    for i in range(5): g.line((x-1.4+i*.7,8-56.5),(x-2+i*1.,8-48.5-(i%2)),.6,'gold',4.6-.5*(i%2),8.4)
g.obj();g.sdf((138,322,2,12,97,107),[(cap((144,7,102.5),(316,7,102.5),1.2),'gold',2),(ell((142,7,102.5),(3.2,3,3.2)),'gold',2),(ell((318,7,102.5),(3.2,3,3.2)),'gold',2)])
g.obj();k=g.K
for xi in range(150*k,310*k):
    x=(xi+.5)/k;q=(x-150)/160*6;f=q%1;dz=8.5+6.5*S(f*pi)**.8;n=int(dz*k);v=(np.arange(n)+.5)/n
    c=S(v*pi*3.2-.6+1.4*np.abs(f-.5));t=3.5+1.25*c+.8*(np.abs(f-.5)<.06)-1.2*(f<.05)-1.2*(f>.95)+.25*S(x*3+v*9)*.4
    lace=v>1-2.6/dz;t=np.where(lace,5.5-1.6*((xi%4<2)&(v>1-1.3/dz)),t);r=np.where(lace,R('white'),R('rose'))
    g.put(np.full(n,xi),int(9*k)-int(102*k)+np.arange(n),102-v*dz,((.5-f)*.6,.8,.25*c),r,t)
# =============================================== plants
def pot(x,y,z,r,h,rn='terra',pat=None,sq=.75):
    def m(X,V,lx,lv,w,hh,w3):
        a,b,c,n=w3;u=(c-z)/h;th=np.arctan2((b-y)/sq,a-x);rr=full(a,rn);t=.15*S(c*3)+0*a
        if pat=='zig': q=(u>.35)&(u<.62)&(np.abs(u-.48-.09*np.sign(S(th*9))*np.abs(S(th*9)))<.045);rr,t=mix(rr,t,q,'white',.2)
        if pat=='dot': q=np.hypot(np.mod(th*r,2.6)-1.3,c-z-h*.45)<.7;rr,t=mix(rr,t,q,'white',.3)
        if pat=='band': q=(u>.3)&(u<.5);rr,t=mix(rr,t,q,'maroon',.2);q=(u>.5)&(u<.55)|(u<.3)&(u>.26);rr,t=mix(rr,t,q,'gold',.3)
        return rr,t,0
    g.obj();g.sdf((x-r-2,x+r+2,y-r-2,y+r+2,z,z+h+1.5),[(cyl((x,y,z),r*.70,h-1,.9,sq,r),m,1.2),(sub(cyl((x,y,z+h-2.6),r+.7,2.6,.7,sq),cyl((x,y,z+h-1.2),r-.7,4,.3,sq)),(rn,.3),1.2),(cyl((x,y,z+h-3),r-.5,2.2,.3,sq),lambda X,V,lx,lv,w,hh,w3:(full(w3[0],'walnut'),-2+1.1*h2(X,V,3),0))])
def bush(x,y,z,n,ln,wd,rn='leaf',spread=1.25,seed=0,tb=3.6,droop=.8,split=0,stem=0):
    g.obj(3);rs=np.random.RandomState(seed);sy=y-z
    for k in range(n):
        u=(k/(n-1))*2-1;u=u if k%2 else -u;f=k/(n-1)
        a=-pi/2+u*spread+rs.uniform(-.14,.14);l=ln*(1-.30*abs(u)+rs.uniform(-.12,.14));yy=y+(f-.5)*3
        bx,by=x+u*1.6,sy
        if stem:
            sl=l*stem*rs.uniform(.7,1.2);ex,ey=bx+np.cos(a)*sl,by+np.sin(a)*sl;g.line((bx,by),(ex,ey),.8,rn,2.6,yy);bx,by=ex,ey;l*=1-stem*.4
        g.leaf(bx,by,a,l,wd*(.85+.3*rs.rand()),rn,tb+rs.uniform(-.8,.7)+(f-.6)*1.3,yy,droop*np.sign(u)*abs(u)**.6,split=split)
def succ(x,y,z,r=4,rn='sage'):
    g.obj(3)
    for rr,nn,t in((r,10,2.5),(r*.74,8,3.4),(r*.5,7,4.2),(r*.28,5,5.2)):
        for k in range(nn): g.leaf(x,y-z-1,2*pi*k/nn+rr,rr,1.25*r/5+.3,rn,t,y+2+.1*(r-rr),0,False)
def trail(x,y,z,strands,rn='leaf'):
    g.obj(3)
    for(dx,ln,ph)in strands:
        P=[(x+dx+S(i*.30+ph)*1.7*min(1,i/8),y-z+i) for i in range(ln+1)]
        for a,b in zip(P[:-1],P[1:]): g.line(a,b,.7,rn,2.1,y)
        for i in range(1,ln,2):
            sd=1 if(i//2)%2 else -1;g.leaf(P[i][0],P[i][1],.55 if sd>0 else pi-.55,4.4-1.6*i/ln,1.35,rn,3.5+.7*((i//2)%3-1),y+.3,.5*sd)
def flower(x,sy,r,rn,Y,c='gold',n=5,t=4.6):
    for k in range(n): a=2*pi*k/n-1.57;g.ball(x+np.cos(a)*r*.62,sy+np.sin(a)*r*.62,r*.52,rn,t+.5*(k in(0,1,4)),Y,sq=.95)
    g.ball(x,sy,r*.34,c,5,Y+.2)
pot(190,5,42,5,7,'cream','zig');bush(190,5,49,11,13,2.5,'leaf',1.25,3)
pot(211,5,42,4,5.5,'terra');succ(211,5,48.5,5)
pot(252,5,42,3.6,5,'blue','dot');g.obj(3)
for a,l in((-1.9,9),(-1.5,12),(-1.15,10),(-1.7,7)): ex,ey=252+np.cos(a)*l,-42+np.sin(a)*l;g.line((252,-42),(ex,ey),.7,'leaf',3,5);flower(ex,ey,2.1,'lilac',6)
g.leaf(252,-42,-2.5,7,1.5,'leaf',3.5,6,-.4);g.leaf(252,-42,-.6,7,1.5,'leaf',3.9,6,.4)
pot(271,5,42,5,7,'pink','dot');bush(271,5,49,15,12.5,1.5,'sage',1.35,5)
# =============================================== fairy lights
def fairy(xs,z0,sag,Y=3.2):
    g.obj(0);n=0
    for a,b in zip(xs[:-1],xs[1:]):
        f=lambda x:z0-sag*4*((x-a)/(b-a))*(1-(x-a)/(b-a));P=np.arange(a,b+.1,2)
        for p,q in zip(P[:-1],P[1:]): g.line((p,Y-f(p)),(q,Y-f(q)),.55,'walnut',1.2,Y)
        for x in np.arange(a+5,b-2,8.4):
            sy=Y-f(x);g.gr=0;g.line((x,sy),(x,sy+1.2),.9,'gold',2.5,Y+.1);g.gr=FAIRY
            g.paint(x-2,x+2,sy+.8,sy+5,lambda X,V:(((X-x)/1.05)**2+((V-sy-2.6)/1.6)**2<1,'glow',6.6-2.1*np.hypot((X-x+.3)/1.05,(V-sy-2.2)/1.6),1.),Y+.2);g.gr=0
    for x in xs: g.ball(x,Y-z0,1.,'gold',4.5,Y+.3)
fairy([3,48,98,144],101,9);fairy([316,362,410],101,8);fairy([512,552,597],101,7)
# =============================================== shelf, books
def spine(rn,t,i,wf,hf):
    def f(X,V,lx,lv,w,h,w3=None):
        u=(lx+.5)/w;tt=t+.9*np.cos((u-.35)*2.6)-.6+np.where((X+V)%2==0,.06,-.06);r=full(X,rn)
        for z,rr,d in(((.14,'gold',.3),(.84,'gold',.3)) if i%3 else ((.10,'gold',.2),(.16,'gold',.2),(.80,'gold',.2),(.90,'gold',.2))): 
            q=np.abs(lv-int(z*h))<1;r,tt=mix(r,tt,q,rr,d+.8*np.cos((u-.35)*2.6)-.5)
        if i%3==1 and w>6: q=(u>.25)&(u<.8)&(lv>h*.42)&(lv<h*.68);r,tt=mix(r,tt,q,'cream',-.3);q=q&(lv%3==0)&(u>.35)&(u<.7);tt=np.where(q,tt-2.2,tt)
        if i%3==2 and w>6: q=np.abs(u-.5)*w*.9+np.abs(lv-h*.52)<3.4;r,tt=mix(r,tt,q,'gold',.4)
        return r,tt,0
    return f
def books(x,Y,z,specs,d=8,seed=0):
    for i,(w,h,rn,t)in enumerate(specs):
        g.obj(2);g.top(x,x+w,Y-d,Y,z+h,('cream',-.5),False);g.top(x,x+.5,Y-d,Y,z+h,(rn,.4),False);g.top(x+w-.5,x+w,Y-d,Y,z+h,(rn,-.6),False);g.front(x,x+w,z,z+h,Y,spine(rn,t,i+seed,w,h));x+=w
    return x
g.obj();g.cube(15,0,74,76,12,2.6,wood('walnut','x',.5));g.obj(2);g.front(16,90,72.4,74,10,wood('walnut','x',-.4))
for x in(25,80): g.obj();g.sdf((x-4,x+5,0,12,58,76),[(cap((x,1,60),(x,1,73),1.1),'gold',1.5),(torus((x,5,69.5),4.,.8,0),('gold',-.4),1.5)])
books(19,10,76.6,[(4.5,15,'maroon',0),(4,12.5,'pink',0),(5.5,16,'navy',.3),(4,14,'teal',0),(5,15,'rose',0),(3.5,12,'gold',-.4)])
pot(54,6,76.6,4.6,6,'cream','band');bush(54,6,82.6,13,12,2.1,'leaf',1.4,8)
pot(75,6,76.6,3.8,5.5,'rose','dot');trail(75,9,83,[(-4,22,0),(-1,31,1),(2,26,3.),(5,17,2.5)],'sage');bush(75,8,82,7,7,1.7,'sage',1.5,9)
# framed botanical
def frame(x,z,w,h,rn,fill): g.obj();g.front(x,x+w,z,z+h,2.4,wood(rn,'x',.3));g.front(x+1.5,x+w-1.5,z+1.5,z+h-1.5,2.45,('gold',0));g.front(x+2.5,x+w-2.5,z+2.5,z+h-2.5,2.5,fill,False)
frame(103,64,24,30,'walnut',lambda X,V,lx,lv,w,h,w3=None:(full(X,'cream'),.9+.3*(vn(X*.1,V*.1,3)-.5)-np.where((lx<2)|(lv>h-3),1.2,0),0))
g.obj(0);g.line((115,2.6-69),(115,2.6-86),.7,'leaf',2.4,3)
for i in range(6):
    for sd in(-1,1): g.leaf(115,2.6-71-i*2.6,-pi/2+sd*.95,7.5-i*.75,1.35,'leaf' if i%2 else 'sage',3.3+.2*i,3.1,sd*-.3)
# polaroids with tiny travel memories
def scene(kind):
    def f(X,V,lx,lv,w,h,w3=None):
        u=lx/w;v=lv/h;r=full(X,'blue');t=3.+1.6*(1-v)+.2*S(u*9)
        if kind=='sea':
            r=full(X,'orange');t=6.2-2.6*v;s=np.hypot((u-.62)*w,(v-.5)*h);r,t=mix(r,t,s<3.2,'glow',6.4);r,t=mix(r,t,v<.46,'teal',2.6+2*v+np.where((np.abs(u-.62)<.14+.1*S(lv*2))&(lv%2==0),3,0)+.6*S(lx*.9+lv*2.));r,t=mix(r,t,v<.17+.05*S(u*6),'cream',4.9)
        if kind=='bromo':
            r=full(X,'orange');t=6-3*v;m=.60-np.abs(u-.38)*.9;m=np.minimum(m,.5);r,t=mix(r,t,v<m,'lilac',2.1+1.5*(u<.38)+.7*S(u*40+v*8));m2=.38-np.abs(u-.78)*.9;r,t=mix(r,t,v<m2,'lilac',1.3+.8*S(u*50));r,t=mix(r,t,v<.2+.05*S(u*8),'navy',1.7+2*v);r,t=mix(r,t,(np.hypot((u-.4)*w,(v-.62)*h)<2.6),'white',4.6)
        if kind=='candi':
            t=5.4-1.5*v;m=(v<.80-np.abs(u-.5)*1.5)|((v<.35)&(np.abs(u-.5)<.42));r,t=mix(r,t,m,'metal',2.2+1.2*(u<.5)+.8*(lv%3==0)-.5*(lx%3==0));r,t=mix(r,t,v<.12,'leaf',3.6)
        if kind=='es':
            r=full(X,'pink');t=5.4+.5*v;c=(np.abs(u-.5)<v*.36)&(v<.5);r,t=mix(r,t,c,'oak',4.2+.8*((lx+lv)%4==0)-.8*((lx-lv)%4==0));
            for cy,rr in((.52,.25),(.66,.20),(.78,.13),(.86,.07)): q=np.hypot((u-.5)*w,(v-cy)*h*.95)<rr*w;r,t=mix(r,t,q,'white',5.9-1.6*(u>.56)-.8*(v<cy-.05))
        if kind=='us':
            r=full(X,'teal');t=5.2-1.2*v
            for cx,hr,cl in((.33,'hair','maroon'),(.69,'fhair','cream')):
                r,t=mix(r,t,(np.abs(u-cx)<.19)&(v<.34-np.abs(u-cx)*.3),cl,3.9);d=np.hypot((u-cx)*w,(v-.54)*h);r,t=mix(r,t,d<.24*w,hr,3.2+.9*(v>.64));r,t=mix(r,t,(d<.18*w)&(v<.55),'skin',5.1)
                r,t=mix(r,t,(np.abs(np.abs(u-cx)*w-1.7)<.6)&(np.abs(v-.48)*h<1.),'hair',.6)
        return r,t,0
    return f
def pola(x,z,kind,w=12,h=14,tilt=0):
    g.obj();g.front(x,x+w,z,z+h,2.2,('white',.4));g.front(x+1,x+w-1,z+3,z+h-1,2.25,scene(kind),False);g.obj(3);g.ball(x+w/2,2-z-h+.5,1.2,'maroon',4.6,3)
for x,z,kd in((318,80,'sea'),(333,82,'us'),(317,63,'bromo'),(332,65,'es'),(324,46,'candi')): pola(x,z,kd)
# =============================================== bed
BX0,BX1=12,92;bc=52
def hb(P):  # carved arched headboard
    x,y,z=P;top=47+10*np.sqrt(np.clip(1-((x-bc)/37.)**2,0,1))+1.5*np.exp(-((x-bc)/5)**2)
    return np.maximum(np.maximum(np.abs(x-bc)-38.5,np.abs(y-4.5)-2.),(z-top)*.75)
def hbm(X,V,lx,lv,w,h,w3):
    x,y,z,n=w3;r,t,e=wood('walnut','x',.5)(X,V,0,0,0,0,w3);top=47+10*np.sqrt(np.clip(1-((x-bc)/37.)**2,0,1));d=top-z
    t=t+np.where((d>3)&(d<3.7),-1.6,0)+np.where((d>2.3)&(d<3),.8,0)+np.where((d>8)&(d<8.7)&(np.abs(x-bc)<33),-1.7,0)+np.where((d>8.7)&(d<9.4)&(np.abs(x-bc)<33),.6,0)
    p=(d>9.4)&(np.abs(x-bc)<32.5);t=t+np.where(p,-.55-np.where(np.mod(x-bc+50,8)<.6,1.3,0)+np.where((np.mod(x-bc+50,8)>.6)&(np.mod(x-bc+50,8)<1.2),.6,0),0)
    for s in(-1,1):  # carved heart + scroll
        q=np.hypot((x-bc-s*1.3),(z-50.6))-1.6;t=t+np.where(np.abs(q)<.35,-1.1,0)
        a=np.hypot(x-bc-s*12,z-50.2);t=t+np.where(np.abs(np.mod(a-np.arctan2(z-50.2,s*(x-bc-s*12))*.45,1.6)-.8)<.28,np.where(a<4,-1.,0),0)
    return r,t,0
g.obj();g.sdf((BX0,BX1,1,8,0,61),[(hb,hbm)])
def post(x,y,h):
    wd=wood('walnut','z',.5);g.obj();g.sdf((x-5,x+5,y-5,y+5,0,h+10),[(cyl((x,y,0),2.6,h,.8,.9),wd,.8),(ell((x,y,3),(3.6,3.2,2.4)),wd,1),(ell((x,y,h*.5),(3.3,3,1.6)),wd,1),(ell((x,y,h-3),(3.6,3.2,1.8)),wd,1),(cyl((x,y,h-.5),3.5,1.5,.5,.9),wd,1),(ell((x,y,h+4),(3.1,2.9,3.5)),'gold',2.5),(ell((x,y,h+7.3),(.9,.9,1.2)),'gold',2)])
post(BX0+1,5,50);post(BX1-1,5,50)
g.obj();g.cube(BX0+3,7,8,BX1-BX0-6,100,15,('white',-.3))
def duv(P):
    x,y,z=P;b=box((52,80,15),(38.8,29,14.5),6.5)(P)
    wv=1.0*S(y*.30+1.1*S(x*.07+1)+.4*S(x*.21))+.6*S(x*.15+y*.06+1)+.35*S(x*.33-y*.22);qx=np.mod(x-bc+y*.0+6,12)-6;qy=np.mod(y-80+6,12)-6
    puff=.9*np.cos(qx/12*pi)*np.cos(qy/12*pi);return (b-wv*.8-puff)*.7
def duvm(X,V,lx,lv,w,h,w3):
    x,y,z,n=w3;r=full(x,'pink');cx=np.floor((x-bc+6)/12);cy=np.floor((y-74)/12);qx=np.mod(x-bc+6,12)-6;qy=np.mod(y-74,12)-6;t=-.35+np.where((X+V)%2==0,.07,-.07)
    st=(np.abs(np.abs(qx)-6)<.3)|(np.abs(np.abs(qy)-6)<.3);t=t-np.where(st,.8,0)+np.where((np.abs(np.abs(qx)-5.3)<.25),.25,0)
    a=np.arctan2(qy,qx);d=np.hypot(qx,qy);pet=d<2.6+.9*np.cos(a*5+cx);fl=(cx+cy)%2==0
    r2=np.where(fl&pet,R('white'),r);t=np.where(fl&pet,-.1-.35*(d>2.4),t);q=fl&(d<.9);r2=np.where(q,R('gold'),r2);t=np.where(q,.2,t)
    lf=fl&~pet&(np.hypot(np.abs(qx)-3.1,np.abs(qy)-3.1)<1.05);r2=np.where(lf,R('sage'),r2);t=np.where(lf,-.9,t)
    hx_=(~fl)&((np.hypot(np.abs(qx)-.85,qy+.7)<1.15)|((np.abs(qx)+qy*.95<1.5)&(qy>-.6)));r2=np.where(hx_,R('maroon'),r2);t=np.where(hx_,.2,t)
    return r2,t,0
g.obj();g.sdf((8,96,46,112,2,37),[(duv,duvm)],110)
def foldm(X,V,lx,lv,w,h,w3):
    x,y,z,n=w3;t=-.05+np.where((X+V)%2==0,.06,-.06);r=full(x,'white');q=(y>56.2)&(y<57.);t=np.where(q,t-1.1,t)
    q=(np.hypot(np.mod(x,4)-2,y-54.2)<.8);r=np.where(q,R('pink'),r);return r,t,0
g.obj(2);g.sdf((8,96,34,63,10,37),[(disp(box((52,51.5,19.5),(39,8,11.8),5),lambda P:.6*S(P[0]*.3+P[1]*.35)+.45*S(P[0]*.14+1)+.25*S(P[0]*.6-P[1]*.5)),foldm)])
def pillow(x,y,z,w,d,h,rn,t=0,rot=0,trim=None):
    c,s=np.cos(rot),np.sin(rot);loc=lambda P:((P[0]-x)*c+(P[1]-y)*s,-(P[0]-x)*s+(P[1]-y)*c);kk=lambda X,Y:((np.abs(X)/w)**3.4+(np.abs(Y)/d)**3.4)**(1/3.4)
    def f(P):
        X,Y=loc(P);k=kk(X,Y);hh=h*np.clip(1-k**2.4,0,1)**.5*(1+.07*S(X*.5+1)*S(Y*.4))+.4;r=np.maximum(np.abs(P[2]-z)-hh,0);return np.maximum((k-1.06)*min(w,d),0)*.7+r*.5
    def m(A,B,lx,lv,ww,hh,w3):
        X,Y=loc(w3);k=kk(X,Y);r=full(X,rn);tt=t+np.where((A+B)%2==0,.05,-.05)+.28*S(X*.45+Y*.5+1)*(k<.9)-np.where(np.abs(k-.90)<.022,.9,0)
        cr=np.abs(Y-3*S(X*.3+.6)+2)<.32;tt-=np.where(cr&(k<.55),.75,0)
        if trim: r,tt=mix(r,tt,k>.90,trim,.2+.4*S(np.arctan2(Y,X)*60))
        return r,tt,0
    g.obj();g.sdf((x-w-2,x+w+2,y-d-2,y+d+2,z-h,z+h+1),[(f,m)],120)
pillow(32,24,31,18,11.5,6.5,'white',-.1,.06,'pink');pillow(72,24,31,18,11.5,6.5,'white',-.1,-.08,'pink');pillow(50,31,35,12.5,9,6,'rose',.2,.05,'gold')
def heart(cx,cy,cz,r,rn):
    g.obj();f=smin(1.6,cap((cx-r*.5,cy,cz+r*.32),(cx-r*.05,cy,cz-r*.42),r*.55,r*.30),cap((cx+r*.5,cy,cz+r*.32),(cx+r*.05,cy,cz-r*.42),r*.55,r*.30));g.sdf((cx-r*1.4,cx+r*1.4,cy-r,cy+r,cz-r*1.3,cz+r*1.3),[(f,cloth(rn),1.5)])
heart(52,40,39,8,'maroon')
def teddy(x,y,z,k=1.):
    def fur(rn,d): return lambda X,V,lx,lv,w,h,w3:(full(w3[0],rn),d+.9*(vn(X*.9,V*.6,31)-.5),0)
    b=fur('oak',-.1);b2=fur('oak',.15);g.obj()
    g.sdf((x-10*k,x+10*k,y-7*k,y+9*k,z-1,z+23*k),[(ell((x,y,z+6*k),(5.2*k,4.2*k,6*k)),b),(ell((x,y+1,z+14*k),(5.6*k,4.6*k,5*k)),b2),(ell((x-4.4*k,y,z+18.4*k),(2.2*k,1.5*k,2.2*k)),b),(ell((x+4.4*k,y,z+18.4*k),(2.2*k,1.5*k,2.2*k)),b),(ell((x-4.3*k,y+1,z+18.3*k),(1.2*k,1.1*k,1.2*k)),('cream',-.9)),(ell((x+4.3*k,y+1,z+18.3*k),(1.2*k,1.1*k,1.2*k)),('cream',-.9)),
      (ell((x-5*k,y+4*k,z+1.8*k),(2.4*k,3*k,2.3*k)),b),(ell((x+5*k,y+4*k,z+1.8*k),(2.4*k,3*k,2.3*k)),b),(cap((x-5*k,y+1,z+9*k),(x-7*k,y+3,z+5*k),1.7*k),b),(cap((x+5*k,y+1,z+9*k),(x+7*k,y+3,z+5*k),1.7*k),b),(ell((x,y+4.8*k,z+12.9*k),(2.5*k,1.7*k,1.9*k)),('cream',0)),(ell((x,y+3.4*k,z+6*k),(3.3*k,2*k,4*k)),fur('cream',-.7))])
    Y=y+8;sy=y+4.6*k-(z+14.8*k);g.obj(3)
    for s in(-1,1): g.ball(x+s*2.3*k,sy,.72*k+.2,'ink',1,Y);g.ball(x+s*2.3*k-.25,sy-.3,.25,'white',7,Y+.1)
    g.ball(x,sy+2.4*k,.9*k,'hair',2,Y,sq=.7)
    yy=y+4.5*k-(z+9.6*k)
    for s in(-1,1): g.leaf(x,yy,0 if s>0 else pi,4.2*k,1.7*k,'maroon',4,Y,0,False)
    g.ball(x,yy,.9*k,'maroon',5,Y+.1)
teddy(79,41,27.5,.78)
def fb(X,V,lx,lv,w,h,w3=None):
    r,t,e=wood('walnut','x',.4)(X,V,lx,lv,w,h);x=X/K-bc;z=V/K;a=(np.abs(x)<30)&(z>6)&(z<23);e1=np.minimum(30-np.abs(x),np.minimum(z-6,23-z));t=t+np.where((e1>0)&(e1<.6),np.where((z>22)|(x<-29),-1.7,.8),0)+np.where((e1>.6)&(e1<1.1),-.4,0)-np.where(e1>1.1,.35,0)
    for cx in(-15,0,15):
        d=np.hypot(x-cx,z-14.5);aa=np.arctan2(z-14.5,x-cx);rr=3.2+1.5*np.cos(aa*6);t=t+np.where(np.abs(d-rr)<.4,-1.2,0)+np.where((d<rr-.4),.45,0)+np.where(d<1,-1.1,0)
    return r,t,0
g.obj();g.cube(BX0+2,106,0,BX1-BX0-4,5,29,fb,wood('walnut','x',.5));g.obj(2);g.cube(BX0+2,105,29,BX1-BX0-4,7,2,wood('walnut','x',.7));post(BX0+1,108.5,32);post(BX1-1,108.5,32)
# =============================================== nightstand + lamp
def pull(x,sy,Y,rn='gold'): g.obj(3);g.ball(x,sy,1.25,rn,4.6,Y+1.5)
def drawer(x0,x1,z0,z1,Y,rn,kn='gold',orn=False):
    def m(X,V,lx,lv,w,h,w3=None):
        r,t,_=wood(rn,'x',.1)(X,V,lx,lv,w,h);e=np.minimum(np.minimum(lx,w-1-lx),np.minimum(lv,h-1-lv));tl=(lv>=h-1-e)|(lx<=e)
        tl=(h-1-lv==e)|(lx==e);t=t+np.where(e==0,np.where(tl,-1.9,1.),0)+np.where(e==1,np.where(tl,-.7,.4),0)+np.where(e==4,np.where(tl,.7,-.9),0)+np.where(e>4,.15,0);return r,t,0
    g.front(x0,x1,z0,z1,Y+.05,m,False);pull((x0+x1)/2,Y-(z0+z1)/2,Y,kn)
def legs(xs,ys,h,rn,r=1.9):
    wd=wood(rn,'z',.2)
    for x in xs:
        for y in ys: g.obj();g.sdf((x-4,x+4,y-4,y+4,0,h),[(cap((x,y,h),(x,y,1.5),r,r*.55),wd,.8),(ell((x,y,h*.72),(r*1.25,r*1.2,r*.8)),wd,1),(ell((x,y,1.2),(r*.9,r*.9,1.3)),'gold',1)])
legs((102.5,127.5),(9,26),9,'walnut');g.obj();g.cube(100,6,7,30,22,20,wood('walnut','x',.3));g.obj(2);g.sdf((96,134,2,32,26.5,31),[(box((115,17,28.6),(17.5,13.5,1.6),1.4),wood('walnut','x',.7),.8)])
drawer(102.5,127.5,17,26,28,'walnut');drawer(102.5,127.5,8,16,28,'walnut')
def lamp(x,y,z,grp=BED):
    def body(X,V,lx,lv,w,h,w3):
        a,b,c,n=w3;th=np.arctan2(b-y,a-x);d=np.hypot(np.mod(th*4.4,3)-1.5,c-z-4.2);r,t=mix(full(a,'rose'),0*a,d<1,'white',.5);return r,t,0
    g.obj();g.sdf((x-7,x+7,y-6,y+6,z,z+14),[(ell((x,y,z+4.4),(4.6,3.8,4.2)),body,2),(cyl((x,y,z),3.9,1.3,.5,.8),'gold',2),(cyl((x,y,z+8),1.5,1.,.4,.8),'gold',2),(cap((x,y,z+8),(x,y,z+13),.8),'gold',1.5)])
    g.obj();g.gr=grp
    def m(X,V,lx,lv,w,h,w3):
        a,b,c,n=w3;u=(c-z-11)/15;hw=11-4.3*u+.5;q=(a-x)/hw;pl=np.cos(np.arcsin(np.clip(q,-1,1))*15);r=full(a,'glow');t=-1.55+.55*pl-1.9*q**2-1.5*(u-.42)**2*3
        b1=(u<.09)|(u>.92);r=np.where(b1,R('gold'),r);t=np.where(b1,-.4+.5*pl,t);return r,t,np.where(b1,.45,.9)
    g.sdf((x-13,x+13,y-10,y+10,z+9,z+28),[(cyl((x,y,z+11),11,15,.5,.7,6.7),m)]);g.gr=0
    g.obj(3)
    for i in range(-5,6): g.line((x+i*1.9,y+7.3-np.sqrt(max(0,1-(i/5.8)**2))*-.0-z-11-7*(1-np.sqrt(max(0,1-(i/5.9)**2)))*.9+.2),(x+i*1.9,y+7.3-z-9.2-7*(1-np.sqrt(max(0,1-(i/5.9)**2)))*.9),.55,'gold',5,y+8)
lamp(114,15,30)
def book(x,y,z,w,d,h,rn,t=0,orn=True):
    g.obj(2);g.cube(x,y,z,w,d,h,(rn,t));g.front(x+.5,x+w,z+.5,z+h-.5,y+d+.05,lambda X,V,lx,lv,ww,hh,w3=None:(full(X,'cream'),-.1-np.where(lv%2==0,.7,0),0),False)
    if orn: g.obj(0);g.top(x+1.5,x+w-1.5,y+1.5,y+d-1.5,z+h+.02,lambda X,V,lx,lv,ww,hh,w3=None:(np.where(np.minimum(np.minimum(lx,ww-1-lx),np.minimum(lv,hh-1-lv))==0,R('gold'),R(rn)),np.where(np.minimum(np.minimum(lx,ww-1-lx),np.minimum(lv,hh-1-lv))==0,-.5,t),0),False)
book(101,20,30,11,8,2,'maroon');book(102,21,32,9,7,1.6,'teal')
def mug(x,y,z,r,h,rn,pat=None,tea='walnut'):
    def m(X,V,lx,lv,w,hh,w3):
        a,b,c,n=w3;rr=full(a,rn);t=0*a+.1
        if pat=='heart': q=(np.hypot(np.abs(a-x+.3)-.65,c-z-h*.60)<.85)|((np.abs(a-x+.3)+(-(c-z-h*.6))*1<1.3)&(c-z<h*.6));rr,t=mix(rr,t,q&(n[1]>0),'maroon',.2)
        if pat=='band': q=np.abs(c-z-h*.5)<.6;rr,t=mix(rr,t,q,'gold',.2)
        return rr,t,0
    g.obj();g.sdf((x-r-1,x+r+5,y-r-1,y+r+1,z,z+h+1),[(sub(cyl((x,y,z),r,h,.6,.8),cyl((x,y,z+h-1.5),r-.8,4,.2,.8)),m,1.5),(torus((x+r+.6,y,z+h*.5),h*.27,.6,1),(rn,0),1),(cyl((x,y,z),r-.7,h-1.,.2,.8),(tea,-.2))])
mug(125,24,30,2.7,5.2,'white','heart')
# =============================================== desk under the window
DX0,DX1,DY0,DY1,DH=166,294,12,50,32
g.obj(2);g.top(DX0+2,DX1-2,DY0+2,DY1-3,0,lambda X,V,lx,lv,w,h,w3=None:(planks(X,V,lx,lv,w,h)[0],planks(X,V,lx,lv,w,h)[1]-2.,0),False)
g.front(DX0+30,DX1-30,0,DH-3,DY0+4,('oak',-3.3),False)
for a in(DX0+2,DX1-33): g.obj();g.cube(a,DY0,4,31,DY1-DY0-3,DH-7,wood('oak','x',0))
legs((DX0+5,DX0+30,DX1-30,DX1-5),(DY1-6,),5,'oak',2.)
def apron(X,V,lx,lv,w,h,w3=None):
    r,t,_=wood('oak','x',-.5)(X,V,lx,lv,w,h);return r,t,0
for xi in range(int((DX0+33)*2),int((DX1-33)*2)):
    x=xi/2;u=(x-DX0-33)/(DX1-DX0-66);dz=3.5+5*np.abs(2*u-1)**2.2+1.2*np.cos(u*pi*6);g.front(x,x+.5,DH-3-dz,DH-3,DY1-5,lambda X,V,lx,lv,w,h,w3=None:(full(X,'oak'),wood('oak','x',-.5)(X,V,lx,lv,w,h)[1]+np.where(lv==0,-1.4,0)+np.where(lv==2,.6,0),0),False)
for(a,b)in((DX0+4.5,DX0+30.5),(DX1-30.5,DX1-4.5)):
    for z in(5,13,21): drawer(a,b,z,z+7.4,DY1-3,'oak','maroon')
g.obj();g.sdf((DX0-4,DX1+4,DY0-6,DY1+4,DH-4,DH+2),[(box((230,DY0+17,DH-1),(66,21,2),1.6),wood('oak','x',.35,13,2),.7)])
dz=DH+1
# lace runner
g.obj(0);g.top(205,256,24,49,dz+.1,lambda X,V,lx,lv,w,h,w3=None:(np.where((np.minimum(lx,w-1-lx)<5)|(lv>h-6),R('white'),R('rose')),np.where((np.minimum(lx,w-1-lx)<5)|(lv>h-6),-.3-1.5*((lx%4<2)&(lv%4<2)),-.2+np.where((lx//4+lv//4)%2==0,.3,-.1)),0),False)
g.obj();g.sdf((212,248,26,48,dz,dz+3),[(box((230,37.5,dz+.8),(16,8.5,.8),.7),('metal',.6),1)])
def keys(X,V,lx,lv,w,h,w3=None): return full(X,'black'),np.where((lx%4==3)|(lv%3==2),-2.6,-.6+.5*(lv%3==0))+np.where((lx>14)&(lx<w-14)&(lv>h-4),.4,0),0
g.obj(0);g.top(216,244,31,39.5,dz+1.7,keys,False);g.top(225,235,40.5,44.5,dz+1.7,('metal',-.5))
g.obj();g.front(213.5,246.5,dz+1,dz+23,30,('metal',.4));g.front(214.5,245.5,dz+2,dz+22,30.02,('black',-2),False);g.gr=LAP
def scr(X,V,lx,lv,w,h,w3=None):
    u=lx/w;v=lv/h;r=full(X,'pink');t=3.4+2.2*v+.5*S(u*5+v*3)
    a=(lx>5)&(lx<w*.62)&(lv>5)&(lv<h-9);r,t=mix(r,t,a,'white',5.6);t=np.where(a&((lx==6)|(lv==6)),4.6,t)
    l=a&(lv%4==1)&(lx>9)&(lx<w*.56-((lv*13)%11))&(lv<h-16);r,t=mix(r,t,l,'maroon',2.6);q=a&(lv>=h-14)&(lv<h-11)&(lx>9)&(lx<w*.4);r,t=mix(r,t,q,'maroon',4)
    hx_=lx-w*.80;hy=lv-h*.52;ht=(np.hypot(np.abs(hx_)-2.6,hy-1.6)<3.3)|((np.abs(hx_)-hy<5.2)&(hy<1.2));r,t=mix(r,t,ht,'maroon',4.4+.35*hy-.1*hx_);r,t=mix(r,t,np.hypot(hx_+3,hy-2.5)<1.1,'white',6)
    b=lv>=h-4;r,t=mix(r,t,b,'maroon',2.6)
    for i,c in enumerate(('gold','leaf','blue')): r,t=mix(r,t,b&(np.abs(lx-4-i*4)<1.1)&(np.abs(lv-h+2.5)<1.1),c,5)
    return r,t,.8
g.front(215.5,244.5,dz+3,dz+21,30.05,scr,False);g.gr=0
g.obj();g.sdf((262,294,14,38,dz,dz+33),[(cyl((281,27,dz),5.4,1.8,.7,.7),'maroon',2),(cap((281,27,dz+1),(287,24,dz+13),.75),'gold',1.5),(cap((287,24,dz+13),(276,26,dz+25),.75),'gold',1.5),(ell((287,24,dz+13),(1.6,1.6,1.6)),'maroon',2),(sub(cap((276,26,dz+25.5),(270.5,29,dz+19),2.4,6.4),cap((270,29,dz+17),(267,31,dz+13),5.4,8)),'maroon',2)])
g.gr=DESK;g.obj(0);g.sdf((260,280,20,40,dz+10,dz+24),[(ell((269.6,29.6,dz+18),(3.7,3,2.6)),lambda X,V,lx,lv,w,h,w3:(full(w3[0],'glow'),.8,1))]);g.gr=0
mug(203,34,dz,3.4,7,'pink','heart')
g.obj();g.sdf((178,192,14,28,dz,dz+10),[(sub(cyl((185,21,dz),3.9,8.5,.6,.8),cyl((185,21,dz+6),3,4,.2,.8)),lambda X,V,lx,lv,w,h,w3:(np.where(np.abs(np.mod(w3[2],3)-1.5)<.35,R('gold'),R('teal')),.2*S(w3[0]*3),0),1.5),(cyl((185,21,dz),3.2,6,.2,.8),('ink',0))])
g.obj(3)
for x,x2,l,rn in((183,180.5,10,'maroon'),(184.5,184,13,'gold'),(186,187,9,'navy'),(187,190,11,'pink')): 
    g.line((x,21-dz-7),(x2,21-dz-7-l),1.1,rn,4.4,22);g.line((x2,21-dz-7-l),(x2+(x2-x)*.12,21-dz-8.6-l),.8,'cream',5,22.1)
z=dz
for i,(w,d,rn,h)in enumerate(((27,18,'maroon',3.2),(23,16,'navy',2.8),(25,15,'rose',2.4))): book(169+(27-w)/2+i*.7,47-d,z,w,d,h,rn,.1);z+=h
g.obj();g.sdf((174,190,32,46,z-1,z+5),[(box((182,38,z+1),(6,4.4,1.1),.9),'cream',1),(torus((182,38,z+2.2),1.6,.45,2),'gold',1)])  # little jewellery tin
def note(X,V,lx,lv,w,h,w3=None):
    c=np.abs(lx-w/2);r=full(X,'white');t=.2-1.3*np.exp(-c/2.)+.3*np.cos(c/w*5);l=(lv%4==2)&(c>3)&(c<w/2-3)&(h2(lx//5,lv,2)>.12)&~((lx>w/2)&(lv>h*.6));r,t=mix(r,t,l,'navy',-1.9);q=(lx>w*.62)&(np.hypot(np.abs(lx-w*.76)-1.3,lv-h*.72)<2.1);r,t=mix(r,t,q,'maroon',-.5);return r,t,0
g.obj();g.cube(250,35,dz,20,12.5,1.1,note);g.obj(3);g.line((262,46-dz),(271,39.5-dz),1.1,'gold',4.6,50);g.line((262,46-dz),(261,46.8-dz),.7,'ink',1,50)
# =============================================== vanity
VX0,VX1=334,410
g.obj(2);g.top(VX0+2,VX1-2,10,30,0,lambda X,V,lx,lv,w,h,w3=None:(planks(X,V,lx,lv,w,h)[0],planks(X,V,lx,lv,w,h)[1]-2.,0),False);g.front(VX0+22,VX1-22,0,26,12,('rose',-3.4),False)
for a in(VX0+2,VX1-25): g.obj();g.cube(a,10,5,23,22,21,('white',-.15))
legs((VX0+5,VX0+22,VX1-22,VX1-5),(29,),6,'white',1.9)
g.obj();g.cube(VX0+25,12,18,VX1-VX0-50,19,8,('white',-.3))
for a,b in((VX0+4,VX0+23),(VX1-23,VX1-4)):
    for z in(5.6,12.4,19.2): drawer(a,b,z,z+6.4,32,'white')
drawer(VX0+27,VX1-27,18.6,25.4,31,'white')
def marble(X,V,lx,lv,w,h,w3):
    x,y,z,n=w3;q=S((x*.5+y*.9+6*vn(x*.07,y*.09+z*.05,41))*.35);return full(x,'white'),.25-np.where(np.abs(q)<.10,.8,0)-.3*np.exp(-np.abs(q)*3),0
g.obj();g.sdf((VX0-4,VX1+4,2,40,25,31),[(box((372,20.5,27.6),(39.5,14.5,1.7),1.5),marble,.7)])
vz=29;cx,cz=372,vz+28
def mfr(P):
    x,y,z=P;a=np.arctan2((z-cz)/25.,(x-cx)/20.);d=np.hypot((x-cx)/20.,(z-cz)/25.);q=np.hypot((d-1)*21,(y-11))-2.5-.5*np.cos(a*18);return q*.7
def mfm(X,V,lx,lv,w,h,w3): x,y,z,n=w3;a=np.arctan2((z-cz)/25.,(x-cx)/20.);return full(x,'gold'),-.5+.5*np.cos(a*36),0
g.obj();g.sdf((cx-26,cx+26,5,17,vz,vz+62),[(mfr,mfm,1.5),(cap((cx-9,11,vz),(cx+9,11,vz),2.2),'gold',2)]+[(ell((cx+i*4.,11.5,cz+27.5-abs(i)*1.1),(2.3,1.6,2.8-abs(i)*.6)),'gold',2) for i in(-1,0,1)],120)
g.obj(0);g.gr=MIRR
def glass(rx,rz,cxx,czz,Y,b=4.1):
    def f(X,SY):
        z=Y-SY;u=(X-cxx)/rx;v=(z-czz)/rz;d=(X-cxx)+(z-czz)*.8;t=b+.9*v+.25*S(u*3)+np.where((d>-9)&(d<-3.5),1.3,0)+np.where((d>-.5)&(d<1),1.,0)-np.where(u*u+v*v>.9,.9*(v>0),0);return u*u+v*v<1,'blue',t,0,(0,1,0)
    g.paint(cxx-rx-1,cxx+rx+1,Y-czz-rz-1,Y-czz+rz+1,f,Y)
glass(17.4,22.4,cx,cz,11.2);g.gr=VAN
for i in range(15):
    a=pi*(-.20+1.40*i/14);x=cx+19.8*np.cos(a);sy=14-(cz+24.8*np.sin(a));g.obj(0)
    g.paint(x-3,x+3,sy-3,sy+3,lambda X,V:(np.hypot(X-x,V-sy)<1.9,'glow',7.2-2.3*np.hypot(X-x+.4,V-sy+.5),.95),14.5)
g.gr=0
def bottle(x,y,z,r,h,rn,capn='gold',shape=0,lab=True):
    def m(X,V,lx,lv,w,hh,w3):
        a,b,c,n=w3;rr=full(a,rn);t=.3*(c-z)/h+np.where(np.abs(a-x+r*.45)<.35,1.3,0);q=(np.abs(c-z-h*.45)<h*.17)&(np.abs(a-x)<r*.8);
        if lab and h>5: rr,t=mix(rr,t,q,'cream',0);
        return rr,t,0
    body=cyl((x,y,z),r,h,.8,.8) if shape==0 else ell((x,y,z+h*.5),(r,r*.8,h*.55));g.obj();g.sdf((x-r-1,x+r+1,y-r-1,y+r+1,z,z+h+6),[(body,m,2),(cyl((x,y,z+h-.5),max(.8,r*.45),3.,.3,.8),capn,1.5)]+([(ell((x,y,z+h+3.2),(r*.6,r*.5,1.4)),capn,2)] if shape else []))
bottle(339.5,19,vz,2.5,7.5,'pink');bottle(346,16,vz,2.1,11,'lilac');bottle(352,20,vz,3.1,6.5,'maroon','gold',1);bottle(341,28,vz,2.9,3.2,'cream','gold',0,False);bottle(348,26,vz,2.1,4.6,'rose','white',1)
bottle(393,17,vz,2.5,8.5,'rose','white');bottle(399.5,20,vz,2.2,11.5,'teal');bottle(405,25,vz,2.6,6,'pink','gold',1);bottle(396,26.5,vz,2.3,3,'gold','white',0,False)
def pal(X,V,lx,lv,w,h,w3=None):
    r=full(X,'maroon');t=.2+0*X;cols=['pink','rose','gold','lilac','terra','cream','skin','oak']
    for i in range(8): q=np.hypot(lx-3.5-(i%4)*4.8,lv-4-(i//4)*6)<2.1;r,t=mix(r,t,q,cols[i],.2-.3*(lv-4-(i//4)*6))
    return r,t,0
g.obj();g.cube(378,26,vz,10.5,7,1.2,pal)
for i,(x,c)in enumerate(((357,'maroon'),(361,'pink'),(365,'rose'))): g.obj();g.sdf((x-2,x+2,24,29,vz,vz+8),[(cyl((x,26.5,vz),1.2,3.2,.3,.8),'gold',1.5),(cap((x,26.5,vz+3),(x+.2,26.5,vz+5.4),.85),(c,.7),1)])
g.obj();g.sdf((368,377,20,28,vz,vz+14),[(cyl((372.5,24,vz),2.6,5,.5,.8),('cream',0),1)]);g.obj(3)
for a,c in((-2,'pink'),(-1.65,'rose'),(-1.3,'maroon')): ex,ey=372.5+np.cos(a)*6,24-vz-4+np.sin(a)*6;g.line((372.5,24-vz-4),(ex,ey),.7,'walnut',3.5,26);g.ball(ex,ey-1,1.3,c,5,26.1,sq=1.5)
# =============================================== wardrobe (open, arched crown)
AX0,AX1,AH=424,510,90
g.obj();g.cube(AX0,4,3,AX1-AX0,30,AH-3,wood('walnut','z',.3,0,4));legs((AX0+4,AX1-4),(31,),4,'walnut',2.6)
g.obj();g.sdf((AX0-6,AX1+6,-2,42,AH-2,AH+6),[(box((467,19,AH+1.2),(46.5,18,2.),1.8),wood('walnut','x',.7),.7)])
def arch(x0,x1,z0,z1,fill,Y=34.05):
    c=(x0+x1)/2;hw=(x1-x0)/2
    def f(X,SY):
        z=Y-SY;top=z1-5*(1-np.sqrt(np.clip(1-((X-c)/hw)**2,0,1)));d=np.minimum(top-z,np.minimum(hw-np.abs(X-c),z-z0));t=-np.where(d<2,1.,0)-np.where(top-z<7,1.1*(1-(top-z)/7),0)+wood('walnut','z',1.1)((X*K).astype(int),(z*K).astype(int),0,0,0,0)[1]*.6;return d>0,'walnut',t+1.1
    g.obj(0);g.paint(x0,x1,Y-z1,Y-z0,f,Y,n=(0,1,0))
    def rim(X,SY):
        z=Y-SY;top=z1-5*(1-np.sqrt(np.clip(1-((X-c)/hw)**2,0,1)));d=np.minimum(top-z,np.minimum(hw-np.abs(X-c),z-z0));return (d<=0)&(d>-1.3),'walnut',np.where(d>-.6,1.6,5.4)
    g.paint(x0-2,x1+2,Y-z1-2,Y-z0+2,rim,Y+.02)
arch(AX0+5,AX0+50,26,AH-4,0);arch(AX0+54,AX1-5,26,AH-4,0)
g.obj(3);g.line((AX0+5,34.3-AH+13),(AX0+50,34.3-AH+13),1.3,'gold',4.6,34.4)
cl=[('maroon',36,1),('black',31,0),('blue',37,1),('cream',29,0),('pink',39,1),('white',31,0),('lilac',36,1),('teal',30,0)]
for i,(rn,ln,sk)in enumerate(cl):
    x=AX0+8+i*5.3;ztop=AH-14;Y=34.6+(i%2)*.3;g.obj();g.line((x+2,Y-ztop-2.3),(x+2,Y-ztop-.3),.5,'metal',5,Y)
    def f(X,SY,x=x,ln=ln,sk=sk,rn=rn,ztop=ztop,Y=Y,i=i):
        v=(SY-(Y-ztop));c=x+2;hw=2.9+(.6 if sk else 0)*(v>13)+np.where((v>13)&(sk==1),(v-13)*.055,0);hw=np.where(v<2,1+v*.95,hw);u=(X-c)/hw;m=(np.abs(u)<1)&(v>0)&(v<ln+.5*S(X*3))
        t=3.7+1.05*S(u*4.2+v*.06+i)+.5*S(u*9+1)-.9*(u>.72)-.5*np.exp(-v/1.5);r=full(X,rn)
        if sk: t=np.where(np.abs(v-13)<.5,t-1.3,t);r,t=mix(r,t,v>ln-1.6,'white',t+.9)
        r,t=mix(r,t,(v<2.4)&(np.abs(u)<.75)&(v>.4)&(i%2==0),'white',5.6)
        bt=(np.abs(X-c)<.35)&(np.mod(v,3.2)<.7)&(v>3)&(v<(12 if sk else ln-3));r,t=mix(r,t,bt,'gold',6)
        q=(i%3==2)&(np.hypot(np.mod(X-c+v*.5,2.6)-1.3,np.mod(v,2.6)-1.3)<.45);r,t=mix(r,t,q,'white',5.6)
        return m,r,t
    g.paint(x-4,x+8,Y-ztop,Y-ztop+ln+1,f,Y)
for z in(45,63): g.obj(2);g.cube(AX0+54,33,z,AX1-AX0-59,2,1.6,wood('walnut','x',.7))
def bag(x,z,w,h,rn,Y=36):
    r=w/2;c=x+r;g.obj();g.sdf((x-2,x+w+2,Y-6,Y+3,z,z+h+6),[(box((c,Y-2,z+h*.45),(w/2,2.6,h*.47),1.8),cloth(rn,.1),1.5),(box((c,Y+.3,z+h*.68),(w/2-.3,.8,h*.22),.7),(rn,.5),1.5),(torus((c,Y-2,z+h*.88),w*.25,.6,1),(rn,-.4),1)]);g.obj(3);g.ball(c,Y+1-z-h*.55,.9,'gold',5,Y+2)
bag(479.5,65,12,10,'rose');bag(493,65,11,12,'maroon');bag(479.5,47,11,11,'cream');bag(492.5,47,12,9,'navy')
def folded(x,z,cols,w=11.5,Y=35.6):
    for i,c in enumerate(cols): g.obj();g.sdf((x-1,x+w+1,Y-6,Y+1,z-1,z+5),[(box((x+w/2,Y-3,z+1.6),(w/2-.15*(i%2),3,1.6),1.3),cloth(c,.1))]);z+=3
folded(479.5,26.2,['maroon','teal','white','pink','gold']);folded(492.5,26.2,['rose','lilac','cream','navy'])
drawer(AX0+4,AX0+42,6,23,34,'walnut');drawer(AX0+44,AX1-4,6,23,34,'walnut')
def suitcase(x,y,z,w,d,h,rn):
    def m(X,V,lx,lv,ww,hh,w3):
        a,b,c,n=w3;r=full(a,rn);t=.15+.5*(vn(a*.4,b*.4+c*.4,8)-.5);q=(np.abs(a-x-4)<1.1)|(np.abs(a-x-w+4)<1.1);r,t=mix(r,t,q,'walnut',.6);q=np.abs(c-z-h*.62)<.35;t=np.where(q,t-1.7,t);return r,t,0
    g.obj();g.sdf((x-2,x+w+2,y-2,y+d+2,z,z+h+1),[(box((x+w/2,y+d/2,z+h/2),(w/2,d/2,h/2),1.8),m,.8),(cap((x+w/2-3,y+d+.6,z+h*.5),(x+w/2+3,y+d+.6,z+h*.5),.7),'walnut',1)]);g.obj(3)
    for a in(4,w-4): g.ball(x+a,y+d-z-h*.62,1.,'gold',5,y+d+1.5)
suitcase(429,9,AH+3,27,17,11,'oak');g.obj(0);g.ball(450,22-AH-8,1.8,'teal',4,28);g.ball(436,20.5-AH-9.5,1.5,'pink',5,28)
g.obj();g.sdf((458,484,8,30,AH+2,AH+18),[(cyl((471,18,AH+3),10.5,7,1,.72),lambda X,V,lx,lv,w,h,w3:(np.where(np.abs(np.mod(np.arctan2((w3[1]-18)/.72,w3[0]-471)*10.5,5)-2.5)<1.,R('white'),R('pink')),.1+0*w3[0],0),1),(cyl((471,18,AH+9.3),11.2,2.4,.9,.72),('maroon',.1),1.2)]);g.obj(3)
for s in(-1,1): g.leaf(471,19-AH-11.5,(-.35 if s>0 else pi+.35),8,2.6,'gold',4.4,31,s*.9,False)
g.ball(471,19-AH-11.5,1.6,'gold',5,31.2)
pot(497,16,AH+3,5,6.5,'cream','band');trail(497,20,AH+10,[(-8,13,0),(-3,28,1.3),(3,22,2),(8,33,.4)],'leaf');bush(497,17,AH+9,11,10,2.4,'leaf',1.5,12)
# =============================================== door
DXc=545
def door(X,SY):
    Y=3.2;z=Y-SY;u=X-DXc;top=92-4*(1-np.sqrt(np.clip(1-(u/23)**2,0,1)));r=full(X,'rose');t=wood('rose','z',3.55,0,0,.55)((X*K).astype(int),(z*K).astype(int),0,0,0,0)[1]
    for a,b,ar in((7,36,0),(42,84,3.)):
        for cxx in(-10.5,10.5):
            tp=b-ar*(1-np.sqrt(np.clip(1-((u-cxx)/8.5)**2,0,1)));e=np.minimum(8.5-np.abs(u-cxx),np.minimum(z-a,tp-z));tl=((tp-z)<=e+.01)|((u-cxx+8.5)<=e+.01)
            t=t+np.where((e>0)&(e<.55),np.where(tl,-1.9,1.1),0)+np.where((e>.55)&(e<1.1),np.where(tl,-.8,.5),0)+np.where((e>2.4)&(e<3.),np.where(tl,1.,-1.1),0)+np.where(e>3,.25,0)
    return (np.abs(u)<22.5)&(z<top)&(z>0),r,t
def dframe(X,SY):
    Y=3.2;z=Y-SY;u=X-DXc;top=92-4*(1-np.sqrt(np.clip(1-(u/23)**2,0,1)));d=np.maximum(np.abs(u)-22.5,z-top);return (d<5.5)&(z>0)&(z<98),'cream',4.2+np.where(d<.6,-2.2,0)+np.where((d>1.2)&(d<1.8),.9,0)+np.where((d>3.2)&(d<3.7),-1.3,0)+np.where((d>3.7)&(d<4.3),.8,0)+np.where(d>5,-1.,0)
g.obj();g.paint(DXc-30,DXc+30,-98,3.2,dframe,3.2,n=(0,1,0));g.obj(2);g.paint(DXc-24,DXc+24,-94,3.2,door,3.4,n=(0,1,0))
g.obj(3);g.paint(523.5,528.5,-50,-36,lambda X,V:(np.hypot((X-526)/2.1,(V+43)/6)<1,'gold',3.4+.5*(X<526)),3.8,n=(0,1,0));g.ball(526,-44.5,1.9,'gold',5,5);g.ball(526,-39,.5,'ink',0,5)
g.obj(3)
for i in range(30):
    a=i/30*2*pi;rr=7.6+.9*(i%3-1);g.leaf(DXc+rr*np.cos(a),3-67+rr*np.sin(a),a+1.9+.3*(i%2),5.6,1.5,'leaf' if i%3 else 'sage',3.3+(i%4)*.45,5+.05*i,0)
for a in(.5,1.1,2.3,3.4,4.5,5.5): flower(DXc+7.6*np.cos(a),3-67+7.6*np.sin(a),2.1,'white' if a in(1.1,3.4) else 'maroon',8)
for s in(-1,1): g.leaf(DXc,3-58.5,pi/2-s*.55,8,1.6,'gold',4.3,8,0,False);g.leaf(DXc,3-59,(-.3 if s>0 else pi+.3),5,1.8,'gold',4.9,8.2,s*.6,False)
g.ball(DXc,3-59,1.2,'gold',5.3,8.4)
g.obj();g.front(579,585,48,57,2.,('white',.2));g.front(581,583,50.5,54.5,2.3,('white',.5))
# hat + tote on hooks right of the door
g.obj();g.cube(576,0,68,20,2,3,wood('oak','x',.3))
g.obj();g.sdf((576,600,1,8,24,70),[(box((586,4,38),(7.5,2.2,9),2),lambda X,V,lx,lv,w,h,w3:(np.where((np.hypot(np.abs(w3[0]-586)-1.6,w3[2]-39.5)<2.1)|((np.abs(w3[0]-586)-(w3[2]-38.8)*1.<3.4)&(w3[2]<39.3)&(np.abs(w3[0]-586)-(w3[2]-38.8)<3.2)),R('maroon'),R('cream')),np.where((X+V)%2==0,.1,-.1),0)),(cap((581,4,47),(584,3,68),.55),('cream',-.4)),(cap((591,4,47),(587,3,68),.55),('cream',-.4))])
# =============================================== rugs
def rug(x0,x1,y0,y1):
    def m(X,Y,lx,lv,w,h,w3=None):
        r=full(X,'pink');t=-1.75+.22*np.where((lx+lv)%2==0,1,-1)+.45*(vn(X*.05,Y*.05,61)-.5)+.25*(vn(X*.4,Y*.2,62)-.5)
        ex=np.minimum(lx,w-1-lx);ey=np.minimum(lv,h-1-lv);e=np.minimum(ex,ey)
        B=e<30;r,t=mix(r,t,B,'maroon',-1.7+.2*np.where((lx+lv)%2==0,1,-1))
        hz=ey<=ex;a=np.where(hz,lx-w//2,lv-h//2);p=np.abs(np.mod(a,28)-14);ee=e-6
        tri=(ee>=0)&(ee<21)&(p<(21-ee)*.60);lev=(21-ee)*.60-p
        r,t=mix(r,t,tri,'gold',-1.9+.12*np.where((lx+lv)%2==0,1,-1));r,t=mix(r,t,tri&(lev>2.2)&(ee>2),'teal',-1.7);r,t=mix(r,t,tri&(lev>4.4)&(ee>4),'cream',-1.1);r,t=mix(r,t,tri&(lev>6.2)&(ee>6),'maroon',-1.2)
        q=(~tri)&(ee>12)&(ee<21)&(np.abs(p-14)+np.abs(ee-17)<3.2);r,t=mix(r,t,q,'gold',-1.2)
        for lo,hi,rn,tt in((0,2,'maroon',-3.1),(2,4,'gold',-1.5),(4,5,'maroon',-3),(28,30,'gold',-1.5),(30,31,'maroon',-3.2),(33,34,'rose',-2.5),(36,37,'rose',-2.3)): r,t=mix(r,t,(e>=lo)&(e<hi),rn,tt+.15*np.where((lx+lv)%2==0,1,-1))
        cx,cy=w/2-.5,h/2-.5;dx=np.abs(lx-cx);dy=np.abs(lv-cy);ins=e>=38;d=dx*.5+dy
        # bungong jeumpa blossoms scattered in the field
        gx=np.mod(lx-w//2+20,40)-20;gy=np.mod(lv-h//2+10+20*(np.floor((lx-w//2+20)/40)%2),40)-20;gy=np.where(gy>20,gy-40,gy);aa=np.arctan2(gy,gx);dd=np.hypot(gx,gy)
        pet=ins&(dd<5.2+2.2*np.cos(aa*5+1.57));r,t=mix(r,t,pet,'cream',-.9-.5*(dd>5));r,t=mix(r,t,ins&(dd<2.3),'gold',-.7);lf=ins&~pet&(np.hypot(np.abs(gx)-8.5,gy*1.6-3)<3.1);r,t=mix(r,t,lf,'sage',-2.2)
        vine=ins&(np.abs(gy-3*S(gx*.16))<.8)&(np.abs(gx)>12);r,t=mix(r,t,vine,'rose',-2.9)
        return r,t,0
    g.obj(0);g.top(x0,x1,y0,y1,1,m,False)
    for y in np.arange(y0+.5,y1,1.5):
        for s,x in((-1,x0),(1,x1)): g.line((x,y-1),(x+s*(2.6+.5*S(y*5)),y-.7+.4*S(y*3)),.6,'cream',4.2+.6*S(y*7),y+.5)
rug(192,408,90,184)
def oval(cx,cy,rx,ry):
    def f(X,SY):
        u=(X-cx)/rx;v=(SY-cy)/ry;d=np.hypot(u,v);a=np.arctan2(v,u);rg=d*13;k=np.floor(rg);r=np.where(k%4==0,R('cream'),np.where(k%4==2,R('maroon'),R('rose')));br=.55*S(a*(18+k*7)+k*2)+.5*S((rg%1)*pi)-.3
        t=np.where(k%4==0,4.,3.)+br;sc=1+.045*np.abs(S(a*17));m=d<sc;r=np.where(d>.94,R('white'),r);t=np.where(d>.94,4.7-1.6*(np.hypot(np.mod(a*17/pi,1)-.5,(d-.985)*14)<.22),t);return m,r,t,0,(0,0,1)
    def fy(X,SY): return f(X,SY)
    k=g.K;g.obj(0);X,V=np.meshgrid(np.arange(int((cx-rx-3)*k),int((cx+rx+3)*k)),np.arange(int((cy-ry-2)*k),int((cy+ry+2)*k)));o=f((X+.5)/k,(V+.5)/k);m=o[0];g.put(X[m],V[m],1,(0,0,1),o[1][m],o[2][m])
oval(372,54,46,18)
def dmat(X,Y,lx,lv,w,h,w3=None):
    e=np.minimum(np.minimum(lx,w-1-lx),np.minimum(lv,h-1-lv));r=full(X,'teal');t=-1.5+.5*(h2(X,Y,4)-.5)+.3*((lx//2+lv//2)%2);r,t=mix(r,t,(e>=4)&(e<6),'cream',-1.);ht=(np.hypot(np.abs(lx-w/2)-4,lv-h/2+2)<5)|((np.abs(lx-w/2)+(lv-h/2+1)<8)&(lv>h/2-2));r,t=mix(r,t,ht,'cream',-.9);return r,t-(e==0),0
g.obj(0);g.top(521,569,6,28,1,dmat,False)
# =============================================== stool, chair
def tuft(x0,y0,n): return lambda P:.5*np.abs(np.cos(np.arctan2((P[1]-y0)*1.35,P[0]-x0)*n))
g.obj();g.sdf((354,392,40,70,0,27),[(disp(ell((373,55,18),(13.5,10,5.5)),tuft(373,55,7)),cloth('pink',.1),.6),(cyl((373,55,12),12,3,.9,.74),'gold',1.5),(ell((373,55,24),(1.5,1.4,.9)),'maroon',1.5)]+[(cap((373+a*9,55+b,12),(373+a*11.5,55+b*1.2,1),1.5,.8),'gold',1) for a,b in((-1,3),(1,3),(-.5,-5),(.5,-5))])
def chair(x,y):
    pr=[(box((x,y-6,17.5),(12.5,9.5,3),2.7),cloth('rose',.1),.6),(cap((x,y-5,4),(x,y-5,15),1.5),'metal',1.5)]
    for i in range(5): a=i*2*pi/5+.3;ex,ey=x+11.5*np.cos(a),y-5+8.5*np.sin(a);pr+=[(cap((x,y-5,5),(ex,ey,3.2),1.3,.8),('metal',-1),1.5),(ell((ex,ey,1.5),(1.6,1.6,1.6)),'black',1.5)]
    for s in(-1,1): pr+=[(cap((x+s*14,y-10,25),(x+s*14,y-1,25),1.5),'maroon',1),(cap((x+s*14,y-5,25),(x+s*12,y-5,17),.8),'metal',1)]
    g.obj();g.sdf((x-18,x+18,y-20,y+10,0,28),pr)
    def back(P):
        X=P[0]-x;z=P[2]-36;b=box((x,y+3,36),(13.5,2.6,13.5),6.5)(P);qx=np.mod(X+4,8)-4;qz=np.mod(z+4,8)-4;return (b-.8*np.cos(qx/8*pi)*np.cos(qz/8*pi))*.75
    def bm(X,V,lx,lv,w,h,w3): a,b,c,n=w3;qx=np.mod(a-x+4,8)-4;qz=np.mod(c-36+4,8)-4;c1=np.hypot(np.abs(qx)-4,np.abs(qz)-4)<.9;r,t=mix(full(a,'rose'),np.where((X+V)%2==0,.06,-.06),c1,'gold',.7);t=t-np.where((np.abs(np.abs(qx)-np.abs(qz))<.0),0,0);return r,t,0
    g.obj();g.sdf((x-17,x+17,y-2,y+8,18,52),[(back,bm,.5),(cap((x,y+5,17),(x,y+5,26),1.3),'metal',1.5)])
chair(229,74)
# =============================================== low table & snacks
TX,TY=300,138;g.obj();tw=wood('walnut','x',.5,9,6)
g.sdf((TX-42,TX+42,TY-26,TY+26,0,16),[(cyl((TX,TY,11),37,3,1.3,.56),tw,.6),(cyl((TX,TY,8.5),33,3,.8,.56),('walnut',-.6))]+[(cap((TX+a*25,TY+b,11),(TX+a*29,TY+b*1.25,1.2),2.1,1.1),wood('walnut','z'),1) for a in(-1,1) for b in(-8,11)])
tz=14
g.obj(0);k=g.K;X,V=np.meshgrid(np.arange((TX-22)*k,(TX+22)*k),np.arange((TY-tz-11)*k,(TY-tz+12)*k));u=((X+.5)/k-TX)/20;v=((V+.5)/k-TY+tz)/9.5;d=np.hypot(u,v);a=np.arctan2(v,u);m=d<.95+.05*np.cos(a*22);hole=(np.hypot(np.mod(a*22/(2*pi),1)-.5,(d-.82)*6)<.28)|(np.abs(d-.66)<.02);g.put(X[m],V[m],tz+.1,(0,0,1),R('white'),np.where(hole,2.2,5.1+.2*np.where((X+V)%2==0,1,-1))[m])
def tpm(X,V,lx,lv,w,h,w3): a,b,c,n=w3;q=np.hypot(np.mod(a-TX+12,4)-2,np.mod(c,4)-2)<.75;r,t=mix(full(a,'teal'),.2+0*a,q,'white',.6);q=np.abs(c-tz-8.9)<.35;r,t=mix(r,t,q,'gold',.3);return r,t,0
g.obj();g.sdf((TX-24,TX,TY-16,TY+3,tz,tz+17),[(smin(2,ell((TX-12,TY-6,tz+5.2),(6.6,5.4,5.2)),cap((TX-7,TY-5,tz+4),(TX-2.,TY-4,tz+9.5),1.6,.9)),tpm,2),(torus((TX-19,TY-6,tz+5.8),3.1,.8,1),'teal',1.5),(ell((TX-12,TY-6,tz+10.2),(3.3,2.6,1.2)),('teal',.9),2),(ell((TX-12,TY-6,tz+12.2),(1.1,1.1,1.1)),'gold',2)])
def cup(x,y,z): g.obj();g.sdf((x-6,x+7,y-5,y+6,z,z+7),[(sub(cyl((x,y,z+.6),2.1,4.6,.5,.8,3.3),cyl((x,y,z+3.4),2.5,4,.2,.8)),lambda X,V,lx,lv,w,h,w3:(np.where(np.abs(w3[2]-z-4.4)<.4,R('gold'),R('white')),.1+0*w3[0],0),1.5),(cyl((x,y,z+.6),2.4,3.5,.2,.8),('orange',-.4),1),(cyl((x,y,z),5,1,.4,.75),('white',0),1),(torus((x+3.6,y,z+3.2),1.2,.4,1),('white',0))])
cup(TX-22,TY+7,tz);cup(TX+4,TY+11,tz)
g.obj();g.sdf((TX+6,TX+32,TY-12,TY+8,tz,tz+9),[(cyl((TX+19,TY-3,tz),10,1.3,.6,.68),lambda X,V,lx,lv,w,h,w3:(np.where(np.abs(np.hypot(w3[0]-TX-19,(w3[1]-TY+3)/.68)-8.3)<.35,R('gold'),R('white')),0*w3[0],0),1)]+[(box((TX+13.5+5.2*i,TY-3+(i%2)*2-1,tz+2.8),(2.2,4.6,1.6),1.3),lambda X,V,lx,lv,w,h,w3:(full(w3[0],'leaf'),.5+.6*S(w3[1]*5)*.5-np.where(np.abs(np.mod(w3[1],4)-2)<.3,1,0),0),.8) for i in range(3)]+[(box((TX+19,TY-2,tz+5.4),(4.8,2,1.5),1.2),lambda X,V,lx,lv,w,h,w3:(full(w3[0],'leaf'),.9+.3*S(w3[0]*5),0),.8)])
def candle(x,y,z,r=2.8,h=6.5,rn='rose'):
    g.gr=CAND;g.obj();g.sdf((x-5,x+5,y-5,y+5,z,z+h+1),[(cyl((x,y,z),r,h,.7,.8),lambda X,V,lx,lv,w,hh,w3:(full(w3[0],rn),.6+.9*(w3[2]-z)/h,.25*(w3[2]-z)/h)),(cyl((x,y,z),r+1.3,1,.4,.8),'gold',1)]);g.obj(0);sy=y-z-h
    g.paint(x-2,x+2,sy-6,sy+1,lambda X,V:(np.hypot((X-x)/(1.25*np.clip((V-sy+6)/4,0,1)+.05),(V-sy+2.2)/2.9)<1,'glow',7.2-3.*np.hypot((X-x)/1.2,(V-sy+1.4)/3),1.),y+1);g.gr=0
candle(TX+2,TY-10,tz)
def cushion(x,y,rn,rn2):
    def f(P): X,Y=(P[0]-x),(P[1]-y)*1.38;k=((np.abs(X)/17.5)**3+(np.abs(Y)/17.5)**3)**(1/3);hh=5.5*np.clip(1-k**2.2,0,1)**.5*(1-.45*np.exp(-(X*X+Y*Y)/9));return np.maximum((k-1.04)*12,0)*.7+np.maximum(np.abs(P[2]-4)-hh-.5,0)*.5
    def m(A,B,lx,lv,w,h,w3):
        X,Y=w3[0]-x,(w3[1]-y)*1.38;k=((np.abs(X)/17.5)**3+(np.abs(Y)/17.5)**3)**(1/3);r=full(X,rn);a=np.arctan2(Y,X);d=np.hypot(X,Y);t=np.where((A+B)%2==0,.07,-.07)-.3*np.exp(-np.abs(np.mod(a,pi/4)-pi/8)*20)*(d<11)
        pt=np.abs(d-8-1.9*np.cos(a*8))<.5;r,t=mix(r,t,pt,rn2,.1);r,t=mix(r,t,k>.93,rn2,.1+.5*S(a*50));return r,t,0
    g.obj();g.sdf((x-20,x+20,y-15,y+15,0,11),[(f,m,.4)],120);g.obj(3);g.ball(x,y-6.4,1.3,rn2,5,y+4)
    for sx in(-1,1):
        for i in range(3): g.line((x+sx*16,y+9.5),(x+sx*(17.5+i*.8),y+13-i*.8),.6,rn2,4.6,y+14)
cushion(250,164,'maroon','gold');cushion(350,164,'teal','gold')
# =============================================== front-left bookshelf
SX0,SX1,SY,SH=8,104,212,36
g.obj();g.cube(SX0,SY-20,2,SX1-SX0,20,SH-2,wood('walnut','x',.3));g.obj();g.sdf((SX0-5,SX1+5,SY-25,SY+4,SH-2,SH+4),[(box(((SX0+SX1)/2,SY-10,SH+1.2),(50.5,11.8,1.9),1.7),wood('walnut','x',.7,11,3),.7)])
for a,b in((SX0+3,SX0+46),(SX0+50,SX1-3)):
    for z0,z1 in((4,18),(20,34)): g.obj(0);g.front(a,b,z0,z1,SY+.05,lambda X,V,lx,lv,w,h,w3=None:(full(X,'walnut'),-2.8-.9*np.clip(1-(h-1-lv)/8,0,1)-.8*np.clip(1-lx/5,0,1)+.4*wood('walnut','x')(X,V,lx,lv,w,h)[1],0),False)
rs=np.random.RandomState(4);cols=['maroon','pink','navy','teal','cream','rose','gold','lilac','blue','sage','orange','white']
def row(x,x1,z,hm):
    i=0
    while x<x1-2.5: w=rs.choice([2.5,3,3.5,4,4.5]);h=rs.randint(hm*2-7,hm*2)/2;rn=cols[rs.randint(len(cols))];g.obj(2);g.front(x,x+w,z,z+h,SY+.3,spine(rn,-.15+rs.uniform(-.3,.3),rs.randint(9),w,h));x+=w;i+=1
    return x
row(SX0+4,SX0+35,20,13.5);row(SX0+4,SX0+27,4,13.5);row(SX0+63,SX1-4,20,13.5);row(SX0+51,SX0+74,4,13.5)
g.obj();g.sdf((SX0+29,SX0+47,SY-5,SY+3,4,15),[(box((SX0+37.5,SY-.5,8.8),(7,2.6,4.6),1.),lambda X,V,lx,lv,w,h,w3:(full(w3[0],'oak'),np.where((np.floor(w3[0]/1.5)+np.floor(w3[2]/1.5))%2==0,.5,-.6),0))])
pot(SX0+41,SY-1,20,2.9,5,'blue','dot');g.obj(3)
for i,a in enumerate((-2.4,-1.95,-1.55,-1.15,-.75)): g.leaf(SX0+41,SY-26,a,7,1.25,'sage',3.6+.3*(i%3),SY+1.5+.1*i,0)
g.obj();cxx=SX0+56;g.sdf((cxx-8,cxx+8,SY-5,SY+5,20,35),[(ell((cxx,SY,24.5),(4.2,3.4,4.5)),'orange',1.5),(ell((cxx,SY+1,29.8),(3.5,2.8,3)),('orange',.3),1.5),(cap((cxx-2.2,SY+1,32),(cxx-2.9,SY+1,34.2),1.,.2),'orange'),(cap((cxx+2.2,SY+1,32),(cxx+2.9,SY+1,34.2),1.,.2),'orange'),(ell((cxx,SY+2.6,23.6),(2.2,1.4,3)),('cream',.2),1)]);g.obj(3)
for s in(-1,1): g.line((cxx+s*1.1,SY+3-29.6),(cxx+s*2.2,SY+3-29.9),.6,'ink',.5,SY+6)
g.obj();g.sdf((SX0+75,SX1-3,SY-6,SY+3,4,17),[(box((SX0+84,SY-1,9.6),(7.4,2.8,5.4),1.),cloth('rose',0),.6),(box((SX0+84,SY-.6,14.2),(7.9,3,1.3),.9),('maroon',0),1)]);g.obj(3);g.ball(SX0+84,SY+2-10,1.4,'gold',5,SY+4)
z=SH+3.1
def vinyl(X,V,lx,lv,w,h,w3):
    x,y,c,n=w3;dx=x-34;dy=(y-SY+11)/.66;d=np.hypot(dx,dy);a=np.arctan2(dy,dx);r=full(x,'black');t=-2.6+.35*S(d*7)+1.9*np.clip(np.cos(a*2+1.1),0,1)**6;r,t=mix(r,t,d<3.5,'pink',.1);r,t=mix(r,t,(d<2.5)&(d>2),'maroon',-.5);r,t=mix(r,t,d<.7,'gold',.8);return r,t,0
g.obj();g.sdf((16,58,SY-22,SY,z-1,z+7),[(box((36,SY-11,z+2.6),(17.5,8.6,2.6),1.4),wood('oak','x',.3),.7)]);g.obj(2);g.sdf((20,50,SY-20,SY-2,z+5,z+8),[(cyl((34,SY-11,z+5),11,1.2,.4,.66),vinyl)])
g.obj(3);g.ball(50,SY-17-z-5.5,1.7,'metal',5,SY-14);g.line((50,SY-17-z-5.5),(48.5,SY-10-z-6),.9,'metal',5.6,SY-9);g.line((48.5,SY-10-z-6),(44,SY-8.5-z-6),.9,'metal',5.6,SY-7);g.ball(51,SY-5-z-5.6,1.1,'gold',5,SY-3)
pot(71,SY-11,z,7.5,8.5,'terra','zig');bush(71,SY-11,z+8.5,19,21,3.1,'leaf',1.45,21)
for i,(c,w,d)in enumerate((('navy',15,11),('pink',13.5,10),('cream',12,9))): book(85+i*.6,SY-17+i*.5,z+i*2.2,w,d,2.2,c)
# =============================================== cat bed, tall mirror, plants, basket
CX,CY=478,166
def ring(P): a=np.arctan2((P[1]-CY)/.68,P[0]-CX);return(np.sqrt((np.hypot(P[0]-CX,(P[1]-CY)/.68)-22)**2+(P[2]-6.2)**2)-(6.2+.9*np.abs(np.cos(a*9))))*.62
def rm(X,V,lx,lv,w,h,w3): return full(w3[0],'cream'),-.2+.9*(vn(X*.45,V*.45,77)-.5)+.5*(vn(X*.9,V*.9,78)-.5),0
def bm(X,V,lx,lv,w,h,w3): q=np.hypot(np.mod(w3[0],8)-4,np.mod(w3[1]+4*(np.floor(w3[0]/8)%2),8)-4);d=np.hypot(np.mod(w3[0],8)-4,np.mod(w3[1],6)-3);return np.where(d<1.1,R('white'),R('pink')),-.7+.5*(vn(X*.3,V*.3,79)-.5)+(d<1.1)*.6,0
g.obj();g.sdf((CX-33,CX+33,CY-27,CY+25,0,16),[(ring,rm),(ell((CX,CY,2),(21,14,4.6)),bm)],110)
MX,MY=576,106
def marr(P,ex): 
    x=(P[0]-MX-(P[2]-35)*.07);z=P[2]-32;c=np.maximum(z-22,0);return np.maximum(np.hypot(np.maximum(np.abs(x)-0,0),c*1.)-14-ex if False else np.where(z>22,np.hypot(x,c)-14-ex,np.abs(x)-14-ex),-z-31-ex)
g.obj();g.sdf((MX-22,MX+22,MY-4,MY+4,0,76),[(sub(lambda P:np.maximum(marr(P,2.4),np.abs(P[1]-MY)-1.9)*.9,lambda P:np.maximum(marr(P,-1.0),MY-.2-P[1])),wood('gold','z',-.6),1.2),(cap((MX-12,MY-2,1),(MX-12,MY+3,1),1.6),'gold',1),(cap((MX+10,MY-2,1),(MX+10,MY+3,1),1.6),'gold',1)])
g.obj(0);g.gr=MIRR
def mg(X,SY): z=MY-.2-SY;d=marr((X,0,z),-1.);q=(X-MX)+z*.8;return d<0,'blue',3.6+.018*z+np.where((q>36)&(q<45),1.2,0)+np.where((q>48)&(q<50.5),.9,0)-np.where(d>-1.2,.9,0),0,(0,1,0)
g.paint(MX-20,MX+20,MY-76,MY+1,mg,MY-.15);g.gr=0
g.obj(3);flower(MX+4,MY-71,3,'pink',MY+4);flower(MX+8.5,MY-69,2.3,'white',MY+4.2);g.leaf(MX+1,MY-71,pi+.3,7,1.7,'leaf',3.6,MY+3.5,-.5);g.leaf(MX+10,MY-68,.5,7,1.7,'leaf',3.9,MY+3.5,.5)
pot(579,196,0,11.5,15,'cream','band');bush(579,196,15,21,42,6.2,'leaf',1.12,31,3.3,.8,split=9,stem=.35)
pot(141,16,0,8.5,12,'terra','zig');bush(141,17,12,15,30,3.,'leaf',.8,33,3.5,.6)
def weave(X,V,lx,lv,w,h,w3): a=np.arctan2(w3[1]-196,w3[0]-540)*11;return full(w3[0],'oak'),.75*S(a*2.4+pi*np.floor(w3[2]/1.8))*np.abs(S(w3[2]/1.8*pi))+.1,0
g.obj();g.sdf((524,556,180,212,0,26),[(sub(cyl((540,196,0),9.5,15,1,.72,11.8),cyl((540,196,12),9.8,6,.4,.72)),weave),(torus((540,196,15),11.3,1.1,2,(1,.72,1)),('oak',.5)),(disp(ell((540,196,14.5),(10,7,5.5)),lambda P:.9*S(P[0]*.8+P[1]*.5)),cloth('pink',.2)),(smin(1.5,cap((530.5,200,16),(532,206,7),2.8,2.4),cap((534,202,16),(536,207,9),2.6,2.)),cloth('pink',0))])
# yarn, slippers, magazine, guitar
g.obj();g.sdf((508,520,194,206,0,10),[(ell((514,200,4),(4.2,3.8,4.1)),lambda X,V,lx,lv,w,h,w3:(full(w3[0],'maroon'),.55*S((w3[0]-514)*2.2+(w3[2]-4)*1.4)+.4*S((w3[0]-514)*1.2-(w3[2]-4)*2.6),0),.6)])
P=[(518,202)];
for i in range(26): P.append((518+i*.75,202.5+2.4*S(i*.42)))
g.obj(0);[g.line(a,b,.7,'maroon',4.2,b[1]+.6) for a,b in zip(P[:-1],P[1:])]
for x in(112.5,121): g.obj();g.sdf((x-5,x+5,62,80,0,7),[(ell((x,71,1.2),(3,6,1.5)),cloth('cream',0)),(ell((x,68,2.2),(3.3,3.4,2.5)),cloth('pink',.2)),(ell((x-.0,70.5,4.3),(1.3,1.,1.1)),'white')])
def zine(X,V,lx,lv,w,h,w3=None):
    c=lx-w/2;r=full(X,'white');t=.1-1.2*np.exp(-np.abs(c)/2)+0*X;q=(c>4)&(c<w/2-4)&(lv>4)&(lv<h*.6);r,t=mix(r,t,q,'teal',-.6+.8*S(lv*.5+c*.3));r,t=mix(r,t,(c<-4)&(lv%4==1)&(lx>4),'metal',-2);r,t=mix(r,t,(c>4)&(c<w/2-6)&(lv%4==1)&(lv>h*.66),'metal',-2);return r,t,0
g.obj();g.cube(150,128,0,26,15,1,zine)
def guitar(x,Y):
    def f(X,SY):
        z=Y-SY;a=-.13;u=(X-x)*np.cos(a)-(z-4)*np.sin(a);v=(X-x)*np.sin(a)+(z-4)*np.cos(a)
        b=np.minimum(np.hypot(u/11.5,(v-11)/11)-1,np.hypot(u/8.6,(v-27)/8.5)-1);b=np.minimum(b,np.where(np.abs(u)<7,np.maximum(np.abs(v-19)/8-1,-1),9));m=b<0;r=full(X,'oak');t=4.3+.45*S(u*1.4+.6*vn(u,v*.2,3))+.5*(u<-3)
        r,t=mix(r,t,m&(b>-.09),'walnut',2.);h=np.hypot(u,v-21);r,t=mix(r,t,h<4.6,'gold',4);r,t=mix(r,t,h<3.7,'ink',1.);r,t=mix(r,t,(np.abs(v-9)<1.1)&(np.abs(u)<5),'walnut',1.8)
        nk=(np.abs(u)<1.7)&(v>24)&(v<62);r,t=mix(r,t,nk,'walnut',np.where(np.mod(v,3)<.5,5.4,2.1)+.5*(u<0));hd=(np.abs(u)<2.8)&(v>=62)&(v<71);r,t=mix(r,t,hd,'walnut',3.6);st=(np.abs(np.mod(u+2.1,.84)-.42)<.13)&(np.abs(u)<1.5)&(v>9)&(v<64);r,t=mix(r,t,st,'cream',5.8)
        return m|nk|hd,r,t
    g.obj();g.paint(x-14,x+20,Y-78,Y+1,f,Y,n=(0,.95,.2))
guitar(318,12)
# =============================================== room frame
def cap_(X,V,lx,lv,w,h,w3=None):
    e=np.minimum(np.minimum(lx,w-1-lx),np.minimum(lv,h-1-lv));return full(X,'wall'),-3.2+.35*(vn(X*.06,V*.06,3)-.5)+np.where(e==0,-1.6,0)+np.where(e==1,1.1,0)+np.where(e==2,.5,0),0
g.obj(2);g.top(-10,0,-113,D+12,0,cap_,False);g.top(600,610,-113,D+12,0,cap_,False);g.top(-10,610,D,D+12,0.2,cap_,False)
