"""Campus people. python3 people3.py <names>|portrait|look"""
import sys,numpy as np
import people2 as B
from people2 import *
A.OUT.update({'salma':dict(d=0,main='teal',pat='flower',trim='gold',sleeve='long',skirt=(11.0,4.6),sock='none',shoe='black',bow='gold',c2='white',skirtcol='navy',skirtpat=None),
 'ida':dict(d=.1,main='orange',pat='flower',trim='cream',sleeve='long',skirt=(11.6,4.8),sock='none',shoe='walnut',bow='orange',c2='white'),
 'tika':dict(d=.1,main='yellow',pat='plaid',trim='white',sleeve='long',skirt=(10.8,5.0),sock='white',shoe='white',bow='navy',c2='white',skirtcol='navy',skirtpat=None)})
A.OUT['ratna']=dict(d=0,main='plum',pat='dots',trim='gold',sleeve='long',skirt=(11.2,4.6),sock='none',shoe='black',bow='gold',c2='white',skirtcol='black',skirtpat=None)
HIJ.update({'ratna':('rose',-.2),'salma':('cream',-.6),'ida':('leaf',.1),'tika':('lilac',.1)})
MEN.update({'satpam':dict(cream='navy',blue='white',navy='black',fhair='ink',hat=False,apron=None),'irfan':dict(cream='plum',blue='gold',navy='black',fhair='metal',hat=False,apron=None),
 'munir':dict(cream='walnut',blue='cream',navy='navy',fhair='metal',hat=True),'fajar':dict(cream='orange',blue='white',navy='navy',fhair='ink',hat=False,apron=None)})
ALL=['salma','ida','tika','satpam','irfan','munir','fajar','ratna']
fr=lambda w:NF+SIT if w in('tika','fajar') else NF[:4]
if __name__=='__main__':
    from PIL import Image
    from multiprocessing import Pool
    sv=lambda a,n:Image.fromarray(a.astype(np.uint8)).save('../site/art/'+n+'.webp',lossless=True,quality=100,method=6,exact=True)
    with Pool(4) as P:
        for a in sys.argv[1:]:
            if a=='portrait':
                EX=['open','happy','sad','wow','blink'];R_=P.map(pjob,[(k,e) for k in ALL for e in EX],2);h,w=R_[0][1].shape;pt=np.zeros((len(ALL)*h,5*w,4))
                for i,(c,m) in enumerate(R_): y,x=divmod(i,5);pt[y*h:y*h+h,x*w:x*w+w]=np.dstack([c*m[...,None],m*255])
                sv(pt,'portrait_c');im=Image.new('RGB',(900,len(ALL)*156),(120,90,90));q=Image.fromarray(pt.astype(np.uint8));im.paste(q,(0,0),q);im.save('../out/people3.png')
            else:
                F=fr(a);R_=P.map(job,[(a,f,d) for f in F for d in range(8)],8);h,w=R_[0][1].shape;al=np.zeros((8*h,len(F)*w,4));ge=np.full((8*h,len(F)*w,3),128.)
                for n,(c,m,gg) in enumerate(R_): i,d=divmod(n,8);al[d*h:d*h+h,i*w:i*w+w]=np.dstack([c*m[...,None],m*255]);ge[d*h:d*h+h,i*w:i*w+w]=gg[...,:3]
                sv(al,a);sv(ge,a+'_g');print(a,al.shape,flush=True)
