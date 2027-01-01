"""Furniture and plant helpers shared by every map (taken from room.py). Call use(G) before drawing."""
import numpy as np
from core import *
S=np.sin;C=np.cos;pi=np.pi;g=None
FAIRY,BED,VAN,LAP,CAND,NEON,DESK,GLASS,MIRR=1,2,3,4,5,6,7,10,11
def use(G):
    global g;g=G
full=lambda X,r:np.full(np.shape(X),R(r))
def mix(r,t,m,rn,tt): return np.where(m,R(rn),r),np.where(m,tt,t)
def dent(X,V,lx,lv,w,h,w3=None): return full(X,'cream'),np.where(np.mod(X,12)<7,.1,-1.9)+np.where(np.mod(X,12)==0,.7,0),0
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
def fairy(xs,z0,sag,Y=3.2):
    g.obj(0);n=0
    for a,b in zip(xs[:-1],xs[1:]):
        f=lambda x:z0-sag*4*((x-a)/(b-a))*(1-(x-a)/(b-a));P=np.arange(a,b+.1,2)
        for p,q in zip(P[:-1],P[1:]): g.line((p,Y-f(p)),(q,Y-f(q)),.55,'walnut',1.2,Y)
        for x in np.arange(a+5,b-2,8.4):
            sy=Y-f(x);g.gr=0;g.line((x,sy),(x,sy+1.2),.9,'gold',2.5,Y+.1);g.gr=FAIRY
            g.paint(x-2,x+2,sy+.8,sy+5,lambda X,V:(((X-x)/1.05)**2+((V-sy-2.6)/1.6)**2<1,'glow',6.6-2.1*np.hypot((X-x+.3)/1.05,(V-sy-2.2)/1.6),1.),Y+.2);g.gr=0
    for x in xs: g.ball(x,Y-z0,1.,'gold',4.5,Y+.3)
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
def frame(x,z,w,h,rn,fill): g.obj();g.front(x,x+w,z,z+h,2.4,wood(rn,'x',.3));g.front(x+1.5,x+w-1.5,z+1.5,z+h-1.5,2.45,('gold',0));g.front(x+2.5,x+w-2.5,z+2.5,z+h-2.5,2.5,fill,False)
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
def heart(cx,cy,cz,r,rn):
    g.obj();f=smin(1.6,cap((cx-r*.5,cy,cz+r*.32),(cx-r*.05,cy,cz-r*.42),r*.55,r*.30),cap((cx+r*.5,cy,cz+r*.32),(cx+r*.05,cy,cz-r*.42),r*.55,r*.30));g.sdf((cx-r*1.4,cx+r*1.4,cy-r,cy+r,cz-r*1.3,cz+r*1.3),[(f,cloth(rn),1.5)])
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
def book(x,y,z,w,d,h,rn,t=0,orn=True):
    g.obj(2);g.cube(x,y,z,w,d,h,(rn,t));g.front(x+.5,x+w,z+.5,z+h-.5,y+d+.05,lambda X,V,lx,lv,ww,hh,w3=None:(full(X,'cream'),-.1-np.where(lv%2==0,.7,0),0),False)
    if orn: g.obj(0);g.top(x+1.5,x+w-1.5,y+1.5,y+d-1.5,z+h+.02,lambda X,V,lx,lv,ww,hh,w3=None:(np.where(np.minimum(np.minimum(lx,ww-1-lx),np.minimum(lv,hh-1-lv))==0,R('gold'),R(rn)),np.where(np.minimum(np.minimum(lx,ww-1-lx),np.minimum(lv,hh-1-lv))==0,-.5,t),0),False)
def mug(x,y,z,r,h,rn,pat=None,tea='walnut'):
    def m(X,V,lx,lv,w,hh,w3):
        a,b,c,n=w3;rr=full(a,rn);t=0*a+.1
        if pat=='heart': q=(np.hypot(np.abs(a-x+.3)-.65,c-z-h*.60)<.85)|((np.abs(a-x+.3)+(-(c-z-h*.6))*1<1.3)&(c-z<h*.6));rr,t=mix(rr,t,q&(n[1]>0),'maroon',.2)
        if pat=='band': q=np.abs(c-z-h*.5)<.6;rr,t=mix(rr,t,q,'gold',.2)
        return rr,t,0
    g.obj();g.sdf((x-r-1,x+r+5,y-r-1,y+r+1,z,z+h+1),[(sub(cyl((x,y,z),r,h,.6,.8),cyl((x,y,z+h-1.5),r-.8,4,.2,.8)),m,1.5),(torus((x+r+.6,y,z+h*.5),h*.27,.6,1),(rn,0),1),(cyl((x,y,z),r-.7,h-1.,.2,.8),(tea,-.2))])
