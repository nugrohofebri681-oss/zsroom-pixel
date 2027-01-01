"""Pulau Seumadu: a small casuarina island behind a wooden footbridge (an adaptation, not a survey)."""
import numpy as np,ast
from core import *
import core,props
from props import *
W,D=1400,340;OX,OY=20,246;NAME='semadu';HZ=-112
g=G(1440,598,OX,OY);use(g);WIN_,LAMPH,SIGN,STRG,BULB=2,3,4,1,7
F=64;Hhi=np.zeros((D+40,W+40));Hlo=np.zeros((D+40,W+40));SW0,SW1,GT1,RD1,KB1=158,194,202,300,308
exec(open('_townfn.py').read());exec(open('_lautfn.py').read())
SOL=[];_solid=solid
def solid(*a): SOL.append(a);_solid(*a)
_s=open('mainst.py').read()
for n in ast.parse(_s).body:
    if isinstance(n,ast.FunctionDef) and n.name not in('solid','sh'): exec(ast.get_source_segment(_s,n))
_p=open('pantai.py').read()
for n in ast.parse(_p).body:
    if isinstance(n,ast.FunctionDef) and n.name not in('solid','sh','warung'): exec(ast.get_source_segment(_p,n))
rs=np.random.RandomState(33)
# =============================================== land and water
def rb(x,y,cx,cy,hx,hy,r): dx=np.abs(x-cx)-hx+r;dy=np.abs(y-cy)-hy+r;return r-np.hypot(np.maximum(dx,0),np.maximum(dy,0))-np.minimum(np.maximum(dx,dy),0)
def jar(x,y):
    w=5*S(x*.013+y*.02)+4*S(y*.045+x*.006)+5*(vn(x*.02,y*.02,5)-.5)
    return np.maximum(rb(x,y,30,260,262,246,60),rb(x,y,1012,142,352,120,96))+w
langit();tanjung(-20,420,40,'navy',3.3,-59.6,3);tanjung(-20,250,28,'teal',2.7,-59.4,9);tanjung(1180,1440,22,'navy',3.3,-59.6,14);kapal(660,HZ+1.5,1.,'maroon');kapal(980,HZ+1.5,.6,'navy')
laut(-20,W+20,HZ,D+14,jar,'pasir')
# grass and fallen needles in the middle of the island
def rumput(X,Y,lx,lv,w,h,w3=None):
    r,t,e=grass(X,Y,lx,lv,w,h);x=X/K;y=Y/K;q=vn(x*.02,y*.035,41)>.56;r=np.where(q,R('oak'),r);return r,np.where(q,t-.3+.5*(h2(X,Y,5)-.5),t),0
sy,sx=np.mgrid[0:g.H,0:g.W];xx=(sx-g.ox)/K;yy=(sy-g.oy)/K;dd=jar(xx,yy)+14*(vn(xx*.035,yy*.05,44)-.5)+5*(vn(xx*.2,yy*.2,45)-.5);m=(dd>52)&(yy>-40)&(xx>600)|(dd>40)&(xx<330);yi,xi=np.nonzero(m);X_=xi-g.ox;Y_=yi-g.oy;r_,t_,_e=rumput(X_,Y_,X_,Y_,1,1);g.obj(0);g.put(X_,Y_,.1,(0,0,1),r_,light(0,0,1)+t_)
# the end of the road
g.obj(0);g.top(-20,196,GT1,RD1,.2,road2,False);g.obj(2);g.top(-20,196,GT1-4,GT1,2,kerb,False);g.front(-20,196,0,2,GT1+.01,kerb,False);g.top(-20,196,RD1,RD1+4,2,kerb,False);g.front(-20,196,0,2,RD1+4,kerb,False)
g.obj(0);g.top(120,262,150,GT1-4,.15,lambda X,Y,lx,lv,w,h,w3=None:conblock(X,Y,lx,lv,w,h,rn='paving',d=-.8),False);g.obj(0);g.top(190,262,196,RD1+2,.15,lambda X,Y,lx,lv,w,h,w3=None:conblock(X,Y,lx,lv,w,h,rn='paving',d=-.8),False)
for i in range(4): g.obj();g.cube(194,212+i*23,0,5,8,15,(('maroon','white')[i%2],.2));solid(193,200,211+i*23,221+i*23,15)
titi(246,706,128,168)
g.obj(0)
for i in range(6): papanpijak(706+i*17,718+i*17,134+3*S(i),162+3*S(i),.3)   # stepping boards in the sand
# =============================================== mainland: sign, parking shed, mangroves
g.obj();g.cube(62,92,0,8,8,74,wood('walnut','z',.3));g.cube(190,92,0,8,8,74,wood('walnut','z',.3));g.obj();g.cube(48,90,62,164,11,26,wood('oak','x',.1),wood('oak','x',.5));letter('PULAU SEUMADU',130,70,101.4,17,'cream',6,'ink');solid(60,72,91,101,74);solid(188,200,91,101,74)
rumbia(40,220,88,108,106,92,14,'oak',5)
g.obj();g.cube(38,136,0,46,26,34,wood('teal','x',.1),wood('oak','x',.6));letter('PARKIR',61,21,162.4,11,'cream',6,'ink');solid(38,84,136,163,34)
for a in(40,82): pillar(a,160,34,70,'oak',1.8)
rumbia(28,94,68,172,90,146,12,'oak',6)
scooter(112,184,'teal',1);scooter(150,182,'black',1)
def bakau(x,y,s,sd):
    rr=np.random.RandomState(sd);g.obj(3)
    for i in range(9): a=rr.uniform(-15,15)*s;g.line((x+a*.25,y-20*s),(x+a,y+rr.uniform(-2,5)),1.5,'walnut',2.8,y+2)
    leaves(x,y-34*s,23*s,17*s,y+1,'leaf',90,6,2.6,2.9,sd,True);solid(x-9,x+9,y-4,y+4,40*s)
