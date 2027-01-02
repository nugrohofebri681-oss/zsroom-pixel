"""Bromo, outdoors: python3 bromoluar.py NAME | python3 bake_map.py bromoluar NAME
jalanb (mountain road) cemoro (the village on the rim) penanj (sunrise point) kemah (campsite, fictional) kawah (temple, horses, foot of the stairs) bibirk (stairs and rim) pasirb (whispering sands) savana (green hills) — adaptations, not surveys"""
import sys,json,numpy as np
_U=dict(jalanb=(1500,340),cemoro=(2000,340),penanj=(1300,340),kemah=(1300,340),kawah=(1700,340),bibirk=(1500,340),pasirb=(1700,340),savana=(1700,340))
_b=open('sabangluar.py').read();_h=_b[:_b.index('if NAME==')];_i=_h.index('_U=dict(');_h=_h[:_i]+_h[_h.index('\n',_i)+1:];_h=_h[_h.index('import sys'):];_h=_h.replace("import sys,numpy as np","_n=1",1)
exec(_h)
exec(''.join(l+'\n' for l in open('bromovista.py').read().split('\n') if l.startswith("ramp('")));core._LR=None
exec(open('jeepfn.py').read())
g.__init__(W+40,598,OX,OY);SOL.clear();Hhi[:]=0;Hlo[:]=0;MORE=[]   # no lowland lawn up here
TG=json.load(open('_tinggi.json')).get(NAME,{})
# where each panorama hangs: (sheet, strips [(rows, horizon row in the strip)], canvas row of the horizon)
PAN=dict(jalanb=('jalanb',[(340,230)],486),cemoro=('cemoro',[(290,210),(330,120)],418),kemah=('cemoro',[(290,210),(330,120)],420),penanj=('penanj',[(250,172),(330,96)],372),kawah=('kawah',[(350,272)],474),bibirk=('bibirk',[(800,250)],250),pasirb=('pasirb',[(350,264)],452),savana=('savana',[(370,200)],390))
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def hg(x,y):
    """height of the walkable ground"""
    h=0*(np.asarray(x,float)+np.asarray(y,float))
    if 'garis' in TG:
        P=TG['garis'];h=h+P[0][1]
        for (a,p),(b,q) in zip(P[:-1],P[1:]): h=np.where((x>=a)&(x<=b),p+(q-p)*((x-a)/(b-a) if abs(q-p)>60 else ss(a,b,x)),h)
        h=np.where(x>P[-1][0],P[-1][1],h)
    for cx,cy,rx,ry,t in TG.get('bukit',[]): d=((x-cx)/rx)**2+((y-cy)/ry)**2;h=h+t*np.clip(1-d,0,1)**2*(1+.0*d)
    return h
def langitb():
    g.gr=GLASS;g.obj(0);g.paint(-20,W+20,-OY,D,lambda X,V:(V<1e9,'blue',4.,0,(0,1,0)),-60);g.gr=0