def bottle(x,y,z,r,h,rn,capn='gold',shape=0,lab=True):
    def m(X,V,lx,lv,w,hh,w3):
        a,b,c,n=w3;rr=full(a,rn);t=.3*(c-z)/h+np.where(np.abs(a-x+r*.45)<.35,1.3,0);q=(np.abs(c-z-h*.45)<h*.17)&(np.abs(a-x)<r*.8);
        if lab and h>5: rr,t=mix(rr,t,q,'cream',0);
        return rr,t,0
    body=cyl((x,y,z),r,h,.8,.8) if shape==0 else ell((x,y,z+h*.5),(r,r*.8,h*.55));g.obj();g.sdf((x-r-1,x+r+1,y-r-1,y+r+1,z,z+h+6),[(body,m,2),(cyl((x,y,z+h-.5),max(.8,r*.45),3.,.3,.8),capn,1.5)]+([(ell((x,y,z+h+3.2),(r*.6,r*.5,1.4)),capn,2)] if shape else []))
def bag(x,z,w,h,rn,Y=36):
    r=w/2;c=x+r;g.obj();g.sdf((x-2,x+w+2,Y-6,Y+3,z,z+h+6),[(box((c,Y-2,z+h*.45),(w/2,2.6,h*.47),1.8),cloth(rn,.1),1.5),(box((c,Y+.3,z+h*.68),(w/2-.3,.8,h*.22),.7),(rn,.5),1.5),(torus((c,Y-2,z+h*.88),w*.25,.6,1),(rn,-.4),1)]);g.obj(3);g.ball(c,Y+1-z-h*.55,.9,'gold',5,Y+2)
def folded(x,z,cols,w=11.5,Y=35.6):
    for i,c in enumerate(cols): g.obj();g.sdf((x-1,x+w+1,Y-6,Y+1,z-1,z+5),[(box((x+w/2,Y-3,z+1.6),(w/2-.15*(i%2),3,1.6),1.3),cloth(c,.1))]);z+=3
def suitcase(x,y,z,w,d,h,rn):
    def m(X,V,lx,lv,ww,hh,w3):
        a,b,c,n=w3;r=full(a,rn);t=.15+.5*(vn(a*.4,b*.4+c*.4,8)-.5);q=(np.abs(a-x-4)<1.1)|(np.abs(a-x-w+4)<1.1);r,t=mix(r,t,q,'walnut',.6);q=np.abs(c-z-h*.62)<.35;t=np.where(q,t-1.7,t);return r,t,0
    g.obj();g.sdf((x-2,x+w+2,y-2,y+d+2,z,z+h+1),[(box((x+w/2,y+d/2,z+h/2),(w/2,d/2,h/2),1.8),m,.8),(cap((x+w/2-3,y+d+.6,z+h*.5),(x+w/2+3,y+d+.6,z+h*.5),.7),'walnut',1)]);g.obj(3)
    for a in(4,w-4): g.ball(x+a,y+d-z-h*.62,1.,'gold',5,y+d+1.5)
def cup(x,y,z): g.obj();g.sdf((x-6,x+7,y-5,y+6,z,z+7),[(sub(cyl((x,y,z+.6),2.1,4.6,.5,.8,3.3),cyl((x,y,z+3.4),2.5,4,.2,.8)),lambda X,V,lx,lv,w,h,w3:(np.where(np.abs(w3[2]-z-4.4)<.4,R('gold'),R('white')),.1+0*w3[0],0),1.5),(cyl((x,y,z+.6),2.4,3.5,.2,.8),('orange',-.4),1),(cyl((x,y,z),5,1,.4,.75),('white',0),1),(torus((x+3.6,y,z+3.2),1.2,.4,1),('white',0))])
def candle(x,y,z,r=2.8,h=6.5,rn='rose'):
    g.gr=CAND;g.obj();g.sdf((x-5,x+5,y-5,y+5,z,z+h+1),[(cyl((x,y,z),r,h,.7,.8),lambda X,V,lx,lv,w,hh,w3:(full(w3[0],rn),.6+.9*(w3[2]-z)/h,.25*(w3[2]-z)/h)),(cyl((x,y,z),r+1.3,1,.4,.8),'gold',1)]);g.obj(0);sy=y-z-h
    g.paint(x-2,x+2,sy-6,sy+1,lambda X,V:(np.hypot((X-x)/(1.25*np.clip((V-sy+6)/4,0,1)+.05),(V-sy+2.2)/2.9)<1,'glow',7.2-3.*np.hypot((X-x)/1.2,(V-sy+1.4)/3),1.),y+1);g.gr=0
