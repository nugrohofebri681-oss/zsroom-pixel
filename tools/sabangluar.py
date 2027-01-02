"""Aceh's far end, place by place: python3 sabangluar.py NAME | python3 bake_map.py sabangluar NAME.
btj (Sultan Iskandar Muda) ulee (Ulee Lheue) feri (the deck) baloh (Balohan) hutans (the road) iboih rubiah karang (under water) kmnol tigas (Sumur Tiga) — adaptations, not surveys"""
import sys,numpy as np
_n=sys.argv[2] if len(sys.argv)>2 else sys.argv[1]
_U=dict(btj=(1500,340),ulee=(1500,340),feri=(1100,340),baloh=(1560,340),hutans=(2000,340),iboih=(1640,340),rubiah=(1360,340),karang=(1500,340),kmnol=(1240,340),tigas=(1760,340))
_b=open('bandaluar.py').read();_h=_b[_b.index('import sys'):_b.index('# =============================================================== Malikussaleh, the front')]
_i=_h.index('W,D=dict(');_h=_h[:_i]+"W,D=_U[NAME]"+_h[_h.index(';OX,OY'):]
_i=_h.index("%dict(lsw=(420,810)");_h=_h[:_i]+"%(300,800)"+_h[_h.index("[NAME])",_i)+6:]
exec(_h);_L,HZ=langit,-112;exec(open('_lautfn.py').read());langitlaut,langit=langit,_L
PUTIH='pasir'
def lantai(x0,x1,y0,y1,f): g.obj(0);g.top(x0,x1,y0,y1,.14,f,False)
def beton(s=64,d=-.55,rn='metal'):
    def f(X,Y,lx,lv,w,h,w3=None): i=X//(s*K);j=Y//(s*K*.7).__int__() if 0 else Y//int(s*K*.6);e=(X%(s*K)<1)|(Y%int(s*K*.6)<1);return full(X,rn),d+.3*(h2(i,j,3)-.5)+.5*(vn(X*.012,Y*.03,5)-.5)+.25*(h2(X,Y,8)-.5)-np.where(e,.9,0)-.7*np.clip(vn(X*.01,Y*.025,15)-.64,0,1),0
    return f
def papan(rn='oak',d=-.7,s=11,tegak=False):
    def f(X,Y,lx,lv,w,h,w3=None):
        a,b=(X,Y) if tegak else (Y,X);return full(X,rn),d+.8*(h2(a//s,0*a,5)-.5)+.45*S(b*.3+3*vn(a*.05,b*.03,6))-np.where(a%s==0,2.,0)+np.where(a%s==1,.5,0),0
    return f
def kubah(x,Y,z,r,rn='teal',h=1.05,pin='gold'):
    """ribbed mosque-like dome on a drum"""
    g.obj();g.sdf((x-r-3,x+r+3,Y-r-3,Y+r*.5,z,z+r*h+14),[(cyl((x,Y-r*.5,z),r*.94,7,1,.5),('white',.3),1.5),(ell((x,Y-r*.5,z+7),(r,r*.52,r*h)),lambda X,V,lx,lv,w,hh,w3:(np.where((w3[2]-z-7)/(r*h)<.10,R('gold'),R(rn)),.35+.55*np.cos(np.arcsin(np.clip((w3[0]-x)/(r*np.sqrt(np.clip(1-((w3[2]-z-7)/(r*h))**2,.02,1))),-1,1))*14),0),2.5)],100)
    t=z+7+r*h;g.obj();g.line((x,Y-r*.5-t+2),(x,Y-r*.5-t-13),1.6,pin,4.8,Y);[g.ball(x,Y-r*.5-t-a,q,pin,5,Y+.1) for a,q in((1,2.6),(6,1.9))];g.paint(x-5,x+5,Y-r*.5-t-22,Y-r*.5-t-10,lambda X,V:((np.hypot(X-x,V-(Y-r*.5-t-16))<4.2)&(np.hypot(X-x-1.6,V-(Y-r*.5-t-17.4))>3.3),pin,5.2),Y+.2)
    solid(x-r*.8,x+r*.8,Y-r,Y,z+r*h,z)
def lengkungpintu(xc,w,z0,z1,Y,em=.5,rn='white',trim='gold',isi='cream'):
    """tall pointed arch, lit from inside"""
    def f(X,V,o=0):
        u=np.abs(X-xc)/(w/2+o);z=Y-V;s=z1-w*.62;t=s+(z1-s+o)*np.sqrt(np.clip(1-u**1.7,0,1));return (u<1)&(z>z0)&(z<np.where(u<1,t,0)),z
    g.obj();g.paint(xc-w/2-5,xc+w/2+5,Y-z1-6,Y-z0,lambda X,V:(f(X,V,4)[0],trim,4.2+.3*(X<xc)),Y+.2,n=(0,1,0));g.gr=WIN_;g.obj(2);g.paint(xc-w/2,xc+w/2,Y-z1-2,Y-z0,lambda X,V:(f(X,V)[0],np.where((np.abs(np.mod(X-xc+50*w,w/4)-w/8)>w/8-.7)|(np.abs(np.mod(Y-V,26))<1),R(rn),np.where(Y-V<z0+14,R('teal'),R(isi))),np.where((np.abs(np.mod(X-xc+50*w,w/4)-w/8)>w/8-.7)|(np.abs(np.mod(Y-V,26))<1),4.2,3.+.9*(Y-V-z0)/(z1-z0)),em,(0,1,0)),Y+.5);g.gr=0
def hutan(x0,x1,tinggi,Y=8,sd=0,rn=('leaf','sage','leaf','teal'),rapat=22):
    """a wall of tropical forest, crowns over crowns, with a few tall emergents"""
    r_=np.random.RandomState(900+sd);g.gr=9
    for lay,(k,t0) in enumerate(((1.,2.0),(.72,2.5),(.44,3.0),(.18,3.2))):
        for i in range(int((x1-x0)/rapat)+1):
            x=x0+i*rapat+r_.uniform(-8,8);h=tinggi*k*r_.uniform(.84,1.12);leaves(x,Y-h-10,rapat*1.05,rapat*.86,Y+lay*2+i*.01,rn[(i*7+lay)%len(rn)],46,7,2.6,t0+.3*(i%2),sd*100+lay*50+i)
        if lay==0:
            for j in range(int((x1-x0)/150)): x=x0+80+j*150+r_.uniform(-30,30);g.line((x,Y-tinggi*.9),(x+r_.uniform(-3,3),Y-tinggi*1.28),3,'paving',3.4,Y+.5);[leaves(x+a,Y-tinggi*1.28+b,20,11,Y+.6+j*.01,'leaf',46,6,2.4,3.1,sd*70+j*3+c) for c,(a,b) in enumerate(((-13,3),(14,1),(0,-8)))]
    g.obj(0);g.paint(x0-10,x1+10,Y-tinggi*.6,Y,lambda X,V:(V<Y+47,'leaf',1.0+.9*vn(X*.14,V*.14,8)),Y-1);g.gr=0
def pulau(x0,x1,h,Y=-59.5,sd=1,jauh=0):
    """wooded island on the horizon: dark green crowns over a pale line of beach"""
    g.gr=9;g.obj(0);e=lambda X:h*np.clip((X-x0)/((x1-x0)*.28),0,1)**.7*np.clip((x1-X)/((x1-x0)*.34),0,1)**.8*(.7+.5*vn(X*.014,0*X,sd)+.1*vn(X*.09,0*X,sd+1)+.07*vn(X*.3,0*X,sd+2))
    rn='leaf' if jauh<.35 else 'teal' if jauh<.65 else 'navy'
    g.paint(x0,x1,HZ-h*1.5,HZ+3,lambda X,V:(HZ+2-V<e(X)+1.6,np.where(HZ+2-V<1.8,R('sand'),R(rn)),np.where(HZ+2-V<1.8,4.3-jauh,2.3+1.9*jauh+.9*(vn(X*.02,V*.05,sd+5)-.5)+(1.3-.7*jauh)*(vn(X*.16,V*.26,sd+3)-.5)+(.9-.5*jauh)*(vn(X*.5,V*.6,sd+4)-.5)+.016*(HZ-V)),0,(0,.8,.6)),Y);g.gr=0
def ferikapal(x,y,nm='KMP ANEUK LAOT',s=1.,f=1,ramp=True):
    """the ro-ro ferry, side on; f=1: bow to the right"""
    X0=lambda u:x+f*u*s
    def hull(X,V): z=(y-V)/s;u=(X-x)*f/s;m=(z>0)&(z<46)&(u>-206+np.clip(20-z,0,20)*.5)&(u<176+z*.9);r=np.where(z<8,R('maroon'),np.where((z>34)&(z<38),R('gold'),np.where((z>20)&(z<34)&(np.mod(u+4,44)<30)&(u>-180)&(u<120),R('navy'),np.where(z<20,R('blue'),R('white')))));return m,r,np.where(r==R('navy'),.9,np.where(z<20,3.0,4.4))-.5*(u>140)-.35*(np.mod(u,44)<.6)+.3*(vn(X*.05,V*.3,4)-.5)-.8*(vn(X*.3,V*.02,7)>.76)*(z<34)*(z>8),0,(0,1,.1)
    g.obj();g.paint(x-230*s,x+230*s,y-48*s,y+1,hull,y);letter(nm,X0(20),27*s+.0,y+.5,15*s,'white',6,'ink')
    def kotakx(a,b,z0,z1,win,roof,Yy,sp=18): 
        a,b=sorted((X0(a),X0(b)));g.obj();g.gr=0
        g.cube(a,Yy-16,z0*s,b-a,16,(z1-z0)*s,('white',.1),(roof,.4));g.gr=WIN_;g.obj(0);g.front(a+5,b-5,(z0+(z1-z0)*.34)*s,(z0+(z1-z0)*.74)*s,Yy+.3,lambda X,V,lx,lv,w,h,w3=None:(np.where(np.mod(lx,sp*K)<sp*K*.72,R(win),R('white')),np.where(np.mod(lx,sp*K)<sp*K*.72,-.9+1.4*lv/h,.35),np.where(np.mod(lx,sp*K)<sp*K*.72,.55,0)),False);g.gr=0
    kotakx(-176,110,46,74,'cream','blue',y-1);kotakx(-150,70,76,100,'cream','white',y-3,16);kotakx(6,66,102,124,'blue','blue',y-4,15)
    for a,b,z in((-180,114,76),(-154,74,102)):   # railings
        for u in np.arange(a,b,9): g.obj(0);g.line((X0(u),y-z*s),(X0(u),y-(z+9)*s),.9,'white',4.6,y+.4)
        g.line((X0(a),y-(z+9)*s),(X0(b),y-(z+9)*s),1.2,'white',5,y+.5)
    for u in(-120,-78,-36): g.obj();g.sdf((X0(u)-15*s,X0(u)+15*s,y-4,y+6,100*s,116*s),[(ell((X0(u),y+1,107*s),(13*s,4,4.6*s)),('orange',.3),2)])
    a=min(X0(-104),X0(-76));g.obj();g.cube(a,y-15,100*s,28*s,10,34*s,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv>h*.78,R('black'),np.where((lv>h*.34)&(lv<h*.58),R('gold'),R('blue'))),.1,0),('black',.2));g.line((X0(34),y-124*s),(X0(34),y-158*s),1.8,'metal',4.4,y);g.line((X0(22),y-144*s),(X0(46),y-144*s),1.2,'metal',4.6,y)
    for i in range(2): g.obj(0);q=X0(36);g.paint(min(q,q+f*20),max(q,q+f*20),y-157*s,y-145*s,lambda X,V:(np.abs(V-y+151*s-1.5*S((X-q)*.35))<5,np.where(V-y+151*s-1.5*S((X-q)*.35)<0,R('maroon'),R('white')),4.4+.5*S((X-q)*.35)),y+.6)
    for u in(150,-170): g.gr=BULB;g.ball(X0(u),y-52*s,1.9,'glow',6,y+1,1);g.gr=0
    solid(x-205*s,x+205*s,y-18,y,100*s)
