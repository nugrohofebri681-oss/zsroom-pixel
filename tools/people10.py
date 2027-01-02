"""The people of the Tengger highlands: sarongs round the shoulders against the cold. python3 people10.py <names>|look|portrait"""
import sys,numpy as np
import people9 as E
from people9 import *
from PIL import Image
A.OUT.update({'tumi':dict(d=.1,main='rose',pat='flower',trim='cream',sleeve='long',skirt=(11.6,4.8),sock='none',shoe='walnut',bow='cream',c2='white',skirtcol='walnut',skirtpat='kawung'),
 'narti':dict(d=.1,main='teal',pat='knit',trim='white',sleeve='long',skirt=(10.6,6.4),sock='brown',shoe='walnut',bow='white',c2='white',skirtcol='navy',skirtpat='pleat'),
 'ayu':dict(d=.1,main='gold',pat='knit',trim='white',sleeve='long',skirt=(10.4,7.6),sock='white',shoe='walnut',bow='maroon',c2='white',skirtcol='maroon',skirtpat='plaid')})
E.MEN.update({'kardi':dict(cream='walnut',blue='teal',navy='navy',fhair='ink',hat=False,apron=None),'wahyu':dict(cream='orange',blue='black',navy='navy',fhair='walnut',hat=False,apron=None),
 'joyo':dict(cream='black',blue='white',navy='black',fhair='metal',hat=False,apron=None),'ponidi':dict(cream='navy',blue='cream',navy='walnut',fhair='ink',hat=False,apron=None)})
ALL=['tumi','narti','ayu','kardi','wahyu','joyo','ponidi']
SAR={'tumi':('maroon','gold','white'),'kardi':('navy','teal','white'),'joyo':('white','gold','walnut'),'ponidi':('maroon','leaf','cream'),'narti':('pink','maroon','white')}
SHOCK={'ayu':('maroon','cream'),'wahyu':('navy','orange'),'ponidi':('black','maroon')}
fr=lambda w:NF+SIT if w in('kardi','ponidi') else NF[:4]+SIT[:1]
def sarung(cs,f):
    """checked cloth slung round the shoulders, knotted in front"""
    a,b,c=cs
    def m(P,g,N):
        az=np.arctan2(P[0],P[1])*7.5;u=np.mod(az+1,5.2);v=np.mod(P[2],4.4);r=rn(az,a);t=np.zeros(az.shape)+.2;q=(u<1.7)|(v<1.4);r=np.where(q,R(b),r);q=(np.abs(u-.85)<.28)|(np.abs(v-.7)<.25);r=np.where(q,R(c),r);return r,t+.35*S(az*1.1+P[2]*.8)
    k=1. if f else 0;bd=smin(4.,cap((-6.-k,-.3,25.4),(6.+k,-.3,25.4),5.2),ell((0,-.6,23.),(10.6+k,8.2+k*.4,6.2)),torus((0,0,28.6),6.,2.,2))
    return [(lambda P:np.maximum(bd(P),17.6+.10*P[0]+1.4*S(np.arctan2(P[0],P[1])*5)-P[2]),m,85),(smin(1.,ell((2.2,8.9,23.6),(2.5,1.8,2.)),cap((2.2,9.2,23),(4.6,9.6,16.8),1.5,2.)),m,86)]
def gelung(expr,c='maroon',d='gold'):
    """hair in a low bun with a folded headcloth"""
    h=[q for q in zila_head(expr) if q[2] in(1,2,12)];n=[i for i,q in enumerate(h) if q[2]==2];h.pop(n[-1]);hm=strands('hair')
    def kain(P,g,N): az=np.arctan2(P[0],P[1]);return np.where(np.mod(az*9+P[2],3.)<.8,R(d),R(c)),.2+.3*S(P[2]*2.+az*6)
    k=ell((0,-1.1,46.0),(16.6,16.,15.7));return h+[(smin(2.,ell((0,-13.5,44),(6.4,5.,6.4)),ell((0,-9,40),(10.,6.,8.))),hm,2),(lambda P:np.maximum(k(P),np.abs(P[2]-53.4+.34*P[1])-3.2),kain,87)]
def ikatj(c='black'):
    """udeng"""
    k=ell((0,-1.3,46.8),(17.4,17.,16.2));m=lambda P,g,N:(np.where(np.mod(np.arctan2(P[0],P[1])*8+P[2]*.9,3.6)<.7,R('gold'),R(c)),.25+.3*S(P[2]*1.7))
    return [(lambda P:np.maximum(k(P),51.5-.18*P[1]-P[2]),m,87),(smin(.8,cap((0,12.6,54),(-3.4,12.4,61),2.2,.5),cap((0,12.6,54),(3.0,12.4,59.6),2.2,.5)),m,88)]
def kupluk(a,b):
    k=ell((0,-1.3,47.5),(17.6,17.1,16.4));return [(lambda P:np.maximum(k(P),50.5-P[2]+.10*P[1]),lambda P,g,N:(np.where(np.abs(P[2]-58)<1.2,R(b),R(a)),.2+.5*S(np.arctan2(P[0],P[1]+1)*17)),82),(lambda P:torus((0,-1.4,51.2),16.5,2.1,2)((P[0],P[1],P[2]+.10*P[1])),lambda P,g,N:(rn(P[0],b),.15+.7*S(np.arctan2(P[0],P[1]+1)*26)),83)]