for i,(x,y,s) in enumerate(((306,46,1.1),(330,78,.9),(336,232,1.),(318,268,1.2),(296,306,1.1),(262,338,1.1),(668,82,.8),(672,226,.9))): bakau(x,y,s,60+i)
palm(28,86,126,14,3,1.1);palm(226,72,128,-14,4,1.1)
# =============================================== the island
POH=((742,66,126),(790,44,110),(842,74,138),(896,46,116),(952,72,140),(1016,42,112),(1078,70,134),(1136,46,118),(1190,72,136),(1248,50,112),(760,214,120),(1184,236,98))
for i,(x,y,h) in enumerate(POH): cemara(x,y,h,20+i,34)
for i in range(60): x=rs.uniform(720,1290);y=rs.uniform(56,216);tuft(x,y,5,rs.uniform(4,8),'grass',4000+i)
for i in range(60): kerangk(rs.uniform(690,1330),(rs.uniform(32,46) if i%2 else rs.uniform(232,246)),('pink','white','rose','cream','orange')[i%5])
for x,y,c in((820,238,'orange'),(1110,240,'maroon'),(1290,70,'pink'),(700,196,'orange')): bintangl(x,y,c,5)
for i in range(70): g.obj(0);x=rs.uniform(720,1300);y=rs.uniform(50,225);g.leaf(x,y,rs.uniform(0,6.3),5,.8,('oak','terra','walnut')[i%3],2.8+rs.uniform(-.5,.8),y+.2,0,False)
# hammock between two casuarinas
g.obj();g.line((842,74-34),(858,84-24),1.,'cream',4,84);g.line((952,72-34),(936,84-24),1.,'cream',4,84)
def ayun(X,V): u=(X-897)/40;s0=84-24+12*(1-u*u);return (np.abs(u)<1)&(V>s0-1)&(V<s0+9*np.sqrt(np.clip(1-u*u,0,1))+1.5),np.where(np.floor((u+1)*6).astype(int)%3==0,R('maroon'),np.where(np.floor((u+1)*6).astype(int)%3==1,R('gold'),R('teal'))),3.7+.4*S(V*1.4)
g.obj();g.paint(856,938,58,90,ayun,86);solid(856,938,80,88,20)
# picnic table, the kiosk of Kak Yus, the campfire, the heart frame, the bench for two
def kedai(x0,x1,nm):
    xc=(x0+x1)/2
    for a in(x0,x1): pillar(a,108,0,86,'oak',2.4)
    g.obj();g.front(x0,x1,0,68,108,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv<46,R('leaf'),R('oak')),np.where(lv<46,-.3+np.where(lx%15==0,-1.2,.3*S(lx*.4)),-.7+.4*S(lx*.8)),0),False);goods(x0+6,x1-6,46,109,13,7);solid(x0,x1,100,108,68)
    g.obj();g.cube(x0+4,122,0,x1-x0-8,15,28,wood('leaf','x',.2),wood('oak','x',.8));solid(x0+4,x1-4,122,138,29);letter('kopi · teh · mie',xc,15,137.4,11,'cream',6,'ink');kjar(x0+18,128,28,5,11,'orange','maroon');kjar(x0+33,128,28,5,10,'gold','teal');mug(x1-24,130,28,3,5,'white');mug(x1-36,128,28,3,5,'maroon')
    for a in(x0,x1): pillar(a,138,0,82,'oak',2.4)
    rumbia(x0-18,x1+18,80,150,124,114,28,'oak',78);g.obj();g.cube(xc-44,146,87,88,4,15,('leaf',-.7),('leaf',.3));g.gr=SIGN;letter(nm,xc,94.5,150.3,11.5,'yellow',6,None,.6);g.gr=0
