"""The people of Sabang, beach clothes, snorkel gear and swimmers. python3 people9.py <names>|look|portrait"""
import sys,numpy as np
import people8 as E
from people8 import *
A.OUT.update({'mutia':dict(d=.1,main='navy',pat=None,trim='gold',sleeve='long',skirt=(10.6,4.8),sock='none',shoe='black',bow='gold',c2='white',skirtcol='navy',skirtpat='pleat'),
 'nur':dict(d=.1,main='orange',pat='flower',trim='white',sleeve='long',skirt=(11.6,4.8),sock='none',shoe='walnut',bow='white',c2='white'),
 'laila':dict(d=.2,main='mint',pat='flower',trim='white',sleeve='long',skirt=(11.2,4.8),sock='none',shoe='walnut',bow='pink',c2='white',skirtcol='teal',skirtpat='pleat'),
 'lina':dict(d=.1,main='yellow',pat='dot',trim='maroon',sleeve='long',skirt=(10.8,5.),sock='none',shoe='white',bow='maroon',c2='white',skirtcol='maroon',skirtpat=None),
 'pantaiz':dict(d=.25,main='mint',pat='flower',trim='white',sleeve='puff',skirt=(13.2,7.2),sock='none',shoe='walnut',bow='orange',c2='white'),
 'selamz':dict(d=.2,main='teal',pat=None,trim='pink',sleeve='long',skirt=(9.8,11.6),sock='kain',shoe='navy',bow='pink',c2='white',skirtcol='navy',skirtpat=None)})
HIJ.update({'mutia':('teal',-.1),'nur':('maroon',-.2),'laila':('rose',.1),'lina':('orange',.1)})
MEN.update({'agam':dict(cream='white',blue='navy',navy='navy',fhair='ink',hat=False,apron=None),'rizal':dict(cream='maroon',blue='black',navy='blue',fhair='ink',hat=False,apron=None),
 'nyak':dict(cream='blue',blue='white',navy='walnut',fhair='metal',hat=True,apron=None),'syukri':dict(cream='teal',blue='yellow',navy='navy',fhair='walnut',hat=False,apron=None),
 'tam':dict(cream='white',blue='white',navy='black',fhair='ink',hat=False,apron='maroon'),
 'pantaif':dict(cream='teal',blue='white',navy='sand',fhair='fhair',hat=False,apron=None),'selamf':dict(cream='navy',blue='navy',navy='black',fhair='fhair',hat=False,apron=None)})
ALL=['agam','mutia','rizal','nyak','syukri','nur','laila','tam','lina','pantaiz','pantaif','selamz','selamf']
SWIM=[('renang',i*pi/4,'open') for i in range(8)]+[('apung',i*pi/2,'open') for i in range(4)]+[('apung',0,'happy'),('renang',0,'happy')]
fr=lambda w:SWIM if w in('renangz','renangf') else bake.ZF if w in('pantaiz','selamz') else bake.FF if w in('pantaif','selamf') else NF+SIT if w in('syukri','lina') else NF[:4]+SIT[:1]
BAG=(34,35,36,37)
def up(pr,f,b): return [(lambda P,q=q:q((P[0],P[1],P[2]-b)),(lambda P,g,N,m=m:m((P[0],P[1],P[2]-b),g,N)) if callable(m) else m)+tuple(r) for q,m,*r in f]
def topi():
    """wide straw hat with a ribbon"""
    def anyam_(P,g,N): az=np.arctan2(P[0],P[1]);r=np.hypot(P[0],P[1]);return rn(P[0],'sand'),.2+.5*S(r*2.6)*S(az*22)
    return [(smin(2.,cyl((0,-1.4,52.2),21.5,1.3,.6,.93),ell((0,-1.4,54.5),(13.6,13.0,10.4))),anyam_,70,.5),(lambda P:np.maximum(np.abs(P[2]-55.6)-1.7,np.maximum(ell((0,-1.4,54.5),(14.5,13.9,11.2))(P),-50.-P[2])),('orange',.4),71,.5)]
def masker(naik=False,c='orange'):
    """diving mask and snorkel; naik: pushed up on the forehead"""
    dz=10.5 if naik else 0;df=-2.6 if naik else 0
    kaca_=sub(box((0,8+df,39.8+dz),(11.9,7.4,5.9),2.6),box((0,13+df,39.8+dz),(9.7,14,4.1),2.))
    pr=[(kaca_,(c,.3),72,1.5),(lambda P:np.maximum(torus((0,-1.2,40.6+dz*.9),15.9-(3.4 if naik else 0),1.25,2)(P),P[1]-5),('black',.5),73)]
    if naik: pr.append((box((0,9.6,50.3),(9.8,1.8,4.2),2.),('blue',1.4),74,2.5))
    else: pr+=[(cap((-9.5,10.5,33.4),(-16.3,4.5,36),1.35),('black',.6),75),(cap((-16.3,4.5,36),(-17.6,.5,58),1.5),(c,.6),76,1),(cap((-17.6,.5,58),(-17.0,-3,63.5),1.5),('yellow',.9),77,1)]
    return pr
