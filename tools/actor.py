"""Characters: one sculpted model per person, painted to pixels from 8 directions. Body space: x=char's left(+)/screen right when facing us, f=forward, z=up."""
import numpy as np, sys
from core import *
import core
S=np.sin;C=np.cos;pi=np.pi;TILT=.30
def rn(x,r): return np.full(np.shape(x),R(r))
class Spec: pass
LG=np.array([-.30,.74,.60]);LG/=np.linalg.norm(LG);TURN=[0.];DET=[True];MASK=[False]
def render(prims,yaw,w=56,h=78,foot=8,k=2,face=None,outl=True,steps=90,tilt=TILT,ao=True,ss=1):
    """returns rid,tone,N(world),mask,em for a cell w*h units, origin bottom-centre `foot` units above bottom"""
    y_=(yaw+pi)%(2*pi)-pi;TURN[0]=-np.sign(y_)*(.20*abs(S(y_)) + .16*S(min(abs(y_),pi/2))**2) if abs(y_)<2.2 else 0.
    W,H=int(w*k),int(h*k);X,V=np.meshgrid((np.arange(W)+.5)/k-w/2,h-foot-(np.arange(H)+.5)/k)
    ct,st=C(tilt),S(tilt);cy,sy=C(yaw),S(yaw);x=X.ravel();v=V.ravel()
    def body(s,i):
        Yv=-v[i]*st+s*ct;Z=v[i]*ct+s*st;Xv=x[i]
        return (Xv*cy+Yv*-sy, Xv*sy+Yv*cy, Z)   # x, f, z
    s=np.full(len(x),46.);act=np.ones(len(x),bool);hit=~act;last=np.full(len(x),9.)
    for _ in range(steps):
        i=np.nonzero(act)[0]
        if not len(i):break
        P=body(s[i],i);d=np.min([p[0](P) for p in prims],0);q=d<.05;hit[i[q]]=True;s[i]-=np.where(q,0,np.maximum(d,.05)*.8);act[i]=~q&(s[i]>-34)
    i=np.nonzero(hit)[0];P=body(s[i],i);D=np.array([p[0](P) for p in prims]);w_=D.argmin(0);e=.35;g=[]
    for a in range(3):
        A=list(P);B=list(P);A[a]=A[a]+e;B[a]=B[a]-e;g.append(np.min([p[0](A) for p in prims],0)-np.min([p[0](B) for p in prims],0))
    g=np.array(g);g/=np.linalg.norm(g,axis=0)+1e-6
    N=np.array([g[0]*cy+g[1]*sy,-g[0]*sy+g[1]*cy,g[2]])     # world (X right, Y toward viewer, Z)
    lit=np.clip((N*LG[:,None]).sum(0)*.66+.34,0,1);t=1.0+5.1*lit
    hv=np.array([-.30,.62,.72]);sp=np.clip((N*hv[:,None]).sum(0),0,1)
    r=np.zeros(len(i),int);pid=np.zeros(len(i),int)
    for j,p in enumerate(prims):
        q=w_==j
        if q.any():
            m=p[1];Pq=(P[0][q],P[1][q],P[2][q]);o=m(Pq,g[:,q],N[:,q]) if callable(m) else (R(m) if isinstance(m,str) else R(m[0]),0 if isinstance(m,str) else m[1])
            r[q]=o[0];t[q]+=o[1];pid[q]=p[2] if len(p)>2 and p[2] is not None else j+100
            if len(p)>3: t[q]+=p[3]*sp[q]**18
    sh=(H,W);full=lambda a,f:(lambda b:(b.__setitem__(i,a),b.reshape(sh))[1])(np.full(len(x),f,float))
    Rr=full(r,0).astype(int);Tt=full(t,0);M=np.zeros(len(x),bool);M[i]=True;M=M.reshape(sh);Sd=full(s[i],-99);Pd=full(pid,0);NN=[full(N[a],0) for a in range(3)]
    if ao:
        occ=np.zeros(sh)
        for rad in(2,4,7,11):
            for a in range(8):
                dx,dy=int(round(C(a*pi/4+rad)*rad)),int(round(S(a*pi/4+rad)*rad));q=np.roll(Sd,(dy,dx),(0,1))-Sd;occ+=np.clip(q-.6,0,5)/5*(q<12)
        Tt-=np.minimum(occ/32*4.2,1.7)
    if outl:
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
            n=np.roll(Pd,(dy,dx),(0,1));ns=np.roll(Sd,(dy,dx),(0,1));inner=M&(n!=Pd)&(ns<Sd-.5);Tt=np.where(inner&(ns>-90),Tt-1.5,Tt)
        edge=M&~(np.roll(M,1,0)&np.roll(M,-1,0)&np.roll(M,1,1)&np.roll(M,-1,1));Tt=np.where(edge,np.minimum(Tt-2.5,.9),Tt)
        M2=edge
        e2=M&~edge&(np.roll(edge,1,0)|np.roll(edge,-1,0)|np.roll(edge,1,1)|np.roll(edge,-1,1));Tt=np.where(e2,Tt-.35,Tt)
    return Rr,Tt,NN,M
def colorize(Rr,Tt,M,levels=32):
    LR=rampslab();t=np.clip(Tt,0,T-1);t=np.round(t*levels/(T-1))*(T-1)/levels;i=np.minimum(t.astype(int),T-2);f=(t-i)[...,None];lab=LR[Rr,i]*(1-f)+LR[Rr,i+1]*f
    return np.clip(np.round(unok(lab)),0,255).astype(np.uint8)
