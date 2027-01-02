"""Warm clothes and the poses two people only do when it is cold.
python3 hangat.py look | baju z|f | duo | wajah
The jacket, scarf and beanie are saved as part number*32+tone, so the game can dye each of them any colour (see _gunung.js):
  hg?.webp base   hg?_m.webp R=jacket G=scarf/hat (1 scarf 2 its stripe 3 hat 4 its trim) B=whose (0 hers, 255 his)   hg?_g normals"""
import sys,json,numpy as np
import people9 as E
from people9 import *
import core
from PIL import Image
def salin(n,o): core.RN.append(n);core.RC.append(core.RC[R(o)].copy());core._LR=None
for n,o in(('jz','pink'),('jf','navy'),('s1','maroon'),('s2','cream'),('t1','maroon'),('t2','cream'),('s1f','maroon'),('s2f','cream'),('t1f','maroon'),('t2f','cream')): salin(n,o)
JK={'jz':0,'jf':1};AT={'s1':(1,0),'s2':(2,0),'t1':(3,0),'t2':(4,0),'s1f':(1,1),'s2f':(2,1),'t1f':(3,1),'t2f':(4,1)}
A.OUT['hgz']=dict(d=.0,main='jz',pat=None,trim='white',sleeve='long',skirt=(8.2,11.0),sock='kain',shoe='walnut',bow='gold',c2='white',skirtcol='black',skirtpat='knit')
E.MEN['hgf']=dict(cream='jf',blue='cream',navy='navy',fhair='fhair',hat=False,apron=None)
pid=lambda q:q[2] if len(q)>2 else -1
def kulit(c,z0=0,st=3.7):
    """quilted down: stitched rings"""
    def m(P,g,N): z=P[2];k=np.cos((z-z0)*2*pi/st);return rn(z,c),.25+.75*k-1.2*(k<-.9)-.9*((np.abs(P[0])<.45)&(P[1]>2))
    return m
def lengans(shd,el,hd,c): 
    sh,e,h=map(lambda a:np.array(a,float),(shd,el,hd));d=(h-e)/(np.linalg.norm(h-e)+1e-6)
    def m(P,g,N):
        u=np.hypot(np.hypot(P[0]-h[0],P[1]-h[1]),P[2]-h[2]);k=np.cos(u*2*pi/3.7);return rn(u,c),.25+.7*k-1.1*(k<-.9)
    return [(lambda P,f=limb(tuple(sh),tuple(e),tuple(h),3.7,3.3):f(P),m,50),(cap(tuple(h-d*.4),tuple(h+d*.5),3.1),('white',.1),52),(ell(tuple(h+d*2.2),(2.2,2.2,2.35)),('skin',.75),54)]
def jaketz(pr,b):
    out=[]
    for q in pr:
        p=pid(q)
        if p in(34,35,36,37) : continue
        if p in(50,51): out.append((lambda P,f=q[0]:f(P)-.75,kulit('jz',b),p))
        elif p==31: out.append((lambda P,f=q[0]:f(P)-1.0,kulit('jz',b),p))
        elif p==33: continue
        else: out.append(q)
    bd=smin(2.,ell((0,0,20.2),(8.4,7.6,6.2)),cyl((0,0,14.6),8.5,6.2,2.,1.))
    out+=up(out,[(bd,kulit('jz'),31),(torus((0,0,14.9),7.7,1.25,2),('white',.1),33),(torus((0,.5,28.2),5.0,1.9,2),kulit('jz',.6,3.2),34),(cap((-3.0,7.2,19),(-5.2,6.4,18.2),.5),('white',.2),35),(cap((3.0,7.2,19),(5.2,6.4,18.2),.5),('white',.2),35)],b)
    return out
