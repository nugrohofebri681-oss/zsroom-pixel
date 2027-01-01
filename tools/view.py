"""What Zila sees: kampung roofs, meunasah dome, coconut palms, hills and a strip of sea."""
from core import *
from PIL import Image
g=G(150,64,0,58);S=np.sin;pi=np.pi
def layer(f,Y,x0=0,x1=150,y0=-58,y1=6): g.obj(0);g.paint(x0,x1,y0,y1,f,Y)
# world: screen y = -z. ground horizon around z=14
def hills(base,amp,sd,rn,t0,Y):
    def f(X,V): h=base+amp*(vn(X*.035+sd,0*X,sd)*1.1+.35*vn(X*.12,0*X,sd+1))+.5*vn(X*.9,0*X,sd+2);z=-V;return z<h,rn,t0+1.1*(z-base)/amp+.5*(vn(X*.3,z*.5,sd+3)-.5)
    layer(f,Y)
hills(13,15,3,'lilac',2.4,1);hills(11,10,9,'teal',2.0,2)
layer(lambda X,V:(-V<13,'blue',4.3+.9*S(V*3+S(X*.3)*2)*(vn(X*.25,V*1.5,5)>.5)),3)
hills(7.5,5.5,14,'leaf',1.9,4)
win=[]
def house(x,w,z0,h,rh,wall,roof,Y,sd=0,dome=False):
    def wl(X,V):
        z=-V-z0;t=3.5+.3*np.where(np.mod(z,1.6)<.3,-1,.2)-.8*(X>x+w-2)+.25*(vn(X*.5,z*.5,sd)-.5);return (X>x)&(X<x+w)&(z<h)&(z>-20),wall,t
    layer(wl,Y)
    def rf(X,V):
        z=-V-z0-h;u=(X-x+2.5)/(w+5);in_=(z>-.8)&(z<rh)&(u>z/rh*.24)&(u<1-z/rh*.24);row=np.floor(z/1.3);t=3.2+.75*S((X+row%2*.9)*3.4)-1.1*(np.mod(z,1.3)<.35)+.9*(z>rh-.8)-.7*(u>.75)+.4*(h2(np.floor(X/1.85+row%2*.5),row,sd)-.5)*1.5;return in_,roof,t
    layer(rf,Y+.1)
    rs=np.random.RandomState(sd)
    n=max(1,int(w//9))
    for i in range(n):
        wx=x+(i+.5)*w/n-2;wz=z0+h*.35
        def wf(X,V): 
            a=X-wx;z=-V-wz;fr=(a<.5)|(a>3.5)|(z<.5)|(z>h*.42-.5)|(np.abs(a-2)<.25);return (a>0)&(a<4)&(z>0)&(z<h*.42),np.where(fr,R('walnut'),R('gold')),np.where(fr,2.,3.4),np.where(fr,0,1.)
        layer(wf,Y+.2)
def palm(x,z,h,Y,lean=3,sd=0,sc=1.):
    g.obj(0);P=[(x+lean*(i/10)**2,-z-h*i/10) for i in range(11)]
    for i,(a,b) in enumerate(zip(P[:-1],P[1:])): g.line(a,b,1.5-.06*i,'walnut',3.4+(i%2)*.7,Y)
    tx,ty=P[-1];rs=np.random.RandomState(sd)
    for a in np.linspace(-pi-.35,.35,11): g.leaf(tx,ty,a+rs.uniform(-.1,.1),13*sc*rs.uniform(.85,1.1),1.9*sc,'leaf',2.9+rs.uniform(-.6,.8),Y+.3,(1.15 if np.cos(a)>0 else -1.15)*(.5+.5*abs(np.cos(a))),split=9)
    for d in(-1,0,1.1): g.ball(tx+d*1.1,ty+1.2,1.,'orange',3.4,Y+.5)
def tree(x,z,r,Y,sd=0,rn='leaf'):
    g.obj(0);g.line((x,-z),(x,-z-r),1.6,'walnut',2.4,Y);rs=np.random.RandomState(sd)
    for i in range(26): a=rs.uniform(0,2*pi);q=r*rs.uniform(.2,.95);cy=-z-r*1.5;g.ball(x+np.cos(a)*q,cy+np.sin(a)*q*.72,r*.34,rn,2.7-.7*np.sin(a)-.4*np.cos(a),Y+.3+i*.001)
house(6,26,4,9,7,'cream','terra',6,1);palm(2,4,30,6.5,4,1)
# meunasah
house(48,24,5,10,4,'white','teal',6,2)
def dome(X,V): z=-V-19;u=(X-60);w=7*np.sqrt(np.clip(1-((z-3)/7.5)**2,0,1))*np.where(z>6,np.clip(1-(z-6)/6,0,1)**.6,1);return (np.abs(u)<w)&(z>0),'teal',3.9-.16*u+.6*S(u*1.7)*.4
layer(dome,6.5,50,72);g.obj(0);g.line((60,-29),(60,-34),.7,'gold',5,6.6);g.paint(57,63,-38,-33,lambda X,V:((np.hypot(X-60,V+35.4)<1.5)&(np.hypot(X-60.7,V+35.9)>1.2),'gold',6),6.7)
def minar(X,V): z=-V-5;return (np.abs(X-76)<1.9+.5*((np.abs(z-20)<.7)|(np.abs(z-12)<.5)))&(z>0)&(z<26),'white',4.4-.6*(X-76)*.5-1.2*(np.abs(z-19)<.4)
layer(minar,6);layer(lambda X,V:(np.abs(X-76)<2.6*np.clip(1-(-V-31)/6,0,1))&(-V>31),6.1) if 0 else layer(lambda X,V:((np.abs(X-76)<2.6*np.clip(1-(-V-31)/6,0,1)**.7)&(-V>31),'teal',4.1-.5*(X-76)),6.1)
house(86,30,3,11,8,'rose','maroon',7,3);palm(119,3,34,7.5,-5,4,1.1);house(124,30,2,10,7,'cream','terra',8,5)
for x,r,sd in((38,7,1),(82,5,2),(145,8,3)): tree(x,2,r,8,sd)
for i in range(34): x=i*4.6;r=3+2*h2(i,1,2);g.obj(0);g.ball(x,-2.5-r*.3,r,'leaf',2.2+1.2*h2(i,3,1),9,sq=.8)
# string of street lamp
for x in(44,112): g.obj(0);g.line((x,0),(x,-17),.8,'black',3,9.5);g.line((x,-17),(x+3,-18),.7,'black',3,9.5);g.ball(x+3.3,-17.2,1.2,'glow',5,9.6,1.)
c,a=g.color();Image.fromarray(np.dstack([c,a*255]).astype(np.uint8)).save('../out/view.png');np.savez('../out/view.npz',c=c,a=a,em=g.em)