# ---------------------------------------------------------------- head
HZ=44.
def face_mat(expr,skin='skin',iris=('hair','gold'),boy=False,blush=1.):
    def m(P,g,N):
        x,f,z=P;r=rn(x,skin);t=np.zeros(x.shape)+1.0;az=np.arctan2(x,f)-TURN[0];front=f>-5
        def st(q,rr,tt):
            nonlocal r,t
            q=q&front;r=np.where(q,R(rr) if isinstance(rr,str) else rr,r);t=np.where(q,ab(tt,g,N),t)
        base=1.0+5.1*np.clip((N*LG[:,None]).sum(0)*.66+.34,0,1)
        def ab(tt,g,N): return tt-base
        ezc=39.6 if not boy else 39.9;ea=.44
        # blush & nose
        for s in(-1,1):
            q=np.hypot((az-s*.70)*13/2.7,(z-34.9)/1.55);b=np.clip(1-q,0,1)
            hatch=(np.mod(az*13*1.1+z*.9,1.25)<.5)&(q<.8);r=np.where((q<1)&front,R('pink'),r);t=np.where((q<1)&front,(5.0+.9*q-.3*hatch)-base,t) if blush else t
        for s in(-1,1):
            ex=(az-s*ea)*13.2*s;ez=z-ezc   # ex>0 is outer side
            if expr in('open','sad','wow'):
                k=1.0 if expr!='wow' else 1.08;rx,rz=2.95*k,(4.0 if not boy else 3.55)*k
                lid=(ez>1.2) if expr=='sad' else np.zeros(x.shape,bool)
                w=(ex/(rx+.35))**2+(ez/rz)**2;st((w<1)&(ez<2.2),'white',5.9-.5*(ez>1.5))
                ix=(ex+.15)/(rx*.86);iz=(ez-.05)/(rz*.94);d=ix*ix+iz*iz;gr=np.clip((iz+1)/2,0,1)
                st(d<1,'hair',5.9-4.6*gr);st((d<1)&(iz<-.25)&(np.abs(ix)<.75-.2*iz*0),'terra',4.6+1.0*(-iz-.25)*1.2)
                st(d<1,np.where(d>.80,R('hair'),np.where((iz<-.25)&(np.abs(ix)<.7),R('terra'),R('hair'))),np.where(d>.80,1.0,np.where((iz<-.25)&(np.abs(ix)<.7),3.9+1.3*(-iz),5.0-4.4*gr)))
                st(np.hypot(ix/.50,(iz-.02)/.50)<1,'ink',.6)
                hx=ex*s  # highlights always upper-left in face space
                st(np.hypot((hx+.95)/1.15,(ez-1.65)/1.25)<1,'white',7);st(np.hypot((hx-1.0)/.62,(ez+1.75)/.62)<1,'white',6.6);st(np.hypot((hx+.2)/1.1,(ez+2.75)/.45)<1,'gold',5.4)
                # lashes
                la=(ex/(rx+.75))**2+((ez+.15)/(rz+.55))**2;st((la>.86)&(la<1.32)&(ez>1.1-.35*ex),'hair',.35)
                if not boy: st((np.hypot(ex-3.7,ez-2.3)<.75)|(np.hypot(ex-4.3,ez-3.1)<.5),'hair',.4)
                lo=(ex/(rx+.3))**2+(ez/(rz+.1))**2;st((lo>.94)&(lo<1.14)&(ez<-2.3)&(ex>-.8),'hair',2.6)
            elif expr in('blink','happy'):
                u=ex/3.3;yy=(-1.3+1.5*u*u) if expr=='blink' else (1.2-2.6*u*u);st((np.abs(ez-yy)<.62)&(np.abs(u)<1.03),'hair',.5)
                if not boy: st((np.hypot(ex-3.9,ez-(0.3 if expr=='blink' else -1.3))<.6),'hair',.6)
            if not DET[0] and not boy and expr!='sad': continue
            by=6.6 if not boy else 6.2;bw=.42 if not boy else .72;u=ex/2.9;off=(-.9*u if expr=='sad' else -.45*u)
            st((np.abs(ez-by+1.0*u*u-off)<bw)&(np.abs(u)<1),'hair',2.9 if not boy else 1.8)
        mx=az*12.5;mz=z-33.0
        if MASK[0] and not boy:
            r=rn(x,'skin')
            for s in(-1,1):
                st(np.hypot((az-s*.70)*13/3.3,(z-34.9)/1.9)<1,'teal',5)
                ex=(az-s*ea)*13.2*s;ez=z-ezc;u=ex/3.9;base_=(3.3-2.6*u*u) if expr in('open','wow','sad') else ((-.5+1.5*u*u) if expr=='blink' else (1.9-2.6*u*u))
                st((ez>base_)&(ez<base_+2.1*(1-.5*u*u))&(np.abs(u)<1),'sage',5)
            if expr=='happy': st((np.hypot(mx/2.5,(mz-.4)/2.7)<1)&(mz<1.1)&~((np.hypot(mx/1.7,(mz-.3)/1.8)<1)&(mz<.4)),'lilac',5)
            else: st(np.hypot(mx/2.1,(mz-.1)/.95)<1,'lilac',5)
            return r,t
        if expr=='happy':
            q=(np.hypot(mx/2.0,(mz-.5)/2.2)<1)&(mz<.6);st(q,'maroon',2.0);st(q&(mz<-.5),'pink',4.6);st((np.abs(mz-.6)<.38)&(np.abs(mx)<2.3),'hair',1.6)
        elif expr=='wow': st(np.hypot(mx/1.0,mz/1.2)<1,'maroon',2.2)
        elif expr=='sad': st((np.abs(mz-.3+.30*mx*mx*.5)<.36)&(np.abs(mx)<1.6),'maroon',2.4)
        else: st((np.abs(mz-.16*mx*mx)<.36)&(np.abs(mx)<1.9),'maroon',2.3)
        st((np.hypot(mx/.55,(z-36.0)/.42)<1),'skin',3.9)
        return r,t
    return m
