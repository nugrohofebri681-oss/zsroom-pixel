"""Airport grounds and Yogyakarta: python3 bandaluar.py NAME | python3 bake_map.py bandaluar NAME.  lsw lswap sub jogja (adaptations, not surveys)"""
import sys,ast,numpy as np
from core import *
import core,props
from props import *
NAME=sys.argv[2] if len(sys.argv)>2 else sys.argv[1]
W,D=dict(lsw=(1240,340),lswap=(980,340),sub=(1640,340),jogja=(2000,340))[NAME];OX,OY=20,246
g=G(W+40,598,OX,OY);use(g);WIN_,LAMPH,SIGN,STRG,BULB,SGN=2,3,4,1,7,4;WH=120
F=64;Hhi=np.zeros((D+40,W+40));Hlo=np.zeros((D+40,W+40));SW0,SW1,GT1,RD1,KB1=158,194,202,300,308
exec(open('_townfn.py').read())
SOL=[];_solid=solid
def solid(*a): SOL.append(a);_solid(*a)
_s=open('mainst.py').read().replace('for q in(430,1770)','for q in(%s,%s)'%dict(lsw=(420,810),lswap=(1,2),sub=(420,930),jogja=(240,1180))[NAME])
for n in ast.parse(_s).body:
    if isinstance(n,ast.FunctionDef) and n.name not in('solid','sh','mie','kel'): exec(ast.get_source_segment(_s,n))
cut=lambda a,b:_s[_s.index(a):_s.index(b)]
_k=open('kampus.py').read();exec(_k[_k.index('def pinto'):_k.index('# =============================================== the gate')]);exec(_k[_k.index('def gable'):_k.index('gable(Cc')])
exec(open('_udara.py').read());exec(open('_shopfn.py').read())
rs=np.random.RandomState(12);MORE=[]
g.obj(0);g.top(-20,W+20,-46,D+14,0,grass,False)
def plaza(x0,x1,y0,y1,rn='paving',d=-.8): g.obj(0);g.top(x0,x1,y0,y1,.12,lambda X,Y,lx,lv,w,h,w3=None:conblock(X,Y,lx,lv,w,h,rn=rn,d=d),False)
def jalan():
    g.top(-20,W+20,SW0,SW1,.2,pave,False);g.top(-20,W+20,SW1-9,SW1-4,.3,guide,False)
    g.top(-20,W+20,SW1,GT1-2,.1,slab,False);g.obj(2);g.front(-20,W+20,0,2,GT1,kerb,False);g.top(-20,W+20,GT1-3,GT1,2,kerb,False)
    g.obj(0);g.top(-20,W+20,GT1,RD1,0,road2,False);g.obj(2);g.top(-20,W+20,RD1+2,RD1+5,2,kerb,False);g.front(-20,W+20,0,2,RD1+5.01,kerb,False)
def langit(hills=True,gunung=None):
    g.gr=GLASS;g.obj(0);g.paint(-20,W+20,-OY,-38,lambda X,V:(V<1e9,'blue',4.,0,(0,1,0)),-60);g.gr=9
    if hills: ridge(166,30,.005,'lilac',3.3,-59,61);ridge(146,22,.010,'teal',3.,-58,62)
    if gunung:
        for xm,hh,ww,pl in gunung:
            def f(X,V): u=np.abs(X-xm)/ww;z=-V-60;e=hh*np.clip(1-u,0,1)**1.7+3*(vn(X*.09,0*X,4)-.5)*(u<.9);top=(z>hh*.985-2);return (z<e)&~top|(z<20),np.where(z>hh*(.66+.5*(vn(X*.07,0*X,6)-.5)),R('metal'),R('lilac')),3.5-.55*np.clip((X-xm)/ww*6,-1,1)*np.clip(z/hh*1.6,0,1)+.9*(vn((X-xm)*.05/(1.15-z/hh*.8),z*.012,7)-.5)+.5*(z>hh*.66)-.2*z/hh
            g.obj(0);g.paint(xm-ww,xm+ww,-OY,-60,f,-59)
            g.paint(xm-10,xm+46,-60-hh-26,-60-hh+6,lambda X,V:(vn((X-xm)*.07+1,V*.11,9)*np.exp(-np.hypot((X-xm-16)/22,(V+60+hh+9+.3*(X-xm))/9)**2)>.28,'white',4.4),-58.9)
def pohon(gap=lambda x:False,lo=(54,78),n2=True):
    for i in range(int((W+40)/28)+1):
        x=-15+i*28+rs.uniform(-8,8)
        if not gap(x): leaves(x,-rs.uniform(*lo),25,21,-46+i*.01,'leaf' if i%3 else 'sage',50,7,2.5,2.4+.3*(i%2),1200+i)
    if n2:
        for i in range(int((W+40)/28)+1):
            x=-25+i*28+rs.uniform(-8,8)
            if not gap(x): leaves(x,-rs.uniform(14,36),25,20,-44+i*.01,'leaf' if i%4 else 'grass',50,7,2.5,2.9+.3*(i%2),1400+i)
    g.obj(0);g.paint(-20,W+20,-62,-4,lambda X,V:((V>-60)&~np.vectorize(gap)(X),'leaf',1.1+.9*vn(X*.14,V*.14,8)),-49);g.gr=0
def joglo(x0,x1,ez,eY,rn='terra',s=1.,top=None,sd=3):
    """two-tier Javanese roof"""
    w=x1-x0;m=w*.27;h1=24*s;h2_=40*s;rooftile(x0,x1,ez,eY,ez+h1,eY-34*s,m,m,rn,sd);a,b=x0+m-3,x1-m+3;q=min((b-a)*.24,34*s);rooftile(a,b,ez+h1+1,eY-33*s,ez+h1+h2_,eY-44*s,q,q,top or rn,sd+1)
    for x in(a+q,b-q): g.obj(3);g.line((x,eY-44*s-ez-h1-h2_),(x+(-5 if x<(a+b)/2 else 5)*s,eY-44*s-ez-h1-h2_-8*s),2.2,'gold',4.8,eY-40*s)
