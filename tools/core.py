"""Pixel-art G-buffer painter. World: X right, Y toward viewer, Z up. Screen: sx=X, sy=Y-Z.
Every pixel keeps ramp id + tone + normal + height, so art stays on a strict palette and can be relit at runtime."""
import numpy as np
T=8
def _lin(c): c=np.asarray(c,float)/255; return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def _srgb(c): c=np.clip(c,0,1); return np.where(c<=.0031308,c*12.92,1.055*c**(1/2.4)-.055)*255
M1=np.array([[.4122214708,.5363325363,.0514459929],[.2119034982,.6806995451,.1073969566],[.0883024619,.2817188376,.6299787005]])
M2=np.array([[.2104542553,.7936177850,-.0040720468],[1.9779984951,-2.4285922050,.4505937099],[.0259040371,.7827717662,-.8086757660]])
def oklab(c): return np.cbrt(_lin(c)@M1.T)@M2.T
def unok(l): return _srgb(((l@np.linalg.inv(M2).T)**3)@np.linalg.inv(M1).T)
def hx(s): return [int(s[i:i+2],16) for i in (0,2,4)]
RN=[];RC=[]
def ramp(name,*keys):
    k=np.array([oklab(hx(x)) for x in keys]); t=np.linspace(0,len(k)-1,T); i=np.minimum(t.astype(int),len(k)-2); f=(t-i)[:,None]
    RN.append(name); RC.append(np.round(unok(k[i]*(1-f)+k[i+1]*f)))
def R(n): return RN.index(n)
ramp('ink','150a18','2a1526','4a2a3a')
ramp('wall','6b3a4c','a8626c','d99a94','f2c8b4','fbe3cc')
ramp('cream','5c3a46','a67870','dcb89c','f6e4c6','fffaea')
ramp('floor','43262b','74463c','a46e50','c69468','e8c090')
ramp('walnut','28121c','4e2626','7c4230','a8643c','d8975a')
ramp('oak','3c1e20','74402e','aa6c40','d49c5c','f4cc8c')
ramp('maroon','2a0a1c','5c1430','8e2440','bc4454','e88078')
ramp('pink','5a1e3c','a23e5c','dc6e82','f6a4a6','ffd8cc')
ramp('rose','4a1a34','86344e','bc5a6a','e08e8c','f8c4b0')
ramp('white','5a4a66','9a8ca6','ccc4cc','f0e8e0','fffdf6')
ramp('leaf','0e2626','1c4a38','34764a','6ca84e','bcd86a')
ramp('sage','16302e','2e5a4c','5a8a66','94b87c','d4e0a0')
ramp('terra','421a22','86382e','c0603e','e8945c','fccc90')
ramp('gold','4a2418','94562a','d89a3c','f8d468','fff6c0')
ramp('blue','141a40','283c74','4a6cac','80a8d4','c8e4f0')
ramp('navy','0e1030','1c2450','34427a','5c70a4','98aecc')
ramp('teal','0c2434','1c4c5a','3a8084','7cb8a8','ccecd0')
ramp('metal','1c1a2c','403e58','76748c','b4b2be','f2f0ee')
ramp('skin','6a2a34','b4604e','e89c78','fccca0','fff0d4')
ramp('hair','160a18','2e1420','4e2428','7c3e34','b86e4c')
ramp('fhair','120a18','24121e','3e2026','62342e','946048')
ramp('black','0c0a16','1c1828','343044','5a566c','8e8a9c')
ramp('lilac','2a1a48','523a78','8868ac','bc9cd4','ecd8f4')
ramp('glow','d86a3c','f8a850','ffdc84','fff4c8','ffffff')
ramp('neon','c02868','f04c8c','ff88b0','ffc8dc','ffffff')
ramp('screen','24305c','4c64a0','88a8dc','c8e0f8','ffffff')
ramp('orange','4a1a1c','943a24','d8702c','f4a44c','fcd890')
ramp('sand','5c4038','a07c62','d2ae86','efd6aa','fff0d0')
ramp('pasir','6c5c60','b6a498','e0d2bc','f6ecda','fffcf2')
ramp('laut','0c2a54','175e8c','2b9aae','6ccec4','ccf2de')
ramp('hitam','2e2830','5c5258','8c7e7c','b8a89a','ddcdb6')
def finish(): return np.array(RC)

