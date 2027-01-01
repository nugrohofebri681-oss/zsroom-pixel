"""Pantai Ujong Blang: the beach road, food stalls and the sea (an adaptation, not a survey)."""
import numpy as np,ast
from core import *
import core,props
from props import *
W,D=2000,340;OX,OY=20,246;NAME='pantai';HZ=-112
g=G(2040,598,OX,OY);use(g);WIN_,LAMPH,SIGN,STRG,BULB=2,3,4,1,7
F=64;Hhi=np.zeros((D+40,W+40));Hlo=np.zeros((D+40,W+40))
SW0,SW1,GT1,RD1,KB1=158,194,202,300,308
exec(open('_townfn.py').read());exec(open('_lautfn.py').read())
SOL=[];_solid=solid
def solid(*a): SOL.append(a);_solid(*a)
_s=open('mainst.py').read()
for n in ast.parse(_s).body:
    if isinstance(n,ast.FunctionDef) and n.name not in('solid','sh'): exec(ast.get_source_segment(_s,n))
cut=lambda a,b:_s[_s.index(a):_s.index(b)]
rs=np.random.RandomState(21)
def plate(x,y,z,rn='white'): g.obj();g.sdf((x-8,x+8,y-6,y+6,z,z+3),[(cyl((x,y,z),6.6,1.3,.5,.75),(rn,.4),1)])
# =============================================== sky, sea, sand, road
langit();tanjung(-20,560,34,'navy',3.3,-59.6,3);tanjung(-20,330,24,'teal',2.7,-59.4,9);tanjung(1640,2040,26,'navy',3.3,-59.6,14)
for x,s,c in((760,1.1,'navy'),(1230,.7,'maroon'),(1560,.9,'teal')): kapal(x,HZ+1.5,s,c)
garis=lambda x,y:y-(14+7*S(x*.0075+1)+3.5*S(x*.021)+2.5*(vn(x*.03,0*x,5)-.5))+26*np.exp(-((x-1830)/46)**2)*0
laut(-20,W+20,HZ,46,garis)
g.obj(0);g.top(-20,W+20,46,SW0+1,0,pasir(),False)
g.top(-20,W+20,SW0,SW1,.2,pave,False);g.top(-20,W+20,SW1-9,SW1-4,.3,guide,False)
g.top(-20,W+20,SW1,GT1-2,.1,slab,False);g.obj(2);g.front(-20,W+20,0,2,GT1,kerb,False);g.top(-20,W+20,GT1-3,GT1,2,kerb,False)
g.obj(0);g.top(-20,W+20,GT1,RD1,0,road2,False);g.obj(2);g.top(-20,W+20,RD1+2,RD1+5,2,kerb,False);g.front(-20,W+20,0,2,RD1+5.01,kerb,False);g.obj(0);g.top(-20,W+20,KB1-3,D+14,0,grass,False)
# the sand drifts over the pavement edge
g.paint(-20,W+20,SW0-4,SW0+16,lambda X,V:(V<SW0+1+9*vn(X*.018,0*X,31)+3*vn(X*.1,0*X,32),'sand',4.48-.5*np.clip((V-SW0)/10,0,1)+.9*(vn(X*.05,V*.1,33)-.5)+.5*(h2(X*2,V*2,34)-.5),0,(0,0,1)),SW0+1,True)
for (x,y,c,s) in((470,-48,'maroon',1.),(905,-62,'orange',.8),(1385,-40,'teal',1.15)): layar(x,y,c,s)
# footprints, shells, seaweed, driftwood
def jejak(x,y,n,dx,dy,sd):
    for i in range(n): u,v=x+i*dx,y+i*dy+(3 if i%2 else -3);g.obj(0);g.paint(u-3,u+3,v-2,v+2,lambda X,V:(np.hypot((X-u)/2.5,(V-v)/1.4)<1,'sand',2.1),v+.1,True,(0,0,1))