def strands(rname,sway=0.,ring=53.5,n=26,shine=1.7):
    def m(P,g,N):
        x,f,z=P;az=np.arctan2(x,f+2.);k=S(az*n+.35*z*S(az*3+1)+.9*S(z*.21+az*4))+.5*S(az*n*2.3+z*.25)
        t=.36*k-np.where(k<-1.05,.75,0)+np.where(k>1.1,.45,0)-.15
        zz=ring+1.5*np.abs(S(az*9.5))+.7*S(az*23)
        bd=np.abs(z-zz)/(2.5+.8*S(az*14));t=t+np.where((bd<1),shine*(1.15-.6*bd)*(.75+.35*k),0);b2=np.abs(z-zz+15)<1.2*(S(az*17)>0);t=t+b2*.55
        return rn(x,rname),t
    return m
def zila_head(expr,hs=0.,lag=0.,pony=0.):
    """hs: side sway of hair, lag: hair trailing backwards"""
    hm=strands('hair');sk=face_mat(expr)
    skull=smin(3.,ell((0,0,HZ),(13.9,13.2,12.6)),ell((0,1.4,38.2),(12.0,11.2,8.6)))
    cap_=ell((0,-1.1,46.0),(16.0,15.4,15.0))
    def fringe(P):   # wispy bangs with a soft centre
        az=np.arctan2(P[0],P[1]+1e-6);k=np.abs(np.mod(az/.27+.5,1)-.5)*2;zf=45.4+2.3*k-1.5*np.clip(np.abs(az)-.55,0,1)*3+.6*S(az*7+1)
        side=np.abs(az)-1.24+.012*(P[2]-40);win=np.maximum(np.maximum((P[2]-zf)*.55,side*9),-P[1]+1.0)
        return np.maximum(cap_(P),-win)
    def tress(pts,r0,r1):
        fs=[];n=len(pts)-1
        for i in range(n):
            a=r0+(r1-r0)*(i/n)**1.3;b=r0+(r1-r0)*((i+1)/n)**1.3;fs.append(cap(pts[i],pts[i+1],a,b))
        return lambda P:np.min([q(P) for q in fs],0)
    def sw(z): u=(44-z)/30;return hs*u*u*6
    def lg(z): u=(44-z)/30;return -lag*max(0,u)**1.4*6
    pr=[(skull,sk,1),(fringe,hm,2)]
    back=[]
    for i,(x0,zb,r0,ph)in enumerate(((-12.,19,5.0,0),(-8.4,15.5,5.2,1.5),(-4.2,13.5,5.2,3),(0,12.8,5.4,2.2),(4.2,13.5,5.2,4),(8.4,15.5,5.2,5.3),(12.,19,5.0,.7))):
        pts=[];
        for j in range(9):
            u=j/8;z=47-(47-zb)*u;wv=(1.9*S(u*8.5+ph)+.9*np.sign(x0)*u)*u;pts.append((x0*(1+.16*S(u*pi*.9))+wv+sw(z),-6.6-1.8*S(u*pi)-(2.2 if abs(x0)<4 else 0)*(1-u*.4)+lg(z),z))
        back.append((tress(pts,r0,.7),hm,3))
    for s in(-1,1):
        pts=[(s*(13.0+1.1*S(u*3.6)+.9*S(u*6+s)*u)+sw(45-25*u),-.6+2.2*u+lg(45-25*u)*.5,45-24.5*u) for u in np.linspace(0,1,8)];back.append((tress(pts,2.6,.5),hm,4+s))
        pts=[(s*(14.0+2.2*S(u*3.0)+1.3*S(u*8.5)*u)+sw(46-28*u),-2.5+lg(46-28*u)*.8,46-29*u) for u in np.linspace(0,1,9)];back.append((tress(pts,3.6,.6),hm,8+s))
        pts=[(s*(15.0+3.0*S(u*2.6)+1.5*S(u*9+1)*u)+sw(44-30*u),-5.5+lg(44-30*u),44-27*u) for u in np.linspace(0,1,9)];back.append((tress(pts,3.0,.5),hm,14+s))
        pr.append((ell((s*13.6,1.2,38.6),(1.9,2.2,2.9)),('skin',.3),12))
        # cherry-blossom clips
        aa=s*.98;ca,sa=C(aa),S(aa);R1=15.6;cx,cf,cz=sa*R1,ca*R1-1,52.2
        for a in range(5): th=a*2*pi/5+pi/2;u,v=2.5*C(th),2.45*S(th);pr.append((ell((cx+ca*u,cf-sa*u,cz+v),(1.85,1.5,1.85)),('pink',.9+.35*S(th)),20+a,1.))
        pr.append((ell((cx+sa*1.1,cf+ca*1.1,cz),(1.1,1.1,1.1)),('gold',.8),26,1.))
        for d in(-1,1): pr.append((cap((cx+ca*d*.6,cf-sa*d*.6,cz-2.5),(cx+ca*d*2.0+s*.4,cf-sa*d*2.0,cz-7.2),.7,1.0),('pink',.1+.3*d),27+d))
    pr.append((tress([(0,0,60),(-1.2,1,63.2),(1.6,2.5,64.6),(3.6,3.4,63.2)],1.15,.35),hm,2))
    return pr+back
