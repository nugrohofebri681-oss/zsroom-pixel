"""Pixel icons (32x32) for the things Zila carries."""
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

def gula(): i=I().put(box(7,9,25,29,3),'white',3,1);i.put(box(10,4,22,10,2),'white',2.6);i.put(box(9,8.5,23,10.5,.5),'pink',2.6,.3,False);i.put(box(8,15,24,24,1),'pink',2.7,.5,False);i.px([(x,y) for y in(18,21) for x in range(11,21)],'white',4);return i
def timphan(): i=I().put(poly([(3,20),(12,7),(28,9),(29,17),(18,28),(5,27)]),'leaf',2.3,1.1);i.px([(x,int(25-x*.55)) for x in range(6,27)],'leaf',3.7);i.px([(x,int(29-x*.5)) for x in range(9,24)],'leaf',1.3);i.put(poly([(12,7),(20,8),(13,26),(5,27)]),'leaf',2.9,.7);i.put(box(13,14,18,20,2),'orange',3.1,.6);return i
def permen(): i=I().put(poly([(2,10),(10,15),(10,18),(2,23)]),'maroon',2.6);i.put(poly([(30,10),(22,15),(22,18),(30,23)]),'maroon',2.6);i.put(cir(16,16.5,8),'gold',3,1);i.put(np.abs(cir(16,16.5,4.6))-.7,'maroon',2.6,.3,False);return i
def kerupuk():
    i=I().put(cir(16,16,13,12),'cream',3,1.1);a=np.arctan2(yy-16,xx-16);d=np.hypot(xx-16,yy-16);m=(np.abs(np.sin(a*3+d*.8))<.28)&(d<11);i.c[m]=col('oak',np.full((S_,S_),3.1))[m];return i
def eskrim(): i=I().put(poly([(9,15),(23,15),(16,31)]),'oak',3,.6);i.px([(x,y) for y in range(17,28) for x in range(10,23) if (x+y)%4==0 and i.a[y,x]],'oak',1.7);i.put(cir(11.5,12,5.5),'pink',3);i.put(cir(20.5,12,5.5),'cream',3.2);i.put(cir(16,8,6),'white',3.2,1);i.put(cir(16,2.8,1.9),'maroon',3);return i
def sanger(): i=I().put(poly([(8,6),(24,6),(22,29),(10,29)]),'blue',3.2,.5);i.put(poly([(9.5,13),(22.5,13),(21.4,28),(10.6,28)]),'oak',2.3,.7,False);i.put(poly([(9,8.5),(23,8.5),(22.5,13.5),(9.5,13.5)]),'cream',3.4,.4,False);i.px([(11,y) for y in range(9,26)],'white',4);return i
def melati(): i=I().put(poly([(8,19),(24,19),(21,30),(11,30)]),'orange',2.3,.9);i.put(box(7,17,25,20.5,1),'orange',3);i.put(seg(16,17,16,8,1),'leaf',2);i.put(cir(10.5,12,4.5,2.6),'leaf',2.6);i.put(cir(21.5,13,4.5,2.6),'leaf',2.9);[i.put(cir(16+np.cos(a)*3.4,7+np.sin(a)*3.4,2.5),'white',3.5,.5) for a in np.arange(5)*1.257-1.57];i.put(cir(16,7,1.6),'gold',3.4,.3,False);return i
def pisang(): i=I().put(np.maximum(cir(15,12,13,14),-cir(15,5,13,11)),'gold',2.8,1.2);i.px([(7,16),(12,21),(19,22),(24,17),(15,23),(10,18),(22,20)],'oak',1.9);i.px([(9,18),(17,22),(21,19)],'white',4);return i
def uang(): i=I().put(box(3,9,29,25,1.5),'teal',3,.5);i.put(np.abs(box(5.5,11.5,26.5,22.5,1))-.5,'teal',1.8,.2,False);i.put(cir(16,17,4.2),'gold',3.2,.8);return i
def air(): i=I().put(box(11,9,21,30,2.5),'blue',3.3,.7);i.put(box(13,3,19,9,1),'blue',2);i.put(box(11,15,21,22,.3),'white',3.4,.3,False);i.px([(x,18) for x in range(13,20)],'blue',1.6);i.px([(13,y) for y in(11,12,13,25,26,27)],'white',4);return i
def teh(): i=I().put(box(11,10,21,30,2),'orange',1.9,.8);i.put(box(13,4,19,10,1),'leaf',2.6);i.put(box(11,15,21,24,.3),'leaf',3,.4,False);i.put(cir(16,19.5,2.8),'gold',3.4,.4,False);i.px([(13,y) for y in(11,12,13,26,27)],'orange',4);return i
def susu(): i=I().put(poly([(9,10),(13,4),(19,4),(23,10)]),'white',2.9,.4);i.put(box(9,10,23,29,1),'oak',2,.7);i.put(box(9,10,23,17,.3),'white',3.3,.3,False);i.put(cir(16,22.5,4,3),'cream',3.4,.4,False);i.put(seg(19,6,23,0,.9),'pink',3);return i
def keripik():
    i=I().put(poly([(7,4),(25,4),(23,16),(25.5,29),(6.5,29),(9,16)]),'gold',2.7,1.1);i.put(box(7,3.5,25,6,.3),'metal',3,.3,False);i.put(box(7,27.5,25,30,.3),'metal',2.6,.3,False);i.put(cir(16,14,7,4),'maroon',2.6,.4,False);i.put(cir(13.5,22,3.4,2.5),'orange',3.3);i.put(cir(19,23,3.2,2.3),'orange',3.1);return i
