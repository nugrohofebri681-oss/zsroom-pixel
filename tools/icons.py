"""Hand-made pixel icons (32x32) for the laptop desktop and the make-up table."""
import numpy as np
from PIL import Image
import core
from core import *
S_=32;yy,xx=np.mgrid[0:S_,0:S_]+.5
def hexr(n): return None
RAMP={'rose':'4a1a34 86344e bc5a6a e08e8c f8c4b0','pink':'5a1e3c a23e5c dc6e82 f6a4a6 ffd8cc','cream':'5c3a46 a67870 dcb89c f6e4c6 fffaea','white':'5a4a66 9a8ca6 ccc4cc f0e8e0 fffdf6','gold':'4a2418 94562a d89a3c f8d468 fff6c0','blue':'141a40 283c74 4a6cac 80a8d4 c8e4f0','navy':'0e1030 1c2450 34427a 5c70a4 98aecc','lilac':'2a1a48 523a78 8868ac bc9cd4 ecd8f4','leaf':'0e2626 1c4a38 34764a 6ca84e bcd86a','oak':'3c1e20 74402e aa6c40 d49c5c f4cc8c','maroon':'2a0a1c 5c1430 8e2440 bc4454 e88078','metal':'1c1a2c 403e58 76748c b4b2be f2f0ee','teal':'0c2434 1c4c5a 3a8084 7cb8a8 ccecd0','skin':'6a2a34 b4604e e89c78 fccca0 fff0d4','orange':'4a1a1c 943a24 d8702c f4a44c fcd890','black':'0c0a16 1c1828 343044 5a566c 8e8a9c'}
RAMP={k:np.array([[int(h[i:i+2],16) for i in(0,2,4)] for h in v.split()],float) for k,v in RAMP.items()}
def col(r,t):
    R_=RAMP[r];t=np.clip(t,0,4);i=np.minimum(t.astype(int),3);f=(t-i)[...,None];return R_[i]*(1-f)+R_[i+1]*f
class I:
    def __init__(s): s.c=np.zeros((S_,S_,3));s.a=np.zeros((S_,S_),bool)
    def put(s,d,r,t=2.6,sh=1.,line=True):
        m=d<0; 
        if line: o=(d<1.05)&~m;s.c[o]=col(r,np.zeros((S_,S_))+.15)[o];s.a|=o
        g=np.gradient(d);l=-(g[1]*.6+g[0]*.8);edge=np.clip(1+d/3.2,0,1);tt=t+sh*(l*edge*1.5+(16-yy)/32*.9);tt=np.round(tt*3)/3;s.c[m]=col(r,tt)[m];s.a|=m;return s
    def px(s,pts,r,t):
        for x,y in pts:
            if 0<=x<32 and 0<=y<32: s.c[y,x]=col(r,np.array(float(t)));s.a[y,x]=True
        return s
def box(x0,y0,x1,y1,r=1.): cx,cy=(x0+x1)/2,(y0+y1)/2;q=np.abs(xx-cx)-(x1-x0)/2+r;w=np.abs(yy-cy)-(y1-y0)/2+r;return np.hypot(np.maximum(q,0),np.maximum(w,0))+np.minimum(np.maximum(q,w),0)-r
def cir(x,y,r,ry=None): ry=ry or r;return (np.hypot((xx-x)/r,(yy-y)/ry)-1)*min(r,ry)
def seg(x0,y0,x1,y1,r): dx,dy=x1-x0,y1-y0;t=np.clip(((xx-x0)*dx+(yy-y0)*dy)/(dx*dx+dy*dy),0,1);return np.hypot(xx-x0-t*dx,yy-y0-t*dy)-r
def heart(x,y,s): u=np.abs(xx-x);return np.minimum(np.hypot(u-.46*s,yy-y+.22*s)-.5*s,np.maximum((u+yy-y-.72*s)*.707*1.02,-(yy-y+.12*s)))
def poly(P):
    d=np.full((S_,S_),-1e9);n=len(P);area=sum(P[i][0]*P[(i+1)%n][1]-P[(i+1)%n][0]*P[i][1] for i in range(n));sg=1 if area>0 else -1
    for i in range(n):
        (a,b),(c,e)=P[i],P[(i+1)%n];L=np.hypot(c-a,e-b);d=np.maximum(d,sg*((xx-a)*(e-b)-(yy-b)*(c-a))/L)
    return d
