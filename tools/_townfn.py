# shared street helpers, extracted from street.py; exec this inside a map module that defines g, W, D, F, Hhi, Hlo
def solid(x0,x1,y0,y1,hi,lo=0):
    if y1<=-20 or x1<=-20: return
    a=np.s_[max(0,int(y0)+20):max(0,int(y1)+20),max(0,int(x0)+20):int(x1)+20];q=Hhi[a]<hi;Hlo[a]=np.where(q,np.where((Hhi[a]>lo)&(lo>0),np.minimum(Hlo[a],lo),lo),Hlo[a]);Hhi[a]=np.maximum(Hhi[a],hi)
def blob(x,y,r,ry,hi,lo,seed=0,dens=.35):
    yy,xx=np.mgrid[0:D+40,0:W+40];d=np.hypot((xx-20-x)/r,(yy-20-y)/ry);n=vn(xx*.28,yy*.28,seed+5);q=(d+.55*(vn(xx*.11,yy*.11,seed)-.5)<1)&(n>dens)&(Hhi<hi);Hhi[q]=hi-10*d[q];Hlo[q]=np.where(Hhi[q]>0,lo,lo)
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
def kerb(X,Y,lx,lv,w,h,w3=None): k=(X//40)%2==0;r=np.where(k,R('white'),R('black'));return r,np.where(k,-.9,.4)+.5*(h2(X,Y,3)-.5)-np.where(X%40==0,1,0)+np.where(lv<2,.5,0),0
def slab(X,Y,lx,lv,w,h,w3=None): u=X%36;t=-1.3+.4*(h2(X//36,0*X,3)-.5)+.3*(h2(X,Y,6)-.5)-np.where(u==0,1.6,0)+np.where(u==1,.5,0);q=(u>13)&(u<23)&(lv>4)&(lv<h-4)&(lv%3<2);return full(X,'metal'),np.where(q,-3.3,t),0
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
def ridge(base,amp,sc,rn,t0,Y,sd,rough=.5):
    g.obj(0);g.paint(-20,W+20,-OY,-60,lambda X,V:(-V<base+amp*((vn(X*sc+sd,0*X,sd)-.3)+.3*(vn(X*sc*5,0*X,sd+1)-.5))+rough*3*(vn(X*.5,0*X,sd+2)-.5),rn,t0+.9*(vn(X*.06,V*.09,sd+4)-.5)+.5*(vn(X*.4,V*.4,sd+5)-.5)-.012*(-V-base)*-1,0,(0,.8,.6)),Y)
def rooftile(x0,x1,ez,eY,rz,rY,hipl=46,hipr=46,rn='terra',seed=0,ov=0,rows=5.4):
    """hipped roof seen from the front: eave at (eY,ez), ridge at (rY,rz)"""
    k=g.K;y0=eY-ez;y1=rY-rz;X,V=np.meshgrid(np.arange(int(x0*k),int(x1*k)),np.arange(int(y1*k),int(y0*k)));x=(X+.5)/k;v=(V+.5)/k;s=(y0-v)/(y0-y1);L_=x0+hipl*s;R_=x1-hipr*s;m=(x>L_)&(x<R_)
    Y=eY+(rY-eY)*s;Z=ez+(rz-ez)*s;hl=(x-x0)<hipl*.0;row=np.floor((y0-v)/rows);f=((y0-v)/rows)%1;tw=5.2;cx=(x+(row%2)*tw/2)/tw;i=np.floor(cx);u=cx-i-.5
    t=3.2+1.5*np.cos(u*pi)-.9*(f<.20)+.35*(f>.8)-1.0*(np.abs(u)>.44)+(h2(i,row,seed)-.5)*1.1+.5*(vn(x*.03,v*.05,seed+1)-.5)*2-.35*s+.2*(h2(X,V,3)-.5);t=np.where((f<.2)&(np.abs(u)<.3),t-.3,t);r=full(x,rn);mo=(h2(i,row,seed+2)>.985-.10*(vn(x*.05,v*.08,seed+7)>.7));t=t-.9*mo;dk=(vn(x*.03,v*.02,seed+4)-.5)*1.1;t=t-dk*.8*s
    lap=np.minimum(x-L_,R_-x);cap_=(lap<3.2)|(s>1-3.4/(y0-y1));q=np.where(s>1-3.4/(y0-y1),x/4.4,(y0-v)/4.4)%1;t=np.where(cap_,4.1+.9*np.cos((q-.4)*5)-.9*(q<.14)-.5*(lap<.8),t)
    g.obj();g.put(X[m],V[m],Z[m],(u[m]*.5,.55,.8),r[m],t[m])
    g.obj(2);g.front(x0,x1,ez-4,ez,eY,('white',.2));g.front(x0,x1,ez-5,ez-4,eY-.5,('walnut',-1.5),False);solid(x0,x1,rY,eY,ez+6,ez-4);yy,xx=np.mgrid[0:D+40,0:W+40];sy=np.clip((eY-(yy-20))/(eY-rY),0,1);a=np.s_[0:max(0,int(eY)+20),int(x0)+20:int(x1)+20];Hhi[a]=np.maximum(Hhi[a],(ez+(rz-ez)*sy)[a])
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
def bench(x,y,w=46,rn='walnut',z=0):
    wd=wood(rn,'x',.5);g.obj()
    for i in range(3): g.cube(x-w/2,y-3+i*0,z+22+i*6,w,1.5,4.4,wd)
    for a in(-w/2+3,w/2-4): g.obj();g.cube(x+a,y-3,z,2,2,38,wood(rn,'z',.2));g.cube(x+a,y+9,z,2,2,15,wood(rn,'z',.2))
    g.obj()
    for i in range(3): g.cube(x-w/2,y-1+i*4.2,z+15,w,3.5,2,wd)
    solid(x-w/2,x+w/2,y-3,y+11,z+17)
def scooter(x,y,rn='maroon',flip=1,trim='white'):
    f=flip;P=lambda u,v,z:(x+f*u,y+v,z);g.obj()
    g.sdf((x-36,x+36,y-9,y+9,0,50),[(torus(P(-20,0,8),6.2,2.3,1),'black',1),(torus(P(21,0,8),6.2,2.3,1),'black',1),(ell(P(-20,0,8),(3.6,1.4,3.6)),'metal',2),(ell(P(21,0,8),(3.6,1.4,3.6)),'metal',2),
      (smin(3,ell(P(-15,0,19),(14,5,6.5)),box(P(-3,0,13),(10,4.4,3),2.2)),rn,2.5),(smin(3,cap(P(9,0,12),P(15,0,30),4.2,3.6),ell(P(21,0,16.5),(8,3.4,2.6))),rn,2.5),(smin(2,ell(P(-14,0,26),(13,4.6,2.8)),ell(P(-22,0,27.5),(6,4,2.4))),('black',.3),1.5),
      (ell(P(16.5,0,34),(4.6,5.4,4)),(rn,.3),2.5),(cap(P(14,-8,37),P(14,8,37),1.1),'black',1.5),(ell(P(20,0,33.5),(1.8,2.8,2.2)),'glow',2),(cap(P(13.5,7,38),P(12,9,44),.6),'black'),(ell(P(12,9,45),(1,2.6,1.9)),'metal',2),(cap(P(-12,5.5,9),P(-30,5.8,11),1.9),'metal',2),(ell(P(-29,0,20.5),(1.8,2.6,1.6)),'maroon',2.5),(box(P(-2,4.6,17),(7,.6,1),.4),trim,1)])
    solid(x-26,x+26,y-4,y+4,32)
def goods(x0,x1,z,Y,hm,seed,cols=('maroon','yellow','leaf','blue','orange','pink','white','teal')):
    rs=np.random.RandomState(seed);x=x0
    while x<x1-3:
        w=rs.choice([4,5,6,7]);h=hm*rs.uniform(.7,1);c=cols[rs.randint(len(cols))];c2=cols[rs.randint(len(cols))];g.obj(2);g.front(x,x+w,z,z+h,Y,lambda X,V,lx,lv,ww,hh,w3=None:(np.where((lv>hh*.35)&(lv<hh*.7),R(c2 if c2!=c else 'white'),R(c)),.1+.6*np.cos(lx/ww*3)-.3+np.where((lv>hh*.45)&(lv<hh*.58)&(lx>2)&(lx<ww-2)&(lx%2==0),-1.5,0),0));x+=w+.4
def kjar(x,y,z,r,h,rn,lid):
    def m(X,V,lx,lv,w,hh,w3): a,b,c,n=w3;u=(c-z)/h;q=u<.75;bl=np.hypot(np.mod(a-x+1.2*np.floor((c-z)/2.2),2.4)-1.2,np.mod(c-z,2.2)-1.1);rr=np.where(q,np.where(h2(np.floor((a-x+1.2*np.floor((c-z)/2.2))/2.4),np.floor((c-z)/2.2),3)>.5,R(rn),R('yellow')),R('blue'));return rr,np.where(q,.5-.9*(bl>1),.9)+np.where(np.abs(a-x+r*.5)<.5,1.2,0),0
    g.obj();g.sdf((x-r-1,x+r+1,y-r,y+r,z,z+h+5),[(cyl((x,y,z),r,h,.9,.8),m,1.5),(cyl((x,y,z+h-.4),r+.3,2.4,.6,.8),lid,2)])
def awning(x0,x1,z0,z1,y0,y1,cA,cB,st=18,scal=True,tin=False):
    k=g.K;sy0=y0-z1;sy1=y1-z0;X,V=np.meshgrid(np.arange(int(x0*k),int(x1*k)),np.arange(int(sy0*k),int(sy1*k)));s=(V+.5-sy0*k)/((sy1-sy0)*k);x=(X+.5)/k;Y=y0+(y1-y0)*s;Z=z1+(z0-z1)*s
    if tin: q=S(x*2*pi/4.2);r=full(x,cA);t=3.5+1.15*q-.5*s+.5*(vn(x*.07,V*.05,4)-.5);ru=np.clip((vn(x*.35,V*.012,6)-.55)*2.4,0,1)*np.clip(s*1.4-.1,0,1);r,t=mix(r,t,h2(X//2,V//2,3)<ru*.8,'terra',t-.7)
    else: a=np.floor((x-x0)/st*2)%2;u=((x-x0)/st*2)%1;r=np.where(a==0,R(cA),R(cB));t=3.9+.5*np.cos((u-.4)*4)-.5*s+.2*(vn(x*.2,V*.1,4)-.5)-np.where(u<.06,.8,0)
    g.obj();g.put(X.ravel(),V.ravel(),Z.ravel(),(0,.4,.9),r.ravel(),t.ravel());solid(x0,x1,y0,y1,z1,z0-2)
    if scal:
        X,V=np.meshgrid(np.arange(int(x0*k),int(x1*k)),np.arange(int(sy1*k),int((sy1+7)*k)));x=(X+.5)/k;v=(V+.5)/k-sy1;a=np.floor((x-x0)/st*2)%2;u=((x-x0)/st*2)%1;m=v<3.5+3.*np.sqrt(np.clip(1-(2*u-1)**2,0,1));r=np.where(a==0,R(cA),R(cB));t=3.4+.6*np.cos((u-.4)*4)-np.where(v<.6,1.2,0)-.5*(v>2.6+3.*np.sqrt(np.clip(1-(2*u-1)**2,0,1)));g.obj(2);g.put(X[m],V[m],(y1-sy1-v)[m],(0,1,0),r[m],t[m])
def crate(x,y,z,rn,fr=None):
    g.obj();g.cube(x,y,z,24,15,11,lambda X,V,lx,lv,w,h,w3=None:(full(X,rn),.1+np.where((lx%8>1)&(lv>4)&(lv<h-5),-1.3,0)+np.where(lv>h-4,.4,0),0),(rn,-2));g.obj(3)
    if fr:
        for i in range(4):
            for j in range(3): g.ball(x+4+i*5.3,y+3+j*4.5-z-11.5,2.7,fr,4.1,y+3+j*4.5)
    solid(x,x+24,y,y+15,z+12)
def stool(x,y,rn): g.obj();g.sdf((x-8,x+8,y-7,y+7,0,17),[(cyl((x,y,13.4),6.2,2.2,.9,.8),(rn,.3),1.5)]+[(cap((x+a*3.6,y+b*2.8,13),(x+a*5.4,y+b*4,.8),1.2),(rn,-.2),1) for a in(-1,1) for b in(-1,1)]);solid(x-5,x+5,y-4,y+4,14)
def table(x,y):
    g.obj();g.sdf((x-26,x+26,y-16,y+14,0,26),[(cyl((x,y,20),22,2.6,1,.62),counter_,1),(cap((x,y,2),(x,y,20),1.8),'black',1.5),(cyl((x,y,0),9,2,.8,.7),'black',1.5)]);solid(x-20,x+20,y-12,y+12,22)
    z=22.8;cup(x-9,y+3,z);g.obj();g.sdf((x+4,x+12,y-5,y+3,z,z+9),[(cyl((x+8,y-1,z),2.5,6.5,.4,.8,2.9),lambda X,V,lx,lv,w,h,w3:(np.where(w3[2]-z<4,R('oak'),np.where(w3[2]-z<5.4,R('cream'),R('blue'))),.5,0),2)]);g.obj();g.sdf((x-4,x+6,y-11,y-3,z,z+8),[(box((x+1,y-7,z+3),(3,2,3),.8),('maroon',.3),1)])
def counter_(X,V,lx,lv,w,h,w3): a,b,c,n=w3;q=S((a*.5+b*.9+6*vn(a*.07,b*.09+c*.05,41))*.35);return full(a,'white'),.1-np.where(np.abs(q)<.12,.9,0)-.3*np.exp(-np.abs(q)*3),0
def menuboard(x,y):
    g.obj();g.line((x-9,y),(x-7,y-38),1.6,'oak',3.6,y);g.line((x+9,y),(x+7,y-38),1.6,'oak',3.6,y);g.front(x-13,x+13,11,44,y+.5,wood('oak','x',.4));g.front(x-11,x+11,13,42,y+.6,lambda X,V,lx,lv,w,h,w3=None:(full(X,'leaf'),-2.4+.3*(vn(X*.2,V*.2,3)-.5),0),False)
    for z,s in((36,'KUPI'),(28,'sanger'),(21.5,'timphan')): letter(s,x,z,y+.8,11 if s=='KUPI' else 9,'yellow' if s=='KUPI' else 'white',5.8)
    solid(x-12,x+12,y-1,y+1,42)
def arch(xc,w,h,Y,z0=10):
    def sh(X,z,e): u=np.abs(X-xc);top=h-np.clip((u/(w/2+e))**2.2,0,2)*h*.34+e;return (u<w/2+e)&(z<top)&(z>0)
    g.obj();g.paint(xc-w/2-5,xc+w/2+5,Y-z0-h-5,Y-z0,lambda X,V:(sh(X,Y-V-z0,3),'mint',3.9+np.where(sh(X,Y-V-z0,1.2),-1.2,.6)),Y+.4,n=(0,1,0));g.obj(2);g.gr=WIN_
    g.paint(xc-w/2,xc+w/2,Y-z0-h,Y-z0,lambda X,V:(sh(X,Y-V-z0,0),np.where((np.abs(np.mod(X-xc+4,8)-4)+np.abs(np.mod(V,8)-4)<1.3)|(np.abs(X-xc)<.8),R('gold'),R('leaf')),np.where((np.abs(np.mod(X-xc+4,8)-4)+np.abs(np.mod(V,8)-4)<1.3),4.4,2.2+.02*(Y-V)),.42),Y+.6,n=(0,1,0));g.gr=0
def dome(xc,zb,r,h,Y,rn):
    def f(X,V): z=(Y-V-zb)/h;u=(X-xc)/r;pr=np.where(z<.45,1.0+.16*S(z/.45*pi),np.clip(1-((z-.45)/.55),0,1)**.62);q=np.abs(u)/np.maximum(pr,.01);a=np.arcsin(np.clip(u/np.maximum(pr,.01),-1,1));return (q<1)&(z>0)&(z<1),rn,3.7-1.5*u+.7*(.5-z)+.55*S(a*9+.5)-np.where(np.abs(z-.08)<.05,1.,0),0,(u*.8,.6,.3)
    g.obj();g.paint(xc-r*1.3,xc+r*1.3,Y-zb-h-1,Y-zb,f,Y);g.obj(3);g.line((xc,Y-zb-h+2),(xc,Y-zb-h-9),1.1,'gold',5,Y+.1);g.ball(xc,Y-zb-h-3,1.9,'gold',5,Y+.2);g.paint(xc-5,xc+5,Y-zb-h-18,Y-zb-h-8,lambda X,V:((np.hypot(X-xc,V-Y+zb+h+13)<4)&(np.hypot(X-xc-1.3,V-Y+zb+h+14)>3.2),'gold',6),Y+.3)
def signpost(x,y,l,w=112,rn='leaf'):
    g.obj();g.front(x-w/2+10,x-w/2+13,0,80,y,('metal',.3));g.front(x+w/2-13,x+w/2-10,0,80,y,('metal',.3));g.front(x-w/2,x+w/2,48,82,y+.6,('white',.2));g.front(x-w/2+2,x+w/2-2,50,80,y+.7,(rn,-1.2),False)
    for i,(s,px) in enumerate(l): letter(s,x,73-i*12,y+.9,px,'white',6.2)
    solid(x-w/2,x+w/2,y-1,y+1,82,48)
def wire(x0,x1,z,sag,th=.55):
    k=g.K;X=np.arange(int(x0*k),int(x1*k));u=(X/k-x0)/(x1-x0);zz=z-sag*4*u*(1-u);V=((SW0+8-zz)*k).astype(int);g.put(X,V,zz,(0,1,0),R('ink'),1.8)
def ditch(X,Y,lx,lv,w,h,w3=None): return full(X,'teal'),-2.6+.6*S(Y*.8+2*S(X*.02))*(vn(X*.04,Y*.2,3)>.5),0