def coklat(): i=I().put(box(6,11,26,29,1),'maroon',2.3,.7);i.put(box(7.5,3,24.5,13,1),'oak',1.5,.6);i.px([(x,y) for x in(13,19) for y in range(4,12)]+[(x,8) for x in range(8,25)],'oak',.5);i.put(box(6,15,26,24,.3),'gold',3,.4,False);i.put(heart(16,20,6),'maroon',2.5,.4,False);return i
def mi():
    i=I().put(box(3,8,29,27,1),'maroon',2.6,.7);i.put(cir(17,18,8.5,6),'cream',3.2,.5,False);m=(np.sin(xx*1.3+yy*1.1)+np.sin(xx*.6-yy*1.7)>.5)&(((xx-17)/7.5)**2+((yy-18)/5)**2<1);i.c[m]=col('gold',np.full((S_,S_),2.5))[m];i.put(cir(20,16,2.4),'orange',3.2,.4,False);i.put(box(4,9.5,14,13,.3),'white',3.5,.2,False);return i
def minyak(): i=I().put(poly([(8,11),(21,11),(24,15),(24,30),(8,30)]),'gold',3,1.1);i.put(box(11,4,18,11,1),'gold',2.6);i.put(box(11,2.5,18,6,1),'maroon',2.7);i.put(box(8.5,17,23.5,25,.3),'leaf',2.8,.4,False);i.put(cir(16,21,3),'gold',3.6,.4,False);return i
def tisu(): i=I().put(box(4,14,28,28,1.5),'pink',3,.7);i.put(poly([(10,15),(12,5),(16,9),(21,3),(22,15)]),'white',3.3,.7);i.put(box(4,20,28,23,.2),'white',3.3,.2,False);return i
def roti(): i=I().put(smino(cir(11,17,8,9),cir(21,17,8,9)),'oak',3,1.2);i.px([(8,13),(13,11),(18,12),(23,14),(15,15)],'cream',3.9);i.put(poly([(4,21),(28,21),(26,29),(6,29)]),'rose',3,.5);i.put(heart(16,25,4),'white',3.6,.2,False);return i
def smino(a,b): return np.minimum(a,b)
def masker(): i=I().put(box(5,4,27,29,1.5),'teal',2.9,.6);i.put(cir(16,16,7.5,8.5),'white',3.4,.5,False);i.put(cir(13,15,1.6,1),'teal',2,.2,False);i.put(cir(19,15,1.6,1),'teal',2,.2,False);i.put(cir(16,20.5,2,.9),'pink',2.6,.2,False);i.px([(x,6) for x in range(7,26)],'white',4);return i
def dimsum():
    i=I().put(poly([(2,17),(30,17),(27,29),(5,29)]),'black',2.2,.7);i.put(poly([(3.5,18),(28.5,18),(27.5,21),(4.5,21)]),'orange',3,.3,False)
    for x in(9,16,23): i.put(cir(x,14.5,5,5.5),'cream',3.2,.9);i.put(cir(x,10.8,3.9,2.8),'orange',3.1,.6)
    i.px([(8,9),(15,9),(22,9)],'gold',4);return i