def envelope(r='cream',seal='maroon',y=0):
    i=I().put(box(4,8+y,28,25+y,1.5),r,2.9,.7);i.put(poly([(4.5,8.5+y),(27.5,8.5+y),(16,18+y)]),r,3.3,.5);i.put(heart(16,17+y,5.4),seal,2.4,1);return i
def fireworks():
    i=I().put(box(3,3,29,29,3),'navy',.9,.5)
    for cx,cy,r,c in((12,12,7,'gold'),(22,19,5.5,'pink'),(10,23,3.6,'blue')):
        for k in range(10):
            a=k/10*6.283;
            for q in np.arange(r*.4,r,1.): i.px([(int(cx+np.cos(a)*q),int(cy+np.sin(a)*q))],c,2+2*q/r)
        i.px([(cx,cy)],c,4)
    return i
def phone(): i=I().put(box(8,2,24,30,3),'pink',2.6);i.put(box(10,5,22,26,1),'white',3,.4,False);i.put(heart(16,15,8),'rose',2.4,1,False);i.px([(15,28),(16,28)],'white',4);return i
def parcel(): i=I().put(poly([(4,12),(16,7),(28,12),(16,17)]),'oak',3.4,.3);i.put(poly([(4,12),(16,17),(16,29),(4,24)]),'oak',2.5,.4);i.put(poly([(16,17),(28,12),(28,24),(16,29)]),'oak',1.7,.4);i.put(poly([(9,10),(12,8.7),(24,13.7),(21,15)]),'pink',3,.2,False);i.put(heart(21.5,21,5),'maroon',2.6,1,False);return i
def door(): i=I().put(box(7,2,25,30,1),'oak',1.6);i.put(box(9.5,4.5,22.5,29,.5),'maroon',2.5,.8);i.put(box(12,7,20,15,1),'gold',3.2,.4,False);i.put(box(12,18,20,26,1),'maroon',1.6,.4,False);i.put(cir(20.6,17,1.3),'gold',3.3,1,False);return i
def note(): i=I().put(poly([(6,4),(26,4),(26,23),(20,29),(6,29)]),'gold',3.3,.5);i.put(poly([(20,29),(20,23),(26,23)]),'gold',1.9,.3);[i.px([(x,y) for x in range(9,w)],'oak',1.6) for y,w in((9,22),(13,20),(17,23),(21,17))];i.put(cir(16,4.5,2.4),'maroon',2.8);return i
def moon(): i=I().put(box(3,3,29,29,13),'navy',1.5,.6);i.put(np.maximum(cir(15,16,8.5),-cir(20,13,7.5)),'gold',3.3,.8,False);i.px([(22,8),(25,15),(22,22),(9,7)],'gold',4);return i
def tulip():
    i=I();i.put(seg(16,16,16,29,1.1),'leaf',2);i.put(poly([(16,28),(8,18),(10,26)]),'leaf',2.6);i.put(poly([(16,28),(24,17),(22,25)]),'leaf',2.2);i.put(np.minimum(cir(12.3,9.5,3.6,6.5),cir(19.7,9.5,3.6,6.5)),'pink',2.4);i.put(cir(16,10.5,4.2,7),'pink',3);return i
def hearticon(): i=I().put(heart(16,16,18),'white',3,1.2);i.put(heart(16,16.5,10),'pink',2.9,.8,False);return i
def galaxy():
    i=I().put(cir(16,16,13),'lilac',1,.8);a=np.arctan2(yy-16,xx-16);d=np.hypot(xx-16,yy-16);m=(np.sin(a*2-d*.55)>.35)&(d<11);i.c[m]=col('lilac',3.9-d*.16)[m];i.put(cir(16,16,2.2),'gold',4,.3,False);i.px([(8,10),(23,8),(25,20),(10,24),(18,26)],'white',4);return i
def sunrise():
    i=I().put(box(3,3,29,29,3),'orange',3,-.9);i.put(np.maximum(cir(16,20,7),yy-21),'gold',3.8,.4,False);i.put(np.maximum(box(3,3,29,29,3),21-yy),'teal',1.8,.5,False)
    for k in range(5): a=np.pi*(k+.5)/5;i.px([(int(16-np.cos(a)*q),int(20-np.sin(a)*q)) for q in(9,10,11)],'gold',4)
    i.px([(x,23) for x in range(12,20)]+[(x,26) for x in range(14,18)],'gold',3.6);return i
