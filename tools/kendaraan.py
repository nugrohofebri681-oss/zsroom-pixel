"""Things two people can ride: kuda andong becak mobkay. Each sheet: columns = frames, rows = back, front, then the same mirrored. python3 kendaraan.py NAME"""
import sys,numpy as np
from core import *
import core,props
from props import *
from PIL import Image
q=lambda v:np.clip(np.round((v*.5+.5)*63),0,63)*4
def cell(sz,f,k):
    w,h,ox,oy=sz;g=G(w,h,ox,oy);use(g);props.g=g;globals()['g']=g;f(k);g.ao();g.outline();c,a=g.color();N=g.N;return np.dstack([c*a[...,None],a*255]),np.dstack([q(N[...,0]),q(N[...,2]),a*0])
def roda(x,y,r,k,rim='gold',hub='maroon',n=4,tb=1.5,sp=.6):
    g.obj();g.sdf((x-r-2,x+r+2,y-5,y+5,0,2*r+2),[(torus((x,y,r),r-1.6,tb,1),(rim,.2),1),(ell((x,y,r),(2.4,1.8,2.4)),(hub,.4),2)]+[(cap((x+np.cos(t+k)*(r-2),y,r+np.sin(t+k)*(r-2)),(x-np.cos(t+k)*(r-2),y,r-np.sin(t+k)*(r-2)),sp),(rim,0),1) for t in np.arange(n)*pi/n])
def kawungm(a,b,s=8.):
    def f(X,V,lx,lv,w,h,w3):
        u=np.mod(w3[0],s)-s/2;v=np.mod(w3[2],s)-s/2;m=np.zeros(np.shape(w3[0]),bool)
        for k in(1,-1): p=(u+v*k)/1.414;n=(u-v*k)/1.414;m|=np.hypot((np.abs(p)-s*.27)/(s*.22),n/(s*.13))<1
        return np.where(m,R(b),R(a)),.1+.3*m,0
    return f
def jaran(hx,y,k,b='walnut',pelana=True,surai='black'):
    """the horse; k is the stride, None stands still"""
    st=k is not None;k=k or 0;bob=.8*abs(np.sin(k)) if st else 0;A=(lambda p:5.5*np.sin(p)) if st else (lambda p:0);U=(lambda p:max(0,np.cos(p))*4.5) if st else (lambda p:0);z=bob
    legs=[]
    for u,v,ph,kk in((-17,4,0,-2),(-14,-4,pi,2),(13,4,pi,2),(16,-4,0,-1)):
        a=A(k+ph);l=U(k+ph);legs+=[(smin(2,cap((hx+u,y+v,27+z),(hx+u+a*.5+(2 if u>0 else -1),y+v,14+l*.7),3.7,2.3),cap((hx+u+a*.5+(2 if u>0 else -1),y+v,14+l*.7),(hx+u+a,y+v,2.4+l),2.1,1.8)),(b,.1-.5*(v<0)),1),(cap((hx+u+a,y+v,1.6+l),(hx+u+a+.8,y+v,2.8+l),2.2,1.9),('black',.3),1)]
    nod=.8*np.sin(k*2) if st else 0;Q=z+nod
    o=[(smin(6,cap((hx-14,y,32+z),(hx+12,y,33+z),8.4,8.8),cap((hx+14,y,37+z),(hx+27,y,52+Q),6.4,4.2),cap((hx+27,y,53+Q),(hx+38,y,45+Q),4.4,2.9)),lambda X,V,lx,lv,w,h,w3:(full(w3[0],b),.35+.25*(vn(w3[0]*.2,w3[2]*.2,3)-.5),0),2)]+legs
    o+=[(cap((hx+26,y-2,57+Q),(hx+25,y-2,63+Q),1.5,.8),b,2),(cap((hx+27,y+2,57+Q),(hx+26.5,y+2,63+Q),1.5,.8),(b,.4),2),(smin(3,cap((hx+25,y,57+Q),(hx+15,y,47+z),2.6),cap((hx+15,y,47+z),(hx+8,y,41.5+z),2.1,1.4)),surai,2.5),(smin(3,cap((hx-22,y,37+z),(hx-28-A(k)*.3,y,30+z),2.4,3),cap((hx-28-A(k)*.3,y,30+z),(hx-29-A(k)*.6,y,17+z),3,1.6)),surai,1.5),(ell((hx+37,y,44.6+Q),(3.4,2.8,2.8)),(b,-.8),1.5),(ell((hx+30,y+3.4,54.5+Q),(1,.8,1.3)),('ink',0),1)]
    o+=[(torus((hx+34.5,y,47+Q),3.6,.6,0),('maroon',.5),1),(cap((hx+30,y+3.6,57+Q),(hx+35,y+3.4,45+Q),.6),('maroon',.5),1)]
    if pelana: o+=[(box((hx-1,y,34+z),(9.5,9.4,6.6),2.6),kawungm('maroon','gold'),2),(smin(2,ell((hx-2,y,43.4+z),(10,6.4,2.4)),ell((hx-10,y,45.5+z),(3,5.6,2.4)),ell((hx+7,y,46+z),(2,3,2.6))),('walnut',.4),2),(cap((hx,y+9.4,34+z),(hx+1,y+9.8,24+z),.7),('black',.5),1),(torus((hx+1,y+9.8,21.6+z),2.2,.6,1),('metal',.6),1)]
    g.obj();g.sdf((hx-36,hx+46,y-12,y+13,0,70),o);g.line((hx+36,y+4-46-Q),(hx+8,y+4-46-z),.7,'maroon',3.8,y+12)
