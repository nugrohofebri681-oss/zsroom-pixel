"""Airport staff and the people of Yogyakarta. python3 people7.py <names>|portrait"""
import sys,numpy as np
import people2 as B
from people2 import *
A.OUT.update({'rina':dict(d=.2,main='leaf',pat=None,trim='gold',sleeve='long',skirt=(10.6,4.8),sock='none',shoe='black',bow='gold',c2='white',skirtcol='black',skirtpat=None),
 'vina':dict(d=.2,main='maroon',pat=None,trim='gold',sleeve='long',skirt=(10.4,5.0),sock='none',shoe='black',bow='gold',c2='white',skirtcol='maroon',skirtpat='flower'),
 'cutwa':dict(d=.1,main='orange',pat='flower',trim='cream',sleeve='long',skirt=(11.6,4.8),sock='none',shoe='walnut',bow='cream',c2='yellow'),
 'sekar':dict(d=-.1,main='walnut',pat='flower',trim='gold',sleeve='puff',skirt=(11.0,4.8),sock='none',shoe='oak',bow='gold',c2='gold',skirtcol='walnut',skirtpat='dots'),
 'ning':dict(d=.2,main='sage',pat='flower',trim='white',sleeve='puff',skirt=(11.6,4.8),sock='none',shoe='walnut',bow='walnut',c2='white',skirtcol='maroon',skirtpat='dots')})
HIJ.update({'rina':('leaf',-.3),'vina':('navy',-.1),'cutwa':('cream',.1),'sekar':('terra',.1),'ning':('gold',-.3)})
MEN.update({'arga':dict(cream='blue',blue='white',navy='navy',fhair='ink',hat=False,apron=None),'tomo':dict(cream='navy',blue='navy',navy='black',fhair='ink',hat=True,apron=None),
 'gilang':dict(cream='black',blue='cream',navy='navy',fhair='ink',hat=False,apron='walnut'),'pakno':dict(cream='walnut',blue='gold',navy='black',fhair='metal',hat=True,apron=None)})
ALL=['rina','vina','cutwa','sekar','ning','arga','tomo','gilang','pakno']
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
                sv(pt,'portrait_j');im=Image.new('RGB',(900,len(ALL)*156),(120,90,90));q=Image.fromarray(pt.astype(np.uint8));im.paste(q,(0,0),q);im.save('../out/people7.png')
            else:
                F=fr(a);R_=P.map(job,[(a,f,d) for f in F for d in range(8)],8);h,w=R_[0][1].shape;al=np.zeros((8*h,len(F)*w,4));ge=np.full((8*h,len(F)*w,3),128.)
                for n,(c,m,gg) in enumerate(R_): i,d=divmod(n,8);al[d*h:d*h+h,i*w:i*w+w]=np.dstack([c*m[...,None],m*255]);ge[d*h:d*h+h,i*w:i*w+w]=gg[...,:3]
                sv(al,a);sv(ge,a+'_g');print(a,al.shape,flush=True)