def cushion(x,y,rn,rn2):
    def f(P): X,Y=(P[0]-x),(P[1]-y)*1.38;k=((np.abs(X)/17.5)**3+(np.abs(Y)/17.5)**3)**(1/3);hh=5.5*np.clip(1-k**2.2,0,1)**.5*(1-.45*np.exp(-(X*X+Y*Y)/9));return np.maximum((k-1.04)*12,0)*.7+np.maximum(np.abs(P[2]-4)-hh-.5,0)*.5
    def m(A,B,lx,lv,w,h,w3):
        X,Y=w3[0]-x,(w3[1]-y)*1.38;k=((np.abs(X)/17.5)**3+(np.abs(Y)/17.5)**3)**(1/3);r=full(X,rn);a=np.arctan2(Y,X);d=np.hypot(X,Y);t=np.where((A+B)%2==0,.07,-.07)-.3*np.exp(-np.abs(np.mod(a,pi/4)-pi/8)*20)*(d<11)
        pt=np.abs(d-8-1.9*np.cos(a*8))<.5;r,t=mix(r,t,pt,rn2,.1);r,t=mix(r,t,k>.93,rn2,.1+.5*S(a*50));return r,t,0
    g.obj();g.sdf((x-20,x+20,y-15,y+15,0,11),[(f,m,.4)],120);g.obj(3);g.ball(x,y-6.4,1.3,rn2,5,y+4)
    for sx in(-1,1):
        for i in range(3): g.line((x+sx*16,y+9.5),(x+sx*(17.5+i*.8),y+13-i*.8),.6,rn2,4.6,y+14)
# ------------------------------------------------------------------ added for the house and the street
for _n,*_k in (('mint','1a3c40','387064','70a890','b0d6b6','eaf8dc'),('grass','14302a','2a5a34','57893c','93b84a','d4dc78'),('road','1c1a28','343244','524e5c','76707a','a49c9c'),
  ('paving','3a2a38','70565c','a68a80','ccb49c','f0dfc0'),('tin','22283a','44566c','7690a0','a8c0c4','e0eee6'),('yellow','5a3010','a8681c','e0a834','fadc6c','fff8c0'),('tegel','38202a','704038','a4644e','c89474','e8c4a0'),('plum','240c28','4c1c48','7c3468','b0648c','e4acc0')): ramp(_n,*_k)
