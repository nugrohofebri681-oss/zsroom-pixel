"""Neighbours and family: reuse the sculpted bodies from actor.py with new heads and palettes."""
import numpy as np
from core import *
import actor as A
from actor import *
import props   # registers the extra ramps
A.OUT.update({'mamak':dict(d=-.1,main='plum',pat='flower',trim='rose',sleeve='long',skirt=(11.4,4.6),sock='none',shoe='walnut',bow='plum',c2='cream'),
 'bukros':dict(d=0,main='mint',pat='dot',trim='white',sleeve='long',skirt=(11.6,4.8),sock='none',shoe='maroon',bow='mint',c2='white'),
 'nisa':dict(d=0,main='yellow',pat='plaid',trim='walnut',sleeve='long',skirt=(10.6,5.0),sock='none',shoe='black',bow='yellow',c2='white',skirtcol='walnut',skirtpat=None),
 'putri':dict(d=0,main='lilac',pat='knit',trim='white',sleeve='long',skirt=(10.8,5.2),sock='white',shoe='white',bow='lilac',c2='white',skirtcol='navy',skirtpat='pleat')})
NEW=['rara','lia','cutnur','naya','dimas','apin','rafi']
A.OUT.update({'rara':dict(d=.1,main='blue',pat=None,trim='yellow',sleeve='long',skirt=(10.4,5.0),sock='none',shoe='black',bow='yellow',c2='white',skirtcol='navy',skirtpat=None),
 'lia':dict(d=.1,main='maroon',pat=None,trim='white',sleeve='long',skirt=(10.4,5.0),sock='none',shoe='white',bow='white',c2='white',skirtcol='black',skirtpat=None),
 'cutnur':dict(d=0,main='leaf',pat='flower',trim='cream',sleeve='long',skirt=(11.4,4.6),sock='none',shoe='walnut',bow='leaf',c2='cream'),
 'naya':dict(d=.1,main='cream',pat='knit',trim='white',sleeve='long',skirt=(10.9,5.0),sock='white',shoe='white',bow='teal',c2='white',skirtcol='teal',skirtpat='pleat')})
HIJ={'rara':('navy',.3),'lia':('white',-.2),'cutnur':('orange',-.1),'naya':('sage',.2),'mamak':('rose',.0),'bukros':('teal',.1),'nisa':('maroon',-.2),'putri':('pink',.3)}
def hijab_head(expr,rname,d,old):
    sk=face_mat(expr,blush=1)
    skull=smin(3.,ell((0,0,HZ),(13.5,12.9,12.3)),ell((0,1.4,38.2),(11.8,11.,8.5)))
    outer=smin(4.,ell((0,-1.0,45.4),(15.7,15.2,14.8)),ell((0,-.8,36.5),(14.4,13.4,10.5)),ell((0,.2,27.4),(12.4,10.2,6.6)))
    win=ell((0,15.5,41.2),(11.4,13.5,10.8))
    def veil(P): return np.maximum(outer(P)-.35*S(np.arctan2(P[0],P[1]+4)*9+P[2]*.18)*(P[2]<40),-win(P))
    def vm(P,g,N):
        x,f,z=P;w=win(P);az=np.arctan2(x,f+2);t=d+.45*S(az*8+z*.22)*(z<42)+.25*S(z*.5+np.abs(x)*.55);r=rn(x,rname);q=(w<1.1)&(f>3);t=np.where(q,t+.9,t);q=(w>1.1)&(w<1.6)&(f>3);t=np.where(q,t-.9,t)
        q=np.hypot(np.mod(az*13,5)-2.5,np.mod(z+2.5*(np.floor(az*13/5)%2),5)-2.5)<.6;r=np.where(q&(w>2),R('cream'),r);t=np.where(q&(w>2),t+.6,t);return r,t
    under=(ell((0,.2,45.6),(14.0,13.6,13.2)),win)
    def band(P): return np.maximum(under[0](P),-ell((0,15.5,40.0),(11.0,13.5,10.9))(P))
    pr=[(skull,sk,1),(band,('white' if rname!='white' else 'rose',-.5),4),(veil,vm,2)]
    # folded front panel and brooch
    pr.append((smin(2.,cap((-6.5,8.2,31.5),(4.5,10.6,26.5),3.0,2.2),cap((6.5,8.2,31.5),(1,10.2,27.5),2.8,2.)),vm,3));pr.append((ell((3.4,12.2,29.2),(1.3,1.,1.3)),('gold',1),5,1.5))
    if old:
        for s in(-1,1): pr.append((torus((s*5.0,13.3,39.3),3.9,.42,1,(1,.8,.92)),('gold',-.6),6))
        pr.append((cap((-1.3,14.2,39.6),(1.3,14.2,39.6),.4),('gold',-.6),6))
    return pr