def jaketf(pr,b):
    out=[]
    for q in pr:
        p=pid(q)
        if p in BAG or p==33: continue
        if p in(50,51): out.append((lambda P,f=q[0]:f(P)-.7,kulit('jf',b),p))
        else: out.append(q)
    return out+up(out,[(smin(2.5,cap((0,0,16.8),(0,0,25.6),7.6,7.0),cap((-5.2,0,26.2),(5.2,0,26.2),4.2)),kulit('jf'),32),(torus((0,.4,28.6),5.4,2.0,2),kulit('jf',.6,3.2),33),(cap((-3.2,7.6,18.4),(-5.6,6.8,17.6),.5),('cream',.2),35),(cap((3.2,7.6,18.4),(5.6,6.8,17.6),.5),('cream',.2),35),(box((0,7.4,23.6),(1.1,.6,1.),.3),('gold',.6),36)],b)
def syal(f=False):
    a,b=('s1f','s2f') if f else('s1','s2')
    def m(P,g,N): az=np.arctan2(P[0],P[1]);q=np.mod(az*5.2+P[2]*.35,2.4)<.85;return np.where(q,R(b),R(a)),.25+.5*S(az*34+P[2])*.6
    def e(P,g,N): z=P[2];q=np.mod(z,4.6)<1.5;return np.where((z<15.6)|q,R(b),R(a)),.2+.5*S(P[0]*5)*(z<15.6)+.35*S(z*3.2)
    return [(smin(1.2,torus((0,.6,29.6),6.0,2.35,2),torus((0,.4,27.6),6.6,1.9,2)),m,80,.3),(smin(1.,cap((3.6,7.4,28.),(4.8,9.0,20),1.8,2.0),cap((4.8,9.0,20),(5.0,8.8,14.6),2.0,2.3)),e,81)]
def beanie(f=False):
    a,b=('t1f','t2f') if f else('t1','t2')
    def m(P,g,N): az=np.arctan2(P[0],P[1]+1);return rn(az,a),.2+.7*S(az*17)*.7+.25*S(P[2]*2.4)
    def r(P,g,N): az=np.arctan2(P[0],P[1]+1);return rn(az,b),.15+.8*S(az*26)
    q_=.9 if f else 0;kop=ell((0,-1.3,47.5),(16.9+q_,16.4+q_,16.6));return [(lambda P:np.maximum(kop(P),51.0-P[2]-.10*P[1]),m,82),(lambda P:torus((0,-1.7,51.5),16.4+q_*.9,2.3,2)((P[0],P[1],P[2]+.10*P[1])),r,83),(lambda P:ell((0,-1.5,66.0),(4.,4.,3.8))(P)+.35*S(P[0]*3)*S(P[1]*3+1)*S(P[2]*3),(b,.5),84)]
BZ={'walk':lambda p:.9*abs(C(p))-.2,'idle':lambda p:.35*S(p),'sit':lambda p:-3.,'kneel':lambda p:-9.5}
BF={'walk':lambda p:.9*abs(C(p))-.2+3.2,'idle':lambda p:.35*S(p)+3.2,'sit':lambda p:-3.3,'cross':lambda p:-8.8,'wave':lambda p:3.2}
def orang(w,f,ak=0):
    """ak: 0 jacket only, 1 with the scarf, 2 with the hat"""
    if w=='hgz': b=BZ[f[0]](f[1]);pr=jaketz(zila('hgz',*f),b)
    else: b=BF[f[0]](f[1]);pr=jaketf(febri(*f),b)
    F_=w=='hgf'
    if ak==1: pr=pr+up(pr,syal(F_),b)
    if ak==2:   # nothing of the hair may stick through the wool
        o=[];n=0
        for q in pr:
            if 20<=pid(q)<=28: continue
            if pid(q)==2:
                n+=1
                if n>1 and(not F_ or n<12): continue
            if pid(q)==2: q=(lambda P,g=q[0]:np.maximum(g(P),P[2]-b+.10*P[1]-50.6),)+tuple(q[1:])   # cut off inside the brim
            o.append(q)
        pr=o+up(pr,beanie(F_),b)
    return pr
