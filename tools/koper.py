"""the suitcases: Zila's pink one with flower stickers (row 0), Febri's navy one (row 1).
columns: standing, handle up, pulled to the right, pulled to the left. cell 88x104, feet at 100"""
import numpy as np
from PIL import Image
from core import *
W,H,S=88,104,4
Y0,X0=np.mgrid[0:H*S,0:W*S];X0=(X0+.5)/S-44;Y0=(Y0+.5)/S-100
RC_=rampslab()
def cell(f,ang=0,rn='pink',tr='gold'):
    a=np.radians(ang);c_,s_=np.cos(a),np.sin(a);x=X0*c_+Y0*s_;y=-X0*s_+Y0*c_   # turn round the wheels
    a_=np.zeros((H*S,W*S));c=np.zeros((H*S,W*S,3));N=np.zeros((H*S,W*S,2))
    def box(cx,cy,w,h,r): q=np.abs(x-cx)-w+r;v=np.abs(y-cy)-h+r;return np.hypot(np.maximum(q,0),np.maximum(v,0))+np.minimum(np.maximum(q,v),0)-r
    def put(d,r,t,rim=4.,m2=None):
        m=d<0
        if m2 is not None: m&=m2
        g0,g1=np.gradient(np.clip(d,-rim,2),1/S);e=np.clip(1+d/rim,0,1);l=-(g1*.55+g0*.8);q=np.clip(t+1.15*l*e-.35*e*(l<.1),0,4);i=np.minimum((q/4*(T-1)).astype(int),T-1);c[m]=unok(RC_[R(r),i])[m];a_[m]=1;N[m]=np.dstack([g1*e*.7,g0*e*.7])[m]
    f(x,y,box,put,rn,tr)
    n=a_.reshape(H,S,W,S).sum((1,3));o=(c*a_[...,None]).reshape(H,S,W,S,3).sum((1,3))/np.maximum(n,1)[...,None];m=n>S*S*.42
    e=m&~(np.roll(m,1,0)&np.roll(m,-1,0)&np.roll(m,1,1)&np.roll(m,-1,1));o=np.where(e[...,None],o*.5+np.array([40,20,50])*.18,o)
    nn=N.reshape(H,S,W,S,2).mean((1,3));g=np.zeros((H,W,3));g[...,0]=128+nn[...,0]*110;g[...,1]=205-nn[...,1]*30;return np.dstack([o,m*255]),g
def bunga(put,x,y,cx,cy,s,r='white'):
    for k in range(5): put(np.hypot(x-cx-np.cos(k*1.2566-1.57)*s*.62,y-cy-np.sin(k*1.2566-1.57)*s*.62)-s*.46,r,3.9,2)
    put(np.hypot(x-cx,y-cy)-s*.34,'gold',3.2,1.5)
def kop(h):
    def f(x,y,box,put,rn,tr):
        for s in(-1,1): put(box(s*8,-62-h/2,1.5,h/2+2,1),'metal',3.1,2)
        put(box(0,-63-h,11.5,3.2,3),'black',2.3,3)
        for s in(-1,1): put(np.hypot(x-s*14,y+3.6)-4.3,'black',1.6,4);put(np.hypot(x-s*14,y+3.6)-1.7,'metal',3,2)
        b=box(0,-34,21,28,7);put(b,rn,2.75,9)
        for v in np.arange(-15,16,6): m=(np.abs(x-v)<.75)&(b<-2.6);put(np.where(m,-1.,1.)*1.,rn,1.75,.1);m=(np.abs(x-v-1.3)<.55)&(b<-2.6);put(np.where(m,-1.,1.)*1.,rn,3.5,.1)
        put(box(0,-34,21.4,2.1,.5),tr,2.6,2);put(box(0,-34,4,4,1.2),tr,3.4,3);put(np.hypot(x,y+34)-1.1,'black',1,1)
        for s in(-1,1):
            for t in(-58,-10): put(np.maximum(box(s*17,t,4.4,4.4,3),b+.2),tr,2.5,2)
        put(box(0,-62.4,7,1.7,1.4),tr,2.7,2)
        if rn=='pink': bunga(put,x,y,-9,-48,7.2);bunga(put,x,y,10,-20,6,'cream');put(np.abs(np.hypot(x-10,y+50)-3.6)-.1-1,'maroon',2.6,2)
        else: put(box(9,-49,6.4,4.4,.8),'cream',3.6,2);put(box(9,-50.4,4.2,.8,.2),'maroon',2.4,1);put(box(8,-47.8,3.2,.6,.2),'navy',1.6,1);put(np.hypot(x+9,y+19)-5,'gold',3.1,3);put(np.hypot(x+9,y+19)-2.6,'navy',2.2,2)
        put(box(20-5,-54+18,1.2,0.01,.2),tr,2,1)
        put(np.abs(box(22.5,-52,2.6,4.6,1))-.5,'cream',3.4,1);put(box(22.5,-52,2.2,4.2,.8),'cream',3.7,1)
    return f
rows=[];gr=[]
for rn,tr in(('pink','gold'),('navy','metal')):
    C=[cell(kop(0),0,rn,tr),cell(kop(22),0,rn,tr),cell(kop(24),24,rn,tr),cell(kop(24),-24,rn,tr)];rows.append(np.concatenate([c[0] for c in C],1));gr.append(np.concatenate([c[1] for c in C],1))
o=np.concatenate(rows,0).clip(0,255).round().astype(np.uint8);n=np.concatenate(gr,0).clip(0,255).round().astype(np.uint8)
Image.fromarray(o).save('../site/art/koper.webp',lossless=True,exact=True);Image.fromarray(n).save('../site/art/koper_g.webp',lossless=True,exact=True)
b=Image.new('RGBA',(o.shape[1],o.shape[0]),(150,160,150,255));b.alpha_composite(Image.fromarray(o));b.resize((o.shape[1]*3,o.shape[0]*3),0).save('../out/koper.png')
