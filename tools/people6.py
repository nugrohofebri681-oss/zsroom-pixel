"""Keepers of the small shops. python3 people6.py <names>|portrait"""
import sys,numpy as np
import people2 as B
from people2 import *
A.OUT.update({'wina':dict(d=.2,main='maroon',pat='flower',trim='gold',sleeve='puff',skirt=(11.2,5.2),sock='none',shoe='black',bow='gold',c2='white'),
 'sari':dict(d=.1,main='blue',pat='dots',trim='white',sleeve='long',skirt=(11.0,4.8),sock='none',shoe='oak',bow='white',c2='white',skirtcol='navy',skirtpat=None),
 'hana':dict(d=.3,main='white',pat=None,trim='teal',sleeve='long',skirt=(10.8,4.8),sock='none',shoe='black',bow='teal',c2='white',skirtcol='teal',skirtpat=None),
 'mina':dict(d=.05,main='terra',pat='flower',trim='cream',sleeve='long',skirt=(11.6,4.8),sock='none',shoe='walnut',bow='gold',c2='white')})
HIJ.update({'wina':('black',.3),'sari':('blue',.2),'hana':('teal',.1),'mina':('maroon',-.1)})
MEN.update({'bayu':dict(cream='yellow',blue='white',navy='walnut',fhair='ink',hat=False,apron=None),'joni':dict(cream='orange',blue='black',navy='navy',fhair='ink',hat=False,apron='black')})
ALL=['wina','sari','hana','mina','bayu','joni']
fr=lambda w:NF[:4]
if __name__=='__main__':
    from PIL import Image
    from multiprocessing import Pool
    sv=lambda a,n:Image.fromarray(a.astype(np.uint8)).save('../site/art/'+n+'.webp',lossless=True,quality=100,method=6,exact=True)
    with Pool(4) as P:
        for a in sys.argv[1:]:
            if a=='portrait':
                EX=['open','happy','sad','wow','blink'];R_=P.map(pjob,[(k,e) for k in ALL for e in EX],2);h,w=R_[0][1].shape;pt=np.zeros((len(ALL)*h,5*w,4))
                for i,(c,m) in enumerate(R_): y,x=divmod(i,5);pt[y*h:y*h+h,x*w:x*w+w]=np.dstack([c*m[...,None],m*255])
                sv(pt,'portrait_h');im=Image.new('RGB',(900,len(ALL)*156),(120,90,90));q=Image.fromarray(pt.astype(np.uint8));im.paste(q,(0,0),q);im.save('../out/people6.png')
            else:
                F=fr(a);R_=P.map(job,[(a,f,d) for f in F for d in range(8)],8);h,w=R_[0][1].shape;al=np.zeros((8*h,len(F)*w,4));ge=np.full((8*h,len(F)*w,3),128.)
                for n,(c,m,gg) in enumerate(R_): i,d=divmod(n,8);al[d*h:d*h+h,i*w:i*w+w]=np.dstack([c*m[...,None],m*255]);ge[d*h:d*h+h,i*w:i*w+w]=gg[...,:3]
                sv(al,a);sv(ge,a+'_g');print(a,al.shape,flush=True)