def h2(a,b,s=0):
    a=np.asarray(a).astype(np.int64);b=np.asarray(b).astype(np.int64)
    n=(a*374761393+b*668265263+s*2147483647)&0xffffffff; n=((n^(n>>13))*1274126177)&0xffffffff
    return ((n^(n>>16))&0xffff)/65535.
def vn(x,y,s=0):
    xi=np.floor(x);yi=np.floor(y);fx=x-xi;fy=y-yi;fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy)
    return (h2(xi,yi,s)*(1-fx)+h2(xi+1,yi,s)*fx)*(1-fy)+(h2(xi,yi+1,s)*(1-fx)+h2(xi+1,yi+1,s)*fx)*fy

L=np.array([-.36,.46,.81]);L/=np.linalg.norm(L)
def light(nx,ny,nz): return .7+5.6*np.clip((nx*L[0]+ny*L[1]+nz*L[2])*.76+.24,0,1)


K=2
class G:
    """All public coords are world units (floats ok); painting happens on the K-times finer pixel grid."""
    def __init__(s,W,H,ox=0,oy=0,k=None):
        s.K=k or K;s.W,s.H=int(W*s.K),int(H*s.K);s.ox,s.oy=int(ox*s.K),int(oy*s.K)
        sh=(s.H,s.W);s.rid=np.zeros(sh,int);s.t=np.zeros(sh);s.Z=np.full(sh,-1e3);s.N=np.zeros(sh+(3,));s.oid=np.zeros(sh,int)
        s.em=np.zeros(sh);s.ol=np.zeros(sh,int);s.sp=np.zeros(sh);s.cur=0;s.olm=1;s.gr=0
    def obj(s,ol=1): s.cur+=1;s.olm=ol;return s.cur
    def put(s,fx,fy,z,n,rid,t,em=0,force=False):
        """fx,fy: fine pixel ints relative to origin"""
        fx=np.asarray(fx)+s.ox;fy=np.asarray(fy)+s.oy
        ok=(fx>=0)&(fy>=0)&(fx<s.W)&(fy<s.H)
        f=lambda v:np.broadcast_to(np.asarray(v),fx.shape)[ok]
        x=fx[ok];y=fy[ok];zz=f(z);k=np.ones(zz.shape,bool) if force else zz>=s.Z[y,x]-.02;x=x[k];y=y[k]
        s.Z[y,x]=zz[k];s.rid[y,x]=f(rid)[k];s.t[y,x]=f(t)[k];s.em[y,x]=f(em)[k];s.sp[y,x]=s.gr
        for i in range(3): s.N[y,x,i]=f(n[i])[k]
        s.oid[y,x]=s.cur;s.ol[y,x]=s.olm
    def _r(s,*a): return [int(round(v*s.K)) for v in a]
    def front(s,x0,x1,z0,z1,Y,m,bev=True,n=(0,1,0)):
        x0,x1,z0,z1,Yf=s._r(x0,x1,z0,z1,Y)
        if x1<=x0 or z1<=z0:return
        X,V=np.meshgrid(np.arange(x0,x1),np.arange(z0,z1));t=np.full(X.shape,light(*n))
        if bev: t+=np.where(V==z1-1,1.3,np.where(V==z1-2,.5,0))+np.where(X==x0,.6,0)-np.where(X==x1-1,1.,np.where(X==x1-2,.35,0))-np.where(V==z0,1.1,np.where(V==z0+1,.4,0))
        r,dt,em=mat(m,X,V,X-x0,V-z0,x1-x0,z1-z0);s.put(X,Yf-V-1,(V+.5)/s.K+(Y*s.K-Yf)/s.K,n,r,t+dt,em)
    def top(s,x0,x1,y0,y1,Z,m,bev=True):
        x0,x1,y0,y1,Zf=s._r(x0,x1,y0,y1,Z)
        if x1<=x0 or y1<=y0:return
        X,V=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1));t=np.full(X.shape,light(0,0,1))
        if bev: t+=np.where(V==y1-1,.9,np.where(V==y1-2,.35,0))+np.where(X==x0,.5,0)-np.where(X==x1-1,.8,0)-np.where(V==y0,.7,0)
        r,dt,em=mat(m,X,V,X-x0,V-y0,x1-x0,y1-y0);s.put(X,V-Zf,Z,(0,0,1),r,t+dt,em)
    def cube(s,x,y,z,w,d,h,m,mt=None,bev=True): s.top(x,x+w,y,y+d,z+h,mt or m,bev);s.front(x,x+w,z,z+h,y+d,m,bev)
    def sdf(s,bb,prims,steps=90,sm=1.):
        x0,x1,y0,y1,z0,z1=bb;k=s.K
        X,S=np.meshgrid(np.arange(int(np.floor(x0*k)),int(np.ceil(x1*k))),np.arange(int(np.floor((y0-z1)*k)),int(np.ceil((y1-z0)*k))))
        fx=X.ravel();fs=S.ravel();px=(fx+.5)/k;ps=(fs+.5)/k
        Z=np.minimum(z1,y1-ps).astype(float);Ze=np.maximum(z0,y0-ps);act=np.ones(len(px),bool);hit=np.zeros(len(px),bool)
        for _ in range(steps):
            i=np.nonzero(act)[0]
            if not len(i):break
            P=(px[i],ps[i]+Z[i],Z[i]);d=np.min([p[0](P) for p in prims],0);h=d<.04
            hit[i[h]]=True;Z[i]-=np.where(h,0,np.maximum(d,.04)*.66*sm);act[i]=~h&(Z[i]>=Ze[i])
        i=np.nonzero(hit)[0]
        if not len(i):return
        P=(px[i],ps[i]+Z[i],Z[i]);w=np.array([p[0](P) for p in prims]).argmin(0);e=.3;g=[]
        for a in range(3):
            A=list(P);B=list(P);A[a]=A[a]+e;B[a]=B[a]-e;g.append(np.min([p[0](A) for p in prims],0)-np.min([p[0](B) for p in prims],0))
        g=np.array(g);g/=np.linalg.norm(g,axis=0)+1e-6
        r=np.zeros(len(i),int);t=light(*g);em=np.zeros(len(i))
        # glossy rim/specular gives rounded forms a crisp pixel highlight
        hv=np.array([-.25,.60,.76]);sp=np.clip(g[0]*hv[0]+g[1]*hv[1]+g[2]*hv[2],0,1)
        for j,p in enumerate(prims):
            q=w==j
            if q.any():
                rr,dt,ee=mat(p[1],fx[i][q],fs[i][q],0,0,0,0,(P[0][q],P[1][q],P[2][q],g[:,q]));r[q]=rr;t[q]+=dt;em[q]=ee
                if len(p)>2: t[q]+=p[2]*sp[q]**24
        s.put(fx[i],fs[i],Z[i],g,r,t,em)
    def paint(s,x0,x1,y0,y1,fn,Y,force=False,n=(0,.9,.3)):
        """screen-plane painter: fn(X,SY)->(mask,ramp,tone[,em]) in world units; standing plane at depth Y"""
        k=s.K;X,V=np.meshgrid(np.arange(int(np.floor(x0*k)),int(np.ceil(x1*k))),np.arange(int(np.floor(y0*k)),int(np.ceil(y1*k))))
        x=(X+.5)/k;v=(V+.5)/k;o=fn(x,v);m=o[0];r=o[1];r=np.full(X.shape,R(r)) if isinstance(r,str) else np.broadcast_to(r,X.shape)
        t=np.broadcast_to(o[2],X.shape);e=np.broadcast_to(o[3] if len(o)>3 else 0,X.shape)
        nn=o[4] if len(o)>4 else n
        s.put(X[m],V[m],(Y-v)[m],[np.broadcast_to(q,X.shape)[m] for q in nn],r[m],t[m],e[m],force)
    def ball(s,x,y,r,rn,t,Y,em=0,sq=1.,force=False):
        def f(X,V):
            dx=(X-x)/r;dy=(V-y)/(r*sq);d=dx*dx+dy*dy;nz=np.sqrt(np.clip(1-d,0,1))
            return d<=1,rn,t+(-dx*.9-dy*1.3+nz*1.1-.7)*1.25,em,(dx*.8,nz,-dy*.8)
        s.paint(x-r-1,x+r+1,y-r*sq-1,y+r*sq+1,f,Y,force)
    def line(s,a,b,th,rn,t,Y,em=0,force=False,t2=None):
        ax,ay=a;bx,by=b;L2=(bx-ax)**2+(by-ay)**2+1e-9
        def f(X,V):
            u=np.clip(((X-ax)*(bx-ax)+(V-ay)*(by-ay))/L2,0,1);d=np.hypot(X-ax-u*(bx-ax),V-ay-u*(by-ay))
            up=((X-ax)*(by-ay)-(V-ay)*(bx-ax))/np.sqrt(L2)*(1 if bx>=ax else -1)
            return d<=th/2,rn,(t if t2 is None else t+(t2-t)*u)+np.clip(up/th*2,-1,1)*.8,em
        s.paint(min(ax,bx)-th,max(ax,bx)+th,min(ay,by)-th,max(ay,by)+th,f,Y,force)
    def leaf(s,x,y,a,ln,wd,rn,tb,Y,droop=0.,rib=True,tip=1.,split=0):
        k=s.K;n=int(ln*k*2)+3;u=np.linspace(0,1,n);ang=a+droop*u*u
        cx=x+np.cumsum(np.cos(ang))*ln/n;cy=y+np.sin(ang).cumsum()*ln/n;w=wd*np.sin(np.pi*np.clip(u**(.72*tip)*.97+.03,0,1))
        m=int(wd*k*1.6)+1;v=np.linspace(-1,1,2*m+1);U,Vv=np.meshgrid(u,v)
        if split: w2=np.where(np.mod(U*split-np.abs(Vv)*.7,1)<.26,.45,1.)
        else: w2=1.
        WW=w*Vv;qx=cx-np.sin(ang)*WW;qy=cy+np.cos(ang)*WW;up=-np.cos(ang)*Vv
        t=tb+np.where(up>.0,.95,-.75)+.9*(U-.45)-1.1*np.exp(-U*7)-.55*np.abs(Vv)**3
        t=t+np.where(np.mod(U*ln*.62+np.abs(Vv)*1.5,1)<.22,.42,0)*(wd>1.8)   # side veins
        if rib and wd>1.2: t=np.where(np.abs(WW)<.3,tb+1.35-.5*U,t)
        keep=np.abs(Vv)<=w2
        fx=np.floor(qx*k).astype(int)[keep];fy=np.floor(qy*k).astype(int)[keep];tt=t[keep];nx=np.broadcast_to(np.sin(-ang)*Vv*.6+np.cos(ang)*.2,t.shape)[keep]
        key=fx*100000+fy;_,i=np.unique(key,return_index=True);fx,fy,tt,nx=fx[i],fy[i],tt[i],nx[i]
        s.put(fx,fy,Y-(fy+.5)/k,(nx,.55,.6),R(rn),tt)
    def ao(s,rad=(1.5,3,5,8,12,17),k=5.6,nd=12):
        q=s.K;sy,sx=np.mgrid[0:s.H,0:s.W];Y=(sy-s.oy)/q+s.Z;occ=np.zeros((s.H,s.W))
        for ri,r in enumerate(rad):
            for a in range(nd):
                th=(a+ri*.37)*2*np.pi/nd;dx=int(round(np.cos(th)*r*q));dy=int(round(np.sin(th)*r*q))
                xs=np.clip(sx+dx,0,s.W-1);ys=np.clip(sy+dy,0,s.H-1);vx=(xs-sx)/q;vz=s.Z[ys,xs]-s.Z;vy=Y[ys,xs]-Y
                l=np.sqrt(vx*vx+vy*vy+vz*vz)+1e-3;c=(vx*s.N[...,0]+vy*s.N[...,1]+vz*s.N[...,2])/l
                occ+=np.clip(c-.1,0,1)*np.clip(1-l/28,0,1)*(s.Z[ys,xs]>-500)*(s.Z>-500)
        occ/=nd*len(rad);s.occ=occ;s.t-=np.minimum(occ*k,2.3)*(s.em<.1)
    def outline(s):
        O=s.oid;Z=s.Z;dark=np.zeros(O.shape,bool);soft=dark.copy();line=dark.copy()
        for d in(1,2):
            for dx,dy in((d,0),(-d,0),(0,d),(0,-d)):
                n=np.roll(O,(dy,dx),(0,1));nz=np.roll(Z,(dy,dx),(0,1));b=(n!=O)&(nz<Z-1.2)
                if d==1: dark|=b&(s.ol==1);line|=(n!=O)&(nz<Z+.1)&(s.ol==2);soft|=b&(s.ol==3)
                else: soft|=b&(s.ol==1)
        s.t=np.where(dark,np.minimum(s.t-2.6,1.25),np.where(soft,s.t-.75,s.t));s.t=np.where(line,s.t-1.5,s.t)
    def color(s,levels=40):
        LR=rampslab();t=np.clip(s.t,0,T-1);t=np.round(t*levels/(T-1))*(T-1)/levels
        i=np.minimum(t.astype(int),T-2);f=(t-i)[...,None];lab=LR[s.rid,i]*(1-f)+LR[s.rid,i+1]*f
        yy,xx=np.mgrid[0:s.H,0:s.W]/s.K
        # painterly hue drift: every material wanders slightly warm/cool so flats are never one colour
        h1=vn(xx*.06+s.oid*3.1,yy*.06,91)-.5;h2_=vn(xx*.19,yy*.19+s.oid*1.7,92)-.5
        lab=lab.copy();lab[...,1]+=(h1*.016+h2_*.010);lab[...,2]+=(-h1*.014+h2_*.012);lab[...,0]+=h2_*.012
        return np.clip(np.round(unok(lab)),0,255).astype(np.uint8),s.Z>-500