kedai(980,1098,'KEDAI KAK YUS')
def kayu(a,b,y): g.obj();g.sdf((min(a,b)-5,max(a,b)+5,y-6,y+6,0,11),[(cap((a,y,5),(b,y,5),4.6),wood('walnut','x',.3),1)]);solid(min(a,b)-3,max(a,b)+3,y-4,y+4,9)
kayu(868,902,186);kayu(812,836,202)
for i in range(9): a=i*2*pi/9;karang(852+15*np.cos(a),200+9*np.sin(a),4.5,4,i,'paving')
for a in(-7,0,7): g.obj();g.line((852+a,203),(852-a*.5,189),2.4,'walnut',3,203)
g.gr=LAMPH;g.obj(3);g.paint(842,862,172,202,lambda X,V:(np.abs(X-852-1.6*S(V*.5))<(7.5*np.clip((V-173)/17,0,1)**.8*np.clip((203-V)/7,0,1)**.5),np.where(np.abs(X-852)<(V-184)*.3,R('glow'),R('orange')),np.where(np.abs(X-852)<(V-184)*.3,5.4,3.8),1.),204);g.gr=0;solid(840,864,192,209,12)
def hati(x,y):
    for a in(-34,34): pillar(x+a,y,0,20,'white',2)
    def f(X,V): u=(X-x)/34;v=(y-50-V)/32+.12;q=u*u+(v-.62*np.sqrt(np.abs(u)))**2;return (q<1.02)&(q>.70),'maroon',3.7-.7*v+.3*S(np.arctan2(v,u)*9)
    g.obj();g.paint(x-40,x+40,y-92,y-10,f,y)
    for i in range(13): a=i*2*pi/13;u=.93*np.cos(a);v=.62*np.sqrt(abs(u))+.93*np.sin(a);flower(x+u*34,y-50-(v-.12)*32,2.7,('pink','white','rose')[i%3],y+2,'gold',5,4.6)
    g.obj();g.cube(x-30,y-3,0,60,8,7,wood('oak','x',.3),wood('oak','x',.7));letter('Seumadu, aku datang',x,3.6,y+5.3,9,'cream',6,'ink');solid(x-36,x+36,y-4,y+5,60)
hati(1166,118)
bench(1306,104,58,'walnut');tikar(1264,150,58,24,'rose','cream')
perahu(1000,300,'teal','maroon','PUTROE LAOT',112,1,False);SOL.pop();g.obj(0);g.gr=SEA;g.paint(950,1050,299,306,lambda X,V:(np.abs(V-302.5-1.1*S(X*.3))<1.4-np.abs(X-1000)/50,'laut',5.,.3),309.4);g.gr=0
g.obj();g.line((1040,288),(1066,246),1.,'cream',4,290);g.obj();g.cube(1064,242,0,4,4,13,wood('walnut','z',.3))
def buntal(x,y): g.obj();g.cube(x-17,y-3,0,34,7,30,('leaf',.2),('leaf',.6));letter('bawa',x,23,y+4.3,9,'white',6);letter('pulang',x,15,y+4.3,9,'white',6);letter('sampahmu',x,7,y+4.3,8.5,'white',6);solid(x-17,x+17,y-3,y+4,30)
buntal(712,114)
LX=(286,366,468,570,672)
for i,x in enumerate(LX):
    g.obj();g.cube(x-1.5,127,0,3,3,62,wood('walnut','z',.3));g.line((x,128-60),(x+9,128-60),1.5,'walnut',3.6,129);g.gr=LAMPH;g.obj();g.sdf((x+4,x+14,122,134,44,58),[(box((x+9,128,51),(3.2,3,4.2),.6),lambda X,V,lx,lv,w,h,w3:(full(w3[0],'glow'),.8+0*w3[0],1.+0*w3[0]),1)]);g.gr=0
g.gr=BULB
for (a,b) in(((742,66),(842,74)),((1078,70),(1190,72))):
    for i in range(1,11): u=i/11;g.ball(a[0]+(b[0]-a[0])*u,a[1]-62+20*4*u*(1-u)*.5,1.5,'glow',6,a[1]+3,.9)
g.gr=0
boleh=lambda x,y:246<=x<=706 and 126<=y<=170
MORE=[[190,204,202,304]]+air(jar,0,W,-60,D,-2.,boleh)
if __name__=='__main__':
    from PIL import Image
    g.outline();c,a=g.color();im=Image.fromarray(c);w=im.width//2
    for i in range(2): im.crop((i*w,0,i*w+w,im.height)).save(f'../out/sem_{i}.png')
