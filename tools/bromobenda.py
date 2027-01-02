"""Things for the cold mountains: python3 bromobenda.py tenda|unggun|ayunan
tenda: columns = stages (0 bundle on the ground, 1 floor pegged, 2 poles crossed, 3 inner tent up, 4 fly sheet and ropes, 5 the same lit from inside)
unggun: 8 frames of a campfire (0-5 burning, 6 embers, 7 cold wood)"""
import sys,numpy as np
from core import *
import core,props
from props import *
from PIL import Image
q=lambda v:np.clip(np.round((v*.5+.5)*63),0,63)*4
def cell(sz,f,k):
    w,h,ox,oy=sz;g=G(w,h,ox,oy);use(g);props.g=g;globals()['g']=g;f(k);g.ao();g.outline();c,a=g.color();N=g.N;return np.dstack([c*a[...,None],a*255]),np.dstack([q(N[...,0]),q(N[...,2]),g.em*a*255])
def tenda(k):
    """a two-person dome: teal inner, orange fly, door towards us"""
    def tanahk(X,Y,lx,lv,w,h,w3=None): return full(X,'navy'),-.5+.4*(vn(X*.1,Y*.1,3)-.5)-.5*((lx%14<1)|(lv%14<1)),0
    if k==0:
        g.obj();g.sdf((-34,30,-10,10,0,16),[(cap((-22,-2,6),(12,0,6),5.6),lambda X,V,lx,lv,w,h,w3:(np.where(np.abs(np.mod(w3[0]+40,15)-7)<1.2,R('black'),R('teal')),.3+.4*S(w3[0]*.4+w3[2]),0),1.5)])
        for i in range(3): g.obj();g.sdf((-30,34,2,12,0,8),[(cap((-24+i*2,6+i*1.6,2.+i),(24+i*2,7+i*1.2,2.+i),1.1),('metal',.5),1)])
        g.obj();g.sdf((16,38,-10,8,0,14),[(box((27,-2,5.5),(7,5,5),2.4),('orange',.2),2)]);[g.line((32+i*3,8),(33+i*3,2),1.,'metal',5,9) for i in range(4)];return
    g.obj(0);g.top(-50,50,-22,20,.6,tanahk,False)
    for a,b in((-50,-22),(50,-22),(-50,20),(50,20)): g.obj();g.line((a,b),(a+np.sign(a)*5,b+2),1.4,'metal',5,b+3)
    if k==1:
        for i in range(2): g.obj();g.sdf((-44,46,-8,12,1,8),[(cap((-40,-2+i*6,2.4),(40,2+i*5,2.4),1.1),('metal',.5),1)])
        return
    P=lambda s,n=18:[(s*50*np.cos(t*pi),20-42*t,62*np.sin(t*pi)**.72) for t in np.linspace(0,1,n)]
    def tiang():
        for s in(-1,1):
            p=P(s);
            for a,b in zip(p[:-1],p[1:]): g.obj();g.sdf((min(a[0],b[0])-2,max(a[0],b[0])+2,min(a[1],b[1])-2,max(a[1],b[1])+2,min(a[2],b[2])-2,max(a[2],b[2])+2),[(cap(a,b,1.15),('metal',.8),1)])
    if k==2: tiang();return
    nyala=k==5;c='teal' if k==3 else 'orange'
    def kubah(Q): x,y,z=Q;return ((np.abs(x)/51)**2.6+(np.abs(y+1)/22)**2.6+(np.clip(z,0,99)/62)**2.3)**.4*15-15
    def kulitt(X,V,lx,lv,w,h,w3):
        x,y,z=w3[0],w3[1],w3[2];u=np.clip(z/62,0,1);e=np.clip(1-u**2.3,0,1)**(1/2.6)*51+.01;s=np.abs(np.abs(x)/e-.52*(1-.0*u))<.02;r=np.full(np.shape(x),R(c));t=.25+.5*(vn(x*.05,z*.08,3)-.5)+.35*np.cos(x*.2)*.5;em=np.zeros(np.shape(x))
        b=(np.abs(z-(10+.0*x))<1.) if k!=3 else np.zeros(np.shape(x),bool);r=np.where(s|b,R('white' if k!=3 else 'navy'),r);t=np.where(s|b,.1,t)
        d=(np.abs(x+2)<17*np.sqrt(np.clip(1-((z-4)/40)**2,0,1)))&(z>3)&(y>2);rim=d&~((np.abs(x+2)<15.4*np.sqrt(np.clip(1-((z-4)/38.2)**2,0,1)))&(z>4.5))
        r=np.where(d,R('glow' if nyala else 'navy'),r);t=np.where(d,(1.2+1.6*(1-np.hypot((x+2)/20,(z-14)/36))) if nyala else -1.4,t);em=np.where(d&nyala,.75,em);r=np.where(rim,R('white'),r);t=np.where(rim,.3,t);em=np.where(rim,0,em)
        fl=(x>9+.10*z)&(x<20-.12*z)&(z>3)&(z<40)&(y>2)&~rim;r=np.where(fl,R(c),r);t=np.where(fl,.7+.6*S(x*1.1),t);em=np.where(fl,0,em)
        if nyala: m=~d&~fl;em=np.where(m,.30*np.clip(1-np.hypot((x+2)/52,(z-16)/50),0,1)+.05,em);t=np.where(m,t+.9*np.clip(1-np.hypot((x+2)/46,(z-16)/46),0,1),t)
        g2=(np.abs(z-44)<4)&(np.abs(x-22)<6) if k!=3 else np.zeros(np.shape(x),bool);r=np.where(g2,R('black'),r);t=np.where(g2,-.4,t);return r,t,em
    g.obj();g.sdf((-54,54,-26,24,.6,66),[(kubah,kulitt,2)],200)
    if k==3: tiang()
    else:
        g.obj();g.sdf((-30,26,12,38,0,48),[(cap((-20,20,41),(16,20,41),1.1),('metal',.6),1)]) if 0 else None
        for a,b,x,y,z in((-66,30,-34,16,40),(66,30,34,16,40),(-66,-22,-40,-14,34),(66,-22,40,-14,34)): g.obj();g.line((a,b),(x,y-z),.7,'cream',5.2,b+1);g.line((a-1,b+1),(a+1,b-4),1.6,'metal',4.8,b+2)
