"""Sea life and beach things: python3 sabangbenda.py ikan|istana|perahu|motors
ikan: cell 128x96, rows = species facing right (the engine mirrors by the second half), columns = 4 swimming frames"""
import sys,numpy as np
from PIL import Image
from core import *
import props
W,H,S=128,96,3
def grid(w,h):
    global W,H,yy,xx,x,y;W,H=w,h;yy,xx=np.mgrid[0:H*S,0:W*S];x=(xx+.5)/S-W/2;y=(yy+.5)/S-H/2
grid(128,96)
def seg(a,b,t,t2=None):
    a=np.array(a,float);b=np.array(b,float);d=b-a;u=np.clip(((x-a[0])*d[0]+(y-a[1])*d[1])/(d@d+1e-9),0,1);return np.hypot(x-a[0]-u*d[0],y-a[1]-u*d[1])<(t+((t2 if t2 is not None else t)-t)*u)
def el(cx,cy,a,b,r=0):
    c,s=np.cos(np.radians(r)),np.sin(np.radians(r));u=(x-cx)*c+(y-cy)*s;v=-(x-cx)*s+(y-cy)*c;return (u/a)**2+(v/b)**2<1
def pol(P):
    P=np.array(P,float);m=np.zeros(x.shape,bool);n=len(P)
    for i in range(n):
        a,b=P[i],P[i-1];c=((a[1]>y)!=(b[1]>y))&(x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1]+1e-9)+a[0]);m^=c
    return m
def kurva(f,g,x0,x1): return (x>x0)&(x<x1)&(y>f(x))&(y<g(x))
RC_=rampslab();nz=lambda a,b,s=3:vn(x*a,y*b,s)-.5
def cell(L,line='ink'):
    a=np.zeros((H*S,W*S));c=np.zeros((H*S,W*S,3))
    for m,r,t in L:
        q=np.clip(np.broadcast_to(t,m.shape),0,4);i=np.minimum((q/4*(T-1)).astype(int),T-1);col=unok(RC_[R(r),i]) if isinstance(r,str) else unok(RC_[r,i]);c[m]=col[m];a[m]=1
    n=a.reshape(H,S,W,S).sum((1,3));o=(c*a[...,None]).reshape(H,S,W,S,3).sum((1,3))/np.maximum(n,1)[...,None];m=n>S*S*.45;e=m&~(np.roll(m,1,0)&np.roll(m,-1,0)&np.roll(m,1,1)&np.roll(m,-1,1));o=np.where(e[...,None],o*.62+np.array([26,18,52])*.14,o);return np.dstack([o,m*255])
mata=lambda ex,ey,r=2.6:[(el(ex,ey,r,r),'white',4),(el(ex+.4,ey,r*.62,r*.62),'ink',.0),(el(ex+.9,ey-.9,r*.24,r*.24),'white',4)]
sisik=lambda a=.35,s=2.6:a*(np.sin((x+np.floor(y/s)%2*s*.9)*2*np.pi/(s*1.8))*.5+np.sin(y*2*np.pi/s)*.5)
def sh(cy,h,t=2.9): return t-1.5*(y-cy)/h*.8-.25*np.abs(x)/40
def badut(k):
    e=(1,.72,1,.8)[k];w=(0,1.5,0,-1.5)[k];b=el(4,0,26,15.5);ek=pol([(-18,-4),(-20,4),(-38*e-4,13+w),(-42*e-3,0+w),(-38*e-4,-13+w)]);sr=pol([(-8,-13),(-2,-22),(8,-20),(14,-22),(22,-13),(16,-9)])|pol([(-12,12),(-10,20),(-2,20),(4,14)]);pd=el(6,6,8,5,20+w*6)
    L=[(sr,'orange',2.4+.5*np.sin(x*1.1)),(ek,'orange',2.6+.6*np.sin(y*1.4)),(b,'orange',sh(0,15,3.)+sisik(.2))]
    for c,g,n in((17,5.,4),(-1,5.4,6),(-17,3.4,1)):
        m=np.abs(x-c-(4-(y/8)**2*1.5)*(.5 if c>10 else -.3))
        L+=[((m<g)&(b|(sr if c==-1 else False)),'ink',.4),((m<g-1.3)&(b|(sr if c==-1 else False)),'white',3.9-.05*y)]
    L+=[(pd,'orange',3.3+.5*np.sin((x+y)*1.2)),(pd&~el(5,5.4,6.6,3.8,20+w*6),'ink',.6),((ek)&(x<-37*e-1),'ink',.5),(seg((28,3),(25,5),.8),'maroon',1)];return L+mata(22,-4,3)