def woman(who,pose,p,expr):
    b={'walk':.9*abs(C(p))-.2,'idle':.35*S(p)}.get(pose,-3.);body=zila(who,pose,p,expr,head=False);o=[]
    for q in hijab_head(expr,*HIJ[who],who in('mamak','bukros','cutnur','salma','ratna','maneh')):
        f,m=q[0],q[1];o.append(((lambda f:lambda P:f((P[0],P[1],P[2]-b)))(f),(lambda m:lambda P,g,N:m((P[0],P[1],P[2]-b),g,N))(m) if callable(m) else m)+tuple(q[2:]))
    if who in('mamak','nisa','cutnur','lia','ida','maneh','yus'):   # apron
        def ap(P): z=P[2]-b;u=np.clip((z-5)/(22.5-5),0,1);rad=5.6+(OUT[who]['skirt'][0]+.5-5.0)*(1-u)**.85;k=np.hypot(P[0],P[1]*1.12);return np.maximum(np.maximum(np.maximum((k-rad)*.72,-(k-rad+1.2)*.7),np.abs(P[0])-6.5-.16*(20-z)),np.maximum(np.abs(z-15.5)-7.5,2-P[1]))
        def am(P,g,N): z=P[2]-b;q=(np.abs(np.abs(P[0])-3.6)<2)&(np.abs(z-14)<2.6);e=q&((np.abs(z-16)<.5));return rn(P[0],{'mamak':'cream','nisa':'leaf','cutnur':'yellow','lia':'pink','ida':'white','maneh':'cream','yus':'yellow'}[who]),.1-.5*q-.8*e+.25*S(P[0]*1.3)
        body=body+[(ap,am,60)]
    return o+body
MEN={'pakrt':dict(cream='terra',blue='white',navy='black',fhair='metal',hat=True),'bangji':dict(cream='teal',blue='white',navy='navy',fhair='ink',hat=False),'dimas':dict(cream='black',blue='white',navy='black',fhair='hair',hat=False,apron='orange'),'apin':dict(cream='yellow',blue='white',navy='walnut',fhair='ink',hat=False,apron='teal'),'rafi':dict(cream='navy',blue='rose',navy='terra',fhair='black',hat=False,apron=None)}
def man(who,pose,p,expr):
    pr=[q for q in febri(pose,p,expr) if not(len(q)>2 and q[2] in(34,35,36,37))];b={'walk':.9*abs(C(p))-.2,'idle':.35*S(p)}.get(pose,0)+3.2
    sh=lambda f:lambda P:f((P[0],P[1],P[2]-b))
    if MEN[who]['hat']:
        keep=[];n=0
        for q in pr:
            if len(q)>2 and q[2]==2:
                n+=1
                if n>1: continue
            keep.append(q)
        pr=keep+[(sh(cyl((0,-1.2,50.5),15.3,11.5,2.2,1,14.0)),lambda P,g,N:(rn(P[0],'black'),.5+.3*S(P[2]*1.4)),7,2)]
        for s in(-1,1): pr.append((sh(cap((s*.6,13.6,35.0),(s*4.0,12.7,34.2),1.0,.5)),('metal',.2),8))
    else:
        for s in((-1,1) if who not in('dimas','rafi','yoga','fajar') else ()): pr.append((sh(cap((s*.5,13.6,34.9),(s*3.2,12.9,34.3),.7,.4)),('fhair',-.5),8))
        ap=MEN[who].get('apron','maroon')
        if not ap: return pr
        pr.append((sh(lambda P:np.maximum(np.maximum(np.abs(P[0])-4.6-.12*(28-P[2]),np.abs(P[2]-17)-8),np.abs(P[1]-7.3)-.7)),(ap,0),60));pr.append((sh(torus((0,0,18.5),7.4,.7,2)),(ap,-.3),61))
    return pr
