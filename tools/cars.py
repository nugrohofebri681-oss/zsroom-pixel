"""Passing traffic, side view facing right, plus the mirrored version. Cells are 300x170 px, wheels touch row 170 minus their depth."""
import numpy as np,sys
from core import *
import core,props
from props import *
from PIL import Image
W_,H_=300,190;KIND=('motor','becak','labi','mobil','motor2')
def wheel(y,x,r,w=2.4): return [(torus((x,y,r+.6),r-2.2,2.3,1),'black',1),(ell((x,y,r+.6),(r*.55,w*.7,r*.55)),'metal',2)]
def rider(x,y,z,shirt,helm,lean=3,pants='navy'):
    return [(cap((x,y,z),(x+lean,y,z+15),5.2,4.8),cloth(shirt),2),(ell((x+lean+1.5,y,z+24.5),(7.6,7.2,7.6)),(helm,.3),2.5),(ell((x+lean+5.4,y+.5,z+23.4),(4.6,6.0,3.6)),('ink',.9),2),(smin(1,cap((x+lean+.5,y+4,z+13),(x+lean+7,y+5.5,z+6.5),2.3),cap((x+lean+7,y+5.5,z+6.5),(x+lean+14,y+5,z+8),2.)),cloth(shirt,.2),2),(ell((x+lean+14.5,y+5,z+8),(2,2,2)),'skin',2),(smin(1,cap((x-.5,y+4,z),(x+9,y+5.5,z-2.5),3.3),cap((x+9,y+5.5,z-2.5),(x+8,y+5,z-13),2.8)),cloth(pants),2),(ell((x+10,y+5,z-14.5),(4,2.4,1.8)),'walnut',2)]
def bike(x,y,rn):
    P=lambda u,v,z:(x+u,y+v,z)
    return wheel(y,x-20,8.4)+wheel(y,x+21,8.4)+[(smin(3,ell(P(-15,0,19),(14,5,6.5)),box(P(-3,0,13),(10,4.4,3),2.2)),rn,2.5),(smin(3,cap(P(9,0,12),P(15,0,30),4.2,3.6),ell(P(21,0,16.5),(8,3.4,2.6))),rn,2.5),(ell(P(-14,0,26),(13,4.6,2.8)),('black',.3),1.5),(ell(P(16.5,0,34),(4.6,5.4,4)),(rn,.3),2.5),(cap(P(14,-8,37),P(14,8,37),1.1),'black',1.5),(ell(P(20.4,0,33.5),(1.8,2.8,2.2)),'glow',2),(cap(P(13.5,7,38),P(12,9,44),.6),'black'),(ell(P(12,9,45),(1,2.6,1.9)),'metal',2),(cap(P(-12,5.5,9),P(-30,5.8,11),1.9),'metal',2),(ell(P(-29,0,20.5),(1.8,2.6,1.6)),'maroon',2.5)]