def rompi(c='orange',lb=6.9):
    """life vest: puffy panels, straps, buckles"""
    f=lambda P:np.maximum(np.maximum(smin(2.5,cap((0,.2,15.8),(0,.2,25.2),lb+.6,lb),cap((-4.6,.2,26.2),(4.6,.2,26.2),4.1))(P),14.6-P[2]),-np.maximum(np.abs(P[0])-.55,-P[1]+2.))
    def m(P,g,N): x,f_,z=P;t=.25-.9*(np.abs(np.mod(z,4.6)-2.3)>2.05);r=np.where(np.abs(z-18.6)<.75,R('navy'),np.where((np.abs(np.abs(x)-4.2)<.7)&(z>20),R('yellow'),R(c)));return r,t
    return [(f,m,78,.6),(box((0,7.6,18.6),(1.5,.7,1.1),.4),('white',.5),79,1)]
def fin(a,t,c,i):
    d=np.array(t)-np.array(a);d=d/(np.linalg.norm(d)+1e-6);e=tuple(np.array(t)+d*9.5);return [(smin(1.,cap(tuple(a),tuple(t),2.6,2.5),cap(tuple(t),e,2.4,3.1)),(c,.3),90+i,1)]
def putar(pr,a,zc=24.,dz=0.):
    """lay the body forward by angle a around its middle"""
    c,s=np.cos(a),np.sin(a)
    def q(P): f,z=P[1],P[2]-dz;return (P[0],f*c-z*s,f*s+z*c+zc)
    return [(lambda P,f=f:f(q(P)),(lambda P,g,N,m=m:m(q(P),g,N)) if callable(m) else m)+tuple(r) for f,m,*r in pr]
def perenang(who,pose,p,expr):
    z=who=='renangz';c='pink' if z else 'yellow';kaki=.42*S(p)
    if z:
        base=zila('selamz','walk' if pose=='renang' else 'idle',pi/2,expr);base=[q for q in base if not(len(q)>2 and 40<=q[2]<=57)]
        if pose=='renang': h=zila_head(expr,.10*S(p),.55+.2*S(p+1));nh=len(zila_head(expr));base=[q for q in base[nh:]]+h
        U=0;rs='teal';rc='navy';hw=3.7;sw=6.1;z0=14
    else:
        base=[q for q in febri('idle',0,expr) if not(len(q)>2 and(40<=q[2]<=57 or q[2] in BAG))];base=[(lambda P,f=f:f((P[0],P[1],P[2]+3.2)),(lambda P,g,N,m=m:m((P[0],P[1],P[2]+3.2),g,N)) if callable(m) else m)+tuple(r) for f,m,*r in base];rs='cream';rc='navy';hw=3.6;sw=7.;z0=15
    kep=lambda q:len(q)>2 and(q[2] in(1,2,3,12) or(z and(q[2]<=29)))
    hd_=[q for q in base if kep(q)]+masker(False,c);pr=[q for q in base if not kep(q)]+rompi('orange',6.6 if z else 7.1)+(putar(hd_,-.80,zc=31.,dz=31.) if pose=='renang' else hd_)
    for i,s in enumerate((-1,1)):
        k=kaki*s if pose=='renang' else .5*S(p+i*pi)
        hp=(s*hw,0,z0);kn=(s*hw,7.*k+1.2,8.0);an=(s*hw,11.*k-1.5*abs(k),1.4);tt=(s*(hw+.3),13.*k-1.2,-2.5)
        pr.append((limb(hp,kn,an,3.2 if z else 3.6,2.4),(rc,.3),40+i));pr+=fin(an,tt,c,i)
        shd=(s*sw,0,26.2)
        if pose=='renang': u=S(p*.5+(0 if s>0 else .0));el=(s*(sw+4.2),3.+2*u,29.+1.5*u);hd=(s*(sw+1.5+3.5*(1-u)),8.+1.*u,35.+3.5*u)
        else: el=(s*(sw+4.6),1.5,23.5+1.6*S(p+.6));hd=(s*(sw+9.),3.,24.5+3.4*S(p+.2))
        pr.append((limb(shd,el,hd,2.9 if z else 3.2,2.5),(rs,.3),50+i));d=np.array(hd)-np.array(el);d=d/np.linalg.norm(d);pr.append((ell(tuple(np.array(hd)+d*1.8),(2.2,2.2,2.3)),('skin',.75),54+i))
    return putar(pr,1.18 if pose=='renang' else .16,zc=27.,dz=34.+.9*S(p))
