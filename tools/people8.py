"""The people of the long weekend in Yogyakarta, and the two batik outfits. python3 people8.py <names>|batikz|batikf|portrait"""
import sys,numpy as np
import people2 as B
from people2 import *
A.OUT.update({'laras':dict(d=.1,main='teal',pat='kawung',trim='gold',sleeve='long',skirt=(10.4,4.8),sock='none',shoe='black',bow='gold',c2='gold',skirtcol='walnut',skirtpat='parang'),
 'darmi':dict(d=.1,main='leaf',pat='flower',trim='cream',sleeve='long',skirt=(11.6,4.8),sock='none',shoe='walnut',bow='cream',c2='yellow',skirtcol='walnut',skirtpat='kawung'),
 'bsum':dict(d=.1,main='maroon',pat='flower',trim='white',sleeve='long',skirt=(11.8,4.8),sock='none',shoe='walnut',bow='white',c2='white'),
 'yem':dict(d=.1,main='orange',pat='dot',trim='white',sleeve='long',skirt=(11.4,4.8),sock='none',shoe='walnut',bow='white',c2='cream',skirtcol='navy',skirtpat='dot'),
 'dian':dict(d=.2,main='yellow',pat='knit',trim='white',sleeve='long',skirt=(10.8,5.2),sock='white',shoe='white',bow='white',c2='white',skirtcol='blue',skirtpat='pleat'),
 'batikz':dict(d=.1,main='rose',pat='flower',trim='gold',sleeve='long',skirt=(10.8,4.9),sock='none',shoe='walnut',bow='gold',c2='cream',skirtcol='walnut',skirtpat='parang')})
A.OUT['laras']['c2']='gold';A.OUT['batikz']['c2']='cream'
HIJ.update({'laras':('gold',-.9),'darmi':('sage',.2),'bsum':('rose',-.2),'yem':('teal',.2),'dian':('pink',.2)})
MEN.update({'karso':dict(cream='navy',blue='navy',navy='black',fhair='metal',hat=True,apron=None),'giman':dict(cream='orange',blue='white',navy='black',fhair='ink',hat=True,apron=None),
 'wiji':dict(cream='white',blue='blue',navy='navy',fhair='ink',hat=False,apron='maroon'),'seno':dict(cream='black',blue='yellow',navy='navy',fhair='ink',hat=False,apron=None),
 'harjo':dict(cream='walnut',blue='walnut',navy='terra',fhair='metal',hat=True,apron=None),'bagas':dict(cream='teal',blue='white',navy='black',fhair='walnut',hat=False,apron=None),
 'tejo':dict(cream='maroon',blue='black',navy='blue',fhair='ink',hat=True,apron=None),'batikf':dict(cream='walnut',blue='white',navy='navy',fhair='fhair',hat=False,apron=None)})
ALL=['laras','darmi','bsum','yem','dian','karso','giman','wiji','seno','harjo','bagas','tejo','batikz','batikf']
LOR={'karso':('walnut','gold'),'harjo':('walnut','gold'),'batikf':('walnut','gold')}   # printed cloth over the coat colour
fr=lambda w:bake.ZF if w=='batikz' else bake.FF if w=='batikf' else NF+SIT if w in('dian','bagas') else NF[:4]+SIT[:1]
def cetak(r,t,M,c,d,s=7.):
    """kawung printed on the coat, in the cell's own coordinates"""
    h,w=r.shape;V,X=np.mgrid[0:h,0:w];X=X-w/2;u=np.mod(X,s)-s/2;v=np.mod(V,s)-s/2;q=np.zeros(r.shape,bool)
    for k in(1,-1): p=(u+v*k)/1.414;n=(u-v*k)/1.414;q|=np.hypot((np.abs(p)-s*.27)/(s*.2),n/(s*.13))<1
    a=(r==R(c))&q;return np.where(a,R(d),r),np.where(a,t-.1,t)
def olah(who,o,s):
    if who=='batikf':
        o[0]=np.where(o[0]==R('cream'),R('walnut'),np.where(o[0]==R('blue'),R('white'),o[0]))
        if s==0: pass
    elif who in MEN: o[0]=recolor(o[0],who)
    if who in LOR:
        if who=='karso': o[0]=np.where(o[0]==R('navy'),R('walnut'),o[0])
        o[0],o[1]=cetak(o[0],o[1],o[3],*LOR[who],s=8. if s<3 else 12)
    return o
def buat(w,f): return zila(w,*f) if w=='batikz' else febri(*f) if w=='batikf' else make(w,f)
def job8(j):
    who,f,d=j;A.DET[0]=False;m=who in MEN;o=olah(who,list(render(buat(who,f),d*pi/4,w=56,h=82 if m else 78)),2);return colorize(o[0],o[1],o[3]),o[3],bake.geo(o[2],o[3])
def pjob8(j):
    who,ex=j;A.DET[0]=True;o=olah(who,list(render(buat(who,('idle',0,ex)),.42 if who=='batikz' else -.42,w=60,h=52,foot=-18,k=3)),3);return colorize(o[0],o[1],o[3]),o[3]
if __name__=='__main__':
    from PIL import Image
    from multiprocessing import Pool
    sv=lambda a,n:Image.fromarray(a.astype(np.uint8)).save('../site/art/'+n+'.webp',lossless=True,quality=90,method=4,exact=True)
    with Pool(4) as P:
        for a in sys.argv[1:]:
            if a=='portrait':
                EX=['open','happy','sad','wow','blink'];R_=P.map(pjob8,[(k,e) for k in ALL for e in EX],2);h,w=R_[0][1].shape;pt=np.zeros((len(ALL)*h,5*w,4))
                for i,(c,m) in enumerate(R_): y,x=divmod(i,5);pt[y*h:y*h+h,x*w:x*w+w]=np.dstack([c*m[...,None],m*255])
                sv(pt,'portrait_n');im=Image.new('RGB',(900,len(ALL)*156),(120,90,90));q=Image.fromarray(pt.astype(np.uint8));im.paste(q,(0,0),q);im.save('../out/people8.png')
            elif a=='look':
                O=Image.new('RGB',(len(ALL)*92,360),(120,90,90))
                for i,(c,m,_) in enumerate(P.map(job8,[(w,('idle',-pi/2,'open'),d) for d in(0,6) for w in ALL],1)): im=Image.fromarray(np.dstack([c,m*255]).astype(np.uint8));O.paste(im,(i%len(ALL)*92-10,i//len(ALL)*180),im)
                O.save('../out/look8.png')
            else:
                F=fr(a);R_=P.map(job8,[(a,f,d) for f in F for d in range(8)],8);h,w=R_[0][1].shape;al=np.zeros((8*h,len(F)*w,4));ge=np.full((8*h,len(F)*w,3),128.)
                for n,(c,m,gg) in enumerate(R_): i,d=divmod(n,8);al[d*h:d*h+h,i*w:i*w+w]=np.dstack([c*m[...,None],m*255]);ge[d*h:d*h+h,i*w:i*w+w]=gg[...,:3]
                sv(al,a);sv(ge,a+'_g');print(a,al.shape,flush=True)
