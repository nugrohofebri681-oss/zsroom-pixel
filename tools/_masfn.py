# mosque pieces shared by the courtyard and the prayer hall
def bintang8(X,Y,s,cx=0,cy=0):
    """eight-pointed star lattice, returns (star, edge, inner)"""
    a=np.mod(X-cx,s)-s/2;b=np.mod(Y-cy,s)-s/2;r=np.maximum(np.abs(a),np.abs(b));q=(np.abs(a)+np.abs(b))*.7071;d=np.minimum(r,q);e=s*.30;return d<e,(d>=e)&(d<e+1.3),d<e*.55
def marmer(X,Y,lx,lv,w,h,w3=None):
    s=56;st,ed,inn=bintang8(X,Y,s);j=(X%28==0)|(Y%28==0);t=-.9+.5*(vn(X*.02,Y*.03,5)-.5)+.22*(h2(X,Y,8)-.5)+.35*(h2(X//28,Y//28,4)-.5);ve=np.abs(vn(X*.03+2*vn(X*.05,Y*.06,3),Y*.05,24)-.5)<.012
    r=np.where(ed,R('teal'),R('white'));r=np.where(inn,R('cream'),r);t=np.where(st,t-.55,t);t=np.where(inn,t+.45,t);t=t-np.where(j&~st,.55,0)-np.where(ed,.1,0)-np.where(ve&~st,.4,0);return r,t,0
def kubah(xc,zb,r,h,Y,rn='teal',em=.34,drum=0,n=9,tip=1.):
    """onion dome: ribs, diamond scales, gold collar and crescent"""
    def pr(z): return np.where(z<.34,1.+.09*S(np.clip(z/.34,0,1)*pi),np.clip(1-((z-.34)/.66)**1.9,0,1)**.62)*np.where(z>.90,1-.5*(z-.90)/.1,1)
    def f(X,V):
        z=(Y-V-zb)/h;u=(X-xc)/r;p=pr(z);q=np.abs(u)/np.maximum(p,.01);a=np.arcsin(np.clip(u/np.maximum(p,.01),-1,1));A=a*n/pi*2;B=z*h/(r*.16);d=np.abs(np.mod(A+B,2)-1)+np.abs(np.mod(A-B,2)-1);rib=np.abs(np.mod(a*n/pi+.5,1)-.5)<.05
        t=3.5-1.35*u+.55*(.5-z)+.38*(d-1)*1.2-np.where(d<.34,.8,0);col=z<.07;rr=np.where(col|rib&(z<.97),R('gold'),R(rn));t=np.where(rib,t+.5,t);t=np.where(col,3.9-1.2*u+.6*S(X*2.2),t)
        return (q<1)&(z>0)&(z<1),rr,t,em*(1.0-.75*np.clip(z,0,1))*(.75+.25*np.cos(u*2)),(u*.85,.55,.35+.3*z)
    g.obj();g.paint(xc-r*1.15,xc+r*1.15,Y-zb-h-1,Y-zb,f,Y);g.obj(3);top=Y-zb-h;s=max(.55,r/70)*tip
    g.line((xc,top+3),(xc,top-15*s),1.5*s,'gold',5,Y+.1)
    for k,b in((3,3.1),(8,2.1),(11.6,1.3)): g.ball(xc,top-k*s,b*s,'gold',5,Y+.2)
    c=top-20*s;g.paint(xc-7*s,xc+7*s,c-7*s,c+7*s,lambda X,V:((np.hypot(X-xc,V-c)<5.4*s)&(np.hypot(X-xc-1.2*s,V-c+1.9*s)>4.2*s),'gold',6.2,.35),Y+.3)
def lengk(xc,w,h):
    """pointed horseshoe arch silhouette: f(X,z,e) with e = growth"""
    def sh(X,z,e):
        u=np.abs(X-xc);hw=w/2+e;sp=h-hw*1.15;return ((z<=sp)&(u<hw)|(z>sp)&(u<hw*np.clip(1-((z-sp)/(hw*1.15+e*.6))**1.75,0,1)**.62+.0))&(z>0)
    return sh
def jend(xc,w,h,Y,z0=0,fr='gold',em=.5,rn='gold',lat=5.,deep=True):
    """arched opening with a glowing lattice screen"""
    sh=lengk(xc,w,h);g.obj();g.paint(xc-w/2-5,xc+w/2+5,Y-z0-h-7,Y-z0,lambda X,V:(sh(X,Y-V-z0,3.4),'white',4.1+np.where(sh(X,Y-V-z0,2.2),-.9,.5),.12),Y+.3,n=(0,1,0));g.paint(xc-w/2-4,xc+w/2+4,Y-z0-h-6,Y-z0,lambda X,V:(sh(X,Y-V-z0,1.5),fr,4.2-np.where(sh(X,Y-V-z0,.7),1.,0),.15),Y+.35,n=(0,1,0))
    o=g.gr;g.obj(2);g.gr=WIN_
    def f(X,V):
        z=Y-V-z0;a=np.mod(X-xc+lat/2,lat)-lat/2;b=np.mod(z,lat)-lat/2;s8=np.minimum(np.maximum(np.abs(a),np.abs(b)),(np.abs(a)+np.abs(b))*.7071);L_=np.abs(s8-lat*.30)<.42;m=(np.abs(X-xc)<.6)|(np.abs(z-h*.5)<.6);r=np.where(L_|m,R('teal'),R(rn));return sh(X,z,0),r,np.where(L_|m,1.6,4.3+.9*(1-z/h)+.4*vn(X*.2,z*.2,3)),np.where(L_|m,.06,em*(1.1-.35*z/h))
    g.paint(xc-w/2,xc+w/2,Y-z0-h-3,Y-z0,f,Y+.5,n=(0,1,0));g.gr=o
def dind(rn='cream',d=.25,band=None,em=.3,fade=46.,cap_=None):
    """smooth plaster with fine courses; floodlit from the ground up once the lamps are on"""
    def f(X,V,lx,lv,w,h,w3=None):
        z=lv/K;t=d+.28*(vn(X*.02,V*.03,5)-.5)+.2*(h2(X,V,6)-.5)-np.where(lv%22==0,.28,0);r=full(X,rn);H=h/K
        if band: q=(z>H-band);b=np.mod(X/K,8)-4;c=np.abs(b)+np.abs(z-H+band/2)*1.1;r=np.where(q,np.where(c<3.1,R('gold'),R('teal')),r);t=np.where(q,np.where(c<3.1,.2,-.5)-np.where(np.abs(c-3.1)<.5,.9,0),t);e_=np.abs(z-H+band)<.6;r=np.where(e_,R('gold'),r)
        return r,t,em*(.30+.70*np.exp(-z/fade))
    return f