def dori(k):
    e=(1,.7,1,.78)[k];w=(0,1.6,0,-1.6)[k];b=el(2,0,31,17);ek=pol([(-26,-4),(-26,4),(-45*e-2,15+w),(-39*e-2,0+w),(-45*e-2,-15+w)]);sr=el(0,-3,27,20)&~b|el(-2,4,25,19)&~b
    q=el(4,-1,23,12)&~el(8,3,15,7)&~el(-6,-1,7,4.5)|seg((-12,-3),(-28,0),4,2)
    return [(sr,'blue',2.+.5*np.sin(x*1.3-y*.6)),(ek,'yellow',3.2+.4*np.sin(y*1.3)),(b,'blue',sh(0,17,3.1)+.3*nz(.3,.5)),(q&b,'navy',.7+.2*nz(.4,.4)),(pol([(8,3),(1,13+w),(14,10)]),'yellow',3.1),(seg((32,2),(29,4),.8),'navy',1)]+mata(23,-5,3)
def kepe(k):
    e=(1,.7,1,.78)[k];w=(0,1.2,0,-1.2)[k];b=el(-1,0,24,20)|pol([(14,-9),(36,1),(36,4),(14,10)]);ek=pol([(-22,-5),(-22,5),(-36*e-2,10+w),(-36*e-2,-10+w)]);sr=pol([(10,-16),(-8,-29),(-26,-14),(-26,0),(-26,14),(-8,29),(10,16)])
    L=[(sr,'yellow',3.+.5*np.sin(x*.9+np.abs(y)*.5)),(sr&~el(-3,0,24,24),'orange',2.4),(ek,'yellow',3.5),(ek&(x<-31*e-2),'white',4),(b,'white',sh(0,20,3.8))]
    L+=[(b&(np.abs((x+y*1.05*s-c)%8-4)<.9)&((y*s)<0)&(x<12),'navy',1.5) for s,c in((1,0),(-1,3))]
    return L+[(b&(np.abs(x-16-.02*y*y)<3.4),'ink',.5),(el(-16,-14,4.6,4),'ink',.5),(pol([(6,2),(-4,9+w),(6,10)]),'yellow',3.6)]+mata(17,-4,2.8)
def kakatua(k):
    e=(1,.72,1,.8)[k];w=(0,1.8,0,-1.8)[k];b=el(3,0,34,16.5)|el(20,1,18,14.5);ek=pol([(-28,-7),(-28,7),(-50*e,16+w),(-43*e,0+w),(-50*e,-16+w)]);sr=kurva(lambda X:-20+.006*X*X,lambda X:0*X-8,-24,22)|kurva(lambda X:0*X+8,lambda X:20-.01*X*X,-24,6)
    g=np.clip((x+30)/60,0,1);t=sh(0,17,3.)+sisik(.55,4.2)
    return [(sr,'pink',3.+.4*np.sin(x*.9)),(sr&((y<-16)|(y>16)),'blue',3.2),(ek,'teal',3.+.5*np.sin(y*1.1)),(ek&((y>10+w)|(y<-10+w)),'pink',3.1),(b,'teal',t),(b&(nz(.06,.1,5)+.35*(y/17)>.12),'mint',t+.3),(b&(x>18)&(np.abs(np.hypot(x-24,y+2)-10)<1.1),'pink',3.3),(b&(x>22)&(np.abs(y-4-.1*(x-22))<1),'pink',3.2),(el(36,4,3.4,3),'cream',3.7),(seg((38,4),(33,4.6),.6),'maroon',1),(pol([(10,2),(-3,8+w*1.6),(0,13+w),(12,8)]),'pink',3.3+.4*np.sin(x+y))]+mata(25,-5,2.8)
