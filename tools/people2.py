"""Stage 2b people: Zila's work uniform, D'Mentai staff and guests, the beauty studio owner, umbrellas.
   python3 people2.py look | <name> | portrait | payung"""
import sys,numpy as np
from core import *
import actor as A
from actor import *
import npc
from npc import *
import bake
A.OUT.update({'kerja':dict(d=.3,main='black',pat=None,trim='orange',sleeve='puff',skirt=(11.6,10.4),sock='white',shoe='black',bow='orange',c2='white',skirtcol='black',skirtpat=None),
 'rani':dict(d=.3,main='black',pat=None,trim='orange',sleeve='long',skirt=(10.4,5.0),sock='none',shoe='black',bow='orange',c2='white',skirtcol='black',skirtpat=None),
 'lala':dict(d=.1,main='lilac',pat='flower',trim='white',sleeve='long',skirt=(11.0,5.0),sock='white',shoe='white',bow='lilac',c2='white'),
 'intan':dict(d=.2,main='rose',pat=None,trim='white',sleeve='long',skirt=(10.8,5.0),sock='none',shoe='rose',bow='gold',c2='white',skirtcol='white',skirtpat='pleat')})
HIJ.update({'rani':('black',.7),'lala':('cream',-.3),'intan':('pink',.1)})
MEN['yoga']=dict(cream='leaf',blue='white',navy='navy',fhair='walnut',hat=False,apron=None)
SIT=[('sit',0,'open'),('sit',0,'blink'),('sit',0,'happy')]
def frames(w): return bake.ZF if w=='kerja' else NF+SIT if w in('naya','rafi','lala','yoga') else NF if w=='rani' else NF[:4]
def apron(who,b,z0,z1,c,t):
    def ap(P): z=P[2]-b;u=np.clip((z-5)/(22.5-5),0,1);rad=5.6+(OUT[who]['skirt'][0]+(2.1 if who=='kerja' else .7)-5.0)*(1-u)**.85;k=np.hypot(P[0],P[1]*1.12);return np.maximum(np.maximum(np.maximum((k-rad)*.72,-(k-rad+1.2)*.7),np.abs(P[0])-6.3-.14*(20-z)),np.maximum(np.maximum(z0-z,z-z1),2-P[1]))
    def am(P,g,N): z=P[2]-b;e=(np.abs(P[0])>5.3+.14*(20-z))|(z<z0+1);h=np.hypot(P[0],(z-17.3)*1.1)<1.9;r=np.where(e|h,R(t),R(c));return r,np.where(h,.4,.1+.25*S(P[0]*1.3))
    return (ap,am,60)
def make(w,f):
    if w=='kerja': b={'walk':.9*abs(C(f[1]))-.2,'idle':.35*S(f[1]),'kneel':-9.5}.get(f[0],-3.);return zila(w,*f)+([apron(w,b,9.5,23,'orange','black')] if f[0] in('walk','idle') else [])
    p=npc.make(w,f)
    if w=='rani': b={'walk':.9*abs(C(f[1]))-.2,'idle':.35*S(f[1])}.get(f[0],-3.);p=p+[apron(w,b,7,23,'orange','black')]
    return p
def job(j):
    who,f,d=j;A.DET[0]=False;o=list(render(make(who,f),d*pi/4,w=56,h=82 if who in MEN else 78))
    if who in MEN: o[0]=recolor(o[0],who)
    return colorize(o[0],o[1],o[3]),o[3],bake.geo(o[2],o[3])
def pjob(j):
    who,ex=j;A.DET[0]=True;o=list(render(make(who,('idle',0,ex)),.42 if who=='kerja' else -.42,w=60,h=52,foot=-18,k=3))
    if who in MEN: o[0]=recolor(o[0],who)
    return colorize(o[0],o[1],o[3]),o[3]
def rjob(j):   # make-up areas on a client's face: cheek, lip, lid (only pixels that change when the mask is on)
    who,ex=j;A.DET[0]=True;r=[]
    for m in(True,False): A.MASK[0]=m;r.append(render(make(who,('idle',0,ex)),-.42,w=60,h=52,foot=-18,k=3))
    A.MASK[0]=False;M=r[0][3];return np.concatenate([np.dstack([M*0+255.]*3+[((r[0][0]==R(k))&(r[1][0]!=R(k)))*M*255.]) for k in('teal','lilac','sage')],0)