def buat9(w,f):
    if w in('renangz','renangf'): return perenang(w,*f)
    pose,p,ex=f
    b={'walk':.9*abs(C(p))-.2,'idle':.35*S(p),'sit':-3.,'kneel':-9.5}
    if w in('pantaiz','selamz'):
        pr=zila(w,*f);return pr+up(pr,topi() if w=='pantaiz' else masker(True,'pink')+rompi(),b.get(pose,0))
    if w in('pantaif','selamf'):
        bf={'walk':b['walk'],'idle':b['idle'],'sit':-6.5,'cross':-12.}.get(pose,0)+3.2;pr=[q for q in febri(*f) if not(len(q)>2 and q[2] in BAG)];return pr+(up(pr,masker(True,'yellow')+rompi('orange',7.4),bf) if w=='selamf' else [])
    return make(w,f)
def olah9(w,o,s):
    if w=='renangf': w='selamf'
    if w in MEN: o[0]=recolor(o[0],w)
    if w=='pantaif':   # white hibiscus over the shirt
        h,wd=o[0].shape;V,X=np.mgrid[0:h,0:wd];q_=11. if s<3 else 16.;row=np.floor(V/q_);u=np.mod(X+row*q_/2,q_)-q_/2;v=np.mod(V,q_)-q_/2;r=np.hypot(u,v);a=np.arctan2(v,u);k=o[0]==R('teal');e=k&(r<q_*(.25+.09*np.cos(a*5)));o[0]=np.where(e,R('white'),o[0]);o[1]=np.where(e,o[1]+.5,o[1]);e=k&(r<q_*.09);o[0]=np.where(e,R('orange'),o[0])
    return o
def job9(j):
    who,f,d=j;A.DET[0]=False;sw=who in('renangz','renangf');kw=dict(w=96,h=84,foot=6) if sw else dict(w=56,h=82 if who in MEN else 78);o=olah9(who,list(render(buat9(who,f),d*pi/4,**kw)),2);return colorize(o[0],o[1],o[3]),o[3],bake.geo(o[2],o[3])
def pjob9(j):
    who,ex=j;A.DET[0]=True;o=olah9(who,list(render(buat9(who,('idle',0,ex)),.42 if who in('pantaiz','selamz') else -.42,w=60,h=52,foot=-18,k=3)),3);return colorize(o[0],o[1],o[3]),o[3]
if __name__=='__main__':
    from PIL import Image
    from multiprocessing import Pool
    sv=lambda a,n:Image.fromarray(a.astype(np.uint8)).save('../site/art/'+n+'.webp',lossless=True,quality=90,method=4,exact=True)
    with Pool(4) as P:
        for a in sys.argv[1:]:
            if a=='portrait':
                EX=['open','happy','sad','wow','blink'];R_=P.map(pjob9,[(k,e) for k in ALL for e in EX],2);h,w=R_[0][1].shape;pt=np.zeros((len(ALL)*h,5*w,4))
                for i,(c,m) in enumerate(R_): y,x=divmod(i,5);pt[y*h:y*h+h,x*w:x*w+w]=np.dstack([c*m[...,None],m*255])
                sv(pt,'portrait_o');im=Image.new('RGB',(900,len(ALL)*156),(120,90,90));q=Image.fromarray(pt.astype(np.uint8));im.paste(q,(0,0),q);im.save('out/people9.png')
            elif a=='look':
                O=Image.new('RGB',(13*112,164*2+172*3),(70,110,130));J=[(w,('idle',-pi/2,'open'),d) for d in(0,6) for w in ALL]+[(w,f,d) for w,f in(('renangz',SWIM[2]),('renangf',SWIM[6]),('renangz',SWIM[8])) for d in range(7)]
                for i,(c,m,_) in enumerate(P.map(job9,J,1)):
                    im=Image.fromarray(np.dstack([c,m*255]).astype(np.uint8))
                    if i<26: O.paste(im,(i%13*112,i//13*164),im)
                    else: k=i-26;O.paste(im,(k%7*196,328+k//7*172),im)
                O.save('out/look9.png')
            else:
                F=fr(a);R_=P.map(job9,[(a,f,d) for f in F for d in range(8)],4);h,w=R_[0][1].shape;al=np.zeros((8*h,len(F)*w,4));ge=np.full((8*h,len(F)*w,3),128.)
                for n,(c,m,gg) in enumerate(R_): i,d=divmod(n,8);al[d*h:d*h+h,i*w:i*w+w]=np.dstack([c*m[...,None],m*255]);ge[d*h:d*h+h,i*w:i*w+w]=gg[...,:3]
                sv(al,a);sv(ge,a+'_g');print(a,al.shape,flush=True)
