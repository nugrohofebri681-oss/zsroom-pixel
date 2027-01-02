"""Airport interiors: python3 bandalam.py NAME (preview) or python3 bake_map.py bandalam NAME.  lswin subin subar yia"""
import sys,ast,numpy as np
from core import *
import core,props
from props import *
NAME=sys.argv[2] if len(sys.argv)>2 else sys.argv[1]
W,D=dict(lswin=(1000,244),subin=(1500,280),subar=(900,270),yia=(1180,270))[NAME]
WH=124;OX,OY=20,136;g=G(W+40,D+OY+16,OX,OY);use(g);BULBS,LAMPG,SGN=2,3,5;DX=W/2
Hhi=np.zeros((D+40,W+40));Hlo=Hhi.copy();F=0
exec(open('_townfn.py').read());exec(open('_shopfn.py').read())
ob=lambda *a:(g.obj(*a),None)[1]
SOL=[];solid=lambda *a:SOL.append(a)
full=lambda X,r:np.full(np.shape(X),R(r))
_s=open('ruang.py').read()
for n in ast.parse(_s).body:
    if isinstance(n,ast.FunctionDef) and n.name not in('depan',): exec(ast.get_source_segment(_s,n))
exec(open('_udara.py').read())
rs=np.random.RandomState(4)
def depan(x,rn='navy',ed='metal',txt='KELUAR'): kopitiam_mat(x-38,x+38,D-22,D-3,rn,ed,txt);frontwall(x-40,x+40,'white',ed)
def sekat(x,y0=0,y1=None,h=46,rn='metal'):
    """low glass partition running away from the viewer"""
    y1=y1 or D;g.obj();g.cube(x-2,y0,h,4,y1-y0,3,(rn,.5),(rn,.9));g.front(x-2,x+2,0,h,y1,('blue',.6));g.front(x-2.6,x+2.6,0,3,y1+.1,(rn,.2));solid(x-3,x+3,y0,y1,h)
    for y in np.arange(y0+20,y1,40): g.obj();g.cube(x-3,y,0,6,3,h+5,(rn,.3),(rn,.9))
def luar(w,h,fn,ox=None,oy=40,dd=60):
    """paint an outside scene on its own canvas so it can be cut to the window shape"""
    global g,Hhi,Hlo,SOL
    old=(g,SOL);g=G(w+40,h+dd+oy,20,h+oy-10);use(g);SOL=[];fn(w,h);s=g;s.ao(rad=(2,4,8),nd=8);s.outline();g,SOL=old;use(g);return s
def tembus(s,x0,x1,z0,z1,Y,u0=0,base=0):
    """show scene s through the opening; scene ground line sits `base` above z0"""
    k=g.K;X,V=np.meshgrid(np.arange(int(x0*k),int(x1*k)),np.arange(int(z0*k),int(z1*k)));sx=X-int(x0*k)+int(u0*k)+s.ox;sy=s.oy-(V-int(z0*k))+int(base*k);sx=np.clip(sx,0,s.W-1);sy=np.clip(sy,0,s.H-1)
    sky=(s.sp[sy,sx]==GLASS)|(s.Z[sy,sx]<-500);r=np.where(sky,R('blue'),s.rid[sy,sx]);t=np.where(sky,4.5,s.t[sy,sx]+.25)
    g.obj(0);g.gr=9;g.put(X,int(Y*k)-V-1,(V+.5)/k,(0,1,0),r,t);sp=g.sp;FY=int(Y*k)-V-1+g.oy;FX=X+g.ox;sp[FY[sky],FX[sky]]=GLASS;g.gr=0
def kusen(x0,x1,z0,z1,Y,n,rn='metal',sill=True,mid=None):
    g.obj()
    for i in range(n+1): x=x0+(x1-x0)*i/n;g.cube(x-1.6,Y-2,z0,3.2,3,z1-z0,(rn,.4),(rn,.8))
    for z in [z0,z1]+([mid] if mid else []): g.obj(0);g.front(x0-2,x1+2,z-1.5,z+1.5,Y+1.2,(rn,.6))
    if sill: g.obj();g.cube(x0-4,Y-2,z0-4,x1-x0+8,8,4,('white',.1),('white',.5))
    g.obj(0);g.paint(x0+1,x1-1,Y-z1+2,Y-z0-2,lambda X,V:((lambda q:((q<5)|((q>9)&(q<11)))&(h2((X*2).astype(int),(V*2).astype(int),4)>.62))(np.mod(X+(Y-V)*.75,88)),'blue',5.3),Y+.6)
