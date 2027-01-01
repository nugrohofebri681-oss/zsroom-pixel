import numpy as np, json, sys, time
from multiprocessing import Pool
from PIL import Image
import actor as A
from actor import *
OUTD='../site/art/'
def sv(a,n): Image.fromarray(a.astype(np.uint8)).save(OUTD+n+'.webp',lossless=True,quality=100,method=6,exact=True)
def geo(N,M):
    q=lambda v:np.clip(np.round((v*.5+.5)*63),0,63)*4
    return np.dstack([q(N[0]),q(N[2]),np.zeros(M.shape),np.full(M.shape,255)])*1.
ZF=[('walk',i*pi/4,'open') for i in range(8)]+[('idle',-pi/2,'open'),('idle',pi/2,'open'),('idle',-pi/2,'blink'),('idle',-pi/2,'happy'),('sit',0,'open'),('sit',0,'blink'),('sit',0,'happy'),('kneel',.1,'happy'),('kneel',1.6,'happy'),('kneel',3.1,'happy')]
FF=[('walk',i*pi/4,'open') for i in range(8)]+[('idle',-pi/2,'open'),('idle',pi/2,'open'),('idle',0,'blink'),('idle',0,'happy'),('wave',-1.5,'happy'),('wave',1.5,'happy'),('cross',0,'open'),('cross',0,'blink'),('cross',0,'happy'),('sit',0,'open'),('sit',0,'blink'),('sit',0,'happy')]
CF=[('walk',i*pi/3,'open') for i in range(6)]+[('sit',-1.5,'open'),('sit',1.5,'open'),('sit',0,'shut'),('loaf',-1.5,'open'),('loaf',1.5,'shut'),('sleep',-1.5,'shut'),('sleep',1.5,'shut')]
def job(j):
    who,f,d=j;A.DET[0]=False;yaw=d*pi/4
    if who in OUT: p=zila(who,*f);o=render(p,yaw)
    elif who=='febri': o=render(febri(*f),yaw,w=56,h=82)
    else: o=render(cat(*f),yaw,w=44,h=40,foot=7)
    return colorize(o[0],o[1],o[3]),o[3],geo(o[2],o[3])
def pjob(j):
    who,ex=j[:2];A.DET[0]=True;A.MASK[0]=False;p=febri('idle',0,ex) if who=='febri' else zila(who,'idle',0,ex);o=render(p,-.42 if who=='febri' else .42,w=60,h=52,foot=-18,k=3);return colorize(o[0],o[1],o[3]),o[3]
def mjob(j):
    ex,view,mask=j;A.DET[0]=True;A.MASK[0]=mask;o=render(zila('pink','idle',0,ex),.42 if view==3 else 0.,w=60,h=52,foot=-18,k=view);A.MASK[0]=False;M=o[3]
    if mask: return np.concatenate([np.dstack([M*0+255.]*3+[(o[0]==R(k))*M*255.]) for k in('teal','lilac','sage')],0)  # rows: cheek, lip, lid
    c=colorize(o[0],o[1],M);return np.dstack([c*M[...,None],M*255])