def febri_head(expr,hs=0.,lag=0.):
    hm=strands('fhair',ring=53.5,n=15,shine=1.5);sk=face_mat(expr,boy=True,blush=1)
    skull=smin(3.,ell((0,0,HZ),(13.7,13.0,12.6)),ell((0,1.4,38.0),(12.3,11.3,8.9)));cap_=ell((0,-1.4,46.4),(15.7,15.3,14.6))
    def hair(P):
        az=np.arctan2(P[0],P[1]+1e-6);k=np.abs(np.mod((az-.12)/.42+.5,1)-.5)*2;zf=45.6+3.4*k-1.6*(np.abs(az)>.75);el=np.arctan2(P[2]-46,np.hypot(P[0],P[1]))
        sp=1.3*np.abs(S(az*6.5+1.2*S(el*3)))*np.clip(np.cos(el*1.1),0,1)+.8*np.abs(S(az*3+el*6))
        win=np.maximum(np.maximum((P[2]-zf)*.5,(np.abs(az)-1.22)*9),-P[1]+1.0);low=-(P[2]-(36.5+1.5*np.abs(S(az*8))))*.7
        return np.maximum(np.maximum(cap_(P)-sp,-win),low)*.72
    pr=[(skull,sk,1),(hair,hm,2)]
    for s in(-1,1): pr.append((ell((s*13.6,.6,38.4),(2.,2.4,3.1)),('skin',.4),12))
    for a,b in(((-3,2,59),(-8.5,4,63.5)),((1,1,60),(-1.5,3,65)),((4,1,60),(7.5,2,64.5)),((9,0,57),(14,0,60)),((-10,0,56),(-15.5,-1,58.5)),((-12,-4,48),(-17,-5,47)),((12,-4,48),(17,-5,47.5)),((0,-10,54),(1,-16,56)),((-11,-5,42),(-15,-6,39.5)),((11,-5,42),(15,-6,39.8)),((-6,-10,40),(-8,-13,36)),((5,-10,40),(7,-13,36)),((0,-11,40),(0,-14,35.6))): pr.append((cap(a,b,3.2,.3),hm,2))
    return pr
# ---------------------------------------------------------------- bodies
def limb(a,b,c,r0,r1): f=cap(a,b,r0,(r0+r1)/2);g=cap(b,c,(r0+r1)/2,r1);return lambda P:np.minimum(f(P),g(P))
def fabric(rname,pat=None,d=0,c2='white'):
    def m(P,g,N):
        x,f,z=P;r=rn(x,rname);t=np.zeros(x.shape)+d;az=np.arctan2(x,f);a=az*8
        if pat=='pleat': t+=.55*S(az*13)-.6*(S(az*13)<-.85)
        if pat=='star': q=np.abs(np.mod(a+(np.floor(z/4)%2)*2,4)-2)+np.abs(np.mod(z,4)-2)<1.05;r=np.where(q,R(c2),r);t=np.where(q,t+.9,t)
        if pat=='dot': q=np.hypot(np.mod(a+(np.floor(z/3.4)%2)*1.7,3.4)-1.7,np.mod(z,3.4)-1.7)<.62;r=np.where(q,R(c2),r);t=np.where(q,t+.9,t)
        if pat=='flower': a2=np.mod(a+(np.floor(z/5)%2)*2.5,5)-2.5;z2=np.mod(z,5)-2.5;dd=np.hypot(a2,z2);q=dd<1.1+.45*C(np.arctan2(z2,a2)*5);r=np.where(q,R(c2),r);t=np.where(q,t+.8,t);q=dd<.5;r=np.where(q,R('gold'),r)
        if pat=='knit': t+=.35*S(z*3.1)*1+.25*S(az*26)
        if pat=='kawung':
            u=np.mod(a,4.4)-2.2;v=np.mod(z,4.4)-2.2;q=np.zeros(x.shape,bool)
            for c in(1,-1): p=(u+v*c)/1.414;k=(u-v*c)/1.414;q|=np.hypot((np.abs(p)-1.25)/1.15,k/.62)<1
            r=np.where(q,R(c2),r);t=np.where(q,t+.7,t)
        if pat=='parang': q=np.mod(a*.8+z+.9*S(z*1.6-a),4.2);e=q<1.5;r=np.where(e,R(c2),r);t=np.where(e,t+.5,t-.2);e=np.hypot(q-2.9,np.mod(z-a,2.6)-1.3)<.5;r=np.where(e,R('gold'),r);t=np.where(e,t+.8,t)
        if pat=='plaid': q=(np.mod(z,5)<.8)|(np.mod(a,4)<.6);t+=np.where(q,.8,0)
        return r,t
    return m