def kuda(k): jaran(0,0,k)
# ---- the andong: two big gold wheels behind, two small in front, a bench for two and the coachman's box
def andongb(k):
    p=None if k is None else k
    g.obj();g.sdf((-86,-2,-12,2,12,50),[(smin(4,box((-50,-4,21),(30,5,5),3),box((-80,-4,34),(3,5,14),2.6)),('maroon',-.3),2),(box((-50,-3,29),(27,7,2.6),1.8),('navy',.4),2),(box((-77,-3,40),(3,7,10),2),('navy',.1),2),(box((-10,-3,32),(8,7,2.4),1.6),('navy',.4),2)])
    for a in(-82,-18): g.obj();g.front(a,a+1.6,26,92,-8,('gold',-.3))
    jaran(44,0,p,'walnut',False);g.obj();g.sdf((26,62,-11,12,20,46),[(box((44,0,33),(2.2,9.8,9.8),1.8),('maroon',.4),2),(box((56,0,38),(2,7.6,9),1.8),('maroon',.4),2)]);g.line((-4,6-26),(60,8-36),1.3,'gold',4.4,14);[g.ball(56,8-34-i*5,1.3,'gold',5.2,14) for i in range(3)]
def andongf(k):
    k=k or 0;roda(-58,10,15,-k*.5,n=5);roda(-8,10,11,-k*.7,n=4)
    g.obj();g.sdf((-86,2,3,11,12,48),[(smin(4,box((-50,7,20.5),(31,2,6),2),box((-81,7,31),(3,2,14),2)),lambda X,V,lx,lv,w,h,w3:(np.where((np.abs(w3[2]-19)<.8)|(np.abs(np.hypot(np.mod(w3[0]+6,20)-10,(w3[2]-22.5))-3.4)<.7),R('gold'),R('maroon')),.3,0),2),(box((-8,7,22),(8,2,6),2),('maroon',.1),2),(cap((-22,8,24),(-16,8,14),1),('gold',.2),1)])
    g.gr=3;g.obj();g.sdf((-4,6,6,14,26,40),[(box((1,10,33),(2.4,2.4,4),.8),('glow',.8),1.5),(box((1,10,37.6),(3,3,1),.6),('gold',.3),1)]);g.gr=0
    for a in(-82,-18): g.obj();g.front(a,a+1.6,26,94,9,('gold',.3))
    g.obj();g.paint(-92,-6,10-108,10-84,lambda X,V:((lambda u,v:(v>u*u*13)&(v<u*u*8+10+1.5*np.abs(np.sin(X*.5))*(v>u*u*8+7)))((X+49)/43,V-10+107),np.where((np.mod(X,13)<1.5),R('gold'),R('black')),4.3-.02*(X+49)),12)
