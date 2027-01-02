"""The small interiors: python3 ruang.py NAME (preview) or python3 bake_map.py ruang NAME.  mandi butik laundry apotek fotokopi kue bengkel meunasah bukros"""
import sys,numpy as np
from core import *
import core,props
from props import *
NAME=sys.argv[2] if len(sys.argv)>2 else sys.argv[1]
W,D,DX={'mandi':(300,172,150),'butik':(480,226,240),'laundry':(440,210,220),'apotek':(420,206,210),'fotokopi':(420,206,210),'kue':(460,216,230),'bengkel':(480,220,240),'meunasah':(500,240,250),'rumahros':(500,232,250)}[NAME]
WH=120;OX,OY=20,130;g=G(W+40,D+OY+16,OX,OY);use(g);BULBS,LAMPG,SGN=2,3,5
Hhi=np.zeros((D+40,W+40));Hlo=Hhi.copy();F=0
exec(open('_townfn.py').read());exec(open('_shopfn.py').read())
ob=lambda *a:(g.obj(*a),None)[1]
SOL=[];solid=lambda *a:SOL.append(a)
full=lambda X,r:np.full(np.shape(X),R(r))
# ---------------------------------------------------------------- walls and floors
def dinding(rn,d=.4,pat=None,low='white',lh=36,rail='gold',stripe=0,tile=0):
    def f(X,V,lx,lv,w,h,w3=None):
        z=V/K;r=full(X,rn);t=d+.25*(vn(X*.02,V*.03,5)-.5)+np.where((X+V)%2==0,.05,-.05)
        if stripe: t=t+np.where((X//stripe)%2==0,.24,0);r=np.where(((X//stripe)%4==1),R(pat or rn),r)
        elif pat: a=np.mod(X,56)-28;b=np.mod(V+28*((X//56)%2),56)-28;q=np.hypot(a,b);p=q<5+2.2*np.cos(np.arctan2(b,a)*5);r,t=mix(r,t,p,pat,.3);r,t=mix(r,t,q<1.8,'gold',.5)
        if tile: a=X%tile;b=V%tile;t=t+(h2(X//tile,V//tile,3)-.5)*.3-np.where((a==0)|(b==0),.9,0)+np.where((a==1)|(b==tile-1),.35,0)
        m=z<lh;r=np.where(m,R(low),r);u=np.mod(X,48);t=np.where(m,.05+np.where((u<2)|(z<5),-.5,0)+np.where((u==7)|(u==42),.4,0)+.2*(vn(X*.05,V*.1,9)-.5),t)
        if lh: r,t=mix(r,t,(z>=lh)&(z<lh+3),rail,.25)
        r,t=mix(r,t,z>112,rail if rail!='gold' else 'white',.35);return r,t,0
    return f
def petak(a,b,s=36,d=-.9,inl=None):
    def f(X,Y,lx,lv,w,h,w3=None):
        i=X//s;j=Y//s;r=np.where((i+j)%2==0,R(a),R(b));p=X%s;q=Y%s;t=d+(h2(i,j,4)-.5)*.3+.35*(vn(X*.03,Y*.05,12)-.5)-np.where((p==0)|(q==0),.8,0)+np.where((p==1)|(q==1),.3,0)
        if inl: m=(np.minimum(p,s-p)<3)&(np.minimum(q,s-q)<3);r,t=mix(r,t,m,inl,.1)
        return r,t,0
    return f
def papan(rn='oak',d=-.8): return wood(rn,'x',d,15,3,.7)
def semen(X,Y,lx,lv,w,h,w3=None):
    t=-1.5+.7*(vn(X*.015,Y*.03,5)-.5)+.3*(h2(X,Y,3)-.5);o=np.clip((vn(X*.012,Y*.024,31)-.62)*5,0,1);j=(X%160<1)|(Y%120<1);return full(X,'metal'),t-.6*o-np.where(j,.7,0)+np.where((X%160==1)|(Y%120==1),.3,0),0
def ruang(w_,f_,ceil=('white','gold')): g.obj(0);g.front(0,W,0,WH,0,w_,False);g.top(0,W,0,D,0,f_,False);g.obj(2);g.cube(0,0,115,W,6,5,(ceil[0],.2),(ceil[1],.3))
def depan(rn,ed,txt='KELUAR',mr='rose',me='gold'): kopitiam_mat(DX-38,DX+38,D-22,D-3,mr,me,txt);frontwall(DX-40,DX+40,rn,ed)
def konter(x0,x1,y0,rn,tp='white',h=30,d=20,strip=18,ed='gold'):
    g.obj();g.cube(x0,y0,0,x1-x0,d,h,lambda X,V,lx,lv,w,hh,w3=None:(np.where((lx<6)|(lx>w-7)|(lv<5)|(lv>hh-6),R(ed),R(rn)),.3+.4*S(lx*2*pi/(strip*K)),0),(tp,.5));g.obj(2);g.cube(x0-3,y0-3,h,x1-x0+6,d+5,3,(ed,.2),(tp,.5));solid(x0-3,x1+3,y0-3,y0+d+2,h+3)
def rakd(x0,x1,zs,rn='oak',dp=13,z1=100,back_=('cream',-.6)):
    g.obj();g.front(x0,x1,3,z1,1.5,back_)
    for z in zs: g.obj();g.cube(x0,1.5,z-2.2,x1-x0,dp,2.2,wood(rn,'x',.3))
    for x in(x0-2.5,x1): g.obj();g.cube(x,1,0,2.5,dp+2,z1,wood(rn,'z',.1),(rn,.6))
    g.obj();g.cube(x0-2.5,1,z1,x1-x0+5,dp+2,2.5,wood(rn,'x',.4));solid(x0-3,x1+3,0,dp+4,z1)
def dus(x0,x1,z,Y,cols,hm=11,seed=0,w=(6,11)):
    rs=np.random.RandomState(seed);x=x0;i=0
    while x<x1-w[0]:
        b=min(rs.randint(*w),x1-x);h=hm*rs.uniform(.65,1);c=cols[rs.randint(len(cols))];g.obj();g.cube(x,Y-7,z,b-.8,7,h,(c,.2),(c,.7));g.front(x+1,x+b-1.8,z+h*.35,z+h*.72,Y+.1,(('white' if c!='white' else cols[i%len(cols)]),.3),False);x+=b;i+=1
def sofa1(x0,x1,y,rn,rt,n=2):
    w=x1-x0;g.obj();g.cube(x0,y+6,0,w,26,15,(rn,.1),(rt,.4));g.cube(x0,y,0,w,9,36,(rn,.3),(rt,.6));[g.cube(x,y+2,0,9,31,24,(rn,.2),(rt,.6)) for x in(x0-5,x1-4)]
    for i in range(n): a=x0+6+i*(w-12)/n;g.obj(3);g.top(a+1,a+(w-12)/n-1,y+10,y+31,16,cloth(rt,.5));g.front(a+1,a+(w-12)/n-1,17,33,y+9.3,cloth(rt,.1))
    solid(x0-5,x1+5,y,y+33,18)
def lamp_(x,y,z=100,rn='gold'): g.gr=LAMPG;lanternh(x,y,z,rn,.8,WH+6);g.gr=0
def dress(x,z,rn,Y,h):
    def f(X,V): q=(V-(Y-z-h))/h;hw=np.where(q<.3,3.6-1.2*np.abs(q-.05),2.7+6.6*np.clip(q-.3,0,1)**.9);return (np.abs(X-x)<hw)&(q>0)&(q<1),rn,3.8+1.1*S((X-x)*(1.7-.7*q)*1.2)-.4*(X>x)+.6*(np.abs(q-.3)<.03)
    g.obj();g.paint(x-12,x+12,Y-z-h,Y-z,f,Y)
def gantung(x0,x1,y,cols,z=76,h=44,seed=0):
    for x in(x0,x1): g.obj();g.sdf((x-5,x+5,y-7,y+7,0,z+4),[(cap((x,y,1),(x,y,z),1.3),('gold',.4),1.5),(cap((x,y-6,1),(x,y+6,1),1.2),('gold',.3),1.5)])
    g.obj();g.line((x0,y-z),(x1,y-z),1.8,'gold',4.8,y+.2);n=int((x1-x0-14)/10.5)
    for i in range(n+1): x=x0+8+i*(x1-x0-16)/max(1,n);d=(i*7+seed)%3*4;g.line((x,y-z),(x,y-z+6),.8,'metal',5,y+.3);dress(x,z-h-8+d,cols[(i+seed)%len(cols)],y+.5+i*.05,h-d)
    solid(x0-3,x1+3,y-7,y+7,z)
def kaca(x0,x1,z0,z1,Y=3,rn='gold',em=.1): g.obj();g.front(x0-4,x1+4,z0-4,z1+4,Y,(rn,.3));g.obj(0);g.front(x0,x1,z0,z1,Y+.3,lambda X,V,lx,lv,w,h,w3=None:(full(X,'blue'),.6+.6*(lv/h)+.9*(np.abs(np.mod(lx+lv*.8,80)-26)<6)+.5*(np.abs(np.mod(lx+lv*.8,80)-40)<2),em),False)
def tirai(x0,x1,z0,z1,y,rn,rod='gold'):
    g.obj();g.cube(x0-4,y-3,z1,x1-x0+8,3,2.5,(rod,.4));n=int((x1-x0)/9)
    for i in range(n): x=x0+i*(x1-x0)/n;b=(x1-x0)/n;g.obj(3);g.paint(x,x+b+.4,y-z1,y-z0,lambda X,V:(np.abs(X-x-b/2)<b/2+.3,rn,3.7+1.*S((X-x)*6.28/b)-.3*((V-y+z1)>z1*.9)),y+.1*(i%2))
def mannequin(x,y,rn,hat=None):
    g.obj();g.sdf((x-9,x+9,y-7,y+7,0,82),[(cyl((x,y,0),7.5,2,.8,.75),('walnut',.4),1.5),(cap((x,y,2),(x,y,26),1),('gold',.4),1.5),(ell((x,y,70),(4.3,4,5.2)),('cream',.3),1.5),(cap((x,y,60),(x,y,66),1.7),('cream',.2),1)])
    dress(x,17,rn,y+4,45);g.obj();g.sdf((x-9,x+9,y-4,y+5,42,62),[(ell((x,y,55),(6.2,4,5.6)),(rn,.4),1.5)])
    if hat: g.obj();g.sdf((x-9,x+9,y-8,y+8,70,80),[(ell((x,y,73),(8,7,1.2)),(hat,.3),1.5),(ell((x,y,75),(4.4,4.2,3.4)),(hat,.5),1.5)])
    solid(x-7,x+7,y-5,y+6,70)
def toples(x,y,z,rn,lid='gold',r=4,h=11): kjar(x,y,z,r,h,rn,lid)
def ubinframe(x,z,w,h,k): frame(x,z,w,h,'walnut',scene(k))
def mesin(x,y,rn,sd,w=34,h=44,top=True):
    """front loader with laundry turning behind the glass"""
    g.obj();g.cube(x,y,0,w,22,h,('white',.2),('white',.6));g.front(x+2,x+w-2,h-10,h-2,y+22.1,('metal',.9),False);cx=x+w/2;cz=h*.42
    def f(X,V):
        d=np.hypot(X-cx,V-(y+22.2-cz));a=np.arctan2(V-(y+22.2-cz),X-cx);s=vn(np.cos(a)*3+d*.3+sd,np.sin(a)*3+sd*2,sd);c=np.where(s<.38,R(rn),np.where(s<.62,R('white'),R('blue')));return d<12.5,np.where(d>9.6,R('metal'),c),np.where(d>9.6,5-.25*(V-(y+22-cz))*.4,2.9+1.6*s+1.2*((X-cx+V-(y+22.2-cz)+9)**2<5))
    g.obj(3);g.paint(cx-13,cx+13,y+22.2-cz-13,y+22.2-cz+13,f,y+22.3);g.ball(x+7,y+22.4-h+6,1.9,'blue',5,y+22.6);g.front(x+13,x+w-7,h-8,h-4,y+22.3,('teal',1.4),False);solid(x,x+w,y,y+23,h)
def motorlift(x,y):
    g.obj();g.cube(x-44,y-12,0,88,26,8,('metal',-.8),lambda X,Y,lx,lv,w,h,w3=None:(np.where((lx//8+lv//8)%2==0,R('orange'),R('black')),np.where(np.minimum(lv,h-1-lv)<5,.2,-9)*1. if False else .1-.3*((lx+lv)%4==0),0));solid(x-46,x+46,y-13,y+15,30)
def karpet(x0,x1,y0,y1,rn,ed,motif='gold'):
    def f(X,Y,lx,lv,w,h,w3=None):
        e=np.minimum(np.minimum(lx,w-1-lx),np.minimum(lv,h-1-lv));r=full(X,rn);t=-.8+.16*((lx+lv)%2)+.3*(vn(X*.05,Y*.07,3)-.5);u=np.abs(np.mod(lx,44)-22)+np.abs(np.mod(lv,30)-15)*1.5;r,t=mix(r,t,(u<12)&(u>9),motif,-.5);r,t=mix(r,t,u<4,ed,-.2);r,t=mix(r,t,e<12,ed,-.6+.2*((lx//3+lv//3)%2));r,t=mix(r,t,(e>=5)&(e<7),motif,-.1);return r,t,0
    g.obj(0);g.top(x0,x1,y0,y1,.6,f,False)
def mawar(x,y,rn='rose',sd=1,pr='terra',s=1.):
    pot(x,y,0,7*s,10*s,pr,'band');bush(x,y,10*s,15,17*s,3.4,'leaf',1.3,sd,3.2,.6);rs=np.random.RandomState(sd)
    for i in range(7): a=rs.uniform(-1.3,1.3);q=rs.uniform(8,18)*s;flower(x+np.sin(a)*q*.8,y-10*s-np.cos(a)*q-3,rs.uniform(2.3,3.3),rn if i%4 else 'white',y+3+i*.05,'gold',6,4.6)
    solid(x-7,x+7,y-5,y+5,26)
# ---------------------------------------------------------------- the rooms
if NAME=='mandi':
    ruang(dinding('mint',.5,None,'white',46,'rose',0,18),petak('white','teal',24,-1.,'rose'),('white','rose'))
    # water tank in tiles, with the dipper afloat
    g.obj();g.cube(8,3,0,84,44,30,lambda X,V,lx,lv,w,h,w3=None:(np.where((X//14+V//14)%2==0,R('blue'),R('white')),.1-np.where((X%14==0)|(V%14==0),.8,0),0),('white',.3));g.obj(0)
    g.top(13,87,8,42,30.2,lambda X,Y,lx,lv,w,h,w3=None:(full(X,'teal'),1.1+.9*S(X*.09+3*vn(X*.05,Y*.08,3))*S(Y*.16+2*vn(X*.04,Y*.06,7))-np.where(lv<8,1.3,0),.03),False);solid(8,92,0,48,31)
    g.obj();g.sdf((52,82,16,38,28,38),[(sub(cyl((62,27,29),6.4,6,.8,.8),cyl((62,27,31),5.2,6,.4,.8)),('pink',.4),1.5),(cap((68,27,33),(80,29,34),1.3),('pink',.4),1.5)]);g.obj();g.sdf((26,42,20,34,28,39),[(ell((34,27,31),(5,4,3)),('yellow',.5),2),(ell((31,26,35),(2.9,2.7,2.7)),('yellow',.7),2),(ell((27.8,27,34.4),(1.6,1.2,.7)),('orange',.5),1)]);g.obj(3);g.ball(30,28.4-36,.6,'black',1,30)
    g.obj();g.sdf((16,26,0,14,42,56),[(cap((21,1,50),(21,10,50),1.5),('metal',.9),2),(cap((21,10,50),(21,11,44),1.4),('metal',.9),2),(ell((21,5,53.5),(3,1.3,1.3)),('rose',.4),1.5)])
    # shower corner
    g.obj();g.sdf((118,142,0,24,60,112),[(cap((130,2,62),(130,2,104),1.1),('metal',.9),2),(cap((130,2,104),(130,13,106),1.1),('metal',.9),2),(cyl((130,14,101.5),6.5,2.4,.6,.8),('metal',1),2)]);g.obj();g.ball(130,4-62,2.6,'rose',5,5);g.obj(0);g.top(102,158,4,50,.4,lambda X,Y,lx,lv,w,h,w3=None:(full(X,'blue'),-.6+.4*((lx//6+lv//6)%2)-np.where(np.hypot(lx-w/2,(lv-h*.3)*1.4)<7,2.,0),0),False)
    tirai(140,160,6,100,50,'pink');g.obj();g.cube(100,46,100,62,2.5,2.5,('gold',.4));g.obj();g.cube(100,0,100,2.5,48,2.5,('gold',.4));g.obj();g.cube(104,1,40,18,7,2,('white',.5));bottle(108,6,42,2.5,9,'rose','gold');bottle(115,6,42,2.5,11,'leaf','white')
    # basin and mirror
    kaca(178,214,62,98,3,'rose');g.gr=BULBS;[g.ball(x,4-104,2.,'glow',6,5,1.) for x in(182,196,210)];g.gr=0
    g.obj();g.sdf((172,222,2,30,0,44),[(box((196,13,37),(21,11,4),2.5),('white',.5),1.5),(cap((196,8,2),(196,8,34),5),('white',.2),1)]);g.obj(0);g.top(182,210,8,21,41.3,lambda X,Y,lx,lv,w,h,w3=None:(full(X,'blue'),.6-2*(np.hypot((lx-w/2)/w,(lv-h/2)/h)<.06)+.5*(lv/h),0),False);g.obj();g.sdf((192,200,2,14,40,54),[(cap((196,4,41),(196,4,50),1.2),('metal',.9),2),(cap((196,4,50),(196,11,48),1.2),('metal',.9),2)])
    g.obj();g.cube(170,0,56,52,7,1.8,('white',.5),('gold',.3)) if 0 else None;mug(182,9,41.4,2.4,5,'pink');[g.line((181+i*2,9-45),(180+i*3.4,9-54),.9,c,4.6,10) for i,c in enumerate(('rose','teal'))];bottle(210,9,41.4,2.1,8,'lilac','white');solid(174,218,0,25,44)
    # toilet
    g.obj();g.sdf((232,264,0,36,0,48),[(box((248,7,32),(12,5,11),2),('white',.5),1.5),(smin(3,cyl((248,19,0),7.5,12,1.5,.9),ell((248,21,15),(11.5,11,5))),('white',.3),1.5),(ell((248,21,19),(11.8,11.2,1.6)),('rose',.5),1.5)]);g.obj(3);g.ball(248,12.6-40,1.4,'metal',5.4,13);solid(234,262,0,34,44)
    g.obj();g.cube(226,0,70,40,8,2,wood('oak','x',.4));succ(234,5,72,4.4);pot(234,5,72,3,4,'white');[ob() or g.cube(244+0*i,1,72+i*3.4,18,6.5,3.2,(c,.3),(c,.7)) for i,c in enumerate(('pink','cream','mint'))]
    # towels, hamper, duck mat, tub for Oyen
    g.obj(3);g.line((268,2-84),(296,2-84),1.2,'gold',5,2.5);[(g.obj(),g.front(x,x+11,48+d,85,3,lambda X,V,lx,lv,w,h,w3=None:(np.where((lv>6)&(lv<12),R('white'),R(c)),.1+.4*S(lx*.5),0))) for x,c,d in((270,'rose',0),(283,'blue',6))]
    g.obj();g.sdf((268,298,40,70,0,36),[(cyl((283,55,0),10.5,26,1,.85,12),lambda X,V,lx,lv,w,h,w3:(full(w3[0],'oak'),.7*S(np.arctan2(w3[1]-55,w3[0]-283)*16+pi*np.floor(w3[2]/2))*np.abs(S(w3[2]/2*pi))+.1,0),1),(ell((281,55,26),(8,6.5,4)),('rose',.4),1),(ell((288,57,27),(5,4.5,3.4)),('white',.4),1)]);solid(271,295,45,65,28)
    g.obj(0);g.paint(170,228,37,67,lambda X,V:(np.hypot((X-199)/27,(V-52)/14)<1,np.where(np.hypot((X-199)/27,(V-52)/14)<.84,R('pink'),R('white')),3.9+.25*((np.round(X*2)+np.round(V*2))%2)),.8,True,(0,0,1))
    def bak(x,y): g.obj();g.sdf((x-27,x+27,y-18,y+18,0,16),[(sub(cyl((x,y,0),21,13,1.5,.72,24),cyl((x,y,2.5),19.5,14,1,.72,22.5)),('yellow',.3),1.5),(cyl((x,y,1),21,8,.5,.72),('blue',.9),1)]);[ob(3) or g.ball(x+np.cos(i*1.9)*(6+i*1.6),y-10+np.sin(i*2.3)*5,2.2+(i%3)*.7,'white',5.2,y+4+i*.1) for i in range(8)];solid(x-24,x+24,y-15,y+15,14)
    bak(44,112);plantpot(18,156,'white','band',5,7);depan('teal','white','MANDI','teal','white')
elif NAME=='butik':
    ruang(dinding('cream',.5,'lilac','rose',34,'gold',22),papan('oak',-.5),('white','gold'));karpet(150,330,92,186,'maroon','rose')
    gantung(24,118,18,('maroon','pink','cream','blue','white','lilac','rose'),78,46,0);gantung(364,458,18,('teal','lilac','maroon','gold','pink','black','cream'),78,46,2)
    kaca(134,172,10,102,3,'gold');g.obj(3);[g.ball(153+a,3.6-107-b,1.8,'gold',5,4) for a,b in((-9,-1),(0,1),(9,-1))]
    g.obj();g.cube(190,0,98,104,18,13,('maroon',.1),('gold',.4));tirai(192,240,3,98,18,'rose');tirai(244,292,3,98,18,'rose');solid(190,294,0,19,96);letter('RUANG GANTI',242,104,18.3,12,'gold',5.6)
    rakd(308,350,(6,32,58,80),'walnut',13,98,('pink',-.2));[(bag(x,z,13,13,c,13)) for x,z,c in((310,32,'maroon'),(330,32,'gold'),(312,58,'teal'),(331,58,'rose'))];[ob() or g.sdf((x-7,x+7,5,15,80,92),[(ell((x,10,81.4),(6.6,5,1)),(c,.3),1.5),(ell((x,10,84),(3.8,3.4,3.4)),(c,.5),1.5)]) for x,c in((319,'cream'),(338,'rose'))];[ob() or g.cube(311+i*9,5,6,7.6,8,12+i%2*4,(c,.3),(c,.7)) for i,c in enumerate(('pink','lilac','white','mint'))]
    mannequin(188,74,'maroon','cream');mannequin(292,74,'lilac');konter(372,458,106,'rose');till(440,118,33,'white');g.obj();g.cube(384,112,33,22,13,8,('rose',.3),('pink',.5));g.front(394,397,33,41,125.1,('gold',.6),False);g.front(384,406,36,38.5,125.2,('gold',.6),False)
    pot(418,118,33,4.5,7,'white','band');[flower(418+np.cos(a)*6,118-51+np.sin(a)*4,3,c,126+i*.1,'gold',5,4.7) for i,(a,c) in enumerate(((0,'pink'),(1.3,'white'),(2.6,'maroon'),(3.9,'pink'),(5.2,'white')))]
    sofa1(30,116,146,'rose','pink');g.obj();g.sdf((138,168,150,176,0,18),[(box((153,163,8),(12,9.5,7.5),3),('lilac',.4),1)]);solid(141,165,153,173,16);plantpot(20,116,'white','band',3,9);plantpot(466,206,'white','band',7,9);depan('rose','white','SELAMAT DATANG')
elif NAME=='laundry':
    ruang(dinding('white',.5,None,'blue',40,'teal',0,20),petak('blue','white',32,-1.),('white','teal'))
    for i,c in enumerate(('pink','maroon','teal','yellow','lilac')): mesin(16+i*37,3,c,i*3+1)
    for i,c in enumerate(('rose','blue','leaf')): mesin(16+i*37,3,c,i*5+2) if 0 else None
    g.obj();g.cube(14,0,58,190,12,2.4,('teal',.2),('white',.5));[bottle(22+i*12,8,60.4,3.6,11+(i%3)*2,c,('white','yellow')[i%2],i%2) for i,c in enumerate(('blue','pink','lilac','leaf','blue','rose','yellow','teal','pink','lilac','blue','leaf','rose','teal','pink'))]
    g.gr=SGN;g.obj();g.cube(58,1,86,100,3,20,('teal',-.2),('white',.5));letter('CUCI  ·  SETRIKA',108,96,4.6,14,'white',6,None,.5);g.gr=0
    gantung(230,322,16,('white','blue','pink','cream','maroon','white'),80,46,1);[ob(3) or g.paint(x-9,x+9,18-74,18-20,lambda X,V:((np.abs(X-x)<8)&(np.abs(np.abs(X-x)-7.4)<.5)|(np.abs(X-x+V*.35+20)<.7)&(np.abs(X-x)<7),'white',5.6),19) for x in(246,268,290,311)]
    rakd(340,428,(6,34,62,86),'oak',14,100,('white',-.4));[folded(344+i*21,z,cs,18,13.5) for z,cs3 in((6,(('pink','white','rose'),('blue','white','teal'),('cream','oak','white'),('lilac','pink','white'))),(34,(('white','blue','white'),('maroon','rose','pink'),('leaf','mint','white'),('white','cream','gold'))),(62,(('teal','white','blue'),('white','pink','lilac'),('yellow','white','orange'),('navy','blue','white')))) for i,cs in enumerate(cs3)]
    konter(300,420,92,'teal','white',30,20,18,'white');till(400,104,33,'white');g.obj();g.sdf((318,344,94,112,33,46),[(cyl((331,103,33),9.5,3,.6,.7),('metal',.8),1.5),(cyl((331,103,37.5),11,1.6,.5,.7),('metal',1.1),1.5),(cap((331,103,35),(331,103,38),2),('metal',.5),1)]);g.front(325,337,34,37,112.5,('navy',.2),False)
    # ironing board, baskets, waiting bench
    g.obj();g.sdf((26,112,118,142,0,34),[(ell((70,130,28.5),(38,9.5,1.7)),cloth('pink',.4),1),(cap((48,130,27),(86,130,1),1.1),('metal',.8),1.5),(cap((90,130,27),(52,130,1),1.1),('metal',.8),1.5)]);g.obj();g.sdf((80,104,122,138,29,42),[(ell((91,130,32),(8.5,4.4,3)),('blue',.4),2),(cap((86,130,37),(96,130,37),1.4),('navy',.6),1.5),(cap((87,130,34),(86,130,37),1.1),('navy',.5),1)]);solid(34,106,122,138,30)
    for x,y,c in((150,120,'yellow'),(176,132,'pink')): g.obj();g.sdf((x-16,x+16,y-12,y+12,0,26),[(cyl((x,y,0),9.5,14,1,.8,12.5),lambda X,V,lx,lv,w,h,w3,c=c:(full(w3[0],c),.2-1.2*((np.mod(np.arctan2(w3[1]-y,w3[0]-x)*9,1)<.35)&(np.mod(w3[2],4)<2.4)),0),1),(ell((x-3,y,15),(7,6,5)),('white',.5),1),(ell((x+5,y+1,15),(5.5,5,4)),('blue',.5),1)]);solid(x-11,x+11,y-8,y+9,20)
    bench(84,186,66,'oak');plantpot(424,190,'white','band',5,9);plantpot(18,176,'white','band',8,8);depan('blue','white','LAUNDRY','blue','white')
elif NAME=='apotek':
    ruang(dinding('white',.6,None,'mint',34,'leaf',0,24),petak('white','mint',36,-.8,'leaf'),('white','leaf'))
    C=('white','blue','leaf','rose','teal','orange','white','lilac','yellow')
    for j,(a,b) in enumerate(((16,110),(118,212))):
        rakd(a,b,(6,26,46,66,84),'white',13,102,('mint',-.3))
        for i,z in enumerate((6,26,46,66,84)):
            if (i+j)%3==1: [bottle(a+7+q*10,8,z,3,10+(q%3)*1.5,C[(q*2+i)%9],'white',q%2) for q in range(int((b-a-4)/10))]
            else: dus(a+2,b-2,z,13,C,15,i*7+j)
    g.gr=SGN;g.obj();g.cube(226,1,58,72,4,46,('leaf',.1),('white',.5));g.front(256,268,64,98,5.2,('white',.9,.5),False);g.front(245,279,75,87,5.3,('white',.9,.5),False);g.gr=0;letter('APOTEK SEHAT',262,50,2,11,'leaf',2.6)
    poster_=lambda x,z,c,a,b:(g.obj(),g.front(x,x+34,z,z+42,1.6,(c,.4)),letter(a,x+17,z+31,1.9,10,'white',6),letter(b,x+17,z+20,1.9,8,'white',6),g.obj(0),heart(x+17,2.4,z+9,4.5,'rose'))
    poster_(312,52,'teal','CUCI','TANGAN');poster_(354,52,'rose','MINUM','AIR PUTIH')
    konter(232,404,68,'mint','white',30,22,26,'white');g.obj(0);g.front(240,330,5,26,90.2,lambda X,V,lx,lv,w,h,w3=None:(full(X,'blue'),.5+.5*(lv/h)+.6*(np.abs(np.mod(lx+lv,60)-20)<5),.05),False);dus(244,326,6,90.6,C,11,77);till(384,80,33,'white');g.obj();g.sdf((336,362,70,90,33,48),[(cyl((349,80,33),7,2,.5,.7),('metal',.8),1.5),(cap((349,80,34),(349,80,45),1),('metal',.8),1.5),(cap((340,80,44),(358,80,44),.9),('gold',.6),1.5),(ell((340,80,39),(4.5,3.4,1)),('gold',.5),1.5),(ell((358,80,40),(4.5,3.4,1)),('gold',.5),1.5)])
    [bottle(244+i*9,80,33,2.8,10+i%2*3,c,'white') for i,c in enumerate(('orange','leaf','rose','blue','yellow'))]
    g.obj();g.cube(24,96,0,22,20,5,('metal',.2),('black',.4));g.obj();g.cube(33,96,5,4,4,50,('metal',.8));g.obj(3);g.ball(35,101-62,9,'white',5,101);g.ball(35,101-62,6.8,'blue',5.4,101.2);g.line((35,101-62),(39,101-66),.9,'maroon',3,101.5);solid(23,47,95,117,50)
    for i in range(3): chair(70+i*30,160,'leaf','metal',1)
    g.obj();g.cube(190,140,0,26,16,18,('white',.3),('white',.6));[ob() or g.cube(193+i*2,142+i*3,18+i*1.2,14,9,1.2,(c,.4),(c,.8)) for i,c in enumerate(('blue','rose','yellow'))];solid(189,217,139,157,18)
    plantpot(402,188,'white','band',4,9);plantpot(18,188,'white','band',9,9);depan('mint','white','SEMOGA SEHAT','leaf','white')
elif NAME=='fotokopi':
    ruang(dinding('yellow',.55,'cream','oak',34,'walnut',16),petak('cream','sand',40,-1.,'walnut'),('white','walnut'))
    def copier(x,y):
        g.obj();g.cube(x,y,0,46,26,34,('white',-.1),('white',.5));g.front(x+3,x+43,4,15,y+26.1,('metal',.8));g.front(x+3,x+43,17,28,y+26.1,('metal',.8));[g.front(x+18,x+28,z,z+1.6,y+26.3,('black',.3),False) for z in(10,23)];g.obj();g.cube(x+2,y+1,34,32,22,6,('metal',.3),('white',.3));g.cube(x+1,y,40,34,22,4,('black',.5),('black',1.));g.obj();g.cube(x+36,y+13,34,10,11,7,('metal',.2),('navy',.6));g.obj(3);[g.ball(x+38.5+i*2.6,y+20-41,.9,c,5,y+24.5) for i,c in enumerate(('leaf','rose','blue'))]
        g.gr=LAMPG;g.obj(0);g.front(x+4,x+32,37.6,39.6,y+23.2,('glow',1,.8),False);g.gr=0;g.obj();g.cube(x-9,y+6,24,9,16,1.5,('white',.5),('white',.9));solid(x-9,x+46,y,y+27,42)
    copier(28,4);copier(92,4);g.obj();g.cube(20,0,62,124,13,2.4,wood('oak','x',.3))
    for i in range(9):
        x=24+i*13;n=3+(i*5)%4;[ob() or g.cube(x,3,64.4+q*3,11.5,9,2.7,('white',.4),('white',.8)) for q in range(n)]
        if i%3==0: g.front(x,x+11.5,64.4,64.4+n*3,12.2,(('blue','pink','yellow','leaf')[i%4],.3,0),False)
    g.gr=SGN;g.obj();g.cube(30,1,84,106,3,22,('maroon',.1),('gold',.4));letter('PRINT · JILID',83,95,4.6,17,'white',6.2,None,.5);g.gr=0
    rakd(160,256,(6,30,54,78),'oak',14,100,('cream',-.5));[books(162,13.5,z,[(5+((i+q)%3),17-(i*3+q)%5,('maroon','navy','leaf','walnut','teal','gold')[(i*q+q)%6],.1) for i in range(14)],9,q) for q,z in((1,6),(2,54))];dus(162,254,30,13,('white','cream','blue','yellow'),18,4,(10,18));[ob() or g.sdf((x-5,x+5,5,14,78,92),[(cyl((x,9,78),3.6,8,.5,.8),(c,.4),1.5)]+[(cap((x+a,9,84),(x+a*1.8,9+b,91),.6),(d,.4),2) for a,b,d in((-1.5,0,'rose'),(0,1,'blue'),(1.5,-.5,'leaf'))]) for x,c in((172,'teal'),(190,'rose'),(208,'gold'),(226,'navy'),(244,'leaf'))]
    board(276,398,48,104,1.6,'white','walnut',.2);letter('Skripsi',337,92,2.1,16,'maroon',3);letter('hitam putih 300',337,76,2.1,11,'navy',2.5);letter('jilid 15 menit',337,64,2.1,11,'navy',2.5);letter('revisi: semangat!',337,54,2.1,9,'rose',3)
    g.obj();g.cube(292,3,0,92,26,26,wood('walnut','x',.1),wood('oak','x',.5));g.obj();g.cube(300,8,26,34,3,22,('black',.4));g.front(302,332,29,46,11.2,lambda X,V,lx,lv,w,h,w3=None:(np.where((lv//5)%2==0,R('blue'),R('white')),.6,.4),False);g.obj();g.cube(298,18,26,34,8,1.6,('white',.4),('metal',.9));g.obj();g.cube(348,8,26,28,16,11,('white',.1),('white',.5));g.front(352,372,28,31,24.2,('black',-.2),False);solid(291,385,0,30,46)
    konter(232,392,96,'oak','white',30,20,22,'walnut');till(372,108,33,'black');g.obj();g.cube(246,101,33,30,14,7,('metal',.2),('metal',.7));g.sdf((244,280,100,116,40,52),[(cap((250,108,41),(274,108,49),1.4),('black',.6),1.5)]);[ob() or g.cube(292,100+0*i,33+i*1.6,22,15,1.5,(c,.4),(c,.8)) for i,c in enumerate(('white','navy','white','maroon'))];[ob() or g.sdf((x-5,x+5,102,112,33,46),[(cyl((x,107,33),3.4,7,.5,.8),('rose',.4),1.5)]+[(cap((x+a,107,38),(x+a*1.8,107+b,45),.6),(d,.4),2) for a,b,d in((-1.5,0,'yellow'),(0,1,'blue'),(1.5,-.5,'leaf'))]) for x in(334,)]
    for i in range(3): stool(50+i*34,120,('maroon','blue','leaf')[i])
    g.obj();g.cube(40,140,0,94,24,22,wood('oak','x',0),wood('oak','x',.5));[ob() or g.cube(x,y,22,15,11,1.2+i%3,(c,.4),('white',.9)) for i,(x,y,c) in enumerate(((46,143,'white'),(66,148,'navy'),(90,144,'white'),(112,147,'maroon')))];solid(39,135,139,165,22);plantpot(402,186,'white','band',5,9);depan('oak','walnut','SELAMAT DATANG','maroon','gold')
elif NAME=='kue':
    ruang(dinding('cream',.5,'rose','terra',34,'gold'),petak('terra','cream',40,-1.1,'gold'),('oak','gold'))
    rakd(18,128,(6,32,58,80),'walnut',14,100,('cream',-.5))
    for j,z in enumerate((32,58,80)): [toples(27+i*18.5,9,z,('gold','terra','cream','maroon','leaf','pink')[(i*2+j)%6],('maroon','gold','leaf')[(i+j)%3],6,15) for i in range(6)]
    [ob() or g.sdf((x-14,x+14,4,16,6,20),[(cyl((x,10,6),11,5,1,.55,12.5),lambda X,V,lx,lv,w,h,w3:(full(w3[0],'oak'),.7*S(w3[0]*1.5)*S(w3[2]*2)+.2,0),1)]+[(ell((x+a*5,10,12),(3.4,3,2.4)),(c,.3),1.5) for a,c in((-1.5,'leaf'),(0,'gold'),(1.5,'leaf'))]) for x in(36,74,110)]
    g.gr=SGN;g.obj();g.cube(146,1,78,148,4,26,('maroon',.1),('gold',.4));letter('Kue Khas Aceh',220,91,5.4,23,'gold',5.6,None,.5,OB);g.gr=0
    pframe_=lambda x,z,k:frame(x,z,26,22,'walnut',scene(k));pframe_(150,44,'sea');pframe_(264,44,'candi')
    g.obj();g.cube(186,3,0,68,24,54,('metal',.1),('metal',.6));g.gr=LAMPG;g.front(193,247,10,30,27.2,lambda X,V,lx,lv,w,h,w3=None:(np.where((lv>6)&(lv<9)|(lv>20)&(lv<23),R('metal'),R('glow')),np.where((lv>6)&(lv<9)|(lv>20)&(lv<23),.4,-1.4+.8*(lv/h)),.45),False);g.gr=0;g.front(193,247,33,35,27.5,('metal',1.4),False);[g.ball(198+i*11,27-46,2,'black',3.5,28) for i in range(5)];solid(185,255,0,28,54)
    # long glass cabinet
    def etalase(x0,x1,y,cs):
        g.obj();g.cube(x0,y,0,x1-x0,26,12,wood('walnut','x',.1),('white',.5));g.obj();g.cube(x0,y,12,x1-x0,22,1.4,('white',.5));n=int((x1-x0-8)/17)
        for i in range(n):
            x=x0+12+i*17;c,k=cs[i%len(cs)]
            for q in range(3):
                X_=x-4+(q%2)*7;Yq=y+6+q*6;g.obj(3)
                if k=='ikan': g.sdf((X_-6,X_+6,Yq-4,Yq+4,13,19),[(ell((X_,Yq,15),(4.2,2.6,1.7)),(c,.5),1.5),(ell((X_+4.6,Yq,15),(1.6,2.3,1.1)),(c,.2),1)])
                elif k=='daun': g.obj();g.cube(X_-4.4,Yq-2.4,13.4,9,5,2.6,('leaf',.2),('leaf',.7))
                elif k=='putih': g.obj();g.sdf((X_-6,X_+6,Yq-4,Yq+4,13,20),[(cyl((X_,Yq,13.4),4.6,3.6,1,.8),('white',.7),1.5),(ell((X_,Yq,17.6),(1.8,1.5,1)),('pink',.5),1.5)])
                else: g.sdf((X_-6,X_+6,Yq-4,Yq+4,13,19),[(ell((X_,Yq,15),(4.3,3,2)),(c,.4),1.5)])
        g.obj(3);g.front(x0,x1,13,34,y+26,lambda X,V,lx,lv,w,h,w3=None:(full(X,'white'),np.full(X.shape,1.),0),False) if 0 else None
        for x in(x0,x1-1.4): g.obj();g.cube(x,y+22,12,1.4,1.4,24,('gold',.4))
        g.obj();g.cube(x0-1,y-1,35,x1-x0+2,26,2.4,('gold',.2),('white',.6))
        for a in range(3): xx0=x0+14+a*(x1-x0)/3;g.obj(0);g.paint(xx0-6,xx0+10,y+24-34,y+24-14,lambda X,V:(np.abs(X-xx0+(V-y)*.5)<1.1,'white',6),y+24.5,True)
        solid(x0,x1,y-1,y+27,38)
    etalase(150,322,74,(('terra','bulat'),('oak','ikan'),('leaf','daun'),('white','putih'),('gold','bulat'),('maroon','bulat')));till(302,86,37.4,'black');toples(168,86,37.4,'gold','maroon',5,13);toples(184,88,37.4,'cream','leaf',5,13)
    rakd(352,442,(6,34,62),'walnut',14,84,('cream',-.5));[ob() or g.cube(356+i*28,3,z,24,10,13,(c,.2),(c,.7)) or g.front(356+i*28,380+i*28,z+4,z+9,13.2,('gold',.5),False) or flower(368+i*28,13.4-z-6.5,2.6,'white',13.6) for j,z in enumerate((6,34,62)) for i,c in enumerate((('maroon','leaf','rose'),('teal','maroon','gold'),('rose','navy','maroon'))[j])]
    diner(74,150,58,34,'oak','walnut',lambda x,y,z:(plate(x-13,y,z),g.obj(3),[g.ball(x-15+i*4,y-z-3,2.,'gold',4.6,y+4) for i in range(2)],mug(x+14,y+2,z,3,6,'white')));chair(36,152,'terra','walnut',-1);chair(112,152,'terra','walnut',1)
    g.obj();g.cube(360,120,0,64,22,26,wood('oak','x',0),wood('oak','x',.5));g.obj();g.sdf((368,392,122,140,26,38),[(sub(ell((380,131,31),(10,7.5,6)),ell((380,131,35),(9,6.6,6))),('tin',.4),2)]);g.obj();g.sdf((396,422,124,138,26,34),[(cap((400,131,29),(418,131,29),2.3),('oak',.5),1.5),(cap((396,131,29),(422,131,29),.9),('walnut',.5),1)]);solid(359,425,119,143,30)
    plantpot(444,196,'terra','zig',5,9);plantpot(18,196,'terra','zig',8,9);depan('terra','gold','SILAKAN MASUK','maroon','gold')
elif NAME=='bengkel':
    ruang(dinding('metal',.3,None,'navy',40,'orange',0,0),semen,('black','orange'))
    # tool wall
    board(20,150,50,104,1.6,'orange','black',-.9);rs=np.random.RandomState(4)
    for i in range(11):
        x=29+i*11.2;k_=i%4;Y=3;g.obj(3)
        if k_==0: g.line((x,Y-92),(x,Y-66),2.2,'metal',5,Y);g.ball(x,Y-93,3,'metal',5,Y+.2);g.ball(x,Y-94,1.5,'black',1,Y+.3)
        elif k_==1: g.line((x,Y-94),(x,Y-80),1.2,'metal',5.2,Y);g.line((x,Y-80),(x,Y-66),3,('rose','yellow','blue')[i%3],4.2,Y+.2)
        elif k_==2: g.line((x,Y-90),(x,Y-64),1.8,'oak',4,Y);g.obj();g.cube(x-5,2,86,10,4,7,('metal',.7),('metal',1.1))
        else: g.line((x-2,Y-94),(x+1,Y-66),1.6,'rose',4,Y);g.line((x+3,Y-94),(x,Y-66),1.6,'rose',3.6,Y+.1);g.ball(x+.5,Y-82,1.4,'metal',5,Y+.4)
    g.obj();g.cube(18,3,0,134,24,28,wood('walnut','x',-.2),('metal',.3));[g.front(22+i*32.5,50+i*32.5,5,22,27.1,('rose',-.2)) or g.front(31+i*32.5,41+i*32.5,16,18,27.3,('metal',1.2),False) for i in range(4)];g.obj();g.sdf((30,56,8,24,28,42),[(box((43,16,32),(7,5,3.6),1.2),('blue',.1),1.5),(cap((36,16,38),(50,16,38),2),('metal',.7),1.5)]);crate(84,18,28,'rose') if 0 else None;[bottle(100+i*11,15,28,3.6,12+i%2*3,c,'black',i%2) for i,c in enumerate(('yellow','black','leaf','rose'))];solid(17,153,0,28,40)
    g.gr=SGN;g.obj();g.cube(176,1,82,126,4,26,('black',.2),('orange',.4));letter('BENGKEL JONI',239,95,5.4,18,'orange',5.6,None,.6,OB);g.gr=0;frame(216,46,46,28,'walnut',scene('sea'))
    rakd(326,420,(6,30,54,78),'metal',14,100,('navy',-.3))
    for j,z in enumerate((6,30,54,78)): [bottle(333+i*11.3,9,z,4,13+(i+j)%3*1.6,('yellow','black','rose','blue','leaf','orange','white','black')[(i*3+j)%8],('black','white')[i%2],(i+j)%2) for i in range(8)] if j%2==0 else dus(328,418,z,14,('orange','blue','white','yellow','rose'),17,j,(9,16))
    for x,n in((444,4),(466,3)):
        for i in range(n): g.obj();g.sdf((x-15,x+15,4,32,i*8,i*8+10),[(torus((x,18,i*8+4),9.4,3.8,2,(1,.78,1)),lambda X,V,lx,lv,w,h,w3:(full(w3[0],'black'),.3+.5*S(np.arctan2(w3[1]-18,w3[0]-x)*26),0),1.5)])
        solid(x-13,x+13,6,30,n*8)
    # motor on the lift, compressor, tool trolley, stools, oil
    motorlift(188,84);scooter(188,88,'teal',1,'white')
    g.obj();g.sdf((268,318,44,74,0,40),[(cap((280,59,14),(306,59,14),9.5),('rose',.2),1.5),(box((293,59,28),(9,6,4.5),1.5),('black',.5),1.5),(cap((276,52,1),(276,56,8),1.2),('black',.4),1),(cap((310,52,1),(310,56,8),1.2),('black',.4),1)]);g.obj(3);g.ball(304,69-26,2.8,'white',5,70);solid(268,318,48,70,30)
    g.obj();g.cube(96,92,0,34,22,30,('rose',0),('rose',.5));[g.front(98,128,4+i*8.5,11+i*8.5,114.1,('rose',.3)) or g.front(106,120,8+i*8.5,9.4+i*8.5,114.3,('metal',1.4),False) for i in range(3)];[ob() or g.sdf((100+i*9,108+i*9,96,108,30,35),[(cap((102+i*9,99,31),(105+i*9,106,31),1),('metal',.9),2)]) for i in range(3)];solid(95,131,91,115,30)
    konter(352,446,112,'orange','black',28,20,14,'black');till(430,124,31,'black');[toples(364+i*12,124,31,c,'black',4,10) for i,c in enumerate(('metal','gold','metal'))]
    sofa1(36,112,158,'black','metal') if 0 else None;[stool(44+i*28,160,c) for i,c in enumerate(('blue','rose','yellow'))];g.obj();g.sdf((140,166,160,184,0,20),[(cyl((153,172,0),8.5,15,1,.8),('blue',.1),1.5)]);solid(144,162,165,179,15);g.obj(0);g.paint(206,262,136,158,lambda X,V:(np.hypot((X-222)/13,(V-150)/4.5)+.3*(vn(X*.15,V*.3,4)-.5)<.9,'navy',2.+1.6*vn(X*.14,V*.3,7)),0.2,True,(0,0,1))
    depan('navy','orange','AWAS OLI','black','orange')
elif NAME=='meunasah':
    ruang(dinding('sage',.5,None,'oak',42,'gold',26),papan('walnut',-.3),('oak','gold'));karpet(22,232,70,214,'leaf','maroon');karpet(268,478,70,214,'maroon','leaf')
    # mihrab
    g.obj();g.front(206,294,0,108,1.5,lambda X,V,lx,lv,w,h,w3=None:(full(X,'cream'),.5+.3*(vn(X*.04,V*.04,3)-.5)+np.where((np.abs(np.mod(lx+lv,16)-8)<1)|(np.abs(np.mod(lx-lv,16)-8)<1),-.4,0),0));g.obj(0)
    g.paint(218,282,-100,2,lambda X,V:((np.abs(X-250)<27)&(-V<66+30*np.sqrt(np.clip(1-((X-250)/27)**2,0,1))),'teal',2.6+1.5*(1-np.abs(X-250)/27)+.5*S(V*.3)*S(X*.3),.12),2);g.obj(3)
    for a in np.linspace(0,pi,26): g.ball(250+np.cos(a)*29,2-66-np.sin(a)*32,1.7,'gold',5,3)
    for x in(221,279): g.obj();g.cube(x-3,1,0,6,4,66,('gold',.2),('gold',.6))
    lamp_(250,20,84,'gold')
    # drum under the left wall
    g.obj();g.sdf((28,92,8,46,0,54),[(cap((38,27,30),(80,27,30),15.5),lambda X,V,lx,lv,w,h,w3:wood('oak','x',.2)(X,V,lx,lv,w,h,w3),1),(cap((40,20,1),(46,26,20),1.8),('walnut',.3),1),(cap((78,20,1),(72,26,20),1.8),('walnut',.3),1)]);g.obj();g.paint(30,48,28-46,28-14,lambda X,V:(np.hypot((X-39)/6.4,(V-28+30)/15)<1,np.where(np.hypot((X-39)/6.4,(V-28+30)/15)>.8,R('maroon'),R('cream')),4.6-.06*(V+2)),43);solid(26,96,10,44,46)
    [ob() or g.sdf((x-3,x+3,40,46,2,36),[(cap((x,43,4),(x-2,43,34),1.2),('oak',.6),1.5),(ell((x,43,4),(2.4,2.2,2.6)),('maroon',.5),1.5)]) for x in(100,)]
    rakd(112,192,(8,34,60),'walnut',14,84,('gold',-1.2));[books(114,14,z,[(5.4,16-(i+q)%3,('leaf','maroon','gold','teal','navy')[(i*2+q)%5],.1) for i in range(13)],9,q+5) for q,z in enumerate((8,34,60))]
    board(312,392,46,98,1.6,'white','oak',.3);letter('Jadwal Ngaji',352,88,2.1,13,'leaf',2.6);[letter(s,352,78-i*8.6,2.1,9,'navy',2.4) for i,s in enumerate(('Senin: Iqra','Rabu: Tajwid','Jumat: Hafalan','ba\'da Magrib'))]
    g.obj();g.cube(408,2,0,70,18,40,wood('oak','x',0),wood('oak','x',.5));[folded(412+i*16,40,c,14,18) for i,c in enumerate((('white','cream','white'),('mint','white','sage'),('white','pink','white'),('cream','white','gold')))];g.front(412,442,5,34,20.2,wood('oak','z',.3));g.front(444,474,5,34,20.2,wood('oak','z',.3));[g.ball(x,20.4-20,1.3,'gold',5,21) for x in(439,447)];solid(407,479,0,21,44)
    g.obj();g.sdf((426,460,0,8,70,104),[(cyl((443,2,88),.1,.1),'gold')]) if 0 else None;g.obj(3);g.paint(428,458,2-102,2-74,lambda X,V:(np.hypot(X-443,V-2+88)<12.5,np.where(np.hypot(X-443,V-2+88)>10,R('gold'),R('white')),5-.04*(V+88)),2.4);g.line((443,2-88),(443,2-96),.9,'navy',2,3);g.line((443,2-88),(448,2-86),.9,'navy',2,3)
    # low tables with book rests
    def rehal(x,y,rn='oak'):
        g.obj();g.sdf((x-9,x+9,y-6,y+6,0,15),[(cap((x-5,y-3,1),(x+4,y+1,10),1.5),(rn,.4),1.5),(cap((x+5,y-3,1),(x-4,y+1,10),1.5),(rn,.3),1.5)]);g.obj();g.sdf((x-10,x+10,y-6,y+6,8,15),[(box((x-4,y,11),(4.4,4,.8),.5),('white',.6),1),(box((x+4,y,11),(4.4,4,.8),.5),('white',.4),1)]);g.line((x-7,y-11.6),(x-2,y-11.2),.5,'navy',2.5,y+5,force=True);g.line((x+2,y-11.2),(x+7,y-11.6),.5,'navy',2.5,y+5,force=True);solid(x-9,x+9,y-4,y+5,12)
    for x in(70,126,182): rehal(x,128)
    for x in(330,390): rehal(x,136)
    g.obj();g.cube(316,160,0,92,20,13,wood('oak','x',0),wood('oak','x',.5));solid(315,409,159,181,13);[ob() or g.cube(x,163,13,12,9,1.4,(c,.4),('white',.8)) for x,c in((324,'leaf'),(346,'rose'),(372,'blue'))]
    plantpot(20,222,'white','band',4,9);plantpot(480,222,'white','band',6,9);depan('oak','gold','ASSALAMUALAIKUM','leaf','gold')
elif NAME=='rumahros':
    ruang(dinding('pink',.5,'rose','white',34,'rose'),petak('cream','rose',44,-.8,'gold'),('white','rose'));karpet(40,206,88,168,'rose','cream','white')
    # window, photos
    g.gr=LAMPG if 0 else 0;g.obj();g.front(66,154,48,100,1.5,('white',.4));g.obj(0);g.front(70,150,52,96,1.9,lambda X,V,lx,lv,w,h,w3=None:(np.where(np.abs(lx-w/2)<3,R('white'),np.where(lv<h*.3,R('leaf'),R('blue'))),np.where(np.abs(lx-w/2)<3,.4,np.where(lv<h*.3,-.6+1.2*(vn(X*.2,V*.2,3)-.5),.8+.5*lv/h)),.1),False);tirai(60,80,46,104,8,'rose');tirai(140,160,46,104,8,'rose');valance(58,162,104,9,'maroon',6,8)
    for x,z,k in((172,78,'sea'),(200,70,'candi'),(172,52,'es')): frame(x,z,22,18,'gold',scene(k))
    sofa1(56,164,20,'rose','cream',3);pillow(74,40,17,13,6,11,'maroon',0,0,'gold');pillow(146,40,17,13,6,11,'white',0,0,'rose')
    g.obj();g.cube(86,104,0,72,30,15,wood('walnut','x',.1),wood('oak','x',.5));solid(85,159,103,135,16);toples(100,116,15,'terra','maroon',5,11);toples(114,120,15,'gold','rose',5,11);mug(130,122,15,3,5.5,'rose');pot(145,116,15,4,6,'blue','band');[flower(145+a,116-26-b,2.8,c,121,'gold',6,4.7) for a,b,c in((-5,0,'rose'),(0,4,'maroon'),(5,1,'pink'),(1,-2,'white'))]
    # glass cabinet with plates, old television
    rakd(232,312,(8,36,62),'walnut',14,92,('cream',-.7));[ob(3) or g.paint(x-9,x+9,10-z-17,10-z+1,lambda X,V:(np.hypot(X-x,V-10+z+8)<7.6,np.where(np.hypot(X-x,V-10+z+8)>5.6,R(c),R('white')),5.2-.05*(X-x)),10) for z in(36,62) for x,c in((244,'rose'),(262,'blue'),(280,'gold'),(299,'rose'))];[toples(242+i*15,9,8,c,'gold',5.5,17) for i,c in enumerate(('pink','leaf','gold','maroon','cream'))]
    g.obj();g.cube(330,3,0,70,22,24,wood('walnut','x',0),wood('walnut','x',.5));g.obj();g.cube(344,6,24,42,15,32,wood('oak','x',0),wood('oak','x',.4));g.front(348,374,29,52,21.2,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv<h*.35,R('leaf'),np.where(np.hypot(lx-w*.6,lv-h*.6)<7,R('rose'),R('blue'))),.5,.35),False);[g.ball(380,21.4-z,1.7,'gold',5,22) for z in(46,38)];g.line((362,10-56),(352,10-72),.8,'metal',5,11);g.line((366,10-56),(378,10-71),.8,'metal',5,11);solid(329,401,0,26,54);frame(340,80,44,26,'gold',scene('sea'))
    # little kitchen: counter, stove, window curtain
    g.obj();g.cube(416,3,0,76,26,30,('rose',.2),('white',.5));[g.front(418+i*25,441+i*25,4,26,29.1,('pink',.3)) or g.ball(437+i*25,29.2-16,1.3,'gold',5,30) for i in range(3)];stove(420,5,0) if 0 else None;g.obj();g.sdf((424,452,6,26,30,50),[(cyl((438,16,31),10,12,1.2,.78),('tin',.5),2),(ell((438,16,43),(9.6,7.4,2.4)),('tin',.7),2),(ell((438,16,46),(1.6,1.4,1.4)),('black',.5),1.5)]);bottle(464,14,30,3,11,'leaf','gold');bottle(473,15,30,3,9,'maroon','gold');bottle(482,14,30,3,12,'gold','white');g.obj();g.cube(414,0,66,80,10,2.4,wood('oak','x',.4));[toples(424+i*15,6,68.4,c,'maroon',5,12) for i,c in enumerate(('gold','terra','cream','leaf','pink'))];solid(415,493,0,30,46)
    diner(390,128,66,38,'cream','walnut',lambda x,y,z:(g.obj(),g.sdf((x-15,x+15,y-12,y+12,z,z+16),[(ell((x,y,z+1),(13,9.6,12)),lambda X,V,lx,lv,w,h,w3:(full(w3[0],'rose'),.4+.6*S(np.arctan2(w3[1]-y,w3[0]-x)*12),0),1.5),(ell((x,y,z+13.4),(1.8,1.5,1.5)),('gold',.6),1.5)]),plate(x-23,y+5,z),plate(x+23,y+5,z)));chair(346,130,'rose','walnut',-1);chair(434,130,'rose','walnut',1)
    for i,(x,y,c) in enumerate(((18,40,'rose'),(18,84,'maroon'),(18,128,'pink'),(222,40,'maroon'),(484,78,'rose'),(484,186,'pink'),(20,204,'maroon'),(300,200,'rose'),(200,204,'pink'))): mawar(x,y,c,i+3,('terra','white','blue')[i%3])
    g.obj();g.sdf((262,300,66,92,0,12),[(ell((281,79,3),(16,10.5,4)),cloth('lilac',.3),1),(ell((281,78,5.4),(11,7,2.6)),cloth('pink',.4),1)]);depan('rose','white','RUMAH BUK ROS','maroon','gold')
MORE=[[0,0,W,10]]
if __name__=='__main__':
    from PIL import Image
    g.ao(rad=(2,5,10),nd=8);g.outline();c,a=g.color();c[~a]=(18,10,22);Image.fromarray(c).save('../out/v_'+NAME+'.png')