ALL=['kerja','rani','lala','intan','yoga']
if __name__=='__main__':
    from PIL import Image
    from multiprocessing import Pool
    sv=lambda a,n:Image.fromarray(a.astype(np.uint8)).save('../site/art/'+n+'.webp',lossless=True,quality=100,method=6,exact=True)
    a=sys.argv[1]
    if a=='payung':
        import props;from props import use;q=lambda v:np.clip(np.round((v*.5+.5)*63),0,63)*4;L=[]
        for c,t in(('pink','maroon'),('navy','gold')):
            g=G(75,90,37,84);use(g);g.obj();g.line((9,-20),(4,-76),1.1,'metal',4,2);g.line((9,-20),(9,-16),1.6,'walnut',3,2)
            def cov(P):
                x,y,z=P;an=np.arctan2(y,x-3);rim=57-1.6*np.abs(S(an*4));o=ell((3,0,55),(31,17,17))(P);i=ell((3,0,53.5),(30,16,16.6))(P);return np.maximum(np.maximum(o,-i),rim-z+1.5)
            def cm(X,V,lx,lv,w,h,w3): x,y,z=w3[:3];an=np.arctan2(y,x-3);k=np.abs(S(an*4));e=z<61.-1.6*k;rb=np.abs(S(an*4+pi/2))>.992;dot=(np.hypot(np.mod(an*9,2.2)-1.1,np.mod(z,7)-3.5)<.5);return np.where(e|(z>70.6),R(t),np.where(dot,R('white'),R(c))),.25-np.where(rb,1.1,0)+.3*k,0
            g.sdf((-30,36,-30,30,48,80),[(cov,cm,2),(cap((3,0,71),(3,0,76),.9),t,1.5)]);g.ao();g.outline();cc,m=g.color();L.append((np.dstack([cc*m[...,None],m*255]),np.dstack([q(g.N[...,0]),q(g.N[...,2]),m*0])))
        sv(np.hstack([l[0] for l in L]),'payung');sv(np.hstack([l[1] for l in L]),'payung_g');b=Image.new('RGBA',(300,180),(120,120,140,255));b.alpha_composite(Image.fromarray(np.hstack([l[0] for l in L]).astype(np.uint8)));b.save('../out/payung.png');sys.exit()
    with Pool(4) as P:
        if a=='look':
            O=Image.new('RGB',(5*180,2*156+180*2),(120,90,90))
            for i,(c,m) in enumerate(P.map(pjob,[(w,e) for w in ALL for e in('open','happy')],1)): im=Image.fromarray(np.dstack([c,m*255]).astype(np.uint8));O.paste(im,(i//2*180,i%2*156),im)
            for i,(c,m,_) in enumerate(P.map(job,[(w,NF[0],d) for w in ALL for d in(0,7)]+[(w,SIT[0],d) for w in('naya','rafi','lala','yoga') for d in(1,7)],1)): im=Image.fromarray(np.dstack([c,m*255]).astype(np.uint8));O.paste(im,(i%10*90-10,318+i//10*170),im)
            O.save('../out/people2.png')
        elif a=='rias': sv(np.concatenate([np.hstack(P.map(rjob,[(w,e) for e in('open','happy','sad','wow','blink')])) for w in('naya','lala','putri')],0),'portrait_r')
        elif a=='portrait':
            EX=['open','happy','sad','wow','blink'];R_=P.map(pjob,[(k,e) for k in ALL for e in EX],2);h,w=R_[0][1].shape;pt=np.zeros((len(ALL)*h,5*w,4))
            for i,(c,m) in enumerate(R_): y,x=divmod(i,5);pt[y*h:y*h+h,x*w:x*w+w]=np.dstack([c*m[...,None],m*255])
            sv(pt,'portrait_k')
        else:
            for who in sys.argv[1:]:
                F=frames(who);R_=P.map(job,[(who,f,d) for f in F for d in range(8)],8);h,w=R_[0][1].shape;al=np.zeros((8*h,len(F)*w,4));ge=np.full((8*h,len(F)*w,3),128.)
                for n,(c,m,gg) in enumerate(R_): i,d=divmod(n,8);al[d*h:d*h+h,i*w:i*w+w]=np.dstack([c*m[...,None],m*255]);ge[d*h:d*h+h,i*w:i*w+w]=gg[...,:3]
                sv(al,who);sv(ge,who+'_g');print(who,al.shape,flush=True)