OUT={'pink':dict(main='pink',pat='star',trim='white',sleeve='long',skirt=(11.3,13.0),under='pink',sock='stripe',shoe='rose',bow='maroon',c2='white'),
 'maroon':dict(d=-.9,main='maroon',pat='pleat',trim='white',sleeve='puff',skirt=(12.6,11.4),sock='white',shoe='maroon',bow='gold',c2='white'),
 'blue':dict(main='blue',pat='flower',trim='white',sleeve='puff',skirt=(12.8,10.6),sock='white',shoe='cream',bow='navy',c2='white'),
 'cream':dict(main='cream',pat='knit',trim='rose',sleeve='long',skirt=(12.0,11.4),sock='brown',shoe='walnut',bow='rose',c2='rose',skirtcol='terra',skirtpat='plaid'),
 'brown':dict(d=.2,main='terra',pat='flower',trim='cream',sleeve='puff',skirt=(10.6,7.6),sock='none',shoe='rose',bow='cream',c2='cream'),
 'black':dict(d=-.1,main='black',pat='dot',trim='white',sleeve='puff',skirt=(12.6,10.8),sock='white',shoe='black',bow='rose',c2='lilac'),
 'white':dict(d=.2,main='white',pat='flower',trim='pink',sleeve='puff',skirt=(13.0,9.8),sock='white',shoe='rose',bow='pink',c2='pink'),
 'casual':dict(d=.2,main='pink',pat=None,trim='white',sleeve='puff',skirt=(8.9,15.4),sock='white',shoe='white',bow='rose',c2='white',skirtcol='blue',skirtpat='knit')}
def zila(outfit='maroon',pose='idle',p=0.,expr='open',head=True):
    o=OUT[outfit];A=.0;lift=[0,0];bob=0;hs=0;lag=0;arm=[0,0];hip=0;kneel=False;sit=False
    if pose=='walk':
        A=.62*S(p);lift=[max(0,C(p))*2.3,max(0,-C(p))*2.3];bob=.9*abs(C(p))-.2;hs=.32*S(p+.6);lag=.45+.12*C(2*p);arm=[-.75*S(p),.75*S(p)]
    if pose=='idle': bob=.35*S(p);hs=.06*S(p-.8);arm=[.05*S(p),.05*S(p)]
    if pose=='sit': sit=True;hip=-3.
    if pose=='kneel': kneel=True;hip=-9.5
    b=bob+hip;pr=[];tr=o['trim'];main=fabric(o['main'],o['pat'] if o['pat']!='pleat' else None,o.get('d',0),o['c2']);skm=fabric(o.get('skirtcol',o['main']),o.get('skirtpat','pleat' if o['pat']=='pleat' else o['pat']),o.get('d',0),o['c2'])
    def sh(pf):  # shift z
        return lambda P:pf((P[0],P[1],P[2]-b))
    if head:
        nod=0
        for q in zila_head(expr,hs,lag): pr.append((sh(q[0]),(lambda m:(lambda P,g,N:m((P[0],P[1],P[2]-b),g,N)))(q[1]) if callable(q[1]) else q[1])+tuple(q[2:]))
    pr+=[(sh(cap((0,0,27),(0,.3,32),2.6)),('skin',.7),30),(sh(smin(2.,cap((0,0,20.5),(0,0,26),5.0,4.9),cap((-4.,0,26.8),(4.,0,26.8),2.9))),(lambda m:lambda P,g,N:m((P[0],P[1],P[2]-b),g,N))(main),31)]
    R0,zb=o['skirt'];sl=.5 if pose=='walk' else 0
    if not sit and not kneel:
        def skirt(P):
            z=P[2]-b;u=np.clip((z-zb)/(22.5-zb),0,1);az=np.arctan2(P[0],P[1]);fl=.55*C(az*12)*(1-u)+(.5*S(az*3+p)*(1-u) if pose=='walk' else 0)
            rad=5.0+(R0-5.0)*(1-u)**.85+fl;k=np.hypot(P[0],(P[1]-sl*(1-u)*2*0)*1.12);return np.maximum((k-rad)*.72,np.abs(z-(22.5+zb)/2)-(22.5-zb)/2)
        def hem(P):
            z=P[2]-b;az=np.arctan2(P[0],P[1]);rad=R0+.5+.75*C(az*18)*.5+.55*C(az*12);k=np.hypot(P[0],P[1]*1.12);return np.maximum(np.maximum((k-rad)*.7,np.abs(z-zb+.2)-1.05),-(k-R0+3)*.7)
        pr+=[(skirt,(lambda m:lambda P,g,N:m((P[0],P[1],P[2]-b),g,N))(skm),32),(hem,(tr,0),33)]
    elif sit:
        pr+=[(sh(smin(3,ell((0,1.5,18),(9,7.5,5.)),box((0,6.5,17.2),(8.3,6.5,3.1),2.6))),(lambda m:lambda P,g,N:m((P[0],P[1],P[2]-b),g,N))(skm),32),(sh(box((0,12.6,16.4),(8.6,1.2,2.7),1.1)),(tr,0),33)]
    else: pr+=[(sh(smin(3,ell((0,0,16.5),(10.5,9.5,7.2)),ell((0,4,14.2),(11.3,9.3,4.2)))),(lambda m:lambda P,g,N:m((P[0],P[1],P[2]-b),g,N))(skm),32),(sh(lambda P:torus((0,3.0,11.8),10.3,1.3,2,(1,.95,1))(P)),(tr,0),33)]
    # collar + bow + buttons
    for s in(-1,1): pr.append((sh(ell((s*2.9,2.6,28.6),(3.3,2.9,1.25))),(tr,.3),34));pr.append((sh(ell((s*1.9,5.6,26.9),(1.75,1.0,1.3))),(o['bow'],.5),35,1))
    pr.append((sh(ell((0,5.9,26.9),(.8,.8,.9))),(o['bow'],1),36,1));pr+=[(sh(ell((0,5.3,z),(.55,.5,.55))),('gold',1),37) for z in(24,21.8)]
    def sockm(P,g,N):
        z=P[2];r=rn(z,'skin');t=np.zeros(z.shape)+.55;k=o['sock']
        if k=='white': r=np.where(z<6.3,R('white'),r);t=np.where(np.abs(z-6)<.5,-.9,t)
        if k=='brown': r=rn(z,'rose');t=t-.6
        if k=='kain': r=rn(z,o.get('skirtcol',o['main']));t=t-.35  # a long skirt keeps covering the legs when sitting
        if k=='stripe': r=np.where(np.mod(z,3.2)<1.6,R('white'),R('pink'))
        return r,t
    for i,s in enumerate((-1,1)):
        x=s*3.7;a=A*(1 if i==0 else -1);L=13.+b*.3
        if sit: hipP=(x,2,17+b);kn=(x,12.5,16.5+b);an=(x,13.6+.0*s,5.2+b*.5);toe=(x,15.2,4.0+b*.5)
        elif kneel: hipP=(x,0,4.5);kn=(x*1.15,9,3.0);an=(x*1.3,-4,2.4);toe=(x*1.35,-8,2.2)
        else:
            hipP=(x,0,14+b);ff=S(a);an=(x,12*ff,2.7+lift[i]+max(0,-ff)*2.6);kn=(x,6.2*ff+1.0*lift[i],8.6+lift[i]*.5);toe=(x+s*.35,an[1]+1.6,an[2]-.6)
        pr.append((limb(hipP,kn,an,2.95,2.2),sockm,40+i)) if o['sock']!='kain' or not sit else pr.append((limb(hipP,kn,an,3.9,3.5),sockm,40))
        pr.append((smin(1.2,ell((toe[0],toe[1]-.3,toe[2]),(3.0,4.3,2.25)),ell((an[0],an[1]-.8,an[2]+.3),(2.6,2.6,2.3))),(lambda an:lambda P,g,N:(np.where((P[2]>an[2]+.5)&(P[1]<an[1]+2.2)&(P[1]>an[1]-1.4),R('skin') if o['sock']=='none' else R(o.get('skirtcol',o['main'])) if o['sock']=='kain' else R('white') if o['sock']!='stripe' else R('pink'),R(o['shoe'])),.2+0*P[0]))(an),42+i,1.2))
        ar=arm[i];shd=(s*6.1,0,26.3+b)
        if sit: el=(s*8.6,3.5,20.5+b);hd=(s*4.6,9.0,20.2+b)
        elif kneel and p>0 and s==1: el=(s*9.5,6.5,23+b);hd=(s*8.2,13.5,20.5+b+1.2*S(p))
        elif kneel: el=(s*8.6,3.5,20+b);hd=(s*3.8,8.8,17.8+b)
        else: el=(s*(8.9),5.2*ar*.55-.4,20.8+b);hd=(s*(9.9-.6*abs(ar)),8.6*ar+1.0*abs(ar)+.6,16.2+b+1.6*abs(ar))
        if o['sleeve']=='long': pr.append((limb(shd,el,hd,2.9,2.7),main,50+i));d=np.array(hd)-np.array(el);d=d/np.linalg.norm(d);w_=np.array(hd);pr.append((cap(tuple(w_-d*.6),tuple(w_+d*.5),3.0),(tr,.1),52+i));hd2=tuple(w_+d*2.0)
        else: pr.append((ell((s*6.9,0,26.2+b),(3.7,3.9,3.5)),main,50+i));pr.append((limb(shd,el,hd,2.1,1.85),('skin',.6),54+i));hd2=hd
        pr.append((ell(hd2,(2.15,2.15,2.35)),('skin',.75),54+i))
        if o['sleeve']=='puff': pr.append((torus((s*7.9,0,23.6+b),2.35,.75,2),(tr,.1),56+i))
    return pr