jejak(560,62,34,9,.5,1);jejak(1000,92,30,10,-.9,2);jejak(1500,60,22,9.5,1.1,3);jejak(240,104,16,9,-1.3,4)
for i in range(90): kerangk(rs.uniform(10,W-10),rs.uniform(40,150),('pink','white','rose','cream','orange')[i%5])
for i,(x,y) in enumerate(((352,52),(742,48),(1120,58),(1475,50),(1690,56))): bintangl(x,y,('orange','maroon','pink')[i%3],5)
for i in range(26):
    x=rs.uniform(0,W);y=rs.uniform(36,58);g.obj(3)
    for k in range(4): g.leaf(x+rs.uniform(-5,5),y+rs.uniform(-1,1),rs.uniform(-.4,3.5),rs.uniform(5,10),.8,'sage',2.,y+2,rs.uniform(-1,1),False)
g.obj();g.sdf((700,768,44,62,0,12),[(cap((706,52,4),(760,55,3.4),3.6,2.6),wood('paving','x',.3),1),(cap((738,54,5),(752,47,12),1.6,.8),('paving',.2),1)]);solid(704,762,48,58,8)
# =============================================== palms and casuarinas
for i,(x,y,h,l) in enumerate(((66,92,122,16),(338,86,132,-18),(548,146,118,14),(792,82,136,20),(1168,146,124,-14),(1448,84,130,18),(1724,148,120,-16),(1940,92,128,-20))): palm(x,y,h,l,i+2,1.12)
for i,(x,y,h) in enumerate(((22,70,128),(1008,74,120),(1262,70,112),(1978,72,134))): cemara(x,y,h,i+3,32)
# =============================================== letters on the sand
def besar(s,x0,y,rns,h=30):
    x=x0
    for i,c in enumerate(s):
        if c==' ': x+=14;continue
        m=text(c,int(h*2.6));yy,xx=np.nonzero(m);w=m.shape[1]/K;hh=m.shape[0]/K;g.obj()
        for k in range(8): g.put(((x*K)+xx).astype(int),((y-6+k*.7-4)*K-m.shape[0]+yy).astype(int),4+(m.shape[0]-yy)/K,(.3,.7,.2),R(rns[i%len(rns)]),1.9 if k<7 else 4.2+.9*(1-yy/m.shape[0]),0)
        solid(x,x+w,y-7,y,h);x+=w+3.4
    return x