def unggun(k):
    nyala=k<6;t=k/6*2*pi
    def kayu(X,V,lx,lv,w,h,w3): a=vn(w3[0]*.4,w3[2]*.5+w3[1]*.3,5);b=(a>.45)&(np.hypot(w3[0],w3[1])<10)&(k<7);return np.where(b,R('orange'),np.where(np.hypot(w3[0],w3[1])<12,R('black'),R('walnut'))),np.where(b,.9,-.2+.5*(a-.5)),np.where(b,.85 if nyala else .6,0)
    for i,(a,l) in enumerate(((.3,15),(1.5,13),(2.6,15),(3.9,13),(5.2,14))): g.obj();x,y=np.cos(a)*l,np.sin(a)*l*.62;g.sdf((-20,20,-14,14,0,20),[(cap((x,y,2.4),(-x*.12,-y*.12,13),2.6,2.),kayu,1)])
    g.obj();g.sdf((-12,12,-8,8,0,5),[(ell((0,0,1.),(10,6,2.8)),lambda X,V,lx,lv,w,h,w3:(np.where(vn(w3[0]*.7,w3[1]*.9,3+k)>.45,R('orange'),R('black')),np.where(vn(w3[0]*.7,w3[1]*.9,3+k)>.45,1.2,-.5),np.where(vn(w3[0]*.7,w3[1]*.9,3+k)>.45,.9 if k<7 else 0,0)),1)]) if k<7 else None
    if not nyala: return
    def lidah(x0,w,h,ph,rn,t0,Y):
        g.obj(0);g.paint(x0-w*1.6,x0+w*1.6,-4-h*1.15,0,lambda X,V:(lambda v:(lambda u:((v>-.02)&(np.abs(u)<(1-v)**.75*(.62+.5*np.clip(v*5,0,1))*(.78+.34*vn(v*3-k*.55+ph,0*v+ph,4))),rn,t0+2.4*(1-v)-1.6*np.abs(u),.95))((X-x0-(3.4*S(v*4.6-t+ph)*v+1.6*S(v*9-2*t+ph)*v))/w))((-V-3)/h),Y)
    lidah(0,13,38+3*S(t),0,'orange',2.6,9);lidah(-6,7,24+4*S(t+2),2.,'orange',3.,9.2);lidah(7,7,26+4*S(t+4),4.,'orange',3.,9.3);lidah(0,8.5,27+3*S(t+1),.6,'gold',3.6,9.6);lidah(.5,4.6,15+2*S(2*t),1.4,'glow',4.6,9.9)
S_=dict(tenda=((148,104,74,76),tenda,6),unggun=((52,64,26,54),unggun,8))
if __name__=='__main__':
    o=dict(lossless=True,quality=90,method=4,exact=True)
    for nm in sys.argv[1:]:
        sz,f,n=S_[nm];L=[cell(sz,f,i) for i in range(n)];a=np.hstack([x for x,_ in L]).astype(np.uint8);b=np.hstack([y for _,y in L]).astype(np.uint8)
        Image.fromarray(a).save('../site/art/'+nm+'.webp',**o);Image.fromarray(b).save('../site/art/'+nm+'_g.webp',**o);print(nm,a.shape,'cell',sz[0]*2,sz[1]*2,'foot',sz[3]*2);i=Image.new('RGBA',(a.shape[1],a.shape[0]),(70,80,90,255));i.alpha_composite(Image.fromarray(a));i.save('out/k_'+nm+'.png')