def warna(o):
    if 1: o[0]=recolor(o[0],'hgf') if False else o[0]
    return o
def pecah(L,w):
    """L: renders without accessories, with scarf, with hat -> base rgba, mask, normals"""
    o=L[0];rid=o[0]
    if w!='hgz':
        for a in L:
            if w=='hgf': a[0]=recolor(a[0],'hgf')
    M=o[3];rid=o[0];q=lambda t:np.clip(np.round(np.clip(t,0,T-1)*31/(T-1)),0,31).astype(int);mk=np.zeros(M.shape+(3,),int)
    for n,who in JK.items(): m=(rid==R(n))&M;mk[m,0]=32+q(o[1])[m];mk[m,2]=255*who
    if len(L)>2: m=M&~L[2][3];mk[m,1]=5*32   # gone once the hat is on
    Mt=M.copy();N=[np.array(v) for v in o[2]]
    for a in L[1:]:
        for n,(k,who) in AT.items(): m=(a[0]==R(n))&a[3];mk[m,1]=k*32+q(a[1])[m];mk[m,2]=255*who;[N[i].__setitem__(m,a[2][i][m]) for i in range(3)];Mt|=m
    c=colorize(rid,o[1],M);return np.dstack([c*M[...,None],M*255]),mk,bake.geo(N,Mt)[...,:3]
def satu(j):
    w,f,d=j;A.DET[0]=False;kw=dict(w=56,h=82 if w=='hgf' else 78);return pecah([list(render(orang(w,f,a),d*pi/4,**kw)) for a in(0,1,2)],w)
def wajah(j):
    w,ex=j;A.DET[0]=True;A.MASK[0]=False;return pecah([list(render(orang(w,('idle',0,ex),a),-.42 if w=='hgf' else .42,w=60,h=52,foot=-18,k=3)) for a in(0,1,2)],w)
# ---------------------------------------------------------------- the two of them
def taruh(pr,dx=0,df=0,dz=0,yaw=0.,miring=0.,angguk=0.,cond=None,zc=30.,gulung=0.):
    """stand a body somewhere: yaw turns it, miring leans it sideways, angguk bows it forward (around height zc). cond: only these parts bend"""
    cy,sy=C(yaw),S(yaw)
    def bawa(P,tek):
        x,f,z=P[0]-dx,P[1]-df,P[2]-dz;X=x*cy-f*sy;F=x*sy+f*cy;Z=z
        if tek:
            if miring: c,s=C(miring),S(miring);X,Z=X*c-(Z-zc)*s,X*s+(Z-zc)*c+zc
            if angguk: c,s=C(angguk),S(angguk);F,Z=F*c-(Z-zc)*s,F*s+(Z-zc)*c+zc
        return (X,F,Z)
    o=[]
    for q in pr: t=cond is None or cond(pid(q));o.append((lambda P,f=q[0],t=t:f(bawa(P,t)),(lambda P,g,N,m=q[1],t=t:m(bawa(P,t),g,N)) if callable(q[1]) else q[1])+tuple(q[2:]))
    return o
KEP=lambda p:p<30 or p in(80,81,82,83,84)
def ganti(pr,tg,c,w):
    """new arms: tg = {side:(elbow,hand)} in the body's own space"""
    sx=6.1 if w=='hgz' else 7.;z=26.3 if w=='hgz' else 29.3;o=[q for q in pr if not 50<=pid(q)<=57]
    for s,(el,hd) in tg.items(): o+=lengans((s*sx,0,z),el,hd,c)
    return o
def fabrik(cs,s=5.2):
    """patchwork blanket"""
    def m(P,g,N):
        a=P[0]+.25*P[1];b=P[2]-.9*P[1];i=np.floor(a/s).astype(int);j=np.floor(b/s).astype(int);u=np.mod(a,s)/s-.5;v=np.mod(b,s)/s-.5;k=np.mod(i+j*2,len(cs));cc=np.array([R(c) for c in cs]);d=np.where((i+j)%2==0,np.abs(u)+np.abs(v)<.3,np.hypot(u,v)<.24);e=np.minimum(.5-np.abs(u),.5-np.abs(v))<.06;return np.where(d,cc[(k+2)%len(cs)],cc[k]),.3-.9*e+.3*S(P[0]*.5)
    return m