# ---- the becak: passengers in front, pedals behind
def becakb(k):
    k=k or 0;roda(-28,0,10,-k,'metal','metal',6,1.3,.45)
    g.obj();g.sdf((-46,40,-9,9,6,62),[(box((14,-4,29),(17,6,2.6),1.8),('navy',.4),2),(box((-5,-3,40),(3,7,13),2.4),('maroon',.1),2),(box((12,-5,20),(20,5,7),3),('maroon',-.3),2),(cap((-4,0,18),(-28,0,10),1.5),('navy',.4),2),(cap((-22,0,11),(-20,0,38),1.3),('navy',.4),2),(ell((-20,0,40),(6,3.4,2)),('black',.2),2),(cap((-8,0,34),(-10,-5,52),1.1),('metal',.3),2),(cap((-10,-7,52),(-10,7,52),1.2),('black',.3),1.5)])
    c=(-16,10);g.obj();g.sdf((-26,-6,-5,7,2,20),[(torus((c[0],2,c[1]),3.2,.7,1),('metal',.3),1),(cap((c[0]-4*np.cos(k),3,c[1]-4*np.sin(k)),(c[0]+4*np.cos(k),3,c[1]+4*np.sin(k)),.8),('metal',.5),1)])
def becakf(k):
    k=k or 0;roda(26,8,10.5,-k,'black','metal',6,1.4,.4);roda(8,10,10.5,-k,'black','metal',6,1.4,.4) if 0 else None
    def sis(X,V,lx,lv,w,h,w3): z=w3[2];x=w3[0];gn=(z<13.5+6*np.clip(1-np.abs(x-10)/11,0,1));return np.where(np.abs(z-26)<1,R('gold'),np.where(gn,R('teal'),np.where(np.hypot(x-20,z-20.5)<2.2,R('orange'),R('maroon')))),.4,0
    g.obj();g.sdf((-10,42,2,9,8,44),[(smin(3,box((13,6,19),(21,2,8),2),box((-5,6,32),(3.4,2,12),2)),sis,2),(cap((33,6,27),(40,6,20),1.4),('gold',.3),1.5),(cap((40,2,9),(28,5,11),1.2),('navy',.4),1)])
    for a in(-7,33): g.obj();g.front(a,a+1.3,26,82,8,('metal',.2))
    g.obj();g.paint(-16,46,8-98,8-76,lambda X,V:((lambda u,v:(v>u*u*11)&(v<u*u*7+9+1.4*np.abs(np.sin(X*.6))*(v>u*u*7+6)))((X-14)/30,V-8+97),np.where(np.floor((X+40)/6)%2==0,R('leaf'),R('yellow')),4.3-.03*(X-14)),10)
# ---- the pedal car of the southern square, drawn with lights
NEON=('neon','blue','yellow','leaf')
def mobb(k):
    k=k or 0
    for x in(-30,30): roda(x,-7,9,-k,'black','metal',5)
    g.obj();g.sdf((-54,54,-12,4,6,50),[(smin(5,box((0,-5,16),(46,5,6),4),box((-40,-5,26),(10,5,10),5),box((38,-5,22),(12,5,7),5)),('teal',-.5),2),(box((-10,-2,22),(11,6,2.6),1.8),('navy',.5),2),(box((14,-2,22),(9,6,2.6),1.8),('navy',.5),2),(box((-21,-2,34),(3,7,13),2.4),('navy',.2),2),(box((6,-2,32),(2.4,7,10),2),('navy',.1),2) if 0 else (cap((30,-1,26),(25,-1,40),1),('metal',.4),1),(torus((25,-1,40),5.4,1,0),('black',.4),1)])
    for a in(-34,34): g.obj();g.front(a-.8,a+.8,24,84,-8,('metal',-.2))