def text(s,px,bold=True,font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'):
    """hard-edged lettering mask, rows top to bottom, fine pixels"""
    from PIL import Image,ImageDraw,ImageFont
    f=ImageFont.truetype(font,px);b=f.getbbox(s);im=Image.new('1',(b[2]-b[0]+2,b[3]-b[1]+2));ImageDraw.Draw(im).text((1-b[0],1-b[1]),s,1,font=f);return np.array(im)
def letter(s,x,z,Y,px,rn,tt=5.,sh=None,em=0,font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'):
    """write centred at x with the text middle at height z on the plane Y"""
    m=text(s,px,font=font);h,w=m.shape;yy,xx=np.nonzero(m);fx=int(x*K)-w//2+xx;fy=int((Y-z)*K)-h//2+yy
    if sh: g.put(fx+1,fy+1,Y-(fy+1.5)/K,(0,1,0),R(sh),1.2)
    g.put(fx,fy,Y-(fy+.5)/K+.05,(0,1,0),R(rn),tt+.5*(yy<h*.45),em)
def curtain(xl,xr,flip,zb,zt,rn='pink',Y=7,mid=None,lace='white',band='gold',seed=0):
    """gathered curtain between heights zb..zt"""
    k=g.K;g.obj();W=xr-xl;mid=mid if mid is not None else zb+(zt-zb)*.42
    for zi in range(int(zb*k),int(zt*k)):
        z=(zi+.5)/k;pin=np.exp(-((z-mid)/9.)**2);low=1/(1+np.exp((z-mid+3)/3.));wd=W*(1-.58*pin-.2*low*(1-pin))+.6*S(z*.25);n=int(round(wd*k));x=np.arange(n);u=(x+.5)/n
        ph=u*2*pi*W/8.5+.7*S(z*.045+.5+seed)+(1.1*S(z*.10+u*5))*low+.35*S(u*13+z*.03);amp=.65+.35*np.cos(u*7+z*.05);nx=np.cos(ph)*amp;s1=S(ph)*amp
        t=light(nx*.75,np.sqrt(1-.5*nx*nx)*.8,.15)+.85*s1+.3*S(ph*2+1)-.35-.5*(s1<-.6)+np.where((x+zi)%2==0,.06,-.06)-1.1*np.exp(-np.abs(z-mid)/3.5)*(np.abs(s1)>.3)*.6;r=np.full(n,R(rn))
        xx=np.mod(u*W+S(ph)*.6,8)-4;zz=np.mod(z+np.floor(u*W/8)%2*4,8)-4;d=np.abs(xx)+np.abs(zz);t=np.where(d<1.3,t+.9,t);edge=(1-u)*wd;keep=np.ones(n,bool)
        if z<zb+4: keep=z>zb+.8+.9*np.abs(S(u*W*.9));r[:]=R(lace);t=t*.55+2.5-1.4*(np.hypot(np.mod(u*W,3)-1.5,z-zb-2.6)<.5)
        if abs(z-mid)<1.8: v=(z-mid)/1.8;r[:]=R(band);t=4.3+1.6*v+.6*S(u*wd*2.6+v*2)
        elif z>=zb+4: q=edge<1.5;r=np.where(q,R(lace),r);t=np.where(q,t*.5+2.5,t)
        sx=(int(xl*k)+x) if not flip else (int(xr*k)-1-x);g.put(sx[keep],np.full(keep.sum(),int(Y*k)-zi-1),z,(nx[keep]*.7*(-1 if flip else 1),.75,.15),r[keep],t[keep])
def valance(x0,x1,z,Y=9,rn='rose',dz0=6,n=6,lace='white'):
    g.obj();k=g.K
    for xi in range(int(x0*k),int(x1*k)):
        x=(xi+.5)/k;q=(x-x0)/(x1-x0)*n;f=q%1;dz=dz0+5.5*abs(S(f*pi))**.8;m=int(dz*k);v=(np.arange(m)+.5)/m;c=S(v*pi*3.2-.6+1.4*np.abs(f-.5));t=3.5+1.25*c+.8*(np.abs(f-.5)<.06)-1.2*(f<.05)-1.2*(f>.95)+.1*S(x*3+v*9)
        l=v>1-2.4/dz;t=np.where(l,5.4-1.6*((xi%4<2)&(v>1-1.2/dz)),t);g.put(np.full(m,xi),int(Y*k)-int(z*k)+np.arange(m),z-v*dz,((.5-f)*.6,.8,.25*c),np.where(l,R(lace),R(rn)),t)
def tiles(rn,sz=22,d=0,gap=1.6,var=.35,seed=0):
    """glazed floor or wall tiles with a soft bevel and marbling"""
    def f(X,V,lx,lv,w,h,w3=None):
        s=int(sz*K);a=np.mod(X,s);b=np.mod(V,s);i=X//s;j=V//s;t=np.zeros(np.shape(X))+d+(h2(i,j,seed+3)-.5)*var*2;e=np.minimum(np.minimum(a,s-1-a),np.minimum(b,s-1-b))
        q=vn(X*.045+h2(i,j,1)*9,V*.06+h2(i,j,2)*9,seed+7);t=t+.5*(q-.5)-np.where(np.abs(q-.5)<.018,.35,0)+np.where(((a+b)>s*.55)&((a+b)<s*.68)&(a>3)&(b>3),.22,0)
        t=np.where(e==0,d-gap,t);t=t+np.where((a==1)|(b==1),.35,0)*(e>0)-np.where((a==s-2)|(b==s-2),.3,0)*(e>0);return full(X,rn),t,0
    return f
def plank(x,y,z,w,d,h,m,mt=None): g.obj();g.cube(x,y,z,w,d,h,m,mt)