_LR=None
def rampslab():
    global _LR
    if _LR is None: _LR=oklab(np.array(RC,float))
    return _LR

def mat(m,X,V,lx,lv,w,h,w3=None):
    """material -> (ramp id, tone delta, emissive). X,V,lx,lv,w,h are FINE px ints; w3=(x,y,z,n) world for sdf"""
    if callable(m): return m(X,V,lx,lv,w,h,w3)
    if isinstance(m,tuple): return R(m[0]),m[1],(m[2] if len(m)>2 else 0)
    return R(m),0,0
def wood(rn,along='x',d=0,pl=0,seed=0,k=1.):
    """flowing contour-line grain with knots"""
    def f(X,V,lx,lv,w,h,w3=None):
        if w3 is not None: a,b=(w3[0],w3[2]+w3[1]*.7) if along=='x' else (w3[2]+w3[1],w3[0])
        else: a,b=(X/K,V/K) if along=='x' else (V/K,X/K)
        t=np.zeros(np.shape(a))+d;sd=0*a
        if pl:
            p=np.floor(b/pl);fb=b-p*pl;t=t+(h2(p,0*p,seed+5)-.5)*.9-np.where(fb<.5,1.7,0)+np.where((fb>=.5)&(fb<1.),.5,0);sd=p
        u=a*.03+sd*17.3+seed;q=b+5*vn(u,b*.12+sd*3,seed+1)+2.*vn(u*3.1,b*.3,seed+4)
        g=np.sin(q*2.3)+.55*np.sin(q*5.1+1)
        t=t+k*(.34*g-np.where(g<-1.05,.55,0)+np.where(g>1.15,.3,0))
        f2=vn(a*.22+sd*7,b*2.,seed+2);t=t-k*np.where(f2>.80,.5,0)+k*np.where(f2<.16,.28,0)
        return R(rn),t,0
    return f
