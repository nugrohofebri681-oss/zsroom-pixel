"""Inside Aceh's far end: python3 sabangdalam.py NAME (preview) or bake_map.py sabangdalam NAME.  btjin bungal resto"""
import sys
_b=open('jogjadalam.py').read();_h=_b[:_b.index("if NAME=='bering':")]
_h=_h.replace("W,D=dict(bering=(1100,270),hotell=(660,246),hotelk=(560,236),sumur=(520,256))[NAME]","W,D=dict(btjin=(1180,270),bungal=(760,212),resto=(940,236))[NAME]")
exec(_h)
LAUT_=11   # group of moving water seen from indoors
def pintoa(x0,x1,z0,z1,Y,c='teal',d='gold',s=52):
    """frieze of pinto-Aceh gates: a pointed gate between curling leaves"""
    def f(X,V,lx,lv,w,h,w3=None):
        u=np.mod(lx,s)/s-.5;v=lv/h;a=np.abs(u);gt=(np.abs(a-.15*np.clip(1-v*v*1.3,0,1)**.5)<.022)&(v<.86);dt=np.hypot(u,(v-.34)*h/s)<.045;r_=np.hypot(a-.33,(v-.5)*h/s);k=(np.abs(r_-.115)<.02)|(r_<.04);b=(v<.09)|(v>.92);m=gt|dt|k|b;return np.where(m,R(d),R(c)),np.where(m,.4,-.35+.2*S(lx*.3)*S(lv*.3)),0
    g.obj(0);g.front(x0,x1,z0,z1,Y,f,False)
def sapir(w,h):
    """sea outside: horizon, an island, white sand under the floor"""
    hz=-62;g.gr=GLASS;g.obj(0);g.paint(-20,w+20,-h-30,hz+2,lambda X,V:(V<1e9,'blue',4,0,(0,1,0)),-60);g.gr=LAUT_;g.paint(-20,w+20,hz,-6,lambda X,V:(V<1e9,'laut',3.1+2.*np.clip((V-hz)/56,0,1)**1.4+.5*(vn(X*.02,V*.12,3)-.5)+.5*(vn(X*.1,V*.5,4)-.5),.5,(0,0,1)),-58);g.gr=0
    for a,b,hh,sd,rn in((w*.08,w*.46,26,2,'teal'),(w*.55,w*.98,16,5,'navy')): g.obj(0);e=lambda X:hh*np.clip((X-a)/((b-a)*.3),0,1)**.7*np.clip((b-X)/((b-a)*.35),0,1)**.8*(.75+.5*vn(X*.03,0*X,sd)+.1*vn(X*.2,0*X,sd+1));g.paint(a,b,hz-hh*1.5,hz+2,lambda X,V:(hz+1-V<e(X)+1,np.where(hz+1-V<1.4,R('sand'),R(rn)),3.1+1.1*(vn(X*.2,V*.3,sd)-.5)+.02*(hz-V)),-57)
    g.obj(0);g.paint(-20,w+20,-12,60,lambda X,V:(V>-9+2*S(X*.03)+2*vn(X*.06,0*X,8),'pasir',5.1+.3*(vn(X*.2,V*.4,2)-.5)),-50)
def tembusl(s,x0,x1,z0,z1,Y,u0=0,base=0):
    tembus(s,x0,x1,z0,z1,Y,u0,base);k=g.K;X,V=np.meshgrid(np.arange(int(x0*k),int(x1*k)),np.arange(int(z0*k),int(z1*k)));sx=np.clip(X-int(x0*k)+int(u0*k)+s.ox,0,s.W-1);sy=np.clip(s.oy-(V-int(z0*k))+int(base*k),0,s.H-1);m=s.sp[sy,sx]==LAUT_;FY=int(Y*k)-V-1+g.oy;FX=X+g.ox;g.sp[FY[m],FX[m]]=LAUT_
def pagark(x0,x1,y,h=34):
    for x in np.arange(x0,x1,12): g.obj();g.cube(x-1.3,y,0,2.6,2.6,h,wood('oak','z',.2))
    g.obj();g.cube(x0-2,y-1,h-2,x1-x0+4,5,3.4,wood('walnut','x',.3),wood('oak','x',.7));solid(x0,x1,y-2,y+5,h)
