"""Inside Yogyakarta: python3 jogjadalam.py NAME (preview) or bake_map.py jogjadalam NAME.  bering hotell hotelk sumur"""
import sys
_b=open('bandalam.py').read();_h=_b[:_b.index('# =============================================================== Malikussaleh')]
_i=_h.index('W,D=dict(');_h=_h[:_i]+"W,D=dict(bering=(1100,270),hotell=(660,246),hotelk=(560,236),sumur=(520,256))[NAME]"+_h[_h.index('\nWH='):]
exec(_h);exec(_b[_b.index('def ukir('):_b.index("if NAME=='subin':")]);exec(_b[_b.index('def kawung('):_b.index("if NAME=='yia':")]);_g=_b[_b.index('    def gun('):_b.index('    gun(520')];exec('\n'.join(l[4:] for l in _g.split('\n')))
def tiangp(x,y,rn='white',c='sage'): g.obj();g.cube(x-8,y-6,0,16,12,12,(c,.0),(c,.5));g.obj();g.cube(x-6,y-4.5,12,12,9,WH-10,(rn,.25),(rn,.5));g.front(x-6,x+6,34,38,y+4.7,(c,.2));g.front(x-6,x+6,84,87,y+4.7,('gold',.2));solid(x-8,x+8,y-6,y+6,WH)
def karung(x,y,isi,nm=None):
    """open sack, rolled at the lip"""
    g.obj();g.sdf((x-12,x+12,y-10,y+10,0,22),[(ell((x,y,8),(10,7.6,9.5)),lambda X,V,lx,lv,w,h,w3:(full(X,'sand'),-.1+.3*S(w3[0]*2.2)*S(w3[2]*2.2),0),1.5),(torus((x,y,15),7.6,2,2),('sand',.5),1.5),(ell((x,y,15.6),(7,5.4,3)),(isi,.4),1)]);solid(x-9,x+9,y-6,y+7,16)
    if nm: g.front(x-7,x+7,17,24,y+4,('white',.4));letter(nm,x,20.5,y+4.3,4.6,'maroon',2)
def tampah(x,y,z,cols,r=11,sd=0):
    """woven tray of small cakes"""
    g.obj();g.sdf((x-r-2,x+r+2,y-r,y+r,z,z+5),[(cyl((x,y,z),r,2,.6,.72,r+1),lambda X,V,lx,lv,w,h,w3:(full(X,'oak'),.3+.4*S(w3[0]*1.8)*S(w3[1]*2.2),0),1.5)]);rr=np.random.RandomState(sd+int(x));g.obj()
    for i in range(11): a=i*2.4;q=r*.78*np.sqrt((i+.4)/11);g.ball(x+q*np.cos(a),y+q*np.sin(a)*.7-z-2.8,2.5,cols[i%len(cols)],4.3,y+4+i*.05,sq=.85)
def tumpuk(x0,x1,y,z,cols,sd=0,w=17):
    """folded cloth in piles"""
    rr=np.random.RandomState(sd);x=x0
    while x+w<=x1:
        h=z
        for k in range(rr.randint(3,6)): c,d=cols[rr.randint(len(cols))];g.obj();g.cube(x,y,h,w-2,11,3.4,kawung(c,d,7,.1),(c,.4));h+=3.6
        x+=w
KN=(('walnut','gold'),('navy','cream'),('maroon','gold'),('teal','cream'),('black','oak'),('leaf','gold'))
def kainj(x0,x1,z0,z1,Y,c,d,s=14):
    g.obj();g.front(x0,x1,z0,z1,Y,lambda X,V,lx,lv,w,h,w3=None:(lambda q:(q[0],q[1]+.5*S(lx*.35)-.3*(lx>w-3),0))(kawung(c,d,s)(X,V,lx,lv,w,h)))