KAIN=('maroon','cream','teal','gold','rose','navy')
def duo(nm,ex,ak,t=0.):
    ez,ef=ex;Z=lambda f,a=ak:orang('hgz',f,a);F=lambda f,a=ak:orang('hgf',f,a);br=.3*S(t)
    if nm=='selimut':   # one blanket, two people, cheeks side by side
        z=taruh(Z(('sit',0,ez)),13.2,0,-2+br,-.10,-.10,0,KEP,26.);f=taruh(F(('cross',0,ef)),-13.2,-.5,2.6+br,.10,.08,0,KEP,22.)
        z=[q for q in z if KEP(pid(q)) or pid(q)==30];f=[q for q in f if KEP(pid(q)) or pid(q)==30]
        b=smin(5.,ell((12.,0,13.5),(13.,11.,12.5)),ell((-12.5,0,14.5),(13.8,11.5,13.)),ell((0,6,7.),(26,12,8.)));return z+f+[(b,fabrik(KAIN),90),(smin(2.,torus((12.6,0,24.4),8.6,2.3,2,(1,1.05,1)),torus((-12.8,0,25.8),9.2,2.4,2,(1,1.05,1))),('cream',.2),91),(ell((1.2,11.6,20.),(2.2,1.9,2.1)),('skin',.7),92),(ell((-2.4,11.8,19.6),(2.3,1.9,2.2)),('skin',.5),93)]
    if nm=='kening':    # foreheads together, both of his hands round hers
        z=ganti(Z(('idle',0,ez)),{1:((8.4,5.,20.),(3.0,10.2,23.)),-1:((-8.4,5.,20.),(-3.0,10.2,23.))},'jz','hgz');f=ganti(F(('idle',0,ef)),{1:((9.4,5.5,21.5),(3.6,11.2,22.4)),-1:((-9.4,5.5,21.5),(-3.6,11.2,22.4))},'jf','hgf')
        return taruh(z,11.6,0,0,-pi/2+.16,0,.05,KEP)+taruh(f,-12.2,-1.,0,pi/2-.16,0,.20,KEP)
    if nm=='gendong':   # piggyback
        f=ganti(F(('idle',0,ef)),{1:((11.,1.5,20.),(9.4,6.5,15.4)),-1:((-11.,1.5,20.),(-9.4,6.5,15.4))},'jf','hgf');z=ganti(Z(('sit',0,ez)),{1:((8.,8.,23.),(3.4,15.,19.5)),-1:((-7.,8.,23.),(-2.4,15.4,18.6))},'jz','hgz')
        return taruh(f,-4,3,br,0,.24,.10,KEP)+taruh(z,13.,-7.5,21.+br,0,-.22,.10,KEP,26.)
    if nm=='dahi':      # he kisses her forehead
        z=ganti(Z(('idle',0,ez)),{1:((8.6,4.,20.),(5.4,11.6,21.)),-1:((-8.6,4.,20.),(-5.4,11.6,21.))},'jz','hgz');f=ganti(F(('idle',0,ef)),{1:((10.2,5.5,24.),(8.,12.4,27.)),-1:((-10.2,5.5,24.),(-8.,12.4,27.))},'jf','hgf')
        return taruh(z,11.4,1.,0,-pi/2+.30,0,.16,KEP)+taruh(f,-12.4,-1.5,2.2,pi/2-.22,0,.16,KEP)
    if nm=='pipi':      # she kisses his cheek on tiptoe
        z=ganti(Z(('idle',0,ez)),{1:((8.,5.,24.),(4.4,12.4,27.)),-1:((-8.2,4.5,21.),(-4.6,11.8,24.))},'jz','hgz');f=ganti(F(('idle',0,ef)),{1:((11.,1.,21.),(10.2,5.6,16.6)),-1:((-10.6,3.,20.5),(-5.,8.4,20.))},'jf','hgf')
        return taruh(z,13.8,1.5,1.6,-1.16,.0,.16,KEP)+taruh(f,-10.4,-2.,0,.20,.13,0,KEP)
    if nm=='tangan':    # blowing warm air on her hands
        z=ganti(Z(('idle',0,ez)),{1:((8.4,5.,21.),(3.4,12.,26.)),-1:((-8.4,5.,21.),(-3.4,12.,26.))},'jz','hgz');f=ganti(F(('idle',0,ef)),{1:((9.6,5.5,22.5),(4.6,10.8,26.4)),-1:((-9.6,5.5,22.5),(-4.6,10.8,26.4))},'jf','hgf')
        return taruh(z,14.6,0,0,-pi/2+.34,0,0,KEP)+taruh(f,-14.6,-1.,0,pi/2-.34,0,.20,KEP)
    if nm=='senja':     # from behind, leaning on each other, looking at the same mountain
        z=taruh(Z(('sit',0,ez)),12.6,0,-3+br,pi,.12,0,None,10.);f=taruh(F(('cross',0,ef)),-13.0,0,2.4+br,pi,-.06,0,None,10.);z=[q for q in z if not 40<=pid(q)<=57];f=[q for q in f if not 40<=pid(q)<=57]
        return z+f+[(smin(4.,ell((12.4,-1,12.5),(12.6,11.,12.)),ell((-12.6,-1,13.),(13.4,11.4,12.6)),ell((0,-1,9),(20,10,9))),fabrik(KAIN),90),(smin(2.,torus((11.6,0,23.6),8.4,2.2,2,(1,1.05,1)),torus((-12.6,0,24.8),9.,2.3,2,(1,1.05,1))),('cream',.2),91)]
    if nm=='bintang':   # on their backs under the sky, one of them pointing
        z=Z(('idle',0,ez));f=F(('idle',0,ef));z=ganti(z,{-1:((-9.,1.,20.),(-9.4,2.,13.)),1:((10.,8.,27.),(13.5,17.+br*2,35.))},'jz','hgz');f=ganti(f,{1:((9.8,2.,23.),(12.,3.,17.)),-1:((-10.,2.,24.),(-9.,-1.,34.))},'jf','hgf')
        def baring(pr,dx,dy,mi):
            def b(P): x=P[0]-dx;c,s=C(mi),S(mi);X=x*c-(P[1]-dy)*s;Y=x*s+(P[1]-dy)*c;return (X,P[2]-9.,26.-Y)
            return [(lambda P,f=q[0]:f(b(P)),(lambda P,g,N,m=q[1]:m(b(P),g,N)) if callable(q[1]) else q[1])+tuple(q[2:]) for q in pr]
        return baring(z,13.5,0,-.05)+baring(f,-13.5,0,.05)