def pintu(xc,w,h,s,bg,fg,Y=F,em=.5,px=11,lw=None):
    """automatic glass doors with a lit sign"""
    g.gr=WIN_;g.obj(0);g.front(xc-w/2,xc+w/2,3,h,Y+.4,back('cream',-1.1,em,30),False);g.gr=0;glazing(xc-w/2,xc,3,h,Y+1,1);glazing(xc,xc+w/2,3,h,Y+1,1);[g.front(xc+a-.7,xc+a+.7,24,42,Y+1.4,('metal',1),False) for a in(-3,3)]
    lw=lw or w+14;g.obj();g.cube(xc-lw/2,Y,h+2,lw,7,17,(bg,-.1),(bg,.5));g.gr=SIGN;letter(s,xc,h+10.5,Y+7.4,px,fg,6,None,.8);g.gr=0
def rumput():
    for i in range(int(W/10)): tuft(rs.uniform(-10,W+10),rs.uniform(KB1+6,D+4),6,rs.uniform(6,11),'grass',4200+i)
    for i in range(int(W/48)+1): shrub(i*51+rs.uniform(-10,10),D+6+rs.uniform(-3,4),rs.uniform(14,23),rs.uniform(8,12),'leaf' if i%3 else 'sage',4300+i,56,((('white',9,2.1,'yellow'),('pink',9,2.2,'rose'),('yellow',9,2.,'gold'),None)[i%4]),4.6)
def lampu(xs): exec(cut("LX=(","PX=(").replace("LX=(206,590,844,1022,1394,1806)","LX=(%s,)"%','.join(map(str,xs))),globals())
def parkir(x0,x1,y0,y1,n):
    g.obj(0);g.top(x0,x1,y0,y1,.14,lambda X,Y,lx,lv,w,h,w3=None:(np.where((np.mod(lx,w/n)<3)|(lv<3),R('white'),R('road')),np.where((np.mod(lx,w/n)<3)|(lv<3),-1.0,-1.9+.5*(vn(X*.05,Y*.06,3)-.5)+.4*(h2(X,Y,5)-.5)),0),False)