def mobf(k):
    k=k or 0
    for x in(-30,30): roda(x,9,9.5,-k,'black','metal',5)
    def cat(X,V,lx,lv,w,h,w3):
        x,z=w3[0],w3[2];e=np.abs(z-26.5-3*np.cos(x*.055))<1;l=np.abs(z-12)<.9;hb=(np.hypot(np.abs(np.mod(x+9,36)-18)-2.4,z-19.6)<2.7)|((np.abs(np.mod(x+9,36)-18)+np.abs(z-18)<4.6)&(z<19));return np.where(e|l,R('glow'),np.where(hb,R('pink'),R('teal'))),np.where(e|l,.9,.4),np.where(e|l,.7,0)
    g.obj();g.sdf((-56,56,4,13,6,42),[(smin(5,box((0,8,17.5),(46,2.4,8),3),box((-41,8,23),(9,2.4,8),5),box((40,8,20),(11,2.4,6),5)),cat,2),(ell((52,8,20),(2.4,3,3.4)),('glow',.9),1.5),(ell((-52,8,24),(1.8,2.6,3)),('neon',.3),1.5)])
    for a in(-34,34): g.obj();g.front(a-.9,a+.9,24,86,10,('metal',.3))
    def rf(X,V): u=X/50;v=V-10+104;tp=19*np.abs(u)**2.4;return (v>tp)&(v<tp+11-4*np.abs(u))&(np.abs(u)<1),np.where(v<tp+2.2,R('neon'),np.where(v>tp+8.4-4*np.abs(u),R('yellow'),R('teal'))),4.2-.01*X
    g.obj();g.paint(-50,50,10-106,10-70,rf,12)
    for i in range(15): x=-44+i*6.3;u=x/50;g.ball(x,10-104+19*abs(u)**2.4+5.5-2*abs(u),1.9,NEON[i%4],5.6,12.5,.9)
exec(open('jeepfn.py').read())
def jeepbk(k): jeepb(0,0,1,-(k or 0),'teal','white',16)
def jeepfk(k): jeepf(0,0,1,-(k or 0),'teal','white','white',True,16)
S=dict(jeep=((156,150,80,126),(jeepbk,jeepfk),3),kuda=((120,92,58,78),(kuda,),4),andong=((196,122,100,104),(andongb,andongf),4),becak=((112,112,52,98),(becakb,becakf),2),mobkay=((124,120,62,102),(mobb,mobf),2))
def buatk(nm):
    sz,L,n=S[nm];A=[];N=[]
    for f in L: r=[cell(sz,f,k) for k in(([None]+[i*pi/2+.4 for i in range(4)]) if nm=='kuda' else [i*(pi/2 if n==4 else .55)+.2 for i in range(n)]+([None] if nm=='andong' else []))];A.append(np.hstack([a for a,_ in r]));N.append(np.hstack([b for _,b in r]));cw=sz[0]*2
    def mir(M,nx): c=[M[:,i*cw:(i+1)*cw][:,::-1].copy() for i in range(M.shape[1]//cw)];m=np.hstack(c);(m.__setitem__((...,0),252-m[...,0]) if nx else None);return m
    C=np.vstack(A+[mir(a,False) for a in A]).astype(np.uint8);Nn=np.vstack(N+[mir(b,True) for b in N]).astype(np.uint8);o=dict(lossless=True,quality=90,method=4,exact=True);Image.fromarray(C).save('../site/art/'+nm+'.webp',**o);Image.fromarray(Nn).save('../site/art/'+nm+'_g.webp',**o)
    print(nm,C.shape,'cell',sz[0]*2,sz[1]*2,'foot',sz[3]*2,'ox',sz[2]*2);b=Image.new('RGBA',(C.shape[1],C.shape[0]),(120,120,140,255));b.alpha_composite(Image.fromarray(C));b.save('out/k_'+nm+'.png')
for a in sys.argv[1:]: buatk(a)
