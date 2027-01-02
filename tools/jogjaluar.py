"""Yogyakarta, place by place: python3 jogjaluar.py NAME | python3 bake_map.py jogjaluar NAME.  jogja (Malioboro) tuguj angkrg alkid tamansr paris — adaptations, not surveys"""
import sys,numpy as np
_n=sys.argv[2] if len(sys.argv)>2 else sys.argv[1]
_b=open('bandaluar.py').read();_h=_b[_b.index('import sys'):_b.index('# =============================================================== Malikussaleh, the front')]
_i=_h.index('W,D=dict(');_h=_h[:_i]+"W,D=dict(jogja=(1720,340),tuguj=(1120,340),angkrg=(1000,340),alkid=(1560,340),tamansr=(1240,340),paris=(1640,340))[NAME]"+_h[_h.index(';OX,OY'):]
_i=_h.index("%dict(lsw=(420,810)");_h=_h[:_i]+"%dict(jogja=(300,1180),tuguj=(300,820),angkrg=(540,880),alkid=(500,1080),tamansr=(300,800),paris=(300,800))[NAME]"+_h[_h.index("[NAME])",_i)+6:]
exec(_h.replace('+.5*(z>hh*.66)','+.5*np.clip((z/hh-.5)*4,0,1)'));exec(_b[_b.index('def kawung'):_b.index("if NAME=='jogja':")])
_t=_b[_b.index('    def tugu(x,y):'):_b.index('    tugu(150,112)')];exec('\n'.join(l[4:] for l in _t.split('\n')))
_L,HZ=langit,-112;exec(open('_lautfn.py').read());langitlaut,langit,jejak_=langit,_L,None
JW='font/javanese.woff2'
aksara=lambda s,x,z,Y,px,rn,tt=5.6,sh='ink',em=0:letter(s,x,z,Y,px,rn,tt,sh,em,font=JW)
# ------------------------------------------------------------------ helpers shared by the whole city
def rumahjauh(x0,x1,sd=1,hi=(40,58)):
    """tiled roofs behind the street"""
    r_=np.random.RandomState(sd);x=x0
    while x<x1:
        w=r_.uniform(44,68);h=r_.uniform(*hi);c=('cream','white','sand','mint','cream')[r_.randint(5)];i=int(x);g.gr=9;g.obj(0);g.front(x,x+w,0,h,-40+.001*x,lambda X,V,lx,lv,ww,hh,w3=None:(np.where((lx%26>7)&(lx%26<17)&(lv%40>14)&(lv%40<30),R('walnut'),R(c)),-.8,0),False);rooftile(x-7,x+w+7,h,-38,h+22,-44,16,16,'terra',i);g.gr=0;x+=w+r_.uniform(8,34)
def tegelkunci(a='terra',b='sand',s=26,d=-.55):
    """old cement tiles"""
    def f(X,Y,lx,lv,w,h,w3=None):
        u=np.mod(X,s)-s/2;v=np.mod(Y*1.25,s)-s/2;q=np.abs(u)+np.abs(v);i=X//s;j=(Y*1.25)//s;m=(q<s*.32);e=(np.abs(u)>s/2-1.1)|(np.abs(v)>s/2-1.1);r=np.where(m,R(b),R(a));t=d+.35*(h2(i,j,4)-.5)+.5*(vn(X*.02,Y*.03,5)-.5)+.25*(h2(X,Y,6)-.5)-np.where(e,.8,0)+np.where(m,.15,0);return r,t,0
    return f
def lantai(x0,x1,y0,y1,f): g.obj(0);g.top(x0,x1,y0,y1,.14,f,False)
def lampujogja(xs,y=None):
    """the old green street lamp with a crown and two lanterns"""
    for x in xs:
        yy=y or SW1-10;g.obj();g.sdf((x-20,x+20,yy-5,yy+14,0,122),[(cap((x,yy,0),(x,yy,104),2.2,1.5),('leaf',-1.2),1.5),(cyl((x,yy,0),5,12,1.4,.9,3),('leaf',-1.),1.5),(cyl((x,yy,40),2.8,3,1,.9),('gold',.2),1.5),(cap((x-13,yy+2,98),(x+13,yy+2,98),1.2),('leaf',-1.),1.5),(ell((x,yy,106),(2.6,2.4,3)),('gold',.3),2)]);g.gr=LAMPH
        for s in(-13,13): g.obj();g.sdf((x+s-6,x+s+6,yy-3,yy+8,84,100),[(cyl((x+s,yy+2,87),3,9,1,.9,4.4),('glow',.8,1.),1.5),(cyl((x+s,yy+2,96),4.8,2.4,.8,.9,2.6),('leaf',-1.),2)])
        g.gr=0;solid(x-2,x+2,yy-2,yy+2,112)
def jendelaj(xc,w,z0,z1,daun='leaf',Y=None,lengkung=True):
    """tall colonial window: arched light above, louvred shutters folded back"""
    Y=F if Y is None else Y;g.obj();g.front(xc-w/2-3,xc+w/2+3,z0-3,z1+3,Y+.6,('white',.35));g.gr=WIN_;g.obj(2);g.front(xc-w/2,xc+w/2,z0,z1,Y+.9,lambda X,V,lx,lv,ww,h,w3=None:(np.where((np.abs(lx-ww/2)<1)|(np.abs(np.mod(lv,h/3))<1.2),R('white'),np.where((lx<ww*.2)|(lx>ww*.8),R('gold'),R('blue'))),np.where((np.abs(lx-ww/2)<1)|(np.abs(np.mod(lv,h/3))<1.2),.4,-.7+1.1*lv/h),.5),False);g.gr=0
    if lengkung:
        r=w/2+3;g.obj();g.paint(xc-r,xc+r,Y-z1-3-r*.62,Y-z1-2,lambda X,V:(np.hypot((X-xc)/r,(V-Y+z1+3)/(r*.6))<1,np.where(np.hypot((X-xc)/(r-3),(V-Y+z1+3)/(r*.6-2.4))<1,np.where(np.abs(np.mod(np.arctan2(X-xc,-(V-Y+z1+3))*6+.5,1)-.5)>.42,R('white'),R('gold')),R('white')),np.where(np.hypot((X-xc)/(r-3),(V-Y+z1+3)/(r*.6-2.4))<1,3.2,4.9),0,(0,1,0)),Y+1)
    for s in(-1,1):
        a=xc+s*(w/2+3)+(0 if s>0 else -w*.46);g.obj();g.front(a,a+w*.46,z0-1,z1+1,Y+1.2,lambda X,V,lx,lv,ww,h,w3=None:(full(X,daun),np.where((lx<2)|(lx>ww-3)|(lv<2)|(lv>h-3)|(np.abs(lv-h*.5)<1.5),.1,-.7+.9*((lv%4)/4)),0))
def indis(x0,x1,H=118,rn='white',tr='cream',daun='leaf',lantai2=True,n=5,lewati=(),muka='gerbang',d=.15):
    """Dutch-Indies facade: pilasters, cornices, arched windows on two floors"""
    w=x1-x0;body(x0,x1,H,plaster(rn,tr,14,d,-.1));xs=[x0+w*(i+.5)/n for i in range(n)]
    for i in range(n+1): x=x0+w*i/n;x=min(max(x,x0+3),x1-3);g.obj();g.cube(x-3.4,F,0,6.8,3.4,H,(rn,.25),(rn,.5));g.obj();g.cube(x-5,F,0,10,4.6,8,(tr,.2),(tr,.5));g.cube(x-4.6,F,H-9,9.2,4.4,5,(tr,.2),(tr,.5))
    for i,x in enumerate(xs):
        if i in lewati: continue
        jendelaj(x,17,18,50,daun)
    if lantai2:
        g.obj();g.cube(x0-2,F,62,w+4,5,4,(tr,.1),(tr,.5))
        for x in xs: jendelaj(x,16,74,102,daun)
    g.obj();g.cube(x0-5,F-3,H-3,w+10,10,5,(tr,.2),(tr,.6));g.obj();g.cube(x0-2,F-3,H+2,w+4,6,9,(rn,.1),(rn,.5));[g.front(x0+6+i*9,x0+11+i*9,H+4,H+9,F+3.2,(tr,-.5),False) for i in range(int((w-10)/9))];solid(x0-4,x1+4,F-3,F+6,H+11)
def gevel(xc,w,z0,h,Y,rn='white',tr='cream',st=4):
    """stepped gable"""
    for i in range(st): ww=w*(1-i/(st+.6));hh=h/st;g.obj();g.cube(xc-ww/2,Y-3,z0+i*hh,ww,5,hh,(rn,.2),(tr,.5));g.cube(xc-ww/2-1.4,Y-3,z0+(i+1)*hh-1.6,ww+2.8,6,1.8,(tr,.2),(tr,.6))
    solid(xc-w/2,xc+w/2,Y-3,Y+3,z0+h*.7)
def tembok(x0,x1,c='white',cap_='terra',h=30,Y=F-10):
    g.obj(2);g.front(x0,x1,0,h,Y,plaster(c,c,8,-.2,-.5),False);g.obj();g.cube(x0-2,Y-5,h,x1-x0+4,9,4,(cap_,.0),(cap_,.4));solid(x0,x1,Y-6,Y,h)
    for x in np.arange(x0+20,x1-10,38): g.obj();g.paint(x-7,x+7,Y-h+6,Y-h+18,lambda X,V:((np.abs(X-x)+np.abs(V-Y+h-12)*1.1<6.4)&~(np.abs(X-x)+np.abs(V-Y+h-12)*1.1<3),cap_,3.4),Y+.3)
def saku(xs,y=None,sd=500):
    for i,x in enumerate(xs): planter(x,y or SW0+8,sd+i*7)