def cloth(rn,d=0,k=.16):
    def f(X,V,lx,lv,w,h,w3=None): return R(rn),d+np.where((X+V)%2==0,k,-k)+.25*(vn(X*.11,V*.11,7)-.5),0
    return f
def box(c,h,r=1.):
    def f(P):
        q=[np.abs(P[i]-c[i])-h[i]+r for i in range(3)]
        return np.sqrt(sum(np.maximum(v,0)**2 for v in q))+np.minimum(np.maximum(np.maximum(q[0],q[1]),q[2]),0)-r
    return f
def ell(c,r):
    def f(P):
        q=[(P[i]-c[i])/r[i] for i in range(3)];k0=np.sqrt(sum(v*v for v in q));k1=np.sqrt(sum((q[i]/r[i])**2 for i in range(3)))+1e-6
        return k0*(k0-1)/k1
    return f
def cap(a,b,r,r2=None):
    a=np.array(a,float);b=np.array(b,float);ba=b-a;bb=ba@ba+1e-9;r2=r if r2 is None else r2
    def f(P):
        p=[P[i]-a[i] for i in range(3)];h=np.clip(sum(p[i]*ba[i] for i in range(3))/bb,0,1)
        return (np.sqrt(sum((p[i]-ba[i]*h)**2 for i in range(3)))-(r+(r2-r)*h))*(.92 if r!=r2 else 1)
    return f