def bendera(k):
    e=(1,.72,1,.8)[k];w=(0,1.4,0,-1.4)[k];b=el(0,0,20,19)|pol([(12,-8),(33,1.5),(33,5),(12,10)]);ek=pol([(-18,-4),(-18,4),(-32*e-1,9+w),(-32*e-1,-9+w)]);up=pol([(12,-15),(4,-32),(-14,-41),(-44,-38+w*2),(-22,-32),(-12,-22),(-16,-8)]);dn=pol([(10,14),(-8,31),(-20,22),(-16,6)])
    al=b|up|dn;L=[(up,'white',3.8-.02*(x+20)),(dn,'white',3.4),(ek,'ink',.7),(ek&(x<-28*e-1),'white',4),(b,'white',sh(0,19,3.9)),(al&(np.abs(x-11-.015*y*y)<5),'ink',.5),(al&(np.abs(x+10-.006*y*y)<5.4)&(y>-34),'ink',.6),(b&(np.abs(x-1)<5.5),'yellow',3.5-.03*y),(pol([(22,-4),(30,0),(24,2)]),'orange',3.2),(pol([(4,2),(-5,9+w),(5,10)]),'yellow',3.)]
    return L+mata(16,-3,2.5)
def sersan(k):
    e=(1,.7,1,.78)[k];w=(0,1.5,0,-1.5)[k];b=el(2,0,23,14);ek=pol([(-18,-4),(-18,4),(-36*e-1,13+w),(-28*e-1,0+w),(-36*e-1,-13+w)]);sr=pol([(14,-11),(-4,-21),(-20,-17),(-17,-5)])|pol([(2,11),(-14,20),(-17,5)])
    L=[(sr,'metal',2.4),(ek,'metal',2.6+.4*np.sin(y)),(b,'sage',sh(0,14,3.7)),(b&(y<-4+nz(.2,.2)*3),'yellow',3.5-.04*y),(b&(y>7),'white',3.9)]
    return L+[(b&(np.abs(x-c-.02*y*y*(1 if c<0 else -1)*-.5)<1.9)&(y<9),'navy',.8) for c in(-15,-7.5,0,7.5,14)]+[(pol([(8,1),(-2,7+w),(7,8)]),'metal',3.1)]+mata(19,-3,2.7)
def lepu(k):
    w=(0,2,0,-2)[k];b=el(6,2,22,10.5)|el(22,1,9,8.5);ek=pol([(-14,-2),(-14,6),(-36,12+w),(-40,2+w),(-36,-9+w)]);L=[]
    for i,(a,l) in enumerate(((-150,33),(-135,36),(-120,37),(-106,36),(-92,34),(-78,30))): r=np.radians(a+w*(1+i*.3));p=(8-i*-2.2-6,-6);q_=(p[0]+np.cos(r)*l,p[1]+np.sin(r)*l);L+=[(seg(p,q_,1.9,.7),'cream',3.6),(seg(p,q_,1.9,.7)&(np.mod(np.hypot(x-p[0],y-p[1]),7)<3.2),'maroon',1.6)]
    for i,(a,l) in enumerate(((170,36),(152,39),(134,38),(116,34),(98,29))): r=np.radians(a+w*1.4);p=(12,6);q_=(p[0]+np.cos(r)*l,p[1]+np.sin(r)*l);f=pol([p,(q_[0],q_[1]),(p[0]+np.cos(r+.24)*l*.74,p[1]+np.sin(r+.24)*l*.74)]);L+=[(f,'rose',2.3+.5*np.sin(np.hypot(x-12,y-6)*.9)),(seg(p,q_,1.3,.5),'cream',3.5)]
    st=np.mod(x+1.4*np.sin(y*.6)+nz(.2,.3)*3,6)
    return L+[(ek,'cream',3.3+.4*np.sin(y*1.2)),(ek&(np.mod(x,6)<2),'maroon',2),(b,'cream',sh(2,11,3.5)),(b&(st<2.9),'maroon',1.5-.03*y),(seg((26,-6),(30,-14+w),.9,.5),'maroon',2),(seg((29,7),(33,12),.8,.4),'cream',3.4)]+mata(25,-2,2.6)