def buat10(w,f):
    pose,p,ex=f;wan=w in A.OUT;b={'walk':.9*abs(C(p))-.2,'idle':.35*S(p),'sit':-3. if wan else -6.5}.get(pose,0)+(0 if wan else 3.2)
    if wan:
        pr=zila(w,*f);nh=len(zila_head(ex));bd=pr[nh:]
        hd=gelung(ex,*(('maroon','gold') if w=='tumi' else('navy','white'))) if w!='ayu' else [q for q in zila_head(ex) if q[2] in(1,2,12)][:-1]+[(smin(1.5,*[ell((s*12.5,-3-j*.4,40-j*4.6),(3.4-.25*j,3.4-.25*j,3.3)) for j in range(5) for s in(-1,1)]),strands('hair'),3)]
        pr=bd+up(bd,hd,b)
    else:
        pr=[q for q in febri(*f) if not(len(q)>2 and q[2] in BAG)]
        if w in('joyo',)+tuple(SHOCK):
            o=[];n=0
            for q in pr:
                if len(q)>2 and q[2]==2:
                    n+=1
                    if 1<n<12: continue
                o.append(q)
            pr=o
        if w=='joyo': pr+=up(pr,[(smin(1.5,ell((0,12.2,31.4),(3.4,2.2,2.6)),cap((0,12.4,31),(0,12.6,26.4),2.2,.7)),('white',-.1),89),(smin(.5,cap((-.6,12.8,34.2),(-4.2,11.6,33.4),.9,.5),cap((.6,12.8,34.2),(4.2,11.6,33.4),.9,.5)),('white',.1),89)],b)
        if w=='kardi': pr+=up(pr,[(smin(.5,cap((-.5,12.6,34.4),(-3.6,11.8,33.6),.9,.5),cap((.5,12.6,34.4),(3.6,11.8,33.6),.9,.5)),('ink',.9),89)],b)
    if w in SAR: pr+=up(pr,sarung(SAR[w],not wan),b)
    if w=='joyo': pr+=up(pr,ikatj('white' if 0 else 'black'),b)
    if w=='kardi': pr+=up(pr,ikatj('walnut'),b) if 0 else []
    if w in SHOCK: pr+=up(pr,kupluk(*SHOCK[w]),b)
    return pr
def olah(w,o):
    if w in E.MEN:
        k=o[3]&np.isin(o[0],[R('black')]) if 0 else None;o[0]=recolor(o[0],w)
    else: o[0]=np.where(o[0]==R('hair'),np.where(o[1]>-9,R('hair'),0),o[0])
    return o
def job10(j): who,f,d=j;A.DET[0]=False;o=olah(who,list(render(buat10(who,f),d*pi/4,w=56,h=82 if who in E.MEN else 78)));return colorize(o[0],o[1],o[3]),o[3],bake.geo(o[2],o[3])
def pjob10(j): who,ex=j;A.DET[0]=True;o=olah(who,list(render(buat10(who,('idle',0,ex)),-.42,w=60,h=52,foot=-18,k=3)));return colorize(o[0],o[1],o[3]),o[3]
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(3) as P:
        for a in sys.argv[1:]:
            if a=='portrait':
                EX=['open','happy','sad','wow','blink'];R_=P.map(pjob10,[(k,e) for k in ALL for e in EX],2);h,w=R_[0][1].shape;pt=np.zeros((len(ALL)*h,5*w,4))
                for i,(c,m) in enumerate(R_): y,x=divmod(i,5);pt[y*h:y*h+h,x*w:x*w+w]=np.dstack([c*m[...,None],m*255])
                bake.sv(pt,'portrait_b')
            elif a=='look':
                O=Image.new('RGB',(7*182,164*2+160),(70,90,120))
                for i,(c,m,_) in enumerate(P.map(job10,[(w,('idle',-pi/2,'open'),d) for d in(0,6) for w in ALL],1)): im=Image.fromarray(np.dstack([c,m*255]).astype(np.uint8));O.paste(im,(i%7*182+30,i//7*164),im)
                for i,(c,m) in enumerate(P.map(pjob10,[(w,'happy') for w in ALL])): im=Image.fromarray(np.dstack([c,m*255]).astype(np.uint8));O.paste(im,(i*182,330),im)
                O.save('out/look10.png')
            else:
                F=fr(a);R_=P.map(job10,[(a,f,d) for f in F for d in range(8)],4);h,w=R_[0][1].shape;al=np.zeros((8*h,len(F)*w,4));ge=np.full((8*h,len(F)*w,3),128.)
                for n,(c,m,gg) in enumerate(R_): i,d=divmod(n,8);al[d*h:d*h+h,i*w:i*w+w]=np.dstack([c*m[...,None],m*255]);ge[d*h:d*h+h,i*w:i*w+w]=gg[...,:3]
                bake.sv(al,a);bake.sv(ge,a+'_g');print(a,al.shape,flush=True)