DUO=dict(selimut=(('happy','happy'),('blink','happy')),kening=(('blink','blink'),('happy','blink')),gendong=(('happy','happy'),('happy','blink')),dahi=(('blink','blink'),('happy','blink')),pipi=(('blink','wow'),('blink','happy')),tangan=(('open','blink'),('happy','blink')),senja=(('open','open'),('open','open')),bintang=(('open','open'),('happy','happy')))
def dua(j):
    nm,i=j;A.DET[0]=False;ti=dict(senja=.42,bintang=1.22,selimut=.34).get(nm,TILT)
    L=[list(render(duo(nm,DUO[nm][i],a,i*pi/2),dict(gendong=-.22).get(nm,0),w=112,h=98,foot=10 if nm!='bintang' else 42,tilt=ti)) for a in(0,1,2)];
    return pecah(L,'duo')
def gabung(b,m):
    b=b.astype(float).copy();LR=core.RC;RCn=np.array(LR,float)
    def cw(n,t): u=t/31*(T-1);i=np.minimum(u.astype(int),T-2);f=(u-i)[...,None];return RCn[R(n)][i]*(1-f)+RCn[R(n)][i+1]*f
    j=m[...,0]//32;k=m[...,1]//32;w=m[...,2]>0
    for who,n in((False,'pink'),(True,'navy')): q=(j==1)&(w==who);b[q,:3]=cw(n,m[...,0]%32)[q]
    for who in(False,True):
        for a,n in((1,('maroon','gold')[who]),(2,'cream'),(3,('teal','maroon')[who]),(4,'cream')): q=(k==a)&(w==who);b[q,:3]=cw(n,m[...,1]%32)[q];b[q,3]=255
    b[k==5,3]=0
    return b.astype(np.uint8)
