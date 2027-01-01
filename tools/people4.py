"""Beach people. python3 people4.py <names>|portrait"""
import sys,numpy as np
import people2 as B
from people2 import *
A.OUT.update({'maneh':dict(d=.05,main='maroon',pat='flower',trim='gold',sleeve='long',skirt=(11.6,4.8),sock='none',shoe='walnut',bow='gold',c2='white'),
 'yus':dict(d=.1,main='teal',pat='flower',trim='cream',sleeve='long',skirt=(11.0,4.8),sock='none',shoe='oak',bow='teal',c2='white',skirtcol='walnut',skirtpat=None),
 'dara':dict(d=.1,main='blue',pat='dots',trim='white',sleeve='long',skirt=(10.6,5.0),sock='none',shoe='oak',bow='white',c2='white',skirtcol='cream',skirtpat=None)})
HIJ.update({'maneh':('gold',-.1),'yus':('pink',.1),'dara':('white',-.2)})
MEN.update({'din':dict(cream='teal',blue='white',navy='black',fhair='ink',hat=False,apron='maroon'),'wali':dict(cream='leaf',blue='cream',navy='walnut',fhair='ink',hat=False,apron=None),'kaoy':dict(cream='blue',blue='cream',navy='walnut',fhair='metal',hat=True)})
ALL=['maneh','din','wali','kaoy','yus','dara']
fr=lambda w:NF+SIT if w in('dara',) else NF[:4]
if __name__=='__main__':
    from PIL import Image
    from multiprocessing import Pool
    sv=lambda a,n:Image.fromarray(a.astype(np.uint8)).save('../site/art/'+n+'.webp',lossless=True,quality=100,method=6,exact=True)
    with Pool(4) as P:
        for a in sys.argv[1:]:
            if a=='portrait':
                EX=['open','happy','sad','wow','blink'];R_=P.map(pjob,[(k,e) for k in ALL for e in EX],2);h,w=R_[0][1].shape;pt=np.zeros((len(ALL)*h,5*w,4))
                for i,(c,m) in enumerate(R_): y,x=divmod(i,5);pt[y*h:y*h+h,x*w:x*w+w]=np.dstack([c*m[...,None],m*255])
                sv(pt,'portrait_p');im=Image.new('RGB',(900,len(ALL)*156),(120,90,90));q=Image.fromarray(pt.astype(np.uint8));im.paste(q,(0,0),q);im.save('../out/people4.png')
            else:
                F=fr(a);R_=P.map(job,[(a,f,d) for f in F for d in range(8)],8);h,w=R_[0][1].shape;al=np.zeros((8*h,len(F)*w,4));ge=np.full((8*h,len(F)*w,3),128.)
                for n,(c,m,gg) in enumerate(R_): i,d=divmod(n,8);al[d*h:d*h+h,i*w:i*w+w]=np.dstack([c*m[...,None],m*255]);ge[d*h:d*h+h,i*w:i*w+w]=gg[...,:3]
                sv(al,a);sv(ge,a+'_g');print(a,al.shape,flush=True)