def penyu(k):
    w=np.sin(k*np.pi/2+.4);a=18*w;b=el(-4,0,31,17.5)&(y<11);sh_=b&(y<8+1.2*np.sin(x*.5))
    L=[(el(-34,7-a*.15,10,4.4,-18-a*.5),'sage',1.9),(el(10,12+a*.45,7,20,38+a),'sage',1.7),(el(-4,8,31,6),'cream',3.2-.05*y),(b,'leaf',sh(-4,18,2.3))]
    hx=np.zeros(x.shape,bool)
    for c in((-24,-3),(-10,-8),(6,-8),(20,-3),(-17,4),(-2,3),(13,4)): hx|=el(c[0],c[1],7.2,5.4)
    L+=[(sh_&~hx,'walnut',1.2),(sh_&hx,'oak',sh(-4,18,2.7)+.6*nz(.35,.5)+.3*np.sin(np.arctan2(y+2,x+4)*26)),(el(-4,9.6,32,2.2),'gold',2.9)]
    L+=[(el(34,-4,10.5,7.6,-8),'sage',3.-.07*y),((el(34,-4,10.5,7.6,-8))&(nz(.45,.5,8)>.08),'walnut',1.9),(seg((43,-1),(37,1),.7),'walnut',1),(seg((24,0),(30,-2),6,5),'sage',2.6),(el(16,10+a*.5,8.5,24,52+a*1.2)&(y>2),'sage',2.9-.02*y),(el(16,10+a*.5,8.5,24,52+a*1.2)&(y>2)&(nz(.3,.32,9)>.07),'walnut',1.8)]
    return L+mata(37,-6,2.3)
def pari(k):
    w=np.sin(k*np.pi/2)*5;u=(x-4)/40;tp=-11*(1-u*u)**1+(w*.9)*np.abs(u)**2;bt=10*(1-np.abs(u)**1.4)+w*np.abs(u)**2;b=(np.abs(u)<1)&(y>tp)&(y<bt)
    L=[(seg((-30,1),(-61,7-w*.6),2.2,.8),'sand',2.2),(seg((-44,4),(-56,6.2-w*.5),1.2,.6),'blue',3.2),(b,'sand',2.9-.07*y+.4*nz(.3,.4)),(b&(y>bt-2.4),'cream',3.6)]
    for c in((-22,-1),(-12,-5),(-9,3),(2,-7),(3,1),(14,-4),(13,4),(25,1),(-28,2),(24,-5),(32,0)): L+=[(el(c[0],c[1]+w*((c[0]-4)/40)**2,3,2)&b,'navy',1.6),(el(c[0],c[1]+w*((c[0]-4)/40)**2,2.1,1.3)&b,'blue',3.5)]
    return L+[(el(27,-9,4.4,3.2),'sand',3.3),(el(18,-10.5,4.2,3),'sand',3.)]+mata(28.5,-9.4,1.9)+mata(19,-11,1.7)
def gurita(k):
    w=(0,1,0,-1)[k];L=[]
    for i in range(7):
        x0=-15+i*5;dx=(i-3)*(5.2+w*1.3);p=(x0,10);m=(x0+dx*.6,22+w*1.5*(-1)**i);e=(x0+dx*1.25,31-abs(i-3)*2.2-w*2);e2=(e[0]+(5 if i>=3 else -5),e[1]-5);L+=[(seg(p,m,4.4,3.2)|seg(m,e,3.2,1.9)|seg(e,e2,1.9,.8),'rose',2.3+.25*(i%2)-.02*y),((seg(m,e,3.2,1.9))&(np.hypot(np.mod(x,3.4)-1.7,np.mod(y,3.4)-1.7)<1)&(x>m[0]),'cream',3.6)]
    b=el(-2,-12,19,20)|el(0,6,16,10);return L+[(b,'rose',3.2-.05*(y+10)-.02*x+.5*nz(.22,.22)),(b&(nz(.16,.16,12)>.17),'maroon',2.2),(el(-10,-24,5,3,-30),'pink',4),(seg((3,8),(9,7),.8),'maroon',1)]+mata(-4,2,4)+mata(11,1,3.6)