def buih(n,x0,x1,z,Y):
    g.gr=BULBS;[g.ball(x0+(x1-x0)*i/(n-1),Y-z+7*abs(S(i*pi/4)),1.7,'glow',6,Y+1,.95) for i in range(n)];g.gr=0
if NAME=='btjin':
    ap=luar(560,122,apron('jet',[((200,6),dict(kind='jet',s=.95,ac='maroon',tail='maroon',nm='NUSANTARA',flip=-1)),((440,-2),dict(kind='jet',s=.7,ac='teal',tail='teal'))],True,'leaf',330))
    ruang(dinding('cream',.55,None,'teal',20,'gold'),terazo('white','sand',-.4,70,'teal'),('white','gold'));pintoa(0,W,97,120,2.3,'teal','gold',46)
    g.obj();g.front(24,90,2,88,2.2,('teal',-.2));g.obj(0);g.front(30,84,3,76,2.5,lambda X,V,lx,lv,w,h,w3=None:(np.where(np.abs(lx-w/2)<w*.24,R('glow'),R('sand')),np.where(np.abs(lx-w/2)<w*.24,-1.2,-.5-.5*np.mod(np.abs(lx-w/2),11)/11),.25*(np.abs(lx-w/2)<w*.24)),False);papanz(57,78,62,15,5,'KEDATANGAN','teal','yellow',8)
    belt(232,112,250,60,((-96,1,'teal'),(-40,1,'maroon'),(14,1,'orange'),(76,1,'navy')),'1')
    # a long mural: the mosque under its domes, the strait, and the ferry
    def mural(X,V,lx,lv,w,h,w3=None):
        x=lx/K;z=lv/K;r=np.full(np.shape(X),R('orange'));t=3.2+1.4*(1-z/68.)-3.9+.3*(vn(x*.05,z*.2,3)-.5)
        m=z<22+10*vn(x*.03,0*x,5);r=np.where(m,R('teal'),r);t=np.where(m,-.3+.5*(vn(x*.1,z*.3,6)-.5),t);m=z<12;r=np.where(m,R('blue'),r);t=np.where(m,.2+.7*(S(z*2+x*.05+2*vn(x*.1,z,2))>.4),t)
        for c,rr,zz in((70,13,34),(46,8,28),(94,8,28),(28,6,24),(112,6,24)):
            q=(x-c)/rr;dz=(z-zz)/(rr*1.25);m=(np.abs(q)<1)&(z>10)&(z<zz);r=np.where(m,R('white'),r);t=np.where(m,.2-.4*q-.9*((np.abs(np.mod(x-c+40,8)-4)<1.6)&(z<zz-6)),t);m=(q*q+np.clip(dz,0,9)**2<1)&(z>=zz);r=np.where(m,R('black'),r);t=np.where(m,1.1-1.*q,t);m=(np.abs(x-c)<.7)&(z>zz+rr*1.2)&(z<zz+rr*1.2+5);r=np.where(m,R('gold'),r);t=np.where(m,.8,t)
        u=(x-176)/34;m=(np.abs(u)<1)&(z>7)&(z<15-3*(u<-.8));r=np.where(m,R('white'),r);t=np.where(m,.3-1.*(z<9),t);m=(np.abs(u+.1)<.62)&(z>=15)&(z<24);r=np.where(m,np.where((np.mod(x,5)<3)&(z>17)&(z<21),R('navy'),R('white')),r);t=np.where(m,.2,t);m=(np.abs(u-.1)<.08)&(z>=24)&(z<31);r=np.where(m,R('maroon'),r);t=np.where(m,.2,t)
        return r,t,0
    g.obj();g.front(124,352,16,92,2.4,wood('walnut','x',.4));g.obj(0);g.front(128,348,20,88,2.6,mural,False);letter('SELAMAT DATANG DI ACEH',238,80,3,9.5,'white',6.3,'ink')
    karpet(118,338,180,226,'teal','gold');troli(44,216,'teal',4);palmpot(20,246,2,44,'terra');kursi(170,198,4,'teal');kursi(286,198,4,'maroon')
    sekat(386,0,88,rn='gold');sekat(386,176,D,rn='gold')
    for x in(404,640,860): saka(x,36)
    # rencong in a glass case
    g.obj();g.cube(498,58,0,44,18,16,wood('walnut','x',.1),('oak',.5));g.obj(0);g.front(501,539,17,54,70,('teal',-.9),False);g.obj();g.paint(506,536,70-50,70-22,lambda X,V:(lambda u,v:(np.abs(v-3*S(u*2.4))<2.6*np.clip(1.15-u,0,1))&(u>-.1)&(u<1.05))((X-508)/26,V-36),70.3) if 0 else None
    for k in range(40): u=k/39;g.line((510+u*22,70-30-5*S(u*2.6)),(511+u*22,70-30-5*S(u*2.6+.1)),3.2*(1-u*.8),'metal',5,71)
    g.line((510,40),(505,43),3.6,'gold',4.6,71.2);g.line((505,43),(503,38),3.,'gold',4.4,71.2);letter('RENCONG',520,9,76.4,7,'yellow',6);g.obj(0);g.front(501,539,17,54,71.6,lambda X,V,lx,lv,w,h,w3=None:(full(X,'blue'),1.+0*lx,0),False) if 0 else None;solid(498,542,58,76,54)
    g.obj();g.front(426,490,26,92,2.4,('navy',-.3));g.gr=SGN;g.obj(0);letter('KAPAL',458,83,2.8,11,'white',6,None,.7);letter('ULEE LHEUE 30 mnt',458,72,2.8,6.6,'yellow',6,None,.7);g.gr=0;g.front(432,484,30,64,2.7,lambda X,V,lx,lv,w,h,w3=None:(lambda x,z:(np.where((np.abs(x-26)<20-np.clip(8-z,0,8)*.6)&(z>6)&(z<14),R('white'),np.where((np.abs(x-24)<12)&(z>=14)&(z<22),np.where((np.mod(x,5)<3)&(z>16)&(z<20),R('navy'),R('white')),np.where((np.abs(x-28)<2)&(z>=22)&(z<28),R('maroon'),np.where(z<8+1.2*S(x*.9),R('teal'),R('blue'))))),.3,0))(lx/K,lv/K),False)
    layar(550,40,82,48,4,[('KUALANAMU','leaf'),('JAKARTA','leaf'),('SURABAYA','white')],'MENDARAT','yellow',8)
    depan(520,'teal','gold','KELUAR');antre((434,470),150,'teal');antre((574,610),150,'teal');palmpot(420,246,5,46,'terra');palmpot(622,246,6,46,'terra')
    def kop(a,b): rakd(a+2,b-2,(22,40,58),'oak',12,76);[dus(a+4,b-4,z,11,('walnut','gold','maroon','black','leaf'),13,25+i,(8,12)) for i,z in enumerate((22,40,58))];konterd(a,b-30,30,'walnut','white',26,13);[cup(a+8+i*13,38,27) for i in range(3)]
    toko(662,752,'KOPI GAYO','walnut','yellow',kop,px=11.5)
    checkin(800,48,'white','teal','1');papanz(800,80,76,14,5,'CHECK-IN','teal','yellow',10);antre((764,800,836),118,'teal')
    sekat(872,0,70,rn='gold');sekat(872,172,D,rn='gold');papanz(958,84,120,14,5,'PEMERIKSAAN','teal','yellow',9);xray(938,100)
    tembus(ap,1066,1112,12,92,2,60,8);kusen(1066,1112,12,92,2,1,'metal');kursi(1088,92,2,'teal');kursi(1088,156,2,'maroon');kursi(960,206,3,'teal')
    g.obj();g.front(1118,1172,2,88,2.2,('teal',-.2));g.obj(0);g.front(1122,1168,3,76,2.5,lambda X,V,lx,lv,w,h,w3=None:(np.where(np.abs(lx-w/2)<w*.24,R('glow'),R('sand')),np.where(np.abs(lx-w/2)<w*.24,-1.2,-.5-.5*np.mod(np.abs(lx-w/2),11)/11),.25*(np.abs(lx-w/2)<w*.24)),False);papanz(1145,78,50,15,5,'GATE 1','teal','yellow',11);palmpot(1160,246,9,44,'terra')
    lampu_(np.arange(70,W,150),60)