def apron(kind,planes,hill=True,far='teal',tower=None,kota=False):
    def fn(w,h):
        g.gr=GLASS;g.obj(0);g.paint(-20,w+20,-h-30,-20,lambda X,V:(V<1e9,'blue',4,0,(0,1,0)),-60);g.gr=0
        def bukit(b,a,sc,rn,t,Y,sd): g.obj(0);g.paint(-20,w+20,-h-30,-6,lambda X,V:(-V<b+a*((vn(X*sc+sd,0*X,sd)-.3)+.3*(vn(X*sc*5,0*X,sd+1)-.5)),rn,t+.7*(vn(X*.06,V*.09,sd+4)-.5)-.01*(-V-b)),Y)
        if hill: bukit(64,26,.006,'lilac',3.6,-58,11);bukit(50,16,.011,far,3.1,-57,12)
        else:
            bukit(46,8,.008,far,3.4,-58,11)
            g.obj(0);g.paint(w*.66-130,w*.66+130,-130,-20,lambda X,V:(-V<46+70*np.clip(1-np.abs(X-w*.66)/125,0,1)**1.5+2*vn(X*.1,0*X,3),'lilac',3.8-.006*(-V-46)),-59)
        for i in range(int(w/22)): x=i*22+rs.uniform(-6,6);leaves(x,-rs.uniform(36,42),15,8,-50+i*.01,'leaf' if i%3 else 'sage',22,5,2,2.7,60+i)
        g.obj(0);g.top(-20,w+20,-46,-24,0,lambda X,Y,lx,lv,ww,hh,w3=None:(full(X,'grass'),-.9+.6*(vn(X*.05,Y*.2,3)-.5),0),False);g.top(-20,w+20,-24,60,0,lambda X,Y,lx,lv,ww,hh,w3=None:(np.where((np.abs(Y-36)<2)|((np.mod(X,360)<3)&(Y>36)),R('yellow'),R('metal')),np.where((np.abs(Y-36)<2)|((np.mod(X,360)<3)&(Y>36)),0,-.9)+.35*(vn(X*.02,Y*.05,3)-.5)-np.where((X%90==0)|(Y%60==0),.4,0),0),False)
        if tower:
            x=tower;g.obj();g.cube(x-7,-20,0,14,10,70,('white',.2),('white',.5));g.obj();g.cube(x-13,-24,70,26,16,5,('navy',.2),('white',.4));g.front(x-12,x+12,75,87,-8.5,('navy',.9));g.obj();g.cube(x-14,-25,87,28,18,4,('white',.3),('white',.6));g.line((x,-10-91),(x,-10-104),1,'maroon',4.5,-9)
        for p in planes: pesawat(*p[0],**p[1])
        for x in np.arange(50,w,210): g.obj();g.cube(x,22,0,26,10,7,('yellow',.2),('yellow',.6));g.cube(x+15,22,7,9,10,7,('yellow',.3),('white',.3));[g.ball(x+a,32.2-2.5,2.6,'black',2.5,33) for a in(6,20)];[ (g.obj(),g.cube(x-22*(j+1),23,2,18,9,3,('metal',.2)),koper_(x-22*(j+1)+6,28,('maroon','teal','orange')[j],9,8,5)) for j in range(2)]
    return fn