def teri(k):
    L=[]
    for i,(a,b) in enumerate(((-40,-18),(-14,-28),(14,-20),(40,-10),(-26,-2),(2,-6),(30,8),(-44,14),(-12,14),(14,22),(-30,30),(44,26))): w=(0,1,0,-1)[(k+i)%4];L+=[(pol([(a-6,b),(a-12,b-4+w),(a-12,b+4+w)]),'metal',2.6),(el(a,b,8,2.9),'metal',3.1-.3*(y-b)),(el(a,b-.9,7,1.3),'blue',3.),(el(a+5,b-.5,.9,.9),'ink',.2)]
    return L
def lumba(k):
    """the leap: four frames from nose-up to nose-down"""
    g=(-34,-10,14,38)[k];c,s=np.cos(np.radians(g)),np.sin(np.radians(g));global x,y;X,Y=x,y;x,y=X*c+Y*s,-X*s+Y*c;y=y-.0075*x*x+4
    try:
        b=el(4,0,34,10.5)|pol([(-22,-6),(-44,-2),(-44,2),(-22,7)]);o=[(pol([(-42,-3),(-56,-10),(-52,0),(-56,10),(-42,3)]),'metal',1.5),(pol([(-2,-9),(-14,-22),(-16,-7)]),'metal',1.5),(b,'metal',sh(0,11,2.2)),(b&(y>3.4),'cream',3.7),(seg((34,1),(47,3),3.4,1.9),'metal',2.1),(seg((36,3.6),(46,4.4),1.5,.9),'cream',3.5),(pol([(14,5),(4,19),(0,8)]),'metal',1.6)]+mata(29,-2,1.8)
    finally: x,y=X,Y
    return o
try: RAMPS_=RAMPS
except NameError: RAMPS_={}
IK=[badut,dori,kepe,kakatua,bendera,sersan,lepu,penyu,pari,gurita,teri,lumba]
o_=dict(lossless=True,quality=90,method=4,exact=True)
def datar(o,n):
    """flat normals that face the light a little"""
    a=o[...,3]/255.;hh=a.copy()
    for _ in range(6): hh=(hh+np.roll(hh,1,0)+np.roll(hh,-1,0)+np.roll(hh,1,1)+np.roll(hh,-1,1))/5
    gy,gx=np.gradient(hh);N=np.dstack([np.clip(128-gx*420,20,236),np.clip(196+gy*-300,90,250),0*a]);Image.fromarray(o.astype(np.uint8)).save('../site/art/'+n+'.webp',**o_);Image.fromarray(N.round().astype(np.uint8)).save('../site/art/'+n+'_g.webp',**o_)
