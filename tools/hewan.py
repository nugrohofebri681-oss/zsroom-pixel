"""small moving things on the coast: gull (0-3), kite (4), crab (5,6), shell (7), ring buoy left out. cell 64x48"""
import numpy as np
from PIL import Image
from core import *
W,H,S=64,48,4
yy,xx=np.mgrid[0:H*S,0:W*S];x=(xx+.5)/S-32;y=(yy+.5)/S-24
def seg(a,b,t,t2=None):
    a=np.array(a,float);b=np.array(b,float);d=b-a;u=np.clip(((x-a[0])*d[0]+(y-a[1])*d[1])/(d@d+1e-9),0,1);return np.hypot(x-a[0]-u*d[0],y-a[1]-u*d[1])<(t+((t2 if t2 is not None else t)-t)*u)
def el(cx,cy,a,b): return ((x-cx)/a)**2+((y-cy)/b)**2<1
RC_=rampslab()
def cell(L):
    a=np.zeros((H*S,W*S));c=np.zeros((H*S,W*S,3))
    for m,r,t in L:
        q=np.clip(np.broadcast_to(t,m.shape),0,4);i=np.minimum((q/4*(T-1)).astype(int),T-1);col=unok(RC_[R(r),i]);c[m]=col[m];a[m]=1
    n=a.reshape(H,S,W,S).sum((1,3));o=(c*a[...,None]).reshape(H,S,W,S,3).sum((1,3))/np.maximum(n,1)[...,None];m=n>S*S*.42;e=m&~(np.roll(m,1,0)&np.roll(m,-1,0)&np.roll(m,1,1)&np.roll(m,-1,1));o=np.where(e[...,None],o*.72+np.array([40,20,50])*.10,o);return np.dstack([o,m*255])
C=[]
for k in(-9,-3,5,0):
    L=[(seg((-2,1),(-12,k*.7),2.4,1.6)|seg((-12,k*.7),(-24,k*.7+5-abs(k)*.3),1.7,.5),'white',3.0+.06*(x+20)),(seg((-18,k*.7+2),(-24,k*.7+5-abs(k)*.3),1.3,.5),'metal',1.),(seg((2,1),(12,k*.7),2.4,1.6)|seg((12,k*.7),(24,k*.7+5-abs(k)*.3),1.7,.5),'white',3.6),(seg((18,k*.7+2),(24,k*.7+5-abs(k)*.3),1.3,.5),'metal',1.),(el(0,2,4.2,2.9),'white',3.9-.25*y),(el(4.4,.6,2.3,2.1),'white',4.),(seg((6,.9),(8.6,1.4),.8,.3),'orange',3.),(el(5,.1,.5,.5),'ink',0)];C.append(cell(L))
d=np.abs(x)/13+np.abs(y+4)/17
C.append(cell([(d<1,'maroon',2.6+.02*(x-y)),((d<1)&(x>0)&(y+4<0),'gold',3.2),((d<1)&(x<0)&(y+4>0),'gold',2.6),((d<1)&((np.abs(x)<.6)|(np.abs(y+4)<.6)),'cream',3.8),(seg((0,13),(4,18),.7)|seg((4,18),(-2,23),.7),'cream',3.),(el(3,17,2.4,1.5)|el(-1,22,2.2,1.4),'pink',3.1)]))
for k in(0,1):
    L=[]
    for s in(-1,1):
        for j in range(3): L.append((seg((s*5,18),(s*(9+j*1.6),20.5-j*1.3+(k if j%2 else 0)),.7)|seg((s*(9+j*1.6),20.5-j*1.3+(k if j%2 else 0)),(s*(10.5+j*1.4),22.6-j*.6),.5),'terra',1.9))
        L+=[(seg((s*5,16),(s*9,12-k),.9),'terra',2.3),(el(s*9.6,10.6-k,2.6,2.),'terra',2.8),(seg((s*9.6,10-k),(s*11,7.6-k),.5),'cream',3)]
    L+=[(el(0,17.6,6.4,3.9),'terra',2.7-.12*(y-17)),(el(-1.5,15.9,2.6,1.),'orange',3.3),(seg((-2,14),(-2,11.6),.5)|seg((2,14),(2,11.6),.5),'terra',2.4),(el(-2,11.4,1.1,1.1)|el(2,11.4,1.1,1.1),'white',4),(el(-1.8,11.4,.5,.5)|el(2.2,11.4,.5,.5),'ink',0)];C.append(cell(L))
L=[(el(0,19,5,4.2)&(y<22),'pink',3.3-.18*(y-18)+.35*np.sin(np.arctan2(x,23-y)*13)),(el(0,22,2.2,1.2),'rose',2.8)];C.append(cell(L))
o=np.concatenate(C,1).round().astype(np.uint8);Image.fromarray(o).save('../site/art/hewan.webp',lossless=True,exact=True);n=np.zeros(o.shape[:2]+(3,),np.uint8);n[...,0]=128;n[...,1]=215;Image.fromarray(n).save('../site/art/hewan_g.webp',lossless=True,exact=True)
b=Image.new('RGBA',(o.shape[1],H),(110,150,190,255));b.alpha_composite(Image.fromarray(o));b.resize((o.shape[1]*3,H*3),0).save('../out/hewan.png')