def paintv(k,mir=False):
    g=G(W_//2,H_//2,75,85);use(g);B=(-74,74,-16,18,0,84)
    if k=='motor': g.obj();g.sdf(B,bike(0,0,'blue')+rider(-10,0,29,'terra','white'))
    if k=='motor2': g.obj();g.sdf(B,bike(0,0,'black')+rider(-6,0,29,'pink','lilac',3,'plum')+rider(-20,0,30,'sage','gold',2,'walnut'))
    if k=='becak':
        g.obj();g.sdf(B,bike(-14,-6,'maroon')+rider(-22,-6,29,'yellow','navy'))
        # sidecar with a striped canopy on the near side
        hull=lambda P:np.maximum(box((8,8,19),(27,8,9),4)(P),-(P[0]+17)*.7-(P[2]-12)*.3);g.obj()
        def hm(X,V,lx,lv,w,h,w3): a,b,c,n=w3;q=np.abs(c-20)<1.6;r=np.where(q,R('yellow'),R('leaf'));r=np.where((np.abs(np.mod(a,12)-6)+np.abs(c-14.5)<2.6),R('yellow'),r);return r,.3+0*a,0
        g.sdf(B,[(hull,hm,1.5),(box((4,8,28),(18,6,3),2),('maroon',.2),1.5),(box((-15,8,38),(2.4,6.5,11),2),('maroon',.1),1.5)]+wheel(12,8,7.6))
        for x in(-15,31): g.obj();g.sdf(B,[(cap((x,14,24),(x-1,14,61),.9),'metal',2)])
        g.obj();g.sdf(B,[(box((8,8,62),(27,9.5,1.6),1.4),lambda X,V,lx,lv,w,h,w3:(np.where(np.floor((w3[0]+40)/5)%2==0,R('leaf'),R('yellow')),.3+0*w3[0],0),1.5),(ell((36.5,9,20),(1.6,2.6,2.4)),'glow',2)])
        for x in np.arange(-18,35,3): g.paint(x-2,x+2,17.5-62,17.5-56,lambda X,V:((np.abs(X-x)<1.1)&(V<17.5-58+1.4*np.abs(S(x))),'yellow' if int(x)%2 else 'maroon',3.8),18)
    def glass(x0,x1,z0,z1,Y,sl=0,sr=0):
        g.obj();h=z1-z0;g.paint(x0-sl,x1+sr,Y-z1,Y-z0,lambda X,V:((X>x0-sl*(V-Y+z1)/h)&(X<x1+sr*(V-Y+z1)/h),'blue',2.6+1.5*((Y-V-z0)/h)+1.2*(np.abs(np.mod(X+(Y-V)*.8,26)-9)<2.6)),Y,n=(0,.9,.2))
    if k=='labi':  # labi-labi: the open-backed share taxi
        def bm(X,V,lx,lv,w,h,w3): a,b,c,n=w3;r=np.where(np.abs(c-27)<2,R('yellow'),np.where(c<12,R('black'),R('teal')));r=np.where((np.abs(c-20)<3)&(a<20),np.where(np.mod(a+c,10)<5,R('pink'),R('yellow')),r);return r,.25+0*a,0
        g.obj();g.sdf(B,[(box((-14,0,24),(48,13,13),3),bm,1),(smin(4,box((48,0,20),(15,13,10),4),box((40,0,38),(9.5,12.4,13),5)),bm,1.5),(box((-16,0,62),(47,13.5,2.2),1.8),('teal',.6),1.5),(box((64,0,13.5),(2.6,13,2.4),1.4),'metal',2),(ell((63,8,21),(2,3,3)),'glow',2)]+wheel(11,-38,9.6)+wheel(11,42,9.6),100)
        for x in(-61,-38,-15,8,29): g.obj();g.sdf(B,[(cap((x,13,36),(x,13,61),1.1),'metal',2)])
        glass(33,46,36,50,13.4,0,5)
        for x,sh,hd in((-48,'rose','maroon'),(-26,'mint','teal'),(-4,'white','black')): g.obj();g.sdf(B,[(cap((x,4,36),(x,4,44),5.2,4.6),cloth(sh),1.5),(ell((x,4,52),(5.6,5.4,5.8)),(hd,.2),1.5),(ell((x+2.2,7.6,51.4),(3.6,2.6,3.9)),('skin',.5),1.5)])
        g.obj();g.sdf(B,[(cap((-60,13.8,40),(28,13.8,40),1),'yellow',2)]);props.text=(lambda *a,**q:T0(*a,**q)[:,::-1]) if mir else T0;letter('LABI-LABI',-16,20.5,14,11,'white',6,'ink')
    if k=='mobil':
        def cm(X,V,lx,lv,w,h,w3): a,b,c,n=w3;r=np.where(c<8,R('black'),R('cream'));t=.3-np.where(np.abs(a-2)<.4,1.4,0)-np.where(np.abs(a+26)<.4,1.4,0)-np.where(np.abs(c-19)<.4,.8,0);return r,t,0
        g.obj();g.sdf(B,[(smin(6,box((0,0,17),(58,13.5,9),6),box((-8,0,33),(38,11.8,10),8)),cm,1.5),(box((58,0,11),(2.4,12,2.4),1.4),'metal',2),(ell((56,8,19),(2.6,3.6,2.8)),'glow',2),(ell((-57,8,20),(2,3.4,3)),'maroon',2.5),(box((6,13.6,22.5),(3,.6,.9),.4),'metal',2),(box((-20,13.6,22.5),(3,.6,.9),.4),'metal',2)]+wheel(11.5,-36,9.4)+wheel(11.5,35,9.4),110)
        glass(-38,-27,28,40,12.9,4,0);glass(-24,0,28,40,12.9);glass(4,20,28,40,12.9,0,8)
    return g
C,Gm=[],[]
T0=props.text
q=lambda v:np.clip(np.round((v*.5+.5)*63),0,63)*4
for k in KIND:
    R_=[]
    for mir in(False,True):
        if mir and k!='labi': g=R_[0][4]
        else: g=paintv(k,mir);g.ao();g.outline()
        c,a=g.color();a=a[:H_,:W_];al=np.dstack([c[:H_,:W_]*a[...,None],a*255]);N=g.N[:H_,:W_];n=np.dstack([q((-1 if mir else 1)*N[...,0]),q(N[...,2]),a*0]);R_.append((al[:,::-1],n[:,::-1],0,0,g) if mir else (al,n,0,0,g))
    C.append(np.vstack([R_[0][0],R_[1][0]]));Gm.append(np.vstack([R_[0][1],R_[1][1]]))
C=np.hstack(C).astype(np.uint8);Gm=np.hstack(Gm).astype(np.uint8);o=dict(lossless=True,quality=90,method=4,exact=True)
Image.fromarray(C).save('../site/art/lalin.webp',**o);Image.fromarray(Gm).save('../site/art/lalin_g.webp',**o)
bg=Image.new('RGB',(C.shape[1],C.shape[0]),(90,90,110));bg.paste(Image.fromarray(C[...,:3]),(0,0),Image.fromarray(C[...,3]));bg.save('../out/cars.png')