def pad(): i=I().put(np.minimum(box(4,10,28,21,5),np.minimum(cir(8,20,5,6),cir(24,20,5,6))),'lilac',2.4,1);i.put(np.minimum(box(7,14,13,16,0),box(9,12,11,18,0)),'black',1.5,.2,False);i.put(cir(21,13.5,1.5),'pink',3.2,.5,False);i.put(cir(24,16.5,1.5),'gold',3.2,.5,False);return i
def folder(): i=I().put(box(4,7,16,14,1.5),'gold',1.9);i.put(box(4,10,28,26,1.5),'gold',2.8);i.put(box(7,8.5,25,14,.5),'white',3.2,.2);i.put(box(4,13,28,27,1.5),'gold',3,.9);return i
def doc(): i=I().put(poly([(7,3),(20,3),(26,9),(26,29),(7,29)]),'white',3.1,.5);i.put(poly([(20,3),(26,9),(20,9)]),'white',1.8,.3);i.put(box(14.5,12,17.5,20,1),'maroon',2.6,.5,False);i.put(cir(16,23.5,1.7),'maroon',2.6,.5,False);return i
# make-up tools
def bottle(c,cap='white',tall=1): i=I().put(box(9,12,23,29,3),c,2.7,1);i.put(box(12,4 if tall else 7,20,12,1),cap,2.8);i.put(box(11,18,21,24,.5),'white',3.2,.3,False);return i
def compact(c,p): i=I().put(cir(16,18,12,10),c,2.4);i.put(cir(16,17,9,7),p,3.1,.5);i.put(cir(13,15,3,1.5),p,3.9,.1,False);return i
def wand(c,tip): i=I().put(seg(7,26,17,15,2.6),c,2.5);i.put(seg(18,14,25,6.5,1.6),tip,2.9);return i
def brushi(c): i=I().put(seg(6,27,15,18,1.5),'oak',2.4);i.put(seg(15,18,18,15,2.3),'gold',3);i.put(cir(22,10.5,5.2,5.2),c,2.8);return i
def palette(): i=I().put(box(3,8,29,25,3),'black',1.9);[i.put(cir(x,16.5,3.1),c,t,.5,False) for x,c,t in((8.5,'lilac',2.8),(16,'oak',2.4),(23.5,'gold',3.2))];return i
def lipstick(): i=I().put(box(10,18,22,30,1),'black',1.9);i.put(box(11.5,13,20.5,18,.5),'gold',3);i.put(poly([(13,13),(13,6),(19,2.5),(19,13)]),'maroon',2.9);return i
def comb(): i=I().put(box(4,8,28,14,2),'pink',2.8);[i.put(box(x,14,x+1.4,25,.3),'pink',2.3,.3) for x in range(6,27,4)];return i
def spray(): i=I().put(box(8,13,19,29,2.5),'blue',2.8);i.put(box(10,8,17,13,.5),'white',2.9);i.put(box(15,8,20,10.5,.3),'white',2.5,.2);i.px([(23,7),(25,5),(25,9),(27,7),(28,3),(28,11),(23,10)],'blue',3.7);return i
def pad2(): i=I().put(cir(14,18,10,9),'white',3,1.1);i.put(cir(14,17,5,4),'pink',3.4,.3,False);i.put(seg(22,10,27,5,1.6),'pink',2.8);return i
A=[fireworks(),phone(),envelope(),parcel(),door(),note(),moon(),tulip(),hearticon(),galaxy(),sunrise(),pad(),folder(),doc()]
B=[bottle('teal'),compact('pink','skin'),wand('black','skin'),compact('lilac','cream'),brushi('pink'),palette(),wand('black','black'),wand('maroon','black'),lipstick(),comb(),spray(),pad2()]
out=np.concatenate([np.dstack([i.c,i.a*255.]) for i in A+B],1).round().astype(np.uint8);im=Image.fromarray(out);im.save('../site/art/icons.webp',lossless=True,exact=True)
bg=Image.new('RGBA',im.size,(246,211,196,255));bg.alpha_composite(im);b=np.array(bg);b=np.concatenate([b[:,:32*13],b[:,32*13:]],0);Image.fromarray(b).resize((32*13*4,256),0).save('../out/icons.png')