def kemejaj(x,z,Y,c,d,s=1.):
    """batik shirt on a hanger"""
    g.obj(3);g.line((x,Y-z-36*s),(x,Y-z-40*s),.8,'metal',5,Y);g.obj();g.paint(x-15*s,x+15*s,Y-z-35*s,Y-z,lambda X,V:((lambda u,v:((np.abs(u)<8.4)&(v>0)&(v<34)|((np.abs(u)<14.5-(34-v)*.28)&(v>20)&(v<34-np.abs(u)*.35)))&~((np.abs(u)<3.2-(34-v)*.5)&(v>28)))((X-x)/s,(Y-V-z)/s),np.where(np.abs(X-x)<.9,R(d),kawung(c,d,9)(X*K,V*K,0,0,1,1)[0]),3.9-.5*(X>x)+.3*S((X-x)*.8)),Y+.2,n=(0,1,0))
if NAME=='bering':
    def dind(X,V,lx,lv,w,h,w3=None):
        r,t,e=dinding('cream',.35,None,'sage',34,'gold')(X,V,lx,lv,w,h,w3);return r,t,e
    ruang(dind,petak('white','sage',40,-.75,None) if 0 else terazo('sand','terra',-.45,58),('white','sage'))
    # high windows under the roof
    for x in np.arange(40,W,92): g.obj();g.front(x-30,x+30,98,112,2.2,('sage',.1));g.gr=GLASS;g.obj(0);g.front(x-27,x+27,100,110,2.5,('blue',1.4),False);g.gr=0;[g.front(x-27+k*9-.6,x-27+k*9+.6,100,110,2.8,('white',.4),False) for k in range(1,6)]
    # -- batik
    def btk(sd,jual=True):
        def f(a,b):
            n=5
            for i in range(n): x=a+2+i*(b-a-4)/n;c,d=KN[(i+sd)%6];kainj(x,x+(b-a-4)/n-3,20,80,3+.1*i,c,d)
            konterd(a,b,30,'maroon' if sd%2 else 'walnut','white',26,14);tumpuk(a+3,b-2,31,28,KN[:5],sd)
        return f
    toko(22,132,'BATIK BU TARI','maroon','gold',btk(1),px=9.5);toko(142,252,'KAIN JARIK','walnut','gold',btk(2),px=10.5)
    # -- shirts, the curtain and the long mirror where everybody turns around
    g.obj();g.front(262,392,14,92,2.2,wood('oak','x',-.1));g.obj(3);g.line((266,20-84),(388,20-84),1.4,'metal',4.4,20)
    for i in range(5): c,d=KN[(i*2+1)%6];kemejaj(280+i*23,44,20+i*.1,c,d)
    papanz(326,90,110,14,5,'KEMEJA · KEBAYA','walnut','yellow',9);g.obj();g.cube(266,8,0,122,18,18,wood('walnut','x',.1),('oak',.4));tumpuk(270,386,10,18,KN,9)
    kaca(404,440,10,88,3);tirai(446,490,2,86,26,'maroon');solid(446,490,8,28,86);g.obj();g.cube(446,8,86,44,18,3,('gold',.3),('gold',.5));letter('PAS',468,92,27,7,'maroon',2) if 0 else papanz(468,92,40,11,26,'KAMAR PAS','maroon','yellow',6.6)
    mannequin(420,150,'maroon');mannequin(486,150,'teal')
    for y,sd in((150,3),(206,7)):
        for x in(84,212,328): g.obj();g.cube(x-42,y-12,0,84,26,19,wood('oak','z',.1,9,3),('white',.3));solid(x-42,x+42,y-12,y+14,20);tumpuk(x-40,x+42,y-10,19,KN,sd+x,20);tumpuk(x-40,x+42,y+2,19,KN,sd+x+1,20)
    # -- blangkon, bags, puppets
    def blk(a,b):
        rakd(a+2,b-2,(20,38,56),'oak',12,78)
        for j,z in enumerate((20,38,56)):
            for i in range(6): x=a+10+i*(b-a-20)/5;c,d=KN[(i+j)%5];g.obj();g.sdf((x-7,x+7,3,15,z,z+10),[(ell((x,9,z+4),(5.4,4.2,4.4)),kawung(c,d,6),1.5),(ell((x,13,z+3),(1.8,1.6,1.8)),(c,.3),1)])
        konterd(a,b,30,'terra','white',26,13);[g.obj() or g.sdf((x-9,x+9,31,42,28,46),[(box((x,36,35),(7,3.4,6.4),2),kawung(c,d,7),1.5),(torus((x,36,42),4,.8,1),('oak',.4),1)]) for x,(c,d) in zip((a+16,a+44,a+72),KN)]
    toko(524,624,'BLANGKON & TAS','terra','cream',blk,px=8.5)
    # -- jamu and spices
    def jam(a,b):
        for j,z in enumerate((34,52,70)): g.obj();g.cube(a+2,2,z-2,b-a-4,10,2,wood('oak','x',.3));[kjar(a+9+i*10.4,7,z,3.6,9,('gold','terra','leaf','maroon','walnut','orange','sage')[(i+j)%7],'gold') for i in range(int((b-a-10)/10.4))]
        konterd(a,b,30,'leaf','white',28,14);[bottle(a+12+i*9,36,30,3,13,('gold','terra','walnut','leaf')[i%4],'white') for i in range(6)];g.obj();g.sdf((b-26,b-6,30,44,30,40),[(sub(ell((b-16,37,34),(8,5.6,4.6)),ell((b-16,37,37),(6.4,4.4,3.4))),('metal',-.2),1.5),(cap((b-18,37,35),(b-9,35,42),1.5),('metal',.2),1)])
    toko(648,758,'JAMU MBAH DARMI','leaf','yellow',jam,px=8.6)
    for i,(x,y,c,n) in enumerate(((664,92,'gold','KUNYIT'),(690,98,'terra','CABAI'),(716,92,'walnut','KOPI'),(742,98,'leaf','TEH'),(664,128,'cream','JAHE'),(690,134,'maroon','SECANG'),(716,128,'orange','PALA'),(742,134,'sage','SERAI'))): karung(x,y,c,n)
    # -- market cakes and pecel
    def jaj(a,b):
        rakd(a+2,b-2,(40,58),'oak',11,78);[dus(a+4,b-4,z,10,('pink','leaf','white','gold','orange'),11,int(z),(7,11)) for z in(40,58)];konterd(a,b,30,'pink','white',26,16);[tampah(a+14+i*24,38,28,cs,10.5) for i,cs in enumerate((('leaf','white'),('pink','white','maroon'),('gold','orange'),('walnut','cream')))]
    toko(790,890,'JAJANAN PASAR','pink','white',jaj,px=9)
    def pcl(a,b): konterd(a,b,30,'sage','white',26,16);kjar(a+12,38,28,6.4,12,'metal','metal');[mangkok(a+34+i*18,39,28,c) for i,c in enumerate(('walnut','leaf','white'))];g.obj();g.front(a+6,b-6,40,76,3,('leaf',-.4));letter('PECEL',(a+b)/2,64,3.4,13,'yellow',6);letter('sayur segar · peyek',(a+b)/2,51,3.4,6,'white',6)
    toko(906,1006,'PECEL MBOK NAH','leaf','white',pcl,px=8.4)
    for x,y,cs in((812,140,(('leaf','white'),('pink','maroon'))),(884,140,(('gold','white'),('orange','walnut')))): g.obj();g.cube(x-28,y-12,0,56,24,20,anyam_('oak',.2) if 0 else wood('oak','x',.1),('leaf',.1));solid(x-28,x+28,y-12,y+12,21);tampah(x-13,y,20,cs[0],11);tampah(x+13,y,20,cs[1],11)
    diner(968,150,62,26,'oak','walnut',lambda x,y,z:(mangkok(x-16,y+2,z,'walnut'),cup(x+2,y+3,z),mangkok(x+19,y+2,z,'leaf')))
    for x in(950,988): g.obj();g.sdf((x-8,x+8,172,186,0,20),[(cyl((x,179,16),7,2.4,1,.8),('maroon',.3),1.5)]+[(cap((x+a,179+b,0),(x+a*.7,179+b*.7,16),1),('metal',.2),1) for a,b in((-5,-2),(5,-2),(0,4))])
    for x in(508,638,776,1030): tiangp(x,64)
    for x in(1060,): g.obj();g.cube(1040,2,0,52,14,60,wood('walnut','z',.0),('oak',.4));[kjar(1050+i*11,10,60,4,9,c,'gold') for i,c in enumerate(('terra','leaf','gold','maroon'))];letter('UKM BERINGHARJO',1066,42,16.4,5,'yellow',6);solid(1040,1092,0,16,60)
    for i in range(7): karung(1044+(i%3)*20,120+(i//3)*34,('white','gold','cream','terra','walnut')[i%5])
    depan(550,'sage','gold','MALIOBORO');palmpot(470,250,3,40,'terra');palmpot(630,250,4,40,'terra');tong(756,252);kursi(700,206,3,'walnut')
    # caged birds and paper fans hang overhead
    for x,c in((132,'maroon'),(326,'teal'),(572,'maroon'),(706,'leaf'),(888,'pink')): g.gr=LAMPG;lanternh(x,96,96,c,.7,WH+4);g.gr=0
    lampu_(np.arange(80,W,150),60) if 0 else None
def jam_(x,z,r=9): g.obj();g.paint(x-r,x+r,3-z-r,3-z+r,lambda X,V:(np.hypot(X-x,V-3+z)<r,np.where(np.hypot(X-x,V-3+z)>r-2,R('gold'),np.where((np.abs(X-x)<.8)&(V<3-z)&(V>3-z-r+4)|(np.abs(V-3+z)<.8)&(X>x)&(X<x+r-4),R('ink'),R('white'))),4.6),3.5)
if NAME=='hotell':
    ruang(dinding('cream',.45,None,'teal',38,'gold'),terazo('white','sand',-.45,66,'maroon') if 0 else petak('white','sand',33,-.5),('white','gold'));g.obj();g.front(0,W,104,119,2.3,kawung('walnut','gold',26,-.1))
    # reception: carved teak, pigeonholes with brass keys
    ukir(48,232,12,98,2.4);g.obj();g.cube(70,3,46,94,7,42,wood('walnut','x',-.3),('oak',.4));g.obj(0)
    for i in range(7):
        for j in range(3): x=73+i*13;z=49+j*13;g.front(x,x+11,z,z+11,10.2,('walnut',-1.3),False);(g.obj(3),g.ball(x+5.5,10.4-z-4,1.3,'gold',5,11),g.line((x+5.5,10.4-z-5),(x+5.5,10.4-z-9),.9,'gold',4.6,11)) if (i*3+j*5)%4 else None
    jam_(198,76,11);letter('SUGENG RAWUH',118,94,3,9,'yellow',6.2,'ink');konterd(52,226,58,'walnut','white',33,20,'gold');ukir(60,218,6,28,78.4);till(82,66,36,'black');g.obj();g.sdf((186,206,60,76,36,50),[(ell((196,68,39),(5,4,3)),('gold',.6),2),(cyl((196,68,36),6.4,1.4,.4,.8),('walnut',.3),1)]);mawar(150,66,'pink',5,'teal',.8) if 0 else None
    for i,c in enumerate(('pink','white','orange')): flower(160+i*5,68-36-16-(i%2)*4,3.4,c,70,'gold',5,5)
    g.obj();g.sdf((156,178,60,76,36,52),[(cyl((166,68,36),3.6,11,1,.85,2.6),('teal',.6),1.5)])
    # the lift, the stair hall
    g.obj();g.front(262,318,2,88,2.4,('gold',-.2));g.obj(0);g.front(267,313,3,82,2.7,lambda X,V,lx,lv,w,h,w3=None:(np.where(np.abs(lx-w/2)<1.2,R('ink'),R('metal')),.5+.3*S(lx*.1)+.5*((lx%(w/2))<3)-.3*lv/h,0),False);papanz(290,90,40,12,5,'LIFT','teal','yellow',9);g.gr=SGN;g.front(320,325,42,50,3,('orange',1,.9));g.gr=0
    palmpot(246,30,3,48,'terra');palmpot(336,30,4,48,'terra')
    # lounge: sofas around a rug, a wall of old photographs, the saron
    karpet(360,520,74,186,'maroon','gold');sofa1(376,452,40,'teal','walnut') if 0 else None
    for i,(x,z,k_) in enumerate(((362,62,'hills'),(402,66,'sea'),(442,60,'moon'),(482,66,'hills'))):
        try: frame(x,z,32,26,'walnut',scene(k_))
        except Exception: frame(x,z,32,26,'walnut',scene('hills'))
    sofa1(378,496,34,'teal','sage',3);solid(378,496,30,58,26)
    for x in(372,504): g.obj();g.sdf((x-13,x+13,104,128,0,34),[(box((x,116,8),(10.5,9,7),3),('terra',.1),2),(box((x+(-9 if x<430 else 9),116,17),(3,9,14),2.5),('terra',.3),2)]);solid(x-12,x+12,106,127,24)
    g.obj();g.cube(412,104,0,50,26,14,wood('walnut','x',.2),wood('oak','x',.7));solid(412,462,104,130,15);cup(424,118,14);cup(450,116,14);g.obj();g.cube(430,108,14,14,10,2.4,('maroon',.3),('white',.4))
    g.obj();g.cube(350,196,0,62,20,13,wood('maroon','x',.1),('gold',.4));[(g.obj(),g.cube(354+i*8,200,13,6.4,12,2.4,('gold',.4),('gold',1.1))) for i in range(7)];solid(350,412,196,216,14);letter('SARON',381,6,216.3,6.5,'yellow',6)
    # breakfast corner
    g.obj();g.front(540,646,8,96,2.2,('walnut',-.1));g.obj(0);g.front(544,642,12,92,2.5,lambda X,V,lx,lv,w,h,w3=None:(np.where((lx%28<2)|(lv%26<2),R('white'),R('teal')),-.3,0),False);letter('SARAPAN',593,84,3,11,'yellow',6.2,'ink');letter('06.00 – 10.00',593,73,3,7,'white',6)
    konterd(540,648,34,'teal','white',29,18,'gold')
    for i,c in enumerate(('gold','walnut','leaf')): x=556+i*24;g.obj();g.sdf((x-11,x+11,34,52,31,48),[(box((x,43,34),(9,6,3),1),('metal',.6),1.5),(ell((x,43,37),(9,6,7)),('metal',1.),1.5),(ell((x,43,44.6),(1.6,1.4,1.2)),('gold',.6),1)])
    kjar(630,42,31,5,13,'orange','gold');kjar(641,42,31,4,11,'leaf','gold')
    diner(574,126,46,28,'white','gold',lambda x,y,z:(plate(x-8,y+2,z),cup(x+11,y+3,z)));chair(538,128,'teal','gold',-1);chair(610,128,'teal','gold',1);diner(590,190,46,28,'white','gold',lambda x,y,z:(cup(x-9,y+3,z),plate(x+8,y+2,z)));chair(554,192,'maroon','gold',-1);chair(626,192,'maroon','gold',1)
    # luggage trolley and umbrellas by the door
    g.obj();g.cube(232,176,4,48,22,3,('maroon',.3),('maroon',.6));[(g.obj(),g.sdf((x-2,x+2,y-2,y+2,4,62),[(cap((x,y,6),(x,y,58),1.3),('gold',.6),1)])) for x in(234,278) for y in(178,196)];g.obj();g.line((234,187-62),(278,187-62),1.6,'gold',5,190);koper_(248,188,'maroon',20,16,14);koper_(266,190,'navy',16,14,14);solid(232,280,176,198,40)
    depan(330,'teal','gold','MALIOBORO');palmpot(478,232,9,42,'terra');tong(28,226);gun(28,110,.62);[(g.obj(),g.cube(x-2,2,70,4,6,8,('gold',.3)),setattr(g,'gr',LAMPG),g.ball(x,9-82,4.4,'glow',5.8,10,1.),setattr(g,'gr',0)) for x in(246,346,528)]
if NAME=='hotelk':
    def kota(w,h):
        g.gr=GLASS;g.obj(0);g.paint(-20,w+20,-h-30,-8,lambda X,V:(V<1e9,'blue',4,0,(0,1,0)),-60);g.gr=0
        def gn(X,V): u=np.abs(X-w*.6)/150;z=-V-8;e=92*np.clip(1-u,0,1)**1.7+2*vn(X*.1,0*X,4);return z<e,np.where(z>62+10*vn(X*.1,0*X,6),R('metal'),R('lilac')),3.5-.4*np.sign(X-w*.6)+.5*(vn((X-w*.6)*.06,V*.02,7)-.5)
        g.obj(0);g.paint(-20,w+20,-h-30,-8,gn,-58)
        for i in range(int(w/15)+2): leaves(i*15-4,-22-7*S(i*2.1),13,9,-50+i*.01,'leaf' if i%2 else 'sage',24,5,2,2.5,i)
        x=-14;r_=np.random.RandomState(5)
        while x<w+10: ww=r_.uniform(26,42);hh=r_.uniform(10,20);g.obj(0);g.front(x,x+ww,0,hh,-10,(('cream','white','sand','mint')[r_.randint(4)],-.2));rooftile(x-4,x+ww+4,hh,-8,hh+13,-14,10,10,'terra',int(x+50));x+=ww+4
        g.obj(0);g.top(-20,w+20,-8,60,0,('leaf',-.4),False)
    kt=luar(300,120,kota)
    ruang(dinding('cream',.5,None,'walnut',30,'gold'),papan('walnut',-.35),('white','gold'));g.obj();g.front(0,W,106,119,2.3,kawung('maroon','gold',24,-.1))
    # the bed: carved headboard, white linen, batik runner
    ukir(40,168,22,80,3);g.obj();g.cube(38,2,20,132,5,62,wood('walnut','x',.2),('gold',.5));ukir(42,166,24,78,7.4);g.ball(104,7-86,4,'gold',5,8)
    g.obj();g.cube(44,8,0,120,92,11,wood('walnut','x',.1),('oak',.3));g.obj();g.cube(45,8,11,118,90,11,('white',.0),lambda X,Y,lx,lv,w,h,w3=None:(full(X,'white'),.3+.5*(vn(X*.03,Y*.05,4)-.5)-.5*(np.abs(lx-w/2)<1)*(lv<h*.45),0));g.obj();g.cube(43.5,70,10,121,18,13,kawung('maroon','gold',14,.1),kawung('maroon','gold',14,.3));solid(42,166,6,100,23)
    for x in(74,134): pillow(x,24,22,40,18,9,'white',.5);pillow(x,34,24,22,12,8,'maroon',.3)
    g.obj();g.sdf((92,118,50,66,22,38),[(ell((104,58,26),(8,5,4)),('white',.6),2),(cap((99,58,27),(95,58,34),1.8),('white',.7),2),(ell((94.4,58,35),(2.6,2,2)),('white',.7),1.5),(cap((109,58,27),(113,58,34),1.8),('white',.7),2),(ell((113.6,58,35),(2.6,2,2)),('white',.7),1.5)])   # towel swans
    for x in(22,186): g.obj();g.cube(x-13,6,0,26,20,22,wood('walnut','x',.2),wood('oak','x',.6));g.front(x-10,x+10,8,17,26.1,('oak',.2));g.ball(x,26.4-12.5,1.4,'gold',5,27);solid(x-13,x+13,6,26,24);g.obj();g.sdf((x-9,x+9,8,24,22,50),[(cyl((x,16,22),4,2,.8,.8),('gold',.3),1),(cap((x,16,24),(x,16,36),1),('gold',.4),1)]);g.gr=LAMPG;g.obj();g.sdf((x-10,x+10,7,26,34,50),[(cyl((x,16,36),8,10,1,.85,5.4),('glow',.6,.85),1.5)]);g.gr=0
    # wardrobe, luggage bench, writing desk
    g.obj();g.cube(212,2,0,60,20,90,wood('walnut','z',.3),('oak',.6));[(g.obj(),g.front(x,x+26,7,84,22.3,wood('oak','z',.1)),ukir(x+4,x+22,48,80,22.6),g.ball(x+(22 if x<230 else 4),22.8-40,1.5,'gold',5,23.5)) for x in(215,243)];solid(212,272,0,22,90)
    g.obj();g.cube(282,6,0,50,20,3,wood('walnut','x',.1),('oak',.4));[pillar(x,y,0,17,'walnut',1.7) for x in(285,329) for y in(9,24)];g.obj();g.cube(281,5,16,52,22,3,wood('walnut','x',.3),lambda X,Y,lx,lv,w,h,w3=None:(np.where(lx%16<5,R('maroon'),R('oak')),.3,0));solid(281,333,5,27,19);papanz(307,70,44,12,3,'KOPER','walnut','yellow',7)
    g.obj();g.cube(344,4,24,74,20,4,wood('walnut','x',.3),wood('oak','x',.7));[pillar(x,y,0,24,'walnut',1.8) for x in(347,415) for y in(7,21)];solid(344,418,4,24,28);kaca(352,384,38,88,3);g.obj();g.front(390,418,46,66,3.4,('black',.2));g.front(392,416,48,64,3.7,('screen',-.6,.2),False)
    bottle(396,14,28,3,12,'blue','white');cup(408,15,28);kjar(350,12,28,3.4,8,'pink','gold')
    chair(380,40,'maroon','gold',1)
    # the balcony doors, open on the city
    tembus(kt,436,512,4,96,2.2,110,14);kusen(436,512,4,96,2.8,2,'white',False,74);tirai(426,444,2,100,10,'cream');tirai(504,522,2,100,10,'cream');g.obj();[g.front(x-.8,x+.8,4,32,3.6,('black',.5)) for x in np.arange(442,508,6)];g.front(436,512,31,34,3.8,('gold',.4))
    # bathroom door
    g.obj();g.front(528,556,2,80,2.4,('white',.3));g.obj(0);g.front(531,553,3,76,2.7,wood('teal','z',.1),False);g.ball(550,2.9-38,1.5,'gold',5,4);papanz(542,82,30,10,3,'MANDI','teal','white',5.6) if 0 else None
    karpet(208,420,62,128,'teal','gold');karpet(56,160,106,150,'maroon','gold')
    # two armchairs and tea by the window
    for x,f in((432,-1),(520,1)): g.obj();g.sdf((x-14,x+14,104,130,0,36),[(box((x,117,8),(11,10,7),3),('teal',.2),2),(box((x+f*10,117,18),(3,10,15),2.5),('teal',.4),2)]);solid(x-13,x+13,106,129,24)
    diner(476,118,34,24,'walnut','gold',lambda x,y,z:(cup(x-7,y+3,z),cup(x+8,y+2,z)));mannequin(208,190,'rose') if 0 else None
    palmpot(26,214,2,42,'terra');palmpot(536,214,3,42,'terra');depan(280,'walnut','gold','LORONG');tong(352,220)
if NAME=='sumur':
    WT=lambda X,V,lx,lv,w,h,w3=None:(lambda x,z:(np.where((vn(x*.035,z*.05,21)+.3*vn(x*.16,z*.2,22)>1.05),R('terra'),R('cream')),.35+.6*(vn(x*.02,z*.03,8)-.5)+.25*(h2(X,V,6)-.5)-.7*np.clip(1-lv/20,0,1)*vn(x*.07,0*x,9)-.000018*(x-W/2)**2,0))(X/K,V/K)
    ruang(WT,terazo('sand','metal',-.5,44),('cream','white'))
    C=W/2
    def lengkung(xc,w,z0,h,Y,lt=False,dl='walnut'):
        m=lambda X,V,e:(np.abs(X-xc)<w/2+e)&(Y-V-z0<h*.66+e+(h*.34)*np.sqrt(np.clip(1-((X-xc)/(w/2+e))**2,0,1)))&(Y-V>=z0)
        g.obj();g.paint(xc-w/2-5,xc+w/2+5,Y-z0-h-6,Y-z0,lambda X,V:(m(X,V,4),'white',np.where(m(X,V,2),3.,4.6)),Y+.4,n=(0,1,0));g.obj(0)
        if lt: g.gr=GLASS
        g.paint(xc-w/2,xc+w/2,Y-z0-h-1,Y-z0,lambda X,V:(m(X,V,0),'blue' if lt else dl,4. if lt else .8+.03*(Y-V-z0)),Y+.6,n=(0,1,0));g.gr=0
    # the ring: arches below, a gallery with daylight above
    for i,x in enumerate(np.linspace(38,W-38,7)): lengkung(x,34*(1-.0011*abs(x-C)),0,48,1.5)
    g.obj();g.cube(0,1,60,W,8,5,('white',.1),('white',.5))
    for i,x in enumerate(np.linspace(38,W-38,7)): lengkung(x,30*(1-.0011*abs(x-C)),68,38,2,True)
    for x in np.arange(10,W,9): g.obj();g.cube(x-1.4,6,65,2.8,2.8,12,('cream',.3),('white',.4))
    g.obj();g.cube(0,5,76,W,5,3,('cream',.3),('white',.6))
    # the landing in the middle, and five flights that meet there
    H=36;bt=lambda d=.1:(lambda X,V,lx,lv,w,h,w3=None:(full(X,'cream'),d+.5*(vn(X*.03,V*.05,3)-.5)+.2*(h2(X,V,6)-.5)-.5*np.clip(1-lv/16,0,1),0));tp=('sand',.5)
    for s in(-1,1):   # two up to the gallery, behind
        for i in range(8): g.obj();x=C+s*(36+i*13)-(0 if s>0 else 13);g.cube(x,34-i*1.5,0,13,26,H+4+i*3.6,bt(.0),tp)
        solid(min(C+s*36,C+s*142),max(C+s*36,C+s*142),22,62,70)
    g.obj();g.cube(C-38,40,0,76,76,H,bt(.15),petak('sand','cream',16,-.1));solid(C-38,C+38,40,60,H)
    for s in(-1,1):   # left and right, down to the floor
        for i in range(6): g.obj();x=C+s*(38+i*14)-(0 if s>0 else 14);g.cube(x,72,0,14,40,H-(i+1)*5.4,bt(.05),tp);g.front(x,x+14,H-(i+1)*5.4-1.4,H-(i+1)*5.4,112.2,('white',.4),False)
        a,b=sorted((C+s*38,C+s*122));solid(a,b,72,112,30)
    for i in range(6): g.obj();g.cube(C-24,114+i*8,0,48,8,H-(i+1)*5.4,bt(.1),tp);g.front(C-24,C+24,H-(i+1)*5.4-1.4,H-(i+1)*5.4,122.2+i*8,('white',.4),False)   # the front flight, towards us
    solid(C-38,C+38,60,114,30);solid(C-24,C+24,112,162,30)
    for x in(28,W-28): g.obj();g.sdf((x-14,x+14,150,176,0,34),[(ell((x,163,14),(11,8.6,13)),('terra',.0),2),(cyl((x,163,24),5,4,1,.8,6.4),('terra',.4),1.5),(ell((x,163,28.4),(4.6,3.4,1)),('ink',0),1)]);solid(x-10,x+10,156,171,28)
    for x in(70,W-70): g.obj();g.cube(x-26,206,0,52,14,13,bt(.1),('sand',.5));solid(x-26,x+26,206,220,14)
    for x in(110,W-110): g.gr=LAMPG;g.ball(x,2.5-54,3,'glow',6,5,1.);g.gr=0
    depan(C,'maroon','gold','TAMAN SARI')
MORE=[[0,0,W,10]]
if __name__=='__main__':
    from PIL import Image
    g.ao(rad=(2,5,10),nd=8);g.outline();c,a=g.color();c[~a]=(18,10,22);c[g.sp==GLASS]=(120,170,225);Image.fromarray(c).save('../out/v_'+NAME+'.png')