def toko(x0,x1,nm,bg,fg,stuff,rn='oak',sign=None,px=13,top=('white','navy')):
    """a shop unit against the back wall, 52 deep"""
    w=x1-x0;xc=(x0+x1)/2;g.obj(0);g.front(x0,x1,3,82,1.4,('cream',-.9),False);g.top(x0,x1,1,50,.3,petak('white','cream',22,-.9),False)
    for x in(x0,x1-5): g.obj();g.cube(x,0,0,5,50,84,(bg,-.1),(bg,.5));solid(x,x+5,0,50,84)
    g.obj();g.cube(x0-2,10,82,w+4,42,26,(bg,.0),lambda X,Y,lx,lv,ww,h,w3=None:(np.where((lx//22)%2==0,R(bg),R('white' if fg!='white' else 'cream')),.5-.5*lv/h,0));g.obj(0);g.gr=SGN;g.front(x0+2,x1-2,85,105,52.1,lambda X,V,lx,lv,ww,h,w3=None:(np.where((lv<3)|(lv>h-4),R(fg),R(bg)),-.2,.2),False);letter(nm,xc,95,52.4,px,fg,6,None,.8);g.gr=0;solid(x0,x1,34,52,108,82)
    stuff(x0+7,x1-7)
def konterd(x0,x1,y0,rn,tp='white',h=30,d=16,ed='gold'): konter(x0,x1,y0,rn,tp,h,d,16,ed)
def parabola(n): pass
# =============================================================== Malikussaleh: one small hall, everything in a row
if NAME=='lswin':
    PX=(330,548,770)
    ap=luar(760,118,apron('atr',[((250,4),dict(kind='atr',s=.92,ac='maroon',tail='maroon',nm='ACEH AIR')),((620,-4),dict(kind='atr',s=.72,ac='teal',tail='teal',flip=-1))],True,'teal',470))
    ruang(dinding('cream',.3,None,'white',40,'leaf'),terazo('cream','terra',-.55,64),('white','leaf'))
    # a band of Pinto Aceh curls along the wall
    _k=open('kampus.py').read();exec(_k[_k.index('def pinto'):_k.index('# =============================================== the gate')])
    for x in np.arange(26,W,58):
        if not any(a<x<b for a,b in((20,300),(556,764),(804,990))): pinto(x,100,2.6,.8,'gold',4.4)
    g.obj(0);g.front(0,W,86,88,2.2,('leaf',.2));g.front(0,W,110,112,2.2,('leaf',.2))
    # check-in
    g.obj();g.front(36,296,6,84,2,('leaf',-.9));g.obj(0);g.front(39,293,9,81,2.2,flat_('sage',-.3),False)
    for x,n,nm in((92,'1','CHECK-IN 1'),(190,'2','CHECK-IN 2')): papanz(x,86,84,13,5,nm,'leaf','yellow',9);checkin(x,44,'white','leaf',n)
    layar(232,38,62,44,6,[('KNO 07.40','white'),('KNO 13.15','leaf'),('KNO 16.50','white')],'BERANGKAT','yellow',7.5)
    g.obj();g.cube(40,6,0,188,20,14,('metal',-.3),lambda X,Y,lx,lv,w,h,w3=None:(full(X,'black'),.3-np.where(lx%8<1,1,0),0));koper_(70,16,'maroon',18,16,14);koper_(128,16,'blue',15,14,14);koper_(206,16,'leaf',19,15,14,'white')
    antre((48,92,136,180,224),112,'leaf');troli(258,98,'leaf',2)
    depan(110,'leaf','gold','MASUK')
    palmpot(18,216,3);palmpot(300,216,4);papanz(262,54,0,0,2,'') if 0 else None
    kursi(246,168,3,'leaf');tong(190,222)
    # security between the two partitions
    sekat(PX[0],0,64);sekat(PX[0],150,D);sekat(PX[1],0,64,rn='metal');sekat(PX[1],150,D)
    papanz(440,92,136,15,6,'PEMERIKSAAN KEAMANAN','navy','yellow',9);xray(412,96)
    for i,(x,c) in enumerate(((352,'blue'),(356,'metal'),(360,'blue'))): g.obj();g.cube(x-10,186+i*3-3,i*3.4,30,18,3,(c,.2),(c,.4))
    solid(340,392,180,206,12);g.obj();g.front(470,530,30,76,2.6,('white',.3));letter('CAIRAN MAKS 100 ML',500,68,2.9,5.2,'navy',2);[bottle(482+i*12,4,34,3,15-i*2,c,'white') for i,c in enumerate(('blue','pink','leaf','orange'))];palmpot(532,214,7,34)
    # waiting room with the apron outside
    tembus(ap,566,690,22,86,2,246,8);kusen(566,690,22,86,2,3,'metal')
    karpet(562,724,66,168,'leaf','gold');kursi(598,76,3,'teal');kursi(672,76,3,'teal');kursi(598,140,3,'orange');kursi(672,140,3,'teal')
    papanz(628,92,96,14,5,'RUANG TUNGGU','navy','yellow',9)
    # kiosk
    g.obj();g.cube(566,196,0,66,18,27,wood('oak','z',.2,7,3),('white',.5));g.obj();g.front(569,629,7,21,214.2,('leaf',-.2),False);letter('KANTIN KAK CUT',599,14,214.5,7.5,'yellow',6);solid(564,634,194,216,28)
    for i,c in enumerate(('terra','gold','leaf','cream')): kjar(574+i*10,203,27,4,10,c,'maroon')
    g.obj();g.sdf((614,630,196,212,27,46),[(cyl((622,204,27),6,11,1,.85),('metal',.7),2),(cap((628,204,32),(631,204,30),1),('gold',.5),2)]);cup(609,206,27)
    # gate
    g.obj();g.front(702,764,2,80,2.2,('metal',.3));tembus(ap,706,760,3,76,2.6,20,4);g.gr=0;kusen(706,760,3,76,3.2,2,'metal',False);papanz(733,82,58,15,5,'GATE 1','navy','yellow',12)
    konterd(706,738,54,'leaf','white',28,13);antre((756,756),92) if 0 else None
    # arrivals
    sekat(PX[2]+8,0,D,50);g.obj();g.front(796,846,2,74,2.2,('metal',.3));tembus(ap,800,842,3,70,2.6,420,4);kusen(800,842,3,70,3.2,2,'metal',False);papanz(821,76,56,14,5,'KEDATANGAN','leaf','white',8.5)
    belt(886,92,176,52,((-60,1,'maroon'),(-10,1,'teal'),(44,-1,'orange')),'1')
    frame(868,46,46,32,'walnut',scene('hills')) if 0 else None
    g.obj();g.front(862,982,32,84,2.4,('walnut',.3));g.obj(0);g.front(865,979,35,81,2.6,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv<h*.34+4*S(lx*.03),R('leaf'),np.where(lv<h*.5+7*S(lx*.045+1),R('teal'),np.where(np.hypot(lx-w*.8,lv-h*.74)<9,R('gold'),R('pink')))),.2+.4*(lv/h)-.3*((lv+lx//9)%7<1),0),False);letter('SELAMAT DATANG',922,70,2.9,9,'white',6.2,'ink');letter('di Tanah Pasai',922,59,2.9,7.5,'white',6.2,'ink')
    depan(900,'leaf','gold','KELUAR');antre((800,826,852),186,'leaf');antre((946,972),186,'leaf');palmpot(984,214,9);troli(812,214,'leaf',2);kursi(958,140,2,'leaf') if 0 else None
    tiang(322,232,'white',60,5) if 0 else None
# =============================================================== Juanda departures: long, bright, modern, with carved teak accents
def ukir(x0,x1,z0,z1,Y,rn='walnut',ed='gold'):
    """panel of carved Javanese tendrils"""
    def f(X,V,lx,lv,w,h,w3=None):
        a=np.mod(lx,64)-32;b=lv-h/2;q=np.hypot(a,b);th=np.arctan2(b,np.abs(a));m=(np.abs(np.mod(q-th*5,13)-6)<2)&(q<h*.5)|(np.abs(a)+np.abs(b)<5);r,t=mix(full(X,rn),-.5+.3*(vn(X*.05,V*.3,4)-.5),m,ed,.1);e=(lv<4)|(lv>h-5);r,t=mix(r,t,e,rn,.5);return r,t,0
    g.obj();g.front(x0,x1,z0,z1,Y,f)
def saka(x,y,h=None): 
    """teak column on a stone foot"""
    h=h or WH+6;g.obj();g.cube(x-7,y-6,0,14,12,10,('metal',-.2),('metal',.4));g.obj();g.cube(x-5,y-4.5,10,10,9,h-10,wood('walnut','z',.5),('oak',.5));g.front(x-5,x+5,34,46,y+4.6,lambda X,V,lx,lv,w,hh,w3=None:(np.where(np.abs(lx-w/2)+np.abs(lv-hh/2)<9,R('gold'),R('maroon')),.2,0),False);solid(x-7,x+7,y-6,y+6,h)
def lampu_(xs,y,z=97):
    for x in xs: g.gr=LAMPG;g.obj();g.cube(x-26,1,z,52,4,3,('glow',.8,.9));g.gr=0
def foodset(x,y,stuff): diner(x,y,48,28,'white','metal',stuff);chair(x-38,y+2,'orange','metal',-1);chair(x+38,y+2,'teal','metal',1)
mangkok=lambda x,y,z,c='maroon':(g.obj(),g.sdf((x-8,x+8,y-7,y+7,z,z+7),[(sub(cyl((x,y,z),5.4,4.4,.8,.8,6.4),cyl((x,y,z+2.4),5.4,4,.4,.8)),('white',.5),1.5),(ell((x,y,z+3),(5.2,4,1.2)),(c,.3),1)]))
if NAME=='subin':
    ap=luar(1000,122,apron('jet',[((210,6),dict(kind='jet',s=.98,ac='blue',tail='blue',nm='NUSANTARA')),((560,0),dict(kind='jet',s=.86,ac='orange',tail='orange',nm='LENGKUAS',flip=-1)),((860,8),dict(kind='atr',s=.8,ac='maroon',tail='maroon'))],False,'sage',400))
    ruang(dinding('white',.35,None,'metal',16,'metal'),terazo('white','metal',-.5,80),('white','walnut'))
    ukir(0,W,104,118,2.3)
    # check-in island
    g.obj();g.front(30,420,20,100,2,('navy',-.9));g.obj(0);g.front(33,417,23,97,2.2,lambda X,V,lx,lv,w,h,w3=None:(np.where(np.mod(lx+lv,90)<30,R('navy'),R('blue')),-.9+.2*(lv/h)-.0*lx,0),False)
    for i in range(4): x=78+i*92;papanz(x,80,76,15,5,'CHECK-IN %s'%'ABCD'[i],'navy','yellow',9.5);checkin(x,50,'white',('blue','blue','orange','orange')[i],'ABCD'[i])
    layar(62,33,324,40,5,[('LHOKSEUMAWE via KNO   11.20   CHECK-IN','leaf'),('DENPASAR   12.05   BOARDING','yellow')],'KEBERANGKATAN','yellow',9.5)
    g.obj();g.cube(34,8,0,384,20,13,('metal',-.3),lambda X,Y,lx,lv,w,h,w3=None:(full(X,'black'),.3-np.where(lx%8<1,1,0),0));[koper_(56+i*52,18,('maroon','teal','navy','orange','pink','leaf','lilac')[i],15+(i*7)%7,15,13) for i in range(7)]
    antre((60,112,164,216,268,320,372),124,'navy');antre((60,112,164,216),158,'navy')
    depan(230,'navy','gold','TERMINAL 1');troli(330,214,'navy',3);palmpot(24,244,11,46);palmpot(420,244,12,46);tong(128,252)
    # self check-in machines
    for x in(330,362,394): g.obj();g.sdf((x-9,x+9,172,190,0,52),[(box((x,181,22),(7.5,4.5,22),2),('blue',.1),1.5)]);g.front(x-6,x+6,28,42,185.8,('screen',.3,.5));g.front(x-4,x+4,18,22,185.8,('black',0));solid(x-8,x+8,175,187,44)
    for x in(440,690,930,1066): saka(x,40)
    # security
    sekat(470,0,70);sekat(470,172,D);sekat(680,0,70);sekat(680,172,D);papanz(576,82,190,16,5,'PEMERIKSAAN KEAMANAN','navy','yellow',11);xray(546,108);ukir(484,668,22,76,2.4)
    antre((500,540,580,620),222,'navy')
    # shops
    def kopi(a,b):
        rakd(a+4,a+62,(34,52,70),'walnut',10,78);[dus(a+6,a+60,z,10,('maroon','cream','gold','walnut'),12,int(z),(6,9)) for z in(34,52)];konterd(a,b,26,'walnut','white',29,15);till(b-16,32,32,'black');[cup(a+14+i*10,34,32) for i in range(3)];g.obj();g.sdf((a+46,a+70,28,42,32,52),[(box((a+58,35,41),(10,6,9),2),('metal',.5),2)])
    def batik(a,b):
        for i in range(5): x=a+6+i*(b-a-12)/5;w=(b-a-12)/5-3;c,d=(('walnut','gold'),('navy','cream'),('maroon','gold'),('teal','cream'),('black','oak'))[i];g.obj();g.front(x,x+w,18,78,3,lambda X,V,lx,lv,ww,h,w3=None:(np.where((np.abs(np.hypot(np.mod(lx,14)-7,np.mod(lv,14)-7)-5)<1.2)|(np.abs(np.mod(lx,14)-7)+np.abs(np.mod(lv,14)-7)<2),R(d),R(c)),.1+.5*S(lx*.22),0))
        konterd(a,b,28,'terra','white',24,13);[folded(a+8+i*16,24,(('walnut','gold'),('navy','blue'),('maroon','rose'))[i%3],13,40) for i in range(3)] if 0 else dus(a+4,b-4,27,38,('walnut','gold','navy','maroon','teal'),6,3,(12,16))
    def oleh(a,b):
        rakd(a+2,b-2,(20,38,56),'oak',12,76);[dus(a+4,b-4,z,11,('yellow','maroon','leaf','orange','white','pink'),14,5+i,(8,13)) for i,z in enumerate((20,38,56))];konterd(a,b-40,30,'orange','white',26,13);boxfood(a+14,37,29)
    toko(706,806,'KOPI SEDATI','walnut','gold',kopi);toko(816,916,'BATIK WETAN','maroon','gold',batik);toko(946,1046,'OLEH-OLEH','orange','white',oleh)
    # food court in front
    foodset(764,150,lambda x,y,z:(mangkok(x-10,y+2,z,'walnut'),cup(x+10,y+4,z)));foodset(890,154,lambda x,y,z:(mangkok(x-8,y+2,z,'orange'),mangkok(x+11,y+2,z,'leaf')));foodset(1008,148,lambda x,y,z:(plate(x,y+2,z),cup(x+14,y+5,z)));foodset(828,214,lambda x,y,z:(mangkok(x,y+2,z,'maroon'),cup(x-14,y+5,z)))
    konterd(700,772,226,'orange','white',30,18);g.obj();g.front(703,769,8,22,244.3,('maroon',-.2),False);letter('SOTO · RAWON',736,15,244.6,8,'yellow',6);mangkok(716,236,33,'gold');mangkok(736,236,33,'walnut');g.obj();g.sdf((748,768,228,244,33,48),[(cyl((758,236,33),8,9,1,.8),('metal',.5),2),(ell((758,236,42),(7,5.4,2)),('gold',.2),1)])
    # waiting hall: a wall of glass
    tembus(ap,1078,1420,12,100,2,40,8);kusen(1078,1420,12,100,2,7,'metal',True,70)
    karpet(1078,1408,80,192,'navy','gold');[karpet(a,a+100,128,192,'terra','gold') for a in()]
    for i,(x,y) in enumerate(((1112,92),(1182,92),(1268,92),(1338,92),(1112,160),(1182,160),(1268,160),(1338,160))): kursi(x,y,3,('navy','navy','blue','blue')[i%4])
    for x in(1226,1386): palmpot(x,100,int(x),40)
    papanz(1250,103,126,15,5,'GATE 5 · 6 · 7','navy','yellow',11)
    g.obj();g.sdf((1154,1196,212,232,0,48),[(box((1175,222,18),(18,6,18),3),('navy',.1),1.5)]);g.front(1160,1190,14,32,228.3,('screen',.2,.5));letter('CAS HP',1175,23,228.6,7,'navy',1.5);solid(1156,1194,214,230,36);kursi(1296,222,3,'blue');kursi(1096,226,2,'navy') if 0 else None
    # the gate and the jet bridge
    g.obj();g.front(1428,1492,2,92,2.2,('navy',-.3));g.obj(0);g.front(1434,1486,3,78,2.5,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv<16-(np.abs(lx-w/2)*.1),R('navy'),np.where(np.abs(lx-w/2)<w*.22,R('glow'),R('metal'))),np.where(np.abs(lx-w/2)<w*.22,-1.2,-.3-.5*np.mod(np.abs(lx-w/2),11)/11),.25*(np.abs(lx-w/2)<w*.22)),False);papanz(1460,80,56,17,5,'GATE 5','navy','yellow',12);konterd(1420,1452,62,'navy','white',30,13,'metal');till(1430,67,33)
    lampu_(np.arange(70,W,150),60);palmpot(1480,246,19,42);tong(1404,250)
# =============================================================== Juanda arrivals
if NAME=='subar':
    ruang(dinding('white',.35,None,'metal',16,'metal'),terazo('white','metal',-.5,80),('white','walnut'));ukir(0,W,104,118,2.3)
    g.obj();g.front(26,96,2,92,2.2,('navy',-.3));g.obj(0);g.front(32,90,3,78,2.5,lambda X,V,lx,lv,w,h,w3=None:(np.where(np.abs(lx-w/2)<w*.24,R('glow'),R('metal')),np.where(np.abs(lx-w/2)<w*.24,-1.2,-.3-.5*np.mod(np.abs(lx-w/2),11)/11),.25*(np.abs(lx-w/2)<w*.24)),False);papanz(61,80,62,16,5,'DARI PESAWAT','navy','yellow',7.5)
    # a big relief of Mount Semeru, the sea and sails
    g.obj();g.front(128,420,18,98,2.4,wood('walnut','x',.4));g.obj(0)
    def rel(X,V,lx,lv,w,h,w3=None):
        u=lx/w;v=lv/h;gn=v<.36+.52*np.clip(1-np.abs(u-.62)/.3,0,1)**1.35;g2=v<.30+.34*np.clip(1-np.abs(u-.24)/.24,0,1)**1.3;se=v<.24+.02*S(lx*.08);r=np.where(se,R('teal'),np.where(g2,R('leaf'),np.where(gn,R('lilac'),R('orange'))));t=np.where(se,.1+.8*S(lv*.9+2*S(lx*.05)),np.where(g2,-.3+.5*S(lx*.14),np.where(gn,.1+.8*(u<.62)*1.-.4+.5*S(lx*.1+lv*.1),.5+.6*(1-v))));sn=gn&~g2&~se&(v>.70+.03*S(lx*.5));r=np.where(sn,R('white'),r);d=np.hypot(lx-w*.86,lv-h*.76)<13;r=np.where(d&~gn,R('glow'),r);return r,np.where(d&~gn,.6,t),0
    g.front(132,416,22,94,2.6,rel,False);letter('SUGENG RAWUH',232,80,3,15,'white',6.3,'ink');letter('Selamat datang di Jawa Timur',232,66,3,8,'white',6.3,'ink')
    belt(226,118,300,64,((-110,1,'maroon'),(-58,1,'navy'),(-6,1,'orange'),(70,1,'teal'),(116,-1,'pink')),'3');belt(206,206,230,46,((-70,1,'leaf'),(20,1,'lilac')),'4') if 0 else None
    karpet(150,372,180,228,'navy','gold');troli(60,214,'navy',4);palmpot(20,246,2,44);kursi(208,200,4,'navy');kursi(312,200,4,'blue');tong(392,232)
    sekat(448,0,92);sekat(448,178,D);papanz(552,92,100,14,6,'KELUAR · EXIT','leaf','white',10)
    for x in(470,690,880): saka(x,36)
    # the arrival hall
    layar(486,26,138,60,4,[('LHOKSEUMAWE  MENDARAT','leaf'),('DENPASAR  MENDARAT','leaf'),('BALIKPAPAN  12.10','white'),('MAKASSAR  DELAY','orange')],'KEDATANGAN','yellow',8)
    def taksi(a,b): konterd(a,b,24,'yellow','white',30,15,'black');till(a+12,30,33);g.obj();g.front(a+4,b-4,38,74,3,('yellow',.0));mobx=(a+b)/2;letter('TAKSI',mobx,60,3.4,17,'black',1.4);letter('argo jujur',mobx,47,3.4,8,'black',1.4)
    def roti(a,b): rakd(a+2,b-2,(36,54),'oak',11,74);[[(g.obj(),g.sdf((x-6,x+6,4,13,z,z+9),[(smin(2,ell((x,8.5,z+3.4),(5.2,3.6,3.4)),ell((x,8.5,z+5),(3.4,3,2.6))),('orange',.5),2)])) for x in np.arange(a+10,b-6,13)] for z in(36,54)];konterd(a,b,26,'rose','white',28,14)
    toko(716,790,'TAKSI','yellow','black',taksi,px=14);toko(798,872,'ROTI HANGAT','rose','white',roti,px=9.5)
    antre((520,556,592,628),150,'navy');antre((520,556),196,'navy') if 0 else None;depan(660,'navy','gold','PARKIR & JEMPUT');palmpot(560,246,5,46);palmpot(760,246,6,46);kursi(790,150,3,'blue');kursi(790,210,3,'navy');palmpot(884,214,8,40)
    lampu_(np.arange(80,W,150),60)
# =============================================================== Yogyakarta: pale stone, kawung everywhere
def kawung(a,b,s=34,d=.1):
    def f(X,V,lx,lv,w,h,w3=None):
        u=np.mod(X,s)-s/2;v=np.mod(V,s)-s/2;m=np.zeros(np.shape(X),bool)
        for c,e in((1,1),(1,-1)): p=(u*c+v*e)/1.414;q=(u*c-v*e)/1.414;m|=(np.hypot((np.abs(p)-s*.27)/(s*.24),q/(s*.13))<1)
        n=np.hypot(u,v)<s*.05;r,t=mix(full(X,a),d+.2*(vn(X*.04,V*.04,3)-.5),m,b,d+.3);r,t=mix(r,t,n,'gold',d+.4);return r,t,0
    return f
if NAME=='yia':
    ap=luar(560,122,apron('jet',[((200,6),dict(kind='jet',s=.95,ac='teal',tail='teal',nm='NUSANTARA',flip=-1)),((440,-2),dict(kind='jet',s=.7,ac='maroon',tail='maroon'))],False,'leaf',330))
    ruang(dinding('sand',.55,None,'terra',18,'gold'),terazo('sand','cream',-.35,76,'oak'),('white','gold'));g.obj();g.front(0,W,98,120,2.3,kawung('walnut','cream',30,-.1))
    # arrivals at the left
    g.obj();g.front(24,90,2,88,2.2,('walnut',.1));g.obj(0);g.front(30,84,3,76,2.5,lambda X,V,lx,lv,w,h,w3=None:(np.where(np.abs(lx-w/2)<w*.24,R('glow'),R('sand')),np.where(np.abs(lx-w/2)<w*.24,-1.2,-.5-.5*np.mod(np.abs(lx-w/2),11)/11),.25*(np.abs(lx-w/2)<w*.24)),False);papanz(57,78,62,15,5,'KEDATANGAN','walnut','yellow',8)
    belt(232,112,250,60,((-90,1,'maroon'),(-36,1,'teal'),(18,1,'lilac'),(80,1,'orange')),'2')
    def rel(X,V,lx,lv,w,h,w3=None):
        u=lx/w-.5;v=lv/h;t0=.10+.74*np.clip(1-np.abs(u)*2.3,0,1)**.9;st=np.floor(v*9)/9;bd=(st<t0)&(np.abs(u)<.47);stu=(np.hypot(np.mod(lx,26)-13,(np.mod(lv,h/9)-h/18)*1.0)<5.5)&(v<.62)&bd;r=np.where(bd,R('metal'),np.where(v<.3+.18*np.clip(1-np.abs(u+.38)*4,0,1),R('leaf'),R('orange')));return r,np.where(stu,.9,np.where(bd,-.3-.8*(np.mod(lv,h/9)<2),.2+.8*(1-v))),0
    g.obj();g.front(124,352,16,92,2.4,wood('walnut','x',.4));g.obj(0);g.front(128,348,20,88,2.6,rel,False);letter('SUGENG RAWUH ING NGAYOGYAKARTA',238,80,3,9.5,'white',6.3,'ink')
    karpet(118,338,180,226,'maroon','gold');troli(44,216,'terra',4);palmpot(20,246,2,44,'terra');kursi(170,198,4,'terra');kursi(286,198,4,'walnut')
    sekat(386,0,88,rn='gold');sekat(386,176,D,rn='gold')
    for x in(404,640,860): saka(x,36)
    # the hall in the middle: exit, train, welcome gunungan
    def gun(x,y,s=1.):
        def f(X,V):
            z=(y-V-10)/s;u=(X-x)/s;hw=np.where(z<34,24+5*S(z*pi/34),np.clip(1-(z-34)/50,0,1)**.72*29);e=np.abs(u)/np.maximum(hw,.1);m=(z>0)&(z<84)&(e<1);tr=(np.abs(u)<1.6)&(z>18);br=(np.abs(np.hypot(np.abs(u)-9,np.mod(z,15)-7)-5)<1)&(z>24);gt=(np.abs(u)<9)&(z<17);return m,np.where(e>.9,R('gold'),np.where(tr|br,R('gold'),np.where(gt,R('maroon'),np.where(z>50,R('terra'),R('walnut'))))),3.6+.9*(tr|br|(e>.9))-.3*u/20
        g.obj();g.cube(x-22*s,y-6,0,44*s,12,10,('metal',-.1),('white',.3));g.obj();g.paint(x-32*s,x+32*s,y-98*s,y,f,y+2,n=(0,1,0));solid(x-22*s,x+22*s,y-6,y+6,60)
    gun(520,70,.86);g.obj();g.front(430,486,26,92,2.4,('teal',-.3));g.obj(0);g.gr=SGN;letter('KERETA',458,82,2.8,11,'white',6,None,.7);letter('ke TUGU',458,71,2.8,8,'yellow',6,None,.7);g.gr=0;g.front(436,480,30,64,2.7,lambda X,V,lx,lv,w,h,w3=None:(np.where((lv>h*.25)&(lv<h*.8)&(lx>w*.1),np.where((lv>h*.5)&(lv<h*.7)&(lx%14<9),R('navy'),np.where((lv>h*.34)&(lv<h*.44),R('orange'),R('white'))),np.where(lv<h*.2,R('metal'),R('blue'))),.3,0),False)
    layar(550,40,82,48,4,[('SURABAYA','leaf'),('KUALANAMU','leaf'),('DENPASAR','white')],'MENDARAT','yellow',8)
    depan(520,'terra','gold','KELUAR');antre((434,470),150,'terra');antre((574,610),150,'terra');palmpot(420,246,5,46,'terra');palmpot(622,246,6,46,'terra')
    def bakpia(a,b): rakd(a+2,b-2,(22,40,58),'oak',12,76);[dus(a+4,b-4,z,11,('yellow','maroon','leaf','orange','gold'),13,15+i,(9,13)) for i,z in enumerate((22,40,58))];konterd(a,b-30,30,'terra','white',26,13)
    toko(662,752,'BAKPIA','maroon','yellow',bakpia,px=14)
    # departures on the right
    checkin(800,48,'white','terra','1');papanz(800,80,76,14,5,'CHECK-IN','walnut','yellow',10);antre((764,800,836),118,'terra')
    sekat(872,0,70,rn='gold');sekat(872,172,D,rn='gold');papanz(958,84,120,14,5,'PEMERIKSAAN','walnut','yellow',9);xray(946,104) if 0 else None
    # short scanner so the line stays compact
    xray(938,100)
    tembus(ap,1066,1112,12,92,2,60,8);kusen(1066,1112,12,92,2,1,'metal');kursi(1088,92,2,'terra');kursi(1088,156,2,'walnut');kursi(960,206,3,'terra')
    g.obj();g.front(1118,1172,2,88,2.2,('walnut',-.1));g.obj(0);g.front(1122,1168,3,76,2.5,lambda X,V,lx,lv,w,h,w3=None:(np.where(np.abs(lx-w/2)<w*.24,R('glow'),R('sand')),np.where(np.abs(lx-w/2)<w*.24,-1.2,-.5-.5*np.mod(np.abs(lx-w/2),11)/11),.25*(np.abs(lx-w/2)<w*.24)),False);papanz(1145,78,50,15,5,'GATE 2','walnut','yellow',11);palmpot(1160,246,9,44,'terra')
    lampu_(np.arange(70,W,150),60)
MORE=[[0,0,W,10]]
if __name__=='__main__':
    from PIL import Image
    g.ao(rad=(2,5,10),nd=8);g.outline();c,a=g.color();c[~a]=(18,10,22);c[g.sp==GLASS]=(120,170,225);Image.fromarray(c).save('../out/v_'+NAME+'.png')