def recolor(rid,who):
    o=rid.copy()
    for a,c in MEN[who].items():
        if a not in('hat','apron'): o[rid==R(a)]=R(c)
    return o
WHO=['mamak','bukros','nisa','putri','pakrt','bangji']
NF=[('idle',-pi/2,'open'),('idle',pi/2,'open'),('idle',-pi/2,'blink'),('idle',-pi/2,'happy')]+[('walk',i*pi/4,'open') for i in range(8)]
def frames(w): return NF if w in('pakrt','mamak','naya','rafi') else [('sit',0,'open'),('sit',.1,'open'),('sit',0,'blink'),('sit',0,'happy')] if w=='putri' else NF[:4]
def make(w,f): return man(w,*f) if w in MEN else woman(w,*f)
FUR={'belang':None}
def job(j):
    import bake;who,f,d=j;A.DET[0]=False
    if who=='belang':
        o=list(render(cat(*f),d*pi/4,w=44,h=40,foot=7));r=o[0];k=r==R('black');yy,xx=np.mgrid[0:r.shape[0],0:r.shape[1]];q=vn(xx*.10+3,yy*.13,5);r=np.where(k,np.where(q>.60,R('hair'),R('orange')),r);o[1]=np.where(k,o[1]+np.where(q>.60,.5,1.1+.5*S(xx*.9+yy*.35)),o[1]);return colorize(r,o[1],o[3]),o[3],bake.geo(o[2],o[3])
    o=list(render(make(who,f),d*pi/4,w=56,h=82 if who in MEN else 78))
    if who in MEN: o[0]=recolor(o[0],who)
    return colorize(o[0],o[1],o[3]),o[3],bake.geo(o[2],o[3])
def pjob(j):
    who,ex=j;A.DET[0]=True;o=list(render(make(who,('idle',0,ex)),-.42,w=60,h=52,foot=-18,k=3))
    if who in MEN: o[0]=recolor(o[0],who)
    return colorize(o[0],o[1],o[3]),o[3]
if __name__=='__main__':
    import sys
    from PIL import Image
    from multiprocessing import Pool
    from bake import CF
    sv=lambda a,n:Image.fromarray(a.astype(np.uint8)).save('../site/art/'+n+'.webp',lossless=True,quality=100,method=6,exact=True)
    if 'new' in sys.argv: WHO=NEW
    with Pool(4) as P:
        if 'look' in sys.argv:
            R_=P.map(pjob,[(w,e) for w in WHO for e in('open','happy')],1);O=Image.new('RGB',(len(WHO)*180,2*156+170),(120,90,90))
            for i,(c,m) in enumerate(R_): im=Image.fromarray(np.dstack([c,m*255]).astype(np.uint8));O.paste(im,(i//2*180,i%2*156),im)
            for i,(c,m,_) in enumerate(P.map(job,[(w,NF[0],d) for w in WHO for d in(0,7)],1)): im=Image.fromarray(np.dstack([c,m*255]).astype(np.uint8));O.paste(im,(i*90-10,318),im)
            O.save('../out/npc.png');sys.exit()
        for who in [a for a in sys.argv[1:] if a in WHO] or WHO+([] if 'new' in sys.argv else ['belang']):
            F=CF if who=='belang' else frames(who);J=[(who,f,d) for f in F for d in range(8)];R_=P.map(job,J,8);h,w=R_[0][1].shape;al=np.zeros((8*h,len(F)*w,4));ge=np.full((8*h,len(F)*w,3),128.)
            for (_,f,d),(c,m,gg) in zip(J,R_): i=F.index(f);al[d*h:d*h+h,i*w:i*w+w]=np.dstack([c*m[...,None],m*255]);ge[d*h:d*h+h,i*w:i*w+w]=gg[...,:3]
            sv(al,who);sv(ge,who+'_g');print(who,al.shape,flush=True)
        EX=['open','happy','sad','wow','blink'];J=[(k,e) for k in WHO for e in EX];R_=P.map(pjob,J,2);h,w=R_[0][1].shape;pt=np.zeros((len(WHO)*h,5*w,4))
        for i,(c,m) in enumerate(R_): y,x=divmod(i,5);pt[y*h:y*h+h,x*w:x*w+w]=np.dstack([c*m[...,None],m*255])
        sv(pt,'portrait_t' if 'new' in sys.argv else 'portrait_w')