def cyl(c,r,h,rr=.6,sy=1.,r2=None):
    """vertical; c=(x,y,zbase); sy squashes depth; r2=top radius"""
    def f(P):
        z=P[2]-c[2];u=np.clip(z/h,0,1);rad=r if r2 is None else r+(r2-r)*u
        k=np.sqrt((P[0]-c[0])**2+((P[1]-c[1])/sy)**2);d0=(k-rad)*(sy if sy<1 else 1)+rr;d1=np.abs(z-h/2)-h/2+rr
        return np.sqrt(np.maximum(d0,0)**2+np.maximum(d1,0)**2)+np.minimum(np.maximum(d0,d1),0)-rr
    return f
def torus(c,R_,r,ax=2,s=(1,1,1)):
    def f(P):
        p=[(P[i]-c[i])/s[i] for i in range(3)];o=[i for i in range(3) if i!=ax]
        return (np.sqrt((np.sqrt(p[o[0]]**2+p[o[1]]**2)-R_)**2+p[ax]**2)-r)*min(s)
    return f
def smin(k,*fs):
    def f(P):
        d=fs[0](P)
        for g in fs[1:]:
            e=g(P);h=np.maximum(k-np.abs(d-e),0)/k;d=np.minimum(d,e)-h*h*k*.25
        return d
    return f
def sub(a,b): return lambda P:np.maximum(a(P),-b(P))
def inter(a,b): return lambda P:np.maximum(a(P),b(P))
def disp(f,g,k=.7): return lambda P:(f(P)-g(P))*k