g.obj();g.cube(94,80,0,280,15,5,('white',.1),('white',.5));e_=besar('UJONG BLANG',101,94,('maroon','white','gold','teal'),21.5);print('huruf',e_)
# =============================================== rujak cart, coconuts, grilled fish, huts
def rujak(x,y):
    g.obj();g.cube(x-29,y-9,29,58,16,3,('white',.3),('white',.6))
    for i,(c,d) in enumerate((('leaf',-22),('gold',-12),('orange',-2),('maroon',8))):
        for k in range(4): g.obj(3);g.ball(x+d+(k%2)*5-1,y-7.5-34-(k//2)*3.4,3.2,c,3.6,y-4+k*.3)
    g.obj();g.sdf((x+10,x+30,y-8,y+8,32,42),[(sub(ell((x+19,y,35),(9,6.6,4)),ell((x+19,y,37.4),(7.6,5.4,3.4))),('metal',-.3),1),(ell((x+19,y,34),(6.5,4.6,1.6)),('walnut',.3),2),(cap((x+17,y,36),(x+27,y-2,41),1.5),('oak',.6),1)])
cart(430,112,'RUJAK','maroon','maroon','cream',rujak)
g.obj();g.cube(470,98,0,34,18,22,wood('oak','x',.2),wood('oak','x',.6))
for i in range(3): plate(478+i*9,105+(i%2)*4,22)
def pondok(x,y,nm,c):
    """raised bamboo hut, open on all sides, thatch roof, mat and low table"""
    for a in(-46,46): pillar(x+a,y-24,0,78,'oak',2.2)
    g.obj();g.cube(x-52,y-28,0,104,48,16,wood('walnut','z',.1),anyam('oak',.4));solid(x-52,x+52,y-28,y+20,17)
    g.obj(0);g.top(x-40,x+40,y-22,y+14,16.2,lambda X,Y,lx,lv,w,h,w3=None:(np.where((lx//8+lv//8)%2==0,R(c),R('cream')),-.5+.3*S(lx*1.5),0),True)
    g.obj();g.cube(x-20,y-12,16,40,18,9,wood('walnut','x',.3),wood('oak','x',.9));cup(x-9,y-4,25);plate(x+8,y-3,25)
    for a in(-46,46): pillar(x+a,y+17,0,76,'oak',2.4)
    g.obj();g.front(x-46,x-22,28,31,y+18,('oak',.4));g.front(x+22,x+46,28,31,y+18,('oak',.4))
    rumbia(x-68,x+68,74,y+32,118,y-4,30,'oak',int(x));g.obj();g.front(x-24,x+24,62,72,y+22,wood('walnut','x',.5));letter(nm,x,67,y+22.3,10,'yellow',6)
    g.gr=BULB;[g.ball(x+d,y+30-72,2.,'glow',6,y+33,.9) for d in(-52,0,52)];g.gr=0
pondok(640,112,'PONDOK 1','teal');pondok(868,112,'PONDOK 2','maroon')
def degan(x,y,c='leaf',z=0): g.obj();g.sdf((x-6,x+6,y-5,y+5,z,z+12),[(ell((x,y,z+5),(5.2,4.6,5.4)),(c,.5),2),(ell((x,y,z+10),(1.6,1.4,1)),('cream',.3),1)])
def kelapa(x,y):
    g.obj();g.cube(x-29,y-9,29,58,16,2,('oak',.3),('oak',.6))
    for i in range(6): degan(x-24+i*9.6,y-3+(i%2)*3,'leaf' if i%3 else 'orange',31)
cart(1066,112,'KELAPA MUDA','leaf','leaf','white',kelapa)
for i in range(13): degan(1112+(i%5)*9+(i//5)*4.5,118-(i//5)*5.5,'leaf' if i%4 else 'orange',(i//5)*6.5)
solid(1106,1160,106,122,16)
# grilled-fish warung
def warung(x0,x1,nm):
    xc=(x0+x1)/2
    for a in(x0,x1): pillar(a,80,0,92,'oak',2.6)
    g.obj();g.front(x0,x1,0,70,80,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv<50,R('teal'),R('oak')),np.where(lv<50,-.3+np.where(lx%15==0,-1.2,.3*S(lx*.4)),-.7+.4*S(lx*.8)),0),False);solid(x0,x1,72,80,70)
    g.obj();g.cube(x0+4,100,0,x1-x0-8,16,30,wood('teal','x',.2),wood('oak','x',.8));solid(x0+4,x1-4,100,116,31)
    for i in range(5): g.obj(0);g.front(x0+10+i*(x1-x0-20)/5,x0+6+(i+1)*(x1-x0-20)/5,4,27,116.1,('cream' if i%2 else 'gold',.1))
    letter('IKAN BAKAR',xc,20,116.4,13,'maroon',2.6);letter('kuah asam keueng',xc,10,116.4,9,'maroon',2.6)
    for i in range(6): x=x0+20+i*13;g.obj();g.sdf((x-7,x+8,103,113,30,35),[(ell((x,108,31.8),(6,2.6,1.6)),('metal' if i%2 else 'rose',.6),2),(ell((x+6.4,108,31.8),(1.8,2.6,1)),('metal' if i%2 else 'rose',.2),1)])
    g.obj();g.cube(x1-58,102,30,44,12,8,('black',.2),lambda X,Y,lx,lv,w,h,w3=None:(np.where(vn(X*.3,Y*.3,4)>.5,R('orange'),R('black')),np.where(vn(X*.3,Y*.3,4)>.5,1.1,-.5),np.where(vn(X*.3,Y*.3,4)>.5,.8,0)))
    for i in range(3): x=x1-50+i*13;g.obj();g.sdf((x-7,x+8,103,113,38,43),[(ell((x,108,40),(6,2.4,1.5)),('walnut',1.1),2)])
    for a in(x0,x1): pillar(a,118,0,90,'oak',2.6)
    rumbia(x0-20,x1+20,88,130,140,86,36,'oak',77);g.obj();g.cube(xc-56,126,94,112,4,18,('maroon',-.3),('maroon',.3));g.gr=SIGN;letter(nm,xc,103,130.3,14,'yellow',6,None,.6);g.gr=BULB
    for i in range(12): g.ball(x0-12+i*(x1-x0+24)/11,130-85+1.6*abs(S(i*.9)),1.6,'glow',6,131.5,.9)
    g.gr=0
warung(1256,1428,'WARUNG BANG DIN')
def meja(x,y,c):
    for d in(-1,1): stool(x+d*32,y,c)
    g.obj();g.cube(x-3,y-2,0,6,5,21,('oak',0));g.obj();g.cube(x-22,y-12,21,44,24,3,wood('oak','x',.4),wood('oak','x',.9));solid(x-22,x+22,y-12,y+12,24)
meja(1290,146,'maroon');meja(1400,146,'teal');plate(1282,146,24);plate(1410,145,24);cup(1298,142,24)
# =============================================== boats, parasols, swing, play things, breakwater
perahu(1178,76,'blue','yellow','RAHMAT LAOT',138,1);perahu(1648,108,'leaf','orange','CUT NYAK',126,-1)
payungp(1590,72,'maroon','white',62,34);tikar(1552,88,66,24,'maroon','white');tikar(1612,142,62,22,'teal','gold')
g.obj();g.cube(1578,79,0,14,9,10,('blue',.4),('white',.3));ban(1676,142,'maroon');ban(960,138,'orange');ban(970,136,'blue',8,10)
# swing between two posts, looking out to sea
for a in(1758,1826): pillar(a,96,0,86,'walnut',2.6)
g.obj();g.cube(1752,93,84,80,6,5,wood('walnut','x',.5));
for a in(1776,1808): g.obj();g.line((a,96-84),(a,98-21),1.,'cream',4,98)
g.obj();g.cube(1772,92,19,40,10,2.6,wood('oak','x',.6));
for i in range(9): flower(1758+i*8.5,96-89-2*S(i*1.3),2.6,('pink','white','yellow')[i%3],99,'gold',5,4.6)
solid(1755,1761,93,99,86);solid(1823,1829,93,99,86)
g.obj();g.line((352,68),(352,54),2.6,'oak',3.6,68);solid(350,354,66,69,12);g.obj();g.line((298,40-1),(304,40-25),1.4,'oak',3,40);solid(296,301,38,41,10)
# sandcastle
def istana(x,y):
    for (a,b,r,h) in((-15,0,7,15),(15,0,7,15),(0,-5,9,24),(-6,7,5,9),(7,7,5,9)): g.obj();g.sdf((x+a-r-2,x+a+r+2,y+b-r,y+b+r,0,h+8),[(cyl((x+a,y+b,0),r,h,.8,.85,r*.8),lambda X,V,lx,lv,w,hh,w3:(full(w3[0],'sand'),.1+.5*(h2(np.floor(w3[0]*2),np.floor(w3[2]*2),4)-.5)-np.where((np.abs(w3[0]-x-a)<1.4)&(w3[2]<h*.4),1.8,0),0),.5)]+[(box((x+a+k*r*.55,y+b,h+1),(1.3,1.5,1.6),.3),('sand',.4),.5) for k in(-1,0,1)])
    g.obj();g.line((x,y-5-24),(x,y-5-40),.9,'oak',4,y);g.paint(x,x+10,y-46,y-38,lambda X,V:(np.abs(V-y+42)<3.4*(1-(X-x)/10),'maroon',4),y+.5);solid(x-22,x+22,y-10,y+10,18)
istana(1484,128);pot(1452,134,0,4.5,7,'yellow');g.obj();g.line((1516,142),(1530,136),1.6,'maroon',4,144);g.ball(1516,142,3.4,'blue',4,145)
for i in range(64):   # stones running out into the sea
    u=(i//4)/15;x=1900-96*u+(i%4)*13-20;y=54-92*u;karang(x+rs.uniform(-4,4),y+rs.uniform(-4,4),rs.uniform(9,14),rs.uniform(7,13)+(i%4 in(1,2))*3,i,'metal' if i%3 else 'paving')
g.obj();g.sdf((1792,1820,-56,-32,8,64),[(cyl((1806,-44,10),8,36,.8,.8,5.4),lambda X,V,lx,lv,w,h,w3:(np.where((w3[2]//9)%2==0,R('maroon'),R('white')),.3+0*w3[0],0),1.5),(cyl((1806,-44,46),6.6,2,.6,.8),('white',.3),1),(ell((1806,-44,55.5),(6,5,3)),('maroon',.3),1.5)]);g.gr=LAMPH;g.ball(1806,-44-50.5,3.6,'glow',6,-38,1.);g.gr=0
g.obj();g.ball(262,140,4.6,'white',3.8,146);g.line((258,138),(266,142),.7,'blue',3.6,147)
# =============================================== street furniture
signpost(34,SW0-10,(('KAMPUS',14),('pulang · kota',10)),70);signpost(1962,SW0-10,(('PULAU',14),('Seumadu',11)),66)
for x,c in((378,'leaf'),(752,'blue'),(1216,'leaf'),(1470,'blue'),(1850,'leaf')): g.obj();g.sdf((x-8,x+8,134,150,0,24),[(cyl((x,142,0),5.6,18,1,.85,6.6),(c,0),1.5),(cyl((x,142,18),7.2,2.6,1,.85),(c,.4),1.5)]);solid(x-5,x+5,137,147,20)
bench(752,96,50,'walnut') if 0 else None
g.obj();bench(1898,122,54,'walnut')
for i,x in enumerate((96,214,520,764,982,1204,1480,1682,1830)): tuft(x,152,9,11,'sage',5000+i);tuft(x+9,150,7,9,'grass',5100+i)
exec(cut("LX=(","PX=(").replace("LX=(206,590,844,1022,1394,1806)","LX=(66,528,740,990,1224,1596,1874)"))
for i in range(150): tuft(rs.uniform(-10,W+10),rs.uniform(KB1+6,D+4),6,rs.uniform(6,11),'grass',4200+i)
for i in range(40): shrub(i*51+rs.uniform(-10,10),D+6+rs.uniform(-3,4),rs.uniform(14,23),rs.uniform(8,12),'leaf' if i%3 else 'sage',4300+i,56,((('white',9,2.1,'yellow'),('pink',9,2.2,'rose'),('yellow',9,2.,'gold'),None)[i%4]),4.6)
for i in range(70): g.obj(0);x=rs.uniform(0,W);y=rs.uniform(F+6,RD1);g.leaf(x,y,rs.uniform(0,6.3),2.6,1.1,('oak','terra','gold')[i%3],3.4+rs.uniform(-.5,.8),y+.2,0,False)
MORE=[[1868,-60,1934,66]]+air(garis,0,W)
if __name__=='__main__':
    from PIL import Image
    g.outline();c,a=g.color();im=Image.fromarray(c);w=im.width//3
    for i in range(3): im.crop((i*w,0,i*w+w,im.height)).save(f'../out/pan_{i}.png')