def boba(): i=I().put(poly([(8,8),(24,8),(21.5,30),(10.5,30)]),'oak',3.1,.6);i.put(box(6.5,6,25.5,9,1),'pink',2.9,.4);i.put(seg(17,7,21,0,1.2),'maroon',2.7);[i.put(cir(x,y,1.5),'oak',.4,.4,False) for x,y in((12.5,27),(16,28),(19.5,27),(14,24),(18,24),(12.5,21.5))];i.px([(11,y) for y in range(11,22)],'white',4);return i
def sundae(): i=I().put(poly([(7,13),(25,13),(21,30),(11,30)]),'blue',3.3,.5);i.put(poly([(8.5,15),(23.5,15),(21,28),(11,28)]),'cream',3.2,.4,False);i.put(cir(16,12,8.5,5),'white',3.2,.9);i.put(cir(16,7.5,5,4),'white',3.3,.9);i.px([(10,12),(12,14),(15,11),(18,13),(21,11),(14,7),(18,8),(16,16),(13,19),(18,21)],'oak',1.1);i.put(box(20,2,23,11,.5),'oak',2,.5);return i
def mieaceh():
    i=I().put(cir(16,20,14,9),'white',2.9,1);i.put(cir(16,17,12,6.5),'orange',2.3,.5,False);m=(np.sin(xx*1.1+yy*1.5)+np.sin(xx*.7-yy*1.9)>.3)&(((xx-16)/11)**2+((yy-17)/5.6)**2<1);i.c[m]=col('gold',np.full((S_,S_),3.1))[m];i.put(cir(11,14,2.6,1.9),'pink',3.3,.4);i.put(cir(20,18.5,2.4,1.7),'pink',3.3,.4);i.put(cir(20,12.5,3,1.6),'leaf',3.3,.4);return i
def kelapa(): i=I().put(cir(16,19,12,11.5),'leaf',2.7,1.2);i.put(cir(16,11,6.6,3.2),'cream',3.4,.4);i.put(cir(16,11.2,4.4,1.9),'blue',3.6,.2,False);i.put(seg(17,11,22,1,1.1),'pink',3);return i
def lipstik(): i=I().put(box(11,17,21,30,1),'black',1.9,.8);i.put(box(12,13,20,18,.5),'gold',3.2,.7);i.put(np.maximum(box(13,4,19,14,1.5),(xx-13)*.6+5.5-yy),'maroon',2.7,1.1);i.put(box(11,21,21,22.6,0),'gold',3.3,.2,False);return i
def parfum(): i=I().put(box(7,13,25,29,3),'pink',3.1,1.1);i.put(box(13,8,19,13,.5),'gold',3,.6);i.put(box(12,3,20,8.5,1.5),'rose',2.8,.8);i.put(heart(16,21.5,8),'white',3.6,.3,False);i.px([(10,16),(10,17),(11,15)],'white',4);return i
def gurih(): i=I().put(cir(16,21,13.5,7),'white',3.1,.9);i.put(cir(16,18,8.5,6),'cream',3.5,.9);i.px([(12,15),(15,13),(19,15),(17,18),(13,19),(21,18)],'gold',3.2);i.put(cir(23,20,3.6,2.6),'maroon',2.6,.8);i.put(cir(8.5,20.5,3.4,2.4),'leaf',2.8,.8);i.put(seg(11,24,20,25.5,1.5),'oak',2.6,.6);return i
def gorengan():
    i=I().put(poly([(5,17),(27,17),(24,29),(8,29)]),'cream',3,.8)
    for x,y,r in((11,15,'gold'),(20.5,14.5,'orange'),(16,11,'gold')): i.put(cir(x,y,5.6,4.4),r,2.8,1.1);i.px([(int(x)-2,int(y)-1),(int(x)+1,int(y)+1)],'oak',2)
    return i.px([(23,10),(24,9),(25,8)],'leaf',3.4)
def timun(): i=I().put(poly([(8,8),(24,8),(22,30),(10,30)]),'blue',3.4,.5);i.put(poly([(9.5,13),(22.5,13),(21,29),(11,29)]),'leaf',3.5,.6,False);i.px([(12,16),(13,20),(12,24),(16,18),(17,23),(19,16),(20,21),(18,27)],'white',4.2);i.put(box(13,10,18,14,.6),'white',3.8,.4,False);i.put(seg(19,11,23,1,1.1),'maroon',3);return i
def buku(): i=I().put(box(6,20,27,28,1.2),'maroon',2.5,.8);i.put(box(5,12,25,19.5,1.2),'navy',2.7,.8);i.put(box(8,4,27,11.5,1.2),'leaf',2.8,.8);[i.px([(x,y),(x,y+1),(x,y+2),(x,y+3)],'gold',3.6) for x,y in((11,22),(10,14),(13,6),(22,22),(21,14),(23,6))];return i
def buket():
    i=I().put(poly([(7,15),(25,15),(18,31),(14,31)]),'pink',3.2,1.);[i.px([(x,13),(x+1,12)],'leaf',3) for x in(6,9,22,25)]
    for x,y,r in((9,11,'white'),(23,11,'gold'),(16,6,'rose'),(12,5,'gold'),(20,5,'white'),(16,13,'maroon')): i.put(cir(x,y,4.2),r,3.1,1.1);i.px([(x,y),(x+1,y)],'gold',4)
    return i.put(box(12,22,20,24.6,.5),'maroon',2.8,.5)