if NAME=='bungal':
    BX=448   # where the room ends and the balcony begins
    lt=luar(330,130,sapir)
    def dindk(X,V,lx,lv,w,h,w3=None): return full(X,'oak'),.25+.5*S(lv*.42)*.5-np.where(lv%15<1,1.2,0)+.3*(vn(X*.02,V*.3,3)-.5)+.25*(h2(0*X,lv//15,4)-.5),0
    ruang(dindk,papan('walnut',-.2),('oak','walnut'))
    for x in(4,148,300,BX-6): g.obj();g.cube(x-4,0,0,8,5,WH,wood('walnut','z',.2))
    g.obj();g.front(0,BX,92,98,3,wood('walnut','x',.3));pintoa(6,BX-10,100,114,2.3,'maroon','gold',40)
    # bed under a mosquito net, shells on the pillow
    g.obj();g.cube(30,2,18,128,5,44,wood('walnut','x',.2),('oak',.5));ukir(36,152,22,58,7.4)
    g.obj();g.cube(34,8,0,120,92,11,wood('oak','x',.1),('oak',.3));g.obj();g.cube(35,8,11,118,90,11,('white',.1),lambda X,Y,lx,lv,w,h,w3=None:(full(X,'white'),.4+.5*(vn(X*.03,Y*.05,4)-.5),0));g.obj();g.cube(33.5,58,10,121,40,13,kawung('teal','white',16,.1),kawung('teal','white',16,.3));solid(32,156,6,100,23)
    for x in(64,124): pillow(x,24,22,27,16,9,'white',.5);pillow(x,34,24,17,11,8,('teal','orange')[x>100],.3)
    for x in(32,156): g.obj();g.cube(x-2,96,0,4,4,104,wood('walnut','z',.3));g.cube(x-2,6,0,4,4,104,wood('walnut','z',.3))
    g.obj();g.cube(30,95,100,128,4,4,wood('walnut','x',.4));g.obj();g.cube(30,6,100,128,4,4,wood('walnut','x',.3))
    for a,b,f in((34,54,1),(134,154,-1)): g.obj();g.paint(a,b,98-100,98-18,lambda X,V:(np.abs(X-(a+b)/2)<(4+6*np.abs((V-98+58)/42)**1.3),'white',4.5+.6*S((X-a)*1.3)),99)
    g.obj();g.paint(32,156,98-100,98-84,lambda X,V:(98-V>100-16*(.45+.55*np.abs(np.cos((X-32)*pi/41)))-0,'white',4.6+.5*S(X*1.1)),98.8)
    # bedside, lamp of shells, wardrobe with beach things, wash basin
    g.obj();g.cube(168,6,0,28,20,22,wood('walnut','x',.2),wood('oak','x',.6));solid(168,196,6,26,24);g.gr=LAMPG;g.obj();g.sdf((172,192,7,26,22,44),[(ell((182,16,33),(8,7,10)),lambda X,V,lx,lv,w,h,w3:(full(w3[0],'glow'),.4+.6*S(w3[0]*1.5)*S(w3[2]*1.5),.85),1.5)]);g.gr=0
    g.obj();g.cube(206,2,0,76,22,84,wood('oak','z',.0),('walnut',.5));g.obj(0);g.front(210,278,8,80,24.2,('walnut',-1.2),False);g.obj(3);g.line((210,24-74),(278,24-74),1.2,'metal',4.6,25)
    for i,(c,h) in enumerate((('teal',34),('orange',30),('white',36),('navy',32))): dress(220+i*16,40,c,25+i*.1,h) if 0 else (g.obj(),g.paint(212+i*16,226+i*16,24-74,24-74+h,lambda X,V:(np.abs(X-219-i*16)<4.4+2*((V+50)/h),c,3.9+.5*S((X-i*16)*1.1)),25+i*.1))
    for i,c in enumerate(('yellow','maroon','blue')): g.obj();g.cube(213+i*21,10,8,18,13,6,(c,.1),(c,.5))
    solid(206,282,0,24,84);papanz(244,90,54,10,3,'GANTI BAJU','walnut','yellow',6.4)
    g.obj();g.cube(312,4,0,78,20,26,wood('oak','x',.1),('white',.5));solid(312,390,4,24,30);kaca(330,372,38,84,6,'oak');g.obj();g.sdf((336,366,6,24,24,36),[(sub(ell((351,15,31),(13,8,6)),ell((351,15,34),(11,6.4,5.4))),('white',.4),1.5)]);g.line((351,8-28),(351,8-40),1.6,'metal',5,9);g.line((351,8-40),(351,14-38),1.6,'metal',5.2,15);bottle(320,14,26,3,12,'teal','white');bottle(380,14,26,3,11,'pink','white')
    g.obj();g.front(400,430,2,78,2.4,('white',.2));g.obj(0);g.front(403,427,3,74,2.7,wood('teal','z',.1),False);g.ball(424,2.9-38,1.5,'gold',5,4)
    karpet(54,150,110,152,'teal','gold');karpet(226,370,76,132,'sand','teal')
    diner(296,104,44,28,'oak','walnut',lambda x,y,z:(cup(x-10,y+3,z),cup(x+10,y+3,z)));stool(258,108,'teal');stool(334,108,'orange')
    koper_(214,60,'maroon',20,17,14);koper_(240,62,'navy',18,15,14);solid(202,252,50,64,18)
    # -- the balcony: floor of pale planks, rail, the whole sea
    g.obj(0);g.top(BX,W,0,D,.3,papan('oak',.1),False);tembusl(lt,BX+4,W,6,113,1.6,0,10)
    g.obj();g.cube(BX,0,112,W-BX,26,8,wood('walnut','x',.1),wood('walnut','x',.5));[(g.obj(),g.cube(x-3,20,0,6,6,110,wood('walnut','z',.3))) for x in(BX+6,604,W-8)]
    pagark(BX+10,W-10,22,30);buih(25,BX+10,W-10,104,27)
    g.obj();g.cube(BX-5,0,0,8,74,WH-10,wood('oak','z',.2),('walnut',.6));solid(BX-5,BX+3,0,74,WH);tirai(BX-10,BX+12,2,104,80,'white') if 0 else None
    g.obj();g.paint(BX-2,BX+14,78-106,78-3,lambda X,V:(np.abs(X-BX-5)<(5+3*np.abs((V-78+44)/50)),'white',4.5+.7*S((X-BX)*1.2)),78)
    def kursim(x,y,c,f=1):
        """low lounge chair, woven"""
        g.obj();g.cube(x-19,y-12,10,38,26,4,wood('walnut','x',.2),('oak',.2));g.obj();g.cube(x-17,y-11,14,34,24,5,(c,.1),lambda X,Y,lx,lv,w,h,w3=None:(full(X,c),.4+.4*S(lx*.4),0));g.obj();g.cube(x-18,y-14,14,36,5,30,wood('oak','z',.3),('walnut',.5));g.front(x-15,x+15,18,40,y-8.8,lambda X,V,lx,lv,w,h,w3=None:(full(X,c),.3+.4*S(lx*.4),0));[g.obj() or g.cube(x+a-1.6,y+b,0,3.2,3.2,14,wood('walnut','z',.2)) for a in(-17,17) for b in(-11,10)];solid(x-19,x+19,y-14,y+14,18)
    kursim(560,70,'teal');kursim(646,70,'orange');g.obj();g.sdf((590,616,58,82,0,24),[(cyl((603,70,0),5,16,1,.85),wood('walnut','z',.2),1.5),(cyl((603,70,17),12,3,1,.8),wood('oak','x',.7),1.5)]);solid(593,613,62,80,20);cup(598,72,20);cup(609,70,20)
    # hammock between two posts, lantern, potted greens
    for x in(500,706): g.obj();g.cube(x-3,148,0,6,6,70,wood('walnut','z',.3));solid(x-3,x+3,147,155,70)
    def ayun(X,V): u=(X-603)/100;s=152-60+34*(1-u*u);return (np.abs(u)<1)&(V>s-2-9*(1-u*u))&(V<s+5*(1-u*u)+1),np.where(np.mod(X//7,3)<1,R('teal'),np.where(np.mod(X//7,3)<2,R('white'),R('orange'))),3.9+.5*S(V*.9)-.25*(V>s)
    g.obj();g.paint(503,703,80,140,ayun,154);solid(540,668,146,156,20)
    palmpot(478,40,3,42,'terra');palmpot(738,54,5,42,'terra');palmpot(24,196,2,40,'terra');g.gr=LAMPG;[ (g.ball(x,y-8,4.6,'glow',5.8,y,1.)) for x,y in((520,120),(688,122))];g.gr=0
    g.obj();g.paint(300-11,300+11,6-96,6-2,lambda X,V:(np.abs(X-300)<9.5*np.sqrt(np.clip(1-((V+43)/46)**2,0,1))**.8,np.where(np.abs(X-300)<1.2,R('white'),np.where(np.abs(V+30)<7,R('orange'),R('teal'))),4.4-.06*(X-300)),7);solid(292,308,2,10,90)
    g.obj();g.sdf((168,204,130,152,0,34),[(box((186,141,10),(14,7,9),3),lambda X,V,lx,lv,w,h,w3:(np.where(np.mod(w3[0],9)<4.5,R('white'),R('orange')),.3,0),2),(torus((186,141,20),9,1.2,1),('oak',.4),1)]);solid(172,200,134,148,18)
    g.obj();g.sdf((392,428,96,120,0,62),[(smin(4,ell((410,106,12),(12,4,11)),ell((410,105,25),(8.6,3.6,8))),('terra',.4),2),(cyl((410,110.6,17),3.4,.1,.2,1) if 0 else ell((410,110,18),(3.4,.8,3.4)),'ink',.5),(cap((410,104,30),(411,98,56),1.7),('walnut',.2),1)]);solid(400,420,100,110,40)
    depan(300,'teal','oak','PANTAI')
if NAME=='resto':
    lt=luar(W,130,sapir)
    ruang(('oak',-.3),papan('oak',-.3),('walnut','oak'));tembusl(lt,300,W,6,113,1.6,0,10)
    def anyamd(X,V,lx,lv,w,h,w3=None): i=(lx//12)+(lv//7);return full(X,'sand'),-.3+.5*np.where(i%2==0,S((lx%12)*.26),S((lv%7)*.45))+.15*(h2(lx//12,lv//7,3)-.5),0
    g.obj();g.front(0,300,0,WH,1.8,anyamd);g.front(0,300,92,97,2.2,wood('walnut','x',.3));g.front(0,300,0,10,2.2,wood('walnut','x',.1))
    g.obj();g.cube(0,0,112,W,22,8,wood('walnut','x',.1),wood('walnut','x',.5));pintoa(300,W,101,111,22.4,'teal','gold',34)
    for x in(300,458,618,778,W-6): g.obj();g.cube(x-4,10,0,8,8,112,wood('walnut','z',.3));solid(x-4,x+4,10,18,112)
    pagark(306,W-8,18,28);buih(41,306,W-8,98,24)
    # kitchen wall: hood, open grill, pans, shelves of spice, chalk menu
    g.obj();g.cube(14,2,0,106,24,30,('white',.1),('metal',.5));g.obj();g.cube(24,5,30,86,18,4,('black',.0),lambda X,Y,lx,lv,w,h,w3=None:(np.where(vn(X*.4,Y*.4,4)>.5,R('orange'),R('black')),np.where(vn(X*.4,Y*.4,4)>.5,1.2,-.5),np.where(vn(X*.4,Y*.4,4)>.5,.9,0)));solid(14,120,2,26,34)
    for i,c in enumerate(('terra','rose','gold','terra')): x=36+i*20;g.obj();g.sdf((x-10,x+11,8,20,34,42),[(ell((x,14,37),(7,3.6,2.6)),(c,.3),1.5),(cap((x+6,14,37),(x+10,13,38),1.,2.4),(c,.1),1)])
    g.obj();g.paint(16,118,20-112,20-62,lambda X,V:(np.abs(X-67)<26+(V+92)*.62,'metal',4.1+.5*S(X*.05)-.02*(X-67)*.5),22);g.obj();g.cube(14,3,58,106,22,4,('metal',.3),('metal',.8))
    for j,z in enumerate((44,62)): g.obj();g.cube(132,2,z-2,70,9,2,wood('oak','x',.3));[kjar(138+i*10,7,z,3.6,10,('terra','gold','maroon','leaf','orange','cream','walnut')[(i+j*3)%7],'gold') for i in range(7)]
    for i in range(4): g.obj(3);g.line((140+i*17,3-38),(140+i*17,3-30),1.4,'metal',4.6,4);g.ball(140+i*17,3-24,5.6,'metal',3.8,4.1,sq=1)
    g.obj();g.front(212,292,32,92,2.4,wood('walnut','x',.3));g.obj(0);g.front(215,289,35,89,2.7,('black',.5),False)
    for i,(t,p,c) in enumerate((('MENU HARI INI',8.4,'yellow'),('ikan bakar sambal matah',6,'white'),('udang saus tiram',6,'white'),('gurita bumbu kari',6,'white'),('mie aceh kepiting',6,'white'),('kelapa muda',6,'leaf'))): letter(t,252,82-i*8.4,3,p,c,5.4)
    # the ice table: pick your own fish
    g.obj();g.cube(20,66,0,150,30,26,('blue',.0),('white',.9));g.obj(0);g.top(23,167,68,94,26.4,lambda X,Y,lx,lv,w,h,w3=None:(np.where(h2(X//3,Y//3,7)>.6,R('blue'),R('white')),.3+.9*(h2(X//2,Y//2,3)-.3),0),False);solid(20,170,66,96,30)
    for i,(c,l,t) in enumerate((('rose',13,'KAKAP'),('teal',11,'KERAPU'),('metal',14,'TONGKOL'),('orange',9,'UDANG'),('lilac',11,'GURITA'))): x=37+i*29;g.obj();g.sdf((x-l-4,x+l+6,72,90,26,36),[(ell((x,81,30),(l*.8,4.4,3.2)),(c,.7),2),(cap((x+l*.7,81,30),(x+l+3,79,31.5),1.3,3),(c,.3),1),(ell((x-l*.5,84,31.6),(.9,.9,.9)),'ink',.4)]);g.obj();g.cube(x-11,95,14,22,1.6,8,('white',.4));letter(t,x,18,97,5,'navy',2)
    papanz(95,46,0,0,0,'','teal','yellow',1) if 0 else None;letter('PILIH SENDIRI IKANNYA',95,6,96.6,8,'yellow',6,'ink')
    konterd(196,290,56,'teal','white',32,18,'gold');till(214,66,34,'black');[bottle(240+i*9,62,32,3,13,('terra','leaf','orange')[i%3],'white') for i in range(3)];[ (g.obj(),g.sdf((272+i*11-6,272+i*11+6,60,72,32,44),[(ell((272+i*11,66,37),(5.2,4.4,5.4)),('leaf',.5),2)])) for i in range(2)];letter('KASIR',243,16,74.6,11,'yellow',6,'ink')
    # tables: one at the rail for two, two for bigger families
    def set_(x,y,c,isi): diner(x,y,58,32,'oak','walnut',isi);chair(x-44,y+2,c,'walnut',-1);chair(x+44,y+2,c,'walnut',1)
    set_(540,74,'teal',lambda x,y,z:(plate(x,y+1,z),cup(x-18,y+4,z),cup(x+18,y+4,z)));set_(700,74,'orange',lambda x,y,z:(cup(x-10,y+3,z),plate(x+10,y+2,z)));set_(856,78,'maroon',lambda x,y,z:(cup(x-10,y+3,z),))
    set_(400,158,'orange',lambda x,y,z:(plate(x-9,y+2,z),plate(x+12,y+3,z)));set_(620,170,'maroon',lambda x,y,z:(cup(x-12,y+3,z),cup(x+12,y+3,z)));set_(806,170,'teal',lambda x,y,z:(plate(x,y+2,z),))
    for x in(380,540,700,856): g.gr=LAMPG;lanternh(x,26,84,'gold',.8,WH-10);g.gr=0
    karpet(60,250,136,206,'teal','gold');g.obj();g.cube(112,158,10,86,26,4,wood('walnut','x',.2),wood('oak','x',.7));[(g.obj(),g.cube(a,b,0,4,4,10,'walnut')) for a in(115,191) for b in(160,178)];solid(112,198,158,184,15);plate(138,172,14);cup(160,174,14);plate(178,172,14)
    for a,b,c in((92,172,'orange'),(216,172,'maroon'),(154,200,'teal'),(154,146,'maroon')): pillow(a,b,.5,24,16,5,c,.3)
    palmpot(326,52,3,46,'terra');palmpot(920,214,4,44,'terra');palmpot(24,214,2,44,'terra');tong(300,206)
    g.obj();g.cube(912,90,0,22,44,40,('blue',-.2),('white',.5));g.gr=LAUT_;g.obj(0);g.front(914,932,6,36,134.3,('laut',1.2,.5),False);g.gr=0;solid(910,936,90,134,42)
    depan(470,'teal','oak','PANTAI')
MORE=[[0,0,W,10]]
if __name__=='__main__':
    from PIL import Image
    g.ao(rad=(2,5,10),nd=8);g.outline();c,a=g.color();c[~a]=(18,10,22);c[g.sp==GLASS]=(120,170,225);Image.fromarray(c).save('out/v_'+NAME+'.png')