def ban2(x,y,z=0): g.obj();g.sdf((x-9,x+9,y-4,y+4,z-9,z+9),[(torus((x,y,z),6,2.4,1),lambda X,V,lx,lv,w,h,w3:(np.where(np.floor((np.arctan2(w3[2]-z,w3[0]-x)/pi+1)*4)%2==0,R('maroon'),R('white')),.3,0),2)])
def bolder(x,y): g.obj();g.sdf((x-9,x+9,y-7,y+7,0,18),[(cyl((x,y,0),5,11,1.4,.85,4),('black',.3),2),(cyl((x,y,11),7,4,1.6,.85),('yellow',0),2)]);solid(x-5,x+5,y-4,y+4,15)
def tali(a,b,lo=10): 
    for i in range(14): u=i/14;v=(i+1)/14;q=lambda t:(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t+lo*4*t*(1-t));g.line(q(u),q(v),1.3,'cream',3.9,a[1]+40)
def huruf(s,x,y,px=50,cs=('white','orange','teal','gold'),alas='walnut'):
    """big standing letters on a plinth; returns the right edge"""
    ms=[text(c,px) for c in s];tot=sum(m.shape[1]/K+2.6 if c!=' ' else px*.16 for c,m in zip(s,ms));g.obj();g.cube(x-9,y-7,0,tot+16,13,5,(alas,.1),(alas,.8));xx=x
    for i,(c,m) in enumerate(zip(s,ms)):
        if c==' ': xx+=px*.16;continue
        yy,xs_=np.nonzero(m);g.obj();w=m.shape[1]/K;hh=m.shape[0]
        for k in range(8): g.put(((xx*K)+xs_).astype(int),((y+k*.7-5)*K-hh+yy).astype(int),y+k*.7+.5,(0,1,.2),R(cs[i%len(cs)]),1.9 if k<7 else 4.2+.9*(1-yy/hh),0)
        solid(xx,xx+w,y-5,y+3,px*.5);xx+=w+2.6
    return xx
def kedail(x0,x1,nm,menu,y=104,warna='teal',atap='rumbia',sd=1,isi=(('orange','leaf','maroon','blue'),('yellow','pink','teal','white'))):
    """open kiosk: posts, shelves, counter, lit name board"""
    xc=(x0+x1)/2
    for a in(x0,x1): pillar(a,y,0,92,'oak',2.6)
    g.obj();g.front(x0,x1,0,70,y,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv<30,R(warna),R('oak')),np.where(lv<30,-.2,-.6)+.4*S(lx*.5)-np.where(lx%18==0,1.1,0),0),False);solid(x0,x1,y-8,y,70)
    for i,cs in enumerate(isi): z=36+16*i;g.obj();g.cube(x0+8,y,z-2,x1-x0-16,5,2,wood('walnut','x',.2));goods(x0+10,x1-12,z,y+4.2,11,sd*20+i,cs)
    g.obj();g.cube(x0+4,y+20,0,x1-x0-8,16,28,wood(warna,'x',.1),wood('oak','x',.8));solid(x0+4,x1-4,y+20,y+36,30);letter(menu,xc,14,y+36.4,9.5,'yellow',6,'ink')
    for a in(x0,x1): pillar(a,y+38,0,90,'oak',2.6)
    if atap=='rumbia': rumbia(x0-20,x1+20,88,y+50,140,y+4,34,'oak',sd+70)
    else: rooftile(x0-16,x1+16,90,y+50,122,y+2,24,24,atap,sd+70)
    w=min(len(nm)*8.6+16,x1-x0);g.obj();g.cube(xc-w/2,y+46,94,w,4,18,('maroon',-.3),('maroon',.3));g.gr=SIGN;letter(nm,xc,103,y+50.3,13,'yellow',6,None,.6);g.gr=BULB;n=max(6,int((x1-x0)/20));[g.ball(x0-12+i*(x1-x0+24)/(n-1),y+50-85+1.6*abs(S(i*.9)),1.6,'glow',6,y+51.5,.9) for i in range(n)];g.gr=0
def lampuk(xs,y=196):
    for x in xs: g.obj();g.sdf((x-5,x+5,y-5,y+5,0,84),[(cap((x,y,0),(x,y,74),2.4,1.8),wood('walnut','z',.2),1.5)]);g.gr=LAMPH;g.ball(x,y-78,4.4,'glow',5.6,y+1,1.);g.gr=0;solid(x-2,x+2,y-2,y+2,78)
# =============================================================== Sultan Iskandar Muda: white halls under three domes
if NAME=='btj':
    langit(False);ridge(150,44,.004,'navy',4.3,-59,71);ridge(122,34,.008,'teal',2.9,-58.6,72);ridge(92,22,.014,'leaf',2.5,-58.3,73)
    pohon(lambda x:False,(48,66));T0,T1=150,1270;Tc=710
    plaza(-20,W+20,F-6,SW0,'paving',-.55);jalan()
    body(T0,T1,112,plaster('white','sage',16,.25,-.1));g.obj();g.cube(T0-8,F-3,108,T1-T0+16,16,7,('white',.3),('white',.7))
    for i,x in enumerate(np.linspace(T0+46,T1-46,17)):
        if abs(x-420)<46 or abs(x-1000)<46 or abs(x-Tc)<100: continue
        lengkungpintu(x,46,8,92,F,.45)
    for x in np.linspace(T0+12,T1-12,18): g.obj();g.cube(x-3.4,F,0,6.8,7,108,('white',.35),('white',.7));pinto(x,98,F+7.3,.42,'gold',3.6)
    for xc,bg in((420,'teal'),(1000,'teal')): pintu(xc,58,70,'',bg,'yellow',F+2,lw=66)
    # the entrance block in the middle, arcade and great dome
    g.obj();g.cube(Tc-104,F-4,0,208,20,132,plaster('white','sage',16,.35,-.1),('white',.6));solid(Tc-104,Tc+104,F-4,F+16,132)
    for a in(-66,0,66): lengkungpintu(Tc+a,56,8,100 if a else 112,F+16,.55)
    g.obj();g.cube(Tc-112,F-6,130,224,24,7,('white',.3),('white',.8));[pinto(Tc+a,122,F+17.,.5,'gold',3.6) for a in(-96,-33,33,96)]
    kubah(Tc,F+6,137,58,'teal');kubah(T0+150,F+4,115,40,'teal');kubah(T1-150,F+4,115,40,'teal')
    for x in(T0+18,T1-18,Tc-98,Tc+98): kubah(x,F+5,115 if abs(x-Tc)>120 else 137,13,'gold')
    # drop-off canopy
    for x in range(T0+40,T1-20,124): pillar(x,F+36,0,80,'white',4.2)
    g.obj();g.cube(T0+14,F+14,80,T1-T0-28,30,6,('teal',-.2),lambda X,Y,lx,lv,w,h,w3=None:(np.where(lx%124<4,R('metal'),R('white')),.3-.3*lv/h,0));solid(T0+14,T1-14,F+14,F+44,86,80);g.obj();g.cube(Tc-206,F+40,86,412,5,25,('teal',-.6),('teal',.4));g.gr=SIGN;letter('BANDARA SULTAN ISKANDAR MUDA',Tc,98.5,F+45.4,17.5,'yellow',6.2,None,.8);g.gr=0
    for x,t,w in((420,'KEBERANGKATAN',116),(1000,'KEDATANGAN',104)): papanz(x,60,w,15,F+46,t,'teal','yellow',11.5)
    letter('Banda Aceh · Serambi Mekkah',Tc,76,F+44.6,0.1,'white',5) if 0 else None
    # gardens, trolleys, taxi rank, the green-white car park
    for x in(206,316,530,590,846,900,1110,1216): pot(x,F+54,0,9,13,'white','band');shrub(x,F+55,13,15,'leaf',int(x),60,('pink',10,2.3,'white'),4,10)
    bench(266,F+74,50,'walnut');bench(1164,F+74,50,'walnut');bench(790,F+74,46,'walnut');troli(480,F+66,'teal',3);troli(930,F+66,'teal',3);tong2(660,F+70,'leaf');tong2(1060,F+66,'blue')
    palm(60,70,128,10,3,1.15);palm(112,58,110,-9,4,1.);palm(1330,66,124,-10,5,1.1);palm(1462,60,132,10,6,1.15)
    parkir(1296,1496,92,154,4);mobil_(1344,122,'metal',1);signpost(1286,150,(('TAKSI · LABI-LABI',10),('pelabuhan · kota',8)),84,'teal')
    def rapai(x,y): g.obj();g.cube(x-26,y-8,0,52,16,8,('white',.1),('white',.6));g.obj();g.sdf((x-24,x+24,y-6,y+6,8,56),[(cyl2 if 0 else inter(torus((x,y,30),12,8,1),box((x,y,30),(22,4.4,22),1)),('walnut',.3),2),(ell((x,y+1,30),(17,3.6,17)),('cream',.5),1.5)]);letter('SALEUM TEUKA',x,4,y+8.3,7,'walnut',2.4);solid(x-26,x+26,y-8,y+8,50)
    rapai(92,138);scooter(1400,140,'maroon',1);lampu((208,540,880,1256));[planter(x,SW0+8,500+i*7) for i,x in enumerate((60,300,420,640,780,980,1120,1400))];rumput()
