"""Inside, up in the cold: python3 bromodalam.py NAME (preview) or bake_map.py bromodalam NAME.  kabin warungb"""
import sys
_b=open('jogjadalam.py').read();_h=_b[:_b.index("if NAME=='bering':")]
_h=_h.replace("W,D=dict(bering=(1100,270),hotell=(660,246),hotelk=(560,236),sumur=(520,256))[NAME]","W,D=dict(kabin=(660,224),warungb=(720,230))[NAME]")
exec(_h)
exec(''.join(l+'\n' for l in open('bromovista.py').read().split('\n') if l.startswith("ramp('")));core._LR=None
def kayug(X,V,lx,lv,w,h,w3=None):
    """round logs stacked into a wall"""
    q=lv//24;f=(lv%24)/24.;return full(X,'oak'),-.25+1.5*np.sin(f*pi)**.7-.9+.35*S(lx*.045+q*4+2.5*vn(lx*.012,q*3.,5))+.25*(h2(lx//7,lv,4)-.5)-np.where(lv%24<2,1.2,0)-.8*(np.hypot((lx%331)-120-q%3*60,(lv%24)-12)<4),0
def batuk(X,V,lx,lv,w,h,w3=None):
    a=V//19;x=X+(a%2)*21+(h2(a,0*a,3)*14).astype(int);i=x//40;u=(x%40)/40-.5;v=(V%19)/19-.5;r=np.maximum(np.abs(u)*2,np.abs(v)*2);t=-.1+1.*(h2(i,a,4)-.5)+.6*(1-r)-np.where(r>.88,1.7,0)+.5*(vn(X*.06,V*.06,6)-.5)-.5*v*-1;return np.where(r>.88,R('black'),np.where(h2(i,a,9)>.7,R('vulkan'),R('abu'))),t,0
def gunungl(w,h):
    """through the glass: Batok and Bromo above a floor of cloud"""
    g.gr=GLASS;g.obj(0);g.paint(-20,w+20,-h-30,6,lambda X,V:(V<1e9,'blue',4,0,(0,1,0)),-60);g.gr=0
    def L(f,rn,t,Y,hz): g.obj(0);g.paint(-20,w+20,-h-30,6,lambda X,V:(-V<f(X),np.where(-V>f(X)-1.2,R(rn),np.where(vn(X*.06,V*.1,int(Y*-1))+.7*(h2(np.floor(X*2),np.floor(V*2),5)-.5)>.78,R('kering' if rn!='biru' else 'abu'),R(rn))),t+.9*(np.abs(np.mod(X*.07+V*.012*np.sign(X-w*.66),1)*2-1)-.5)+.5*(h2(np.floor(X*2),np.floor(V*2),4)-.5)),Y)
    L(lambda X:26+38*np.exp(-np.abs((X-w*.30)/46)**1.3)+1.5*vn(X*.1,0*X,3),'biru',3.6,-58,0);L(lambda X:16+36*np.clip(1-np.abs(X-w*.46)/92,0,1)-7*np.exp(-((X-w*.46)/15)**2),'vulkan',3.2,-57,0);L(lambda X:12+45*np.clip(1.15-np.abs(X-w*.68)/50,0,1)**1.1,'savana',3.3,-56,0)
    g.obj(0);g.paint(-20,w+20,-30,8,lambda X,V:(-V<12+6*vn(X*.03,0*X,7)+3*vn(X*.1,0*X,8),'white',4.2+.6*(vn(X*.05,V*.14,9)-.5)),-50)
    for i in range(int(w/20)+2): x=i*20-8;[g.leaf(x+u*6,6-j*4,-pi/2+u*.5,10-j,2.2,('leaf','teal')[i%2],2.6+.4*u,-40+j*.1,0,False) for j in range(3) for u in(-1,0,1)]