def febri(pose='idle',p=0.,expr='open'):
    U=3.2;A=0;lift=[0,0];bob=0;arm=[0,0];hip=0;sit=False
    if pose=='walk': A=.58*S(p);lift=[max(0,C(p))*2.2,max(0,-C(p))*2.2];bob=.9*abs(C(p))-.2;arm=[-.7*S(p),.7*S(p)]
    if pose=='idle': bob=.35*S(p)
    if pose=='sit': sit=True;hip=-6.5
    if pose=='cross': sit=True;hip=-12.
    b=bob+hip+U;sh=lambda pf:(lambda P:pf((P[0],P[1],P[2]-b)));pr=[];mm=lambda m:(lambda P,g,N:m((P[0],P[1],P[2]-b),g,N)) if callable(m) else m
    for q in febri_head(expr): pr.append((sh(q[0]),mm(q[1]))+tuple(q[2:]))
    pr+=[(sh(cap((0,0,26),(0,.3,32),3.0)),('skin',0.),30),(sh(smin(2,cap((0,.9,18.5),(0,.9,25.5),4.9,4.9),cap((-4,.5,26),(4,.5,26),3.))),('blue',-.2),31)]
    def jac(P):
        z=P[2];k=smin(2.5,cap((0,0,16.5),(0,0,25.6),6.6,6.1),cap((-5.2,0,26.4),(5.2,0,26.4),3.6))(P);return np.maximum(np.maximum(k,14.2-z),-np.maximum(np.abs(P[0])-2.5-.06*(28-z),-P[1]+2.))
    def jm(P,g,N): x,f,z=P;az=np.arctan2(x,f);t=.25*S(z*1.1+az*3)+np.where(np.abs(z-16)<.3,-1.1,0)-np.where(np.abs(np.abs(x)-4.)<.3,.5,0)*(f>0);return rn(x,'cream'),t
    pr+=[(sh(jac),mm(jm),32)]
    for s in(-1,1): pr.append((sh(ell((s*3.2,2.4,28.2),(2.9,3.1,1.3))),('cream',.5),33))
    # crossbody strap + bag
    def strap(P): d=np.abs((P[0]*.64+(P[2]-22.5)*.77))-.85;k=smin(2.5,cap((0,0,15),(0,0,25.6),7.1,6.6),cap((-5,0,26.4),(5,0,26.4),4.1))(P);return np.maximum(np.maximum(d,k),-k-1.3)
    pr+=[(sh(strap),('walnut',.3),34),(sh(box((8.2,2.6,15.6),(3.9,2.2,3.6),1.2)),('terra',-.3),35,1),(sh(box((8.2,3.4,17.2),(4.1,2.2,2.),1.)),('terra',.3),36,1),(sh(ell((8.2,5.9,15.8),(.8,.6,.8))),('gold',1),37)]
    for i,s in enumerate((-1,1)):
        x=s*3.6;a=A*(1 if i==0 else -1)
        if pose=='cross': hp=(x,1,17+b);kn=(s*11.,9.5,4.);an=(s*1.5,12.5-2*s,2.6);toe=(-s*1.8,13-2*s,2.5)
        elif sit: hp=(x,2,16.5+b);kn=(x,12.5,16+b);an=(x,13.5,4.5);toe=(x,15,2.6)
        else: ff=S(a);hp=(x,0,15+b);an=(x,13*ff,3.2+lift[i]+max(0,-ff)*2.6);kn=(x,7*ff+lift[i],9.5+lift[i]*.5);toe=(x+s*.3,an[1]+1.6,an[2]-.9)
        pr.append((limb(hp,kn,an,3.7,3.05),lambda P,g,N:(rn(P[0],'navy'),.3*S(P[2]*1.7)),40+i))
        pr.append((smin(1.2,ell((toe[0],toe[1]-.2,toe[2]),(3.3,4.8,2.5)),ell((an[0],an[1]-1,an[2]-.2),(2.9,2.8,2.5))),lambda P,g,N:(np.where(P[2]<1.3,R('metal'),R('white')),0*P[0]),42+i,1))
        ar=arm[i];shd=(s*7.,0,26.1+b)
        if sit: el=(s*9.6,3.2,19.5+b);hd=(s*6.6,8.6,17.6+b)
        elif pose=='wave' and s==1: el=(s*11.5,1,26+b);hd=(s*(13.5+1.3*S(p)),2,33.5+b)
        else: el=(s*9.9,5*ar*.55-.4,20.2+b);hd=(s*(10.6-.5*abs(ar)),8.6*ar+.8,15.2+b+1.5*abs(ar))
        pr.append((limb(shd,el,hd,3.3,2.9),mm(jm) if False else ('cream',0),50+i));d=np.array(hd)-np.array(el);d/=np.linalg.norm(d);w_=np.array(hd);pr.append((cap(tuple(w_-d*.9),tuple(w_+d*.2),3.25),('cream',.5),52+i));pr.append((ell(tuple(w_+d*2.1),(2.35,2.35,2.5)),('skin',.7),54+i))
    return pr