if __name__=='__main__' and 'extra' in sys.argv:
    EX=['open','happy','sad','wow','blink'];t0=time.time()
    with Pool(4) as P:
        a=P.map(mjob,[(e,3,True) for e in EX]);sv(np.hstack(a),'portrait_m')
        a=P.map(mjob,[(e,5,m) for m in(False,True) for e in('open','happy','blink')],1);sv(np.hstack(a[:3]),'rias');sv(np.hstack(a[3:]),'rias_m')
        J=[(k,e) for k in list(OUT)+['febri'] for e in EX];R_=P.map(pjob,J,2);h,w=R_[0][1].shape;pt=np.zeros((len(J)//5*h,5*w,4))
        for i,(c,m) in enumerate(R_): y,x=divmod(i,5);pt[y*h:y*h+h,x*w:x*w+w]=np.dstack([c*m[...,None],m*255])
        sv(pt,'portrait')
        for who in('brown','black','white','casual'):
            J=[(who,f,d) for f in ZF for d in range(8)];R_=P.map(job,J,8);h,w=R_[0][1].shape;al=np.zeros((8*h,len(ZF)*w,4));ge=np.full((8*h,len(ZF)*w,3),128.)
            for (_,f,d),(c,m,gg) in zip(J,R_): i=ZF.index(f);al[d*h:d*h+h,i*w:i*w+w]=np.dstack([c*m[...,None],m*255]);ge[d*h:d*h+h,i*w:i*w+w]=gg[...,:3]
            sv(al,who);sv(ge,who+'_g');print(who,time.time()-t0,flush=True)
elif __name__=='__main__' and 'room' not in sys.argv:
    t0=time.time();meta={}
    with Pool(4) as P:
        for who,F in ([('febri',FF)] if 'febri' in sys.argv else [(k,ZF) for k in OUT]+[('febri',FF),('oyen',CF)]):
            J=[(who,f,d) for f in F for d in range(8)];R_=P.map(job,J,8);h,w=R_[0][1].shape;al=np.zeros((8*h,len(F)*w,4));ge=np.zeros((8*h,len(F)*w,4));ge[...,:2]=128;ge[...,3]=255
            for (_,f,d),(c,m,gg) in zip(J,R_): i=F.index(f);al[d*h:d*h+h,i*w:i*w+w]=np.dstack([c*m[...,None],m*255]);ge[d*h:d*h+h,i*w:i*w+w]=gg
            sv(al,who);sv(ge[...,:3],who+'_g');meta[who]=dict(w=w,h=h);print(who,al.shape,time.time()-t0,flush=True)
        if 'febri' in sys.argv: sys.exit()
        EX=['open','happy','sad','wow','blink'];J=[(k,e) for k in list(OUT)+['febri'] for e in EX];R_=P.map(pjob,J,2);h,w=R_[0][1].shape;pt=np.zeros((6-1)*h*1*(w*5)*4).reshape((5)*h,5*w,4) if False else np.zeros((len(J)//5*h,5*w,4))
        for i,(c,m) in enumerate(R_): y,x=divmod(i,5);pt[y*h:y*h+h,x*w:x*w+w]=np.dstack([c*m[...,None],m*255])
        sv(pt,'portrait');meta['portrait']=dict(w=w,h=h)
if __name__=='__main__' and 'extra' not in sys.argv:
    # room
    import room;g=room.g;
    Zh=g.Z.copy();g.ao();g.outline();c,a=g.color();c[~a]=(16,9,22)
    q=lambda v:np.clip(np.round((v*.5+.5)*127),0,127)*2
    Zc=np.clip(g.Z,0,127)
    sv(c,'room');sv(np.dstack([q(g.N[...,0]),q(g.N[...,2]),np.round(Zc*2)]),'room_g');sv(np.dstack([g.em*255,g.sp*20,np.clip(g.occ*900,0,255)]),'room_e')
    # top-down height map (1 unit/px) for real-time shadow tracing
    H=np.zeros((240,640));K=2;yy,xx=np.mgrid[0:g.H,0:g.W];Yw=(yy-g.oy)/K+g.Z;Xw=xx/K;ok=(g.Z>2)&(Yw>7)&(g.oid>0);X=np.clip(Xw[ok].astype(int),0,639);Y=np.clip(Yw[ok].astype(int),0,239);np.maximum.at(H,(Y,X),g.Z[ok])
    # fill small gaps left by occluded pixels
    for _ in range(2): n=np.stack([np.roll(H,s,ax) for s in(1,-1) for ax in(0,1)]);H=np.where(H==0,np.where((n>0).sum(0)>=3,n.max(0),0),H)
    sv(np.dstack([H*2]*3),'room_h');v=np.load('../out/view.npz');sv(np.dstack([v['c'],v['a']*255]),'view');sv(np.dstack([v['em']*255]*3),'view_e')