def selimut(cs,s=11):
    """patchwork"""
    def f(X,Y,lx,lv,w,h,w3=None):
        a=s*K;i=lx//a;j=lv//a;c=np.array([R(v) for v in cs]);u=(lx%a)/a-.5;v=(lv%a)/a-.5;k=(i+j*2)%len(cs);m=np.where((i+j)%2==0,np.abs(u)+np.abs(v)<.3,np.hypot(u,v)<.24);e=np.minimum(.5-np.abs(u),.5-np.abs(v))<.05;return np.where(m,c[(k+2)%len(cs)],c[k]),.35+.5*(vn(lx*.05,lv*.07,4)-.5)-.8*e+.25*((lx+lv)%4<1),0
    return f
def api(x,z,Y,w,h,n=9,sd=0):
    g.gr=5;g.obj(0);g.paint(x-w,x+w,Y-z-h,Y-z+2,lambda X,V:(lambda u,v:((v>0)&(np.abs(u+.12*S(v*7+sd))<.62*(1-v)**.7*(.7+.5*vn(u*3+sd,v*2,3))),'glow',2.2+2.6*(1-v)-1.4*np.abs(u),.95))((X-x)/w,(Y-z-V)/h),Y+.2);g.gr=0
def jaketg(x,z,Y,c): g.obj();g.paint(x-11,x+11,Y-z-30,Y-z,lambda X,V:((lambda u,v:((np.abs(u)<7+.05*v)&(v>0)&(v<30))|((np.abs(u)>6)&(np.abs(u)<9.6)&(v>3)&(v<25)))(X-x,V-Y+z+30),np.where(np.abs(X-x)<.6,R('gold'),R(c)),3.3+.8*np.cos((V-Y+z)*1.2)-.05*(X-x)),Y+.3)
if NAME=='kabin':
    lt=luar(260,120,gunungl)
    ruang(kayug,papan('oak',-.25),('walnut','walnut'))
    for x in(4,206,430,W-4): g.obj();g.cube(x-5,0,0,10,6,WH,wood('walnut','z',.2))
    g.obj();g.cube(0,0,WH-9,W,8,7,wood('walnut','x',.2))
    # bed: log headboard, patchwork, more blankets than anybody needs
    g.obj();g.cube(30,2,14,128,5,46,wood('walnut','x',.3),('oak',.6));[g.ball(a,7-64,5,'oak',4.4,8) for a in(32,156)];[(g.obj(),g.sdf((a-5,a+5,1,11,0,62),[(cap((a,6,0),(a,6,58),4),wood('oak','z',.3),1)])) for a in(32,156)]
    g.obj();g.cube(33,8,0,122,92,12,wood('oak','x',.1),('oak',.3));g.obj();g.cube(34,8,12,120,90,11,('white',.1),lambda X,Y,lx,lv,w,h,w3=None:(full(X,'cream'),.4+.5*(vn(X*.03,Y*.05,4)-.5),0));g.obj();q=selimut(('maroon','cream','teal','gold','rose','navy'));g.cube(32,44,11,124,55,14,q,q);g.obj();g.cube(32,74,25,124,18,4,lambda X,V,lx,lv,w,h,w3=None:(np.where((lx//8)%3==0,R('white'),R('maroon')),.1+.4*S(lx*.4),0),lambda X,Y,lx,lv,w,h,w3=None:(np.where((lx//8)%3==0,R('white'),R('maroon')),.3+.4*S(lx*.4+lv*.2),0));solid(30,158,6,100,24)
    for x in(66,122): pillow(x,22,23,28,16,9,'cream',.5);pillow(x,33,25,18,11,8,('maroon','teal')[x>100],.3)
    g.obj();g.cube(168,4,0,30,20,24,wood('walnut','x',.2),wood('oak','x',.6));solid(168,198,4,26,26);lamp(183,15,24);cup(173,20,24)
    # the window seat in front of the whole caldera
    tembus(lt,222,404,34,98,2,20,0);kusen(222,404,34,98,2,3,'walnut');g.obj();g.cube(218,2,30,190,8,4,wood('oak','x',.4));curtain(216,238,1,30,101,'maroon');curtain(388,410,-1,30,101,'maroon')
    g.obj();g.cube(236,4,0,154,20,16,wood('oak','x',.1),wood('oak','x',.5));g.obj();g.cube(238,5,16,150,18,5,('teal',.1),lambda X,Y,lx,lv,w,h,w3=None:(np.where((lx//10)%4==0,R('cream'),R('teal')),.4,0));solid(236,390,4,24,22);[pillow(a,12,21,18,10,9,c,.3) for a,c in((250,'rose'),(374,'gold'))]
    # stone fireplace up to the ceiling
    g.obj();g.cube(452,0,0,112,22,58,batuk,('abu',.5));g.obj();g.cube(474,0,58,68,16,WH-58,batuk);g.obj();g.cube(446,0,58,124,27,5,wood('walnut','x',.3),wood('walnut','x',.9));g.obj(0);g.front(478,538,2,44,22.3,('ink',-.5),False);g.obj();g.front(474,542,42,49,22.8,lambda X,V,lx,lv,w,h,w3=None:(R('abu')+0*X,.4+.6*(h2(lx//14,0*lx,5)-.5)-np.where(lx%14<1,1.,0),0))
    for i,(a,b,c) in enumerate(((490,14,0),(506,16,5),(498,18,8))): g.obj();g.sdf((a-16,a+34,8,24,c,c+10),[(cap((a-6,b,c+4.5),(a+24,b,c+4.5),4),lambda X,V,lx,lv,w,h,w3:(np.where(np.abs(w3[0]-a-9)>15.5,R('oak'),R('walnut')),-.4+.5*S(w3[0]*.8),0),1)])
    api(508,10,23.5,20,28);solid(448,568,0,26,70)
    g.obj();g.cube(480,24,0,56,3,20,lambda X,V,lx,lv,w,h,w3=None:(np.where((lx%7<1.5)|(lv<3)|(lv>h-4),R('black'),R('black')),np.where((lx%7<1.5)|(lv<3)|(lv>h-4),.9,-9),0)) if 0 else None
    for a in range(482,540,7): g.obj(3);g.line((a,26),(a,26-17),.9,'black',3.2,26)
    g.line((481,26-17),(539,26-17),1.5,'black',3.8,26.2);g.line((481,25),(539,25),1.5,'black',3.4,26.2)
    g.obj();g.front(484,532,78,100,16.4,wood('walnut','x',.3));letter('PONDOK',508,94,17,7.6,'yellow',5.8,'ink');letter('KABUT',508,85,17,7.6,'yellow',5.8,'ink');candle(464,18,63);candle(552,18,63,2.6,8,'cream');g.obj();g.cube(530,12,63,15,6,10,wood('oak','x',.2));g.front(532,543,65,71,18.3,('white',.5))
    for i in range(7): g.obj();g.sdf((572+(i%4)*9-5+i//4*4.5,582+(i%4)*9+i//4*4.5,2,22,i//4*8,i//4*8+10),[(cap((577+(i%4)*9+i//4*4.5,4,4.5+i//4*7.6),(577+(i%4)*9+i//4*4.5,20,4.5+i//4*7.6),4.2),lambda X,V,lx,lv,w,h,w3:(np.where(w3[1]>19.5,R('oak'),R('walnut')),.2,0),1)])
    solid(570,612,0,22,18)
    # jackets by the door, boots under them
    g.obj();g.cube(576,1,76,76,3,5,wood('walnut','x',.3));[g.ball(584+i*15,4-76,1.6,'gold',5,5) for i in range(5)];[jaketg(584+i*17,44,5+i*.1,c) for i,c in enumerate(('pink','navy'))];g.obj();g.paint(612,626,5-76,5-30,lambda X,V:(np.abs(X-619)<3.4+.6*S(V*.2),np.where((V//4)%2<1,R('cream'),R('maroon')),4.1),5.3);topi=lambda x,c:(g.ball(x,5-71,6,c,3.7,6,sq=.9),g.ball(x,5-78,2.6,'white',4.4,6.2));topi(636,'maroon');topi(649,'teal')
    # little kitchen along the right
    konterd(566,652,70,'oak','white',30,20);[mug(578+i*11,62,32,3,6,c) for i,c in enumerate(('teal','rose','gold'))];g.obj();g.sdf((612,646,50,70,31,50),[(box((629,60,33),(15,8,2),1),('black',.3),1.5),(ell((629,60,41),(9,6,7)),('teal',.3),2),(cap((637,60,42),(643,61,46),1.6,1.1),('teal',.3),1),(torus((629,60,49),4,.8,1),('black',.4),1)]);kjar(600,58,32,4,9,'terra','gold')
    # the rug by the fire, two cushions, a low table and the guitar
    karpet(430,560,66,128,'maroon','gold');cushion(466,92,'teal','gold');cushion(524,92,'rose','gold');g.obj();g.sdf((480,512,102,124,0,18),[(cyl((496,113,0),5,10,1.5,.8),wood('walnut','z',.2),1.5),(cyl((496,113,10),15,3,1,.72),wood('oak','x',.7),1.5)]);solid(484,508,106,120,15);cup(499,109,13)
    g.obj();g.sdf((404,442,30,52,0,64),[(smin(4,ell((422,40,12),(12,4.4,11)),ell((422,39,25),(8.8,4,8))),('terra',.4),2),(ell((422,43.6,18),(3.4,.8,3.4)),'ink',.5),(cap((422,38,30),(423,32,58),1.8),('walnut',.2),1)]);solid(410,434,32,46,40)
    # desk with the guest book, a chair, suitcases
    g.obj();g.cube(262,108,22,64,28,3,wood('walnut','x',.3),wood('oak','x',.8));[g.cube(a,b,0,4,4,22,wood('walnut','z',.1)) for a in(264,320) for b in(109,131)];solid(262,326,108,136,26);g.obj();g.cube(278,116,25,26,14,2,('white',.5),lambda X,Y,lx,lv,w,h,w3=None:(full(X,'cream'),.7-.9*((lv%5<1)&(lx>4)&(lx<w-4))-1.2*(np.abs(lx-w/2)<1),0));candle(314,118,25,2.4,7,'rose');cup(270,126,25);stool(294,150,'maroon')
    koper_(204,56,'maroon',20,17,14);koper_(40,122,'navy',18,15,14);solid(194,216,50,64,18);solid(30,52,116,130,18)
    karpet(52,148,112,150,'teal','gold');palmpot(26,206,3,38,'terra')
    g.obj(0);g.top(226,430,170,206,.2,lambda X,Y,lx,lv,w,h,w3=None:(lambda u,v:(np.where((u*u+v*v)>.82,R('cream'),np.where(np.mod(np.hypot(u,v)*5,1)<.5,R('navy'),R('maroon'))),np.where(u*u+v*v<1,-.2+.35*S(lx*.5),-99)))((lx-w/2)/(w/2),(lv-h/2)/(h/2))+(0,),False) if 0 else None
    buihs=[(g.ball(8+(W-16)*i/46,6-WH+17-5*abs(S(i*pi/6)),1.6,'glow',6,7,.95)) for i in range(0)]
    fairy(np.linspace(10,200,16),WH-16,7);fairy(np.linspace(436,650,18),WH-16,7)
    # the door to the room next door
    g.obj();g.cube(0,120,0,6,60,76,wood('walnut','z',.3),('walnut',.6));solid(0,6,120,180,76)
    depan(330,'maroon','oak','KELUAR')
if NAME=='warungb':
    lt=luar(240,120,gunungl)
    def bilik(X,V,lx,lv,w,h,w3=None): i=(lx//12)+(lv//7);return full(X,'oak'),-.1+.5*np.where(i%2==0,S((lx%12)*.26),S((lv%7)*.45))+.15*(h2(lx//12,lv//7,3)-.5),0
    ruang(bilik,terazo('terra','walnut',-.7,70,'walnut'),('walnut','oak'));g.obj();g.front(0,W,0,34,1.8,wood('walnut','x',.1));g.front(0,W,33,37,2.2,wood('oak','x',.4))
    for x in(4,236,470,W-4): g.obj();g.cube(x-5,0,0,10,7,WH,wood('walnut','z',.3))
    # pawon: the clay hearth, two pots and a kettle on real fire
    g.obj();g.cube(24,4,0,178,34,26,lambda X,V,lx,lv,w,h,w3=None:(R('terra')+0*X,-.6+.9*(vn(X*.03,V*.06,4)-.5)+.3*(h2(X,V,3)-.5),0),lambda X,Y,lx,lv,w,h,w3=None:(R('terra')+0*X,-.1+.9*(vn(X*.03,Y*.06,4)-.5),0));solid(24,202,4,38,34)
    for i,x in enumerate((56,112,168)):
        g.obj(0);g.paint(x-15,x+15,38-22,38-1,lambda X,V:(np.hypot((X-x)/14,(V-37)/19)<1,'ink',.5),38.3);api(x,2,38.6,11,15,sd=i*2)
        [g.line((x-10+j*8,38.6-2),(x-3+j*5,38.6-5),2.6,'walnut',2.6,38.9) for j in range(3)]
    for x,r,h,c in((56,17,17,'metal'),(112,15,12,'black')): g.obj();g.sdf((x-r-4,x+r+4,20-r,20+r,26,26+h+8),[(sub(cyl((x,20,26),r,h,2,.75,r+1),cyl((x,20,26+h-3),r-1.6,9,1,.75)),(c,.3),2),(ell((x,20,26+h-4),(r-1.6,(r-1.6)*.75,1)),('terra' if c=='metal' else 'yellow',.6),1)])
    g.obj();g.sdf((150,188,8,32,26,54),[(ell((167,20,37),(13,9,10)),('black',.5),2.5),(cap((178,20,38),(186,21,45),2.4,1.6),('black',.4),1),(torus((167,20,49),7,1,1),('black',.5),1),(ell((167,20,47.5),(3,3,1.6)),('gold',.3),1)])
    for i in range(5): g.obj(3);g.line((34+i*16,3-98),(34+i*16,3-86),1.2,'black',3,4);(g.ball(34+i*16,3-80,6.4,('black','metal')[i%2],3.9,4.1,sq=1),g.ball(34+i*16,3-80,4.6,('metal','black')[i%2],3.3,4.3,sq=1))
    for i in range(9): x=122+i*9;[g.ball(x+(j%2)*2,3-96+j*4.4,2.6,'yellow' if i%3 else 'maroon',3.9,4+j*.1) for j in range(4+i%3)]   # drying corn and chillies
    # the counter, its glass case of fried things, jars, the sign
    konterd(246,404,62,'maroon','white',34,24,'gold');g.obj();g.cube(256,42,36,60,18,3,wood('oak','x',.4));[g.ball(262+i*7,54-41-(i%2)*2.4,3.6,('gold','orange')[i%2],4.1,58+i*.1,sq=.8) for i in range(8)];g.obj(0);g.front(256,316,38,58,60.2,lambda X,V,lx,lv,w,h,w3=None:(R('white')+0*X,np.where((lx<2)|(lx>w-3)|(lv>h-3),.6,-9),0),False) if 0 else None
    for a,b in(((256,60-36),(256,60-58)),((316,60-36),(316,60-58)),((256,60-58),(316,60-58))): g.line(a,b,1.4,'metal',4.6,61)
    [kjar(330+i*12,50,36,4.4,12,c,'gold') for i,c in enumerate(('walnut','gold','terra'))];till(384,54,36,'black');letter('GORENGAN',286,30,62.6,6.6,'yellow',6,'ink')
    for z in(52,72): g.obj();g.cube(250,2,z-2,86,9,2,wood('walnut','x',.3));[kjar(257+i*11,7,z,3.9,11,('walnut','leaf','orange','cream','maroon','terra','yellow')[(i+z)%7],('gold','metal')[i%2]) for i in range(7)]
    g.obj();g.front(348,458,40,98,2.4,wood('walnut','x',.3));g.obj(0);g.front(351,455,43,95,2.7,('black',.5),False)
    for i,(t,c) in enumerate((('WARUNG BU TUMI','yellow'),('sego aron + sambal','white'),('bakso malang','white'),('kentang goreng','white'),('mie kuah telur','white'),('kopi tengger','leaf'),('wedang jahe · ronde','leaf'))): letter(t,403,89-i*7.,3,8 if i==0 else 6.2,c,5.6)
    # right: the window, tables
    tembus(lt,500,660,38,96,2,20,0);kusen(500,660,38,96,2,3,'walnut');g.obj();g.cube(496,2,34,168,7,4,wood('oak','x',.4));[pot(510+i*46,6,38,3.6,5,('terra','teal','terra','gold')[i]) or bush(510+i*46,6,43,7,5,1.6,'leaf',1.2,i) for i in range(4)];valance(494,666,104,7,'maroon')
    def set_(x,y,c,isi): diner(x,y,60,32,'oak','walnut',isi);chair(x-45,y+2,c,'walnut',-1);chair(x+45,y+2,c,'walnut',1)
    set_(540,86,'maroon',lambda x,y,z:(cup(x-12,y+3,z),cup(x+12,y+3,z)));set_(654,86,'teal',lambda x,y,z:None) if 0 else None
    set_(420,164,'teal',lambda x,y,z:(plate(x-8,y+2,z),cup(x+14,y+3,z)));set_(600,164,'orange',lambda x,y,z:(plate(x,y+2,z),))
    # brazier to warm the hands over, low bench along it
    g.obj();g.sdf((104,160,106,140,0,30),[(sub(cyl((132,123,0),15,16,2,.75,18),cyl((132,123,11),14,9,1,.75)),('terra',.0),2)]);g.gr=5;g.obj(0);g.paint(117,147,123-22,123-8,lambda X,V:(np.hypot((X-132)/13.5,(V-123+15)/5)<1,'glow',1.2+2.8*vn(X*.5,V*.7,3),.9),131);g.gr=0;solid(114,150,112,134,18)
    for x,y in((132,164),(74,124)): g.obj();g.cube(x-26,y-5,12,52,11,3,wood('oak','x',.3),wood('oak','x',.8));[g.cube(x+a,y+b,0,4,3,12,wood('walnut','z',0)) for a in(-24,20) for b in(-4,3)];solid(x-26,x+26,y-5,y+6,15)
    karung(40,74,'yellow','jagung');karung(66,80,'terra','kentang');[g.ball(200+i*6-(i//4)*21,58-4-(i//4)*5,3.7,'leaf',3.8+.2*(i%2),58+i//4) for i in range(7)];solid(28,80,64,84,20);solid(194,222,52,60,12)
    for x in(232,466,692): g.gr=LAMPG;lanternh(x,40,86,'gold',.9,WH-4);g.gr=0
    fairy(np.linspace(486,706,20),WH-14,7);palmpot(700,212,4,40,'terra');palmpot(20,214,2,40,'terra')
    depan(330,'maroon','oak','KELUAR')
MORE=[[0,0,W,10]]
if __name__=='__main__':
    from PIL import Image
    g.ao(rad=(2,5,10),nd=8);g.outline();c,a=g.color();c[~a]=(18,10,22);c[g.sp==GLASS]=(150,160,215);Image.fromarray(c).save('out/v_'+NAME+'.png')