# ---------------------------------------------------------------- Oyen the tuxedo cat
def cat(pose='sit',p=0.,eyes='open'):
    pr=[]
    def tux(P,g,N):   # white blaze, muzzle
        x,f,z=P;r=rn(x,'black');t=.35+.35*S(z*2.3+x*1.3)*S(f*2.);return r,t
    def headm(hx,hf,hz):
        def m(P,g,N):
            x,f,z=P[0]-hx,P[1]-hf,P[2]-hz;r=rn(x,'black');t=np.full(x.shape,.3);fr=f>0;base=1.0+5.1*np.clip((N*LG[:,None]).sum(0)*.66+.34,0,1)
            w=fr&((np.hypot(x/3.4,(z+2.6)/2.5)<1)|(np.abs(x)<1.25-(z)*.22)&(z<4));r=np.where(w,R('white'),r);t=np.where(w,.2,t)
            for s in(-1,1):
                ex,ez=(x-s*3.0),z-.1
                if eyes=='open':
                    q=fr&(np.hypot(ex/1.55,ez/1.75)<1);r=np.where(q,R('gold'),r);t=np.where(q,4.7-.5*(ez>.6)-base,t);q=fr&(np.hypot(ex/.85,ez/1.5)<1);r=np.where(q,R('ink'),r);t=np.where(q,.3-base,t);q=fr&(np.hypot(ex+.45,ez-.7)<.55);r=np.where(q,R('white'),r);t=np.where(q,7-base,t)
                else: q=fr&(np.abs(ez-.6+.35*ex*ex)<.48)&(np.abs(ex)<1.7);r=np.where(q,R('white'),r);t=np.where(q,3.2-base,t)
            q=fr&(np.hypot(x/.95,(z+1.7)/.65)<1);r=np.where(q,R('pink'),r);t=np.where(q,4.2-base,t);q=fr&(np.abs(z+2.9-.3*np.abs(np.abs(x)-.9))<.28)&(np.abs(x)<1.8);r=np.where(q,R('hair'),r);t=np.where(q,2-base,t)
            return r,t
        return m
    def head(hx,hf,hz):
        q=[(smin(1.2,ell((hx,hf,hz),(6.5,5.6,5.5)),ell((hx,hf+4,hz-2.1),(3.1,2.,2.0))),headm(hx,hf,hz),1)]
        for s in(-1,1): q+=[(cap((hx+s*3.9,hf-.5,hz+3.6),(hx+s*5.1,hf-.6,hz+8.0),2.3,.35),('black',.4),2),(cap((hx+s*3.9,hf+.9,hz+3.9),(hx+s*4.9,hf+.5,hz+7.0),1.35,.2),('pink',-.2),3)]
        q.append((torus((hx,hf-1.6,hz-4.9),3.6,.75,2),('maroon',.5),4));q.append((ell((hx,hf+2.5,hz-5.4),(1.1,1.1,1.1)),('gold',1),5,1));return q
    white=('white',-.1)
    if pose=='sit':
        pr+=head(0,3.5,15.5+.25*S(p));pr+=[(smin(2.5,ell((0,-2,6.2),(6.6,6.8,6.4)),ell((0,1.5,9.5),(4.6,4.4,5.5))),lambda P,g,N:(np.where((P[1]>3.2)&(np.abs(P[0])<2.9)&(P[2]>4),R('white'),R('black')),np.where((P[1]>3.2)&(np.abs(P[0])<2.9)&(P[2]>4),0,.3)+.3*S(P[2]*2)),6)]
        for s in(-1,1): pr+=[(cap((s*2.3,3.6,8),(s*2.3,4.8,1.6),1.9,1.6),('black',.3),7),(ell((s*2.4,5.6,1.4),(1.9,2.3,1.4)),white,8),(ell((s*5.8,1.5,2.),(2.3,4,2.)),('black',.2),9)]
        a=.5*S(p);pts=[(4,-7,2),(8.5,-7.5,2.3),(11.5,-4.5,2.6+a),(12.2,-.5,4.2+2*a)]
    elif pose=='walk':
        pr+=head(0,10.5,12.5+.4*C(2*p));pr+=[(smin(2,ell((0,3.5,8.6),(4.9,5.6,4.5)),ell((0,-5,8.4),(5.1,5.9,4.7))),lambda P,g,N:(np.where(P[2]<6.2,R('white'),R('black')),np.where(P[2]<6.2,-.3,.3)+.3*S(P[1]*1.8)),6)]
        for i,(x,f0,ph)in enumerate(((-2.6,6,0),(2.6,6,pi),(-2.8,-7,pi*.5+pi),(2.8,-7,pi*.5))):
            q=S(p+ph)*3.2;l=max(0,C(p+ph))*1.3;pr+=[(cap((x,f0,7),(x,f0+q,2.+l),1.9,1.35),('black',.3),7+i),(ell((x,f0+q+.6,1.3+l),(1.6,2.0,1.2)),white,12+i)]
        a=S(p);pts=[(0,-10,9.5),(1*a,-13.5,13),(2*a,-14.5,17.5),(3.2*a,-12.5,21)]
    elif pose=='sleep':
        br=.25*S(p);pr+=[(ell((0,0,4.4),(10.2,8.6,4.9+br)),lambda P,g,N:(rn(P[0],'black'),0.35+.35*S(np.arctan2(P[0],P[1])*14)),6)];h=head(-5.,5.2,5.2)[:-2];pr+=h;pr+=[(ell((-1.2,8.,1.9),(2.6,1.7,1.5)),white,8),(ell((2.2,8.,1.8),(2.4,1.7,1.4)),white,9)]
        pts=[(9,-1,3),(10.5,4,3),(7.5,8,2.8),(3.,9.4,2.6)]
    elif pose=='loaf': pr+=[(ell((0,-1,5),(6.7,9.2,5.3)),('black',.3),6)]+head(0,7,9.5+.2*S(p))+[(ell((s*2.2,8.5,1.4),(1.8,1.6,1.3)),white,8) for s in(-1,1)];pts=[(5,-8,2),(8,-4,2),(8.5,1,2),(7.5,5,2)]
    for i in range(3): pr.append((cap(pts[i],pts[i+1],2.0-.15*i,1.85-.15*i),('black',.3) if i<2 else (lambda P,g,N:(rn(P[0],'black'),0.3+0*P[0])),20))
    pr.append((ell(pts[3],(1.75,1.75,1.75)),white,21))
    return pr
