"""Zila's own scooter: bike and two helmets, drawn as separate layers so every outfit works. Cells 170x150, origin (85,120)."""
import numpy as np
from core import *
import core,props
from props import *
from PIL import Image
A_,G_=[],[];q=lambda v:np.clip(np.round((v*.5+.5)*63),0,63)*4
def cell(f):
    g=G(85,75,42,60);use(g);f(g);g.ao();g.outline();c,a=g.color();N=g.N;return np.dstack([c*a[...,None],a*255]),np.dstack([q(N[...,0]),q(N[...,2]),a*0])
def bike(g):
    P=lambda u,v,z:(u,v,z);g.obj()
    w=lambda x:[(torus((x,0,9),6.9,2.5,1),'black',1),(ell((x,0,9),(4.6,1.6,4.6)),'metal',2)]
    g.sdf((-41,41,-10,10,0,58),w(-23)+w(25)+[(smin(3,ell((-18,0,21),(16,5.4,7)),box((-3,0,14.5),(12,4.8,3.2),2.4)),'maroon',2.5),(smin(3,cap((11,0,13.5),(18,0,35),4.6,3.9),ell((25,0,19),(9,3.8,3))),'maroon',2.5),(smin(2,ell((-17,0,28.6),(15,5,3)),ell((-27,0,30.4),(7,4.4,2.6))),('black',.3),1.5),
      (ell((20,0,39.5),(5.2,6,4.6)),('maroon',.4),2.5),(cap((16.5,-9,43),(16.5,9,43),1.2),'black',1.5),(ell((24.3,0,39),(2,3.1,2.5)),'glow',2),(cap((16,8,44),(14.5,10,51),.6),'black'),(ell((14.5,10,52),(1.1,2.9,2.2)),'metal',2),(cap((-14,6,10),(-34,6.3,12),2.1),'metal',2),(ell((-33.4,0,23),(2,2.9,1.9)),'pink',2.5),(box((-2,5.1,19),(8,.6,1.1),.4),'white',1),(ell((-18,5.2,21),(2.6,.9,2.4)),'white',2)])
def helm(c,band):
    def f(g):
        def d(P): x,y,z=P;return np.maximum(ell((-.5,0,11),(17,16.4,17))(P),(9.5+8*np.clip((x+2)/9,0,1)**1.3-z)*.8)
        g.obj();g.sdf((-20,24,-18,18,4,34),[(d,lambda X,V,lx,lv,w,h,w3:(np.where(np.abs(w3[1])<2.6,R(band),R(c)),.4+0*w3[0],0),2.5),(box((15.5,0,18.3),(5,9,1),.9),(band,.3),2)])
    return f
R_=[cell(bike),cell(helm('rose','white')),cell(helm('navy','gold'))]
for a,n in R_:
    m=n[:,::-1].copy();m[...,0]=252-m[...,0];A_.append(np.vstack([a,a[:,::-1]]));G_.append(np.vstack([n,m]))
C=np.hstack(A_).astype(np.uint8);N=np.hstack(G_).astype(np.uint8);o=dict(lossless=True,quality=90,method=4,exact=True);Image.fromarray(C).save('../site/art/motorku.webp',**o);Image.fromarray(N).save('../site/art/motorku_g.webp',**o)
b=Image.new('RGBA',(C.shape[1],C.shape[0]),(120,120,140,255));b.alpha_composite(Image.fromarray(C));b.save('../out/motorku.png')
