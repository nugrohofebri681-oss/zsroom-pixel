"""The lane in front of the house: Buk Ros, Zila's home, Kak Nisa's kiosk, the coffee stall and the meunasah. Fictional layout."""
import numpy as np
from core import *
import core,props
from props import *
W,D=1680,262;OX,OY=20,246;NAME='jalan'
g=G(1720,520,OX,OY);use(g);WIN_,LAMPH,SIGN,STRG,BULB=2,3,4,1,7
F=64      # facade plane
Hhi=np.zeros((D+40,W+40));Hlo=np.zeros((D+40,W+40))
def solid(x0,x1,y0,y1,hi,lo=0):
    a=np.s_[max(0,int(y0)+20):int(y1)+20,max(0,int(x0)+20):int(x1)+20];q=Hhi[a]<hi;Hlo[a]=np.where(q,np.where((Hhi[a]>lo)&(lo>0),np.minimum(Hlo[a],lo),lo),Hlo[a]);Hhi[a]=np.maximum(Hhi[a],hi)
def blob(x,y,r,ry,hi,lo,seed=0,dens=.35):
    yy,xx=np.mgrid[0:D+40,0:W+40];d=np.hypot((xx-20-x)/r,(yy-20-y)/ry);n=vn(xx*.28,yy*.28,seed+5);q=(d+.55*(vn(xx*.11,yy*.11,seed)-.5)<1)&(n>dens)&(Hhi<hi);Hhi[q]=hi-10*d[q];Hlo[q]=np.where(Hhi[q]>0,lo,lo)