def lihat(o,n,s=2): b=Image.new('RGBA',(o.shape[1],o.shape[0]),(40,110,150,255));b.alpha_composite(Image.fromarray(o.astype(np.uint8)));b.resize((o.shape[1]*s,o.shape[0]*s),0).save('out/v_'+n+'.png')
def istana():
    """a sand castle in five states: a heap, one tower, walls, flags and shells, after the wave"""
    grid(160,128);C=[];P=lambda t=0,s=5:3.1-.05*(x+y*.3)*.5+.45*nz(.9,.9,s)+t
    def menara(cx,b,w,h,t=0):
        o=[(pol([(cx-w,b),(cx-w*.84,b-h),(cx+w*.84,b-h),(cx+w,b)])|el(cx,b,w,w*.32),'sand',2.9+t-1.1*np.clip((x-cx)/w,-.6,1)+.5*nz(.8,.8,4)),(el(cx,b-h,w*.84,w*.3),'sand',3.7)]
        for i in range(5): u=cx+(i-2)*w*.38;o.append(((np.abs(x-u)<w*.13)&(y>b-h-w*.34)&(y<b-h+w*.12),'sand',3.5-.8*np.clip((x-cx)/w,-.5,1)))
        o.append((el(cx-w*.1,b-h*.45,w*.17,w*.3)&(y<b-h*.3),'walnut',1.4));return o
    dasar=(el(0,44,66,13),'sand',2.5+.5*nz(.6,.6,6)-.01*x)
    def bendera_(cx,t,c): return [(seg((cx,t),(cx,t-17),.9),'oak',2.5),(pol([(cx,t-17),(cx+13,t-13),(cx,t-8)]),c,3.2)]
    kerang=lambda a,b,c='pink':[(el(a,b,4.4,3.6),c,3.4+.6*np.sin(np.arctan2(y-b-4,x-a)*12)),(el(a,b+3,1.6,1),c,2.4)]
    C.append([dasar,(kurva(lambda X:44-30*np.exp(-(X/26)**2)-4*np.sin(X*.2),lambda X:0*X+50,-54,54),'sand',P()),(el(-34,46,8,4),'sand',3.)])
    C.append([dasar]+menara(-4,42,19,40)+[(el(34,44,14,7),'sand',P(-.2))])
    T=[dasar]+menara(-36,38,13,34)+menara(36,38,13,34,-.2)+[(pol([(-40,46),(-40,22),(40,22),(40,46)]),'sand',2.7+.45*nz(.7,.9,7)-.008*x-.4*((np.mod(y,8)<1)|(np.mod(x+4*(np.floor(y/8)%2),11)<1)))]+menara(0,32,16,46,.1)+[((np.abs(x)<7)&(y>32)&(y<47)|el(0,32,7,7),'walnut',1.)]+[((np.abs(np.mod(x+4,10)-5)<2.7)&(np.abs(x)<38)&(y>17)&(y<23)&(np.abs(x)>17),'sand',3.5)]
    C.append(T);C.append(T+bendera_(0,-16,'pink')+bendera_(-36,2,'teal')+bendera_(36,2,'gold')+kerang(-22,40)+kerang(21,41,'cream')+kerang(-54,46,'lilac')+kerang(52,47)+[(seg((-14,54),(16,55),1.6),'oak',2.6)]+[(el(c,52,2.4,1.8),'white',3.7) for c in(-30,-24,26,32)])
    C.append([(el(0,45,68,12),'sand',2.1+.4*nz(.6,.6,6)),(kurva(lambda X:44-13*np.exp(-((X+30)/16)**2)-20*np.exp(-(X/15)**2)-12*np.exp(-((X-34)/17)**2),lambda X:0*X+50,-60,60),'sand',P(-.5))]+[(seg((6,26),(14,12),.9),'oak',2.4),(pol([(14,12),(25,18),(11,20)]),'pink',2.9)]+kerang(30,46)+[(np.abs(el(0,52,70,5)*1.-el(0,52,66,4)*1.)>0,'white',3.7)])
    o=np.concatenate([cell(c) for c in C],1).round();datar(o,'istana');lihat(o,'istana')