def rujak():
    i=I().put(cir(16,21,13.5,8),'oak',2.5,1.1);i.put(cir(16,18,11,6),'walnut' if 0 else 'maroon',2.0,.5,False)
    for x,y,r in((9,16,'leaf'),(14,13.5,'gold'),(20,13.5,'orange'),(24,17,'leaf'),(17,18,'pink'),(11.5,20,'gold'),(20.5,20.5,'cream')): i.put(cir(x,y,3.4,2.5),r,3.3,1.)
    i.px([(10,18),(15,16),(18,15),(22,18),(16,21),(13,17)],'oak',4);i.px([(12,14),(19,17),(21,15)],'maroon',3.2);return i
def ikan(): i=I().put(cir(16,20,14.5,8),'leaf',2.4,1.);i.put(cir(14,17.5,9.5,4.8),'oak',2.2,1.2);i.put(poly([(22,17.5),(29,12),(28,23)]),'oak',2.,.8);[i.px([(x,y) for y in range(15,21)],'oak',.8) for x in(10,14,18)];i.px([(7,16)],'white',4.5);i.put(cir(24,25,3,2.2),'maroon',3,.8);i.put(cir(8,25,2.6,2),'gold',3.4,.8);return i
def jagung(): i=I().put(seg(7,26,23,9,5.),'gold',3.2,1.3);[i.px([(int(9+k*3+d),int(24-k*3.2+d))],'oak',1.6) for k in range(5) for d in(-2,0,2)];[i.px([(int(10+k*3+d),int(22-k*3.2+d))],'gold',4.4) for k in range(5) for d in(-1,1)];i.put(seg(3,30,9,24,2.4),'leaf',3,.9);i.put(seg(8,31,12,25,1.6),'leaf',3.5,.7);return i
def kerang():
    i=I().put(np.maximum(cir(13,18,10,9.5),yy-25),'pink',3.2,1.2);[i.put(seg(13,25,13+d*2.4,10+abs(d)*1.3,.55),'rose',2.3,.2,False) for d in(-3,-1.5,0,1.5,3)];i.put(box(9.5,24,16.5,27,1),'rose',2.8,.8)
    i.put(np.maximum(cir(24,24,5.6,5.2),yy-28),'cream',3.5,1.);[i.put(seg(24,28,24+d*2,20.5,.4),'oak',3,.2,False) for d in(-1.4,0,1.4)];return i
def gelang(): i=I().put(np.maximum(cir(16,16,12,10),-cir(16,16,9.5,7.6)),'oak',2.8,.8);[i.put(cir(16+10.8*np.cos(a),16+8.8*np.sin(a),2.6,2.3),c,3.4,1.) for a,c in zip(np.arange(8)*np.pi/4,('pink','white','blue','pink','white','gold','pink','white'))];i.put(heart(16,26,5),'maroon',2.8,.7);return i
def bandrek(): i=I().put(box(10,9,22,28,3),'white',3.4,1.);i.put(box(12,11,20,26,2),'maroon',2.2,.8);i.put(box(12,11,20,13,1),'orange',3.4,.4,False);i.px([(13,y) for y in range(14,25)],'orange',4.2);i.px([(14,6),(15,5),(14,4),(18,7),(19,6),(18,5),(19,4)],'white',4.6);return i
def kacang():
    i=I().put(box(8,14,24,29,2),'cream',3.2,1.2);i.px([(x,18) for x in range(9,24)],'oak',2.4)
    for x,y in((10,12),(14,10),(18,11),(22,13),(12,14),(17,14),(20,9)): i.put(cir(x,y,2.5),'oak',3.4,1.);i.px([(x,y),(x+1,y-1)],'oak',2.2)
    return i
A=[gula(),timphan(),permen(),kerupuk(),eskrim(),sanger(),melati(),pisang(),air(),teh(),susu(),keripik(),coklat(),mi(),minyak(),tisu(),roti(),masker(),dimsum(),boba(),sundae(),mieaceh(),kelapa(),lipstik(),parfum(),gurih(),gorengan(),timun(),buku(),buket(),rujak(),ikan(),jagung(),kerang(),gelang(),bandrek(),kacang()]
out=np.concatenate([np.dstack([i.c,i.a*255.]) for i in A],1).round().astype(np.uint8);im=Image.fromarray(out);im.save('../site/art/barang.webp',lossless=True,exact=True)
bg=Image.new('RGBA',im.size,(246,211,196,255));bg.alpha_composite(im);bg.resize((im.width*2,64),0).save('../out/barang.png')