def becakparkir(x,y,f=1): becakj(x,y,f)
def umbul(x,y,h,c,c2='gold'):
    """tall festival banner that leans at the top"""
    g.obj();g.paint(x-3,x+30,y-h-10,y,lambda X,V:(np.abs(X-x-22*np.clip((y-V-h*.62)/(h*.38),0,1)**2)<1.2,'oak',4.),y);g.obj();g.paint(x-1,x+30,y-h-6,y-h*.28,lambda X,V:((X>x+1+22*np.clip((y-V-h*.62)/(h*.38),0,1)**2)&(X<x+10+16*np.clip((y-V-h*.62)/(h*.38),0,1)**1.5-2*np.abs(S(V*.25))),np.where(np.mod(V,14)<3,R(c2),R(c)),4.1+.5*S(V*.3)-.06*(X-x)),y+.3)
def orangduduk(): pass
# =============================================================== Malioboro
if NAME=='jogja':
    langit(False,((1120,158,520,1),));pohon(lambda x:False,(40,60));rumahjauh(20,W,7)
    plaza(-20,W+20,F-6,SW0,'terra',-.5);jalan()
    # -- the hotel: an old white house two floors high, a porch for the cars
    H0,H1=34,330;Hc=182;lantai(H0-8,H1+8,F,SW0-34,tegelkunci('sand','terra',28,-.45));indis(H0,H1,126,'white','sand','teal',True,5,(2,))
    rooftile(H0-16,H1+16,136,F+4,178,F-34,60,60,'terra',41);gevel(Hc,74,126,44,F+5,'white','sand',4);g.obj(3);g.ball(Hc,F+5-172,3,'gold',5,F+9)
    g.gr=WIN_;g.obj(0);g.front(Hc-26,Hc+26,4,54,F+.8,back('gold',-.6,.6,26),False);g.gr=0;glazing(Hc-26,Hc,4,54,F+1.6,2,'walnut');glazing(Hc,Hc+26,4,54,F+1.6,2,'walnut')
    for x in(Hc-58,Hc+58): pillar(x,F+44,0,66,'white',4.2);g.obj();g.cube(x-7,F+37,0,14,14,7,('sand',.1),('sand',.5))
    g.obj();g.cube(Hc-70,F+4,66,140,46,7,('white',.1),lambda X,Y,lx,lv,w,h,w3=None:(full(X,'white'),.3-.3*lv/h-.5*((lx<3)|(lx>w-4)),0));solid(Hc-70,Hc+70,F+4,F+50,73,66);g.obj();g.cube(Hc-68,F+47,71,136,4,19,('teal',-.6),('gold',.4));g.gr=SIGN;letter('GRIYA PULANG',Hc,82.5,F+51.4,14.5,'yellow',6,None,.8);letter('hotel',Hc,74.5,F+51.4,7,'white',6,None,.6);g.gr=0
    lantai(Hc-40,Hc+40,F+4,F+92,lambda X,Y,lx,lv,w,h,w3=None:(np.where((lx<4)|(lx>w-5),R('gold'),R('maroon')),-.5+.3*S(lx*.9)*.4,0))
    for x in(Hc-44,Hc+44): plantpot(x,F+56,'terra','band',int(x),9) if 0 else pot(x,F+56,0,9,13,'terra','band');shrub(x,F+57,12,15,'leaf',int(x),60,('white',9,2.2,'yellow'),4,10)
    for x in(H0+30,H1-30): bench(x,F+30,42,'walnut');lanternh(x,F+24,70,'orange',.8,86)
    wallamp(Hc-36,58,F+4);wallamp(Hc+36,58,F+4)
    tree(352,44,96,40,36,'leaf',91,260)
    tembok(330,376);tembok(794,900);tembok(1080,1330)
    # -- shops
    ruko(376,516,'cream','walnut','BATIK SEKAR','yellow','walnut',1,17,'oak',('yellow','white'),None,'tulis · cap · kain · kemeja')
    for i,(c,d) in enumerate((('walnut','gold'),('navy','cream'),('maroon','gold'),('teal','cream'),('black','oak'))): x=388+i*25;g.obj();g.front(x-10,x+10,16,66,F+6+.1*i,kawung(c,d,15,.1));g.obj();g.front(x-10,x+10,65,67.5,F+6.6+.1*i,wood('oak','x',.4))
    ruko(524,654,'white','maroon','BAKPIA 27','yellow','maroon',2,21,'yellow',('white','yellow'),'tank','hangat · kacang hijau · keju')
    for i,z in enumerate((20,36,52)): g.obj();g.cube(536,F,z-2,106,4,1.8,wood('oak','x',.2));goods(538,640,z,F+4.1,12,131+i,('yellow','maroon','leaf','orange','gold'))
    g.obj();g.cube(538,F+3,3,70,9,15,('maroon',.1),('white',.5));[g.ball(546+i*9,F+10-20,3.4,'gold',4.6,F+12.4,sq=.8) for i in range(7)]
    ruko(662,794,'mint','white','OLEH-OLEH','white','teal',1,18,'cream',('mint','yellow'),'dish','blangkon · kaos · gantungan')
    for i,(x,c) in enumerate(((678,'white'),(704,'black'),(730,'maroon'),(756,'teal'),(778,'yellow'))):
        g.obj();g.paint(x-11,x+11,F+6-66,F+6-36,lambda X,V:((np.abs(X-x)<7)&(V<F+6-37)|((np.abs(X-x)<11-(V-F-6+66)*.1)&(V<F+6-56)),c,3.9-.4*(X>x)+.3*S((X-x)*.8)),F+6.2);letter('JOGJA',x,54,F+6.6,5.5,'white' if c not in('white','yellow') else 'maroon',5.8 if c not in('white','yellow') else 3)
        g.obj();g.sdf((x-8,x+8,F+2,F+14,6,22),[(ell((x,F+8,12),(6,4.6,5)),kawung('walnut','gold',7),2),(ell((x-4,F+5,11),(2.4,2,2)),('walnut',.4),2)]) if i<4 else None
    # -- the sign everyone photographs, with its name in Javanese script
    x=842;g.obj();g.front(x-2,x+2,0,104,F+66,('leaf',-.3));g.obj();g.cube(x-50,F+63,70,100,4,32,('leaf',-.9),('leaf',.3));g.front(x-48,x+48,72,100,F+67.1,('leaf',-.5),False);g.gr=SIGN;letter('Jl. MALIOBORO',x,80,F+67.4,12.5,'white',6.3,None,.6);aksara('ꦢꦭꦤ꧀ꦩꦭꦶꦪꦧꦫ',x,93,F+67.4,11,'white',6.2,None,.5);g.gr=0;g.ball(x,F+66-106,3,'gold',5,F+67);solid(x-2,x+2,F+64,F+68,104)
    # -- gudeg on the mats
    a,b=910,1060;lantai(a,b,F+24,F+74,lambda X,Y,lx,lv,w,h,w3=None:(np.where((lx//10+lv//10)%2==0,R('sand'),R('oak')),-.3+.4*((lx+lv)%4<1),0));body(a-14,b+14,84,plaster('sand','walnut',20,0,-.2));g.obj(0);g.front(a,b,26,76,F+.4,('maroon',-.7));letter('GUDEG YU NING',(a+b)/2,63,F+.8,14,'yellow',6);letter('lesehan · krecek · telur · areh',(a+b)/2,48,F+.8,8.5,'white',6);letter('buka sampai malam',(a+b)/2,36,F+.8,8,'gold',5)
    awning(a-16,b+16,86,104,F-2,F+46,'orange','blue',20)
    for x in(a-10,b+10): pillar(x,F+42,0,88,'oak',1.6)
    for x in(a+36,a+114):
        g.obj();g.sdf((x-27,x+27,F+40,F+66,0,16),[(box((x,F+53,10),(24,10,1.6),1),wood('walnut','x',.4),2)]+[(box((x+u,F+53+v,4),(1.6,1.6,5),.6),('walnut',0),1) for u in(-20,20) for v in(-7,7)]);solid(x-24,x+24,F+43,F+63,11)
        for u,c in((-12,'walnut'),(8,'maroon')): g.obj();g.sdf((x+u-7,x+u+7,F+47,F+60,11.4,18),[(cyl((x+u,F+53,11.6),5.4,1.2,.4,.8),('leaf',.2),2),(ell((x+u,F+53,13),(3.8,3,1.9)),(c,.5),2),(ell((x+u+2,F+54,13.6),(1.6,1.3,1.6)),('cream',.7),2)])
        cup(x+19,F+54,12)
    g.obj();g.cube(a+2,F+4,0,42,14,24,wood('oak','x',.1),('oak',.5));[kjar(a+10+i*13,F+11,24,5,9,c,'walnut') for i,c in enumerate(('walnut','terra','black'))]
    lanternh(a+20,F+40,76,'orange',.8,92);lanternh(b-20,F+40,76,'orange',.8,92)
    tree(1096,40,104,46,40,'leaf',98,300)
    # -- where the becak and the andong wait
    signpost(1204,66,(('BECAK · ANDONG',11),('keliling kota',9)),92,'leaf')
    becakj(1122,140,1);andong(1236,142)
    # -- Beringharjo: the gate of the old market
    P0,P1=1330,1690;Pc=1510;lantai(P0-6,P1+6,F,SW0-30,tegelkunci('sand','metal',30,-.4));indis(P0,P1,104,'cream','white','sage',False,7,(2,3,4),d=.2)
    for i in range(7):
        if i in(2,3,4): continue
        x=P0+(P1-P0)*(i+.5)/7;g.gr=WIN_;g.obj(2);g.front(x-14,x+14,74,90,F+.8,lambda X,V,lx,lv,w,h,w3=None:(np.where(np.abs(np.mod(lx,7)-3)<1,R('white'),R('gold')),-.3,.4),False);g.gr=0
    rooftile(P0-10,P1+10,112,F+4,140,F-30,40,40,'terra',77)
    g.obj();g.cube(Pc-78,F,0,156,14,120,plaster('cream','white',14,.35,0),('white',.5));solid(Pc-78,Pc+78,F,F+14,122)
    for s in(-1,1): g.obj();g.cube(Pc+s*70-9,F+6,0,18,13,134,('white',.15),('white',.5));g.obj();g.cube(Pc+s*70-11,F+5,134,22,16,4,('sand',.2),('sand',.6));g.obj(3);g.ball(Pc+s*70,F+14-142,5,'sand',4.4,F+20);g.obj();g.front(Pc+s*70-5,Pc+s*70+5,30,100,F+19.2,lambda X,V,lx,lv,w,h,w3=None:(np.where((np.abs(lx-w/2)+np.mod(lv,16)*.7-5.6<2.)&(np.mod(lv,16)<12),R('sage'),R('cream')),.1,0),False)
    gevel(Pc,124,120,42,F+13,'cream','white',4)
    def gerb(X,V): z=F+14-V;u=np.abs(X-Pc);return (u<48)&(z<46+18*np.sqrt(np.clip(1-(u/48)**2,0,1)))&(z>0)
    g.obj();g.paint(Pc-54,Pc+54,F+14-72,F+14,lambda X,V:((lambda z,u:(u<53)&(z<47+21*np.sqrt(np.clip(1-(u/53)**2,0,1)))&(z>0))(F+14-V,np.abs(X-Pc)),'white',4.7),F+14.2,n=(0,1,0));g.gr=WIN_;g.obj(2)
    def dalamp(X,V):
        z=F+14-V;u=(X-Pc)/48;k=.5+.5*np.clip(z/60,0,1);dp=np.abs(u);st=(dp>.34);c=np.floor(np.mod(X*.22+z*.02,5)).astype(int);r=np.where(z<9-6*dp,R('sand'),np.where(st&(z<44),np.choose(c,[R('maroon'),R('navy'),R('walnut'),R('teal'),R('gold')]),np.where(z>50,R('walnut'),R('gold'))));t=np.where(z<9-6*dp,3.,np.where(st&(z<44),2.9+.8*S(X*1.1)*.5-1.3*(np.mod(z,15)<1.5)-.8*(1-dp),np.where(z>50,2.,3.7-.9*(1-dp))));lp=np.hypot((np.mod(X-Pc+12,24)-12)/2.4,(z-48)/1.8)<1;return gerb(X,V),np.where(lp,R('glow'),r),np.where(lp,6.,t),np.where(lp,.95,.4),(0,1,0)
    g.paint(Pc-48,Pc+48,F+14-66,F+14,dalamp,F+14.5);g.gr=0
    g.obj();g.cube(Pc-66,F+15,74,132,4,32,('leaf',-.9),('gold',.4));g.obj(0);g.front(Pc-64,Pc+64,76,104,F+19.1,lambda X,V,lx,lv,w,h,w3=None:(np.where((lx<2)|(lx>w-3)|(lv<2)|(lv>h-3),R('gold'),R('leaf')),-.6+.3*lv/h+.6*((lx<2)|(lx>w-3)),0),False);g.gr=SIGN;letter('PASAR BERINGHARJO',Pc,83,F+19.5,12,'yellow',6.2,None,.7);aksara('ꦥꦱꦂꦧꦼꦫꦶꦁꦲꦂꦗ',Pc,96,F+19.5,13,'white',6.2,None,.6);g.gr=0
    step(Pc-50,Pc+50,F+14,4,8)
    # sellers outside the gate
    def jualan(x,c,d,items):
        g.obj();g.cube(x-26,F+40,0,52,16,18,wood('oak','x',.1),anyam_('oak',.4));solid(x-26,x+26,F+40,F+56,19);payungs(x,F+40,c,d);[it(x-18+i*12,F+50) for i,it in enumerate(items)]
    def anyam_(rn,d): return lambda X,Y,lx,lv,w,h,w3=None:(full(X,rn),d+.45*S(lx*.9)*(((lx//5)+(lv//5))%2==0)+.4*S(lv*.9)*(((lx//5)+(lv//5))%2==1),0)
    def payungs(x,y,c,d,h=74,r=36):
        g.obj();g.line((x,y),(x,y-h),2,'white',3.8,y);g.obj();g.paint(x-r,x+r,y-h-14,y-h+9,lambda X,V:((lambda u,k:(np.abs(u)<1)&(V>y-h-12*k)&(V<y-h+6*k-1.5*np.abs(S(u*pi*2.5))))((X-x)/r,np.sqrt(np.clip(1-((X-x)/r)**2,0,1))),np.where(np.floor((np.arcsin(np.clip((X-x)/r,-1,1))/pi+.5)*8).astype(int)%2==0,R(c),R(d)),3.7-.9*(X-x)/r+.06*(y-h-V)),y+18,n=(0,.5,.85));g.ball(x,y-h-13,1.6,'gold',4.8,y+19)
    kr=lambda rn,c:(lambda x,y:(g.obj(),g.sdf((x-7,x+7,y-6,y+6,18,30),[(cyl((x,y,18),6,4,1,.75),('oak',.3),1.5)]+[(ell((x+u,y+v,23),(2.4,2.2,2.2)),(c,.3),1) for u,v in((-3,0),(3,0),(0,2),(0,-2))])))
    jualan(1372,'maroon','yellow',(kr(0,'pink'),kr(0,'leaf'),kr(0,'white'),kr(0,'orange')));jualan(1650,'teal','white',(kr(0,'gold'),kr(0,'terra'),kr(0,'maroon'),kr(0,'orange')))
    for i,(x,c) in enumerate(((1318,'maroon'),(1704,'maroon'))): umbul(x,F+30,128,c)
    for x in(1428,1592): bench(x,142,40,'walnut');
    for x in(560,700): bench(x,142,44,'walnut')
    for x,i in((468,0),(870,1),(1300,2)): tong2(x,138,('leaf','yellow','blue')[i])
    lampujogja((60,304,500,640,800,1088,1290,1510,1676))
    saku((110,250,420,590,720,900,980,1040,1190,1370,1440,1580,1640));rumput()
# =============================================================== Tugu: a monument in the middle of everybody's road
if NAME=='tuguj':
    langit(False,((560,176,430,1),));pohon(lambda x:470<x<650,(34,52));rumahjauh(0,400,3);rumahjauh(700,W,5)
    plaza(-20,W+20,F-6,SW0,'paving',-.7)
    # the road that runs away to the mountain, and the round plaza where it meets this one
    T=560
    def jauh(X,V):
        z=np.clip((V+58)/(F+66),0,1);hw=12+118*z**1.25;u=(X-T)/hw;ln=(np.abs(u)<.03+.01*(1-z))&(np.mod(np.log(z+.06)*9,1)<.5);tr=(np.abs(u)>.97)&(np.abs(u)<1.12);return (np.abs(u)<1.12)&(V>-58),np.where(ln|tr,R('white'),R('road')),np.where(ln,4.3,np.where(tr,3.9,2.0+.6*(1-z)+.35*(vn(X*.2,V*.3,4)-.5))),0,(0,0,1)
    g.obj(0);g.paint(T-150,T+150,-58,-43,jauh,-43)
    for v in range(-43,F+12): g.paint(T-150,T+150,v,v+1,jauh,v+1.3,n=(0,0,1))
    for s in(-1,1):
        for i in range(7): k=(i/7)**.8;x=T+s*(24+128*(1-k));v=F-4-(F+56)*k;leaves(x+s*14*(1-k),v-46*(1-k)-5,24*(1-k)+4,18*(1-k)+3,-42+(7-i)*.1,'leaf' if i%2 else 'sage',int(40*(1-k)+12),6*(1-k)+2,2.2*(1-k)+.8,2.7,700+i+10*s);g.obj(3);g.line((x+s*12*(1-k),v),(x+s*12*(1-k),v-34*(1-k)-3),2.6*(1-k)+.6,'walnut',2.6,-42.2+(7-i)*.1)
    jalan()
    def bundar(X,Y,lx,lv,w,h,w3=None):
        x=X/K-T;y=(Y/K-118)*1.72;q=np.hypot(x,y);a=np.arctan2(y,x);rg=np.floor(q/15);st=(np.mod(a*(8+rg*4)/pi,1)<.05)|(np.mod(q,15)<1.1);r=np.where((rg%3)==1,R('terra'),np.where((rg%3)==2,R('sand'),R('metal')));return r,-.55+.5*(h2(np.floor(a*(8+rg*4)/pi),rg,3)-.5)+.3*(vn(X*.03,Y*.05,4)-.5)-.9*st+.2*(h2(X,Y,6)-.5),0
    g.obj(0);g.paint(T-168,T+168,118-97,SW1-9,lambda X,V:((np.hypot((X-T)/166,(V-118)/95)<1),*bundar(X*K,V*K,0,0,0,0)[:1],4.0+bundar(X*K,V*K,0,0,0,0)[1],0,(0,0,1)),0,True)
    tugu(T,112)
    for s in(-1,1): shrub(T+s*50,136,15,9,'leaf',90+s,60,('pink',12,2.3,'rose'),4,0);shrub(T+s*72,124,12,8,'leaf',95+s,50,('yellow',10,2.2,'gold'),4,0)
    for i in range(9): a=pi*(.12+.76*i/8);x=T+112*np.cos(a);y=118+62*np.sin(a);g.obj();g.sdf((x-4,x+4,y-4,y+4,0,20),[(cyl((x,y,0),2.6,14,1,.85),('black',.4),1.5),(ell((x,y,16),(3,2.8,3)),('gold',.3),1.5)]);solid(x-2,x+2,y-2,y+2,18)
    g.gr=LAMPH
    for s in(-1,1): g.obj();g.cube(T+s*44-4,140,0,8,5,5,('black',.2),('glow',.9,1.))
    g.gr=0
    tembok(-20,36);tembok(300,T-128,'cream','terra');tembok(T+128,824,'cream','terra');tembok(1014,W+20)
    # a small relief wall tells the story of the tower that fell
    x=742;g.obj();g.cube(x-46,F+34,0,92,8,46,('metal',.0),('metal',.5));g.obj(0);g.front(x-42,x+42,8,42,F+42.2,lambda X,V,lx,lv,w,h,w3=None:(np.where((np.abs(lx-w*.3)<5+3*(lv<h*.2))&(lv<h*.9)|(np.hypot(lx-w*.3,lv-h*.9)<6),R('gold'),np.where((np.abs(lx-w*.7)<8-4*(lv/h))&(lv<h*.72),R('gold'),np.where(lv<h*.22+4*S(lx*.1),R('walnut'),R('terra')))),.1+.5*lv/h-.4*((lx*3+lv*2)%23<2),0),False);letter('1755   →   1889',x,37,F+42.6,6.5,'white',6,'ink');solid(x-46,x+46,F+34,F+42,46)
    # -- left: the coffee corner in an old house with a round tower
    indis(40,296,118,'cream','white','teal',True,5,(2,));rooftile(28,310,128,F+3,166,F-32,54,54,'terra',23);gevel(168,64,118,38,F+5,'cream','white',3)
    g.gr=WIN_;g.obj(0);g.front(140,196,4,58,F+.8,back('gold',-.7,.55,26),False);g.gr=0;glazing(140,196,4,58,F+1.6,3,'walnut');awning(44,292,58,70,F,F+26,'teal','white',16);g.obj();g.cube(118,F+22,70,100,4,17,('teal',-.7),('gold',.3));g.gr=SIGN;letter('KOPI SUDUT',168,78.5,F+26.4,13,'yellow',6,None,.7);g.gr=0
    for x in(76,256): table(x,F+54);stool(x-26,F+58,'teal');stool(x+26,F+58,'maroon');cup(x-5,F+54,26) if 0 else None
    for x in(108,228): pot(x,F+34,0,8,12,'terra','band');shrub(x,F+35,11,14,'leaf',int(x),50,('white',7,2.1,'yellow'),4,9)
    # -- right: two little shops and a bank with a clock
    indis(826,1010,112,'white','sand','maroon',True,4,(1,2));rooftile(814,1022,122,F+3,152,F-30,46,46,'terra',29);g.obj();g.cube(886,F-2,112,64,8,46,('white',.2),('sand',.6));rooftile(880,956,158,F+10,182,F-10,26,26,'terra',31);solid(886,950,F-2,F+6,160);g.obj();g.paint(903,933,F+6.2-152,F+6.2-122,lambda X,V:(np.hypot(X-918,V-F-6+137)<14,np.where(np.hypot(X-918,V-F-6+137)>11.6,R('gold'),np.where((np.abs(X-918)<.9)&(V<F+6-137)&(V>F+6-147)|(np.abs(V-F-6+137)<.9)&(X>918)&(X<925),R('ink'),R('white'))),np.where(np.hypot(X-918,V-F-6+137)>11.6,4.4,np.where((np.abs(X-918)<.9)&(V<F+6-137)&(V>F+6-147)|(np.abs(V-F-6+137)<.9)&(X>918)&(X<925),1,5))),F+6.4)
    g.gr=WIN_;g.obj(0);g.front(880,956,4,56,F+.8,back('cream',-.9,.5,26),False);g.gr=0;glazing(880,956,4,56,F+1.6,4,'walnut');g.obj();g.cube(862,F+3,58,112,6,15,('maroon',-.3),('gold',.3));g.gr=SIGN;letter('TOKO BUKU TUA',918,65.5,F+9.4,12.5,'yellow',6,None,.7);g.gr=0
    for i,z in enumerate((6,)): crate(872,F+16,0,'oak');crate(962,F+16,0,'oak');[g.obj() or g.cube(864+k*4,F+12,9,3,8,7+(k%3),(('maroon','teal','gold','navy')[k%4],.2),('white',.3)) for k in range(4)];[g.obj() or g.cube(954+k*4,F+12,9,3,8,7+(k%3),(('leaf','orange','blue','maroon')[k%4],.2),('white',.3)) for k in range(4)]
    tree(1058,52,98,46,40,'leaf',55,300);tree(6,52,96,40,38,'leaf',56,280);tree(340,46,90,38,34,'leaf',57,260)
    becakj(1030,146,-1);bench(270,142,44,'walnut',0);bench(690,142,44,'walnut',0);tong2(396,136,'leaf');tong2(806,138,'yellow')
    # the angklung corner: a rack of bamboo tubes
    x=386;g.obj();g.cube(x-40,F+32,40,80,4,3,wood('walnut','x',.4));[pillar(x+s*38,F+34,0,44,'walnut',1.8) for s in(-1,1)]
    for i in range(9):
        u=x-34+i*8.5;h=26-i*1.5;g.obj()
        for k in(0,3.6): g.front(u+k-1.3,u+k+1.5,40-h+k*2,39,F+36.6+k*.1,lambda X,V,lx,lv,w,hh,w3=None:(full(X,'gold'),.2-.5*(lx/w)-.9*(np.mod(lv,16)<1.4),0))
        g.front(u-2.4,u+6,40-h-2,40-h+1,F+37.2,('oak',.3))
    solid(x-40,x+40,F+31,F+37,42)
    lampujogja((52,310,820,1000));saku((120,230,360,770,900,1080));rumput()
# =============================================================== the coffee with a burning coal in it, north of the railway station
if NAME=='angkrg':
    langit(False,((770,110,330,1),));pohon(lambda x:420<x<990,(40,60));rumahjauh(-10,420,11,(34,50))
    # the station on the far side of the rails
    S0,S1=470,960;g.gr=0;g.obj(2);g.front(S0,S1,0,62,-34,plaster('cream','white',12,-.1,-.3),False)
    for i in range(9): x=S0+27+i*54.5;jendelaj(x,18,12,38,'teal',-34)
    rooftile(S0-10,S1+10,62,-28,96,-44,40,40,'terra',81);rooftile(S0+170,S1-170,84,-30,126,-46,30,30,'terra',82);g.obj();g.cube((S0+S1)/2-58,-31,50,116,4,16,('blue',-.9),('white',.3));g.gr=SIGN;letter('STASIUN TUGU',(S0+S1)/2,58,-26.6,12,'white',6.2,None,.7);g.gr=0
    g.obj();g.cube(S0-20,-33,0,S1-S0+40,16,7,('metal',.1),('paving',.3))
    for x in np.arange(S0+30,S1,86): pillar(x,-20,0,50,'teal',1.6)
    # two tracks on gravel
    g.obj(0);g.top(-20,W+20,-16,F-8,.05,lambda X,Y,lx,lv,w,h,w3=None:(np.where(vn(X*.3,Y*.4,3)>.62,R('sand'),R('metal')),-1.2+1.3*(h2(X//2,Y//2,4)-.5)+.5*(vn(X*.05,Y*.08,6)-.5),0),False)
    for y0 in(-10,20):
        for x in np.arange(-16,W+20,11): g.obj(3);g.top(x,x+5.5,y0-2,y0+20,.5,wood('walnut','z',-.4),False)
        for y in(y0+2,y0+15): g.obj(3);g.front(-20,W+20,0,2.6,y,('metal',-.6),False);g.top(-20,W+20,y-2,y,2.6,('metal',1.1),False)
    # the station fence, painted by students
    def mural(X,V,lx,lv,w,h,w3=None):
        x=X/K;z=lv/K;k=z-9-5*S(x*.03)-3*S(x*.071+1);sun=np.hypot(np.mod(x,310)-210,z-21)<9;mt=z<8+18*np.clip(1-np.abs(np.mod(x,310)-120)/70,0,1);k2=z<6+2.5*S(x*.09);q=np.abs(np.mod(x+z*.4,24)-12)<1.1;r=np.where(k2,R('teal'),np.where(sun,R('orange'),np.where(mt,R('maroon'),np.where(q&(z>22),R('yellow'),R('navy')))));return r,np.where(k2,.2+.6*S(x*.4+z),np.where(sun,1.2,np.where(mt,.1-.03*z,.3*S(x*.05)-.2)))+.3*(vn(X*.05,V*.1,5)-.5),0
    plaza(-20,W+20,F-6,SW0,'paving',-.9);jalan();g.obj(2);g.front(-20,W+20,0,34,F-2,mural,False);g.obj();g.cube(-20,F-7,34,W+40,7,4,('white',-.2),('white',.3));solid(-20,W+20,F-8,F-2,38)
    letter('J O S S',150,19,F-1.6,26,'white',6.2,'ink');letter('JOGJA ISTIMEWA',500,19,F-1.6,17,'yellow',6,'ink')
    # Pak No's cart and his neighbour's
    def angkring(x,y,nm,c1,c2):
        g.obj();g.cube(x-40,y-12,20,80,24,13,wood('walnut','x',.1),wood('oak','x',.6));g.obj(0);g.front(x-38,x+38,21.5,31.5,y+12.05,(c1,-.4),False);letter(nm,x,26.5,y+12.4,9.5,'yellow',6,'ink')
        for a in(-30,30): g.obj();g.sdf((x+a-10,x+a+10,y+4,y+18,0,22),[(torus((x+a,y+12,10),8.6,1.5,1),'black',1),(ell((x+a,y+12,10),(2,1.6,2)),'metal',2)]+[(cap((x+a+np.cos(t)*7.6,y+12,10+np.sin(t)*7.6),(x+a-np.cos(t)*7.6,y+12,10-np.sin(t)*7.6),.5),'oak',1) for t in(0,pi/4,pi/2,3*pi/4)])
        for a in(-38,38): pillar(x+a,y-10,0,80,'walnut',1.5);pillar(x+a,y+11,33,80,'walnut',1.5)
        for i in range(7): g.obj(3);g.sdf((x-37+i*8,x-29+i*8,y-2,y+10,33,42),[(ell((x-33+i*8,y+3,35),(3.3,4.6,2)),(('leaf','oak','gold','leaf','maroon','oak','leaf')[i],.4),1.5),(ell((x-33+i*8,y+3,36.6),(1.2,3.4,.9)),('cream',.5),1)])
        for i in range(8): g.obj(3);g.line((x-34+i*3.4,y+10-34),(x-31+i*3.4,y+10-46-(i%3)),.8,'oak',4,y+12);g.ball(x-31+i*3.4,y+10-46-(i%3),1.5,('walnut','terra','gold')[i%3],3.9,y+12.1)
        for k,cc in enumerate((20,31)): kjar(x+cc,y-4,33,5.2,10,('metal','leaf')[k],'metal')
        g.obj();g.cube(x+15,y+2,33,20,8,2,('black',.2),('orange',.6));g.obj();g.sdf((x+17,x+35,y+1,y+12,35,50),[(ell((x+25,y+6,40),(6.5,5,5)),('metal',.2),2),(cap((x+31,y+6,41),(x+35.5,y+6,46),1.1),('metal',.3),1),(ell((x+25,y+6,45.5),(2,1.6,1.3)),('black',.3),1)])
        g.gr=LAMPH;g.ball(x-4,y+12-64,3.2,'glow',6,y+13,1.);g.gr=0;g.line((x-4,y+12-67),(x-4,y+12-78),.7,'ink',2,y+12.9)
        awning(x-50,x+50,76,92,y-16,y+18,c1,c2,18);solid(x-40,x+40,y-12,y+13,34)
    angkring(300,94,'ANGKRINGAN PAK NO','blue','orange');angkring(690,92,'KOPI JOSS LIK YEM','maroon','yellow')
    # a clay brazier full of coals beside each cart
    for x in(366,756):
        g.obj();g.sdf((x-13,x+13,100,122,0,24),[(sub(cyl((x,110,0),9,16,1,.85,11),cyl((x,110,11),8.4,8,1,.9)),('terra',.1),1.5),(sub(ell((x,119,6),(3,3,3)),ell((x,121,6),(2,3,2))),('ink',0),1)]);g.gr=LAMPH;rr=np.random.RandomState(x)
        for i in range(16): g.ball(x+rr.uniform(-7,7),110-15+rr.uniform(-3.4,3.4),rr.uniform(1.4,2.4),('orange','maroon','glow')[i%3],3.6+1.6*(i%3==2),118+i*.02,.9)
        g.gr=0;g.obj();g.sdf((x-8,x+10,104,116,18,32),[(ell((x,110,23),(6.4,5,4.6)),('black',.5),2),(cap((x+6,110,24),(x+10,110,29),1),('black',.6),1),(ell((x,110,28),(2,1.6,1)),('metal',.4),1)]);solid(x-9,x+9,103,117,18)
    # mats along the wall, each with a low table
    for x,c,d in((110,'maroon','gold'),(486,'teal','gold'),(860,'maroon','gold')):
        tikar(x,128,112,42,c,d);g.obj();g.cube(x-22,118,0,44,16,9,wood('walnut','x',.1),wood('oak','x',.7));solid(x-22,x+22,118,134,10);cup(x-10,126,10);cup(x+12,124,10);g.obj();g.sdf((x-5,x+7,120,130,9,14),[(cyl((x+1,125,9),5,1,.4,.8),('white',.5),1),(ell((x+1,125,11),(3,2.4,1.5)),('oak',.6),1)])
        g.gr=LAMPH;g.ball(x+19,134-13,1.6,'glow',6,135,1.);g.gr=0
    for x,c in((256,'blue'),(376,'maroon'),(620,'leaf'),(772,'orange')): stool(x,140,c)
    # strings of bulbs from pole to pole
    for x in(30,420,580,970): g.obj();g.front(x-1.5,x+1.5,0,112,F+8,('metal',-.1));solid(x-2,x+2,F+6,F+10,108)
    for a,b in((30,420),(580,970),(420,580)):
        P=[(a+(b-a)*t,F+8-110+16*np.sin(t*pi)) for t in np.linspace(0,1,25)]
        for p,q in zip(P[:-1],P[1:]): g.line(p,q,.7,'ink',2,F+9)
        g.gr=BULB;[g.ball(p[0],p[1]+2.6,1.9,('glow','orange','glow')[i%3],6,F+9.2,.95) for i,p in enumerate(P[1:-1:2])];g.gr=0
    signpost(930,F+22,(('STASIUN',12),('utara rel · kopi joss',8)),92,'navy');becakj(206,152,1);tong2(560,140,'leaf');tong2(942,140,'yellow')
    # a guitar leaning on a crate for whoever wants to sing
    crate(606,86,0,'oak');g.obj();g.sdf((562,586,66,80,0,52),[(ell((574,73,11),(8.6,2.6,9.5)),('oak',.6),1.5),(ell((574,73,23),(6.6,2.6,6.5)),('oak',.6),1.5),(ell((574,74.6,16),(2.6,1.4,2.6)),('ink',0),1),(cap((574,73,26),(576,71,46),1.3),('walnut',.4),1),(box((576,71,48),(2.2,1,3),.6),('walnut',.6),1)]);solid(566,582,66,76,20)
    lampujogja((60,350,660,900));saku((150,420,520,800),None,620);rumput()
# =============================================================== the southern square: two banyans and a hundred little lights
if NAME=='alkid':
    langit(True);pohon(lambda x:590<x<950,(44,66));rumahjauh(0,560,13,(30,44));rumahjauh(980,W,14,(30,44))
    def alun(X,Y,lx,lv,w,h,w3=None):
        x=X/K;y=Y/K;q=vn(x*.016,y*.03,41)+.35*vn(x*.07,y*.12,42);p=np.exp(-((x-770)/80)**2)*.5+.45*np.exp(-((y-136)/16)**2);s=q+p>.86;r0,t0,_=grass(X,Y,lx,lv,w,h);r1,t1,_=pasir('sand',-.9)(X,Y,lx,lv,w,h);return np.where(s,r1,r0),np.where(s,t1,t0),0
    g.obj(0);g.top(-20,W+20,-44,SW0+1,.05,alun,False);jalan()
    # the hall at the north edge
    A0,A1=640,900;g.obj();g.cube(A0-20,-30,0,A1-A0+40,62,9,('metal',.3),tegelkunci('terra','sand',20,-.2));solid(A0-20,A1+20,-30,32,10);body(A0,A1,60,plaster('cream','white',12,-.2,-.4),-18)
    for i in range(5): x=A0+26+i*52;g.gr=WIN_;g.obj(2);g.front(x-13,x+13,14,46,-17.4,lambda X,V,lx,lv,w,h,w3=None:(np.where((np.abs(np.mod(lx,9)-4)<1)|(np.abs(np.mod(lv,16))<1.2),R('leaf'),R('gold')),-.5,.35),False);g.gr=0
    for x in np.linspace(A0-10,A1+10,7): pillar(x,26,9,66,'leaf',2.);g.ball(x,26-64,2.6,'gold',5,27.5)
    joglo(A0-34,A1+34,64,34,'terra',1.05,None,85);g.obj();g.cube(770-58,30,56,116,5,14,('leaf',-.7),('gold',.5));g.gr=SIGN;letter('SASONO KIDUL',770,63,35.4,10.5,'yellow',6.2,None,.6);g.gr=0;step(736,804,32,3,3)
    for x in(A0+30,A0+64): g.obj();g.cube(x-13,4,9,26,12,9,('maroon',.0),('gold',.5));[g.ball(x-9+i*4.5,16-20,1.7,'gold',5.2,17) for i in range(5)]
    g.obj();g.front(A1-64,A1-14,10,48,4,('walnut',.2));[g.ball(A1-50+i*22,4-30,7.5-i,'gold',3.9,5,sq=1) or g.ball(A1-50+i*22,4-30,2.2,'gold',5.4,5.2) for i in range(2)]
    # the twin banyans with their square walls
    def beringin(x,y,sd):
        for v in(y-24,): g.obj(2);g.cube(x-44,v-3,0,88,6,22,plaster('white','leaf',5,.1,-.4),('white',.5))
        rs_=np.random.RandomState(sd);g.obj(3)
        for i in range(9): a=x-15+i*3.8;g.line((a,y+2-abs(i-4)*.6),(x-8+i*2.,y-96),5.4-abs(i-4)*.6,'walnut',2.5+(i%3)*.5,y+.01*i)
        tree(x,y-1,104,92,58,'leaf',sd,620);leaves(x-48,y-112,46,34,y+1,'leaf',170,7,2.2,2.5,sd+1);leaves(x+50,y-108,46,34,y+1.1,'leaf',170,7,2.2,2.4,sd+2);leaves(x,y-142,60,34,y+1.2,'leaf',190,7,2.2,2.9,sd+3)
        for i in range(26): u=x+rs_.uniform(-66,66);z0=86-.35*abs(u-x);L_=rs_.uniform(18,46);g.obj(3);g.line((u,y-z0),(u+rs_.uniform(-2,2),y-z0+L_),.8,'walnut',3.2,y+2)
        for s in(-1,1): g.obj(2);g.cube(x+s*44-3,y-24,0,6,46,22,('white',-.1),('white',.5))
        g.obj(2);g.cube(x-47,y+19,0,94,6,22,lambda X,V,lx,lv,w,h,w3=None:(np.where((np.abs(np.mod(lx,30)-15)+np.abs(lv-22)*.9<9),R('leaf'),R('white')),-.05-.5*(lv<5)+.25*(vn(X*.05,V*.1,4)-.5),0),('white',.5))
        for a in(-47,-16,16,47): g.obj();g.cube(x+a-4,y+18,0,8,8,28,('white',.2),('white',.6));g.ball(x+a,y+26-30,3,'gold',4.6,y+27)
        solid(x-47,x+47,y-28,y+26,26)
    beringin(620,98,301);beringin(920,98,302)
    signpost(1046,F-4,(('MASANGIN',13),('tutup mata · jalan lurus',7.5)),96,'leaf')
    # wedang ronde, glowing toys, grilled corn
    def ronde(x,y):
        kjar(x-20,y-2,29,7,13,'metal','metal');g.obj();g.sdf((x-9,x+9,y-8,y+6,29,38),[(sub(ell((x,y-1,33),(8,6,4.6)),ell((x,y-1,36),(7,5,3.6))),('white',.3),1),(ell((x,y-1,33),(6,4.4,1.3)),('terra',.3),1)]);[g.ball(x-4+i*3,y-34+(i%2)*2,1.5,('pink','white','leaf')[i%3],4.8,y+3) for i in range(4)];[cup(x+16+(i%2)*9,y-4+(i//2)*7,29) for i in range(4)]
    cart(250,106,'WEDANG RONDE','walnut','maroon','cream',ronde)
    for x,c in((206,'maroon'),(300,'teal'),(330,'orange')): stool(x,136,c)
    def jagung(x,y): g.obj();g.cube(x-26,y-6,29,52,12,7,('black',.2),lambda X,Y,lx,lv,w,h,w3=None:(np.where(vn(X*.3,Y*.3,4)>.5,R('orange'),R('black')),np.where(vn(X*.3,Y*.3,4)>.5,1.1,-.5),np.where(vn(X*.3,Y*.3,4)>.5,.8,0)));[(g.obj(3),g.line((x-20+i*11,y+2-38),(x-12+i*11,y-4-38),4.4,'gold',4.4,y+6)) for i in range(4)]
    cart(1130,104,'JAGUNG BAKAR','leaf','leaf','yellow',jagung)
    for x,c in((1086,'maroon'),(1178,'teal')): stool(x,134,c)
    g.obj();g.cube(398,92,0,64,16,20,wood('oak','x',.1),('maroon',.3));solid(398,462,92,108,22);g.gr=BULB
    for i in range(13): a=i*.5;g.line((402+i*4.6,106-21),(402+i*4.6+4*S(a*2.2),106-50-6*S(i*1.3)),.9,'white',4.6,109);g.ball(402+i*4.6+4*S(a*2.2),106-51-6*S(i*1.3),2.6,('neon','blue','leaf','yellow')[i%4],5.4,109.2,1.)
    g.gr=0
    for i in range(6): g.obj();g.line((410+i*9,106-21),(410+i*9,106-28),1,'white',4,109);g.ball(410+i*9,106-29,3.1,('maroon','teal','gold')[i%3],4.4,109.3)
    # where the pedal cars wait
    g.obj(0);g.top(1230,1530,104,SW0-4,.12,lambda X,Y,lx,lv,w,h,w3=None:(R('metal')+0*X,-.9+.3*(vn(X*.05,Y*.07,3)-.5)+np.where((lx%120<3)|(lv<3),1.6,0),0),False);signpost(1380,92,(('MOBIL KAYUH',13),('keliling alun-alun',9)),118,'maroon')
    g.gr=BULB
    for i in range(23): g.ball(1322+i*5.3,92-84,1.7,('neon','glow','blue','leaf')[i%4],5.6,93.4,1.)
    g.gr=0
    for x in(70,1500): tree(x,60,104,50,42,'leaf',310+int(x),300)
    for x in(140,505,1040): bench(x,142,44,'walnut')
    tikar(150,104,70,26,'teal','gold');tikar(1010,112,64,24,'maroon','gold')
    for x,i in((180,0),(700,1),(1216,2)): tong2(x,142,('leaf','yellow','blue')[i])
    for x in(20,120,350): tuft(x,100,9,10,'grass',int(x))
    lampujogja((40,330,560,980,1200,1530));saku((90,420,480,1080),None,640);rumput()
# =============================================================== the water castle
KOLAM=np.zeros((g.H,g.W),bool)
if NAME=='tamansr':
    langit(False);pohon(lambda x:False,(70,118));rumahjauh(20,210,17,(40,52));rumahjauh(330,500,18,(40,52));rumahjauh(760,900,19,(40,52));rumahjauh(1060,1160,20,(40,52));[leaves(x,-62-10*S(x),34,30,-37+i*.01,'leaf' if i%2 else 'sage',90,7,2.4,2.6,70+i) for i,x in enumerate(range(-10,W+20,58))]
    g.obj(0);g.top(-20,W+20,-44,D+14,.02,lambda X,Y,lx,lv,w,h,w3=None:(R('sand')+0*X,-.45+.6*(vn(X*.02,Y*.03,5)-.5)+.45*(h2(X//46,(Y+(X//46%2)*15)//30,4)-.5)-np.where((X%46<1)|((Y+(X//46%2)*15)%30<1),1.,0)+np.where(((X%46==1)|((Y+(X//46%2)*15)%30==1)),.4,0)+.25*(h2(X,Y,7)-.5),0),False)
    def tem(rn='cream',d=.1):
        """old lime plaster, damp at the foot, peeling to brick"""
        def f(X,V,lx,lv,w,h,w3=None):
            x=X/K;z=V/K;q=vn(x*.035,z*.05,21)+.3*vn(x*.16,z*.2,22);b=q>1.03;br=((V%7==0)|((X+(V//7%2)*9)%18==0));r=np.where(b,R('terra'),R(rn));t=np.where(b,-.3-.7*br,d+.6*(vn(x*.02,z*.03,8)-.5)+.25*(h2(X,V,6)-.5)-.7*np.clip(1-lv/24,0,1)*vn(x*.07,0*x,9));return r,t,0
        return f
    def tembokt(x0,x1,h,Y): g.obj(2);g.front(x0,x1,0,h,Y,tem(),False);g.obj();g.cube(x0-2,Y-7,h,x1-x0+4,10,4,('cream',.1),('white',.4));[g.obj() or g.cube(x-5,Y-4,h+4,10,6,7,('cream',.2),('white',.4)) for x in np.arange(x0+9,x1-4,22)];solid(x0,x1,Y-9,Y,h+6)
    def pintut(xc,w,h,Y,dl='walnut'):
        m=lambda X,V,e:(np.abs(X-xc)<w/2+e)&(Y-V<h*.68+e+(h*.32)*np.sqrt(np.clip(1-((X-xc)/(w/2+e))**2,0,1)))&(V<=Y)
        g.obj();g.paint(xc-w/2-7,xc+w/2+7,Y-h-9,Y,lambda X,V:(m(X,V,5),'white',np.where(m(X,V,2.4),3.,4.5)),Y+.4,n=(0,1,0));g.obj(2);g.paint(xc-w/2,xc+w/2,Y-h-1,Y,lambda X,V:(m(X,V,0),np.where(Y-V<8-.25*np.abs(X-xc),R('sand'),R(dl)),np.where(Y-V<8-.25*np.abs(X-xc),2.6,.9+.02*(Y-V)+.5*(vn(X*.1,V*.1,3)-.5))),Y+.6,n=(0,1,0))
    def sulur(xc,z,Y,s=1.,rn='sage'):
        """carved leaves and a winged kala above the doors"""
        g.obj(3)
        for d in(-1,1):
            for i in range(7): a=pi/2+d*(.25+i*.26);g.leaf(xc+d*(3+i*3.4)*s,Y-z-5*S(i*.55)*s,-pi/2+d*(.5+i*.14),(11-i*.7)*s,2.4*s,(rn,'cream')[i%2],4.1-.2*i,Y+1+i*.01,d*.5)
        g.ball(xc,Y-z-3*s,5*s,'cream',4.2,Y+1.4);[g.ball(xc+d*2*s,Y-z-4*s,1.2*s,'walnut',1.4,Y+1.6) for d in(-1,1)];g.leaf(xc,Y-z-5*s,-pi/2,13*s,3*s,'gold',4.2,Y+1.3)
    def gapura(xc,w,h,Y,nm=None):
        """the carved gate: three receding storeys, horned corners"""
        for i,(ww,z0,z1) in enumerate(((w,0,h*.56),(w*.76,h*.56,h*.78),(w*.5,h*.78,h))):
            g.obj(2);g.cube(xc-ww/2,Y-16+i*3,z0,ww,16-i*3,z1-z0,tem('cream',.2+i*.1),('white',.4));g.obj();g.cube(xc-ww/2-5,Y-18+i*3,z1-4,ww+10,21-i*3,5,('white',.1),('white',.5))
            for s in(-1,1): g.obj(3);g.leaf(xc+s*(ww/2+1),Y-i*.5-z1,-pi/2+s*.35,17-i*2,4.6,'cream',4.1,Y+2,s*.6);g.leaf(xc+s*(ww/2-7),Y-i*.5-z1,-pi/2+s*.15,11-i,3.4,'sage',3.8,Y+1.9,s*.4)
        g.obj(3);g.leaf(xc,Y-h,-pi/2,20,6,'cream',4.4,Y+2);g.ball(xc,Y-h-3,4,'gold',4.4,Y+2.3);solid(xc-w/2,xc+w/2,Y-16,Y,h*.6)
        for s in(-1,1): g.obj();g.cube(xc+s*w*.38-5,Y,0,10,3,h*.54,('white',.0),('white',.4));g.obj(3);[g.leaf(xc+s*w*.38,Y+3-14-i*9,-pi/2+(.5 if i%2 else -.5),8,2.2,'sage',3.6,Y+3.6+i*.01) for i in range(int(h*.5/9)-2)]
        pintut(xc,w*.34,h*.42,Y,'walnut');sulur(xc,h*.47,Y+1,1.15);sulur(xc,h*.68,Y,.8,'gold')
        if nm: g.obj();g.cube(xc-w*.2,Y+1,h*.57,w*.4,3,9,('maroon',-.2),('gold',.4));letter(nm,xc,h*.57+4.5,Y+4.4,7.5,'yellow',6,'ink')
    tembokt(-20,W+20,58,F-4)
    gapura(620,190,150,F+6,'TAMAN SARI')
    # the tower where the sultan looked down on the pools
    for xc,wd in((236,128),(980,128)):
        g.obj(2);g.cube(xc-wd/2,F-26,0,wd,28,84,tem('cream',.15),('white',.3));solid(xc-wd/2,xc+wd/2,F-26,F+2,84);g.obj();g.cube(xc-wd/2-5,F-29,80,wd+10,34,5,('white',.1),('white',.5))
        for s in(-1,0,1): pintut(xc+s*38,18,34,F+3);sulur(xc+s*38,42,F+3,.55)
        for s in(-.5,.5): g.gr=WIN_;g.obj(2);g.front(xc+s*64-9,xc+s*64+9,56,72,F+2.4,lambda X,V,lx,lv,w,h,w3=None:(np.where((np.abs(np.mod(lx,6)-3)<1)|(np.abs(np.mod(lv,8)-4)<1),R('cream'),R('walnut')),-.2,.2),False);g.gr=0
        rooftile(xc-wd/2-12,xc+wd/2+12,86,F+6,112,F-16,34,34,'terra',int(xc));rooftile(xc-26,xc+26,112,F-10,132,F-18,14,14,'terra',int(xc)+1);g.obj(3);g.leaf(xc,F-18-132,-pi/2,11,3,'gold',4.6,F)
    # pools: a stone rim, then the sky and the walls upside down
    PO=((96,420,112,190,'UMBUL MUNCAR'),(486,754,126,186,'BLUMBANG KURAS'),(820,1144,112,190,'UMBUL BINANGUN'))
    for x0,x1,y0,y1,nm in PO:
        g.obj();g.cube(x0-10,y0-7,0,x1-x0+20,7,7,('cream',.1),('white',.5));g.cube(x0-10,y0,0,10,y1-y0,7,('cream',-.1),('white',.45));g.cube(x1,y0,0,10,y1-y0,7,('cream',-.1),('white',.45))
        kx0,kx1,ky0,ky1=[int(v*K) for v in(x0+OX,x1+OX,y0+OY,y1+OY)];X=np.arange(kx0,kx1);rows=[]
        for y in range(ky0,ky1):
            z=(y-ky0)/K;s=max(2,int((F-z*1.75+OY)*K));sx=np.clip(X+int(round(float(1.4*np.sin(y*.9)+1.1*np.sin(y*.37+2)))),0,g.W-1);rows.append((y,g.rid[s,sx].copy(),g.t[s,sx].copy(),g.sp[s,sx].copy()))
        for y,r,t,s in rows:
            d=(y-ky0)/(ky1-ky0);sk=(s==10)|(s==9);pc=np.isin(r,[R('cream'),R('white'),R('sand'),R('leaf'),R('sage')]);t=np.where(pc,t-.6,t);src_=np.where(pc&~sk,.75,0.);r=np.where(pc,R('teal'),r);w=vn(X*.03,np.full(X.shape,y*.07),5);til=((X%22)<1)|(((y-ky0)%13)<1);r=np.where(sk|(w>.50-.12*d),R('teal'),r);t=np.where(r==R('teal'),2.5+.7*d+src_+.5*(vn(X*.06,np.full(X.shape,y*.16),9)-.5)-.5*til*(d>.25),t-.8)+.45*((y//2)%4==0)*(vn(X*.05,np.full(X.shape,y*.3),12)>.5)
            g.rid[y,kx0:kx1]=r;g.t[y,kx0:kx1]=t;g.em[y,kx0:kx1]=0;g.sp[y,kx0:kx1]=0;g.Z[y,kx0:kx1]=.1;g.N[y,kx0:kx1]=(0,0,1);g.oid[y,kx0:kx1]=99999;g.ol[y,kx0:kx1]=0;KOLAM[y,kx0:kx1]=True
        g.obj();g.cube(x0-10,y1,0,x1-x0+20,8,7,('cream',.15),('white',.6));solid(x0-10,x1+10,y0-7,y1+8,7)
        # mushroom fountains and potted shrubs around the rim
        n=3 if x1-x0<300 else 4
        for i in range(n):
            x=x0+(x1-x0)*(i+.5)/n;y=(y0+y1)/2;g.obj();g.sdf((x-15,x+15,y-11,y+11,0,30),[(cyl((x,y,0),6,12,1,.8,4),('cream',.1),1.5),(ell((x,y,14),(13,8.6,4.4)),('cream',.4),1.5),(cyl((x,y,17),2.6,6,1,.85),('cream',.3),1.5),(ell((x,y,24),(3.4,3,3)),('gold',.1),1.5)]);KOLAM[int((y-22+OY)*K):int((y+6+OY)*K),int((x-14+OX)*K):int((x+14+OX)*K)]&=g.oid[int((y-22+OY)*K):int((y+6+OY)*K),int((x-14+OX)*K):int((x+14+OX)*K)]==99999
        for i in range(n+1): x=x0+(x1-x0)*i/n;[(pot(x,yy,7,6,9,'terra','band'),shrub(x,yy+.6,8,11,'leaf',int(x+yy),40,(('pink','white','yellow')[i%3],6,2.,'rose'),3,12)) for yy in(y1+4,)]
    # left: steps down; right: the passage to the round well
    gapura(1196,92,96,F+4);g.obj();g.cube(1196-34,F+5,0,68,10,4,('cream',0),('white',.4))
    signpost(1118,F+26,(('SUMUR GUMULING',10),('lorong bawah tanah',7.5)),100,'leaf') if 0 else None
    g.obj();g.front(1094,1096,0,40,214,('walnut',.2));g.obj();g.cube(1060,212,26,70,3,16,wood('walnut','x',.2),('oak',.5));letter('SUMUR GUMULING  ›',1095,34,215.5,7.2,'yellow',6,'ink');solid(1092,1098,211,215,40)
    # benches, frangipani trees, big stone jars along the lower court
    def kamboja(x,y,sd):
        rs_=np.random.RandomState(sd);g.obj(3)
        for a,b,c,d,w in((0,0,-3,34,6),(-3,34,-22,62,4),(-3,34,14,66,4),(-22,62,-36,80,2.6),(-22,62,-12,86,2.6),(14,66,4,90,2.6),(14,66,32,84,2.6)): g.line((x+a,y-b),(x+c,y-d),w,'metal',3.1,y)
        for a,d in((-36,80),(-12,86),(4,92),(32,84),(-24,94),(16,98)):
            for i in range(9): g.leaf(x+a,y-d,-pi/2+(i-4)*.52,rs_.uniform(13,18),3.2,'leaf',2.9+rs_.uniform(-.5,1),y+1+i*.01,rs_.uniform(-.4,.4))
            for i in range(4): flower(x+a+rs_.uniform(-9,9),y-d-rs_.uniform(-2,10),3,'white',y+2,'yellow',5,5)
        solid(x-4,x+4,y-3,y+3,40);blob(x,y,36,18,100,60,sd)
        for i in range(8): flower(x+rs_.uniform(-36,36),y+rs_.uniform(2,18),2.4,'white',y+.2,'yellow',5,4.8)
    kamboja(56,262,1);kamboja(452,278,2);kamboja(790,276,3);kamboja(1206,272,4);lantai(-20,W+20,204,214,tegelkunci('terra','gold',16,-.3));lantai(-20,W+20,300,308,tegelkunci('terra','gold',16,-.3))
    for x in(250,620,980): bench(x,246,50,'walnut')
    for x in(150,350,540,700,880,1080): pot(x,292,0,9,16,'terra','band');shrub(x,293,13,16,'leaf',int(x),60,(('pink','white','yellow')[int(x)%3],9,2.2,'rose'),4,13);solid(x-9,x+9,286,298,20)
    tong2(700,226,'leaf')
    for i in range(60): flower(rs.uniform(0,W),rs.uniform(206,330),2.,'white',0,'yellow',5,4.6) if 0 else None
    g.obj(2);g.cube(-20,314,0,W+40,8,16,tem('cream',.1),('white',.5));solid(-20,W+20,312,324,16);[shrub(i*44-8,336,24,13,'leaf' if i%2 else 'sage',900+i,60,((('white',8,2.1,'yellow'),('pink',9,2.2,'rose'),None)[i%3]),4.6) for i in range(int(W/44)+2)]
    KOLAM&=(g.oid==99999)
# =============================================================== the south sea
if NAME=='paris':
    langitlaut();tanjung(-20,420,70,'lilac',2.9,-59.8,3);tanjung(-20,250,52,'teal',2.6,-59.6,9);tanjung(1420,1680,22,'navy',3.2,-59.6,14)
    for x,s,c in((820,.6,'navy'),(1210,.5,'maroon')): kapal(x,HZ+1.5,s,c)
    garis=lambda x,y:y-(26+8*S(x*.0062+2)+4*S(x*.019)+2.5*(vn(x*.03,0*x,5)-.5))
    laut(-20,W+20,HZ,64,garis,'hitam');g.obj(0);g.top(-20,W+20,64,D+14,0,lambda X,Y,lx,lv,w,h,w3=None:(lambda q:(q[0],q[1]+.8*np.clip((Y/K-64)/50,0,1),q[2]))(pasir('hitam',-1.5)(X,Y,lx,lv,w,h)),False)
    def jejakp(x,y,n,dx,dy,w=2.5,gap=3):
        for i in range(n): u,v=x+i*dx,y+i*dy+(gap if i%2 else -gap);g.obj(0);g.paint(u-3.4,u+3.4,v-2.2,v+2.2,lambda X,V:(np.hypot((X-u)/w,(V-v)/(w*.58))<1,'hitam',2.0),v+.1,True,(0,0,1))
    jejakp(300,82,40,9,.3);jejakp(920,76,46,9.5,.2);jejakp(60,216,120,13,.05,3.3,5);jejakp(100,232,118,13,-.04,3.3,5)   # people, then hooves
    for y in(196,246): g.obj(0);g.paint(-20,W+20,y-3,y+3,lambda X,V:(np.abs(V-y-4*S(X*.006+y))<1.2+.6*vn(X*.1,V*.2,4),'hitam',3.0),y+.1,True,(0,0,1))
    for i in range(70): kerangk(rs.uniform(10,W-10),rs.uniform(56,180),('pink','white','rose','cream','orange')[i%5])
    for i in range(30):
        x=rs.uniform(0,W);y=rs.uniform(50,72);g.obj(3);[g.leaf(x+rs.uniform(-5,5),y+rs.uniform(-1,1),rs.uniform(-.4,3.5),rs.uniform(5,10),.8,'sage',1.8,y+2,rs.uniform(-1,1),False) for k in range(3)]
    # the cliff at the west end, and boulders at its foot
    for i in range(46): u=(i//4)/11;karang(-6+118*u*(.5+.5*rs.rand())+(i%4)*9,70-96*u+rs.uniform(-4,4),rs.uniform(10,16),rs.uniform(10,18)+(1-u)*(46-(i%4)*9),i,'metal' if i%3 else 'hitam')
    # dunes: long soft backs of sand with their own grass
    def gumuk(x,y,rx,h,sd):
        def f(X,V):
            u=(X-x)/rx;t=h*np.clip(1-u*u,0,1)**1.5*(1+.10*S(X*.05+sd));z=y-V;return (z<t)&(z>-3-3*S(X*.03))&(np.abs(u)<1),'hitam',np.where(u+.25*S(z*.14+sd)<.12,4.9,3.1)+.25*S(z*1.6+1.5*S(X*.06)+X*.1)+.35*(vn(X*.1,V*.2,sd)-.5)-.35*(z/np.maximum(t,1)<.12),0,(.3*np.sign(u),.6,.7)
        g.obj(3);g.paint(x-rx,x+rx,y-h*1.15,y+5,f,y);solid(x-rx*.7,x+rx*.7,y-8,y,h*.8)
        for i in range(8): a=x+rs.uniform(-.75,.75)*rx;tuft(a,y-h*max(0,1-((a-x)/rx)**2)**1.5*rs.uniform(.3,.95),8,rs.uniform(9,15),'sage',6000+sd*10+i)
    gumuk(1340,124,110,44,1);gumuk(1480,142,150,64,2);gumuk(1600,120,110,56,3)
    signpost(1440,164,(('GUMUK PASIR',12),('bukit dari angin',8)),92,'walnut')
    # umbrellas and mats to rent, a warung with coconuts, horses' rail
    for x,c,d in((392,'maroon','white'),(520,'orange','yellow'),(1090,'teal','white'),(1196,'maroon','yellow')): payungp(x,112,c,d,64,33);tikar(x-34,126,64,24,c,d)
    def degan(x,y,c='leaf',z=0): g.obj();g.sdf((x-6,x+6,y-5,y+5,z,z+12),[(ell((x,y,z+5),(5.2,4.6,5.4)),(c,.5),2),(ell((x,y,z+10),(1.6,1.4,1)),('cream',.3),1)])
    B0,B1=630,850;xc=740
    for a in(B0,B1): pillar(a,96,0,92,'oak',2.6)
    g.obj();g.front(B0,B1,0,70,96,lambda X,V,lx,lv,w,h,w3=None:(np.where((lx//9+lv//9)%2==0,R('oak'),R('sand')),-.6+.4*S(lx*.9)*((lx//9+lv//9)%2==0)+.4*S(lv*.9)*((lx//9+lv//9)%2==1),0),False);solid(B0,B1,88,96,70)
    for i,(z,cs) in enumerate(((36,('orange','leaf','maroon','blue')),(52,('yellow','pink','teal','white')))): g.obj();g.cube(B0+10,96,z-2,90,5,2,wood('walnut','x',.2));goods(B0+12,B0+98,z,100.2,11,91+i,cs)
    g.obj();g.cube(B0+4,116,0,B1-B0-8,16,28,wood('teal','x',.1),wood('oak','x',.8));solid(B0+4,B1-4,116,132,30);letter('DEGAN · JAGUNG · MI REBUS',xc,14,132.4,9.5,'yellow',6,'ink')
    for i in range(7): degan(B0+18+i*11,121+(i%2)*3,'leaf' if i%3 else 'orange',28)
    g.obj();g.cube(B1-66,118,28,50,12,7,('black',.2),lambda X,Y,lx,lv,w,h,w3=None:(np.where(vn(X*.3,Y*.3,4)>.5,R('orange'),R('black')),np.where(vn(X*.3,Y*.3,4)>.5,1.1,-.5),np.where(vn(X*.3,Y*.3,4)>.5,.8,0)));[(g.obj(3),g.line((B1-60+i*12,124-37),(B1-52+i*12,120-37),4.4,'gold',4.4,131)) for i in range(4)]
    for a in(B0,B1): pillar(a,134,0,90,'oak',2.6)
    rumbia(B0-20,B1+20,88,146,142,100,36,'oak',78);g.obj();g.cube(xc-62,142,94,124,4,18,('maroon',-.3),('maroon',.3));g.gr=SIGN;letter('WARUNG BU SUM',xc,103,146.3,13.5,'yellow',6,None,.6);g.gr=BULB;[g.ball(B0-12+i*(B1-B0+24)/11,146-85+1.6*abs(S(i*.9)),1.6,'glow',6,147.5,.9) for i in range(12)];g.gr=0
    for x,c in((600,'maroon'),(884,'teal')): stool(x,150,c)
    g.obj();[g.cube(x-2,150,0,4,4,30,wood('walnut','z',.2),('oak',.4)) for x in(930,980)];g.cube(924,151,22,62,3,4,wood('oak','x',.3),('oak',.7));solid(926,984,150,154,30)
    g.obj();g.cube(996,146,0,30,12,14,wood('oak','x',0),('grass',.4));[tuft(1000+i*5,148,5,8,'yellow',700+i) for i in range(5)];solid(996,1026,146,158,14)
    signpost(200,128,(('KUDA · DELMAN',11),('sewa di sini',8)),92,'maroon') if 0 else signpost(950,F+30,(('SEWA KUDA',13),('susur pantai',9)),92,'maroon')
    # the red flag: this sea pulls
    x=306;g.obj();g.front(x-1.5,x+1.5,0,96,84,('white',.2));g.obj();g.paint(x,x+34,84-94,84-70,lambda X,V:(np.abs(V-84+82-3*S((X-x)*.22))<10-.05*(X-x),'maroon',4+.7*S((X-x)*.22+1)),84.5);g.obj();g.cube(x-30,86,20,60,3,22,('white',.2),('white',.5));letter('DILARANG',x,35,89.4,8,'maroon',2.6);letter('BERENANG',x,26,89.4,8,'maroon',2.6);solid(x-2,x+2,82,86,90)
    # the big name on the beach
    g.obj();g.cube(108,148,0,250,13,5,('walnut',.1),('oak',.5));xx=118
    for i,c in enumerate('PARANGTRITIS'):
        m=text(c,50);yy,xs_=np.nonzero(m);g.obj();w=m.shape[1]/K;hh=m.shape[0]
        for k in range(8): g.put(((xx*K)+xs_).astype(int),((155+k*.7-5)*K-hh+yy).astype(int),155+k*.7+.5,(0,1,.2),R(('white','orange','teal','gold')[i%4]),1.9 if k<7 else 4.2+.9*(1-yy/hh),0)
        solid(xx,xx+w,150,158,26);xx+=w+2.6
    print('huruf',xx)
    # lower edge: the back dunes with pandanus, a boardwalk to the car park
    for x,h in((-10,24),(120,18),(1180,20),(1340,26),(1520,22),(1660,26)): gumuk(x,338,100,h,int(h))
    lantai(430,640,268,D+14,lambda X,Y,lx,lv,w,h,w3=None:(full(X,'oak'),-.7+.8*(h2(Y//11,0*X,5)-.5)+.45*S(lx*.3)-np.where(Y%11==0,2.,0)+np.where(Y%11==1,.5,0),0));papan_=signpost(660,284,(('PARKIR',12),('pulang · kota',9)),70)
    def pandan(x,y,sd):
        rs_=np.random.RandomState(sd);g.obj(3);g.line((x,y),(x-4,y-28),5,'oak',3,y);[g.leaf(x-4+rs_.uniform(-3,3),y-28,-pi/2+(i-9)*.24,rs_.uniform(26,38),2.,('leaf','sage')[i%2],2.6+rs_.uniform(-.4,1.2),y+1+i*.01,(i-9)*.09) for i in range(19)];solid(x-3,x+3,y-2,y+2,20);blob(x-4,y,26,12,54,26,sd)
    for i,x in enumerate((40,260,400,700,980,1250,1430,1590)): pandan(x,318+(i%3)*8,i+1)
    for i in range(130):
        x=rs.uniform(-10,W+10)
        if not 418<x<652: tuft(x,rs.uniform(306,D+6),7,rs.uniform(8,13),'sage',4200+i)
    for x,c in((590,'leaf'),(900,'blue'),(1370,'leaf')): tong2(x,168,c)
    for x in(460,620,1190): g.obj();g.sdf((x-5,x+5,270,290,0,84),[(cap((x,280,0),(x,280,74),2.4,1.8),wood('walnut','z',.2),1.5)]);g.gr=LAMPH;g.ball(x,280-78,4.4,'glow',5.6,281,1.);g.gr=0;solid(x-2,x+2,278,282,78)
    MORE=air(garis,0,W,-60,70)
if __name__=='__main__':
    from PIL import Image
    g.outline();c,a=g.color();c[~a]=(18,10,22);c[g.sp==10]=(120,170,225);Image.fromarray(c).save('../out/v_'+NAME+'.png')