# ---- grounds
def pasirv(riak=.0,d=-1.1):
    """volcanic sand: fine, grey-brown, combed by the wind"""
    def f(X,Y,lx,lv,w,h,w3=None):
        x=X/K;y=Y/K;a=y*1.25+5*vn(x*.018,y*.03,31)+2.2*vn(x*.07,y*.05,32);rp=S(a*1.9);m=np.clip(vn(x*.008,y*.018,33)*1.7-.35,0,1)*riak;n=h2(X,Y,34);t=d+.8*(vn(x*.02,y*.05,35)-.5)+.5*(vn(x*.13,y*.2,36)-.5)+.45*(n-.5)+m*(.55*rp-.25*np.abs(rp));r=full(X,'vulkan');k=vn(x*.03,y*.06,37)+.75*(h2(X//2,Y,38)-.5);r,t=mix(r,t,k>.80,'abu',t-.1);t=t+np.where(n>.992,1.6,0);r,t=mix(r,t,n<.004,'ink',1.-2.6);return r,t,0
    return f
def rumputg(kering=.35,d=-1.0):
    """highland grass: bright, tufted, straw where the wind is"""
    def f(X,Y,lx,lv,w,h,w3=None):
        x=X/K;y=Y/K;n=h2(X//2,Y//3,5);c=Y%3;t=d+1.0*(vn(x*.03,y*.045,11)-.5)+.7*(vn(x*.14,y*.18,12)-.5)+np.where(n>.78,np.where(c==0,.9,np.where(c==1,.35,-.4)),0)-np.where(n<.13,.6,0);r=full(X,'savana');q=vn(x*.022,y*.04,13)+.25*(vn(x*.2,y*.2,14)-.5);r,t=mix(r,t,(q>1-kering)&(h2(X,Y,15)>.25),'kering',t+.1);e=(vn(x*.07,y*.10,16)+.5*(h2(X//2,Y//2,17)-.5))>.93;r,t=mix(r,t,e,'walnut',-1.3+.6*h2(X,Y,7));return r,t,0
    return f
def tanahp(d=-1.0,rn='vulkan'):
    def f(X,Y,lx,lv,w,h,w3=None):
        x=X/K;y=Y/K;n=h2(X,Y,23);t=d+.9*(vn(x*.02,y*.06,21)-.5)+.5*(vn(x*.2,y*.3,22)-.5)+.35*(n-.5);q=vn(x*.03,y*.05,24)+.9*(h2(X//2,Y//2,26)-.5)>.62;r=np.where(q,R('walnut'),R(rn));t=np.where(q,t-.1,t);e=n>.985;r,t=mix(r,t,e,'abu',t+1.);return r,t,0
    return f
def batua(d=-.9,s=(20,11)):
    """andesite paving"""
    def f(X,Y,lx,lv,w,h,w3=None):
        a,b=s[0]*K//2,s[1]*K//2;j=Y//b;x=X+(j%2)*(a//2)+(h2(j,0*j,3)*9).astype(int);i=x//a;e=(x%a==0)|(Y%b==0);t=d+.9*(h2(i,j,4)-.5)+.4*(vn(X*.02,Y*.03,5)-.5)+.3*(h2(X,Y,8)-.5)-np.where(e,1.3,0)+np.where((x%a==1)|(Y%b==1),.35,0);r=full(X,'abu');m=e&(vn(X*.03,Y*.04,15)>.5);r,t=mix(r,t,m,'savana',-1.9);return r,t,0
    return f
def petak(x0,x1,y0,y1,f): lantai(x0,x1,y0,y1,f)
def aspalg():
    """narrow mountain asphalt, white edge lines, sand creeping in"""
    g.obj(0)
    def f(X,Y,lx,lv,w,h,w3=None): r,t,e=asphalt(X,Y,lx,lv,w,h);q=(np.minimum(lv,h-lv)<14+16*vn(X*.012,0*X,71))&(h2(X,Y,72)>.25+.03*np.minimum(lv,h-lv));r=np.where(q,R('vulkan'),r);t=np.where(q,-1.1+.5*h2(X,Y,73),t);ed=(np.abs(np.minimum(lv,h-lv)-26)<2)&(h2(X//4,Y//2,74)>.2);r=np.where(ed,R('white'),r);t=np.where(ed,-1.1,t);return r,t,0
    g.top(-20,W+20,GT1,RD1,0,f,False)
# ---- plants
def pinus(x,y,h,sd=0,w=None,rn=('leaf','sage','teal'),z=0):
    """mountain pine: whorls of branches, darker underneath"""
    r_=np.random.RandomState(sd);w=w or h*.27;g.obj(3);y0=y-z;g.line((x,y0),(x+1,y0-h*.9),max(3,h*.045),'walnut',2.4,y);n=int(h/8.5)
    for i in range(n):
        k=i/(n-1);zz=h*(.20+.78*k);ww=w*(1-k)**.85+3
        for s in range(int(9+ww*.55)):
            a=r_.uniform(-1,1);l=ww*(.55+.45*r_.rand())*(1-.25*abs(a));dx=np.sign(a)*abs(a)**.7;tx,ty=x+dx*ww*.35,y0-zz+abs(dx)*ww*.16+r_.uniform(-1.5,1.5)
            g.leaf(tx,ty,(pi/2-.05 if abs(dx)<.15 else (pi*.5-dx*1.15)),l*.62+4,1.7,rn[(i+s)%3 if r_.rand()>.3 else 0],1.9+1.3*k+.45*(dx<0)+r_.uniform(-.5,.6),y+.1+i*.05+.02*(1-abs(dx)),0.25*np.sign(dx),False)
    solid(x-2.4,x+2.4,y-2,y+2,h*.5+z);blob(x,y,w*.9,w*.45,h*.9+z,h*.25+z,sd,.3)
def pinusj(x0,x1,ya,h,n,sd=0):
    """a stand of pines further off"""
    r_=np.random.RandomState(700+sd);g.gr=9
    for i,x in enumerate(np.sort(r_.uniform(x0,x1,n))[np.argsort(r_.rand(n))]): pinus(x,ya+i*.02,h*r_.uniform(.7,1.15),sd*50+i,None,('teal','leaf','leaf'));SOL.pop()
    g.gr=0
def edelweis(x,y,n=9,sd=0,cs=('cream','white')):
    r_=np.random.RandomState(sd);tuft(x,y,8,9,'sage',sd)
    for i in range(n): a,b=r_.uniform(-9,9),r_.uniform(6,17);g.line((x+a*.5,y-2),(x+a,y-b),.7,'sage',2.9,y+.1);g.ball(x+a,y-b,1.9,cs[i%len(cs)],4.3,y+.3,sq=.75)
def bungar(x,y,n=12,sd=0,cs=('lilac','lilac','pink')):
    """tall wild verbena"""
    r_=np.random.RandomState(sd);g.obj(3)
    for i in range(n): a=r_.uniform(-13,13);h=r_.uniform(9,24);l=r_.uniform(-2,2);g.line((x+a,y+r_.uniform(-3,2)),(x+a+l,y-h),.7,'leaf',3.,y);g.ball(x+a+l,y-h,2.1,cs[i%len(cs)],4.1+.4*r_.rand(),y+.2,sq=.7);g.ball(x+a+l+1.2,y-h+1,1.2,cs[(i+1)%len(cs)],4.8,y+.3)
def batu(x,y,r,h,sd=0,z=0):
    """volcanic rock"""
    r_=np.random.RandomState(sd);P=[(x+r_.uniform(-.5,.5)*r,y+r_.uniform(-.25,.15)*r,r*r_.uniform(.55,.9),h*r_.uniform(.6,1.)) for _ in range(3)];g.obj()
    g.sdf((x-r*1.5,x+r*1.5,y-r,y+r,z-2,z+h*1.15),[(disp(smin(r*.3,*[ell((a,b,z+d*.3),(c,c*.62,d*.75)) for a,b,c,d in P]),lambda Q:1.3*(vn(Q[0]*.22+sd,Q[2]*.3+Q[1]*.2,sd)-.5)*min(3,r*.14)+.8*(vn(Q[0]*.6,Q[2]*.7,sd+1)-.5),.6),lambda X,V,lx,lv,w,hh,w3:(np.where(vn(w3[0]*.1,w3[2]*.12,sd+3)+.5*(h2(X//2,V//2,sd+5)-.5)>.62,R('abu'),R('vulkan')),-.9+.5*(vn(w3[0]*.5,w3[2]*.5,sd+4)-.5),0),1)]);solid(x-r*.9,x+r*.9,y-r*.45,y+r*.4,z+h*.8,0)
def sayur(x0,x1,y0,y1,sd=0,zf=lambda y:0):
    """a slope of vegetables: leek, cabbage, potato rows in black soil"""
    r_=np.random.RandomState(sd);y=y0
    for j in range(int((y1-y0)/8)):
        y=y0+j*8+4;z=zf(y);k=(j//2)%3;g.obj(0);g.top(x0,x1,y-4,y+4.2,z+.1,lambda X,Y,lx,lv,w,h,w3=None:(full(X,'walnut'),-1.5+.6*(vn(X*.06,Y*.1,sd)-.5)+.5*(h2(X,Y,sd+1)-.5)-.5*(lv>h-5),0),False)
        for x in np.arange(x0+5,x1-3,(9,7,8)[k]):
            a=x+r_.uniform(-1,1);g.obj(3)
            if k==0: [g.leaf(a,y-z-1,-pi/2+u,7.5,2.6,'sage',3.3+.5*v,y+.1+v*.1,u*.8) for v,u in enumerate((-1.1,1.1,-.5,.5,0))];g.ball(a,y-z-3.4,2.6,'savana',4.2,y+.8)
            elif k==1: [g.leaf(a+u*2,y-z,-pi/2+u*.35,11,1.2,'leaf',3.4+u*.4,y+.1,0,False) for u in(-1,0,1)]
            else: g.ball(a,y-z-3,3.6,'leaf',3.1+.5*r_.rand(),y+.2,sq=.8);g.ball(a+1.6,y-z-5,1.3,'white' if r_.rand()>.6 else 'savana',4.3,y+.5)
# ---- buildings of the village
def rumahw(x0,x1,ca,cb,pin,atap='terra',xd=None,nm=None,jd=None,h=92,cur='pink',sd=1):
    """a painted Tengger house"""
    xd=xd or (x0+x1)/2;body(x0,x1,h,plaster(ca,cb,34,.2,.1));porch(x0-4,x1+4,F,F+22,7,'terra');fdoor(xd,66,F,pin,7);[wind(a,b,38,72,F,'white' if pin!='white' else 'walnut',cur) for a,b in(jd or [(x0+14,x0+46),(x1-46,x1-14)])]
    rooftile(x0-12,x1+12,h,F+24,h+40,F-26,34,34,atap,sd);[pillar(a,F+19,7,h,'white',2.6) for a in(x0+2,x1-2)];wallamp(xd+28,58,F)
    for i,a in enumerate((x0+8,x1-16)): pot(a,F+14,7,4.4,6,('terra','teal')[i]);bush(a,F+14,13,9,6,2,'leaf',1.2,sd*9+i);[flower(a+u,F+14-17-v,1.7,('pink','yellow')[i],F+16) for u,v in((-3,1),(2,3),(4,-1))]
    if nm: letter(nm,(x0+x1)/2,h-9,F+.8,10,'white',5.5,'ink')
def sanggah(x,y,s=1.,c='yellow'):
    """household shrine with its yellow cloth and parasol"""
    st=lambda X,V,lx,lv,w,h,w3=None:(full(X,'abu'),-.4+.5*(vn(X*.15,V*.15,4)-.5)-np.where((lv%int(8*s)==0),.9,0),0)
    for a,b,z0,z1 in((11,9,0,8),(8,7,8,16),(5,5,16,40),(8,7,40,44)): g.obj();g.cube(x-a*s,y-b*s,z0*s,2*a*s,2*b*s*.8,(z1-z0)*s,st)
    g.obj();g.paint(x-7*s,x+7*s,y-38*s,y-22*s,lambda X,V:(np.abs(X-x)<5.6*s+.5*S(V*.7),c,3.9+.7*S((X-x)*1.3)),y+6*s);g.obj();g.cube(x-6*s,y-6*s,44*s,12*s,9*s,12*s,wood('walnut','z',.2));rumbia(x-12*s,x+12*s,55*s,y+6*s,68*s,y-2*s,9*s,'black',3)
    g.line((x+15*s,y+2),(x+15*s,y-62*s),1.2,'oak',3.6,y+2);g.obj();g.paint(x+3*s,x+27*s,y-72*s,y-56*s,lambda X,V:((lambda u,v:(v>u*u*7)&(v<8+1.2*np.abs(S(X*.9))))((X-x-15*s)/(12*s),(V-y+72*s)/s),np.where((V-y+72*s)/s>7.2,R('white'),R(c)),4.2-.06*(X-x-15*s)),y+5);solid(x-10*s,x+10*s,y-7*s,y+6*s,60*s)
def rel(x0,x1,y,rn='oak',h=26,s=26,z=lambda x:0):
    """log railing that follows the ground"""
    for a in np.arange(x0,x1+1,s): g.obj();g.sdf((a-4,a+4,y-4,y+4,z(a),z(a)+h+4),[(cap((a,y,z(a)),(a,y,z(a)+h),2.3),wood(rn,'z',.1),1.2)])
    for k in(.45,.88):
        g.obj()
        for a in np.arange(x0,x1-1,s): b=min(a+s,x1);g.line((a,y-z(a)-h*k),(b,y-z(b)-h*k),2.6,rn,3.6,y+1.5)
    solid(x0,x1,y-2,y+2,h)
def papanb(x,y,L,w=110,h=54,rn='oak',cs='white'):
    """wooden board on two posts: [(text, size)]"""
    for a in(-w/2+9,w/2-9): g.obj();g.sdf((x+a-4,x+a+4,y-4,y+4,0,h+4),[(cap((x+a,y,0),(x+a,y,h),2.6),wood('walnut','z',.1),1)])
    H_=sum(p*.72+4 for _,p in L)+6;g.obj();g.cube(x-w/2,y+1,h-H_,w,3.5,H_,wood(rn,'x',.1,7),wood(rn,'x',.8));z=h-5
    for s,p in L: letter(s,x,z-p*.36,y+4.9,p,cs,6,'ink' if p>8.5 else None);z-=p*.72+4
    solid(x-w/2,x+w/2,y-2,y+4,h)
def lampug(xs,y=196,h=76):
    """wooden lamp posts with a warm lantern"""
    for x in xs:
        g.obj();g.sdf((x-5,x+5,y-5,y+5,0,h+4),[(cap((x,y,0),(x,y,h),2.4,2.),wood('walnut','z',.1),1),(cyl((x,y,0),5,4,1,.8),('abu',-.2),1)]);g.line((x,y-h+2),(x+13,y-h+2),2.2,'walnut',3.5,y+.5);g.line((x,y-h+12),(x+9,y-h+3),1.6,'walnut',3.3,y+.5);g.line((x+12,y-h+2),(x+12,y-h+7),.8,'black',2.5,y+.5)
        g.obj();g.cube(x+8,y-3,h-19,8,7,2,('black',.3));g.cube(x+7,y-4,h-8,10,9,3,('black',.4));g.gr=LAMPH;g.obj(0);g.front(x+8.6,x+15.4,h-17,h-8,y+4.2,('glow',1.,1.),False);g.gr=0;solid(x-2.5,x+2.5,y-2,y+2,h)
def warungk(x0,x1,nm,menu,y=92,warna='maroon',sd=1,atap='oak',k=('orange','leaf','maroon','yellow')): kedail(x0,x1,nm,menu,y,warna,'rumbia' if atap=='oak' else atap,sd,(k,('yellow','white','teal','pink')))
def jaket(x,z,Y,c,s=1.):
    """a puffer jacket on a hanger"""
    g.obj();g.line((x-9*s,Y-z-22*s),(x+9*s,Y-z-22*s),1.1,'oak',3.6,Y);g.paint(x-14*s,x+14*s,Y-z-22*s,Y-z+2,lambda X,V:((lambda u,v:((np.abs(u)<7.4)&(v>0)&(v<21))|((np.abs(u)>6.4)&(np.abs(u)<11.5+.12*v)&(v>1+.25*(np.abs(u)-6))&(v<18)))((X-x)/s,(V-Y+z+21*s)/s),np.where(np.abs(X-x)<.6,R('gold'),R(c)),3.1+.9*np.cos((V-Y+z)*1.35/s)-.05*(X-x)/s-.9*(np.abs(np.abs(X-x)/s-7)<.5)),Y+.4)
def topijual(x,z,Y,c): g.obj();g.ball(x,Y-z-4,4.6,c,3.5,Y+.5,sq=.9);g.ball(x,Y-z-9.6,2.1,'white',4.3,Y+.8);g.paint(x-5,x+5,Y-z-3,Y-z+.5,lambda X,V:(np.abs(X-x)<4.8,'white',3.6+.7*S(X*2.4)),Y+.9)
# =============================================================== the road up
if NAME=='jalanb':
    langitb();petak(-20,W+20,16,GT1,rumputg(.3));petak(-20,W+20,RD1,D+14,rumputg(.3))
    petak(-20,W+20,SW0+14,GT1,tanahp(-.9))
    # a lay-by with a view
    aspalg();petak(560,1010,150,GT1+1,lambda X,Y,lx,lv,w,h,w3=None:(lambda q:(np.where(q[0]==R('white'),R('road'),q[0]),q[1]+.15,0))(asphalt(X,Y+60,lx,lv,w,h)))
    for i in range(5): g.obj(0);g.top(600+i*90,603+i*90,156,198,.2,('white',-1.),False)
    # pine slope on the left, terraces on the right
    for i,(x,h) in enumerate(((-6,150),(38,178),(84,140),(128,190),(176,150),(224,172),(268,132),(312,160),(352,118))): pinus(x,30+(i*13)%34,h,10+i)
    for i in range(16): shrub(10+i*23+rs.uniform(-6,6),84+rs.uniform(-8,10),15,9,('leaf','sage')[i%2],400+i,44,(('yellow',6,1.8,'gold') if i%3==0 else None))
    # black soil terraces climbing away from the road, held by stone
    for k in range(4):
        y1=118-k*26;z=14+k*22;x0=1070+k*18;g.obj(2);g.front(x0,W+20,0 if k==0 else z-22,z,y1,lambda X,V,lx,lv,w,h,w3=None:(np.where(vn(X*.05,V*.08,3)+.5*(h2(X//3,V//3,8)-.5)>.74,R('savana'),R('abu')),-.5+.9*(h2(X//15+(V//9%2)*7,V//9,5)-.5)-np.where((V%9==0)|((X+(V//9%2)*7)%15==0),1.1,0),0),False);solid(x0,W+20,y1-26,y1,z);sayur(x0+4,W+16,y1-25,y1-3,60+k,lambda y,z=z:z)
    for i,(x,h) in enumerate(((1120,96),(1260,112),(1400,90),(1490,120))): pinus(x,14,h,60+i,None,('teal','leaf','sage'),78);SOL.pop()
    # the edge: guard rail, and nothing but air and ridges behind it
    def pagarj(x0,x1,y):
        g.obj(2);g.cube(x0,y,15,x1-x0,2,10,lambda X,V,lx,lv,w,h,w3=None:(np.where((X//28)%2==0,R('white'),R('maroon')),.1+.6*S(lv*.5)+.3*(vn(X*.05,V*.3,4)-.5),0))
        for a in np.arange(x0+6,x1,44): g.obj();g.cube(a,y-2,0,5,3,27,('metal',.1))
        solid(x0,x1,y-2,y+3,26)
    for i in range(38): x=392+i*18;tuft(x+rs.uniform(-6,6),40+rs.uniform(0,20),9,12,('savana','kering')[i%2],900+i)
    pagarj(380,1060,70)
    for i,(x,y) in enumerate(((410,92),(500,86),(1030,92))): edelweis(x,y,10,30+i)
    # the gate, the sign, the grilled-corn stall, the snack bench
    papanb(470,112,[('CEMORO LAWANG 6 KM',9.5),('PASURUAN  ·  PROBOLINGGO',6.4)],124,54);papanb(690,92,[('TITIK PANDANG',10),('istirahat dulu, minum dulu',6.6)],118,48,'walnut','yellow')
    warungk(860,985,'JAGUNG BAKAR','jagung · wedang',92,'orange',11,k=('yellow','yellow','orange','leaf'));bench(760,128,62,'oak');bench(600,128,56,'oak')
    g.obj();g.sdf((1002,1032,112,132,0,40),[(cyl((1017,122,0),9,20,1.5,.8,12),('black',.3),1.5),(cyl((1017,122,20),12,2,.6,.8),('terra',1.2),1)]);solid(1008,1026,116,128,22);[g.ball(1009+i*5.4,122-25,2.3,'yellow',4.2,126,sq=1.9) for i in range(4)];g.gr=5;g.obj(0);g.paint(1006,1028,98,104,lambda X,V:(np.hypot((X-1017)/10,(V-101)/2.6)<1,'glow',1.8+2*vn(X*.5,V*.7,3),.9),124);g.gr=0
    signpost(1180,188,[('AWAS KABUT',11),('nyalakan lampu',7.5)],96,'orange');lampug([330,830,1290],192)
    for i in range(22): x=rs.uniform(0,W);edelweis(x,rs.uniform(312,342),7,500+i,(('white','cream'),('yellow','gold'),('lilac','pink'))[i%3])
    for i in range(int(W/12)): tuft(rs.uniform(-10,W+10),rs.uniform(306,346),7,rs.uniform(7,13),('savana','kering','sage')[i%3],1500+i)
    for i,(x,r_) in enumerate(((60,17),(730,13),(1370,18))): batu(x,328,r_,r_*.9,90+i)
# =============================================================== the village on the rim
if NAME=='cemoro':
    langitb();petak(-20,W+20,8,SW0,rumputg(.2));petak(-20,W+20,RD1,D+14,rumputg(.3));petak(-20,W+20,SW0-40,GT1,batua());aspalg()
    g.obj(2);g.front(-20,W+20,0,2,GT1,('abu',.2),False)
    # terraces of leek climbing behind the houses
    for k in range(4):
        y1=54-k*13;z=30+k*26
        for x0,x1 in((-20,330),(1480,2020)): g.obj(2);g.front(x0,x1,z-40,z,y1,lambda X,V,lx,lv,w,h,w3=None:(np.where(vn(X*.05,V*.08,3)+.5*(h2(X//3,V//3,8)-.5)>.66,R('savana'),R('abu')),-.6+.9*(h2(X//15+(V//9%2)*7,V//9,5)-.5)-np.where((V%9==0)|((X+(V//9%2)*7)%15==0),1.1,0),0),False);sayur(x0,x1,y1-12,y1-2,160+k,lambda y,z=z:z)
        solid(-20,330,y1-13,y1,z);solid(1480,2020,y1-13,y1,z)
    for i,(x,h,z) in enumerate(((20,120,100),(96,96,84),(180,130,100),(262,104,84),(1520,110,92),(1600,130,104),(1720,104,92),(1850,128,104),(1960,112,92))): pinus(x,10+i%3,h,20+i,None,('teal','leaf','sage'),z);SOL.pop()
    # the welcome gate, straddling the pavement like a small candi bentar
    def gapura(x,s):
        st=lambda X,V,lx,lv,w,h,w3=None:(np.where(h2(X//17+(V//9%2)*8,V//9,5)>.84,R('terra'),R('abu')),-.1+.8*(h2(X//17+(V//9%2)*8,V//9,6)-.5)-np.where((V%9==0)|((X+(V//9%2)*8)%17==0),1.1,0),0)
        for i,(a,z0,z1) in enumerate(((30,0,16),(25,16,56),(28,56,62),(20,62,82),(23,82,87),(14,87,104),(16,104,108),(8,108,122))): g.obj();g.cube(x if s>0 else x-a,104-a*.3,z0,a,a*.6,z1-z0,st)
        g.ball(x+s*4,104-126,3.4,'gold',4.8,112);solid(min(x,x+s*30),max(x,x+s*30),94,116,110)
    gapura(104,-1);gapura(196,1);g.obj();g.cube(92,101,122,116,5,20,('maroon',-.2),('maroon',.4));g.gr=SIGN;letter('CEMORO LAWANG',150,132,106.4,11,'yellow',6,None,.7);g.gr=0
    rumahw(246,384,'blue','navy','white','terra',330,None,[(260,296)],88,'white',21);rumahw(412,556,'pink','maroon','teal','terra',470,None,[(506,542),(422,446)],94,'cream',22)
    sanggah(590,92,1.05)
    # Pondok Kabut, the wooden cabin
    def dinding(X,V,lx,lv,w,h,w3=None): q=V//13;f=V%13;return full(X,'oak'),.1+.5*(h2(q,X//90,4)-.5)+.5*S(X*.05+q*3+2*vn(X*.02,q,5))*.5-np.where(f<1,1.6,0)+.6*np.cos((f/13-.5)*3)-.3,0
    body(636,864,80,dinding);porch(628,872,F,F+36,10,'oak');g.obj();g.top(628,872,F,F+36,10.1,papan('oak',-.5,10,True),False)
    fdoor(752,62,F,'walnut',10);wind(662,714,34,70,F,'white','maroon');wind(794,842,34,70,F,'white','maroon');wallamp(732,62,F);wallamp(774,62,F)
    g.obj()
    def apit(X,V): u=np.abs(X-750);z=F+38-V;return (z>78)&(u<(218-z)*1.02)&(u>(218-z)*1.02-17),np.where((218-z)*1.02-u<11,R('black'),R('walnut')),np.where((218-z)*1.02-u<11,2.9+.9*(h2(np.floor((z-u*.3)/7),np.floor(u/90),9)-.5)-.9*(np.mod(z-u*.3,7)<1),3.9+.4*S((u+z)*.5))-.4*(X>750)
    def segi(X,V): u=np.abs(X-750);z=F+2-V;return (z>=78)&(u<(182-z)*1.02),'oak',3.+.8*(h2(np.floor(V/6.5),0*X,4)-.5)-1.2*(np.mod(V,6.5)<.7)+.3*S(X*.2)
    g.paint(610,890,F-130,F-70,segi,F+1)
    g.obj();g.paint(590,910,F-180,F-20,apit,F+40);solid(636,864,F-40,F+30,150,70);wind(726,774,96,124,F+1,'white','cream')
    g.obj();g.cube(812,F-30,60,18,14,118,lambda X,V,lx,lv,w,h,w3=None:(full(X,'abu'),.0+.8*(h2(X//11+(V//7%2)*5,V//7,6)-.5)-np.where((V%7==0),1.,0),0));g.obj();g.cube(809,F-33,178,24,20,4,('abu',.5))
    for a in(640,860): pillar(a,F+33,10,80,'walnut',3)
    for a,b in((634,722),(782,866)): rel(a,b,F+34,'oak',30,22,lambda x:0)
    g.obj();g.cube(700,F+39,116,104,4,17,wood('walnut','x',0));g.gr=SIGN;letter('PONDOK KABUT',752,124.5,F+43.4,11,'yellow',6,None,.7);g.gr=0
    for i in range(3): g.obj();g.cube(728,F+36+i*7,0,48,7,10-i*3.3,wood('oak','x',.1),wood('oak','x',.6))
    for i in range(18): g.ball(646+(i%6)*6.3-(i//6)*-3.1,F+22-14-(i//6)*5.5,3.1,'oak',3.4+.3*(i%2),F+24);solid(642,684,F+14,F+26,28)
    # the gap where the whole caldera opens
    for i in range(30): tuft(900+i*10+rs.uniform(-4,4),60+rs.uniform(-6,4),8,11,('savana','kering')[i%2],700+i)
    petak(890,1196,62,SW0,batua(-.7,(26,15)));rel(892,1194,68,'oak',28,28);e=huruf('CEMORO LAWANG',925,128,29,('white','orange','yellow','teal'),'walnut')
    bench(960,92,50,'oak');bench(1130,92,50,'oak');g.obj();g.sdf((1036,1058,78,98,0,52),[(cap((1047,88,0),(1047,88,34),2.2),('metal',.2),1.5),(cyl((1047,88,0),7,3,1,.8),('metal',-.2),1),(cap((1037,90,39),(1058,85,45),4.2,3.2),('navy',.5),2)]);solid(1040,1054,84,93,44)
    # Bu Tumi's warung
    body(1216,1420,108,dinding);porch(1208,1428,F,F+30,8,'terra');fdoor(1314,62,F,'maroon',8);wind(1236,1282,36,68,F,'white','yellow');wind(1346,1402,36,68,F,'white','yellow');rumbia(1196,1440,106,F+36,164,F-24,34,'oak',5);[pillar(a,F+27,8,106,'oak',2.8) for a in(1214,1422)]
    g.obj();g.cube(1240,F+36,111,150,4,20,('maroon',-.2),('maroon',.4));g.gr=SIGN;letter('WARUNG BU TUMI',1315,121,F+40.4,12,'yellow',6,None,.75);g.gr=0;wallamp(1296,58,F);wallamp(1334,58,F)
    table(1240,F+62) if 0 else None;[g.ball(1400+u,F+20-8-v,4.4,c,3.6,F+24) for u,v,c in((0,0,'orange'),(9,0,'leaf'),(4,7,'orange'))]
    # Mbak Narti's stall of warm things
    x0,x1=1462,1600;[pillar(a,94,0,90,'oak',2.6) for a in(x0,x1)];g.obj();g.front(x0,x1,0,84,92,lambda X,V,lx,lv,w,h,w3=None:(np.where((lx//9)%2==0,R('maroon'),R('oak')),-.9+.3*S(lx*.35),0),False);solid(x0,x1,84,92,80)
    g.obj();g.line((x0+2,94-78),(x1-2,94-78),1.8,'metal',4.2,95);[jaket(x0+18+i*21,54,96+i*.1,c) for i,c in enumerate(('pink','cream','maroon','navy','teal','orange'))]
    g.obj();g.cube(x0+4,104,0,x1-x0-8,18,26,wood('teal','x',.1),wood('oak','x',.8));solid(x0+4,x1-4,104,122,28);[topijual(x0+16+i*12,26,112,c) for i,c in enumerate(('rose','navy','gold','teal','maroon'))]
    for i,c in enumerate(('maroon','cream','blue','pink')): g.obj();g.cube(x0+80+i*13,107,26,11,10,5+i%2*2.4,(c,.2),(c,.7));g.front(x0+80+i*13,x0+91+i*13,26.5,28,117.3,('white',.3),False)
    awning(x0-12,x1+12,84,100,92,132,'maroon','cream',18);g.obj();g.cube(x0+12,128,90,114,4,15,wood('walnut','x',0));g.gr=SIGN;letter('SYAL & JAKET',(x0+x1)/2,97.5,132.4,10.5,'yellow',6,None,.7);g.gr=0
    # Pak Kardi's jeeps
    g.obj();g.cube(1650,70,0,92,22,70,plaster('teal','navy',30,.1),('white',0));solid(1650,1742,70,92,74);g.gr=WIN_;g.obj(0);g.front(1660,1712,34,62,92.4,back('cream',-.6,.55,13),False);g.gr=0;g.obj();g.cube(1656,92,30,60,9,4,wood('oak','x',.6));fdoor(1727,58,92,'white',0) if 0 else None;rooftile(1640,1752,70,102,100,66,16,16,'terra',7)
    g.obj();g.cube(1652,100,72,88,4,16,('navy',0),('navy',.5));g.gr=SIGN;letter('SEWA JEEP',1696,80,104.5,12,'yellow',6,None,.75);g.gr=0
    jeepb(1822,104,1,.4,'teal','white');jeepf(1822,104,1,.4,'teal','white','white');solid(1762,1884,90,122,70);jeepb(1936,140,-1,1.,'orange','cream');jeepf(1936,140,-1,1.,'orange','cream','cream');solid(1878,1998,126,158,70)
    papanb(1772,70,[('BERANGKAT 03.30',8),('jangan telat, matahari ga nunggu',5.2)],104,58,'walnut','yellow')
    lampug([392,612,1204,1446,1630],186)
    for i in range(int(W/11)): tuft(rs.uniform(-10,W+10),rs.uniform(306,346),7,rs.uniform(7,13),('savana','kering','sage')[i%3],1500+i)
    for i in range(26): x=rs.uniform(0,W);(bungar(x,rs.uniform(318,344),9,520+i) if i%3==0 else edelweis(x,rs.uniform(314,344),7,500+i,(('white','cream'),('yellow','gold'))[i%2]))
    for i in range(5): g.obj(0);g.line((60+i*80,-1),(61+i*80,-1),.1,'ink',1,1)
# =============================================================== the sunrise terrace
if NAME=='penanj':
    langitb();petak(-20,W+20,44,D+14,tanahp(-.9));petak(40,W-40,60,D+14,batua(-.8,(28,16)))
    for i in range(70): x=rs.uniform(-10,W+10);tuft(x,48+rs.uniform(-4,5),8,rs.uniform(8,14),('savana','kering','sage')[i%3],700+i)
    # a compass of stones in the middle of the floor, a worn band by the railing
    def mata_angin(X,Y,lx,lv,w,h,w3=None):
        x=X/K-656;y=(Y/K-212)*1.75;d=np.hypot(x,y);a=np.arctan2(y,x);r,t,e=batua(-.8,(28,16))(X,Y,lx,lv,w,h);st=np.abs(np.mod(a*4/pi+.5,1)-.5)*2;L_=np.where(np.mod(np.round(a*4/pi),2)==0,86,58);b=d<L_*(1-st*1.02)+6;r=np.where(d<98,np.where(d>92,R('abu'),np.where(b,np.where(np.mod(a*4/pi,1)<.5,R('terra'),R('cream')),R('vulkan'))),r);t=np.where(d<98,np.where(d>92,.3,np.where(b,-.7,-.5))+.5*(h2(X//6,Y//4,5)-.5)+.3*(h2(X,Y,6)-.5)-.8*(np.abs(d-92)<1),t);return r,t,0
    petak(548,764,150,274,mata_angin);petak(56,1244,68,80,batua(-1.5,(14,7)))
    rel(56,1244,66,'oak',30,30)
    # the platform sign
    for a in(330,512): g.obj();g.cube(a,86,0,9,8,76,batua(.1,(9,8)),('abu',.5))
    g.obj();g.cube(318,88,46,216,6,32,wood('walnut','x',0,11),wood('walnut','x',.7));g.gr=SIGN;letter('PENANJAKAN 1',426,68,94.5,15,'yellow',6,None,.7);g.gr=0;letter('2.770 mdpl',426,54,94.5,10,'white',5.6);solid(326,522,86,96,78)
    # coffee stall and a wardrobe of blankets on the right, little prayer room on the left
    warungk(1020,1160,'KOPI PUNCAK','kopi · jahe · mie',104,'maroon',21,'oak',('walnut','orange','yellow','cream'));[stool(1046+i*34,160,c) for i,c in enumerate(('maroon','teal','orange','navy'))]
    g.obj();g.sdf((1176,1206,98,118,0,44),[(cyl((1191,108,0),10,18,1.5,.8,12),('abu',.0),1.5),(cyl((1191,108,18),11,13,2,.8,9),('metal',.3),2),(ell((1191,108,33),(4,3,2)),('black',.3),2)]);solid(1180,1202,102,114,32);g.gr=5;g.obj(0);g.paint(1183,1199,97,106,lambda X,V:(np.hypot((X-1191)/7,(V-102)/3.4)<1,'glow',1.6+2.4*vn(X*.5,V*.7,3),.95),117);g.gr=0
    body(96,216,70,plaster('teal','navy',26,.1),108);rooftile(84,228,72,132,104,92,24,24,'black',31);fdoor(188,54,108,'walnut',0);wind(112,152,30,58,108,'white','cream');g.obj();g.cube(106,131,74,88,4,14,('navy',0));letter('MUSHOLA',150,81,135.4,9.5,'white',5.8)
    # a lattice mast, leaning telescopes, long benches
    for i in range(12): z=i*17;w=15-i*.95;w2=w-.95;[g.line((262+s*w,112-z),(262+s*w2,112-z-17),1.8,'maroon' if i%2 else 'white',3.6,112) for s in(-1,1)];g.line((262-w,112-z),(262+w2,112-z-17),1.,'metal',3.8,112.2);g.line((262+w,112-z),(262-w2,112-z-17),1.,'metal',3.3,112.1)
    g.gr=BULB;g.ball(262,112-207,2.6,'maroon',6,113,1);g.gr=0;solid(246,278,106,114,120)
    for x in(590,930): g.obj();g.sdf((x-15,x+17,80,102,0,54),[(cap((x,92,0),(x,92,36),2.4),('metal',.2),1.5),(cyl((x,92,0),8,3,1,.8),('metal',-.2),1),(cap((x-10,88,44),(x+12,96,40),4.6,3.4),('navy',.5),2),(ell((x,92,37),(3,3,3)),('gold',.2),2)]);solid(x-7,x+7,88,98,46)
    for x in(476,836): bench(x,176,92,'oak')
    for x in(360,656,952): bench(x,250,104,'walnut')
    lampug([250,800,1216],206)
    for i,(x,h) in enumerate(((-4,170),(34,140),(70,176),(1236,160),(1272,184),(1310,150))): pinus(x,92+(i*17)%30,h,40+i)
    pinus(18,210,190,71);pinus(1288,216,196,72)
    for i in range(30): x=rs.choice([rs.uniform(-10,90),rs.uniform(1210,1310)]);(edelweis if i%2 else bungar)(x,rs.uniform(120,330),8,500+i)
    for i in range(70): tuft(rs.uniform(-10,W+10),rs.uniform(318,346),7,rs.uniform(7,13),('savana','kering','sage')[i%3],1500+i)
    for i,(x,r_) in enumerate(((120,16),(520,12),(1130,17))): batu(x,330,r_,r_*.9,90+i)
# =============================================================== the campsite under the pines (fictional)
if NAME=='kemah':
    langitb();petak(-20,W+20,44,D+14,rumputg(.28))
    def setapak(X,Y,lx,lv,w,h,w3=None): r,t,e=rumputg(.28)(X,Y,lx,lv,w,h);x=X/K;y=Y/K;m=(np.abs(y-236-16*S(x*.006)-5*vn(x*.03,0*x,3))<17+5*vn(x*.05,y*.1,4))|(np.hypot((x-650)/112,(y-158)/42)+.12*(vn(x*.06,y*.1,8)-.5)<1);q=tanahp(-.9)(X,Y,lx,lv,w,h);return np.where(m,q[0],r),np.where(m,q[1],t),0
    petak(-20,W+20,58,D+14,setapak)
    for i in range(80): x=250+i*10+rs.uniform(-4,4);tuft(x,50+rs.uniform(-6,6),8,rs.uniform(9,15),('savana','kering')[i%2],700+i)
    rel(250,1060,62,'oak',26,30)
    # straw pads where the tents go up
    for x in(470,830): g.obj(3);g.paint(x-66,x+66,104,160,lambda X,V,x=x:(np.hypot((X-x)/62,(V-132)/25)+.06*(vn(X*.2,V*.3,5)-.5)<1,'kering',2.3+1.1*(h2(np.floor(X*1.5),np.floor(V*.8),4)-.5)+.5*S(X*.6+V*.3)),.3+132) if 0 else g.top(x-62,x+62,110,156,.25,lambda X,Y,lx,lv,w,h,w3=None,x=x:(np.where(np.hypot((X/K-x)/62,(Y/K-133)/23)<1-.08*vn(X*.1,Y*.1,3),R('kering'),R('savana')),-1.+1.3*(h2(X//3,Y,4)-.5)+.4*S(X*.3+Y*.2),0),False)
    # the ring of stones and three logs to sit on
    for i in range(13): a=i*2*pi/13;batu(650+21*np.cos(a),158+11*np.sin(a),5.4,6.5,20+i);SOL.pop()
    g.obj(0);g.top(634,666,150,166,.3,lambda X,Y,lx,lv,w,h,w3=None:(np.where(np.hypot((X/K-650)/15,(Y/K-158)/7.6)<1,R('black'),R('vulkan')),-1.4+.7*(h2(X,Y,4)-.5),0),False);solid(628,672,149,168,9)
    def kayu(x,y,l,sd):
        g.obj();g.sdf((x-l-6,x+l+6,y-9,y+9,0,18),[(cap((x-l,y,7.5),(x+l,y,7.5),7.4),lambda X,V,lx,lv,w,h,w3:(np.where(np.abs(w3[0]-x)>l+1.5,R('oak'),R('walnut')),np.where(np.abs(w3[0]-x)>l+1.5,.3+.7*S(np.hypot(w3[1]-y,w3[2]-7.5)*2.2),.1+.6*S(w3[0]*.1+np.arctan2(w3[1]-y,w3[2]-7.5)*9+3*vn(w3[0]*.05,w3[2]*.1,sd))),0),1)]);solid(x-l,x+l,y-5,y+5,13)
    kayu(560,150,25,1);kayu(740,150,25,2);kayu(650,116,40,3)
    # wood pile, water tap, food table, notice board, clothes line, the star corner
    for r_ in range(4):
        for i in range(6-r_): g.obj();g.sdf((290+i*9+r_*4.5-5,300+i*9+r_*4.5,92,116,r_*8,r_*8+10),[(cap((294.5+i*9+r_*4.5,94,4.6+r_*7.6),(294.5+i*9+r_*4.5,113,4.6+r_*7.6),4.3),lambda X,V,lx,lv,w,h,w3,i=i,r_=r_:(np.where(w3[1]>112.5,R('oak'),R('walnut')),.2+.7*S(np.hypot(w3[0]-294.5-i*9-r_*4.5,w3[2]-4.6-r_*7.6)*2.4)*(w3[1]>112.5),0),1)])
    solid(288,346,94,116,32)
    papanb(196,104,[('KEMAH BINTANG',10.5),('api dijaga, sampah dibawa pulang',5.)],112,54);papanb(1106,108,[('TITIK BINTANG',10)],96,48,'walnut','yellow')
    g.obj();g.sdf((388,412,90,112,0,42),[(box((400,99,16),(3,3,16),1),('abu',.1),1),(cap((400,101,29),(400,108,27),1.4),('metal',.4),2),(cyl((400,104,0),11,5,1.5,.7),('abu',.3),1)]);solid(390,410,94,110,34)
    g.obj();g.cube(926,104,22,74,20,3,wood('oak','x',.3),wood('oak','x',.8));[g.cube(a,b,0,3,3,22,wood('walnut','z',0)) for a in(929,994) for b in(105,120)];solid(926,1000,104,124,26);[cup(940+i*13,113,25) for i in range(2)];g.obj();g.sdf((966,992,106,122,25,42),[(cyl((979,114,25),9,11,2,.8),('metal',.2),2.5),(cyl((979,114,36),9.6,1.6,.6,.8),('metal',.6),2),(ell((979,114,39),(2,2,1.6)),('black',.3),2)])
    g.obj();g.sdf((1034,1064,92,118,0,62),[(cap((1049,105,34),(1049+a,105+b,0),1.5,1.1),wood('oak','z',.2),1) for a,b in((-11,6),(11,6),(0,-9))]+[(cap((1036,105,31),(1060,105,52),3.8,5.2),('white',.2),2.5),(torus((1058,105,50),5,1,0),('navy',.3),2),(ell((1049,105,36),(3,3,3)),('navy',.5),2)]);solid(1040,1058,98,112,48)
    tikar(1120,182,104,46,'navy','maroon');tikar(1120,182,96,40,'maroon','gold') if 0 else None
    for a in(1172,1276): g.obj();g.sdf((a-4,a+4,126,134,0,60),[(cap((a,130,0),(a,130,58),2.2),wood('walnut','z',.1),1)])
    g.obj(0);g.line((1172,130-54),(1276,130-54),.8,'cream',4,131);[jaket(1192+i*24,32,132+i*.1,c,.9) for i,c in enumerate(('teal','orange'))];SOL.append((1168,1280,128,132,40))
    lampug([232,1000],206)
    for i,(x,y,h) in enumerate(((-6,70,188),(40,84,160),(84,66,196),(132,80,168),(176,62,150),(224,60,132),(1078,60,138),(1124,66,172),(1168,74,190),(1216,62,170),(1262,78,200),(1308,68,180),(20,150,210),(1290,212,214),(74,122,150))): pinus(x,y,h,80+i)
    for i,(x,r_) in enumerate(((330,19),(540,12),(880,15),(1060,20))): batu(x,rs.uniform(286,322),r_,r_*.8,90+i)
    for i in range(44): x=rs.uniform(0,W);y=rs.choice([rs.uniform(70,110),rs.uniform(276,344)]);(edelweis if i%3 else bungar)(x,y,8,500+i) if not(300<x<1080 and y<110) else None
    for i in range(190): x=rs.uniform(-10,W+10);tuft(x,rs.choice([rs.uniform(176,212),rs.uniform(262,346),rs.uniform(290,346)]),6,rs.uniform(6,12),('savana','kering','sage')[i%3],1500+i)
# =============================================================== the sand sea at the foot of the crater
def kudab(x,y,f=1): pass
if NAME=='kawah':
    langitb();petak(-20,W+20,14,D+14,pasirv(.5))
    def jejakb(X,Y,lx,lv,w,h,w3=None):
        r,t,e=pasirv(.35)(X,Y,lx,lv,w,h);y=Y/K;x=X/K
        for c in(228,240,262,274): d=np.abs(y-c-3*S(x*.008)-1.5*vn(x*.03,0*x,3));m=d<3.1;t=np.where(m,t-.55+.5*(np.mod(x+y*2,5)<1.6),t);t=np.where((d>3.1)&(d<4.2),t+.5,t)
        return r,t,e
    petak(-20,W+20,206,302,jejakb)
    # Pura Luhur Poten: dark andesite walls, split gate, a tiered meru. Nobody is asked to do more than look and be quiet
    bt=lambda X,V,lx,lv,w,h,w3=None:(np.where(h2(X//19+(V//10%2)*9,V//10,5)>.90,R('terra'),R('abu')),-.5+.8*(h2(X//19+(V//10%2)*9,V//10,6)-.5)-np.where((V%10==0)|((X+(V//10%2)*9)%19==0),1.,0)+.3*(vn(X*.05,V*.05,7)-.5)-.8*np.clip(1-lv/16,0,1)*(vn(X*.06,V*.1,9)>.5),0)
    def tembok(x0,x1,y,h=34):
        g.obj();g.cube(x0,y-8,0,x1-x0,9,h,bt,('abu',.2));g.obj();g.cube(x0-2,y-10,h,x1-x0+4,13,4,('abu',.3),('abu',.8));solid(x0,x1,y-8,y+1,h+4)
        for a in np.arange(x0+18,x1-8,46): g.obj();g.cube(a-4,y-6,h+4,8,7,7,bt);g.ball(a,y-h-14,2.6,'abu',4,y)
    petak(238,672,40,118,batua(-1.,(20,11)))
    tembok(232,680,44,30)
    def meru(x,y,n,w0):
        z=0;g.obj();g.cube(x-w0*.55,y-w0*.34,0,w0*1.1,w0*.5,16,bt,('abu',.4));z=16;g.obj();g.cube(x-w0*.32,y-w0*.2,z,w0*.64,w0*.3,26,wood('walnut','x',-.1,6));g.gr=0;g.obj(0);g.front(x-5,x+5,z+1,z+21,y+w0*.1+.3,('gold',-.4));z+=24
        for i in range(n): w=w0*(1-i*.13);rumbia(x-w*.62,x+w*.62,z,y+w*.26,z+15,y-w*.02,w*.34,'black',40+i);z+=15;(g.obj(),g.cube(x-w*.2,y-4,z-2,w*.4,6,7,wood('walnut','x',0))) if i<n-1 else None;z+=5
        g.ball(x,y-z+3,3,'gold',4.8,y+2);g.line((x,y-z+2),(x,y-z-8),1.4,'gold',4.8,y+2);solid(x-w0*.5,x+w0*.5,y-w0*.3,y+w0*.2,z)
    meru(330,92,5,62);meru(560,90,3,52)
    for x in(420,470,628): sanggah(x,92,.95,('yellow','white','yellow')[(x//50)%3])
    tembok(232,410,122,32);tembok(500,680,122,32)
    def candib(x,s):
        for a,z0,z1 in((34,0,18),(28,18,66),(32,66,73),(23,73,98),(26,98,104),(16,104,124),(19,124,129),(9,129,148)): g.obj();g.cube(x if s>0 else x-a,126-a*.34,z0,a,a*.5,z1-z0,bt)
        g.ball(x+s*4,126-152,3.2,'gold',4.6,130);solid(min(x,x+s*34),max(x,x+s*34),114,130,130)
    candib(436,-1);candib(474,1)
    for x in(394,516): g.line((x,132),(x,132-78),1.3,'oak',3.6,132);g.obj();g.paint(x-16,x+16,132-92,132-72,lambda X,V,x=x:((lambda u,v:(v>u*u*8)&(v<10+1.4*np.abs(S(X*.8))))((X-x)/16,V-40),np.where(V-40>8.6,R('white'),R('yellow')),4.1-.05*(X-x)),133)
    papanb(590,146,[('PURA LUHUR POTEN',8.4),('mohon tenang dan sopan',5.4)],116,48,'walnut','yellow')
    # horse rail, straw and a trough
    for a in(786,846,906): g.obj();g.sdf((a-4,a+4,112,120,0,34),[(cap((a,116,0),(a,116,30),2.4),wood('walnut','z',.1),1)])
    g.line((786,116-27),(906,116-27),3,'oak',3.7,117);solid(784,908,113,119,30);g.obj();g.cube(812,122,0,56,16,11,wood('oak','x',.1,6),('teal',-.6));solid(812,868,122,138,12)
    for i in range(60): a,b=rs.uniform(-26,26),rs.uniform(-7,5);g.obj(3);g.line((946+a-4,128+b-abs(rs.uniform(0,7))),(946+a+4,127+b-rs.uniform(0,7)),.8,'kering',3.2+rs.uniform(-.6,1),130+b)
    papanb(742,112,[('KUDA KE TANGGA',8.6),('Pak Ponidi',6)],104,46)
    # where the jeeps wait
    papanb(1016,104,[('PARKIR JEEP',10)],96,46,'walnut','yellow')
    for x,f,a,b in((1122,1,'blue','white'),(1252,-1,'sage','cream')): jeepb(x,118,f,x*.1,a,b);jeepf(x,118,f,x*.1,a,b,'white' if f>0 else 'cream');solid(x-60,x+62,104,136,70)
    warungk(1338,1440,'WEDANG PASIR','bakso · jahe',98,'teal',51,'oak',('orange','maroon','yellow','leaf'))
    # the flank of the crater itself, right behind the stairs
    def lerengk(X,V):
        e=np.interp(X,[1290,1360,1450,1540,1640,1740],[0,20,92,150,178,186])+5*(vn(X*.04,0*X,3)-.5);z=56-V;gl=np.abs(np.mod((X-1290)*.022-z*.0045+.7*vn(X*.013,V*.012,5),1)*2-1);gl2=np.abs(np.mod(X*.07-z*.012+1.1*vn(X*.03,V*.02,6),1)*2-1);b=vn(V*.05+1.3*vn(X*.01,V*.02,8),X*.004,7)+.34*(h2(np.floor(X*2)//2,np.floor(V*2)//2,11)-.5)
        return (z>-4)&(z<e-10*(1-gl)*(e>40)),np.where(b>.62,R('abu'),R('vulkan')),2.9+1.3*(gl-.5)+.5*(gl2-.5)+.5*(h2(np.floor(X*2),np.floor(V*2),4)-.5)+.7*np.exp(-np.maximum(e-z,0)/5)-.5*np.exp(-np.maximum(z,0)/14),0,(.5*np.cos((X-1290)*.022*pi*2),.6,.6)
    g.gr=9;g.obj(0);g.paint(1290,W+20,-140,62,lerengk,20);g.gr=0
    # the foot of the long stairs
    for i in range(20):
        y=150-i*5.2;z=i*7.2;w=34-i*.55;g.obj();g.cube(1580-w,y-5.6,0 if i==0 else z-8,2*w,5.8,8 if i else 7,('abu',-.2),batua(.1,(13,7)))
    for s in(-1,1):
        g.obj()
        for i in range(0,20,3): y=150-i*5.2;z=i*7.2;w=34-i*.55;g.line((1580+s*w,y-z-5),(1580+s*w,y-z-27),2,'yellow',3.8,y+1)
        g.line((1580+s*34,150-27),(1580+s*23.5,150-19*12.4-27),2.4,'yellow',4.4,152)
    solid(1536,1624,46,146,150);papanb(1484,126,[('TANGGA KAWAH',9),('250 anak tangga',6.4)],96,50)
    for x in(1508,1652): batu(x,118,22,34,x)
    for i in range(26): batu(rs.uniform(0,W),rs.choice([rs.uniform(60,100),rs.uniform(306,342)]),rs.uniform(4,15),rs.uniform(4,13),200+i) if 0 else None
    for i,(x,y,r_,h) in enumerate(((60,80,26,24),(150,110,14,13),(206,86,10,9),(730,74,18,16),(1306,84,13,11),(90,318,20,16),(420,330,13,10),(760,322,24,20),(1120,334,15,12),(1400,320,21,17),(1660,330,17,14))): batu(x,y,r_,h,200+i)
    for i in range(46): x=rs.uniform(0,W);y=rs.choice([rs.uniform(52,70),rs.uniform(308,344)]);tuft(x,y,6,rs.uniform(6,11),('kering','sage')[i%3==0],1500+i) if not 220<x<700 or y>300 else None
# =============================================================== the stairs, and the rim above the smoke
if NAME=='bibirk':
    langitb();X0=620
    # the far wall of the crater, sulphur and steam below
    g.gr=9;g.obj(0)
    rim=lambda X:np.where(X<X0,1e4,-58-26*S((X-X0)*.0031+.5)-9*S(X*.014)-4*vn(X*.05,0*X,3)-70*np.clip((X0+90-X)/90,0,1)**2*-1)
    def dalam(X,V):
        m=(X>X0-4)&(V>rim(X));d=V-rim(X);a=np.clip(d/230,0,1);gl=np.abs(np.mod((X-X0)*.021*(1+.35*a)+.9*vn(X*.012,V*.01,5)+.3*S(V*.02),1)*2-1);gl2=np.abs(np.mod((X-X0)*.071+1.2*vn(X*.03,V*.02,6),1)*2-1)
        band=vn(V*.05+1.5*vn(X*.01,V*.02,8),X*.004,7);band=band+.34*(h2(np.floor(X*2)//2,np.floor(V*2)//2,11)-.5);r=np.where(band>.60,R('abu'),R('vulkan'));r=np.where((a>.42)&(vn(X*.03,V*.05,9)>.62),R('gold'),r);r=np.where((a>.5)&(vn(X*.05,V*.07,10)>.70),R('kering'),r);t=3.5-1.9*a+1.1*(gl-.5)+.5*(gl2-.5)+.5*(h2(np.floor(X*2),np.floor(V*2),4)-.5)+1.1*np.exp(-np.maximum(d,0)/5.);return m,r,t,0,(.55*np.cos((X-X0)*.021*pi*2)*.6,.55,.6)
    g.paint(X0-4,W+20,-170,230,dalam,-52);g.gr=0
    # the outer slope, painted as one leaning sheet: z follows the path, y runs forward
    def lereng(x0,x1,ya,yb,mt,dz=lambda x,y:0*x,n=(0,0,1)):
        X,Y=np.meshgrid(np.arange(int(x0*K),int(x1*K)),np.arange(int(ya*K),int(yb*K)));z=hg(X/K,Y/K)+dz(X/K,Y/K);s=np.gradient(z,axis=1)*K;q=np.sqrt(1+s*s);r,t,e=mat(mt,X,Y,X-int(x0*K),Y-int(ya*K),0,int((yb-ya)*K));t=t+light(0,0,1)-1.1*np.abs(s)/q;g.put(X,np.round(Y-z*K).astype(int),z,(-s/q,0*s,1/q),r,t,e)
    Ya,Yb=150,214
    # front face below the path, falling away out of the picture
    def muka(X,V,lx,lv,w,h,w3=None): x=X/K;v=V/K;gl=np.abs(np.mod(x*.017+.8*vn(x*.015,v*.01,5)+.0016*(x-700)*(300-v)*.02,1)*2-1);gl2=np.abs(np.mod(x*.06+1.2*vn(x*.04,v*.02,6),1)*2-1);b=vn(v*.05+1.2*vn(x*.01,v*.02,8),x*.003,7)+.36*(h2(X//2,V//2,11)-.5);r=np.where(b>.66,R('abu'),R('vulkan'));return r,-1.+1.2*(gl-.5)+.5*(gl2-.5)+.5*(h2(X,V,4)-.5),0
    for x in range(-20,W+20,2): z=float(hg(x+1,0));g.obj(0) if x==-20 else None;g.front(x,x+2,-180,z,Yb,muka,False,(0,.75,.65))
    g.obj(0);lereng(-20,W+20,Ya,Yb,pasirv(.2,-.9))
    # the concrete steps
    st=lambda X,Y,lx,lv,w,h,w3=None:(R('abu')+0*X,-.5-1.9*(np.mod(X,13)<2)+.8*((np.mod(X,13)>=2)&(np.mod(X,13)<4))+.5*(vn(X*.04,Y*.05,3)-.5)+.35*(h2(X,Y,5)-.5)-.7*(vn(X*.03,Y*.06,9)>.72),0)
    g.obj(2);lereng(126,566,164,202,st,lambda x,y:0*x+1.2)
    def rail(x0,x1,y,rn='yellow',h=30,s=30):
        P=np.arange(x0,x1+1,s)
        for a in P: g.obj();z=float(hg(a,y));g.sdf((a-3,a+3,y-3,y+3,z-1,z+h+3),[(cap((a,y,z),(a,y,z+h),1.7),(rn,.1),1.5)])
        g.obj()
        for a,b in zip(P[:-1],P[1:]):
            for k in(.5,1.): g.line((a,y-float(hg(a,y))-h*k),(b,y-float(hg(b,y))-h*k),2.2,rn,4.2,y+1)
        solid(x0,x1,y-2,y+1.5,400)
    rail(126,576,162)
    # on the rim: a concrete fence on the crater side, offerings, a rest bench, a wooden board
    for a in np.arange(624,1478,34): z=float(hg(a,154));g.obj();g.cube(a-3,151,z,6,5,27,('abu',.2),('white',.2))
    for a in np.arange(624,1444,34):
        for k in(13,23): g.line((a,154-float(hg(a,154))-k),(a+34,154-float(hg(a+34,154))-k),2.6,'abu',4.,156)
    solid(618,1482,150,156,400);solid(1478,1520,140,230,400);solid(-20,8,140,230,400)
    def diatas(f,x,y): 
        """paint something standing on the slope by lifting the origin"""
        z=int(round(float(hg(x,y))*K));g.oy-=z;a=g.Z.copy();g.Z=g.Z-z/K;n=len(SOL);f();g.Z=g.Z+z/K;g.oy+=z
        for i in range(n,len(SOL)): SOL[i]=SOL[i][:4]+(400,)
    diatas(lambda:papanb(690,160,[('BIBIR KAWAH BROMO',8.6),('2.329 mdpl',6.4)],118,50,'walnut','yellow'),690,160)
    diatas(lambda:bench(890,166,58,'oak'),890,166);diatas(lambda:bench(1236,166,58,'oak'),1236,166)
    def sesaji(): g.obj();g.cube(1048,158,0,44,14,20,batua(.1,(12,7)),('abu',.6));[g.ball(1054+i*6.5,165-22-(i%2)*3,3,c,4,172) for i,c in enumerate(('yellow','orange','leaf','pink','white','yellow'))];g.obj();g.paint(1046,1094,172-16,172-4,lambda X,V:(V<172-5+1.2*S(X*.7),'yellow',3.7+.5*S(X*.9)),173);solid(1046,1094,156,173,24)
    diatas(sesaji,1070,166)
    for i,(x,y,r_) in enumerate(((40,206,12),(96,160,9),(600,208,11),(760,210,8),(980,211,10),(1140,210,7),(1330,209,12),(1440,206,9))): diatas(lambda:batu(x,y,r_,r_*.8,300+i),x,y)
    for i in range(18): x=rs.uniform(610,1470);diatas(lambda:edelweis(x,212,6,500+i),x,212)
    Hhi[:]=0;Hlo[:]=0;MINY=140
# =============================================================== the whispering sands
if NAME=='pasirb':
    langitb()
    def riakb(X,Y,lx,lv,w,h,w3=None):
        r,t,e=pasirv(1.)(X,Y,lx,lv,w,h);x=X/K;y=Y/K;dn=vn(x*.006,y*.012,61);t=t+1.5*(dn-.5)+.9*np.clip(np.abs(vn(x*.011+.4*vn(x*.03,y*.02,62),y*.022,63)-.5)*-9+1,0,1);return r,t,e
    petak(-20,W+20,8,D+14,riakb)
    # low dunes with a bright crest
    def gumuk(x0,x1,y,h,sd):
        def f(X,V): u=(X-x0)/(x1-x0);e=h*np.sin(np.clip(u,0,1)**.8*pi)*(1+.15*(vn(X*.03,0*X,sd)-.5));z=y-V;c=S((z*1.1+X*.03+3*vn(X*.02,V*.06,sd))*1.25);return (u>0)&(u<1)&(z>0)&(z<e),np.where(vn(X*.05,V*.09,sd+2)+.6*(h2(np.floor(X*2),np.floor(V*2),sd+4)-.5)>.78,R('abu'),R('vulkan')),3.5+1.2*np.clip(1-(e-z)/3,0,1)-1.0*np.clip((e-z-1)/9,0,1)*np.clip((u-.45)*3,0,1)-.3*(1-z/np.maximum(e,1))+.45*c+.35*(h2(np.floor(X*2),np.floor(V*2),sd)-.5),0,(.45-.9*u,.35,.8)
        g.obj(3);g.paint(x0,x1,y-h*1.2,y+1,f,y)
    for i,(a,b,y,h) in enumerate(((-60,420,40,24),(360,900,34,18),(820,1400,42,26),(1330,1780,36,20),(120,560,74,15),(1040,1420,78,13))): gumuk(a,b,y,h,70+i)
    for i,(x,y,r_,h) in enumerate(((180,96,30,30),(216,104,18,14),(1210,92,42,40),(1262,104,24,18),(1160,102,18,15),(640,84,13,10),(1560,90,20,17),(70,324,26,20),(520,336,14,11),(980,326,18,15),(1480,330,30,23))): batu(x,y,r_,h,200+i)
    papanb(360,112,[('PASIR BERBISIK',11),('diam sebentar, dengarkan',5.8)],122,54)
    # a driftwood swing, out in the middle of nothing
    for a in(760,876): g.obj();g.sdf((a-16,a+16,108,136,0,112),[(cap((a-9,122,0),(a,122,106),3.,2.4),wood('walnut','z',.2),1),(cap((a+9,122,0),(a,122,106),3.,2.4),wood('walnut','z',.0),1)]);solid(a-10,a+10,118,126,100)
    g.obj();g.sdf((746,890,116,128,98,112),[(cap((750,122,104),(886,122,104),3.2),wood('walnut','x',.3),1.5)])
    for a in(796,840): g.line((a,122-102),(a,122-20),1.3,'cream',4.,123)
    g.obj();g.cube(788,116,18,60,12,3.4,wood('oak','x',.4),wood('oak','x',.9));SOL.append((786,850,118,126,22))
    # one brave shrub, tyre tracks, footprints for two
    for x,y,s in((600,150,1),(1420,140,2),(980,96,3)): [g.line((x,y),(x+a,y-b),1.3,'walnut',3,y) for a,b in((-9,17),(7,21),(13,12),(-14,9))];shrub(x,y-9,15,9,'sage',600+s,40);SOL.pop()
    def jejakb(X,Y,lx,lv,w,h,w3=None):
        r,t,e=riakb(X,Y,lx,lv,w,h);y=Y/K;x=X/K
        for c in(232,244,266,278): d=np.abs(y-c-5*S(x*.006+1)-2*vn(x*.03,0*x,3));m=d<3.1;t=np.where(m,t-.55+.5*(np.mod(x+y*2,5)<1.6),t);t=np.where((d>3.1)&(d<4.2),t+.5,t)
        return r,t,e
    petak(-20,W+20,214,300,jejakb)
    for i in range(17):
        for dy in(0,13): g.obj(0);x=930+i*15+(3 if dy else 0);y=168+dy+6*S(i*.4)+(i%2)*4;g.paint(x-3.2,x+3.2,y-1.8,y+1.8,lambda X,V:(np.hypot((X-x)/3,(V-y)/1.5)<1,'vulkan',1.3),.2+y,True,(0,0,1))
    for i in range(20): tuft(rs.uniform(0,W),rs.uniform(312,344),5,rs.uniform(6,10),'kering',1500+i)
# =============================================================== the savanna and its round green hills
if NAME=='savana':
    langitb();petak(-20,W+20,12,D+14,rumputg(.22))
    def tanjak(x0,x1,ya,yb):
        """ground over the climbable hills: sampled finer than the screen so steep fronts stay whole"""
        X,Y=np.meshgrid(np.arange(int(x0*K),int(x1*K)),np.arange(ya*K,yb*K,.34));x=X/K;y=Y/K;z=hg(x,y);e=.5;gx=(hg(x+e,y)-hg(x-e,y));gy=(hg(x,y+e)-hg(x,y-e));q=np.sqrt(1+gx*gx+gy*gy);r,t,em=rumputg(.20)(X,np.floor(Y).astype(int),0,0,0,0);m=z>.15;n=(-gx/q,-gy/q,1/q);t=t+light(n[0],n[1]*-1*-1,n[2])
        g.obj(3);g.put(X[m],np.round(Y-z*K).astype(int)[m],z[m],[v[m] for v in n],r[m],t[m])
    for cx,cy,rx,ry,t_ in TG['bukit']: tanjak(cx-rx,cx+rx,int(cy-ry),int(cy+ry))
    def setapak(x0,x1,f,w,sd):
        X,Y=np.meshgrid(np.arange(int(x0*K),int(x1*K)),np.arange(60*K,330*K,.5));x=X/K;y=Y/K;m=np.abs(y-f(x)-5*vn(x*.03,0*x,sd))<w+4*vn(x*.06,y*.1,sd+1);X,Y,x,y=X[m],Y[m],x[m],y[m];z=hg(x,y);r,t,e=tanahp(-.9)(X,np.floor(Y).astype(int),0,0,0,0);g.obj(0);g.put(X,np.round(Y-z*K).astype(int),z+.3,(0,0,1),r,t+light(0,0,1))
    setapak(-20,W+20,lambda x:250+10*S(x*.005),15,3)
    for i in range(46):
        x=rs.uniform(0,W);tuft(x,16+rs.uniform(-2,6),8,rs.uniform(10,17),('savana','kering')[i%2],700+i)
    # flower drifts
    for k,(cx,cy,rx,ry,cs) in enumerate(((250,150,100,40,('lilac','pink','lilac')),(1540,140,120,44,('yellow','gold','white')),(640,120,70,24,('white','cream','pink')),(1180,120,60,20,('lilac','white','lilac')))):
        for i in range(34): a=rs.uniform(0,2*pi);q=np.sqrt(rs.rand());bungar(cx+np.cos(a)*q*rx,cy+S(a)*q*ry,7,800+k*40+i,cs) 
    papanb(430,92,[('SAVANA BROMO',10.5),('injak jalannya, jangan bunganya',5.2)],120,54);papanb(1120,92,[('BUKIT TELETUBBIES',9.6)],122,48,'walnut','yellow')
    # a lone tree, a fallen log, a picnic corner, a fence
    tree(700,112,64,40,30,'sage',9,300);g.obj();g.sdf((1400,1480,196,216,0,17),[(cap((1410,206,7),(1470,206,7),6.6),lambda X,V,lx,lv,w,h,w3:(np.where(vn(w3[0]*.1,w3[2]*.3,4)+.5*(h2(X,V,5)-.5)>.72,R('savana'),R('walnut')),.2+.5*S(np.arctan2(w3[1]-206,w3[2]-7)*8+w3[0]*.1),0),1)]);solid(1404,1476,201,211,13)
    rel(1560,W-20,92,'oak',26,28);rel(20,160,92,'oak',26,28);bench(560,112,58,'oak')
    lampug([],196)
    for i,(x,y,r_,h) in enumerate(((120,110,15,12),(1390,106,17,14),(420,326,18,14),(1060,336,13,10),(1620,322,22,17))): batu(x,y,r_,h,200+i)
    for i in range(44): x=rs.uniform(0,W);(edelweis if i%3 else bungar)(x,rs.uniform(300,344),8,500+i)
    for i in range(260):
        x=rs.uniform(-10,W+10);y=rs.choice([rs.uniform(50,226),rs.uniform(276,346)]);z=float(hg(x,y));z and None;r_=rs.uniform(7,14)
        if z<1: tuft(x,y,6,r_,('savana','kering','savana')[i%3],1500+i)
        else:
            g.obj(3)
            for j in range(5): a=rs.uniform(-3,3);g.leaf(x+a,y-z,-pi/2+rs.uniform(-.6,.6),r_*.8,.9,'savana',3.6+rs.uniform(-.6,.6),y+.02*j,0,False)
if __name__=='__main__':
    from PIL import Image
    g.outline();c,a=g.color();c[~a]=(18,10,22);c=c.astype(float)
    P=PAN.get(NAME);yy=np.linspace(0,1,c.shape[0])[:,None,None];B=np.broadcast_to(np.clip(np.array([92,120,196])+yy*np.array([330,160,-20]),0,255),c.shape).copy()
    if P:
        v=Image.open('../site/art/v_%s.webp'%P[0]).convert('RGBA');gg=np.array(Image.open('../site/art/v_%s_g.webp'%P[0]).convert('RGB')).astype(float)/255;v=np.array(v).astype(float);y=0
        for n,hr in P[1]:
            a_=v[y:y+n];b=gg[y:y+n,:,2:];y+=n;r0=P[2]-hr;x0=max(0,(c.shape[1]-a_.shape[1])//2)
            for xx in ([x0] if a_.shape[1]>=c.shape[1]*.7 else [x0]):
                s=np.s_[max(0,r0):r0+n,xx:min(c.shape[1],xx+a_.shape[1])];q=a_[max(0,-r0):,:B[s].shape[1]][:B[s].shape[0]];f=b[max(0,-r0):,:B[s].shape[1]][:B[s].shape[0]]*.75;m=q[...,3]>0;B[s]=np.where(m[...,None],q[...,:3]*(1-f)+np.array([224,210,218])*f,B[s])
    m=g.sp==10;c[m]=B[m];Image.fromarray(c.astype(np.uint8)).save('out/v_'+NAME+'.png')