def tong2(x,y,c): g.obj();g.sdf((x-8,x+8,y-8,y+8,0,24),[(cyl((x,y,0),5.6,18,1,.85,6.6),(c,0),1.5),(cyl((x,y,18),7.2,2.6,1,.85),(c,.4),1.5)]);solid(x-5,x+5,y-5,y+5,20)
def kipas(x,y):   # windsock
    g.obj();g.front(x-1.2,x+1.2,0,92,y,('white',0));g.obj();g.paint(x,x+40,y-94,y-74,lambda X,V:(np.abs(V-(y-85+(X-x)*.16))<6.4-(X-x)*.09,np.where(((X-x)//7).astype(int)%2==0,R('orange'),R('white')),4.3-.25*(V-y+85)),y+.5)
# =============================================================== Malikussaleh, the front
if NAME=='lsw':
    langit(True);T0,T1=300,930;Tc=(T0+T1)/2
    # rice fields and the strip with an ATR behind the fence
    pohon(lambda x:x<286,(50,70));g.gr=9;[leaves(-15+i*24,-rs.uniform(52,60),22,11,-50+i*.01,'sage' if i%2 else 'leaf',36,6,2.2,2.7,4700+i) for i in range(13)];g.gr=0
    g.obj(0);g.top(-20,300,-44,-10,0,lambda X,Y,lx,lv,w,h,w3=None:(full(X,'metal'),-.9+.3*(vn(X*.03,Y*.08,3)-.5),0),False);pesawat(150,-8,'atr',0,.98,-1,'white','maroon','maroon','ACEH AIR',True,False);MORE.append([0,0,300,20])
    for x in np.arange(-14,T0-4,26): g.obj(0);g.front(x,x+1.6,0,40,16,('white',.2),False)
    g.obj(0);g.paint(-20,T0,16-38,16-2,lambda X,V:((np.abs(np.mod(X+V,6)-3)<.45)|(np.abs(np.mod(X-V,6)-3)<.45),'metal',4.3),16.2);g.front(-20,T0,38,40,16.3,('white',.3),False);solid(-20,T0,14,18,40)
    for a in((-20,300,26,SW0),(T0-20,T1+20,F-4,SW0)): plaza(*a)
    jalan()
    # the building: cream walls, green trim, a wide hipped roof with a curved Aceh gable over the doors
    body(T0,T1,104,plaster('cream','leaf',22,.1,-.2))
    for x0,x1 in((T0+12,T0+126),(T1-136,T1-22)):
        g.gr=WIN_;g.obj(0);g.front(x0,x1,16,78,F+.3,back('cream',-1.0,.5,30),False);g.gr=0;[kursi_(x) for x in()] if 0 else None
        for i in range(4): x=x0+14+i*28;g.obj(0);g.front(x-9,x+9,18,40,F+.5,lambda X,V,lx,lv,w,h,w3=None:(full(X,'teal'),-.2+.5*(lv>h*.5)-np.where(np.abs(lx-w/2)<1,.8,0),0),False)
        glazing(x0,x1,14,80,F+2,4,'white');g.obj();g.cube(x0-4,F,10,x1-x0+8,8,5,('white',.2),('white',.5))
    for x in np.arange(T0+4,T1,(T1-T0-8)/9): g.obj();g.cube(x-3,F,0,6,7,100,('white',.1),('white',.4));pinto(x,90,F+7.3,.5,'leaf',3.4)
    pintu(480,54,68,'','leaf','yellow',lw=62);pintu(744,54,68,'','leaf','yellow',lw=62)
    g.obj(0);g.front(560,664,14,84,F+.3,('leaf',-.9));g.front(563,661,17,81,F+.5,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv<h*.34+4*S(lx*.03),R('leaf'),np.where(lv<h*.5+6*S(lx*.05+1),R('teal'),np.where(np.hypot(lx-w*.7,lv-h*.74)<9,R('gold'),R('orange')))),.2+.5*lv/h-.3*((lv+lx//9)%7<1),0),False);letter('PEMULIA',612,50,F+.9,13,'white',6.3,'ink');letter('JAMEE',612,36,F+.9,13,'yellow',6.3,'ink')
    rooftile(T0-20,T1+20,106,F+26,154,F-22,74,74,'leaf',5)
    # canopy over the drop-off
    for x in(412,548,676,812): pillar(x,F+32,0,98,'white',4.4);g.obj();g.cube(x-7,F+25,0,14,14,8,('tegel',0),('tegel',.4))
    rooftile(384,840,100,F+38,130,F+6,60,60,'leaf',9);solid(392,832,F+6,F+38,104,98);gable(Tc-3,102,150,54,F+39,'leaf','gold','cream');g.obj();g.cube(Tc-134,F+37,100,262,5,24,('leaf',-.8),('leaf',.3));g.gr=SIGN;letter('BANDARA MALIKUSSALEH',Tc-3,112,F+42.4,18,'yellow',6,'ink',.7);g.gr=0;pinto(Tc-3,136,F+39.4,1.1)
    for x,t,w in((480,'KEBERANGKATAN',116),(744,'KEDATANGAN',104)): papanz(x,80,w,15,F+36,t,'leaf','yellow',11.5)
    # tower
    x=982;g.obj();g.cube(x-15,20,0,30,24,128,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv%34<3,R('leaf'),R('white')),.1+.2*(vn(X*.05,V*.05,3)-.5),0),('white',.5));solid(x-15,x+15,20,44,128);[g.front(x-6,x+6,24+i*34,42+i*34,44.3,('navy',.2)) for i in range(3)]
    g.obj();g.cube(x-25,12,128,50,38,5,('leaf',0),('white',.5));g.gr=WIN_;g.obj();g.cube(x-21,16,133,42,30,22,lambda X,V,lx,lv,w,h,w3=None:(np.where(lx%21<2,R('white'),R('blue')),.3+.8*lv/h,.25),('white',.5));g.gr=0;g.obj();g.cube(x-26,11,155,52,40,6,('leaf',.1),('leaf',.5));solid(x-25,x+25,12,50,160,128);g.line((x,30-161),(x,30-186),1.2,'maroon',4.6,31);g.ball(x,30-187,1.8,'rose',5.4,32,.6)
    # parking at the right, prayer room sign, kiosk at the left
    parkir(1030,1236,84,154,4);mobil_(1056,118,'metal',1,'mpv',.52) if 0 else None
    mobil_(1094,112,'white',1);mobil_(1200,118,'maroon',-1,'sedan') if W>1300 else None;tree(1190,58,80,44,38,'leaf',71,300);scooter(1166,136,'teal',1);scooter(1198,138,'black',-1)
    def kiosk(x,y):
        g.obj();g.cube(x-46,y-22,0,92,22,70,wood('oak','x',.1),('oak',.3));g.gr=WIN_;g.obj(0);g.front(x-40,x+40,30,62,y+.3,back('yellow',-.9,.6,18),False);g.gr=0;goods(x-38,x+38,46,y+.5,10,77,('maroon','yellow','leaf','white','orange'));g.obj();g.cube(x-48,y,26,96,9,4,('white',.2),wood('walnut','x',.5));[kjar(x-34+i*13,y+4.5,30,4.2,10,c,'maroon') for i,c in enumerate(('terra','gold','leaf','cream'))];cup(x+22,y+5,30);cup(x+34,y+5,30)
        awning(x-54,x+54,66,84,y-6,y+22,'leaf','white',14);g.obj();g.cube(x-40,y-10,84,80,5,18,('walnut',0),('oak',.5));g.gr=SIGN;letter('KUPI BANDARA',x,93,y-4.7,11.5,'yellow',6,None,.7);g.gr=0;solid(x-48,x+48,y-22,y+9,70)
    kiosk(96,76);table(40,128);stool(10,132,'leaf');stool(72,134,'maroon');table(150,132);stool(120,138,'leaf');stool(182,136,'blue')
    signpost(244,70,(('BERANGKAT',12),('datang · parkir',10)),80);palm(22,40,100,8,4,1.,True);palm(286,50,104,-8,6,1.,True)
    for x in(348,866): pot(x,F+40,0,9,13,'white','band');shrub(x,F+41,13,15,'leaf',int(x),60,('pink',10,2.3,'white'),4,10)
    troli(590,F+56,'leaf',3);bench(664,F+56,50,'walnut');bench(352,F+78,46,'walnut');tong2(886,F+74,'leaf');tong2(560,F+50,'blue')
    lampu((206,866,1012));kipas(262,22)
    for i,x in enumerate((60,160,330,520,720,900,1060,1170)): planter(x,SW0+8,500+i*7)
    rumput()
# =============================================================== Malikussaleh, the apron
if NAME=='lswap':
    langit(True);pohon(lambda x:False,(44,62),False)
    def beton(X,Y,lx,lv,w,h,w3=None): i=X//120;j=Y//90;t=-.75+.25*(h2(i,j,3)-.5)+.45*(vn(X*.015,Y*.03,5)-.5)+.25*(h2(X,Y,8)-.5)-np.where((X%120<1)|(Y%90<1),.9,0)-.8*np.clip(vn(X*.008,Y*.02,15)-.66,0,1);return full(X,'metal'),t,0
    g.obj(0);g.top(-20,W+20,-6,D+14,.1,beton,False);g.top(-20,W+20,-30,-6,.05,lambda X,Y,lx,lv,w,h,w3=None:(full(X,'grass'),-.5+.6*(vn(X*.04,Y*.1,3)-.5),0),False)
    yl=('yellow',-.5);g.top(-20,W+20,232,236,.3,yl,False);g.top(560,564,120,232,.3,yl,False)
    # walkway with zebra to the stairs
    g.top(140,206,64,216,.3,lambda X,Y,lx,lv,w,h,w3=None:(np.where((lx<4)|(lx>w-5),R('leaf'),np.where(np.mod(Y,36)<18,R('white'),R('metal'))),np.where((lx<4)|(lx>w-5),-.2,-.9),0),False);g.top(206,400,196,216,.3,lambda X,Y,lx,lv,w,h,w3=None:(np.where((lv<3)|(lv>h-4),R('leaf'),R('metal')),-.4,0),False)
    # the terminal's back wall on the left
    body(-20,250,96,plaster('cream','leaf',20,.1,-.2));pintu(173,54,66,'KEDATANGAN','leaf','yellow',px=10,lw=92);pintu(66,54,66,'GATE 1','leaf','yellow',px=13,lw=70);rooftile(-60,266,98,F+22,140,F-22,10,64,'leaf',5);g.obj(0)
    for x in(8,120,236): pot(x,F+18,0,8,11,'white','band');shrub(x,F+19,11,13,'leaf',int(x)+3,50,('white',8,2.2,'yellow'),4,9)
    pesawat(600,176,'atr',0,2.15,1,'white','maroon','maroon','ACEH AIR')
    tanggapesawat(470,214,44,'white',-1) if 0 else None
    x=468;n=11;g.obj()
    for i in range(n): g.cube(x-(n-i)*6.2,186,0,6.4,24,4*(i+1),('metal',.2-.1*(i%2)),('metal',.9))
    for s in(186,209): g.line((x-n*6.2,s-4-16),(x,s-44-18),2,'white',5,s+1);[g.line((x-(n-i)*6.2,s-4*i-4),(x-(n-i)*6.2,s-4*i-19),1,'white',4.4,s+.6) for i in range(0,n+1,2)]
    solid(x-n*6.2,x,186,210,46)
    for a,b in((330,150),(330,262),(820,262),(900,150)): g.obj();g.sdf((a-7,a+7,b-6,b+7,0,20),[(cyl((a,b,0),5,2,1,.8),('orange',-.2),1.5),(cyl((a,b,2),3.6,15,.8,.8,1.2),lambda X,V,lx,lv,w,h,w3:(np.where((w3[2]>7)&(w3[2]<12),R('white'),R('orange')),.3,0),2)]);solid(a-4,a+4,b-3,b+3,16)
    # baggage tug
    a,b=846,222
    g.obj();g.cube(a,b,5,44,22,13,('yellow',.1),('yellow',.5));g.cube(a+26,b,18,15,22,12,('yellow',.2),('black',.3));[g.obj() or g.ball(a+u,b+22-4,4.6,'black',2.6,b+23) for u in(10,34)]
    for j in range(2): u=a-54*(j+1);g.obj();g.cube(u,b+2,6,46,20,3,('metal',.1),('metal',.6));[g.obj() or g.ball(u+k,b+22-4,3.6,'black',2.6,b+23) for k in(8,38)];koper_(u+12,b+14,('maroon','teal')[j],22,15,9);koper_(u+32,b+13,('orange','navy')[j],18,14,9,'white');g.line((u+46,b+14-6),(u+54,b+14-6),1.6,'metal',3.6,b+15)
    solid(a-108,a+44,b,b+22,22);kipas(930,92);lampu((40,)) if 0 else None
    for i,(u,v) in enumerate(((280,80),(330,74))): g.obj();g.front(u-1,u+1,0,30,v,('metal',.2)) if 0 else None
# =============================================================== Juanda, terminal front
if NAME=='sub':
    langit(False,((1180,150,420,1),(560,92,300,1)));pohon(lambda x:False,(34,52));T0,T1=70,1200
    for a in((-20,W+20,F-6,SW0),): plaza(*a,rn='metal',d=-.4)
    jalan()
    body(T0,T1,150,lambda X,V,lx,lv,w,h,w3=None:(full(X,'white'),.15+.2*(vn(X*.03,V*.04,5)-.5)-np.where((lv%50==0)|(lx%150==0),.5,0),0))
    # ground floor glass, first floor glass
    for z0,z1,em in((6,72,.5),(86,138,.42)):
        g.gr=WIN_;g.obj(0);g.front(T0+12,T1-12,z0,z1,F+.3,back('cream',-1.1,em,32),False);g.gr=0
        if z0<20:
            for i in range(26): x=T0+30+i*42;c=('navy','blue','orange','teal')[i%4];g.obj(0);g.front(x-12,x+12,8,26,F+.5,(c,-.3),False);g.front(x-8,x+8,30,38,F+.5,('screen',0,.3),False)
        else:
            for i in range(20): x=T0+36+i*55;g.obj(0);g.front(x-16,x+16,112,122,F+.5,('navy',.2,.2),False) if i%3 else palmpot.__class__ and g.front(x-3,x+3,88,110,F+.5,('leaf',.2),False)
        glazing(T0+12,T1-12,z0,z1,F+3,24,'metal')
    for x in np.linspace(T0+4,T1-4,13): g.obj();g.cube(x-4,F,0,8,14,146,('white',.3),('white',.6));g.front(x-4,x+4,40,52,F+14.2,lambda X,V,lx,lv,w,h,w3=None:(np.where(np.abs(lx-w/2)+np.abs(lv-h/2)<7,R('gold'),R('walnut')),.2,0),False)
    for xc,s,bg in((270,'KEBERANGKATAN A','navy'),(560,'KEBERANGKATAN B','navy'),(960,'KEDATANGAN','leaf')): pintu(xc,62,68,'',bg,'yellow',F+3,lw=70)
    # three joglo roofs over a teak cornice, as at the real terminal
    g.obj();g.cube(T0-6,F-2,148,T1-T0+12,20,9,wood('walnut','x',.3),('walnut',.6));solid(T0-6,T1+6,F-2,F+18,157,148)
    for a,b in((T0-26,T0+370),(T0+374,T0+756),(T0+760,T1+26)): joglo(a,b,158,F+34,'terra',.92,'terra',int(a)+50)
    # the long drop-off canopy
    for x in range(120,1180,118): g.obj();g.sdf((x-9,x+9,F+18,F+36,0,98),[(cyl((x,F+27,0),4.4,84,1,.9),('white',.2),1.5),(cap((x,F+27,84),(x-7,F+27,96),2),('white',.2),1.5),(cap((x,F+27,84),(x+7,F+27,96),2),('white',.2),1.5),(cyl((x,F+27,0),6.4,7,1,.9),('walnut',.2),1.5)]);solid(x-5,x+5,F+22,F+32,96)
    g.obj();g.cube(96,F,96,1080,32,6,('navy',-.1),lambda X,Y,lx,lv,w,h,w3=None:(np.where(lx%118<4,R('metal'),R('white')),.25-.3*lv/h,0));solid(96,1176,F,F+32,102,96);g.obj();g.cube(430,F+28,102,420,5,27,('navy',-.5),('navy',.4));g.gr=SIGN;letter('BANDARA INTERNASIONAL JUANDA',640,115.5,F+33.4,18.5,'white',6.2,None,.8);g.gr=0
    for x,t in((190,'1A'),(1090,'1B')): g.obj();g.cube(x-22,F+28,102,44,5,25,('yellow',0),('yellow',.5));letter(t,x,114,F+33.4,21,'black',1.2)
    for x,t,bg in((270,'KEBERANGKATAN A','navy'),(560,'KEBERANGKATAN B','navy'),(960,'KEDATANGAN','leaf')): papanz(x,79,128,15,F+31,t,bg,'yellow',11.5)
    for i,x in enumerate((170,400,690,860,1120)): palmpot(x,F+52,i+60,40)
    troli(330,F+46,'navy',4);troli(1030,F+46,'navy',4);bench(470,F+44,54,'walnut');bench(790,F+44,54,'walnut');tong(510,F+46);tong(900,F+46)
    # garden gate (candi bentar) and the rawon stall, parking
    for s in(-1,1):
        x=1250+s*26
        for i in range(7): w=34-i*4;x0=x if s>0 else x-w;g.obj();g.cube(x0,F+2+i*1.2,i*15,w,20-i*2,15,lambda X,V,lx,lv,ww,h,w3=None:(full(X,'terra'),-.1+.4*(h2(X//9,V//4,3)-.5)-np.where(V%5==0,.6,0),0),('metal',.3))
        solid(min(x,x+s*34),max(x,x+s*34),F,F+22,100)
    g.obj();g.cube(1206,F+30,0,88,12,12,('white',.2),('white',.5));letter('TAMAN',1250,6,F+42.3,8,'walnut',2)
    ruko(1310,1452,'cream','terra','RAWON BU TIN','yellow','maroon',1,17,'oak',('yellow','white'),'tankb','rawon · rujak cingur · es dawet')
    g.obj();g.cube(1322,F,0,116,9,28,wood('oak','x',.1),('white',.5));[kjar(1330+i*12,F+5,28,4,9,c,'maroon') for i,c in enumerate(('gold','terra','cream'))];g.obj();g.sdf((1386,1420,F-3,F+13,28,48),[(cyl((1403,F+5,28),12,15,1.5,.6),('metal',.4),2),(ell((1403,F+5,43.4),(10.6,6.4,2)),('black',.5),1)])
    table(1340,128);stool(1308,132,'maroon');stool(1372,134,'maroon');table(1426,130);stool(1394,136,'blue');stool(1458,136,'blue')
    parkir(1476,1640,84,154,2);mobil_(1552,104,'blue',-1);scooter(1508,142,'maroon',1);scooter(1586,144,'black',-1);tree(1478,60,84,44,40,'leaf',81,300);tree(1610,54,84,44,40,'leaf',82,300);tree(24,50,82,38,36,'leaf',83,260)
    signpost(1206,F+78,(('PARKIR',13),('jemputan',10)),58) if 0 else None
    lampu((66,366,908,1196,1470))
    for i,x in enumerate((120,240,480,560,760,830,1010,1100,1280,1380,1560)): planter(x,SW0+8,500+i*7)
    rumput()
# =============================================================== Yogyakarta
def kawung(rn,ed,s=17,d=0.):
    def f(X,V,lx,lv,w,h,w3=None):
        u=np.mod(lx,s)-s/2;v=np.mod(lv,s)-s/2;m=np.zeros(np.shape(X),bool)
        for c,e in((1,1),(1,-1)): p=(u*c+v*e)/1.414;q=(u*c-v*e)/1.414;m|=(np.hypot((np.abs(p)-s*.27)/(s*.24),q/(s*.13))<1)
        r,t=mix(full(X,rn),d,m,ed,d+.3);return r,t,0
    return f
def becakj(x,y,f=1):
    """the Yogyakarta pedicab: passengers sit in front"""
    for u,r in((-22,8),(14,9),(25,9)): g.obj();g.sdf((x+f*u-r-2,x+f*u+r+2,y-2+(u==25)*6,y+10+(u==25)*6,0,2*r+2),[(torus((x+f*u,y+4+(u==25)*6,r),r-1.4,1.2,1),'black',1),(ell((x+f*u,y+4+(u==25)*6,r),(1.8,1.5,1.8)),'metal',2)]+[(cap((x+f*u+np.cos(t)*(r-2),y+4+(u==25)*6,r+np.sin(t)*(r-2)),(x+f*u-np.cos(t)*(r-2),y+4+(u==25)*6,r-np.sin(t)*(r-2)),.45),'metal',1) for t in(0,pi/3,2*pi/3)])
    g.obj();g.sdf((x-40,x+44,y-10,y+14,8,62),[(box((x+f*18,y+4,18),(15,9,5),3),lambda X,V,lx,lv,w,h,w3:(np.where(np.abs(np.mod(w3[0],12)-6)<2,R('yellow'),R('maroon')),.2,0),2),(box((x+f*9,y+4,31),(3,9,11),2),('maroon',.1),2),(box((x+f*20,y+4,25),(11,8,2.4),1.6),('navy',.5),2),(cap((x+f*6,y+4,34),(x+f*6,y+4,54),1),'metal',2),(cap((x+f*6,y+4,16),(x-f*22,y+4,10),1.4),('navy',.3),2),(cap((x-f*16,y+4,12),(x-f*15,y+4,31),1.2),('navy',.3),2),(box((x-f*15,y+4,32),(5,3,1.6),1.4),'black',2)])
    g.obj();g.paint(x+f*18-22,x+f*18+22,y+10-66,y+10-48,lambda X,V:(((V-(y+10-64))>((X-x-f*18)/21)**2*9)&((V-(y+10-64))<((X-x-f*18)/21)**2*7+6)&(np.abs(X-x-f*18)<20),np.where(((X-x)//7).astype(int)%2==0,R('leaf'),R('yellow')),4.2-.06*(X-x-f*18)),y+11);solid(x-30,x+34,y-4,y+12,46)
def andong(x,y):
    """horse and carriage facing right"""
    for u,r in((-34,13),(-2,10)): g.obj();g.sdf((x+u-r-2,x+u+r+2,y+4,y+14,0,2*r+2),[(torus((x+u,y+9,r),r-1.6,1.4,1),('gold',.2),1),(ell((x+u,y+9,r),(2.4,1.8,2.4)),('maroon',.4),2)]+[(cap((x+u+np.cos(t)*(r-2),y+9,r+np.sin(t)*(r-2)),(x+u-np.cos(t)*(r-2),y+9,r-np.sin(t)*(r-2)),.6),('gold',0),1) for t in(0,pi/4,pi/2,3*pi/4)])
    g.obj();g.sdf((x-56,x+14,y-10,y+10,14,46),[(smin(4,box((x-28,y,22),(21,9,5),4),box((x-47,y,32),(3,9,11),2.6)),lambda X,V,lx,lv,w,h,w3:(np.where(np.abs(w3[2]-20)<1,R('gold'),R('maroon')),.2,0),2),(box((x-32,y,28.6),(11,8,2.4),1.6),('navy',.5),2),(box((x-2,y,30),(8,8,2.4),1.6),('navy',.5),2),(box((x+1,y,24),(3,8,7),2),('maroon',.2),2)])
    for a in(-46,-6): g.obj();g.front(x+a,x+a+1.4,34,64,y+6,('gold',.2))
    g.obj();g.paint(x-58,x+12,y+8-80,y+8-58,lambda X,V:((lambda u,v:(v>u*u*13)&(v<u*u*9+9))((X-x+23)/34,V-y-8+79),np.where(np.mod(X,12)<1.5,R('gold'),R('black')),4.2-.03*(X-x+23)),y+9)
    b='walnut';hx=x+44
    g.obj();g.sdf((x+14,x+92,y-9,y+10,0,68),[(smin(6,cap((hx-14,y,32),(hx+12,y,33),8.4,8.8),cap((hx+14,y,37),(hx+27,y,52),6.4,4.2),cap((hx+27,y,53),(hx+38,y,45),4.4,2.9)),lambda X,V,lx,lv,w,h,w3:(full(w3[0],b),.35,0),2)]+[(smin(2,cap((hx+u,y+v,27),(hx+u+k,y+v,14),3.6,2.2),cap((hx+u+k,y+v,14),(hx+u+k*.4,y+v,2),2,1.8)),(b,.1-.4*(v<0)),1) for u,v,k in((-17,4,-2),(-14,-4,2),(13,4,2),(16,-4,-1))]+[(cap((hx+26,y-2,57),(hx+25,y-2,63),1.5,.8),b,2),(smin(3,cap((hx+24,y,57),(hx+15,y,47),2.4),cap((hx+15,y,47),(hx+8,y,41),2,1.4)),'black',2.5),(cap((hx-22,y,36),(hx-29,y,20),2.4,3.2),'black',1.5),(box((hx+1,y,33),(2,9.6,9.4),1.6),('maroon',.3),2)])
    g.line((x+2,y+8-26),(hx+14,y+8-33),1.2,'gold',4.2,y+10);g.ball(hx+30.5,y-53,1.,'black',1.6,y+11);solid(x-52,x+80,y-7,y+12,44)
if NAME=='jogja':
    langit(False,((1000,158,520,1),));pohon(lambda x:False,(40,60))
    for i in range(22):
        x=30+i*92+rs.uniform(-12,12);w=rs.uniform(44,66);h=rs.uniform(40,58);c=('cream','white','sand','mint')[i%4];g.gr=9;g.obj(0);g.front(x,x+w,0,h,-40+.01*i,lambda X,V,lx,lv,ww,hh,w3=None:(np.where((lx%26>7)&(lx%26<17)&(lv%40>14)&(lv%40<30),R('walnut'),R(c)),-.8,0),False);rooftile(x-7,x+w+7,h,-38,h+22,-44,16,16,'terra',i);g.gr=0
    plaza(-20,W+20,F-6,SW0,'terra',-.5);g.obj(0);jalan()
    # -- the white monument on its little plaza
    def tugu(x,y):
        g.obj();g.cube(x-34,y-24,0,68,44,7,('metal',-.3),('metal',.3));g.cube(x-25,y-18,7,50,33,7,('white',0),('white',.4))
        for i,(w,h,z) in enumerate(((36,34,14),(28,8,48),(23,42,56))):
            g.obj();g.cube(x-w/2,y-w*.36,z,w,w*.7,h,lambda X,V,lx,lv,ww,hh,w3=None:(np.where((lv<3)|(lv>hh-4)|(lx<2)|(lx>ww-3),R('gold'),R('white')),.1-.25*(lx/ww),0),('gold',.5));g.obj(0)
            if h>20: g.front(x-w*.3,x+w*.3,z+7,z+h-8,y+w*.34+.2,lambda X,V,lx,lv,ww,hh,w3=None:(np.where((lx<2)|(lx>ww-3)|(lv<2)|(lv>hh-3)|(np.hypot(lx-ww/2,(lv-hh/2)*.6)<5),R('gold'),R('white')),-.3,0),False)
        g.obj();g.sdf((x-14,x+14,y-12,y+12,98,166),[(cyl((x,y,98),11,5,1,.85),('gold',.4),2),(cyl((x,y,103),8.6,30,1,.85,6),lambda X,V,lx,lv,w,h,w3:(np.where(np.mod(w3[2]-103,15)<2,R('gold'),R('white')),.3,0),2),(cyl((x,y,133),8,3,1,.85),('gold',.5),2),(cyl((x,y,136),6,18,1,.85,1.2),lambda X,V,lx,lv,w,h,w3:(full(w3[0],'gold'),.3+.6*S(w3[2]*1.2+np.arctan2(w3[1]-y,w3[0]-x)*2),0),2),(ell((x,y,157),(2.2,2,3)),('gold',.9),2)]);solid(x-34,x+34,y-24,y+20,160)
        for s in(-1,1): planter(x+s*62,y+16,40+s)
    tugu(150,112);letter('',0,0,0,8,'white')
    # -- homestay: a limasan house with a gate and a garden
    H0,H1=262,470;Hc=(H0+H1)/2;body(H0,H1,92,wood('oak','z',-.2));g.obj();g.front(H0,H1,0,16,F+.4,('white',.1))
    for x in(H0+44,H1-44): wind(x-20,x+20,30,70,F,'walnut','yellow')
    fdoor(Hc,76,F,'walnut',5);g.gr=0;porch(H0-4,H1+4,F,F+34,6,'terra')
    for x in(H0+4,Hc-34,Hc+34,H1-4): pillar(x,F+28,6,92,'walnut',3.2)
    joglo(H0-26,H1+26,94,F+42,'terra',1.,'terra',90);g.obj();g.cube(Hc-52,F+38,76,104,4,17,wood('walnut','x',.1),('gold',.3));g.gr=SIGN;letter('OMAH TENTREM',Hc,84.5,F+42.4,12.5,'yellow',6,None,.7);g.gr=0
    for x in(H0+22,H1-22): kjar(x,F+28,6,7,13,'terra','walnut');g.obj(3);[g.leaf(x+rs.uniform(-2,2),F+28-20,-pi/2+rs.uniform(-1,1),14,2.6,'leaf',3.6,F+29+i*.01,rs.uniform(-.6,.6),True,1,4) for i in range(8)]
    bench(Hc-58,F+22,40,'walnut',6);[lanternh(x,F+30,80,'orange',.8,90) for x in(H0+30,H1-30)]
    tree(498,40,92,40,36,'leaf',91,260)
    # -- shops along the street
    ruko(528,668,'cream','walnut','BATIK SEKAR','yellow','walnut',1,17,'oak',('yellow','white'),None,'tulis · cap · kain · kemeja')
    for i,(c,d) in enumerate((('walnut','gold'),('navy','cream'),('maroon','gold'),('teal','cream'),('black','oak'))): x=540+i*25;g.obj();g.front(x-10,x+10,16,66,F+6+.1*i,kawung(c,d,15,.1));g.obj();g.front(x-10,x+10,65,67.5,F+6.6+.1*i,wood('oak','x',.4))
    ruko(676,806,'white','maroon','BAKPIA 27','yellow','maroon',2,21,'yellow',('white','yellow'),'tank','hangat · kacang hijau · keju')
    for i,z in enumerate((20,36,52)): g.obj();g.cube(688,F,z-2,106,4,1.8,wood('oak','x',.2));goods(690,792,z,F+4.1,12,131+i,('yellow','maroon','leaf','orange','gold'))
    g.obj();g.cube(690,F+3,3,70,9,15,('maroon',.1),('white',.5));[g.ball(698+i*9,F+10-20,3.4,'gold',4.6,F+12.4,sq=.8) for i in range(7)]
    ruko(814,946,'mint','white','OLEH-OLEH','white','teal',1,18,'cream',('mint','yellow'),'dish','blangkon · kaos · gantungan')
    for i,(x,c) in enumerate(((830,'white'),(856,'black'),(882,'maroon'),(908,'teal'),(930,'yellow'))):
        g.obj();g.paint(x-11,x+11,F+6-66,F+6-36,lambda X,V:((np.abs(X-x)<7)&(V<F+6-37)|((np.abs(X-x)<11-(V-F-6+66)*.1)&(V<F+6-56)),c,3.9-.4*(X>x)+.3*S((X-x)*.8)),F+6.2);letter('JOGJA',x,54,F+6.6,5.5,'white' if c not in('white','yellow') else 'maroon',5.8 if c not in('white','yellow') else 3)
        g.obj();g.sdf((x-8,x+8,F+2,F+14,6,22),[(ell((x,F+8,12),(6,4.6,5)),kawung('walnut','gold',7),2),(ell((x-4,F+5,11),(2.4,2,2)),('walnut',.4),2)]) if i<4 else None
    # -- the street sign everyone photographs
    x=986;g.obj();g.front(x-2,x+2,0,98,F+70,('leaf',-.3));g.obj();g.cube(x-46,F+67,76,92,4,20,('leaf',-.9),('leaf',.3));g.front(x-44,x+44,78,94,F+71.1,('leaf',-.5),False);g.gr=SIGN;letter('Jl. MALIOBORO',x,86,F+71.4,12.5,'white',6.3,None,.6);g.gr=0;g.ball(x,F+70-100,3,'gold',5,F+71);solid(x-2,x+2,F+68,F+72,98);planter(x-34,F+66,77) if 0 else None
    # -- gudeg lesehan under a tarp
    a,b=1030,1180;g.obj(0);g.top(a,b,F+24,F+74,.4,lambda X,Y,lx,lv,w,h,w3=None:(np.where((lx//10+lv//10)%2==0,R('sand'),R('oak')),-.3+.4*((lx+lv)%4<1),0),False);body(a-14,b+14,84,plaster('sand','walnut',20,0,-.2));g.obj(0);g.front(a,b,26,76,F+.4,('maroon',-.7));letter('GUDEG YU NING',(a+b)/2,63,F+.8,14,'yellow',6);letter('lesehan · krecek · telur · areh',(a+b)/2,48,F+.8,8.5,'white',6);letter('buka sampai malam',(a+b)/2,36,F+.8,8,'gold',5)
    awning(a-16,b+16,86,104,F-2,F+46,'orange','blue',20);
    for x in(a-10,b+10): pillar(x,F+42,0,88,'oak',1.6)
    for x in(1066,1144):
        g.obj();g.sdf((x-27,x+27,F+40,F+66,0,16),[(box((x,F+53,10),(24,10,1.6),1),wood('walnut','x',.4),2)]+[(box((x+u,F+53+v,4),(1.6,1.6,5),.6),('walnut',0),1) for u in(-20,20) for v in(-7,7)]);solid(x-24,x+24,F+43,F+63,11)
        for u,c in((-12,'walnut'),(8,'maroon')): g.obj();g.sdf((x+u-7,x+u+7,F+47,F+60,11.4,18),[(cyl((x+u,F+53,11.6),5.4,1.2,.4,.8),('leaf',.2),2),(ell((x+u,F+53,13),(3.8,3,1.9)),(c,.5),2),(ell((x+u+2,F+54,13.6),(1.6,1.3,1.6)),('cream',.7),2)])
        cup(x+19,F+54,12)
    g.obj();g.cube(a+2,F+4,0,42,14,24,wood('oak','x',.1),('oak',.5));[kjar(a+10+i*13,F+11,24,5,9,c,'walnut') for i,c in enumerate(('walnut','terra','black'))]
    # -- angkringan
    def isi(x,y):
        for i in range(3): g.obj();g.cube(x-28+i*15,y-7,29,13,11,4,('white',.2),(('gold','walnut','leaf')[i],.3));[g.ball(x-26+i*15+j*4,y-34+1,1.9,('cream','orange','terra')[i],4.6,y+5) for j in range(3)]
        g.obj();g.sdf((x+16,x+30,y-7,y+7,29,46),[(cyl((x+23,y,29),6,10,1.4,.85,4.6),('metal',.5),2),(cap((x+27,y,34),(x+32,y,39),1),('metal',.6),2)]);g.gr=STRG;g.ball(x,y+4-62,2.8,'glow',6,y+5,1.);g.gr=0
    cart(1262,F+44,'ANGKRINGAN','walnut','orange','blue',isi);stool(1216,F+50,'maroon');stool(1308,F+52,'blue');stool(1232,F+72,'leaf');stool(1292,F+74,'maroon');g.obj(0);g.top(1204,1240,F+78,F+92,.5,cloth('maroon',-.3),False) if 0 else None
    tree(1262,32,98,50,42,'leaf',92,340)
    # -- the palace pavilion and the square with its two fenced banyans
    P0,P1=1390,1640;Pc=(P0+P1)/2;g.obj();g.cube(P0-6,F-34,0,P1-P0+12,64,12,('metal',-.2),tiles('tegel',20,-.5,1.2,.25,5) if 0 else ('tegel',.2));solid(P0-6,P1+6,F-34,F+30,13);step(Pc-34,Pc+34,F+30,6,8)
    g.obj(0);g.front(P0+6,P1-6,12,84,F-24,lambda X,V,lx,lv,w,h,w3=None:(np.where((lx%40>6)&(lx%40<34)&(lv>10)&(lv<h-16),R('leaf'),R('gold')),-1.0+.4*lv/h-np.where((lx%40==20),.6,0),0),False)
    for y in(F-16,F+22):
        for x in np.linspace(P0+6,P1-6,6): g.obj();g.cube(x-3.4,y-3,12,6.8,6,80,lambda X,V,lx,lv,w,h,w3=None:(np.where((lv<8)|(lv>h-12)|(np.abs(lv-h*.45)<3),R('gold'),R('leaf')),-.1,0),('gold',.4))
    joglo(P0-34,P1+34,92,F+38,'terra',1.25,'terra',95);g.obj();g.cube(Pc-58,F+34,80,116,4,15,('leaf',-.6),('gold',.4));g.gr=SIGN;letter('BALE PENDAPA',Pc,87.5,F+38.4,12,'yellow',6,None,.6);g.gr=0
    for i,(u,w_) in enumerate(((-70,26),(-36,30),(4,34),(48,28))): x=Pc+u;g.obj();g.cube(x-w_/2,F-10,12,w_,12,11,lambda X,V,lx,lv,w,h,w3=None:(np.where((lv<2)|(lv>h-3),R('gold'),R('maroon')),0,0),('walnut',.2));[g.ball(x-w_/2+5+j*6,F-4-24.5,2.5,'gold',5.,F+3) for j in range(int(w_/6))]   # gamelan
    g.obj(0);g.top(1690,1984,F-10,SW0-2,.5,lambda X,Y,lx,lv,w,h,w3=None:(np.where(vn(X*.04,Y*.07,5)>.52,R('grass'),R('sand')),-.5+.5*(vn(X*.06,Y*.09,3)-.5)+.3*(h2(X,Y,4)-.5),0),False)
    for x,sd in((1756,93),(1918,94)):
        tree(x,F+8,92,70,52,'leaf',sd,520)
        g.obj();g.cube(x-32,F-8,0,64,30,16,('white',.1),('white',.5));g.cube(x-29,F-5,16,58,24,1,('leaf',-.6)) if 0 else None;[g.front(x-32+i*8,x-29+i*8,16,27,F+22,('white',.3)) for i in range(8)];g.front(x-32,x+32,25,28,F+22.2,('leaf',.1));solid(x-32,x+32,F-8,F+22,28)
    signpost(1664,F+66,(('ALUN-ALUN',13),('beringin kembar',9)),86)
    andong(1560,146);becakj(900,140,1);becakj(1010,148,-1)
    for x in(226,508,740,1120,1350): bench(x,142,44,'walnut') if x in(226,740) else tong2(x,138,('leaf','yellow','blue')[x%3])
    # the old street lamps, and planters
    for x in(80,330,620,880,1200,1410,1680,1900):
        yy=SW1-10;g.obj();g.sdf((x-20,x+20,yy-5,yy+14,0,118),[(cap((x,yy,0),(x,yy,104),2.2,1.5),('leaf',-1.2),1.5),(cyl((x,yy,0),5,12,1.4,.9,3),('leaf',-1.),1.5),(cap((x-13,yy+2,98),(x+13,yy+2,98),1.2),('leaf',-1.),1.5),(ell((x,yy,106),(2.6,2.4,3)),('gold',.3),2)]);g.gr=LAMPH
        for s in(-13,13): g.obj();g.sdf((x+s-6,x+s+6,yy-3,yy+8,84,100),[(cyl((x+s,yy+2,87),3,9,1,.9,4.4),('glow',.8,1.),1.5),(cyl((x+s,yy+2,96),4.8,2.4,.8,.9,2.6),('leaf',-1.),2)])
        g.gr=0;solid(x-2,x+2,yy-2,yy+2,112)
    for i,x in enumerate((110,210,400,560,700,800,950,1070,1160,1470,1620,1760,1850,1960)): planter(x,SW0+8,500+i*7)
    rumput()
if __name__=='__main__':
    from PIL import Image
    g.outline();c,a=g.color();c[~a]=(18,10,22);c[g.sp==10]=(120,170,225);Image.fromarray(c).save('../out/v_'+NAME+'.png')