if __name__=='__main__':
    from PIL import Image
    import time;t0=time.time()
    L=[(zila('maroon','idle',0,'open'),0),(zila('maroon','walk',1.57),pi/4),(zila('pink','walk',1.57,'open'),pi/2),(zila('blue','idle',0,'happy'),pi),(zila('cream','idle',0,'sad'),0),(febri('wave',0,'happy'),0),(zila('cream','sit',0,'open'),-pi/4),(zila('pink','kneel',1.,'happy'),pi/2)]
    o=Image.new('RGB',(4*56*2*3,2*78*2*3),(128,92,84))
    for i,(p,y) in enumerate(L):
        a,t,N,M=render(p,y);c=colorize(a,t,M);im=Image.fromarray(np.dstack([c,M*255]).astype(np.uint8)).resize((336,468),0);o.paste(im,((i%4)*336,(i//4)*468),im)
    o.save('../out/actors.png')
    O=Image.new('RGB',(3*320,300),(70,44,62))
    for i,(p,y) in enumerate([(zila('maroon','idle',0,'open'),.42),(zila('pink','idle',0,'happy'),.42),(febri('idle',0,'open'),-.42)]):
        a,t,N,M=render(p,y,w=60,h=52,foot=-18,k=5);c=colorize(a,t,M);im=Image.fromarray(np.dstack([c,M*255]).astype(np.uint8));O.paste(im,(i*320+10,20),im)
    O.save('../out/port.png')