def perahu():
    av=sys.argv[:];sys.argv[1:]=[];import kendaraan as K;sys.argv[:]=av
    from props import ell,box,cap,torus,smin
    pi=np.pi
    def badan(depan):
        y0,y1=(4,12) if depan else(-12,4)
        def cat(X,V,lx,lv,w,h,w3):
            a,z=w3[0],w3[2];e=np.abs(a)/82;top=18+15*np.clip(e,0,1)**3;st=top-z;r=np.where(st<2.4,R('gold'),np.where(st<5.2,R('maroon'),np.where(np.abs(z-7.5)<.9,R('gold'),np.where(z<6,R('navy'),R('teal')))));mt=(np.abs(a-62)<4.2)&(np.abs(z-21)<2.6);r=np.where(mt,R('white'),r);r=np.where((np.abs(a-63)<1.6)&(np.abs(z-21)<1.6),R('ink'),r);return r,.25+.4*(vn(a*.12,z*.6,5)-.5)-.25*(np.mod(z,4.4)<.6),0
        def lam(P):
            a,b,z=P;e=np.clip(np.abs(a)/82,0,1.2);half=11*np.sqrt(np.clip(1-e**2.6,0,1));top=18+15*np.clip(e,0,1)**3;d=np.maximum(np.abs(b)-half*(.62+.38*np.clip(z/18,0,1)),np.maximum(z-top,2-z));inn=np.maximum(np.maximum(np.abs(b)-half+2.,7-z),np.abs(a)-62);return np.maximum(np.maximum(d,-inn)*.7,np.abs(a)-(66+.5*np.clip(z,0,34)))
        g=K.g;g.obj();g.sdf((-86,86,y0,y1,0,36),[(lam,cat,2)])
    def belakang(k):
        g=K.g;badan(False);g.obj();g.front(-64,64,7,17.5,-9.4,lambda X,V,lx,lv,w,h,w3=None:(np.where(np.mod(lv,3.6)<.6,R('walnut'),R('oak')),-.5,0),False);g.obj();g.sdf((-66,66,-9,10,5,10),[(box((0,0,8),(62,8.4,.9),.5),lambda X,V,lx,lv,w,h,w3:(np.where(np.mod(w3[1]+9,4.2)<.6,R('walnut'),R('oak')),.3+.3*(vn(w3[0]*.1,w3[1]*.8,5)-.5),0),1)]);g.obj();g.sdf((-60,50,-9,8,6,20),[(box((a,-1,13),(6,8,1.6),.8),('oak',.5),2) for a in(-46,-8,22)])
        for a in(-34,36): g.obj();g.front(a,a+1.8,16,78,-8,('oak',.2))
        g.obj();g.sdf((-94,-72,-5,6,6,44),[(smin(2,box((-80,0,34),(5,4.4,6.5),2),box((-82,0,24),(2.4,2.4,8),1.2)),('navy',.5),2),(box((-80,4.6,36),(4,.5,1.4),.3),('white',.4),1),(cap((-76,0,34),(-62,2,36),1.2),('black',.5),1)])
    def depan(k):
        g=K.g;badan(True)
        for a in(-34,36): g.obj();g.front(a,a+1.8,20,80,9,('oak',.5))
        def atap(X,V): u=(X-1)/44;v=V-10+92;tp=6*u*u;return (v>tp)&(v<tp+10+1.3*np.abs(np.sin(X*.55)))&(np.abs(u)<1),np.where(v<tp+1.8,R('white'),np.where(np.floor((X+60)/7)%2==0,R('teal'),R('cream'))),4.2-.02*X+.6*(v<tp+5)
        g.obj();g.paint(-44,46,10-94,10-72,atap,12)
        g.obj();g.sdf((-6,8,10,15,7,19),[(torus((1,12.4,13),4.4,1.5,1),lambda X,V,lx,lv,w,h,w3:(np.where(np.mod(np.arctan2(w3[2]-13,w3[0]-1)+.4,pi/2)<.6,R('white'),R('orange')),.5,0),2)])
    K.S['perahu']=((184,120,92,102),(belakang,depan),1);K.buatk('perahu')
def motors():
    a=np.array(Image.open('../site/art/motorku.webp').convert('RGBA')).astype(float);h=a[:,:340];r,g,b=h[...,0].copy(),h[...,1].copy(),h[...,2].copy();m=(r>g*1.25)&(r>b*1.05);m[:,170:]=False
    l=(r*.5+g*.3+b*.2);h[...,0]=np.where(m,l*.34,r);h[...,1]=np.where(m,np.minimum(l*1.28,255),g);h[...,2]=np.where(m,np.minimum(l*1.42,255),b);a[:,:340]=h;Image.fromarray(a.round().astype(np.uint8)).save('../site/art/motors.webp',**o_);import shutil;shutil.copy('../site/art/motorku_g.webp','../site/art/motors_g.webp');lihat(a,'motors')
if __name__=='__main__':
    for n in sys.argv[1:]:
        if n=='ikan':
            o=np.vstack([np.hstack([cell(f(k)) for k in range(4)]) for f in IK]);m=np.vstack([np.hstack([o[i*96:i*96+96,k*128:k*128+128][:,::-1] for k in range(4)]) for i in range(len(IK))]);o=np.hstack([o,m]).round();datar(o,'ikan');lihat(o[:,:512],'ikan',1)
        else: globals()[n]()