def tulis(nm,J,f,cols,rows,nt=4):
    from multiprocessing import Pool
    with Pool(nt) as P: R_=P.map(f,J,2)
    h,w=R_[0][0].shape[:2];a=np.zeros((rows*h,cols*w,4));m=np.zeros((rows*h,cols*w,3));g_=np.full((rows*h,cols*w,3),128.);g_[...,2]=0
    for i,(x,y,z) in enumerate(R_): r,c=divmod(i,cols);s=np.s_[r*h:r*h+h,c*w:c*w+w];a[s]=x;m[s]=y;g_[s]=z
    bake.sv(a,nm);bake.sv(m,nm+'_m');(bake.sv(g_,nm+'_g') if nm!='hgp' else None);Image.fromarray(gabung(a,m.astype(int))).save('out/hg_'+nm+'.png');print(nm,a.shape,'cell',w,h)
if __name__=='__main__':
    k=sys.argv[1]
    if k=='look':
        o=Image.new('RGBA',(1060,770),(70,80,110,255))
        from multiprocessing import Pool
        J=[('hgz',('idle',0,'happy'),0),('hgz',('walk',1.57,'open'),1),('hgz',('sit',0,'open'),0),('hgf',('idle',0,'happy'),0),('hgf',('walk',1.57,'open'),7),('hgf',('sit',0,'open'),0)]
        with Pool(4) as P: A_=P.map(satu,J);B_=P.map(dua,[(n,0) for n in DUO])
        for i,(x,y,z) in enumerate(A_): im=Image.fromarray(gabung(x,y));o.alpha_composite(im,(i*116,4))
        for i,(x,y,z) in enumerate(B_): im=Image.fromarray(gabung(x,y));o.alpha_composite(im,((i%4)*232,176+(i//4)*200))
        o.resize((1590,1155),0).save('out/hangat.png')
    if k=='baju':
        w='hg'+sys.argv[2];FR=bake.ZF if w=='hgz' else bake.FF;n=len(FR);tulis(w,[(w,f,d) for d in range(8) for f in FR],satu,n,8)
    if k=='duo': tulis('hgd',[(n,i) for n in DUO for i in(0,1)],dua,2,len(DUO))
    if k=='wajah': tulis('hgp',[(w,e) for w in('hgz','hgf') for e in('open','happy','sad','wow','blink')],wajah,5,2)
    if k=='lut':
        D={}
        for n in('pink','cream','maroon','navy','teal','gold','white','rose','black','sage'):
            t=np.arange(32)/31*(T-1);i=np.minimum(t.astype(int),T-2);f=(t-i)[:,None];c=core.RC[R(n)];D[n]=''.join('%02x%02x%02x'%tuple(int(v) for v in np.clip(np.round(c[i]*(1-f)+c[i+1]*f),0,255))[q:][:3] if 0 else '%02x%02x%02x'%tuple(int(u) for u in r) for r in np.clip(np.round(c[i]*(1-f)+c[i+1]*f),0,255))
        open('_warna.json','w').write(json.dumps(D,separators=(',',':')))