# =============================================== ground
def grass(X,Y,lx,lv,w,h,w3=None):
    x=X/K;y=Y/K;t=-1.35+1.0*(vn(x*.035,y*.05,11)-.5)+.8*(vn(x*.16,y*.2,12)-.5);a=h2(X//2,Y//3,5);c=Y%3;t=t+np.where(a>.80,np.where(c==0,.9,np.where(c==1,.35,-.4)),0)+np.where((a<.13),np.where(c==2,-.7,-.2),0);r=full(X,'grass')
    q=vn(x*.05,y*.07,31)>.74;r,t=mix(r,t,q&(h2(X,Y,6)>.35),'oak',-2.1+.5*h2(X,Y,7));return r,t,0
def conblock(X,Y,lx,lv,w,h,w3=None,rn='paving',d=-1.0):
    a=14;b=10;j=Y//b;x=X+(j%2)*(a//2);i=x//a;u=x%a;v=Y%b;t=d+(h2(i,j,4)-.5)*.9+.5*(vn(X*.02,Y*.03,5)-.5)+.25*(h2(X,Y,8)-.5);e=(u==0)|(v==0);t=np.where(e,d-1.5,t)+np.where((~e)&((u==1)|(v==1)),.45,0)-np.where((u==a-1)|(v==b-1),.3,0);r=full(X,rn)
    m=e&(vn(X*.03,Y*.04,15)>.62);r,t=mix(r,t,m,'grass',-2.);return r,t,0
def hexa(X,Y,lx,lv,w,h,w3=None):
    s=20.;q=(X*2/3)/s*1.5;y=Y/.62;rr=(-X/3+np.sqrt(3)/3*y)/s*1.5;xx=q;zz=rr;yy=-xx-zz;rx,ry,rz=np.round(xx),np.round(yy),np.round(zz);dx,dy,dz=np.abs(rx-xx),np.abs(ry-yy),np.abs(rz-zz);rx=np.where((dx>dy)&(dx>dz),-ry-rz,rx);rz=np.where((dz>dy)&(dz>=dx)&~((dx>dy)&(dx>dz)),-rx-ry,rz)
    fx,fz=xx-rx,zz-rz;fy=-fx-fz;e=np.maximum(np.maximum(np.abs(fx-fy),np.abs(fy-fz)),np.abs(fz-fx));t=-1.0+(h2(rx,rz,4)-.5)*1.0+.25*(h2(X,Y,8)-.5)-np.where(e>.90,1.5,np.where(e>.78,np.where(fx+fz*1.2>0,-.35,.45),0));r=np.where(h2(rx,rz,9)>.82,R('terra'),R('paving'));t=np.where(h2(rx,rz,9)>.82,t-.5,t);r,t=mix(r,t,(e>.90)&(vn(X*.03,Y*.04,15)>.62),'grass',-2.);return r,t,0
def asphalt(X,Y,lx,lv,w,h,w3=None):
    x=X/K;y=Y/K;t=-2.15+.7*(vn(x*.02,y*.05,21)-.5)+.5*(vn(x*.3,y*.3,22)-.5);n=h2(X,Y,23);t=t+np.where(n>.93,1.0,np.where(n<.08,-.6,.3*(n-.5)))
    v=(lv/h);t=t+.35*np.exp(-((v-.27)/.07)**2)+.35*np.exp(-((v-.74)/.07)**2)-.3*np.exp(-((v-.5)/.05)**2);r=full(X,'road')
    c=vn(x*.05+3*vn(x*.2,y*.2,3),y*.09,24);r,t=mix(r,t,np.abs(c-.5)<.0075,'road',-3.2);p=vn(x*.018,y*.03,29)>.80;t=t-np.where(p,.45,0)
    m=(np.abs(lv-h/2)<3)&(np.mod(x,58)<30)&(h2(X,Y,25)>.05);r,t=mix(r,t,m,'white',-1.3-.5*(h2(X//3,Y//2,3)>.7));return r,t,0
g.obj(0);g.top(-20,W+20,-10,D+14,0,grass,False)
SW0,SW1,GT1,RD1,KB1=122,144,152,224,232
g.top(-20,W+20,SW0,SW1,.2,hexa,False)
def kerb(X,Y,lx,lv,w,h,w3=None): k=(X//40)%2==0;r=np.where(k,R('white'),R('black'));return r,np.where(k,-.9,.4)+.5*(h2(X,Y,3)-.5)-np.where(X%40==0,1,0)+np.where(lv<2,.5,0),0
def slab(X,Y,lx,lv,w,h,w3=None): u=X%36;t=-1.3+.4*(h2(X//36,0*X,3)-.5)+.3*(h2(X,Y,6)-.5)-np.where(u==0,1.6,0)+np.where(u==1,.5,0);q=(u>13)&(u<23)&(lv>4)&(lv<h-4)&(lv%3<2);return full(X,'metal'),np.where(q,-3.3,t),0
g.top(-20,W+20,SW1,GT1-2,.1,slab,False);g.obj(2);g.front(-20,W+20,0,2,GT1,kerb,False);g.top(-20,W+20,GT1-3,GT1,2,kerb,False)
g.obj(0);g.top(-20,W+20,GT1,RD1,0,asphalt,False);g.obj(2);g.top(-20,W+20,RD1+2,RD1+5,2,kerb,False);g.front(-20,W+20,0,2,RD1+5.01,kerb,False)
# =============================================== foliage helpers
def leaves(x,sy,rx,ry,Y,rn='leaf',n=160,ln=5,wd=1.7,tb=3.2,seed=0,core_=True,fl=None):
    """leafy crown: dark heart, then leaf strokes from back to front, lit from the upper left"""
    rs=np.random.RandomState(seed);g.obj(3)
    if core_:
        def f(X,V): d=np.hypot((X-x)/rx,(V-sy)/ry)+.35*(vn(X*.22,V*.22,seed)-.5);return d<.86,rn,1.15+.8*vn(X*.5,V*.5,seed+2)-.5*(V-sy)/ry,0,((X-x)/rx*.6,.7,-(V-sy)/ry*.6)
        g.paint(x-rx,x+rx,sy-ry,sy+ry,f,Y)
    P=[]
    for i in range(n): a=rs.uniform(0,2*pi);q=np.sqrt(rs.uniform(.02,1));P.append((np.sin(a)*q,np.cos(a)*q))
    P.sort(key=lambda p:-p[0]-.3*p[1]+rs.uniform(-.25,.25)) if 0 else P.sort(key=lambda p:np.hypot(*p)*-1+rs.uniform(-.35,.35))
    for i,(v,u) in enumerate(P):
        k=S(u*5+seed)*S(v*6+seed*2);t=tb-.95*v-.65*u+.6*k+rs.uniform(-.5,.5);a=np.arctan2(v*ry+ry*.25,u*rx)+rs.uniform(-.7,.7);g.leaf(x+u*rx*.94,sy+v*ry*.94,a,ln*rs.uniform(.75,1.2),wd*rs.uniform(.8,1.2),rn,t,Y+.05+i*.002,rs.uniform(-.3,.5),False)
    if fl:
        for i in range(fl[1]): a=rs.uniform(0,2*pi);q=np.sqrt(rs.uniform(0,1))*.95;u,v=np.cos(a)*q,np.sin(a)*q;flower(x+u*rx,sy+v*ry,fl[2]*rs.uniform(.8,1.15),fl[0] if rs.rand()>.25 else fl[3],Y+1+i*.01,'gold' if fl[2]>1.4 else 'white',5,4.4-.7*v-.5*u)
def tree(x,y,h,rx,ry,rn='leaf',seed=0,n=260,fruit=None,shadow=True):
    rs=np.random.RandomState(seed);g.obj(3)
    def trunk(X,V):
        z=y-V;c=x+2.5*S(z*.05+seed)*(z/h);hw=3.4+2.6*np.exp(-z/5)-.9*z/h;u=(X-c)/hw;return (np.abs(u)<1)&(z>0)&(z<h+8),'walnut',3.5-1.3*u+.7*S(z*.9+3*vn(X*.5,z*.1,seed))*(1-np.abs(u))-.8*(vn(X*.8,z*.25,seed+1)>.7),0,(u*.7,.7,0)
    g.paint(x-9,x+9,y-h-8,y+1,trunk,y)
    for a,l in((-2.5,rx*.5),(-.7,rx*.5),(-1.9,ry*.6),(-1.2,ry*.6)): g.line((x,y-h+2),(x+np.cos(a)*l,y-h-4+np.sin(a)*l),2.2,'walnut',2.8,y+.02)
    for i,(u,v,s) in enumerate(((-.5,-.05,.62),(.52,.0,.6),(0,-.5,.66),(-.28,.28,.55),(.3,.3,.55),(0,.02,.62))): leaves(x+u*rx,y-h-ry*.72+v*ry,rx*s,ry*s,y+.1+i*.25,rn,n//6,5.2,1.8,3.15-.35*v-.3*u,seed*7+i)
    if fruit:
        for i in range(16): a=rs.uniform(0,2*pi);q=rs.uniform(.3,.9);fx,fy=x+np.cos(a)*q*rx,y-h-ry*.72+np.sin(a)*q*ry*.9;g.line((fx,fy-4),(fx,fy-1),.5,'leaf',2.5,y+2);g.ball(fx,fy,2.1,fruit,3.9,y+2.1,sq=1.25)
    if shadow: solid(x-3,x+3,y-3,y+3,h);blob(x,y,rx*1.02,rx*.62,h+ry*1.5,h*.72,seed)
def palm(x,y,h,lean=8,sd=0,sc=1.,shadow=True,Y=None):
    Y=y if Y is None else Y;g.obj(3);n=26;P=[(x+lean*(i/n)**2,y-h*i/n) for i in range(n+1)];rs=np.random.RandomState(sd)
    for i,(a,b) in enumerate(zip(P[:-1],P[1:])): g.line(a,b,5.4-2.3*i/n+1.6*(i==0),'paving' if sd%2 else 'walnut',3.0+(i%2)*.75,Y)
    tx,ty=P[-1]
    for lay,(k,t0) in enumerate(((9,2.2),(11,3.3))):
        for a in np.linspace(-pi-.55,.55,k): L_=(38-lay*5)*sc*rs.uniform(.88,1.1);g.leaf(tx,ty,a+rs.uniform(-.1,.1),L_,5.2*sc,'leaf' if (lay+k)%3 else 'grass',t0+rs.uniform(-.4,.5)-.3*np.cos(a),Y+.3+lay,(1.35 if np.cos(a)>0 else -1.35)*(.45+.55*abs(np.cos(a))),split=13)
    for d in((-3,2),(2.6,2.4),(0,4),(-.5,1)): g.ball(tx+d[0],ty+d[1],2.6*sc,'orange' if sd%2 else 'leaf',3.4,Y+2)
    if shadow: solid(x-2,x+2,y-2,y+2,h);blob(x+lean,y,26*sc,17*sc,h+8,h-8,sd,.5)
def shrub(x,y,rx,ry,rn='leaf',seed=0,n=70,fl=None,ln=4,z=0): leaves(x,y-ry*.85-z,rx,ry,y,rn,n,ln,1.5,3.3,seed,True,fl);solid(x-rx*.8,x+rx*.8,y-4,y+2,z+ry*1.5)
def tuft(x,y,n=7,l=9,rn='grass',seed=0):
    rs=np.random.RandomState(seed);g.obj(3)
    for i in range(n): g.leaf(x+rs.uniform(-3,3),y,-pi/2+rs.uniform(-.6,.6),l*rs.uniform(.6,1.1),.9,rn,3.2+rs.uniform(-.7,.9),y+.01*i,rs.uniform(-.5,.5),False)
# =============================================== sky and far trees
g.gr=GLASS;g.obj(0);g.paint(-20,W+20,-OY,-80,lambda X,V:(V<-60,'blue',4.,0,(0,1,0)),-60);g.gr=0
g.gr=9
def ridge(base,amp,sc,rn,t0,Y,sd,rough=.5):
    g.obj(0);g.paint(-20,W+20,-OY,-60,lambda X,V:(-V<base+amp*((vn(X*sc+sd,0*X,sd)-.3)+.3*(vn(X*sc*5,0*X,sd+1)-.5))+rough*3*(vn(X*.5,0*X,sd+2)-.5),rn,t0+.9*(vn(X*.06,V*.09,sd+4)-.5)+.5*(vn(X*.4,V*.4,sd+5)-.5)-.012*(-V-base)*-1,0,(0,.8,.6)),Y)
ridge(188,34,.006,'lilac',3.3,-59,3);ridge(180,26,.011,'teal',3.1,-58,9);ridge(170,20,.02,'mint',2.2,-57,15)
rs=np.random.RandomState(7)
for i in range(62):
    x=-15+i*28+rs.uniform(-7,7);h=150+rs.uniform(-8,16);leaves(x,-h-4,24+rs.uniform(-4,6),20+rs.uniform(-4,5),-52+i*.01,'leaf' if i%3 else 'sage',46,7,2.5,2.2+.3*(i%2),100+i)
g.obj(0);g.paint(-20,W+20,-152,-6,lambda X,V:(V>-158+6*vn(X*.1,0*X,3),'leaf',.9+.9*vn(X*.14,V*.14,8)+.5*vn(X*.6,V*.6,9)),-51)
for row_,(sy_,n_,rx_,ry_,tb_,rn_) in enumerate(((-122,58,25,19,2.3,'sage'),(-94,54,26,19,2.5,'leaf'),(-64,52,26,18,2.7,'sage'),(-36,50,26,17,2.9,'leaf'),(-14,60,22,13,3.1,'leaf'))):
    for i in range(n_):
        x=-15+i*(W+40)/n_+rs.uniform(-8,8)
        if row_<4 and any(a<x<b for a,b in((100,280),(410,600),(1390,1550))): continue
        leaves(x,sy_+rs.uniform(-6,6),rx_+rs.uniform(-4,6),ry_+rs.uniform(-3,4),-50+row_*2+i*.01,rn_ if i%4 else 'grass',48,7,2.5,tb_-.5*(i%4==0)+.25*(i%2),900+row_*80+i)
for i in range(17): x=20+i*101+rs.uniform(-20,20);[g.leaf(x+rs.uniform(-2,2),-22,a,rs.uniform(34,46),6.2,'grass',3.0+rs.uniform(-.5,.5)-.4*np.cos(a),-38,(1. if np.cos(a)>0 else -1.)*(.25+.5*abs(np.cos(a))),split=6) for a in(-2.5,-.65,-2.1,-1.05,-1.75,-1.4)]
for x,h,l,s in((338,112,10,1),(742,120,-12,2),(1022,112,9,3),(1318,118,-10,5),(34,96,-9,4),(1628,104,10,7)): palm(x,-50+44,h+52,l,s,1.1,False,-46)
g.gr=0
# =============================================== houses
def rooftile(x0,x1,ez,eY,rz,rY,hipl=46,hipr=46,rn='terra',seed=0,ov=0,rows=5.4):
    """hipped roof seen from the front: eave at (eY,ez), ridge at (rY,rz)"""
    k=g.K;y0=eY-ez;y1=rY-rz;X,V=np.meshgrid(np.arange(int(x0*k),int(x1*k)),np.arange(int(y1*k),int(y0*k)));x=(X+.5)/k;v=(V+.5)/k;s=(y0-v)/(y0-y1);L_=x0+hipl*s;R_=x1-hipr*s;m=(x>L_)&(x<R_)
    Y=eY+(rY-eY)*s;Z=ez+(rz-ez)*s;hl=(x-x0)<hipl*.0;row=np.floor((y0-v)/rows);f=((y0-v)/rows)%1;tw=5.2;cx=(x+(row%2)*tw/2)/tw;i=np.floor(cx);u=cx-i-.5
    t=3.2+1.5*np.cos(u*pi)-.9*(f<.20)+.35*(f>.8)-1.0*(np.abs(u)>.44)+(h2(i,row,seed)-.5)*1.1+.5*(vn(x*.03,v*.05,seed+1)-.5)*2-.35*s+.2*(h2(X,V,3)-.5);t=np.where((f<.2)&(np.abs(u)<.3),t-.3,t);r=full(x,rn);mo=(h2(i,row,seed+2)>.985-.10*(vn(x*.05,v*.08,seed+7)>.7));t=t-.9*mo;dk=(vn(x*.03,v*.02,seed+4)-.5)*1.1;t=t-dk*.8*s
    lap=np.minimum(x-L_,R_-x);cap_=(lap<3.2)|(s>1-3.4/(y0-y1));q=np.where(s>1-3.4/(y0-y1),x/4.4,(y0-v)/4.4)%1;t=np.where(cap_,4.1+.9*np.cos((q-.4)*5)-.9*(q<.14)-.5*(lap<.8),t)
    g.obj();g.put(X[m],V[m],Z[m],(u[m]*.5,.55,.8),r[m],t[m])
    g.obj(2);g.front(x0,x1,ez-4,ez,eY,('white',.2));g.front(x0,x1,ez-5,ez-4,eY-.5,('walnut',-1.5),False);solid(x0,x1,rY,eY,ez+6,ez-4);yy,xx=np.mgrid[0:D+40,0:W+40];sy=np.clip((eY-(yy-20))/(eY-rY),0,1);a=np.s_[0:int(eY)+20,int(x0)+20:int(x1)+20];Hhi[a]=np.maximum(Hhi[a],(ez+(rz-ez)*sy)[a])
def plaster(rn,rn2,zb,d=0.,d2=0.):
    def f(X,V,lx,lv,w,h,w3=None):
        z=V/K;t=d+.35*(vn(X*.03,V*.04,5)-.5)+.25*(h2(X,V,6)-.5);r=full(X,rn);r,t=mix(r,t,z<zb,rn2,d2+.35*(vn(X*.05,V*.05,8)-.5)+.25*(h2(X,V,6)-.5));t=t+np.where(np.abs(z-zb)<.5,-1,0)+np.where((z>zb+.5)&(z<zb+1.5),.7,0);st=(vn(X*.09,0*V,9)>.66)*np.clip(1-(z-8)/14,0,1)*.8;return r,t-st-np.where(z>88,.7*(z-88)/12,0),0
    return f
def wind(x0,x1,z0,z1,Y,rn,cur=None,shut=None):
    g.obj();g.front(x0-4,x1+4,z0-4,z1+5,Y+.8,wood(rn,'x',.3));g.obj(2);g.gr=WIN_;w=x1-x0
    def gl(X,V,lx,lv,ww,h,w3=None):
        u=lx/ww;v=lv/h;r=full(X,'blue');t=-.9+1.3*v+.4*S(u*3+v*2);q=np.abs(np.mod(lx+lv*.7,46)-12)<4;t=t+q*.8;e=full(X,'gold')*0+.55+.35*v
        if cur: k=np.minimum(u,1-u)<.27-.10*np.clip(1-np.abs(v-.35)*3,0,1);r=np.where(k,R(cur),r);t=np.where(k,-.3+.8*S(lx*.8),t);e=np.where(k,.45,e);l=(v>.84);r=np.where(l,R(cur),r);t=np.where(l,.2+.7*S(lx*.5),t)
        return r,t,e
    g.front(x0,x1,z0,z1,Y+1,gl,False);g.gr=0
    for u in(.5,): g.front(x0+w*u-1,x0+w*u+1,z0,z1,Y+1.6,wood(rn,'z',.3))
    g.front(x0,x1,(z0+z1)/2+5,(z0+z1)/2+6.5,Y+1.5,wood(rn,'x',.2))
    for i in range(1,int(w/5)): g.front(x0+i*5,x0+i*5+.5,z0,z1,Y+1.4,('black',.3),False)
    g.obj();g.cube(x0-7,Y,z0-7,w+14,5,3,('white',.1))
    if shut:
        for a,b in((x0-17,x0-4.5),(x1+4.5,x1+17)): g.obj();g.front(a,b,z0-2,z1+3,Y+1.5,lambda X,V,lx,lv,ww,h,w3=None:(full(X,shut),.1+np.where((lx<3)|(lx>ww-4)|(lv<3)|(lv>h-4),.4,np.where(lv%5==0,-1.5,np.where(lv%5==4,.6,-.2))),0))
def fdoor(xc,H,Y,rn,z0=8):
    def d(X,SY):
        z=Y-SY-z0;u=X-xc;r=full(X,rn);t=wood(rn,'z',3.5,0,0,.6)((X*K).astype(int),(z*K).astype(int),0,0,0,0)[1]
        for a,b in((6,30),(36,H-7)):
            for cx in(-8,8): e=np.minimum(6.3-np.abs(u-cx),np.minimum(z-a,b-z));tl=((b-z)<=e+.01)|((u-cx+6.3)<=e+.01);t=t+np.where((e>0)&(e<.55),np.where(tl,-1.9,1.1),0)+np.where((e>1.6)&(e<2.2),np.where(tl,1.,-1.1),0)+np.where(e>2.2,.25,0)
        return (np.abs(u)<17)&(z<H)&(z>0),r,t
    g.obj();g.paint(xc-24,xc+24,Y-H-z0-8,Y-z0,lambda X,V:((np.abs(X-xc)<21.5)&(Y-V-z0<H+5),'white',4.2+.8*(X<xc-20.5)-np.where(np.abs(np.abs(X-xc)-17.5)<.5,2,0)-np.where(np.abs(np.abs(X-xc)-19.3)<.3,1,0)),Y+.3,n=(0,1,0));g.obj(2);g.paint(xc-18,xc+18,Y-H-z0,Y-z0,d,Y+.5,n=(0,1,0));g.obj(3);g.ball(xc+13,Y-z0-36,1.6,'gold',5,Y+2)
def porch(x0,x1,y0,y1,z=8,rn='terra'):
    g.obj();g.top(x0,x1,y0,y1,z,tiles(rn,15,-.9,1.3,.35,3));g.front(x0,x1,0,z,y1,lambda X,V,lx,lv,w,h,w3=None:(full(X,'white'),-.2-np.where(lx%30==0,1,0)+np.where(lv>h-3,.6,0)-.7*(lv<4),0))
def step(x0,x1,y,z=4,d=6): g.obj();g.cube(x0,y,0,x1-x0,d,z,('paving',0),conblock)
def pillar(x,y,z0,z1,rn='white',r=3.6):
    g.obj();g.cube(x-r,y-r*.8,z0,2*r,r*1.6,z1-z0,(rn,.2));g.obj();g.cube(x-r-1.2,y-r*.8-1,z0,2*r+2.4,r*1.6+2,5,(rn,0));g.cube(x-r-1.2,y-r*.8-1,z1-5,2*r+2.4,r*1.6+2,4,(rn,.3));solid(x-r,x+r,y-r,y+r,z1)
def body(x0,x1,z1,m,Y=F): g.obj(2);g.front(x0,x1,0,z1,Y,m,False);solid(x0,x1,-20,Y,z1)
def wallamp(x,z,Y): g.obj();g.cube(x-1.5,Y,z,3,3,6,'black');g.gr=LAMPH;g.ball(x,Y+5-z-1,2.9,'glow',5.2,Y+6,1.);g.gr=0
def pathway(x0,x1,y0,y1): g.obj(0);g.top(x0,x1,y0,y1,.15,conblock,False)
def fence(x0,x1,y,low='white',iron='black',h=34,lowh=13):
    g.obj(2);g.cube(x0,y-3,0,x1-x0,6,lowh,lambda X,V,lx,lv,w,hh,w3=None:(full(X,low),-.1+.3*(vn(X*.05,V*.1,3)-.5)+.25*(h2(X,V,2)-.5)-np.where(lv<5,.7*(1-lv/5),0),0),(low,.1));g.obj(0)
    for x in np.arange(x0+3,x1-1,5): g.line((x,y-lowh),(x,y-h),.9,iron,3.2,y);g.leaf(x,y-h+1,-pi/2,4,1.1,iron,4.,y+.1,0,False)
    for z in(lowh+3,h-4): g.line((x0,y-z),(x1,y-z),1.1,iron,3.8,y+.1)
    for x in np.arange(x0+5.5,x1-4,10): g.paint(x-3,x+3,y-lowh-13,y-lowh-5,lambda X,V:(np.abs(np.hypot(X-x,V-y+lowh+9)-2.1)<.45,iron,4.2),y+.1)
    solid(x0,x1,y-2,y+2,lowh)
def gpost(x,y,rn='white',h=42):
    g.obj();g.cube(x-5,y-5,0,10,10,h,(rn,.1));g.obj();g.cube(x-6.5,y-6.5,h,13,13,3,(rn,.3));g.ball(x,y-h-6.5,3.6,rn,5,y+4);solid(x-5,x+5,y-5,y+5,h+6)
# ---------------- Buk Ros (left)
B0,B1=66,306
g.obj();body(B0,B1,104,plaster('pink','terra',34,-.1,-.2));porch(B0+74,B1-10,F,F+22,8,'maroon')
fdoor(196,80,F,'oak');wind(92,134,38,76,F,'oak','yellow');wind(238,282,38,76,F,'oak','yellow')
rooftile(B0-10,B1+10,106,F+12,140,6,54,54,'maroon',3)
for x in(B0+80,B1-16): pillar(x,F+19,8,98,'white',3.2)
step(178,214,F+22);pathway(180,212,F+28,SW0);fence(50,170,116,'pink');fence(222,322,116,'pink');gpost(174,116,'pink');gpost(218,116,'pink')
for i,(x,c,c2,rr) in enumerate(((118,'yellow','gold',5),(136,'pink','rose',4.6),(154,'maroon','pink',5))): pot(x,F+32,0,6,8.5,('terra','blue','cream')[i],('zig','dot','band')[i]);shrub(x,F+33,9,9,'leaf',30+i,34,(c,7,2.2,c2),4,8)
shrub(86,F+36,16,13,'leaf',11,90,('white',11,2.4,'yellow'));shrub(262,F+34,17,14,'sage',12,90,('lilac',13,2.3,'pink'));shrub(294,F+40,11,11,'leaf',13,60,('maroon',8,2.4,'rose'))
for i,x in enumerate((238,278,304)): tuft(x,F+47,8,8,'grass',i)
# ---------------- Zila's home
Z0,Z1=362,646
body(Z0,Z1,104,plaster('cream','sage',34,.05,-.1));porch(Z0+92,Z1-8,F,F+26,8,'terra')
wind(390,440,38,78,F,'oak','pink','sage');fdoor(524,82,F,'walnut');wind(572,622,38,78,F,'oak','mint')
wallamp(551,62,F);wallamp(497,62,F)
rooftile(Z0-12,Z1+12,106,F+13,146,2,60,60,'terra',1)
for x in(Z0+97,Z1-13): pillar(x,F+23,8,98,'white',3.4)
step(500,548,F+26)
g.obj();g.front(514,534,90,97,F+1.4,('walnut',.4)) if 0 else None
def bench(x,y,w=46,rn='walnut',z=0):
    wd=wood(rn,'x',.5);g.obj()
    for i in range(3): g.cube(x-w/2,y-3+i*0,z+22+i*6,w,1.5,4.4,wd)
    for a in(-w/2+3,w/2-4): g.obj();g.cube(x+a,y-3,z,2,2,38,wood(rn,'z',.2));g.cube(x+a,y+9,z,2,2,15,wood(rn,'z',.2))
    g.obj()
    for i in range(3): g.cube(x-w/2,y-1+i*4.2,z+15,w,3.5,2,wd)
    solid(x-w/2,x+w/2,y-3,y+11,z+17)
bench(596,F+8,42,'walnut',8)
pot(470,F+14,8,5.5,8,'terra','zig');bush(470,F+14,16,15,20,3.2,'leaf',1.1,71,3.5,.7)
# her bougainvillea over the fence, scooter under the eaves
pathway(498,550,F+32,SW0);pathway(646,700,F+20,SW0)
fence(346,490,116,'cream');fence(558,640,116,'cream');gpost(494,116,'cream');gpost(554,116,'cream');gpost(643,116,'cream')
for i,(x,rx,ry,z) in enumerate(((372,26,17,18),(414,23,15,20),(452,19,14,18),(584,22,15,19),(616,18,13,17))): shrub(x,118,rx,ry,'leaf',40+i,110,('pink' if i!=2 else 'white',54,2.5,'rose' if i!=2 else 'pink'),4.4,z-6)
for i,(x,c) in enumerate(((388,'maroon'),(408,'white'),(428,'yellow'))): pot(x,F+30,0,5.6,7.5,('mint','terra','blue')[i],'dot');shrub(x,F+31,8,8,'leaf',60+i,30,(c,6,2.1,'pink'),4,7)
g.obj(0)
for i in range(4): g.top(454+i*.5,454,0,0,0,grass) if 0 else None
def scooter(x,y,rn='maroon',flip=1,trim='white'):
    f=flip;P=lambda u,v,z:(x+f*u,y+v,z);g.obj()
    g.sdf((x-36,x+36,y-9,y+9,0,50),[(torus(P(-20,0,8),6.2,2.3,1),'black',1),(torus(P(21,0,8),6.2,2.3,1),'black',1),(ell(P(-20,0,8),(3.6,1.4,3.6)),'metal',2),(ell(P(21,0,8),(3.6,1.4,3.6)),'metal',2),
      (smin(3,ell(P(-15,0,19),(14,5,6.5)),box(P(-3,0,13),(10,4.4,3),2.2)),rn,2.5),(smin(3,cap(P(9,0,12),P(15,0,30),4.2,3.6),ell(P(21,0,16.5),(8,3.4,2.6))),rn,2.5),(smin(2,ell(P(-14,0,26),(13,4.6,2.8)),ell(P(-22,0,27.5),(6,4,2.4))),('black',.3),1.5),
      (ell(P(16.5,0,34),(4.6,5.4,4)),(rn,.3),2.5),(cap(P(14,-8,37),P(14,8,37),1.1),'black',1.5),(ell(P(20,0,33.5),(1.8,2.8,2.2)),'glow',2),(cap(P(13.5,7,38),P(12,9,44),.6),'black'),(ell(P(12,9,45),(1,2.6,1.9)),'metal',2),(cap(P(-12,5.5,9),P(-30,5.8,11),1.9),'metal',2),(ell(P(-29,0,20.5),(1.8,2.6,1.6)),'maroon',2.5),(box(P(-2,4.6,17),(7,.6,1),.4),trim,1)])
    solid(x-26,x+26,y-4,y+4,32)
tuft(700,F+40,9,10,'grass',5)
# ---------------- big mango tree in the gap
tree(736,92,64,48,36,'leaf',5,330,'orange');
for i in range(7): tuft(712+i*9,96+(i%3)*5,6,8,'grass',80+i)
bench(742,104,44,'oak')
# ---------------- Kak Nisa's kiosk
N0,N1=806,1000;
pathway(N0-6,N1+8,F,SW0);g.obj();body(N0,N1,100,lambda X,V,lx,lv,w,h,w3=None:(full(X,'teal'),wood('teal','z',-.2,7,7,.6)(X,V,lx,lv,w,h)[1],0))
g.obj(0);g.front(N0+14,N1-52,34,99,F+.1,('walnut',-3.1),False)   # dark inside of the shop
def goods(x0,x1,z,Y,hm,seed,cols=('maroon','yellow','leaf','blue','orange','pink','white','teal')):
    rs=np.random.RandomState(seed);x=x0
    while x<x1-3:
        w=rs.choice([4,5,6,7]);h=hm*rs.uniform(.7,1);c=cols[rs.randint(len(cols))];c2=cols[rs.randint(len(cols))];g.obj(2);g.front(x,x+w,z,z+h,Y,lambda X,V,lx,lv,ww,hh,w3=None:(np.where((lv>hh*.35)&(lv<hh*.7),R(c2 if c2!=c else 'white'),R(c)),.1+.6*np.cos(lx/ww*3)-.3+np.where((lv>hh*.45)&(lv<hh*.58)&(lx>2)&(lx<ww-2)&(lx%2==0),-1.5,0),0));x+=w+.4
g.gr=0
for z in(52,68,84): g.obj();g.cube(N0+16,F-2,z-2,N1-N0-70,3,2,wood('oak','x',.3));goods(N0+18,N1-56,z,F+.9,12,int(z))
# counter with jars and a glass case
g.obj();g.cube(N0+12,F,0,N1-N0-62,16,32,wood('oak','z',.2,6,2));g.obj(2);g.cube(N0+9,F-1,32,N1-N0-56,20,3,wood('oak','x',.6));solid(N0+10,N1-48,F,F+19,35)
def kjar(x,y,z,r,h,rn,lid):
    def m(X,V,lx,lv,w,hh,w3): a,b,c,n=w3;u=(c-z)/h;q=u<.75;bl=np.hypot(np.mod(a-x+1.2*np.floor((c-z)/2.2),2.4)-1.2,np.mod(c-z,2.2)-1.1);rr=np.where(q,np.where(h2(np.floor((a-x+1.2*np.floor((c-z)/2.2))/2.4),np.floor((c-z)/2.2),3)>.5,R(rn),R('yellow')),R('blue'));return rr,np.where(q,.5-.9*(bl>1),.9)+np.where(np.abs(a-x+r*.5)<.5,1.2,0),0
    g.obj();g.sdf((x-r-1,x+r+1,y-r,y+r,z,z+h+5),[(cyl((x,y,z),r,h,.9,.8),m,1.5),(cyl((x,y,z+h-.4),r+.3,2.4,.6,.8),lid,2)])
for i,(rn,l) in enumerate((('pink','maroon'),('leaf','maroon'),('orange','teal'),('blue','maroon'),('maroon','teal'))): kjar(N0+20+i*10.5,F+11,35,4.5,10,rn,l)
g.obj();g.cube(N0+76,F+2,35,40,13,15,('blue',.6),('blue',1));g.obj(0);g.front(N0+78,N0+114,36.5,48.5,F+15.1,lambda X,V,lx,lv,w,h,w3=None:(np.where((np.hypot(np.mod(lx,12)-6,np.mod(lv,12)-5)<4),np.where((lx//12+lv//12)%3==0,R('leaf'),np.where((lx//12+lv//12)%3==1,R('gold'),R('rose'))),R('walnut')),np.where((np.hypot(np.mod(lx,12)-6,np.mod(lv,12)-5)<4),.3,-2),0),False)
# hanging sachets in front
for j,x in enumerate(np.arange(N0+18,N1-54,11)):
    if N0+48<x<N0+84: continue   # leave a gap so Kak Nisa can look out
    c=('maroon','yellow','leaf','blue','pink','orange')[j%6];c2=('yellow','maroon','white','orange','teal','white')[j%6]
    for i in range(4+(j*3)%2): g.obj(2);g.front(x,x+7.6,94-i*6.2,99.6-i*6.2,F+21+j*.01,lambda X,V,lx,lv,w,h,w3=None:(np.where(np.hypot((lx-w*.5)/1.3,lv-h*.45)<3.6,R(c2),R(c)),.1+.5*(lv/h)-.3*(lx/w)-np.where(lv>h-2,.7,0),0))
# awning: striped
def awning(x0,x1,z0,z1,y0,y1,cA,cB,st=18,scal=True,tin=False):
    k=g.K;sy0=y0-z1;sy1=y1-z0;X,V=np.meshgrid(np.arange(int(x0*k),int(x1*k)),np.arange(int(sy0*k),int(sy1*k)));s=(V+.5-sy0*k)/((sy1-sy0)*k);x=(X+.5)/k;Y=y0+(y1-y0)*s;Z=z1+(z0-z1)*s
    if tin: q=S(x*2*pi/4.2);r=full(x,cA);t=3.5+1.15*q-.5*s+.5*(vn(x*.07,V*.05,4)-.5);ru=np.clip((vn(x*.35,V*.012,6)-.55)*2.4,0,1)*np.clip(s*1.4-.1,0,1);r,t=mix(r,t,h2(X//2,V//2,3)<ru*.8,'terra',t-.7)
    else: a=np.floor((x-x0)/st*2)%2;u=((x-x0)/st*2)%1;r=np.where(a==0,R(cA),R(cB));t=3.9+.5*np.cos((u-.4)*4)-.5*s+.2*(vn(x*.2,V*.1,4)-.5)-np.where(u<.06,.8,0)
    g.obj();g.put(X.ravel(),V.ravel(),Z.ravel(),(0,.4,.9),r.ravel(),t.ravel());solid(x0,x1,y0,y1,z1,z0-2)
    if scal:
        X,V=np.meshgrid(np.arange(int(x0*k),int(x1*k)),np.arange(int(sy1*k),int((sy1+7)*k)));x=(X+.5)/k;v=(V+.5)/k-sy1;a=np.floor((x-x0)/st*2)%2;u=((x-x0)/st*2)%1;m=v<3.5+3.*np.sqrt(np.clip(1-(2*u-1)**2,0,1));r=np.where(a==0,R(cA),R(cB));t=3.4+.6*np.cos((u-.4)*4)-np.where(v<.6,1.2,0)-.5*(v>2.6+3.*np.sqrt(np.clip(1-(2*u-1)**2,0,1)));g.obj(2);g.put(X[m],V[m],(y1-sy1-v)[m],(0,1,0),r[m],t[m])
awning(N0-8,N1+8,99,122,F-4,F+30,'maroon','white')
for x in(N0-2,N1+2): g.obj();g.front(x-1.2,x+1.2,0,99,F+28,wood('oak','z',.4));solid(x-2,x+2,F+26,F+30,99)
g.obj();g.cube(N0+24,F-6,126,N1-N0-48,3,25,wood('oak','x',.3),('oak',.6));g.front(N0+27,N1-27,128.5,148.5,F-2.9,('yellow',.3));letter('KEDAI KAK NISA',(N0+N1)/2,138.5,F-2.6,20,'maroon',3.,None);solid(N0,N1,-20,F,112)
# freezer with ice cream, gallon bottles, LPG, crates
g.obj();g.sdf((N1-44,N1-2,F+1,F+28,0,36),[(box((N1-23,F+14,16),(19,11,16),2),lambda X,V,lx,lv,w,h,w3:(np.where((w3[2]>8)&(w3[2]<22)&(np.abs(w3[0]-N1+23)<15),np.where(S(w3[0]*.35+w3[2]*.3)>0,R('pink'),R('maroon')),R('white')),.2,0),1),(box((N1-23,F+13,33),(18,10.5,1),.8),('blue',.8),2)]);letter('ES KRIM',N1-23,15,F+25.6,11,'white',6.3);solid(N1-42,N1-4,F+3,F+25,33)
for i in range(2): x=N0-16;yy=F+12+i*14;g.obj();g.sdf((x-9,x+9,yy-8,yy+8,0,28),[(smin(1.5,cyl((x,yy,0),7.6,17,2,.82),ell((x,yy,18),(7,5.8,4.5))),lambda X,V,lx,lv,w,h,w3:(full(w3[0],'blue'),.9+.6*S(w3[2]*1.4)*(w3[2]<16)+np.where(np.abs(w3[0]-x+3.5)<.7,1,0),0),2),(cyl((x,yy,20),2.4,5,.5,.8),('white',0),1)]);solid(x-7,x+7,yy-6,yy+6,22)
def crate(x,y,z,rn,fr=None):
    g.obj();g.cube(x,y,z,24,15,11,lambda X,V,lx,lv,w,h,w3=None:(full(X,rn),.1+np.where((lx%8>1)&(lv>4)&(lv<h-5),-1.3,0)+np.where(lv>h-4,.4,0),0),(rn,-2));g.obj(3)
    if fr:
        for i in range(4):
            for j in range(3): g.ball(x+4+i*5.3,y+3+j*4.5-z-11.5,2.7,fr,4.1,y+3+j*4.5)
    solid(x,x+24,y,y+15,z+12)
crate(N0+16,F+22,0,'leaf','orange');crate(N0+44,F+22,0,'maroon','gold');crate(N0+72,F+22,0,'blue','leaf')
# ---------------- coffee stall
K0,K1=1046,1290
pathway(K0-8,K1+6,F,SW0);body(K0,K1,104,lambda X,V,lx,lv,w,h,w3=None:(full(X,'oak'),wood('oak','x',-.5,8,9,.8)(X,V,lx,lv,w,h)[1],0))
g.gr=WIN_;g.obj(0);g.front(K0+10,K1-76,10,102,F+.1,lambda X,V,lx,lv,w,h,w3=None:(full(X,'walnut'),-2.2+.9*(lv/h)+.4*S(lx*.4)*(lv%24<1)-.5*(lx%40==0),.22+.15*(lv/h)),False);g.gr=0
for i in range(3):
    z=56+i*14;g.obj();g.cube(K0+18,F-2,z-2,K1-K0-104,3,1.8,wood('walnut','x',.6))
    for j in range(14-2*(i==1)): x=K0+23+j*9.6;(g.obj(),g.sdf((x-3,x+3,F-2,F+3,z,z+10),[(cyl((x,F,z),2.4,(7,5,8)[i],.5,.8),(('walnut','white','gold')[i] if j%3 else ('maroon','blue','leaf')[i],.3),2)]))
g.obj();g.cube(K0+8,F+1,0,K1-K0-84,17,30,wood('teal','z',.1,8,4));g.obj(2);g.cube(K0+5,F,30,K1-K0-78,21,3.4,('white',.1));solid(K0+6,K1-76,F,F+20,34);letter('KUPI SEULANGA',(K0+K1)/2-38,15,F+18.3,15,'yellow',6.,'ink')
# the tall coffee pots and cloth strainer
for x,h in((K0+26,20),(K0+44,17)): g.obj();g.sdf((x-10,x+12,F+3,F+18,33,60),[(cyl((x,F+10,33.4),6.4,h,1.2,.8,5.),('tin',.6),2.5),(cap((x+5,F+10,40),(x+10,F+10,33+h),1.3,.8),('tin',.6),2),(torus((x-6.5,F+10,33+h*.55),h*.28,.8,1),'black',1.5),(ell((x,F+10,34+h),(4.6,3.7,2)),('tin',.9),2)])
g.obj();g.line((K0+66,F+10-34),(K0+66,F+10-62),1.2,'metal',5,F+10);g.line((K0+66,F+10-62),(K0+76,F+10-62),1.2,'metal',5,F+10);g.obj(3);g.paint(K0+71,K0+82,F+10-62,F+10-40,lambda X,V:(np.abs(X-K0-76.5)<4.6-.17*(V-F+52),'walnut',3.4-.35*(X-K0-76.5)+.4*S(V*.9)),F+10.5)
for i in range(4): glass_x=K0+94+i*8;g.obj();g.sdf((glass_x-3,glass_x+3,F+8,F+14,33,42),[(cyl((glass_x,F+11,33.4),2.3,6.5,.4,.8,2.7),lambda X,V,lx,lv,w,h,w3:(np.where(w3[2]<37,R('oak' if i%2 else 'walnut'),np.where(w3[2]<38.6,R('cream'),R('blue'))),.5,0),2)])
g.obj();g.cube(K0+128,F+3,33.4,32,13,14,('blue',.7),('blue',1.1));g.obj(0);g.front(K0+130,K0+158,35,46,F+16.1,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv<9,R('leaf'),np.where((lv>12)&(lv<19)&(lx%10<7),R('gold'),R('walnut'))),np.where(lv<9,.1+.8*S(lx*.9),np.where((lv>12)&(lv<19)&(lx%10<7),.3,-1.8)),0),False)
# side room with shutters
wind(K1-58,K1-18,36,76,F,'walnut','terra','teal')
awning(K0-10,K1+10,101,126,F-6,F+34,'tin','tin',18,False,True)
for x in(K0-4,(K0+K1)/2+46,K1+4): g.obj();g.front(x-1.5,x+1.5,0,101,F+32,wood('walnut','z',.5));solid(x-2,x+2,F+30,F+34,101)
g.obj();g.cube(K0+40,F-8,128,K1-K0-80,3,27,wood('walnut','x',.3),('walnut',.6));g.front(K0+43,K1-43,131,152,F-4.9,('teal',-.9));g.gr=SIGN;letter('WARKOP',(K0+K1)/2,141.5,F-4.6,26,'yellow',6.2,'ink',.8);g.gr=0;solid(K0,K1,-20,F,116)
g.obj(3)
for s in(-1,1): flower((K0+K1)/2+s*57,F-4.6-141.5,5,'white',F-4,'gold',5,5)
fairy([K0-8,K0+74,(K0+K1)/2+46,K1+8],99,5,F+34.5)
def stool(x,y,rn): g.obj();g.sdf((x-8,x+8,y-7,y+7,0,17),[(cyl((x,y,13.4),6.2,2.2,.9,.8),(rn,.3),1.5)]+[(cap((x+a*3.6,y+b*2.8,13),(x+a*5.4,y+b*4,.8),1.2),(rn,-.2),1) for a in(-1,1) for b in(-1,1)]);solid(x-5,x+5,y-4,y+4,14)
def table(x,y):
    g.obj();g.sdf((x-26,x+26,y-16,y+14,0,26),[(cyl((x,y,20),22,2.6,1,.62),counter_,1),(cap((x,y,2),(x,y,20),1.8),'black',1.5),(cyl((x,y,0),9,2,.8,.7),'black',1.5)]);solid(x-20,x+20,y-12,y+12,22)
    z=22.8;cup(x-9,y+3,z);g.obj();g.sdf((x+4,x+12,y-5,y+3,z,z+9),[(cyl((x+8,y-1,z),2.5,6.5,.4,.8,2.9),lambda X,V,lx,lv,w,h,w3:(np.where(w3[2]-z<4,R('oak'),np.where(w3[2]-z<5.4,R('cream'),R('blue'))),.5,0),2)]);g.obj();g.sdf((x-4,x+6,y-11,y-3,z,z+8),[(box((x+1,y-7,z+3),(3,2,3),.8),('maroon',.3),1)])
def counter_(X,V,lx,lv,w,h,w3): a,b,c,n=w3;q=S((a*.5+b*.9+6*vn(a*.07,b*.09+c*.05,41))*.35);return full(a,'white'),.1-np.where(np.abs(q)<.12,.9,0)-.3*np.exp(-np.abs(q)*3),0
TB=(1102,F+48);TB2=(1214,F+48)
for T_,c in((TB,('maroon','teal')),(TB2,('blue','yellow'))): table(*T_);stool(T_[0]-30,T_[1]+4,c[0]);stool(T_[0]+30,T_[1]+4,c[1])
def menuboard(x,y):
    g.obj();g.line((x-9,y),(x-7,y-38),1.6,'oak',3.6,y);g.line((x+9,y),(x+7,y-38),1.6,'oak',3.6,y);g.front(x-13,x+13,11,44,y+.5,wood('oak','x',.4));g.front(x-11,x+11,13,42,y+.6,lambda X,V,lx,lv,w,h,w3=None:(full(X,'leaf'),-2.4+.3*(vn(X*.2,V*.2,3)-.5),0),False)
    for z,s in((36,'KUPI'),(28,'sanger'),(21.5,'timphan')): letter(s,x,z,y+.8,11 if s=='KUPI' else 9,'yellow' if s=='KUPI' else 'white',5.8)
    solid(x-12,x+12,y-1,y+1,42)
menuboard(K1-20,F+50);pot(K0-2,F+46,0,7,10,'terra','zig');bush(K0-2,F+46,10,15,26,4,'leaf',1.0,77,3.5,.7)
scooter(1262,F+74-8,'blue',-1) if 0 else None
# ---------------- meunasah
M0,M1=1356,1580;Mc=(M0+M1)/2
pathway(M0+6,M1-6,F,SW0);body(M0,M1,92,plaster('white','mint',26,.1,-.1))
porch(M0-4,M1+4,F,F+28,10,'mint')
def arch(xc,w,h,Y,z0=10):
    def sh(X,z,e): u=np.abs(X-xc);top=h-np.clip((u/(w/2+e))**2.2,0,2)*h*.34+e;return (u<w/2+e)&(z<top)&(z>0)
    g.obj();g.paint(xc-w/2-5,xc+w/2+5,Y-z0-h-5,Y-z0,lambda X,V:(sh(X,Y-V-z0,3),'mint',3.9+np.where(sh(X,Y-V-z0,1.2),-1.2,.6)),Y+.4,n=(0,1,0));g.obj(2);g.gr=WIN_
    g.paint(xc-w/2,xc+w/2,Y-z0-h,Y-z0,lambda X,V:(sh(X,Y-V-z0,0),np.where((np.abs(np.mod(X-xc+4,8)-4)+np.abs(np.mod(V,8)-4)<1.3)|(np.abs(X-xc)<.8),R('gold'),R('leaf')),np.where((np.abs(np.mod(X-xc+4,8)-4)+np.abs(np.mod(V,8)-4)<1.3),4.4,2.2+.02*(Y-V)),.42),Y+.6,n=(0,1,0));g.gr=0
arch(Mc,40,68,F)
for x in(M0+28,M0+66,M1-66,M1-28): arch(x,20,50,F,20)
for x in(M0+2,M0+47,Mc-31,Mc+31,M1-47,M1-2): pillar(x,F+24,10,88,'white',3)
step(Mc-26,Mc+26,F+28,5,7)
rooftile(M0-14,M1+14,94,F+14,116,16,40,40,'mint',8,rows=5)
g.obj(2);g.front(M0+40,M1-40,113,126,18,('white',0));g.obj(0);[g.front(M0+50+i*12,M0+57+i*12,116,123,18.1,('leaf',-.9)) for i in range(int((M1-M0-96)/12))]
rooftile(M0+28,M1-28,125,24,146,-8,40,40,'mint',9,rows=5)
def dome(xc,zb,r,h,Y,rn):
    def f(X,V): z=(Y-V-zb)/h;u=(X-xc)/r;pr=np.where(z<.45,1.0+.16*S(z/.45*pi),np.clip(1-((z-.45)/.55),0,1)**.62);q=np.abs(u)/np.maximum(pr,.01);a=np.arcsin(np.clip(u/np.maximum(pr,.01),-1,1));return (q<1)&(z>0)&(z<1),rn,3.7-1.5*u+.7*(.5-z)+.55*S(a*9+.5)-np.where(np.abs(z-.08)<.05,1.,0),0,(u*.8,.6,.3)
    g.obj();g.paint(xc-r*1.3,xc+r*1.3,Y-zb-h-1,Y-zb,f,Y);g.obj(3);g.line((xc,Y-zb-h+2),(xc,Y-zb-h-9),1.1,'gold',5,Y+.1);g.ball(xc,Y-zb-h-3,1.9,'gold',5,Y+.2);g.paint(xc-5,xc+5,Y-zb-h-18,Y-zb-h-8,lambda X,V:((np.hypot(X-xc,V-Y+zb+h+13)<4)&(np.hypot(X-xc-1.3,V-Y+zb+h+14)>3.2),'gold',6),Y+.3)
g.obj();g.cube(Mc-20,-12,144,40,8,8,('white',.1));dome(Mc,151,20,31,-4,'leaf')
# drum for calling people, water jar, notice board
g.obj();g.sdf((M0+4,M0+44,F+6,F+24,10,40),[(cap((M0+12,F+15,26),(M0+36,F+15,26),8,8),lambda X,V,lx,lv,w,h,w3:(np.where(np.abs(np.abs(w3[0]-M0-24)-9)<1.2,R('gold'),R('walnut')),.3+.3*S(w3[2]*2),0),1),(cap((M0+14,F+15,10),(M0+14,F+15,20),1.6),wood('oak','z')),(cap((M0+34,F+15,10),(M0+34,F+15,20),1.6),wood('oak','z'))])
g.obj();g.front(M1-36,M1-10,32,56,F+27,wood('oak','x',.4));g.front(M1-34,M1-12,34,54,F+27.1,('leaf',-1.6),False);[g.front(M1-32+a,M1-32+a+w_,36+b,36+b+h_,F+27.2,('white',.2)) for a,b,w_,h_ in((0,8,7,8),(9,1,9,12),(1,0,6,6))];g.line((M1-34,F+27-32),(M1-34,F+17),1.4,'oak',3.5,F+27);g.line((M1-12,F+27-32),(M1-12,F+17),1.4,'oak',3.5,F+27)
fence(M0-26,Mc-34,116,'white','leaf',28,11);fence(Mc+34,M1+22,116,'white','leaf',28,11);gpost(Mc-30,116,'white',34);gpost(Mc+30,116,'white',34)
for i,x in enumerate((M0-14,M1+12)): shrub(x,F+38,13,16,'leaf',90+i,90,('white',14,2.1,'yellow'))
# ---------------- ends of the lane
def signpost(x,y,l,w=112,rn='leaf'):
    g.obj();g.front(x-w/2+10,x-w/2+13,0,80,y,('metal',.3));g.front(x+w/2-13,x+w/2-10,0,80,y,('metal',.3));g.front(x-w/2,x+w/2,48,82,y+.6,('white',.2));g.front(x-w/2+2,x+w/2-2,50,80,y+.7,(rn,-1.2),False)
    for i,(s,px) in enumerate(l): letter(s,x,73-i*12,y+.9,px,'white',6.2)
    solid(x-w/2,x+w/2,y-1,y+1,82,48)
signpost(1618,114,(('KOTA LHOKSEUMAWE',14),('kerja · kampus · pantai',12)),92)
signpost(22,114,(('ISLAMIC CENTER',9),('pelan-pelan yaa',10)),74)
tree(1664,100,58,38,32,'leaf',15,240);tree(4,98,56,34,30,'leaf',16,220)
# =============================================== poles, wires and street lamps
PX=(334,790,1326)
for x in PX:
    g.obj();g.paint(x-4,x+4,SW0+8-206,SW0+8,lambda X,V:(np.abs(X-x)<2.4-.004*(SW0+8-V),'metal',3.6-.7*(X-x)+.35*(vn(X*.9,V*.2,4)-.5)*2),SW0+8,n=(0,1,0));yy=SW0+8;solid(x-2,x+2,yy-2,yy+2,96)
    for z in(192,182): g.obj();g.front(x-17,x+17,z,z+3,yy+.5,wood('walnut','x',.4));[g.ball(x+a,yy-z-5,1.7,'white',4.6,yy+1,sq=1.3) for a in(-14,-5,5,14)]
    g.obj();g.cube(x+2,yy,132,13,8,20,('metal',0)) if x==790 else None;g.obj();g.front(x-2.6,x+2.6,40,52,yy+.2,('yellow',.1))
g.obj(0)
def wire(x0,x1,z,sag,th=.55):
    k=g.K;X=np.arange(int(x0*k),int(x1*k));u=(X/k-x0)/(x1-x0);zz=z-sag*4*u*(1-u);V=((SW0+8-zz)*k).astype(int);g.put(X,V,zz,(0,1,0),R('ink'),1.8)
for a,b in zip((-120,)+PX,PX+(1790,)):
    for j,(dx,z) in enumerate(((-14,197),(-5,197),(5,187),(14,187))): wire(a+dx,b+dx,z,11+j*1.3)
LX=(236,656,1026,1470)
for x in LX:
    yy=SW1-4;g.obj();g.sdf((x-5,x+5,yy-5,yy+28,0,118),[(cap((x,yy,0),(x,yy,104),1.7,1.2),('leaf',-1.2),1.5),(cyl((x,yy,0),3.6,9,1,.9),('leaf',-1.2),1.5),(cap((x,yy,104),(x,yy+14,110),1.2),('leaf',-1.2),1.5)]);g.gr=LAMPH;g.obj();g.sdf((x-9,x+9,yy+6,yy+26,100,114),[(ell((x,yy+17,107),(7,6,3)),lambda X,V,lx,lv,w,h,w3:(np.where(w3[2]<107.5,R('glow'),R('metal')),np.where(w3[2]<107.5,.9,.2),np.where(w3[2]<107.5,1.,0)),1.5)]);g.gr=0;solid(x-2,x+2,yy-2,yy+2,108)
# =============================================== near side of the road
def ditch(X,Y,lx,lv,w,h,w3=None): return full(X,'teal'),-2.6+.6*S(Y*.8+2*S(X*.02))*(vn(X*.04,Y*.2,3)>.5),0
rs=np.random.RandomState(3)
for i in range(150): x=rs.uniform(-10,W+10);y=rs.uniform(KB1+6,D+4);tuft(x,y,6,rs.uniform(6,11),'grass',200+i)
for i in range(34):
    x=i*51+rs.uniform(-10,10);shrub(x,D+6+rs.uniform(-3,4),rs.uniform(14,23),rs.uniform(8,12),'leaf' if i%3 else 'sage',300+i,56,((('white',9,2.1,'yellow'),('pink',9,2.2,'rose'),('yellow',9,2.,'gold'),None)[i%4]),4.6)
for i in range(70):
    x=rs.uniform(0,W);y=rs.uniform(KB1+4,D-4);c=('white','yellow','pink','lilac')[i%4];g.obj(3);g.line((x,y),(x+.5,y-5),.6,'grass',3,y);flower(x+.5,y-6,1.5,c,y+.1)
# small lived-in things: trash bin, potted row, slippers on the porch, leaves on the ground
for x,c in((770,'leaf'),(1306,'blue')): g.obj();g.sdf((x-8,x+8,96,112,0,24),[(cyl((x,104,0),5.6,18,1,.85,6.6),(c,0),1.5),(cyl((x,104,18),7.2,2.6,1,.85),(c,.4),1.5)]);solid(x-5,x+5,99,109,20)
for x,c in((508,'rose'),(515,'rose'),(486,'black'),(492,'black')): g.obj();g.sdf((x-3,x+3,F+17,F+25,8,12),[(ell((x,F+21,9),(2.1,3.4,1.1)),(c,.3),1.5)])
for i in range(90): x=rs.uniform(0,W);y=rs.uniform(90,RD1);g.obj(0);g.leaf(x,y,rs.uniform(0,6.3),2.6,1.1,('grass','terra','gold')[i%3],3.4+rs.uniform(-.5,.8),y+.2,0,False)
if __name__=='__main__':
    from PIL import Image
    c,a=g.color();Image.fromarray(c).save('../out/street_raw.png');g.ao(rad=(2,4,8,14),nd=8);g.outline();c,a=g.color();c[~a]=(18,10,22);Image.fromarray(c).save('../out/street.png');Image.fromarray(np.clip(Hhi,0,255).astype(np.uint8)).save('../out/street_h.png')