# =============================================================== Ulee Lheue: the ferry port at the edge of Banda Aceh
if NAME=='ulee':
    langitlaut();pulau(980,1540,46,-59.8,3,1);pulau(520,900,24,-59.7,8,1);pulau(-120,470,70,-59.5,5,.3)
    for x,s,c in((690,.7,'navy'),(1330,.5,'maroon')): kapal(x,HZ+1.5,s,c)
    laut(-20,W+20,HZ,60,lambda x,y:y*.8-150+0*x,PUTIH);lantai(-20,W+20,58,SW0,beton());g.obj(0);g.top(-20,W+20,58,63,1.,lambda X,Y,lx,lv,w,h,w3=None:(np.where((X//28)%2==0,R('yellow'),R('black')),-.3,0),False)
    jalan()
    # the terminal: cream walls under an Aceh gable, ticket windows along the front
    T0,T1=170,640;g.obj();g.cube(T0,F-8,0,T1-T0,8,86,plaster('cream','blue',18,.2,0.),('white',.4));solid(T0,T1,20,F,86);MORE.append([T0,0,T1,F+2])
    for i,x in enumerate((222,282,342)):
        g.gr=WIN_;g.obj(2);g.front(x-22,x+22,30,62,F+.5,back('cream',-.7,.6,24),False);g.gr=0;glazing(x-22,x+22,30,62,F+1.2,2,'white');g.obj();g.cube(x-25,F,25,50,9,4,('white',.2),wood('oak','x',.6));g.gr=SIGN;g.obj();g.cube(x-22,F,65,44,3,11,('navy',-.3));letter('LOKET '+'123'[i],x,70.6,F+3.4,9,'yellow',6,None,.7);g.gr=0
    pintu(470,62,64,'RUANG TUNGGU','blue','yellow',px=10,lw=104)
    for x in(400,540,604): wind(x-16,x+16,26,58,F,'white','blue')
    rooftile(T0-22,T1+22,88,F+28,134,F-20,66,66,'maroon',5);gable(405,90,142,62,F+30,'maroon','gold','cream');g.obj();g.cube(262,F+29,86,286,5,20,('navy',-.5),('navy',.4));g.gr=SIGN;letter('PELABUHAN ULEE LHEUE',405,96,F+34.4,16,'yellow',6,None,.8);g.gr=0;[pillar(x,F+25,0,86,'white',3.8) for x in(176,262,430,512,634)]
    def jadwal(x,y):
        g.obj();g.cube(x-36,y-3,0,4,4,74,('metal',0));g.cube(x+32,y-3,0,4,4,74,('metal',0));g.obj();g.cube(x-42,y-4,34,84,6,46,('navy',-.9),('navy',.2));g.gr=SIGN;[letter(s,x,z,y+2.4,px,c,6,None,.6) for s,z,px,c in(('JADWAL KAPAL',73,9,'yellow'),('Balohan  08.00',63,8,'white'),('Balohan  11.00',54,8,'white'),('Balohan  16.00',45,8,'white'),('sesuai cuaca',38,6.5,'orange'))];g.gr=0;solid(x-40,x+40,y-4,y+3,78)
    jadwal(694,100)
    # quay, the ship, its ramp
    ferikapal(1092,46,'KMP ANEUK LAOT',1.02,1)
    g.obj();g.paint(880,956,18,92,lambda X,V:((X>888+(92-V)*.10)&(X<948-(92-V)*.10)&(V>26),np.where(np.mod(V,9)<1.4,R('yellow'),R('metal')),3.6-.014*(92-V)),92,True,n=(0,.4,.9));g.obj();[g.cube(x,88,0,3,3,30,('yellow',.2),('yellow',.6)) for x in(884,950)]
    g.obj();g.cube(868,92,0,8,10,78,('navy',.1),('navy',.5));g.cube(962,92,0,8,10,78,('navy',.1),('navy',.5));g.obj();g.cube(862,91,74,114,12,20,('navy',-.3),('navy',.5));g.gr=SIGN;letter('NAIK KAPAL',919,84,103.4,13.5,'yellow',6,None,.8);g.gr=0;solid(866,878,90,103,78);solid(960,972,90,103,78)
    for a,b in((760,856),(984,1470)):
        for x in np.arange(a,b,30): g.obj();g.cube(x,72,0,3,3,27,('white',.3),('white',.7))
        for z in(14,25): g.obj();g.cube(a,73,z,b-a,2,2,('white',.2),('white',.6))
        solid(a,b,71,76,27)
    for x in(800,1010,1180,1380): bolder(x,90)
    tali((800,78),(884,20),8);tali((1380,78),(1296,10),10)
    for i,x in enumerate((1040,1100,1160,1240,1300)): ban2(x,76,18)
    # waiting passengers' benches under a light roof, sellers, cargo
    for x in(1210,1330,1450): pillar(x,126,0,80,'white',3.2)
    g.obj();g.cube(1196,96,80,268,38,5,('blue',0),lambda X,Y,lx,lv,w,h,w3=None:(full(X,'blue'),.3+.5*S(lx*.35),0));solid(1196,1464,96,134,85,80);[bench(x,112,52,'teal') for x in(1246,1306,1384,1430)]
    for i,(x,y,c) in enumerate(((1120,118,'orange'),(1146,114,'leaf'),(1136,128,'oak'),(1092,126,'blue'))): crate(x-12,y-8,0,c)
    def gerobakk(x,y,c,nm): g.obj();[g.ball(x+u,y+4,7,'black',2.4,y+12) for u in(-22,22)];g.obj();g.cube(x-36,y-10,9,72,20,26,(c,.1),wood('oak','x',.7));letter(nm,x,21,y+10.3,10,'yellow',6,'ink');[kjar(x-26+i*13,y-2,35,4.4,10,q,'maroon') for i,q in enumerate(('terra','gold','leaf','orange'))];[g.obj() or g.cube(x+u,y-9,35,2,2,38,('white',.2)) for u in(-34,32)];awning(x-44,x+44,68,82,y-14,y+14,c,'white',12);solid(x-36,x+36,y-10,y+11,36)
    gerobakk(790,138,'maroon','KACANG REBUS');gerobakk(66,122,'leaf','MIE CALUE')
    parkir(-10,160,84,112,3) if 0 else None;palm(24,64,118,8,3,1.);palm(120,60,128,-8,4,1.1);palm(1486,70,120,-9,5,1.)
    for x in(190,386,580): bench(x,F+54,50,'walnut')
    tong2(660,F+58,'leaf');tong2(1000,136,'blue');signpost(150,150,(('KAPAL  ›',12),('parkir · mushola',8)),84,'navy')
    lampu((230,500,748,1040,1480));[planter(x,SW0+8,500+i*7) for i,x in enumerate((130,330,560,900,1240))];rumput()
# =============================================================== Balohan: the other side
if NAME=='baloh':
    langitlaut();pulau(-140,620,96,-59.6,5,.4);pulau(860,1720,112,-59.5,9);pulau(560,1180,62,-59.9,12,.7);kapal(640,HZ+1.5,.7,'navy')
    laut(-20,W+20,HZ,60,lambda x,y:y*.8-120+0*x,PUTIH);lantai(-20,W+20,58,SW0,beton(56,-.45));g.obj(0);g.top(-20,W+20,58,63,1.,lambda X,Y,lx,lv,w,h,w3=None:(np.where((X//28)%2==0,R('yellow'),R('black')),-.3,0),False);jalan()
    ferikapal(330,46,'KMP ANEUK LAOT',1.02,-1)
    g.obj();g.paint(470,546,18,92,lambda X,V:((X>478+(92-V)*.10)&(X<538-(92-V)*.10)&(V>26),np.where(np.mod(V,9)<1.4,R('yellow'),R('metal')),3.6-.014*(92-V)),92,True,n=(0,.4,.9))
    g.obj();g.cube(458,92,0,8,10,78,('teal',.1),('teal',.5));g.cube(552,92,0,8,10,78,('teal',.1),('teal',.5));g.obj();g.cube(452,91,74,114,12,20,('teal',-.5),('teal',.5));g.gr=SIGN;letter('KE BANDA ACEH',509,84,103.4,11.5,'yellow',6,None,.8);g.gr=0;solid(456,468,90,103,78);solid(550,562,90,103,78)
    for a,b in((20,446),(574,690)):
        for x in np.arange(a,b,30): g.obj();g.cube(x,72,0,3,3,27,('white',.3),('white',.7))
        for z in(14,25): g.obj();g.cube(a,73,z,b-a,2,2,('white',.2),('white',.6))
        solid(a,b,71,76,27)
    for x in(60,210,400,610): bolder(x,90)
    # the new terminal: white waves of roof over glass
    T0,T1=700,1090;g.obj();g.cube(T0,F-8,0,T1-T0,8,76,('white',.2),('white',.5));solid(T0,T1,20,F,78);MORE.append([T0,0,T1,F+2])
    g.gr=WIN_;g.obj(0);g.front(T0+10,T1-10,6,70,F+.4,back('cream',-1.0,.5,30),False);g.gr=0
    for i in range(7): x=T0+36+i*50;g.obj(0);g.front(x-13,x+13,8,26,F+.6,(('teal','blue','orange')[i%3],-.2),False)
    glazing(T0+10,T1-10,4,72,F+2,12,'white');pintu(895,60,64,'','teal','yellow',F+3,lw=66)
    def ombakatap(X,V): u=(X-T0+30)/(T1-T0+60);z=F+24-V;c=84+22*np.sin(u*pi*3-.6)**2+16*u;return (u>0)&(u<1)&(z>c)&(z<c+9),np.where(z>c+6.4,R('white'),R('teal')),np.where(z>c+6.4,5.,3.6)-.5*np.cos(u*pi*6-1.2)*.8
    g.obj();g.paint(T0-30,T1+30,F+24-140,F+24-80,ombakatap,F+24);[pillar(x,F+22,0,88,'white',3.4) for x in(T0-10,T0+96,T1-90,T1+12)];solid(T0-30,T1+30,F-10,F+26,116,92)
    g.obj();g.cube(772,F+22,74,246,5,20,('teal',-.6),('teal',.4));g.gr=SIGN;letter('PELABUHAN BALOHAN',895,84,F+27.4,15.5,'yellow',6,None,.8);g.gr=0
    huruf('SABANG',1136,142,50,('maroon','orange','gold','teal','blue','white'))
    # motorbikes for hire
    kedail(1180,1330,'SEWA MOTOR','helm · jas hujan · peta',84,'maroon','maroon',3,(('black','maroon','blue','white'),('yellow','orange','teal','black')));
    for i,(x,c) in enumerate(((1354,'maroon'),(1398,'blue'),(1442,'black'),(1486,'teal'))): scooter(x,118+(i%2)*3,c,1)
    g.obj(0);g.top(1336,1512,104,136,.2,lambda X,Y,lx,lv,w,h,w3=None:(np.where(np.mod(lx,88)<3,R('white'),R('road')),np.where(np.mod(lx,88)<3,-.8,-1.8+.4*(h2(X,Y,5)-.5)),0),False)
    signpost(1066,152,(('KM 0 · IBOIH  ›',10.5),('‹ SUMUR TIGA',10)),96,'teal')
    for x in(636,760,980): bench(x,F+62,50,'walnut')
    def kopi(x,y): table(x,y,'oak') if 0 else table(x,y);stool(x-32,y+4,'maroon');stool(x+32,y+4,'teal')
    kopi(60,140);palm(1540,70,128,-10,5,1.1);palm(1160,62,112,8,6,1.);palm(1100,60,124,-9,8,1.05);tong2(680,F+64,'leaf');tong2(1330,150,'blue')
    lampu((120,380,690,900,1538));[planter(x,SW0+8,500+i*7) for i,x in enumerate((40,240,560,820,1060,1420))];rumput()
# =============================================================== the deck: sea on both sides, an hour and a half of wind
if NAME=='feri':
    langitlaut();laut(-20,W+20,HZ,60,lambda x,y:-(7+(60-y)*2.2)+0*x,PUTIH);laut(-20,W+20,318,D+14,lambda x,y:-(7+(y-318)*2.)+0*x,PUTIH)
    def dek(X,Y,lx,lv,w,h,w3=None): x=X/K;y=Y/K;t=-.75+.35*(vn(x*.012,y*.03,5)-.5)+.25*(h2(X,Y,8)-.5)-np.where((Y%int(38*K)<1)|(X%int(92*K)<1),.9,0)+np.where((X%int(92*K)==1),.4,0)+np.where((h2(X//3,Y//3,9)>.985),.5,0);return np.where((np.abs(y-196)<1.6)|(np.abs(y-292)<1.6),R('yellow'),R('teal')),np.where((np.abs(y-196)<1.6)|(np.abs(y-292)<1.6),-.2,t),0
    lantai(-20,W+20,60,318,dek);g.obj(2);g.front(-20,W+20,-10,.2,318,('white',-.2),False)
    def pagar(y,a,b,z=34):
        g.obj()
        for x in np.arange(a,b,34): g.cube(x-1.6,y-1.6,0,3.2,3.2,z,('white',.3),('white',.7))
        for q in(10,21,z-2): g.obj();g.cube(a,y-1,q,b-a,2,2.6 if q>25 else 1.6,wood('oak','x',.4) if q>25 else ('white',.3),wood('oak','x',.8) if q>25 else ('white',.8))
        solid(a,b,y-3,y+3,z)
    pagar(66,-20,360);pagar(66,760,W+20);pagar(314,-20,W+20)
    for x in(110,250,850,1000): ban2(x,70,20);letter('KMP ANEUK LAOT',x,20,75,.1,'white',5) if 0 else None
    # the deckhouse: windows, a door to the cabin, the galley counter
    A,B=360,760;g.obj();g.cube(A,70,0,B-A,30,104,lambda X,V,lx,lv,w,h,w3=None:(np.where((lv>h*.90)|(lv<9),R('blue'),R('white')),.15+.25*(vn(X*.03,V*.05,4)-.5)-np.where(lx%int(66*K)<1,.8,0)-.5*(vn(X*.2,V*.01,7)>.8)*(lv<h*.5),0),('white',.6));solid(A,B,66,100,104);MORE.append([A,58,B,102])
    for x in(398,446): g.obj();g.sdf((x-17,x+17,98,104,42,76),[(torus((x,100,59),13,2.2,1),('metal',.4),2)]);g.gr=WIN_;g.obj(0);g.paint(x-13,x+13,101-72,101-46,lambda X,V:(np.hypot(X-x,V-42)<11.6,'cream',3.4+.7*((X-x-V)%9<3),.5),101);g.gr=0
    g.obj();g.cube(490,100,0,44,2,80,('teal',-.3));g.gr=WIN_;g.front(500,524,44,70,102.4,back('cream',-.5,.6,12),False);g.gr=0;g.ball(528,102-36,2,'gold',5,104);g.obj();g.cube(482,99,82,60,4,13,('navy',-.3));g.gr=SIGN;letter('RUANG DALAM',512,88.6,103.4,8.5,'yellow',6,None,.7);g.gr=0
    g.gr=WIN_;g.obj(0);g.front(562,736,36,78,100.3,back('yellow',-.7,.65,24),False);g.gr=0;goods(566,732,52,100.6,12,41,('maroon','yellow','leaf','white','orange','blue'));g.obj();g.cube(558,100,28,182,15,5,('white',.2),wood('oak','x',.8));solid(558,740,98,116,34);[kjar(572+i*15,108,33,4.6,11,c,'maroon') for i,c in enumerate(('terra','gold','leaf','cream'))]
    for i in range(4): cup(652+i*13,109,33)
    awning(552,746,82,98,98,126,'blue','white',16);g.obj();g.cube(584,121,86,130,4,16,('maroon',-.3),('maroon',.4));g.gr=SIGN;letter('KANTIN KAPAL',649,94,125.4,12,'yellow',6,None,.7);g.gr=0
    # upstairs: the bridge, funnel, mast
    g.obj();g.cube(A+10,62,104,B-A-20,28,5,('blue',.1),('white',.6));g.obj();g.cube(560,58,109,160,26,46,('white',.1),('white',.5));g.gr=WIN_;g.obj(0);g.front(566,714,124,146,84.4,lambda X,V,lx,lv,w,h,w3=None:(np.where(lx%44<4,R('white'),R('blue')),np.where(lx%44<4,.3,-.3+1.*lv/h+.5*((lx+lv)%40<9)),.3),False);g.gr=0
    g.obj();g.cube(408,60,109,64,24,62,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv>h*.80,R('black'),np.where((lv>h*.36)&(lv<h*.60),R('gold'),R('blue'))),.1,0),('black',.3));letter('AL',440,138,84.8,20,'maroon',2.6)
    g.line((520,80-109),(520,80-226),2.4,'white',4.6,81);g.line((500,80-196),(540,80-196),1.6,'white',4.8,81);[g.line((520,80-224),(520+s*150,80-112),.7,'metal',3.4,79) for s in(-1,1)];g.obj(0);g.paint(522,556,80-222,80-202,lambda X,V:(np.abs(V+132-1.8*S((X-520)*.25))<9,np.where(V+132-1.8*S((X-520)*.25)<0,R('maroon'),R('white')),4.4+.5*S((X-520)*.25)),81.5)
    for x in np.arange(A+14,B-14,26): g.obj(0);g.line((x,88-109),(x,88-121),1,'white',4.6,89)
    g.line((A+14,88-121),(B-14,88-121),1.4,'white',5,89.2)
    # benches looking out to sea, an orange lifeboat under its davits, rope, a chest of life vests
    for x in(70,180,290,820,930,1040): bench(x,118,70,'blue')
    for x in(190,420,560,700,930): bench(x,250,76,'oak')
    g.obj();g.sdf((20,136,262,302,0,46),[(smin(6,ell((78,282,22),(52,15,14)),box((78,282,30),(30,11,8),6)),lambda X,V,lx,lv,w,h,w3:(np.where(np.abs(w3[2]-22)<1.6,R('white'),R('orange')),.3,0),2.5)]);solid(24,132,268,298,40);letter('SEKOCI',78,20,304,9,'white',6,'ink')
    g.obj();g.cube(1006,232,0,64,24,24,('orange',.1),('orange',.6));letter('PELAMPUNG',1038,12,256.4,8.5,'white',6,'ink');solid(1006,1070,232,256,26)
    for i,(x,r_) in enumerate(((860,11),(884,8))): [ (g.obj(),g.sdf((x-15,x+15,250,276,0,14),[(torus((x,264,2.4+k*3),r_-k*.8,1.8,2),('cream',-.3*(k%2)),1)])) for k in range(3)];solid(x-9,x+9,257,271,8)
    for x in(340,790): g.obj();g.cube(x-9,104,0,18,10,34,('maroon',.1),('maroon',.5));letter('APAR',x,20,114.4,7,'white',6);solid(x-9,x+9,104,114,34)
    for x in(200,300,820,920): g.obj();g.cube(x-1.5,74,0,3,3,70,('white',.2));g.gr=LAMPH;g.ball(x,76-73,3.6,'glow',5.6,78,1.);g.gr=0
    g.gr=BULB;[g.ball(A+18+i*22,101-100,1.6,'glow',6,103,.9) for i in range(17)];g.gr=0
# =============================================================== the road between: forest above, the sea below
if NAME=='hutans':
    langitlaut();pulau(980,1500,40,-59.8,4,.6);pulau(1380,1900,64,-59.7,6,.2);kapal(1210,HZ+1.5,.7,'maroon')
    laut(-20,W+20,HZ,10,lambda x,y:y*1.1-60+0*x,PUTIH);g.obj(0);g.top(-20,W+20,6,SW1,.05,grass,False);g.top(-20,W+20,RD1,D+14,.05,grass,False);g.top(-20,W+20,SW1,GT1,.05,grass,False)
    hutan(-20,760,178,8,1);hutan(1640,2040,170,8,2);hutan(740,880,96,9,3,rapat=20);hutan(1540,1660,92,9,4,rapat=20)
    for i in range(46): x=850+i*16;leaves(x,8-rs.uniform(3,14),15,9,9+i*.01,'leaf' if i%3 else 'sage',30,5,2,2.9+.3*(i%2),3000+i)
    # a small waterfall in the forest
    def curug(X,V): u=(X-470-3*S(V*.05))/(13+(V+120)*.05);return (np.abs(u)<1)&(V>-128)&(V<46),np.where(np.abs(u)<.8,R('blue'),R('white')),4.5+.9*S(X*1.3+2*vn(X*.3,V*.03,4))+.5*(vn(X*.4,V*.12,6)-.5)
    for i,(x,y,r_,h) in enumerate(((430,52,24,150),(512,52,26,138),(452,48,16,170),(492,48,16,168),(404,60,20,70),(540,60,22,66))): karang(x,y,r_,h,i,'metal')
    g.obj(0);g.paint(440,500,-130,48,curug,58)
    KOLAM=np.zeros((g.H,g.W),bool);sy_,sx_=np.mgrid[0:g.H,0:g.W];xx=(sx_-g.ox)/K;yy=(sy_-g.oy)/K;m=np.hypot((xx-472)/66,(yy-76)/17)+.12*(vn(xx*.06,yy*.1,8)-.5)<1;yi,xi=np.nonzero(m);g.obj();g.put(xi-g.ox,yi-g.oy,.2,(0,0,1),R('teal'),4.1+.4*S(yi*.5));idk=g.cur;g.obj(0);solid(408,536,60,92,8)
    for i in range(20): a=i*pi/10;karang(472+70*np.cos(a),78+19*np.sin(a),8+3*(i%3),9+4*(i%2),20+i,'metal' if i%3 else 'paving')
    KOL=(g.oid==idk)
    lantai(-20,W+20,SW0-2,SW1,lambda X,Y,lx,lv,w,h,w3=None:(lambda q:(np.where(vn(X/K*.03,Y/K*.06,4)>.5,q[0],R('oak')),q[1]-.2,0))(grass(X,Y,lx,lv,w,h)))
    g.obj(0);g.top(-20,W+20,GT1,RD1,0,road2,False);g.obj(0)
    for y in(GT1-3,RD1): g.top(-20,W+20,y,y+4,.3,lambda X,Y,lx,lv,w,h,w3=None:(full(X,'paving'),-1.1+.8*(h2(X//3,Y//2,4)-.5),0),False)
    # guard rail and lookout over the sea
    for x in np.arange(880,1560,34):
        if not 1090<x<1330: g.obj();g.cube(x,58,0,5,5,26,(('maroon','white')[int(x/34)%2],.2),('white',.6))
    for a,b in((880,1096),(1330,1560)): g.obj();g.cube(a,60,14,b-a,3,7,('metal',.3),('metal',.8));solid(a,b,56,64,24)
    lantai(1096,1332,34,130,papan('oak',-.5,11));g.obj()
    for x in np.arange(1100,1330,28): g.cube(x-1.6,36,0,3.2,3.2,32,wood('walnut','z',.3),('oak',.5))
    for z in(16,29): g.obj();g.cube(1098,36,z,232,2,2.4,wood('oak','x',.3),wood('oak','x',.8))
    solid(1096,1332,32,42,32);huruf('SABANG',1128,58,38,('white','orange','gold','teal'),'walnut');bench(1146,118,54,'walnut');bench(1276,118,54,'walnut')
    def teropong(x,y): g.obj();g.sdf((x-14,x+14,y-8,y+10,0,52),[(cyl((x,y,0),3,34,1,.9),('metal',.1),1.5),(cyl((x,y,0),7,4,1,.9),('metal',-.2),1.5),(cap((x-10,y+3,40),(x+10,y-3,44),4.4),('teal',.4),2),(ell((x+11,y-3,44),(2,4,4)),('blue',1),2)]);solid(x-5,x+5,y-4,y+4,44)
    teropong(1310,74);kedail(1380,1510,'KELAPA PUNCAK','kelapa · rujak · jagung',78,'leaf','rumbia',6,(('leaf','orange','leaf','yellow'),('maroon','pink','teal','white')))
    for i in range(6): g.obj();g.sdf((1390+i*11-6,1390+i*11+6,97,107,28,42),[(ell((1390+i*11,102,33),(5.2,4.4,5.4)),('leaf' if i%3 else 'orange',.5),2)])
    signpost(200,150,(('IBOIH 12 KM',11),('KM 0 · 20 KM',10)),88,'teal');signpost(1760,150,(('‹ BALOHAN',11),('hati-hati monyet',8.5)),88,'teal')
    def segitiga(x,y): g.obj();g.cube(x-1.4,y,0,2.8,2.8,56,('metal',.2));g.obj();g.paint(x-17,x+17,y-88,y-54,lambda X,V:((V>y-86+np.abs(X-x)*1.8)&(V<y-57),np.where((V>y-79+np.abs(X-x)*1.95)&(V<y-60),R('yellow'),R('maroon')),4.2),y+3);letter('~',x,66,y+3.4,22,'black',1.5);solid(x-2,x+2,y,y+3,60)
    segitiga(690,150);segitiga(1590,150)
    for i,(x,y,h) in enumerate(((40,120,112),(330,112,104),(640,122,118),(800,104,92),(1640,112,104),(1880,120,120))): tree(x,y,h*.72,46,36,('leaf','sage')[i%2],80+i,300)
    for i in range(70):
        x=rs.uniform(-10,W+10);y=rs.uniform(84,150);
        if not(1070<x<1540): (tuft if i%3 else lambda a,b,*c:shrub(a,b,13,9,'leaf',int(a),34))(x,y,8,rs.uniform(8,14),'leaf' if i%2 else 'grass',6100+i)
    for i,(x,y) in enumerate(((120,146),(590,148),(900,120),(1020,140),(1700,142),(1950,148))): karang(x,y,14,13,40+i,'metal')
    bench(560,122,50,'walnut');lampuk((250,730,1080,1350,1680,1930),150);rumput();KOLAM=KOL&(g.oid==idk)
# =============================================================== Iboih: clear shallows, painted boats, Rubiah across the strait
if NAME=='iboih':
    langitlaut();pulau(430,1180,84,-59.4,21);pulau(1240,1760,48,-59.7,22,.5);pulau(-180,260,66,-59.6,23,.2)
    garis=lambda x,y:(y-(44+9*S(x*.0058+1.2)+4*S(x*.017)+2.5*(vn(x*.03,0*x,5)-.5)))*np.where(y<44,.62,1.)
    laut(-20,W+20,HZ,82,garis,PUTIH);g.obj(0);g.top(-20,W+20,82,SW1,0,lambda X,Y,lx,lv,w,h,w3=None:(lambda q:(q[0],q[1]+.35*np.clip((Y/K-82)/40,0,1),q[2]))(pasir(PUTIH,-1.5)(X,Y,lx,lv,w,h)),False)
    lantai(-20,W+20,SW0+6,SW1+6,conblock);g.obj(0);g.top(-20,W+20,GT1,RD1,0,road2,False);g.obj(0);g.top(-20,W+20,RD1,D+14,.05,grass,False);g.obj(2);g.top(-20,W+20,GT1-3,GT1,2,kerb,False);g.front(-20,W+20,0,2,GT1+.01,kerb,False)
    # two jetties and the boats beside them
    for a,b in((520,556),(1010,1046)): jembatan(a,b,-52,84,7)
    def perahuair(x,y,ca,cb,nm,L_=104,fl=1): perahu(x,y,ca,cb,nm,L_,fl,False);SOL.pop();g.gr=SEA;g.obj(0);g.paint(x-L_/2-6,x+L_/2+6,y+4,y+13,lambda X,V:(np.abs(V-y-8-1.2*S(X*.28))<1.9-np.abs(X-x)/(L_*.45),PUTIH,5.,.3),y+13.5);g.gr=0
    perahuair(618,-6,'teal','maroon','MATA IKAN');perahuair(450,-22,'orange','blue','PUTROE RUBIAH',104,-1);perahuair(1112,-14,'blue','gold','KACA LAOT',112);perahuair(930,-36,'maroon','teal','SELAM 03',90,-1);perahuair(260,-40,'leaf','gold','CUT NYAK',86)
    for i in range(26): u=i/25;g.obj(0);g.ball(1180+u*420,-30+8*S(u*9),2.4,('orange','white')[i%2],4.4,-28)   # the swimming line
    # gear for hire, food, changing huts
    kedail(600,770,'SEWA SNORKEL','masker · fin · pelampung',98,'teal','rumbia',11,(('blue','orange','yellow','teal'),('black','navy','maroon','orange')))
    for i,c in enumerate(('orange','yellow','orange','teal','orange')): x=612+i*9;g.obj();g.sdf((x-5,x+5,136,144,40,64),[(box((x,140,53),(4,2,8),2),(c,.4),1.5)])
    g.obj();g.cube(792,108,0,76,18,7,wood('oak','x',.1),wood('oak','x',.7))
    for i,c in enumerate(('blue','yellow','maroon','teal','orange')): x=800+i*14;g.obj();g.sdf((x-6,x+6,104,130,7,40),[(smin(2,box((x,120,20),(3.6,1.4,13),1.4),ell((x,120,10),(4.6,2,4))),(c,.3),1.5)])   # fins standing up
    solid(792,868,108,126,30)
    kedail(1180,1330,'WARUNG KAK NUR','mie sedap · es kelapa',98,'maroon','rumbia',12)
    def gantib(x,y,t,c): g.obj();g.cube(x-22,y-22,0,44,22,68,anyam('oak',.1),('oak',.4));g.obj();g.front(x-13,x+13,2,54,y+.6,lambda X,V,lx,lv,w,h,w3=None:(full(X,c),.1+.9*S(lx*.5),0),False);letter(t,x,60,y+1,8,'cream',6,'ink');rumbia(x-32,x+32,64,y+8,92,y-16,14,'oak',int(x));solid(x-22,x+22,y-22,y,68)
    gantib(912,118,'GANTI','teal');gantib(962,118,'GANTI','orange')
    huruf('IBOIH',60,128,58,('teal','white','orange','gold','blue'));signpost(400,134,(('PULAU RUBIAH',11),('naik perahu  ›',9)),92,'teal')
    def pohonk(x,y,sd): tree(x,y,74,54,38,'leaf',sd,360)
    pohonk(330,124,31);pohonk(1090,136,32);pohonk(1420,128,33);pohonk(1560,116,34);palm(30,92,118,16,3,1.1);palm(1480,80,126,-18,6,1.1);palm(230,86,112,12,8,1.05)
    for x,c,d in((470,'maroon','white'),(1390,'teal','white'),(1500,'orange','yellow')): payungp(x,96,c,d,62,31);tikar(x-30,112,62,24,c,d)
    bench(1060,150,50,'walnut') if 0 else None;g.obj();g.line((1426,112-34),(1444,118-26),1.,'cream',4,118)
    for i in range(46): kerangk(rs.uniform(10,W-10),rs.uniform(72,150),('pink','white','rose','cream','orange')[i%5])
    for x,y,c in((150,84,'orange'),(740,80,'maroon'),(1300,84,'pink')): bintangl(x,y,c,5)
    for i,(x,y,r_,h) in enumerate(((-6,66,26,34),(24,52,20,24),(1620,60,28,38),(1592,46,20,22),(1650,40,26,30))): karang(x,y,r_,h,i,'metal')
    ban(1150,130,'maroon');ban(1162,138,'yellow');tong2(580,140,'leaf');tong2(1350,148,'blue');lampuk((222,560,900,1130,1540),158);rumput();MORE=air(garis,0,W,-60,84,-2.,lambda x,y:(518<=x<=558 or 1008<=x<=1048) and y>=-50)
# =============================================================== Rubiah: no road, one path, fish at knee depth
if NAME=='rubiah':
    langitlaut();pulau(-160,640,104,-59.5,31,.1);pulau(560,1240,66,-59.7,32,.4);pulau(1120,1560,40,-59.8,33,.7)
    garis=lambda x,y:(y-(56+12*S(x*.0066+2.2)+5*S(x*.019+1)+2.5*(vn(x*.03,0*x,5)-.5)))*np.where(y<56,.5,1.)
    laut(-20,W+20,HZ,100,garis,PUTIH);g.obj(0);g.top(-20,W+20,100,D+14,0,lambda X,Y,lx,lv,w,h,w3=None:pasir(PUTIH,-1.25)(X,Y,lx,lv,w,h),False)
    def lantaihutan(X,Y,lx,lv,w,h,w3=None):
        r,t,e=grass(X,Y,lx,lv,w,h);x=X/K;y=Y/K;q=vn(x*.02,y*.035,41)>.42;return np.where(q,R('oak'),r),np.where(q,t-.5+.6*(h2(X,Y,5)-.5),t-.2),0
    sy_,sx_=np.mgrid[0:g.H,0:g.W];xx=(sx_-g.ox)/K;yy=(sy_-g.oy)/K;m=yy>214+10*S(xx*.012)+14*(vn(xx*.03,yy*.05,44)-.5);yi,xi=np.nonzero(m);X_=xi-g.ox;Y_=yi-g.oy;r_,t_,_e=lantaihutan(X_,Y_,X_,Y_,1,1);g.obj(0);g.put(X_,Y_,.1,(0,0,1),r_,light(0,0,1)+t_)
    jembatan(300,340,-50,96,7)
    def perahuair(x,y,ca,cb,nm,L_=104,fl=1): perahu(x,y,ca,cb,nm,L_,fl,False);SOL.pop();g.gr=SEA;g.obj(0);g.paint(x-L_/2-6,x+L_/2+6,y+4,y+13,lambda X,V:(np.abs(V-y-8-1.2*S(X*.28))<1.9-np.abs(X-x)/(L_*.45),PUTIH,5.,.3),y+13.5);g.gr=0
    perahuair(408,-10,'teal','maroon','MATA IKAN');perahuair(210,-30,'orange','blue','RUBIAH 2',92,-1)
    for i in range(20): u=i/19;g.obj(0);g.ball(620+u*360,-44+10*S(u*8),2.4,('orange','white')[i%2],4.4,-42)
    # the old quarantine house of the pilgrims: coral-stone walls, half taken back by the forest
    def tua(X,V,lx,lv,w,h,w3=None):
        x=X/K;v=V/K;t=.1+.9*(vn(x*.07,v*.07,5)-.5)+.5*(vn(x*.3,v*.3,6)-.5);b=(vn(x*.045,v*.06,9)>.60);r=np.where(b,R('terra'),R('sand'));t=np.where(b,-.2+np.where(((Y_:=0)+(V%12<1))|((X+(V//12%2)*12)%24<1),-1.2,0)+.5*(h2(X//24,V//12,3)-.5),t);l=vn(x*.05,v*.03,12)>.66+.2*(v/80);return np.where(l,R('leaf'),r),np.where(l,-.6+vn(x*.6,v*.6,3),t),0
    A,B=880,1120;g.obj();g.front(A,B,0,78,126,tua);solid(A,B,116,126,78);MORE_=[[A,112,B,128]]
    g.obj();g.paint(A-2,B+2,126-96,126-76,lambda X,V:(126-V<78+12*np.clip(vn(X*.06,0*X,8)*1.6-.5,0,1),'sand',3.6+.8*(vn(X*.2,V*.2,4)-.5)),126)
    for x in(916,972,1084): g.obj();g.front(x-13,x+13,24,58,126.5,lambda X,V,lx,lv,w,h,w3=None:(R('ink')+0*X,.8+.8*lv/h,0),False);g.front(x-16,x+16,21,24,127,('white',-.2));g.paint(x-13,x+13,126-70,126-57,lambda X,V:(np.hypot((X-x)/13,(V-69)/11)<1,'ink',1.6),126.5)
    lengkungpintu(1030,34,0,64,126,0.,'sand','sand','ink') if 0 else (g.obj(),g.front(1012,1046,0,62,126.5,('ink',.9),False),g.front(1008,1050,62,67,127,('white',-.2)))
    for i in range(15): x=A+rs.uniform(0,B-A);leaves(x,126-rs.uniform(62,92),16,8,127,'leaf' if i%2 else 'sage',30,5,1.9,2.9,5100+i);[g.leaf(x+rs.uniform(-9,9),126-rs.uniform(48,70),pi/2+rs.uniform(-.2,.2),rs.uniform(12,24),1.,'leaf',2.9,127.5,0,False) for k in range(4)]
    def papant(x,y,L,w=92): g.obj();[g.cube(x+u,y,0,3,3,30,wood('walnut','z',.2)) for u in(-w/2+8,w/2-11)];g.obj();g.cube(x-w/2,y-1,26,w,4,32,wood('oak','x',.1),('oak',.6));[letter(s,x,51-i*9.4,y+3.4,px,'cream',6,'ink') for i,(s,px) in enumerate(L)];solid(x-w/2,x+w/2,y-2,y+4,58)
    papant(842,150,(('KARANTINA HAJI',8.5),('persinggahan jamaah',7),('naik kapal laut, 1920-an',6.6)),104)
    # gear hut, the dive flag, the lifeguard's chair
    kedail(520,660,'RUMAH SELAM','masker · kamera air',104,'blue','rumbia',21,(('blue','yellow','teal','orange'),('navy','black','orange','maroon')))
    g.obj();g.front(498,500.4,0,104,112,('white',.2));g.obj(0);g.paint(500,534,10,32,lambda X,V:(np.abs(V-21-2*S((X-500)*.2))<9.6,np.where(np.abs((V-21-2*S((X-500)*.2))-(X-517)*.56)<3,R('white'),R('maroon')),4.2+.5*S((X-500)*.2)),112.5);solid(496,502,110,114,90)
    papant(430,140,(('AYO SELAM',10),('jangan injak karang',7.6),('jangan kasih makan ikan',6.8)),104)
    for i,(x,y,h,sd) in enumerate(((60,150,84,41),(190,138,76,42),(1180,142,86,43),(1300,152,90,44),(760,128,72,45))): tree(x,y,h,52,38,'leaf' if i%2 else 'sage',sd,340)
    palm(720,106,118,18,3,1.1);palm(1236,96,126,-16,6,1.1);palm(120,104,112,14,8,1.05);palm(1330,90,104,-10,9,1.)
    for i in range(30): x=-14+i*48+rs.uniform(-12,12);(tree(x,326+(i%3)*8,64+8*(i%4),40,30,('leaf','sage','leaf')[i%3],50+i,200) if i%2 and not 260<x<420 else shrub(x,322,22,13,'leaf',60+i,60))
    tikar(1206,176,66,28,'teal','gold');payungp(1244,160,'teal','white',62,31)
    g.obj();g.line((1190,142-36),(1214,150-24),1.,'cream',4,150)
    for i,(x,y,r_,h) in enumerate(((0,92,24,30),(36,78,18,20),(1352,82,26,34),(1322,70,18,20),(806,84,15,12),(1000,80,13,10))): karang(x,y,r_,h,i,'metal')
    for i in range(50): kerangk(rs.uniform(10,W-10),rs.uniform(86,206),('pink','white','rose','cream','orange')[i%5])
    for x,y,c in((380,112,'orange'),(700,100,'maroon'),(1100,104,'pink')): bintangl(x,y,c,5)
    for i in range(60): g.obj(0);x=rs.uniform(0,W);y=rs.uniform(200,300);g.leaf(x,y,rs.uniform(0,6.3),5,.9,('oak','terra','walnut')[i%3],2.8+rs.uniform(-.5,.8),y+.2,0,False)
    lampuk((280,680,1080),196);MORE=MORE_+air(garis,0,W,-60,104,-2.,lambda x,y:298<=x<=342 and y>=-48)
# =============================================================== kilometre zero: four pillars, one great ring, the last cliff
if NAME=='kmnol':
    langitlaut();kapal(260,HZ+1.5,.7,'navy');kapal(1010,HZ+1.5,.5,'maroon')
    laut(-20,W+20,HZ,20,lambda x,y:y*1.1-80+0*x,PUTIH);g.obj(0);g.top(-20,W+20,16,SW1,.05,grass,False);g.top(-20,W+20,RD1,D+14,.05,grass,False)
    hutan(-20,190,150,18,11);hutan(1060,1290,160,18,12)
    for i in range(54): x=170+i*17;leaves(x,16-rs.uniform(2,12),15,9,17+i*.01,'leaf' if i%3 else 'sage',30,5,2,2.9+.3*(i%2),3000+i)
    def bintang8(X,Y,lx,lv,w,h,w3=None):
        r,t,e=conblock(X,Y,lx,lv,w,h);x=X/K-620;y=(Y/K-132)*1.9;q=np.hypot(x,y);a=np.arctan2(y,x);s=q<150+16*np.cos(a*8);c=(np.abs(q-118)<3)|(np.abs(q-150-16*np.cos(a*8))<3);r=np.where(c,R('gold'),np.where(s,R('terra'),r));return r,np.where(c,-.6,np.where(s,t-.1,t)),0
    lantai(200,1040,40,SW0+4,bintang8);lantai(-20,W+20,SW0+4,SW1+6,conblock);g.obj(0);g.top(-20,W+20,GT1,RD1,0,road2,False);g.obj(2);g.top(-20,W+20,GT1-3,GT1,2,kerb,False);g.front(-20,W+20,0,2,GT1+.01,kerb,False)
    for a,b in((204,470),(770,1036)):
        g.obj()
        for x in np.arange(a,b,30): g.cube(x-1.6,42,0,3.2,3.2,34,('white',.3),('white',.8))
        for z in(12,22,32): g.obj();g.cube(a,42,z,b-a,2.4,2.4,('maroon' if z==32 else 'white',.3),('white',.7))
        solid(a,b,40,46,34)
    # the monument on its octagonal steps
    xc,Yb=620,112
    for i,(rr,h) in enumerate(((128,7),(110,14),(92,21))):
        g.obj();P=lambda k:rr*(1 if k else .72);z0=h-7
        def atas(X,V): y=V+h-Yb;return (np.abs(y)<rr*.34)&(np.abs(X-xc)<rr-np.clip(np.abs(y)-rr*.14,0,99)*1.5),'white',4.5+.3*(vn(X*.06,V*.1,4)-.5)-.5*((X//22)%1<.03)
        g.paint(xc-rr,xc+rr,Yb-rr*.36-h,Yb+rr*.36-h,atas,Yb+rr*.34,n=(0,0,1)) if 0 else None
        X,V=np.meshgrid(np.arange(int((xc-rr)*K),int((xc+rr)*K)),np.arange(int((Yb-rr*.34)*K),int((Yb+rr*.34)*K)));x=X/K;y=V/K-Yb;mm=np.abs(x-xc)<rr-np.clip(np.abs(y)-rr*.14,0,99)*1.5;g.put(X[mm],V[mm]-int(h*K),h,(0,0,1),R(('paving','white','cream')[i]),(light(0,0,1)-.5+.3*(vn(x*.06,y*.1,4)-.5)-np.where((X%(24*K)<1)|(V%(12*K)<1),.7,0))[mm])
        bot=lambda u:Yb+rr*.34-np.clip(np.abs(u-xc)-(rr-rr*.20*1.5),0,99)/1.5;uu=np.arange(int((xc-rr)*K),int((xc+rr)*K));[g.put(uu,(bot(uu/K)*K).astype(int)-int(z0*K)-q-1,z0+q/K,(0,1,0),R('white'),light(0,1,0)+.1-.8*(q==int(7*K)-2)-.3*((uu%(18*K))<1),0) for q in range(int(7*K))]
    solid(xc-92,xc+92,Yb-32,Yb+32,21);MORE.append([xc-118,70,xc+118,150])
    def pilar(x,y,s,rn='white'):
        def f(X,V):
            z=y-V-21;k=z/150;c=x+s*(-30*(k-.1)**2*2+10*k);w=9-3.4*k;u=(X-c)/w;return (np.abs(u)<1)&(z>0)&(z<150),np.where(np.abs(np.mod(z,30)-15)<1.2,R('gold'),R(rn)),4.3-1.0*u+.25*(vn(X*.1,V*.1,3)-.5),0,(u*.6,.75,.1)
        g.obj();g.paint(x-50,x+50,y-176,y-20,f,y)
    pilar(xc-58,Yb-14,1);pilar(xc+58,Yb-14,-1)
    # ring, standing for the zero
    zc=112;g.obj();g.sdf((xc-64,xc+64,Yb-12,Yb+10,zc-64,zc+64),[(torus((xc,Yb,zc),52,8.5,1),lambda X,V,lx,lv,w,h,w3:(lambda a,rr:(np.where(np.abs(np.mod(a*9/pi,1)-.5)<.10,R('maroon'),np.where(np.abs(rr-52)<2.2,R('gold'),R('white'))),.35,0))(np.arctan2(w3[2]-zc,w3[0]-xc),np.hypot(w3[2]-zc,w3[0]-xc)),2.5)],110)
    pilar(xc-70,Yb+12,1);pilar(xc+70,Yb+12,-1)
    def rencong(x,y,z,s=1.,f=1):
        """the Acehnese dagger: curved hilt, slim blade"""
        def b(X,V): u=(X-x)*f/s;q=(y-z-V)/s;c=2.4*S(q*.07);w=np.clip((56-q)/12,.0,1)*4.2;return (q>0)&(q<56)&(np.abs(u-c)<w),'metal',5.1-.5*(u-c)
        g.obj();g.paint(x-12*s,x+12*s,y-z-58*s,y-z+1,b,y);g.obj();g.sdf((x-14*s,x+14*s,y-4,y+4,z-22*s,z+3*s),[(smin(2,cap((x,y,z),(x,y,z-11*s),3.*s,2.6*s),cap((x,y,z-11*s),(x+f*8*s,y,z-16*s),2.6*s,2.2*s)),('gold',.3),2)])
    rencong(xc,Yb+4,92,1.05);kubah(xc,Yb+2,172,17,'gold') if 0 else None
    def puncak(X,V): z=Yb-V;u=np.abs(X-xc);return (z>170)&(z<182)&(u<30-(z-170)*1.2),np.where(z>179,R('gold'),R('maroon')),4.2-.02*(X-xc)
    g.obj();g.paint(xc-32,xc+32,Yb-184,Yb-168,puncak,Yb+3);g.gr=SIGN;g.obj();letter('0',xc,187,Yb+4,46,'gold',6.2,'ink',.5);g.gr=0
    g.obj();g.cube(xc-64,Yb+32,0,128,8,34,('walnut',-.6),('gold',.3));g.gr=SIGN;letter('KILOMETER 0',xc,23,Yb+40.4,19,'yellow',6,None,.7);letter('INDONESIA',xc,9,Yb+40.4,12,'white',6,None,.5);g.gr=0;solid(xc-64,xc+64,Yb+30,Yb+41,34)
    for s in(-1,1): g.obj();g.cube(xc+s*150-9,Yb-2,0,18,14,30,tem('cream',.1) if 'tem' in globals() else ('cream',.1),('white',.5));pinto(xc+s*150,20,Yb+12.4,.7,'gold',3.6);g.gr=LAMPH;g.ball(xc+s*150,Yb-34,4.6,'glow',5.5,Yb+6,1);g.gr=0;solid(xc+s*150-9,xc+s*150+9,Yb-2,Yb+12,34)
    # certificate desk, souvenir stall, viewing benches, binoculars
    kedail(236,372,'SERTIFIKAT KM 0','cetak nama · stempel',88,'blue','maroon',31,(('white','cream','white','gold'),('blue','maroon','gold','teal')))
    kedail(884,1024,'OLEH-OLEH UJUNG','kaos · gantungan · kopi',88,'maroon','rumbia',32,(('white','black','maroon','navy'),('gold','pink','teal','orange')))
    for i,(c,t) in enumerate((('white','0 KM'),('black','SABANG'),('maroon','UJUNG'))): x=904+i*42;g.obj();g.paint(x-15,x+15,140-76,140-46,lambda X,V:(((np.abs(X-x)<9)&(V<140-47))|((np.abs(X-x)<14.5)&(V<140-66)),c,3.8+.3*S(V*.3)),140);letter(t,x,60,140.4,6.4,'yellow' if c!='white' else 'maroon',6 if c!='white' else 3)
    for x in(430,810): bench(x,66,54,'walnut')
    for x in(500,742): g.obj();g.sdf((x-14,x+14,48,70,0,52),[(cyl((x,58,0),3,34,1,.9),('metal',.1),1.5),(cyl((x,58,0),7,4,1,.9),('metal',-.2),1.5),(cap((x-10,61,40),(x+10,55,44),4.4),('teal',.4),2),(ell((x+11,55,44),(2,4,4)),('blue',1),2)]);solid(x-5,x+5,54,62,44)
    for i,(x,y,h,sd) in enumerate(((60,130,92,61),(150,118,80,62),(1110,124,88,63),(1196,136,96,64))): tree(x,y,h,50,38,'leaf' if i%2 else 'sage',sd,320)
    signpost(120,162,(('UJUNG BARAT',11),('‹ iboih · balohan',8.5)),86,'maroon') if 0 else signpost(1120,166,(('‹ UJUNG BARAT',11),('iboih · balohan',8.5)),86,'maroon')
    bendera=[(g.obj(),g.front(x-1.3,x+1.3,0,112,60,('white',.3)),g.obj(0),g.paint(x+1,x+32,60-110,60-90,lambda X,V:(np.abs(V+40-2*S((X-x)*.2))<9,np.where(V+40-2*S((X-x)*.2)<0,R('maroon'),R('white')),4.3+.5*S((X-x)*.2)),60.5)) for x in(396,840)]
    lampuk((208,392,848,1040),162);tong2(400,136,'leaf');tong2(858,136,'blue');rumput();[tuft(rs.uniform(-10,190) if i%2 else rs.uniform(1050,W),rs.uniform(60,158),8,rs.uniform(8,14),'leaf',7100+i) for i in range(50)]
# =============================================================== Sumur Tiga: white sand facing east, bungalows on stilts
if NAME=='tigas':
    langitlaut();pulau(-200,300,56,-59.6,41,.3);kapal(820,HZ+1.5,.6,'navy')
    garis=lambda x,y:(y-(40+10*S(x*.0052+.4)+4*S(x*.018)+2.5*(vn(x*.03,0*x,5)-.5)))*np.where(y<40,.6,1.)
    laut(-20,W+20,HZ,80,garis,PUTIH);g.obj(0);g.top(-20,W+20,80,D+14,0,lambda X,Y,lx,lv,w,h,w3=None:pasir(PUTIH,-1.2)(X,Y,lx,lv,w,h),False)
    lantai(-20,W+20,SW1-2,GT1-2,conblock);g.obj(0);g.top(-20,W+20,GT1,RD1,0,road2,False);g.obj(0);g.top(-20,W+20,RD1,D+14,.05,grass,False);g.obj(2);g.top(-20,W+20,GT1-3,GT1,2,kerb,False);g.front(-20,W+20,0,2,GT1+.01,kerb,False)
    for i,(x,y,r_,h) in enumerate(((20,64,30,42),(60,48,24,30),(100,34,18,20),(-6,86,24,30),(1750,60,30,40),(1716,44,22,26),(640,30,16,13),(672,24,12,9))): karang(x,y,r_,h,i,'metal' if i%3 else 'hitam')
    # the seafood kitchen: a long thatched hall open to the sea
    A,B=420,760
    for x in np.linspace(A,B,5): pillar(x,88,0,98,'oak',3)
    g.obj();g.front(A,B,0,36,88,lambda X,V,lx,lv,w,h,w3=None:(full(X,'oak'),-.5+.5*S(lx*.5)-np.where(lx%16==0,1.1,0),0));solid(A,B,82,88,36)
    for i,x in enumerate((470,552,634,716)): table(x,108) if i else None;stool(x-26,112,('maroon','teal')[i%2]) if i else None;stool(x+26,112,('teal','orange')[i%2]) if i else None
    g.obj();g.cube(426,96,0,74,20,30,('blue',.1),('white',.6))   # fish on ice
    for i,(c,l) in enumerate((('rose',15),('teal',13),('orange',14),('metal',16))): x=440+i*15;g.obj(0);g.sdf((x-9,x+9,98,112,30,38),[(ell((x,105,33),(6.4,3.4,2.4)),(c,.6),2),(cap((x+5,105,33),(x+9,103,34),1.2,2.4),(c,.3),1)])
    for x in np.linspace(A,B,5): pillar(x,128,0,96,'oak',3)
    rumbia(A-30,B+30,94,142,162,92,52,'oak',81);g.obj();g.cube(500,138,98,180,5,24,('teal',-.6),('teal',.4));g.gr=SIGN;letter('DAPUR LAUT',590,110,143.4,19,'yellow',6,None,.7);g.gr=BULB;[g.ball(A-20+i*(B-A+40)/17,143-91+1.8*abs(S(i*.9)),1.7,'glow',6,144,.9) for i in range(18)];g.gr=0
    solid(A,B,92,118,30);MORE_=[[A,84,B,132]]
    g.obj();g.cube(776,120,0,40,18,26,('black',.1),lambda X,Y,lx,lv,w,h,w3=None:(np.where(vn(X*.3,Y*.3,4)>.5,R('orange'),R('black')),np.where(vn(X*.3,Y*.3,4)>.5,1.1,-.5),np.where(vn(X*.3,Y*.3,4)>.5,.8,0)));solid(776,816,120,138,28);[(g.obj(3),g.line((782+i*11,132-28),(788+i*11,124-28),4.2,('terra','gold')[i%2],4.2,139)) for i in range(3)]
    # two bungalows on stilts with a deck toward the water
    def bungalow(x0,nm,c,sd):
        x1=x0+190;z=26
        for x in np.linspace(x0+6,x1-6,5): g.obj();g.cube(x-3,128,0,6,6,z,wood('walnut','z',.2))
        g.obj();g.cube(x0-8,74,z-4,206,60,4,wood('walnut','x',.1),papan('oak',-.4,11));solid(x0-8,x1+8,74,134,z);g.obj();g.front(x0,x1,z,z+74,110,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv<h*.34,R('oak'),R('cream')),np.where(lv<h*.34,-.3+.5*S(lv*.45)*.8-np.where(lv%14<1,1.3,0),.1+.3*(vn(X*.04,V*.05,3)-.5)),0),False);solid(x0,x1,80,110,z+74,z)
        g.obj();g.front(x0+78,x0+112,z,z+58,110.6,wood(c,'z',.1));g.ball(x0+106,110-z-28,1.8,'gold',5,112);wind(x0+14,x0+58,z+20,z+54,110,'white',c);wind(x0+132,x0+176,z+20,z+54,110,'white',c)
        for a in(x0-4,x0+62,x0+126,x1+4): pillar(a,130,z,z+72,'oak',2.6)
        for a,b in((x0-6,x0+74),(x0+116,x1+6)):
            [ (g.obj(),g.cube(u,131,z,2.4,2.4,20,wood('walnut','z',.3))) for u in np.arange(a,b,13)];g.obj();g.cube(a,130,z+19,b-a,4,3,wood('oak','x',.3),wood('oak','x',.7))
        for i in range(4): g.obj();g.cube(x0+76,134+i*6,0,38,6,z-6*(i+1)+4,wood('oak','x',0),wood('oak','x',.6))
        solid(x0+74,x0+116,132,156,16);rumbia(x0-24,x1+24,z+68,142,z+132,92,40,'oak',sd);g.obj();g.cube(x0+62,137,z+66,66,4,14,('walnut',-.4),('oak',.5));g.gr=SIGN;letter(nm,x0+95,z+73,141.4,10,'yellow',6,None,.6);g.gr=LAMPH;g.ball(x0+70,131-z-58,3.,'glow',5.4,134,1);g.ball(x0+122,131-z-58,3.,'glow',5.4,134,1);g.gr=0
        return [[x0-8,76,x1+8,136],[x0+72,134,x0+118,154]]
    MORE_+=bungalow(930,'OMBAK 1','teal',91);MORE_+=bungalow(1220,'OMBAK 2','maroon',92)
    huruf('SUMUR TIGA',130,138,42,('white','teal','orange','gold'));signpost(880,166,(('BUNGALOW  ›',11),('‹ dapur laut',9)),86,'teal')
    def sumurw(x,y): g.obj();g.sdf((x-18,x+18,y-14,y+14,0,24),[(sub(cyl((x,y,0),15,20,1.4,.8),cyl((x,y,8),11,20,.6,.8)),lambda X,V,lx,lv,w,h,w3:(np.where(vn(w3[0]*.3,w3[2]*.4,4)>.6,R('leaf'),R('metal')),.1+.8*(vn(w3[0]*.4,w3[2]*.5,7)-.5),0),1.5)]);solid(x-15,x+15,y-11,y+11,20)
    sumurw(330,106);[g.obj() or g.cube(330+u,104,0,3,3,58,wood('walnut','z',.2)) for u in(-18,15)];g.obj();g.cube(310,103,56,40,4,4,wood('oak','x',.3),('oak',.6));g.line((330,106-58),(330,106-30),.9,'cream',4,107)
    for i,(x,y,h,l) in enumerate(((240,82,124,18),(390,78,130,-16),(846,74,134,16),(1172,70,126,-12),(1490,80,136,18),(1566,92,118,-14),(1640,76,128,10),(180,96,104,-10))): palm(x,y,h,l,i+2,1.12)
    for x,c,d in((1500,'teal','white'),(1590,'maroon','white')): payungp(x,118,c,d,62,31);tikar(x-30,132,62,24,c,d)
    g.obj();g.line((1494,80-34),(1516,92-26),1.,'cream',4,92);g.line((1560,92-36),(1540,92-26),1.,'cream',4,92);g.obj();g.paint(1514,1542,60,90,lambda X,V:((lambda u,s0:(np.abs(u)<1)&(V>s0-1)&(V<s0+8*np.sqrt(np.clip(1-u*u,0,1))+1.5))((X-1528)/15,66+9*(1-((X-1528)/15)**2)),np.where((X//5).astype(int)%2==0,R('teal'),R('white')),4+.3*S(V)),93)
    for i in range(60): kerangk(rs.uniform(10,W-10),rs.uniform(66,186),('pink','white','rose','cream','orange')[i%5])
    for x,y,c in((210,78,'orange'),(880,76,'maroon'),(1440,80,'pink')): bintangl(x,y,c,5)
    lampuk((100,384,772,1180,1450),170);tong2(820,168,'leaf');tong2(1420,160,'blue');rumput();MORE=MORE_+air(garis,0,W,-60,80)
# =============================================================== under water, Rubiah's sea garden
if NAME=='karang':
    HZ=-OY;KARANG_=True;g.gr=9
    g.obj(0);g.paint(-20,W+20,-OY,62,lambda X,V:(V<1e9,'laut',5.6-(V+OY)/110.+.3*(vn(X*.008,V*.02,3)-.5)+.2*(vn(X*.03,V*.05,4)-.5),0,(0,1,0)),58.1)
    for lay,(b,a,sc,t0) in enumerate(((66,70,.006,3.6),(34,64,.010,3.0),(6,56,.014,2.4))):
        g.obj(0);g.paint(-20,W+20,-OY,62,lambda X,V:(60-V<b+a*((vn(X*sc+7*lay,0*X,40+lay)-.3)+.35*(vn(X*sc*5,0*X,50+lay)-.5))+5*(vn(X*.2,0*X,lay)-.5),'laut' if lay<2 else 'navy',t0+1.1*(vn(X*.06,V*.08,60+lay)-.5)+.7*(vn(X*.3,V*.3,70+lay)-.5)+.006*(60-V),0,(0,.9,.3)),58.2+lay*.1)
    g.gr=0;lantai(-20,W+20,58,D+14,lambda X,Y,lx,lv,w,h,w3=None:(lambda q:(q[0],q[1]-.5+.5*S(Y/K*.5+3*vn(X/K*.03,Y/K*.05,8)+X/K*.02),0))(pasir(PUTIH,-1.1)(X,Y,lx,lv,w,h)))
    def meja(x,y,r,z,rn,sd): g.obj();g.sdf((x-r-3,x+r+3,y-r*.7,y+r*.7,0,z+8),[(cap((x,y,0),(x,y,z),5,7),(rn,-.8),.5),(disp(ell((x,y,z),(r,r*.58,4.4)),lambda P:1.6*(vn(P[0]*.3+sd,P[1]*.4,sd)-.5),.7),lambda X,V,lx,lv,w,h,w3:(np.full(np.shape(w3[0]),R(rn)),.3+1.1*(h2((w3[0]*1.6).astype(int),(w3[1]*1.6).astype(int),sd)-.5),0),1)]);solid(x-r*.7,x+r*.7,y-r*.35,y+r*.35,z+4)
    def otak(x,y,r,rn,sd): g.obj();g.sdf((x-r-2,x+r+2,y-r,y+r,-2,r*1.5),[(ell((x,y,r*.12),(r,r*.72,r*.72)),lambda X,V,lx,lv,w,h,w3:(np.full(np.shape(w3[0]),R(rn)),.1+1.2*S(w3[0]*1.1+5*vn(w3[0]*.16,w3[2]*.16+w3[1]*.1,sd)+w3[2]*.7)*.7,0),1.5)]);solid(x-r*.85,x+r*.85,y-r*.5,y+r*.5,r)
    def tanduk(x,y,h,rn,sd,n=14):
        r_=np.random.RandomState(sd);g.obj(3)
        def cb(a,b,an,l,w,d):
            c=a+np.cos(an)*l;e=b-np.sin(an)*l;g.line((a,b),(c,e),w,rn,3.+.5*d+r_.uniform(-.3,.3),y+d*.2);g.ball(c,e,w*.62,rn,4.8,y+d*.2+.1)
            if d<3: [cb(c,e,an+r_.uniform(-.75,.75),l*r_.uniform(.6,.85),w*.78,d+1) for _ in range(2+(d==0))]
        for i in range(n): cb(x+r_.uniform(-h*.35,h*.35),y+r_.uniform(-3,2),pi/2+r_.uniform(-.9,.9),h*r_.uniform(.26,.42),3.6,0)
        solid(x-h*.4,x+h*.4,y-4,y+3,h*.6)
    def kipasl(x,y,h,rn,sd):
        r_=np.random.RandomState(sd);g.obj(3);g.line((x,y),(x,y-h*.3),3,rn,2.6,y)
        def cb(a,b,an,l,w,d):
            c=a+np.cos(an)*l;e=b-np.sin(an)*l;g.line((a,b),(c,e),w,rn,3.3+.25*d,y+.1*d)
            if d<5: [cb(c,e,an+s*r_.uniform(.22,.42),l*.84,w*.8,d+1) for s in(-1,1)]
        cb(x,y-h*.25,pi/2,h*.24,2.6,0)
    def anemon(x,y,r,rn,sd):
        r_=np.random.RandomState(sd);g.obj();g.sdf((x-r,x+r,y-r*.6,y+r*.6,0,r),[(ell((x,y,r*.3),(r*.8,r*.5,r*.5)),('rose',-.3),1)]);g.obj(3)
        for i in range(70): a=r_.uniform(0,2*pi);q=np.sqrt(r_.uniform(0,1));g.leaf(x+np.cos(a)*q*r*.9,y-r*.6+np.sin(a)*q*r*.34,-pi/2+np.cos(a)*q*1.1+r_.uniform(-.2,.2),r*r_.uniform(.5,.85),1.5,rn,3.6+r_.uniform(-.6,1.),y+2+np.sin(a)*q,r_.uniform(-.5,.5),False)
        solid(x-r*.7,x+r*.7,y-r*.3,y+r*.3,r*.8)
    def lamunk(x,y,n,h,sd,rn='leaf'): r_=np.random.RandomState(sd);g.obj(3);[g.leaf(x+r_.uniform(-14,14),y+r_.uniform(-3,3),-pi/2+r_.uniform(-.25,.25),h*r_.uniform(.6,1.1),1.4,rn,2.9+r_.uniform(-.6,1),y+3,r_.uniform(-.5,.5),False) for _ in range(n)]
    def pipa(x,y,rn,sd): r_=np.random.RandomState(sd);g.obj();g.sdf((x-22,x+22,y-10,y+10,0,52),[(sub(cap((x+u,y+v,0),(x+u*1.5,y+v,h),4.4,5.4),cap((x+u*1.5,y+v,h-6),(x+u*1.6,y+v,h+8),3.2)),(rn,.2+.1*i),1.5) for i,(u,v,h) in enumerate(((-9,0,30),(0,-3,42),(9,1,26),(3,5,18)))]);solid(x-12,x+12,y-5,y+6,30)
    def gugus(x,y,r_,h,sd):
        q=np.random.RandomState(sd)
        for k in range(6): a=(k-2.5)/2.5;u=1-abs(a)*.55;karang(x+a*r_*1.15+q.uniform(-6,6),y-6+q.uniform(-5,12)+(1-u)*10,r_*q.uniform(.42,.6)*(.6+.4*u),h*u*q.uniform(.62,1.)*(1. if k not in(0,5) else .7),sd+k,('metal','paving','hitam')[(k+sd)%3])
        for k in range(5): a=q.uniform(-1,1);tanduk(x+a*r_*1.1,y+14+q.uniform(0,5),q.uniform(15,26),('orange','pink','gold','lilac')[(k+sd)%4],sd*7+k,6)
    for i,(x,y,r_,h) in enumerate(((80,80,66,126),(700,66,58,70),(1370,80,76,136),(470,66,40,50),(1010,64,44,54))): gugus(x,y,r_,h,11+i*13)
    for i,(x,y,h,c) in enumerate(((120,112,44,'orange'),(236,92,36,'pink'),(560,96,46,'gold'),(742,104,40,'orange'),(846,80,34,'lilac'),(1060,98,44,'pink'),(1230,104,46,'gold'),(1340,128,36,'orange'),(400,86,32,'lilac'))): tanduk(x,y,h,c,100+i,11)
    for i,(x,y,r_,z,c) in enumerate(((300,118,40,26,'sage'),(640,128,44,30,'teal'),(960,110,40,24,'sand'),(1170,134,42,30,'rose'),(520,146,28,16,'sage'))): meja(x,y,r_,z,c,i)
    for i,(x,y,r_,c) in enumerate(((190,148,20,'gold'),(440,120,24,'rose'),(790,140,22,'sage'),(1100,152,18,'gold'),(1300,160,24,'teal'),(60,176,22,'lilac'),(1440,170,20,'rose'))): otak(x,y,r_,c,i)
    for i,(x,y,h,c) in enumerate(((270,84,66,'maroon'),(900,86,78,'lilac'),(1130,84,64,'orange'),(620,78,60,'pink'),(30,98,70,'maroon'))): kipasl(x,y,h,c,200+i)
    anemon(360,160,19,'neon',1);anemon(880,164,21,'gold',2);pipa(700,150,'lilac',3);pipa(1020,160,'gold',4);pipa(240,176,'orange',5)
    for i in range(24): lamunk(rs.uniform(0,W),rs.uniform(226,340),16,rs.uniform(13,26),300+i,('leaf','sage')[i%2])
    for i,(x,y,r_,h) in enumerate(((140,300,26,20),(560,330,34,24),(980,318,28,20),(1340,306,34,26),(340,344,30,22),(800,346,26,18),(1180,346,30,24))): karang(x,y,r_,h,60+i,'metal');tanduk(x+r_*.5,y+3,22,('pink','orange','gold','lilac')[i%4],400+i,6)
    for x,y,c in((420,196,'orange'),(760,210,'maroon'),(1210,206,'blue'),(100,226,'pink'),(1060,250,'orange')): bintangl(x,y,c,7)
    for i in range(50): kerangk(rs.uniform(10,W-10),rs.uniform(150,330),('pink','white','rose','cream')[i%4])
    # a sunk fishing boat and a little jar nobody remembers
    x,y=1120,232;g.obj();g.paint(x-90,x+90,y-44,y+6,lambda X,V:(lambda u,z:((np.abs(u)<1)&(z<26+12*np.abs(u)**2.2-4*(vn(X*.2,0*X,4)>.6))&(z>-2+14*np.abs(u)**4),np.where(vn(X*.07,V*.1,5)>.62,R('leaf'),np.where(z>20,R('teal'),R('walnut'))),2.9+.6*S(z*1.4)+.6*(vn(X*.2,V*.4,3)-.5)-1.3*((X//16).astype(int)%3==1)*(z>6)*(z<14)*(vn(X*.1,V*.1,9)>.5)))((X-x)/84,y+4-V+.10*(X-x)),y+5,n=(0,.95,.25));solid(x-76,x+76,y-5,y+4,30);tanduk(x-40,y+6,20,'pink',500,6);letter('ANEUK LAOT 1',x+8,13,y+5.4,8,'cream',4.4,'ink')
    g.obj();g.sdf((632,668,186,206,0,34),[(smin(3,ell((650,196,11),(11,9,11)),cyl((650,196,18),4.6,9,1,.85)),lambda X,V,lx,lv,w,h,w3:(np.where(vn(w3[0]*.2,w3[2]*.2,4)>.6,R('leaf'),R('terra')),.1,0),1.5),(torus((650,196,27),5,1.4,2),('terra',.3),1)]);solid(640,660,190,202,24)
    MORE=[]
if __name__=='__main__':
    from PIL import Image
    g.outline();c,a=g.color();c[~a]=(18,10,22);c[g.sp==10]=(120,170,225);m=(g.sp==6);c[m]=(c[m]*.5+np.array([20,110,140])*.5).astype(np.uint8);Image.fromarray(c).save('../out/v_'+NAME+'.png' if 0 else 'out/v_'+NAME+'.png')
