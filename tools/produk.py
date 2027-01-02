"""Shop goods for the catalogue: 64x64 pixel icons, one drawing per flavour. Writes art/produk.webp and _produk.json (the order)."""
import numpy as np,json
from PIL import Image
S_=64;yy,xx=np.mgrid[0:S_,0:S_]+.5
RAMP={'rose':'3e1230 7a2448 b8485e de7c80 f6b0a4 ffe0d0','pink':'4a1638 8e2c58 cc5480 ee88a0 ffb8be ffe6e0','cream':'4a2c38 8a5a5c c89c84 ecceac fbead0 fffbf0','white':'453f62 7c7494 b4acc0 dcd4dc f4eeea ffffff','gold':'40200e 82481c c47e2a f0b43e ffdc70 fff8cc','blue':'0c1434 1e3264 3a64a4 649ccc a0d0e8 e0f6fa','navy':'080a24 161c44 2c3c74 4e669c 809cc4 c0d8ea','lilac':'24123e 46286c 7650a0 a684c8 d2b6e6 f4e4fa','leaf':'081e1e 123e30 2a6a40 569a48 9aca60 dcf0a0','lime':'1c2c10 3e5a1a 74962a accc4a dcec84 fafcd0','oak':'2e1418 5c2e22 965632 c88a4c eabc7c fae6ba','coklat':'1c0a12 3c1a1c 643024 905036 bc7c54 e4b48c','maroon':'22061a 4a0e28 7e1e38 b03c4a dc7468 fab8a0','metal':'20243c 444c68 747e98 a8b2c4 d6dce4 ffffff','orange':'3c140e 82300e cc5e1a f29436 ffc46c ffeec0','teal':'061e2a 0e424a 1e7472 44a892 88d6b0 d6f6dc','red':'3a0618 7a0e24 c22434 e85444 fc9474 ffd8c0','ungu':'1c0c34 3a1c5c 62388c 9064b4 c098d8 ecd4f4','tan':'3a2024 6e4438 a87854 d4a878 f0d0a0 fdf0d0','hitam':'0a0816 1a1628 322c42 544c62 8a8296 ccc6d2'}
RAMP={k:np.array([[int(h[i:i+2],16) for i in(0,2,4)] for h in v.split()],float) for k,v in RAMP.items()}
BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47;DT=np.tile(BAY,(16,16))
def col(r,t):
    R=RAMP[r];t=np.clip(t,0,5);i=np.minimum(t.astype(int),4);f=(t-i)[...,None];return R[i]*(1-f)+R[i+1]*f
def box(x0,y0,x1,y1,r=1.): cx,cy=(x0+x1)/2,(y0+y1)/2;q=np.abs(xx-cx)-(x1-x0)/2+r;w=np.abs(yy-cy)-(y1-y0)/2+r;return np.hypot(np.maximum(q,0),np.maximum(w,0))+np.minimum(np.maximum(q,w),0)-r
def el(x,y,a,b=None): b=b or a;u=(xx-x)/a;v=(yy-y)/b;return (np.hypot(u,v)-1)*min(a,b)
def seg(x0,y0,x1,y1,w): px,py,bx,by=xx-x0,yy-y0,x1-x0,y1-y0;h=np.clip((px*bx+py*by)/(bx*bx+by*by+1e-9),0,1);return np.hypot(px-bx*h,py-by*h)-w
def poly(P):
    P=np.array(P,float);d=np.full((S_,S_),1e9);s=np.ones((S_,S_));n=len(P)
    for i in range(n):
        a,b=P[i],P[i-1];e=b-a;wx,wy=xx-a[0],yy-a[1];h=np.clip((wx*e[0]+wy*e[1])/(e@e),0,1);d=np.minimum(d,(wx-e[0]*h)**2+(wy-e[1]*h)**2);c=np.stack([yy>=a[1],yy<b[1],e[0]*wy>e[1]*wx]);s=np.where(c.all(0)|(~c).all(0),-s,s)
    return s*np.sqrt(d)
def trap(x0,x1,y0,x2,x3,y1,r=1.5): return poly([(x0+r,y0+r),(x1-r,y0+r),(x3-r,y1-r),(x2+r,y1-r)])-r
def rot(f,a,cx=32,cy=32):
    global xx,yy
    a=np.radians(a);X,Y=xx,yy;c,s=np.cos(a),np.sin(a);xx,yy=cx+(X-cx)*c+(Y-cy)*s,cy-(X-cx)*s+(Y-cy)*c
    try: return f()
    finally: xx,yy=X,Y
def heart(cx,cy,s): x,y=(xx-cx)/s,(cy-yy)/s;q=x*x+y*y-.55;return (q*q*q*1.6-x*x*y*y*y)*s*1.3
def bintang(cx,cy,r,n=5,k=.5,ph=-np.pi/2): return poly([(cx+np.cos(ph+i*np.pi/n)*r*(k if i%2 else 1),cy+np.sin(ph+i*np.pi/n)*r*(k if i%2 else 1)) for i in range(2*n)])
class P:
    def __init__(s): s.c=np.zeros((S_,S_,3));s.a=np.zeros((S_,S_))
    def put(s,d,r,t=3.,sh=1.,line=True,clip=None,rim=3.4):
        """shade a shape: light from the top left, darker rim, coloured outline, a little ordered dither between tones"""
        m=d<0
        if clip is not None: m&=clip<0
        if line: o=(d<1.25)&(d>=0);o=o if clip is None else o&(clip<0);s.c[o]=col(r,np.full((S_,S_),.12))[o];s.a[o]=1
        g=np.gradient(np.clip(d,-rim*1.6,2));l=-(g[1]*.66+g[0]*.75);e=np.clip(1+d/rim,0,1);tt=t+sh*(l*e*1.35+(30-yy)/64*.9);tt=np.round(tt*3+DT*.8)/3;s.c[m]=col(r,tt)[m];s.a[m]=1;return s
    def flat(s,d,r,t,a=1.,clip=None):
        m=(d<0)&(s.a>0);m=m if clip is None else m&(clip<0);s.c[m]=s.c[m]*(1-a)+col(r,np.full((S_,S_),float(t)))[m]*a;return s
    def glow(s,d,a=.5,clip=None): return s.flat(d,'white',5,a,clip)
    def px(s,pts,r,t):
        for x,y in pts:
            x,y=int(x),int(y)
            if 0<=x<64 and 0<=y<64: s.c[y,x]=col(r,np.array(float(t)));s.a[y,x]=1
        return s
# ------- little pictures of the flavour; (x,y) centre, s radius
def M(i,k,x,y,s=7,clip=None):
    p=lambda d,r,t=3.,sh=1.,line=True: i.put(d,r,t,sh,line,clip,rim=2.6);q=lambda d,r,t,a=1.: i.flat(d,r,t,a,clip)
    if k=='stroberi': p(np.maximum(heart(x,y+s*.05,s*.95),-99),'red',3.1);[q(el(x+a*s,y+b*s,.8),'gold',4.6) for a,b in((-.4,-.15),(.05,-.2),(.45,-.1),(-.2,.2),(.25,.25),(0,.55))];p(bintang(x,y-s*.62,s*.62,5,.4),'leaf',3.2,.5)
    elif k=='coklat': p(box(x-s,y-s*.8,x+s,y+s*.8,1.2),'coklat',2.9);[q(seg(x+v*s,y-s*.7,x+v*s,y+s*.7,.55),'coklat',1.2) for v in(-.33,.33)];q(seg(x-s*.9,y,x+s*.9,y,.55),'coklat',1.2);[q(el(x+a*s,y+b*s,1.1,.7),'coklat',4.6) for a in(-.68,0,.66) for b in(-.5,.3)]
    elif k=='vanila': [p(el(x+np.cos(a)*s*.58,y+np.sin(a)*s*.58,s*.44),'cream',4.1,.7) for a in np.arange(5)*1.2566-1.57];p(el(x,y,s*.3),'gold',3.2,.8)
    elif k=='daun': p(np.maximum(el(x-s*.45,y+s*.1,s*1.25),el(x+s*.45,y-s*.1,s*1.25)),'leaf',3.3);q(seg(x+s*.2,y-s*.9,x-s*.2,y+s*.9,.5),'leaf',1.4);[q(seg(x+d*.06*s,y+d*s*.35,x+s*.55,y+d*s*.35-s*.3,.35),'leaf',4.4,.8) for d in(-1,0,1)]
    elif k=='durian': p(bintang(x,y,s*1.05,13,.78),'lime',2.5);p(el(x+s*.15,y+s*.1,s*.5,s*.42),'gold',3.9)
    elif k=='mangga': p(rot(lambda:el(x,y,s*1.02,s*.76),-28,x,y),'orange',3.3,1.2);q(el(x-s*.35,y-s*.2,s*.3,s*.2),'gold',4.7,.8);p(rot(lambda:el(x+s*.72,y-s*.72,s*.5,s*.2),-30,x+s*.7,y-s*.7),'leaf',3.)
    elif k=='semangka': c_=el(x,y-s*.6,s*1.25);p(np.maximum(c_,-(yy-(y-s*.55))),'leaf',2.6);p(np.maximum(el(x,y-s*.6,s*1.02),-(yy-(y-s*.55))),'red',3.3,.6,False);[q(el(x+a*s,y+b*s,.8,1.1),'hitam',.6) for a,b in((-.5,-.2),(0,-.15),(.5,-.2),(-.25,.15),(.25,.15))]
    elif k in('jeruk','lemon'): r={'jeruk':'orange','lemon':'gold'}[k];p(el(x,y,s),r,3.);p(el(x,y,s*.78),'cream',4.4,.2,False);[q(np.maximum(el(x,y,s*.68),np.abs(np.angle(np.exp(1j*(np.arctan2(yy-y,xx-x)-a))))*np.hypot(xx-x,yy-y)-s*.2*np.hypot(xx-x,yy-y)/s*1.7),r,3.5) for a in np.arange(8)*np.pi/4]
    elif k=='apel': p(np.minimum(el(x-s*.32,y+s*.1,s*.68,s*.8),el(x+s*.32,y+s*.1,s*.68,s*.8)),'red',3.1,1.2);q(el(x-s*.45,y-s*.2,s*.16,s*.26),'red',5,.8);p(seg(x,y-s*.5,x+s*.15,y-s*.95,.8),'oak',2.);p(rot(lambda:el(x+s*.5,y-s*.8,s*.38,s*.18),-20,x+s*.5,y-s*.8),'leaf',3.3)
    elif k=='pisang': p(np.maximum(el(x,y-s*.5,s*1.25,s*1.3),-el(x+s*.18,y-s*.95,s*1.15,s*1.2)),'gold',3.7,1.1);i.px([(x-s*1.05,y-s*.1)],'oak',1)
    elif k=='melati': [p(el(x+np.cos(a)*s*.6,y+np.sin(a)*s*.6,s*.42),'white',4.3,.6) for a in np.arange(5)*1.2566-1.57];p(el(x,y,s*.26),'gold',3.8,.6);p(rot(lambda:el(x-s*.9,y+s*.75,s*.5,s*.2),-35,x-s*.9,y+s*.75),'leaf',3.)
    elif k=='jahe': p(np.minimum(np.minimum(el(x,y+s*.15,s*.8,s*.46),el(x-s*.5,y-s*.35,s*.36,s*.45)),np.minimum(el(x+s*.45,y-s*.4,s*.32,s*.42),el(x+s*.75,y+s*.25,s*.4,s*.3))),'tan',3.2);[q(seg(x+a*s,y-s*.2,x+a*s+.6,y+s*.4,.35),'tan',1.8) for a in(-.3,.1,.5)]
    elif k=='cabe': p(np.minimum(seg(x-s*.75,y-s*.5,x,y+s*.1,s*.3),seg(x,y+s*.1,x+s*.85,y+s*.3,s*.17)),'red',3.2,1.2);p(seg(x-s*.85,y-s*.65,x-s*1.05,y-s*1.05,.9),'leaf',3.)
    elif k=='keju': p(poly([(x-s,y+s*.7),(x-s,y),(x+s*.7,y-s*.75),(x+s,y+s*.05),(x+s,y+s*.7)]),'gold',3.5);q(poly([(x-s,y),(x+s*.7,y-s*.75),(x+s,y+s*.05)]),'gold',4.5);[q(el(x+a*s,y+b*s,c*s),'gold',2.) for a,b,c in((-.5,.35,.17),(.1,.45,.13),(.6,.35,.16))]
    elif k=='jagung': p(rot(lambda:el(x,y-s*.1,s*.5,s*.95),24,x,y),'gold',3.6);[q(rot(lambda a=a,b=b:el(x+a*s,y+b*s,.7),24,x,y),'gold',2.1) for a in(-.25,0,.25) for b in(-.6,-.3,0,.3)];p(rot(lambda:np.maximum(el(x-s*.5,y+s*.45,s*.42,s*.75),-99),24,x,y),'leaf',3.1);p(rot(lambda:el(x+s*.45,y+s*.5,s*.36,s*.65),24,x,y),'leaf',2.6)
    elif k=='kacang': p(np.minimum(el(x-s*.38,y+s*.3,s*.55,s*.5),el(x+s*.38,y-s*.3,s*.5,s*.46))*1.,'tan',3.2);[q(el(x+a*s,y+b*s,.55),'tan',1.6) for a,b in((-.6,.2),(-.3,.5),(-.2,.1),(.2,-.35),(.5,-.5),(.55,-.1))]
    elif k=='laut': p(box(x-s*.9,y-s*.7,x+s*.9,y+s*.7,1),'teal',2.1,.7);[q(seg(x-s*.8,y+b*s,x+s*.8,y+b*s+.8,.35),'teal',3.4,.7) for b in(-.4,-.05,.3)]
    elif k=='kopi': [(p(rot(lambda a=a,b=b:el(x+a*s,y+b*s,s*.5,s*.36),g,x+a*s,y+b*s),'coklat',2.7,1.2),q(rot(lambda a=a,b=b:seg(x+a*s-s*.4,y+b*s,x+a*s+s*.4,y+b*s,.45),g,x+a*s,y+b*s),'coklat',.9)) for a,b,g in((-.4,-.2,-35),(.42,.3,20))]
    elif k=='kelapa': p(el(x,y+s*.05,s*.9),'oak',2.4);p(el(x+s*.05,y-s*.12,s*.68,s*.56),'white',4.5,.5,False);q(el(x+s*.05,y-s*.08,s*.42,s*.3),'blue',4.7,.5)
    elif k=='anggur': [p(el(x+a*s,y+b*s,s*.32),'ungu',3.1,1.) for a,b in((-.5,-.3),(0,-.4),(.5,-.3),(-.25,.1),(.25,.1),(0,.5))];p(seg(x,y-s*.6,x+s*.1,y-s*1.,.7),'oak',2)
    elif k=='jambu': p(el(x,y,s),'lime',3.2);p(el(x,y,s*.78),'pink',3.5,.5,False);[q(el(x+np.cos(a)*s*.36,y+np.sin(a)*s*.36,.7),'cream',5) for a in np.arange(7)*.9]
    elif k=='susu': p(np.minimum(el(x,y+s*.3,s*.65),poly([(x-s*.55,y+s*.05),(x,y-s),(x+s*.55,y+s*.05)])),'white',4.3,.8);q(el(x-s*.25,y+s*.35,s*.14,s*.24),'blue',4.2,.7)
    elif k=='mangkuk': p(np.maximum(el(x,y-s*.1,s*1.1,s),-(yy-y)),'red',2.9);p(el(x,y,s*1.1,s*.36),'gold',3.8,.3);[q(seg(x-s*.8+a,y+(a%2)*.5-.4,x-s*.3+a,y-.6,.4),'oak',3) for a in range(0,int(s*1.2),2)];[q(el(x+a*s,y-s*b,.9,.6),c,3.5) for a,b,c in((-.4,.05,'leaf'),(.3,.1,'red'),(.55,-.05,'leaf'))]
    elif k=='udang': p(np.maximum(el(x,y,s*.95),-el(x+s*.15,y+s*.25,s*.5)),'orange',3.6);q(el(x,y,s*.9),'red',3,.25);p(bintang(x+s*.75,y+s*.6,s*.42,3,.4),'orange',3.1)
    elif k=='telur': p(el(x,y,s,s*.86),'white',4.4,.5);p(el(x+s*.08,y,s*.45),'gold',3.7,1.)
    elif k=='ayam': p(np.minimum(el(x-s*.2,y-s*.15,s*.78,s*.66),seg(x+s*.3,y+s*.3,x+s*.8,y+s*.75,1.7)),'orange',2.7,1.2);p(el(x+s*.88,y+s*.82,1.9),'cream',4.,.6)
    elif k=='ikan': p(np.minimum(el(x-s*.15,y,s*.85,s*.5),poly([(x+s*.5,y),(x+s*1.1,y-s*.5),(x+s*1.1,y+s*.5)])),'blue',3.5);q(el(x-s*.6,y-s*.1,1.1),'hitam',.3)
    elif k=='hati': p(heart(x,y,s),'rose',3.3,1.1);i.glow(el(x-s*.4,y-s*.35,s*.18,s*.13),.8,clip)
    elif k=='kucing': p(np.minimum(el(x,y+s*.1,s*.88,s*.75),np.minimum(poly([(x-s*.85,y),(x-s*.75,y-s),(x-s*.1,y-s*.55)]),poly([(x+s*.85,y),(x+s*.75,y-s),(x+s*.1,y-s*.55)]))),'orange',3.3);[q(el(x+a*s,y+s*.05,1.1,1.5),'hitam',.3) for a in(-.35,.35)];q(el(x,y+s*.38,1.1,.8),'rose',3.4);[q(seg(x+a*s*.5,y+s*.4,x+a*s*.95,y+s*.3,.3),'white',5) for a in(-1,1)]
    elif k=='biskuit': p(el(x,y,s),'coklat',1.9);[q(el(x+np.cos(a)*s*.62,y+np.sin(a)*s*.62,.9),'coklat',3.4) for a in np.arange(8)*np.pi/4];q(el(x,y,s*.3),'coklat',3.)
    elif k=='talas': p(el(x,y+s*.1,s*.72,s*.88),'oak',2.5);p(el(x+s*.1,y+s*.1,s*.5,s*.6),'ungu',4.2,.4,False);[q(el(x+a*s,y+b*s,.5),'ungu',2.6) for a,b in((0,0),(.2,.3),(.25,-.1),(-.05,.35))]
    elif k=='gula': [p(box(x+a*s-s*.42,y+b*s-s*.42,x+a*s+s*.42,y+b*s+s*.42,.8),'white',4.2,.9) for a,b in((0,-.45),(-.48,.4),(.48,.4))]
    elif k=='garam': p(box(x-s*.42,y-s*.4,x+s*.42,y+s*.8,1.6),'blue',4.2);p(box(x-s*.44,y-s*.85,x+s*.44,y-s*.3,1.4),'metal',3.4);[q(el(x+a*s,y-s*.6,.55),'metal',1) for a in(-.2,0,.2)]
    elif k=='matahari': [p(seg(x+np.cos(a)*s*.7,y+np.sin(a)*s*.7,x+np.cos(a)*s,y+np.sin(a)*s,.9),'orange',3.4,.4,False) for a in np.arange(8)*np.pi/4];p(el(x,y,s*.55),'gold',4.,.8)
    elif k=='mint': M(i,'daun',x-s*.3,y+s*.1,s*.75,clip);M(i,'daun',x+s*.45,y-s*.1,s*.62,clip)
    elif k=='gelembung': [(p(el(x+a*s,y+b*s,r*s),'blue',4.2,.8),i.glow(el(x+a*s-r*s*.35,y+b*s-r*s*.35,r*s*.25),.9,clip)) for a,b,r in((-.35,.2,.5),(.45,-.3,.36),(.5,.5,.24))]
    elif k=='gandum': [p(rot(lambda b=b,a=a:el(x+a*s*.26,y+b*s,s*.16,s*.26),a*30,x+a*s*.26,y+b*s),'gold',3.5,.7) for b in(-.6,-.2,.2) for a in(-1,1)];i.put(seg(x,y-s*.9,x,y+s,.5),'oak',3,.3,False,clip)
    return i
# ------- packages
def garis(i,d,r,t=3.4,sh=.5,clip=None): return i.put(d,r,t,sh,False,clip)
def teks(i,x0,y,w,r='white',t=5): i.px([(x0+k,y) for k in range(w) if k%5!=4],r,t);i.px([(x0+k,y+1) for k in range(w) if k%5 in(0,2)],r,t);return i
def botol(cair,label,motif,tutup='white',gendut=0,t=3.2):
    i=P();g=gendut;b=np.minimum(box(18-g,21,46+g,61,7),trap(26,38,10,21-g,43+g,28,2));i.put(b,cair,t,1.1);i.flat(box(0,0,64,17,0),'white',4.6,.28,b+1);i.put(box(25,3,39,11,2),tutup,3.1,1.1);[i.flat(box(x,4,x+1,10,0),tutup,1.6,.7) for x in(28,31,34)];c=b+.1
    i.put(box(0,31,64,50,0),label,3.7,.5,True,c);garis(i,box(0,31,64,33,0),label,2.,.2,c);garis(i,box(0,48,64,50,0),label,2.,.2,c);M(i,motif,32,40,6.6,c);i.glow(seg(22-g,26,22-g,57,.8),.55);i.glow(seg(42+g,30,42+g,56,.4),.22);i.px([(23-g,24),(24-g,23)],'white',5);return i
def karton(w,motif,pita='white'):
    i=P();i.put(seg(38,17,44,2,1.3),'white',4.4,.5);i.put(seg(44,2,50,5,1.3),'white',4.2,.5);i.put(box(17,16,47,61,1.6),w,3.4,.8);i.flat(poly([(41,16),(47,16),(47,61),(41,61)]),w,1.9,.55);i.flat(box(17,16,47,21,0),w,4.5,.5,box(17,16,47,61,1.6));garis(i,box(18,22,46,24,0),pita,4.,.2);i.put(el(30,38,11.4,11.4),pita,4.4,.4,True,box(18,16,46,61,1));M(i,motif,30,38,7.4);teks(i,22,54,16,pita);i.glow(seg(19.6,19,19.6,58,.5),.5);return i
def kaleng(w,motif,pita='white'):
    i=P();b=box(18,7,46,60,5);i.put(b,w,3.2,1.2,rim=7);i.put(box(18,6,46,12,2.5),'metal',3.5,.9);i.put(box(19,56,45,61,2.5),'metal',3.1,.9);i.put(el(32,8,5,1.5),'metal',1.7,.4,False);i.flat(rot(lambda:box(-10,30,74,46,0),-16),pita,4.5,.95,b+1);M(i,motif,32,37,8.2,b);i.glow(seg(22.5,14,22.5,54,1.1),.5);i.flat(seg(42.5,14,42.5,54,1.4),w,1.,.35);return i
def gelas(cair,motif=None,boba=0,krim=None,tutup=True,lap=None,sed='red'):
    i=P();i.put(seg(36,26,42,1,1.7),sed,3.3,.8);b=trap(15,49,18,21,43,62,2.5);i.put(b,'white',4.,.5);c=b+1.8;i.put(np.maximum(b+1.6,-(yy-22)),cair,3.4,.8,False)
    if lap: k=np.clip((42+np.sin(xx*.5)*2.4-yy)/10,0,1);m=(c<0)&(yy>22)&(k>0);i.c[m]=(i.c*(1-k[...,None])+col(lap,3.6+DT)*k[...,None])[m]
    if boba:
        for n,(x,y) in enumerate(((25,57),(30,58),(35,57),(39,58),(27,52),(33,53),(38,52),(24,50),(30,48),(36,47))[:boba]): i.put(el(x,y,2.3),'coklat',1.5,1.3,False,c)
    if krim: i.put(np.minimum(np.minimum(el(24,18,8,6),el(40,18,8,6)),np.minimum(el(32,14,9,7),el(33,8,4.5,4.5))),krim,4.,1.1)
    elif tutup: i.put(np.maximum(el(32,20,18,13),yy-20),'white',4.3,.6);i.glow(el(25,13,4,2),.8);i.put(box(13,18,51,22,2),'white',4.1,.7)
    if not tutup and not krim: [i.put(rot(lambda x=x,y=y:box(x-4,y-4,x+4,y+4,1.2),g,x,y),'blue',4.5,.8,True,c) for x,y,g in((26,26,12),(36,28,-20),(31,34,30))]
    if motif: M(i,motif,32,42 if not boba else 36,6.4)
    i.glow(seg(20,24,24,56,.8),.55);return i
def bungkus(w,motif,pita='white',lebar=0,isi=None):
    i=P();x0,x1=12-lebar,52+lebar;b=np.minimum(box(x0,9,x1,57,3),el(32,33,(x1-x0)/2+1.6,24));i.put(b,w,3.3,1.3,rim=8);[i.put(box(x0,a,x1,a+6,.8),w,2.7,.5) for a in(4,55)];[i.flat(box(x,a+.6,x+1,a+5.4,0),w,4.6,.6) for a in(4,55) for x in range(x0+2,x1-1,3)]
    i.flat(rot(lambda:box(-10,13,74,24,0),-7),pita,4.6,.95,b+1.4);teks(i,20,17,20,w,1.5);teks(i,22,20,16,w,1.9)
    if isi: isi(i)
    else: i.put(el(32,39,13,11),pita,4.3,.5,True,b+2)
    M(i,motif,32,39,8.6);i.glow(rot(lambda:el(18,24,1.4,9),12,18,24),.5);i.flat(rot(lambda:el(47,42,1.3,10),10,47,42),w,1.2,.4);i.glow(seg(40,50,46,46,.6),.4);return i
def stik(w,lapis=None,tabur=None,strip=None,gigit=False,bentuk='bulat'):
    i=P();i.put(box(28.5,42,35.5,62,3),'tan',3.9,.9);i.flat(seg(30.5,48,30.5,58,.4),'tan',2.4,.7);b=np.minimum(box(18,4,46,48,12),box(18,24,46,48,4)) if bentuk=='bulat' else poly([(16,46),(20,8),(26,3),(38,3),(44,8),(48,46)])-1.5
    if gigit: b=np.maximum(b,-np.minimum(el(44,6,6.5),el(36,3,4.5)))
    i.put(b,w,3.5,1.3,rim=7)
    if strip: [garis(i,np.maximum(box(0,a,64,z,0),-99),r,3.5,1.,b+.6) for r,a,z in strip]
    if lapis: i.put(np.maximum(b+.4,-(yy-20-np.sin(xx*.55)*2.6-np.sin(xx*.23)*1.6)) if gigit else np.maximum(b+.2,yy-34-np.sin(xx*.55)*2.6),lapis,2.9,1.2,gigit)
    [i.flat(seg(x,13,x,38,.7),w if not lapis else lapis,2.3 if not lapis else 1.9,.5,b+2) for x in(27,37)]
    if tabur:
        rg=np.random.default_rng(4)
        for _ in range(34): x,y=rg.uniform(20,44),rg.uniform(8,44);i.flat(rot(lambda:el(x,y,1.3,.8),rg.uniform(0,180),x,y),tabur,rg.uniform(3.2,4.9),1,b+2.5)
    i.glow(seg(22.6,16,22.6,32,1.2),.6);i.glow(el(25,10.5,2.4,1.4),.6);return i
def cone(w,w2=None,top=None,saus=None):
    i=P();k=poly([(20,33),(44,33),(33.5,62),(30.5,62)])-1;i.put(k,'oak',3.5,1.);[i.flat(seg(8+a,30,30+a,66,.5),'oak',1.9,.9,k+.6) for a in range(0,34,6)];[i.flat(seg(56-a,30,34-a,66,.5),'oak',1.9,.9,k+.6) for a in range(0,34,6)];i.put(box(17,30,47,36,2.4),'oak',3.9,.9);w2=w2 or w
    for n,(y,r,h) in enumerate(((27,15,6.4),(20,12.4,6),(13.6,9.2,5.4),(8,5.6,4.4))): i.put(rot(lambda:el(32,y,r,h),-7,32,y),w if n%2==0 else w2,3.9,1.3)
    i.put(np.minimum(el(33,4,2.4,2.6),seg(33,4,36,2,1)),w,4.2,.8)
    if saus: [i.put(rot(lambda y=y,r=r:np.maximum(el(32,y,r,3.4),-(yy-y+.5)),-7,32,y),saus,2.8,1.2,False) for y,r in((26,13),(19.5,10.5),(13,7.5))]
    if top:
        rg=np.random.default_rng(7)
        for _ in range(26): x=32+rg.normal()*7;y=rg.uniform(8,29);i.flat(rot(lambda:el(x,y,1.5,.8),rg.uniform(0,180),x,y),top[_%len(top)],3.9,1)
    i.glow(el(25,22,2.4,1.2),.7);i.glow(el(27,15,1.8,1),.7);return i
def cup(w,motif,kertas='white',w2=None,taburan=None):
    i=P();i.put(seg(44,20,54,3,1.6),'tan',4.,.8);i.put(el(32,25,19,15),w,3.9,1.3,rim=8);i.put(np.minimum(el(24,18,8.4,7.4),el(39,17,8.8,7.6)),w2 or w,3.9,1.3)
    if taburan:
        rg=np.random.default_rng(3)
        for _ in range(22): x,y=rg.uniform(17,47),rg.uniform(11,26);i.flat(el(x,y,1.3,1),taburan,rg.uniform(2.,4.4),1)
    b=trap(11,53,26,18,46,61,2);i.put(b,kertas,3.9,.8,rim=6);i.put(box(10,25,54,30,2.2),kertas,4.3,.7);[i.flat(poly([(x,30),(x+4,30),(x+3.4,61),(x+.6,61)]),w2 or w,3.1,.9,b+1) for x in range(13,52,8)];i.put(el(32,45,10,9.4),'white',4.6,.4,True,b);M(i,motif,32,45,6.8);i.glow(el(24,14,2.2,1.4),.7);i.glow(seg(17,33,21,57,.6),.45);return i
def mochi(w,isi):
    i=P();i.put(box(5,44,59,58,4),'white',3.9,.7);i.put(np.maximum(el(19,36,14.4,14),yy-49),w,4.1,1.1,rim=9);i.put(np.maximum(el(44,37,14.6,14.4),yy-50),w,3.9,1.1,rim=9);i.put(el(44,39,10.4,9.6),isi,3.7,.9);i.put(el(44,39,7.6,7),isi,4.4,.5,False);i.glow(el(14,29,3.4,2),.85);rg=np.random.default_rng(2);[i.glow(el(rg.uniform(8,30),rg.uniform(26,44),.7),.7) for _ in range(20)];i.flat(box(5,54,59,58,2),'rose',3.3,.9,box(5,44,59,58,4)+1);return i
def lapis3(w):
    i=P();f=lambda g:rot(g,-14);i.put(f(lambda:box(7,20,57,46,3)),'coklat',2.,1.);i.put(f(lambda:box(8,27,56,40,1.5)),w,4.3,.8);i.put(f(lambda:box(7,38,57,47,3)),'coklat',2.4,1.);i.put(f(lambda:box(7,18,57,28,3)),'coklat',2.6,1.1);[i.flat(f(lambda x=x:el(x,23,1.,.8)),'coklat',.8,1) for x in range(13,54,7)];i.glow(f(lambda:seg(12,20,48,20,.6)),.35);return i
def tub():
    i=P();b=trap(8,56,24,12,52,60,3);i.put(b,'pink',3.7,1.,rim=7);[i.put(box(a,10,z,26,0),r,3.8,1.1,False,np.maximum(el(32,25,24,15),yy-27)) for r,a,z in(('coklat',0,24),('cream',24,40),('pink',40,64))];i.put(np.maximum(np.abs(el(32,25,24,15))-.7,yy-26),'coklat',1.5,.2,False);i.put(box(5,23,59,31,3),'white',4.2,.9);i.put(el(32,46,16,10.5),'white',4.5,.4,True,b);M(i,'coklat',22.5,46,4);M(i,'vanila',32,46,4.6);M(i,'stroberi',41.5,46,4.6);i.glow(seg(13,34,15,55,.9),.5);return i
def batang(w,motif,isi='coklat'):
    i=P();f=lambda g:rot(g,-24);i.put(f(lambda:box(17,3,47,60,2)),isi,2.9,1.);[i.put(f(lambda x=x,y=y:box(x,y,x+12.5,y+9,1.4)),isi,3.1,1.3) for x in(19,32.5) for y in(5,15.5)];b=f(lambda:box(15,26,49,62,1.5));i.put(b,w,3.3,1.,rim=6);z=f(lambda:yy-27-np.abs(((xx*.4)%2)-1)*3.4);i.flat(np.maximum(z,-f(lambda:yy-25)),'metal',4.6,1,b-1);i.flat(f(lambda:box(0,34,64,54,0)),'white',4.6,.92,b+1.4);M(i,motif,33,43,8);i.glow(f(lambda:seg(18,31,18,58,.6)),.5);return i
def kotak(w,motif,pita='white',tinggi=0,samp=True):
    i=P();y0=14-tinggi;i.put(poly([(8,y0+4),(16,y0-4),(57,y0-4),(49,y0+4)]),w,4.5,.3);i.put(poly([(49,y0+4),(57,y0-4),(57,51),(49,60)]),w,2.,.4);b=box(8,y0+4,49,60,1);i.put(b,w,3.5,.7);i.put(el(28.5,37,14,13),pita,4.5,.3,True,b+1);M(i,motif,28.5,37,9);garis(i,box(9,y0+7,48,y0+13,0),pita,4.2,.2);teks(i,13,y0+9,26,w,1.5);i.glow(seg(10.4,y0+8,10.4,56,.5),.4);return i
def pump(w,motif,tutup='white',pompa=True):
    i=P()
    if pompa: i.put(box(28,4,46,9,2),tutup,3.9,.9);i.put(box(29,8,35,17,1),tutup,3.3,.9)
    else: i.put(box(24,6,40,18,3),tutup,3.5,1.2)
    i.put(box(22,15,42,22,2),tutup,3.6,1.);b=box(15,20,49,61,8);i.put(b,w,3.4,1.2,rim=8);i.put(box(20,31,44,54,3),'white',4.5,.4,True,b);M(i,motif,32,41,7.6);teks(i,24,50,16,w,2);i.glow(seg(18.8,28,18.8,54,1),.55);return i
def tube(w,motif,tutup='white'):
    i=P();i.put(box(25,50,39,62,2),tutup,3.5,1.1);b=trap(15,49,4,20,44,51,2.5);i.put(b,w,3.7,1.1,rim=8);garis(i,box(0,4,64,9,0),w,2.5,.3,b+.8);[i.flat(box(x,4.6,x+1,8.6,0),w,4.6,.7,b+1) for x in range(17,48,3)];M(i,motif,32,26,8.6);teks(i,24,39,17,w,1.4);teks(i,26,42,13,w,1.8);i.glow(seg(20,13,23,46,.9),.55);return i
def saset(w,motif,pita='white'): return bungkus(w,motif,pita,-6)
def roti(w='oak',isi=None):
    i=P();b=np.minimum(np.minimum(el(17,29,12,15),el(32,26,13,17)),np.minimum(el(47,29,12,15),box(5,28,59,52,5)));i.put(b,w,3.6,1.3,rim=9);[i.flat(seg(x,20,x,44,.7),w,2.1,.8,b+2) for x in(24.5,39.5)];i.flat(np.maximum(b,-(yy-46)),'cream',4.,.7)
    if isi: [i.put(seg(x,18+abs(x-32)*.1,x+4,26+abs(x-32)*.1,1.6),isi,3.3,1.,False) for x in(11,16,27,33,42,47)]
    [i.glow(el(x,y,3.4,1.5),.5) for x,y in((14,21),(29,16),(44,21))];return i
def tawar():
    i=P();i.put(np.minimum(el(27,20,19,13),box(11,20,43,57,3)),'oak',3.2,1.1);[i.put(np.minimum(el(35+k,21+k*.3,17,12),box(21+k,22,49+k,57,3)),'cream' if k else 'tan',4.3 if k else 3.6,.7) for k in(0,5)];i.flat(np.maximum(np.minimum(el(40,22.5,17,12),box(26,23,54,57,3)),-np.minimum(el(40,23.5,15,10),box(28,24,52,55,2))),'oak',3.4,1);rg=np.random.default_rng(5);[i.flat(el(rg.uniform(30,50),rg.uniform(18,52),.8),'cream',3.,.9) for _ in range(20)];return i
def sandwich():
    i=P();i.put(poly([(5,50),(33,8),(59,50)])-2,'cream',4.3,.7);i.put(poly([(7,52),(33,46),(59,52),(59,59),(7,59)])-1,'cream',4.,.8)
    for y,r,t,h in((48,'leaf',3.4,2.2),(51.5,'white',4.5,2),(54,'gold',3.8,1.8)): i.put(np.abs(yy-y-np.sin(xx*.7)*1.1)-h,r,t,.5,False,box(7,40,58,58,2))
    i.flat(np.maximum(np.abs(poly([(5,50),(33,8),(59,50)])-2)-1.6,yy-46),'oak',3.3,1);rg=np.random.default_rng(8);[i.flat(el(rg.uniform(22,44),rg.uniform(26,43),.8),'cream',3.,.9) for _ in range(16)];return i
def donat():
    i=P();b=np.maximum(el(32,35,27,22),-el(32,31,7.4,5.2));i.put(b,'oak',3.6,1.2,rim=9);g=np.maximum(el(32,31,24.5,18)+np.sin(np.arctan2(yy-31,xx-32)*7)*1.3,-el(32,31,8.8,6.4));i.put(g,'pink',3.9,1.2,rim=6);rg=np.random.default_rng(6)
    for n in range(30): a=rg.uniform(0,6.28);r=rg.uniform(.5,.86);x,y=32+np.cos(a)*24*r,31+np.sin(a)*17*r;i.flat(rot(lambda:el(x,y,1.9,.8),rg.uniform(0,180),x,y),('white','gold','blue','leaf','red')[n%5],4.,1,g+1)
    i.glow(el(18,23,4.4,1.8),.6);return i
def onigiri(): i=P();b=poly([(10,53),(32,11),(54,53)])-5;i.put(b,'white',4.4,.9,rim=7);rg=np.random.default_rng(1);[i.flat(rot(lambda:el(x,y,1.9,.9),rg.uniform(0,180),x,y),'white',3.4,.8,b+2) for x,y in rg.uniform((10,12),(54,56),(46,2))];i.put(box(21,38,43,62,1),'teal',1.3,.8,True,b+.2);M(i,'ayam',32,27,6.5);return i
def sosis():
    i=P();i.put(seg(8,60,20,48,1.5),'tan',3.9,.7);i.put(seg(18,49,50,15,8.4),'red',3.4,1.3,rim=7);[i.flat(seg(20+k*7,38-k*7.4,28+k*7,46-k*7.4,.9),'maroon',1.6,.9) for k in range(4)];i.put(np.abs(rot(lambda:(yy-32-np.sin(xx*.62)*2.6),-46.7))-1.,'gold',4.1,.4,False,seg(18,49,50,15,6));i.glow(seg(19,40,42,16,.9),.5);return i
def telur_(n=1):
    i=P()
    if n==1: i.put(rot(lambda:el(22,36,13,17),-16,22,36),'tan',4.1,1.2,rim=9);i.put(el(43,40,15,17),'white',4.5,.9);i.put(el(43,42,8.4),'gold',3.7,1.);i.glow(el(17,27,2.6,4),.6);return i
    i.put(box(4,40,60,58,4),'metal',3.2,.7);[i.put(el(x,y,7.2,9.4),'tan',3.9+(k%2)*.3,1.2) for k,(x,y) in enumerate(((13,31),(26,30),(39,30),(52,31),(19,38),(32,38),(45,38)))];i.put(box(4,42,60,59,4),'metal',3.5,.8);[i.flat(el(x,50,4.6,4),'metal',2.2,.9) for x in(13,26,39,52)];[i.glow(el(x-2.4,y-4,1.4,2),.6) for x,y in((13,31),(26,30),(39,30),(52,31))];return i
def karung(w,motif): i=P();b=np.minimum(box(9,14,55,60,6),el(32,40,25,21));i.put(b,w,3.9,1.1,rim=10);i.put(np.minimum(box(18,4,46,12,3),box(21,8,43,18,3)),w,3.6,1.);i.put(box(19,12,45,15.6,1.4),'rose',3.2,.8);i.put(el(32,39,15,13),'white',4.5,.4,True,b);M(i,motif,32,39,9);i.glow(seg(14,24,12.6,48,1),.5);return i
def permen(w,motif=None):
    i=P()
    for cx,cy,g,r in((21,24,-28,w),(42,42,18,w)):
        for s in(-1,1): i.put(rot(lambda:poly([(cx+s*9,cy),(cx+s*19,cy-8),(cx+s*17,cy),(cx+s*19,cy+8)]),g,cx,cy),r,3.9,.8)
        i.put(el(cx,cy,11,9.6),r,3.3,1.3,rim=6);[i.flat(rot(lambda k=k:np.abs((xx-cx)*.8+(yy-cy)*.5-k*6)-1.3,g,cx,cy),'white',4.6,.9,el(cx,cy,11,9.6)+1) for k in(-1,0,1)];i.glow(el(cx-4,cy-4.6,2.6,1.4),.85)
    if motif: M(i,motif,50,13,7)
    return i
def lolipop():
    i=P();i.put(seg(32,40,32,61,1.7),'white',4.4,.7);b=el(32,23,20);i.put(b,'pink',3.6,1.2,rim=8);a=np.arctan2(yy-23,xx-32);r=np.hypot(xx-32,yy-23);m=((a*3/np.pi-r*.16)%2<1)&(b<-.8);i.c[m]=col('red',3.4+(30-yy)/50+DT*.5)[m];m=((a*3/np.pi-r*.16)%2<.24)&(b<-.8);i.c[m]=col('white',np.full((S_,S_),5.))[m];i.glow(el(24,13,4.4,2.2),.7);i.put(np.minimum(rot(lambda:el(26,46,5.6,3),24,26,46),rot(lambda:el(38,46,5.6,3),-24,38,46)),'blue',3.8,.9);i.put(el(32,45.6,2.4),'blue',3.,.9);return i
def sendok(w,motif,tinggi=False): i=P();b=box(13,18,51,60,7);i.put(b,w,3.3,1.2,rim=8);i.put(box(14,7,50,20,3),'white',4.,1.);[i.flat(box(x,8,x+1,18.6,0),'white',2.8,.8) for x in range(17,49,4)];i.put(box(0,28,64,52,0),'cream',4.5,.4,True,b+.1);M(i,motif,32,40,8.6,b);i.glow(seg(17.4,25,17.4,55,.9),.55);return i
def mangkukmi(w,motif): i=P();b=trap(9,55,16,16,48,60,3);i.put(b,w,3.3,1.1,rim=8);i.put(el(32,16,24,7.6),'white',4.4,.6);i.put(el(32,16.4,20,5.6),'gold',3.6,.5);[i.flat(seg(18+k*4,15+(k%3),24+k*4,18-(k%3),.5),'oak',3.4,1,el(32,16.4,19,5)) for k in range(6)];M(i,'telur',26,15,4);i.put(el(38,15.4,2.6,1.7),'leaf',3.6,.6);i.put(el(32,41,13,11.6),'white',4.5,.4,True,b);M(i,motif,32,41,8);i.glow(seg(15,24,19,54,1),.5);return i
def gula_(): i=karung('white','gula');return i
def tisu_(w,motif,basah=False):
    i=P()
    if not basah: i.put(poly([(20,24),(18,8),(27,13),(32,4),(38,12),(47,7),(44,24)])-1.5,'white',4.6,.9);i.flat(seg(30,10,28,22,.5),'white',3.1,.8);i.flat(seg(38,13,37,22,.5),'white',3.1,.8)
    i.put(poly([(4,30),(12,20),(60,20),(53,30)]),w,4.5,.3);i.put(poly([(53,30),(60,20),(60,48),(53,59)]),w,2.1,.4);i.put(box(4,30,53,59,1.4),w,3.6,.7);i.put(el(32,25,13,3),'white' if basah else w,2. if not basah else 4.6,.3);M(i,motif,28,44,9);i.glow(seg(6.6,34,6.6,55,.6),.5);return i
def sheet(w): i=P();b=box(10,4,54,60,2.5);i.put(b,w,3.7,.9);i.flat(box(10,4,54,10,0),w,2.4,.8,b+1);e=np.maximum(np.maximum(el(32,35,15.5,19),-el(25.5,31,3.6,2)),np.maximum(-el(38.5,31,3.6,2),-el(32,45,4.6,1.7)));i.put(e,'white',4.5,.7);i.put(el(32,38,1.6,2.4),'white',3.6,.5,False);M(i,'daun',46,52,6);teks(i,17,14,28,'white');i.glow(seg(13,13,13,55,.6),.5);return i
def lipstik_(w): i=P();i.put(poly([(25,30),(25,13),(39,5),(39,30)])-1,w,3.2,1.4,rim=6);i.glow(seg(28,16,28,27,.8),.6);i.put(box(23,26,41,38,1.5),'gold',3.8,1.2);i.put(box(20,36,44,61,2.5),'hitam',2.,1.3,rim=7);garis(i,box(20,42,44,44.4,0),'gold',3.8,.5,box(20,36,44,61,2.5));M(i,'hati',32,52,4.6);i.glow(seg(23.6,40,23.6,57,.7),.5);return i
def parfum_(w,motif): i=P();i.put(box(26,3,38,13,2),'gold',3.7,1.2);i.put(box(28,12,36,20,1),'metal',3.6,1.);b=box(11,19,53,60,7);i.put(b,'white',4.1,1.,rim=6);i.put(np.maximum(box(14,22,50,57,5),-(yy-29)),w,3.9,1.,False,rim=8);i.glow(seg(15,29.6,49,29.6,.5),.7);i.put(box(21,35,43,52,2),'cream',4.6,.4);M(i,motif,32,43,6.6);i.glow(poly([(15,26),(20,24),(18,50),(15,52)]),.45);return i
def jepit_(): i=P();[i.put(rot(lambda s=s:np.minimum(el(32+s*13,25,12,9),poly([(32,25),(32+s*24,13),(32+s*24,37)])),0),'rose',3.6,1.2,rim=7) for s in(-1,1)];i.put(poly([(28,28),(18,50),(26,47),(32,30)]),'rose',3.,.9);i.put(poly([(36,28),(46,50),(38,47),(32,30)]),'rose',3.3,.9);i.put(box(26,18,38,32,4),'rose',4.,1.2);[i.flat(el(x,y,1.2),'white',5,.9) for x,y in((14,22),(20,29),(44,22),(50,28),(16,30),(48,18),(32,25))];i.put(box(12,54,52,59,2),'gold',3.7,1.);return i
def jepit2(): i=P();[(i.put(rot(lambda:box(8,y-3,54,y+3,3),-10,32,y),'gold',3.6,1.),M(i,k,x,y+1,9)) for y,k,x in((18,'vanila',20),(44,'stroberi',22))];return i
# ------- Acehnese cakes
def timphan_(): i=P();[(i.put(rot(lambda:box(10,y-8,54,y+8,7),g,32,y),'leaf',3.1,1.2,rim=7),[i.flat(rot(lambda k=k:seg(14+k*6,y-7,18+k*6,y+7,.4),g,32,y),'leaf',4.3,.6) for k in range(7)],i.put(rot(lambda:box(43,y-6.6,56,y+6.6,4),g,32,y),'lilac',3.1,.9),i.put(rot(lambda:el(54,y,2.6,3.6),g,32,y),'gold',3.8,.8)) for y,g in((20,-9),(43,7))];return i
def bhoi(): i=P();b=np.minimum(el(27,33,20,13.5),poly([(41,33),(60,18),(56,33),(60,48)])-1);i.put(b,'gold',3.3,1.3,rim=8);[i.flat(np.maximum(np.abs(el(x,y,5))-.5,-(xx-x)),'oak',2.7,.9,b+1.5) for x in(22,29,36) for y in(27,34,41)];i.flat(np.abs(el(12,33,10))-.6,'oak',2.4,.9,b+1.5);i.put(el(14,30,1.7),'coklat',1.,.5,False);[i.flat(seg(46,33+k*2.2,57,33+k*6,.5),'oak',2.6,.9) for k in(-1,0,1)];i.put(poly([(20,21),(30,13),(35,22)])-1,'gold',3.1,1.);i.glow(el(22,25,5,1.7),.5);return i
def meuseukat(): i=P();i.put(el(32,49,28,9),'blue',4.1,.8);b=box(9,18,55,49,5);i.put(b,'cream',4.5,.8,rim=7);[i.put(el(32+np.cos(a)*9,31+np.sin(a)*7.4,4.6,3.8),'white',4.6,1.) for a in np.arange(6)*1.047];i.put(el(32,31,3.4),'gold',3.8,.8);[i.put(np.abs(el(x,y,4.4))-.9,'white',4.4,1.) for x in(15,49) for y in(23,40)];[i.put(rot(lambda x=x,g=g:el(x,40,4.4,1.8),g,x,40),'white',4.5,.8) for x,g in((25,30),(39,-30))];i.flat(np.maximum(b,-(yy-44)),'cream',3.2,.6);return i
def keukarah(): i=P();b=poly([(6,50),(20,14),(56,22),(50,54)])-3;i.put(b,'oak',3.1,1.,rim=6);rg=np.random.default_rng(9);[i.flat(seg(x,y,x+rg.uniform(-13,13),y+rg.uniform(-10,10),.7),'gold',rg.uniform(2.2,4.8),1,b+.6) for x,y in rg.uniform((6,12),(58,56),(95,2))];[i.flat(el(x,y,1.3,1.),'coklat',1.6,.9,b+2) for x,y in rg.uniform((10,16),(54,52),(12,2))];return i
def dodol(): i=P();[(i.put(rot(lambda:box(12,y-7,52,y+7,3),g,32,y),'coklat',2.9,1.2,rim=6),i.glow(rot(lambda:seg(17,y-4,42,y-4,.8),g,32,y),.5),[i.put(rot(lambda s=s:poly([(32+s*18,y-6),(32+s*29,y-9),(32+s*26,y),(32+s*29,y+9),(32+s*18,y+6)]),g,32,y),'cream',4.3,.8) for s in(-1,1)]) for y,g in((17,-7),(33,4),(49,-3))];return i
def seupet(): i=P();[(i.put(rot(lambda:poly([(x,y+14),(x-13,y-7),(x-5,y-12),(x+5,y-12),(x+13,y-7)])-2,g,x,y),'gold',3.5,1.,rim=7),[i.flat(rot(lambda k=k:seg(x,y+12,x+k*5,y-11,.5),g,x,y),'oak',2.6,.8) for k in(-2,-1,0,1,2)],i.flat(rot(lambda:np.abs(el(x,y+14,20))-.5,g,x,y),'oak',2.7,.7,rot(lambda:poly([(x,y+14),(x-13,y-7),(x-5,y-12),(x+5,y-12),(x+13,y-7)])-1,g,x,y))) for x,y,g in((21,22,-18),(43,24,16),(31,42,0))];return i
def kerupuk_(): i=P();i.put(box(8,10,56,60,8),'blue',4.6,.5);rg=np.random.default_rng(11)
# the plastic bag of crackers
def kerupukP():
    i=P();b=np.minimum(box(9,16,55,60,8),poly([(24,16),(18,3),(46,3),(40,16)])-1);i.put(b,'blue',4.7,.5);[i.put(np.maximum(el(x,y,8.4,7),-el(x+1,y,2.6,1.8)),r,4.,1.1) for x,y,r in((21,27,'cream'),(38,26,'pink'),(46,38,'cream'),(20,42,'pink'),(33,40,'cream'),(44,52,'pink'),(27,53,'cream'))];i.put(box(22,13,42,17,2),'red',3.2,1.);i.glow(seg(14,24,14,52,1.2),.6);i.glow(seg(50,26,50,40,.6),.4);return i
def piring(isi): i=P();i.put(el(32,44,29,14),'white',4.2,.9,rim=5);i.put(el(32,42,22,9.4),'blue',4.5,.3,False);i.flat(np.abs(el(32,43,26,12))-.6,'blue',2.8,.9);isi(i);return i
def nasi(i): i.put(np.maximum(el(28,34,15,15),yy-46),'white',4.6,.9,rim=8);rg=np.random.default_rng(2);[i.flat(el(rg.uniform(16,40),rg.uniform(22,43),1.3,.7),'white',3.3,.7,np.maximum(el(28,34,13,13),yy-45)) for _ in range(28)];[i.flat(el(x,y,2,.9),'oak',2.6,1) for x,y in((22,26),(30,22),(34,30),(26,33))];i.put(el(46,40,7.6,5.4),'orange',2.9,1.2);i.put(el(18,46,5,3.4),'red',3.2,1.);M(i,'telur',42,47,6)
def goreng(i): [i.put(rot(lambda:box(x-11,y-6,x+11,y+6,5),g,x,y),'gold',2.9,1.4,rim=6) for x,y,g in((22,40,-16),(42,40,14),(32,30,-4))];rg=np.random.default_rng(4);[i.flat(el(rg.uniform(14,50),rg.uniform(26,45),.9),'oak',2.4,.8) for _ in range(30)];M(i,'cabe',50,28,7);M(i,'cabe',14,29,6)
def bakso_(): i=P();i.put(np.maximum(el(32,32,28,29),-(yy-32)),'blue',4.1,1.1,rim=8);i.put(el(32,32,28,9.4),'white',4.5,.6);i.put(el(32,32.6,24,7),'gold',3.2,.6);[i.put(el(x,y,7,6.4),'tan',3.2,1.3,rim=6) for x,y in((21,28),(35,25),(45,30))];[i.flat(el(x,y,1.6,.9),'leaf',3.8,1) for x,y in((14,33),(30,35),(39,35),(27,22),(50,35))];i.put(rot(lambda:el(29,35,7,1.6),8,29,35),'gold',4.4,.5,False);M(i,'hati',32,50,4.6);i.flat(seg(10,44,54,44,.5),'blue',2.5,.0);return i
def piscok(i): [(i.put(rot(lambda:box(x-14,y-5.6,x+14,y+5.6,4.6),g,x,y),'oak',3.4,1.3,rim=6),[i.flat(rot(lambda k=k:seg(x-10+k*6,y-5,x-7+k*6,y+4,1.3),g,x,y),'coklat',1.7,1) for k in range(4)]) for x,y,g in((30,42,-6),(34,30,9))]
def jagungB(): i=P();f=lambda g:rot(g,38);i.put(f(lambda:box(28.6,46,35.4,66,3)),'tan',3.8,.8);i.put(f(lambda:el(32,28,11.6,25)),'gold',3.5,1.2,rim=8);[i.flat(f(lambda a=a,b=b:np.abs(el(32+a*4.6,6+b*4.6,2.1,2.1))-.4),'oak',3.,.7,f(lambda:el(32,28,11,24))+.8) for a in range(-2,3) for b in range(10)];[i.flat(f(lambda x=x,y=y:el(x,y,2.2,1.7)),'coklat',1.9,.8,f(lambda:el(32,28,11,24))+1) for x,y in((27,16),(36,24),(30,33),(37,40),(26,42))];i.put(f(lambda:el(24,46,5,13)),'leaf',3.,1.);i.put(f(lambda:el(40,46,5,13)),'leaf',3.3,1.);return i
def dus(w,motif): return kotak(w,motif)
def plastik(cair): i=P();b=np.minimum(el(32,40,21,21),poly([(26,22),(20,5),(44,5),(38,22)])-1);i.put(b,'white',4.4,.6);i.put(np.maximum(b+1.6,-(yy-25)),cair,3.4,.9,False,rim=9);[i.put(rot(lambda x=x,y=y:box(x-4.4,y-4.4,x+4.4,y+4.4,1.3),g,x,y),'white',4.5,.8,True,b+2.5) for x,y,g in((25,32,15),(38,34,-22),(31,43,40))];i.put(seg(36,44,45,2,1.3),'red',3.4,.6);i.put(box(25,18,39,22,1.6),'pink',3.4,1.);i.glow(seg(16,34,18,50,1.2),.6);return i
def blush_(w): i=P();i.put(el(32,44,24,15),'rose',3.,1.2);i.put(el(32,41,24,15),'gold',3.7,1.);i.put(el(32,41,20,12),w,3.8,.8);M(i,'hati',32,41,7);i.put(rot(lambda:box(28,2,34,26,3),38,32,20),'oak',3.,1.);i.put(rot(lambda:el(31,-1,6,9),38,32,20),'pink',4.2,1.);i.glow(seg(18,36,24,33,.9),.5);return i
# ------- cooked at home, presents, and things from the new shops
def taburi(i,d,pal,n,sd,a=1.5,b=.8,t=(3,4.8)):
    rg=np.random.default_rng(sd);P_=0
    while P_<n:
        x,y=rg.uniform(6,58),rg.uniform(6,58)
        if d[int(y),int(x)]<-1.2: i.flat(rot(lambda:el(x,y,a,b),rg.uniform(0,180),x,y),pal[P_%len(pal)],rg.uniform(*t),1,d);P_+=1
def nasgor_(i): b=np.maximum(el(32,36,20,15),yy-47);i.put(b,'orange',3.6,1.,rim=8);taburi(i,b,('oak','gold','leaf','red','cream'),46,5);i.put(el(33,24,12.6,7.6),'white',4.6,.7);i.put(el(34,23,5,3.8),'gold',3.8,1.);i.put(el(51,40,4,3.4),'leaf',3.4,.8);i.put(el(13,40,4,3.4),'red',3.2,.9)
def dadar_(i): b=np.maximum(el(32,36,23,11.5),-99);i.put(b,'gold',3.7,1.1,rim=8);i.put(np.maximum(el(32,34,21,9),yy-35),'gold',4.3,.7,False);taburi(i,b,('leaf','red','oak'),26,8);i.glow(el(24,30,5,1.2),.5)
def panc_(i):
    for y in(42,37,32,27): i.put(box(12,y-4,52,y+4,4),'oak',3.2,.9);i.put(el(32,y-3.4,19.6,4.6),'gold',3.8,.5,False)
    i.put(np.minimum(el(32,23,13,4.4),seg(44,24,47,37,2.4)),'coklat',2.3,1.1);i.put(box(27,15,37,22,1.6),'cream',4.5,.8);M(i,'stroberi',48,17,5)
def donr():
    i=P();i.put(el(32,47,29,11),'white',4.2,.9)
    for x,y,r in((20,38,'white'),(44,38,'coklat'),(32,24,'pink')):
        b=np.maximum(el(x,y,14,11),-el(x,y-1.5,3.8,2.5));i.put(b,'oak',3.5,1.1,rim=5);h=np.maximum(el(x,y-2.4,12.4,8.6)+np.sin(np.arctan2(yy-y,xx-x)*6)*.9,-el(x,y-1.5,4.6,3.2));i.put(h,r,4. if r!='coklat' else 2.4,.9,False,rim=4)
        taburi(i,h,('gold','blue','red','leaf') if r!='white' else ('white',),9,int(x))
    return i
def cangkir(cair,motif,w='rose'):
    i=P();i.put(el(31,55,27,6.6),w,4.2,.8);i.put(np.maximum(el(50,34,9,9.6),-el(50,34,5,5.6)),w,3.6,.9);b=np.maximum(np.minimum(box(12,24,48,40,3),el(30,38,18,16)),-(yy-22));i.put(b,w,3.7,1.1,rim=7);i.put(el(30,24,18,5.6),'white',4.5,.5);i.put(el(30,24.6,15.4,4.2),cair,3.,.6);M(i,motif,30,39,6.4,b)
    for x in(22,30,38): i.put(np.abs(xx-x-np.sin(yy*.5+x)*1.8)-.8,'white',4.6,.3,False,box(0,5,64,17,0))
    return i
def mirebus(): i=mangkukmi('rose','telur');return i
def pawpaw():
    i=P();i.put(np.minimum(el(20,58,7,3.6),el(44,58,7,3.6)),'orange',3.4,.9);i.put(el(32,45,18.5,15),'gold',3.9,1.1,rim=9);i.put(el(32,49,11,9),'cream',4.5,.5,False);[i.put(rot(lambda s=s:el(32+s*18,44,5,9.6),s*-22,32+s*18,44),'gold',3.5,1.) for s in(-1,1)]
    i.put(el(32,22,17,15.4),'gold',4.1,1.2,rim=8);i.put(np.minimum(seg(32,8,30,3,1.5),seg(33,8,37,4,1.4)),'gold',3.7,.8);[i.put(el(x,21,2.2,2.9),'hitam',.5,.6,False) for x in(24,40)];[i.glow(el(x-.7,19.8,.8),1) for x in(24,40)];i.put(np.minimum(el(32,27,7.4,3.2),el(32,29,5,2.4)),'orange',3.6,1.);i.flat(seg(25.5,27.4,38.5,27.4,.4),'orange',1.6,1);[i.flat(el(x,27,3.2,1.9),'rose',4.2,.6) for x in(18.6,45.4)]
    for q in(-1,1): i.put(poly([(32,38),(32+q*10,33.5),(32+q*10,42.5)])-1,'red',3.4,1.)
    i.put(el(32,38,2.8),'red',4.,1.);return i
def gelangb():
    i=P();i.put(np.abs(el(32,35,23,18))-1.5,'gold',3.8,1.)
    for n,a in enumerate(np.arange(8)*np.pi/4+.2):
        x,y=32+np.cos(a)*23,35+np.sin(a)*18;r=('pink','white','lilac','rose')[n%4];[i.put(el(x+np.cos(q)*3.4,y+np.sin(q)*3.2,2.7),r,4.2,.8) for q in np.arange(5)*1.2566];i.put(el(x,y,1.9),'gold',4.,.6)
    return i
def kado_(w='rose',p='gold'):
    i=P();i.put(box(9,26,55,60,2),w,3.3,.9);taburi(i,box(9,26,55,60,2),('white',),16,3,1.3,1.3,(4.6,5));i.put(box(6,20,58,31,2),w,3.9,.8);i.put(box(28,20,36,60,0),p,3.8,.8,True,box(6,20,58,60,1))
    for s in(-1,1): i.put(np.maximum(rot(lambda:el(32+s*10,13,10.5,6.4),s*20,32+s*10,13),-rot(lambda:el(32+s*11,13,5,2.4),s*20,32+s*11,13)),p,3.9,1.1)
    i.put(el(32,17,4.2,3.8),p,4.2,1.);return i
def kapas():
    i=P();i.put(poly([(28,38),(36,38),(33.4,63),(30.6,63)])-.6,'white',4.3,.6)
    for x,y,r,c in((20,30,11,'pink'),(44,30,11,'pink'),(32,34,12,'pink'),(23,18,11,'lilac'),(42,18,11,'pink'),(32,11,9.5,'lilac'),(32,23,13,'pink')): i.put(el(x,y,r,r*.9),c,4.2,.9,rim=7)
    rg=np.random.default_rng(5);[i.flat(np.abs(el(rg.uniform(16,48),rg.uniform(8,38),rg.uniform(3,7)))-.3,'white',5,.45) for _ in range(20)];return i
def bunga_():
    i=P();i.put(poly([(14,30),(50,30),(38,61),(26,61)])-1.5,'cream',4.1,.9);i.flat(poly([(32,34),(50,30),(38,61)]),'tan',3.9,.35);[i.put(rot(lambda g=g:el(32+g*.5,18,4,12),g,32,34),'leaf',3.1,.9) for g in(-30,30)]
    for x,y,c,r in((20,24,'rose',8),(44,24,'pink',8),(32,26,'white',8.4),(25,13,'pink',7.4),(40,13,'rose',7.4)): i.put(el(x,y,r,r*.92),c,3.6,1.1,rim=5);[i.flat(np.abs(el(x+np.sin(k*2)*1.2,y-.5+np.cos(k*2),r*k/4))-.35,c,2.2 if c!='white' else 3.3,.9) for k in(1,2,3)]
    i.put(box(24,42,40,47,1.5),'rose',3.5,1.);return i
def topi_(): i=P();i.put(el(32,44,29,10),'tan',3.7,1.);i.put(np.maximum(el(32,38,17,24),yy-43),'tan',4.1,1.2,rim=8);i.put(box(15,36,49,43,1),'rose',3.4,.9);[i.flat(np.abs(el(32,44,29-k*4,10-k*1.4))-.3,'oak',3.3,.6) for k in range(1,4)];[i.put(el(46+np.cos(a)*3.6,37+np.sin(a)*3.4,2.7),'white',4.5,.7) for a in np.arange(5)*1.2566];i.put(el(46,37,1.8),'gold',4,.6);return i
def kaos_(w='navy'):
    i=P();b=np.minimum(box(17,12,47,59,2),np.minimum(poly([(19,11),(4,25),(12,34),(24,25)])-1,poly([(45,11),(60,25),(52,34),(40,25)])-1));b=np.maximum(b,-el(32,9,8,7));i.put(b,w,3.,1.,rim=6);i.put(np.maximum(np.abs(el(32,9,9,8))-1,-(yy-10)),w,4.,.6,False);M(i,'hati',32,34,8.5);return i
def ganci(): i=P();i.put(np.abs(el(32,11,9))-1.6,'metal',4.,1.);i.put(seg(32,20,32,27,1.5),'metal',3.6,.8);i.put(el(32,46,14,12.4),'gold',4.,1.2,rim=7);i.put(el(32,33,9.6,8.6),'gold',4.2,1.1);i.put(el(32,36,5,2.2),'orange',3.6,.9);[i.put(el(x,32,1.5,1.9),'hitam',.4,.3,False) for x in(28,36)];i.put(el(44,45,4.4,7),'gold',3.5,.9);return i
def notes_(): i=P();i.put(box(12,7,52,60,3),'rose',3.3,1.);i.put(box(17,7,52,60,3),'pink',3.9,.8);[i.put(seg(9,y,17,y,1.5),'metal',4,.9) for y in range(13,58,7)];i.put(box(24,17,46,31,2),'white',4.6,.5);teks(i,27,21,16,'rose',2);teks(i,27,25,12,'rose',2.4);M(i,'kucing',35,45,9);return i
def pulpen_(): i=P();[(i.put(rot(lambda x=x:box(x-3.6,8,x+3.6,50,2),g),c,3.5,1.2,rim=5),i.put(rot(lambda x=x:poly([(x-3.6,50),(x+3.6,50),(x,61)]),g),'metal',4.,.9),i.put(rot(lambda x=x:box(x-3.8,6,x+3.8,20,2),g),c,2.4,1.),i.put(rot(lambda x=x:box(x+2,9,x+4,26,1),g),'metal',4.4,.6)) for x,g,c in((20,-14,'blue'),(32,0,'rose'),(44,14,'leaf'))];return i
def stiker_(): i=P();i.put(box(8,6,56,60,3),'white',4.5,.6);[M(i,k,x,y,8) for k,x,y in(('kucing',20,19),('hati',43,19),('vanila',20,44),('stroberi',43,44))];i.put(poly([(44,60),(56,48),(56,60)]),'blue',4.3,.8);return i
def sikat_(): i=P();i.put(rot(lambda:box(27,30,37,63,4),38,32,34),'pink',3.6,1.2);b=rot(lambda:box(17,3,47,30,8),38,32,34);i.put(b,'rose',3.6,1.1,rim=7);[i.put(rot(lambda x=x,y=y:el(x,y,1.4),38,32,34),'white',4.7,.6,False) for x in range(22,46,5) for y in range(9,28,5)];return i
def bola_(): i=P();b=el(32,34,23,22);i.put(b,'red',3.5,1.3,rim=9);[i.flat(np.abs(el(32+k*9,34+abs(k)*6-6,17+k,22))-.6,'maroon' if k%2 else 'pink',2.4 if k%2 else 4.2,.9,b+1) for k in(-3,-2,-1,0,1,2,3)];i.put(np.minimum(seg(48,49,58,54,1.2),seg(58,54,61,46,1.2)),'red',3.2,.8);i.glow(el(23,23,4,2.4),.5);return i
def bakpia_():
    i=kotak('maroon','hati','cream',0);i.put(el(28.5,37,14,13),'cream',4.5,.3);[i.put(el(x,y,6.4,5.2),'gold',3.9,1.2) for x,y in((23,35),(35,35),(29,42))];[i.flat(el(x-1,y-1,2.6,1.6),'oak',3.2,.55) for x,y in((23,35),(35,35),(29,42))];return i
def batik_():
    i=P();i.put(box(8,16,56,54,3),'oak',2.6,1.,rim=5);b=box(8,16,56,54,3)+1.6
    for a in range(4):
        for c in range(3):
            x,y=14+a*12,22.5+c*12.4;[i.flat(rot(lambda g=g,x=x,y=y:el(x,y-4,2.1,3.9),g,x,y),'cream',4.1,1,b) for g in(45,135,225,315)];i.flat(el(x,y,1.1),'coklat',1.2,1,b);i.flat(el(x+6,y+6.2,1.),'gold',3.8,1,b)
    i.put(poly([(8,42),(56,36),(56,54),(8,54)])-1,'coklat',2.5,1.,rim=5);[i.flat(rot(lambda x=x:seg(x-5,46,x+5,46,1.1),-45,x,46),'gold',3.7,1,poly([(8,42),(56,36),(56,54),(8,54)])) for x in range(8,62,8)];i.put(box(28,12,36,57,1),'red',3.2,.9);i.put(np.minimum(el(27,33,5,3),el(37,33,5,3)),'red',3.6,1.);i.put(el(32,33,2.4),'red',4,.8);return i
def gudeg_():
    i=P();i.put(el(32,46,28,11),'leaf',2.7,1.1);i.put(np.maximum(el(32,40,27,23),-(yy-36)),'tan',3.4,1.1,rim=8);[i.flat(seg(x,38,x+(32-x)*.3,60,.5),'oak',2.6,.6,np.maximum(el(32,40,26,22),-(yy-37))) for x in range(8,60,6)];i.put(el(32,36,27,10),'tan',4.1,.8);i.put(el(32,35.4,23,7.6),'leaf',3.2,.5,False);i.put(el(23,32,11,7.4),'white',4.5,.9);i.put(el(40,34,12,6),'oak',2.5,1.2);[i.flat(seg(x,31,x+4,37,.7),'coklat',2.2,.8,el(40,34,11.4,5.6)) for x in range(29,51,4)];i.put(el(35,26.6,6.4,5.6),'coklat',3.1,1.3);i.put(el(48,29,4.6,3),'red',3.3,1.);return i
def wedang_(): i=gelas('maroon','jahe',0,None,False,None,'oak');i.put(np.minimum(seg(24,24,40,20,1.3),el(41,20,3)),'oak',3.,.9);return i
def rawon_(): i=P();i.put(np.maximum(el(32,34,28,26),-(yy-34)),'white',4.2,1.1,rim=8);i.put(el(32,34,28,10),'white',4.6,.6);i.put(el(32,34.6,24,7.4),'coklat',1.1,.7);[i.put(el(x,y,5,3.4),'oak',2.5,1.2) for x,y in((22,33),(33,36),(41,31))];[i.flat(seg(x,y,x+5,y-2,.7),'lime',4.3,1) for x,y in((16,36),(27,30),(44,37),(36,29))];i.put(np.maximum(el(50,24,6,7.6),xx-50.6),'white',4.6,.8);i.put(np.maximum(el(50,24,3.2,4),xx-50),'orange',3.8,.7,False);i.flat(box(8,48,56,50.4,0),'blue',3,.9,np.maximum(el(32,34,27,25),-(yy-36)));return i
def charger_():
    i=P();i.put(box(8,8,32,32,4),'white',4.3,.9);[i.put(seg(x,8,x,2,1.6),'metal',3.6,.8) for x in(15,25)];i.flat(poly([(21,13),(15,21),(20,21),(18,28),(26,19),(21,19)]),'gold',3.6,1)
    i.put(np.minimum(np.minimum(seg(20,32,20,46,1.6),np.abs(el(32,46,12,9))-1.6),seg(44,46,44,38,1.6)),'rose',3.6,.8);i.put(box(39,22,49,38,2),'rose',3.9,.9);i.put(box(41,15,47,23,1),'metal',4,.8);return i
def jaket_():
    i=P();b=np.minimum(box(17,12,47,58,4),np.minimum(poly([(18,13),(4,46),(12,50),(24,28)])-1.5,poly([(46,13),(60,46),(52,50),(40,28)])-1.5));i.put(b,'teal',3.,1.1,rim=7);i.put(np.maximum(el(32,13,12,10),-el(32,18,7,8)),'cream',4,.9);i.flat(seg(32,20,32,58,.7),'gold',4,1);[i.put(box(x,40,x+9,42.4,1),'teal',1.8,.6) for x in(20,35)];i.flat(box(17,54,47,58,1),'teal',1.9,.8,b);M(i,'melati',24,30,4.6);return i
def kamera_():
    i=P();i.put(np.abs(el(32,20,26,20))-1.4,'oak',2.8,.8);i.put(box(20,15,40,26,2),'hitam',2.6,1.);i.put(box(6,20,58,54,5),'rose',3.3,1.,rim=6);i.put(box(6,30,58,46,0),'hitam',2.2,.5,False,box(6,20,58,54,5));i.put(el(32,38,14.4),'metal',3.8,1.2);i.put(el(32,38,10.6),'hitam',1.4,.9);i.put(el(32,38,6.4),'blue',2.4,1.2);i.glow(el(29,34.6,2.4),.9);i.put(box(44,23,53,28,1.4),'gold',4.4,.6);i.put(el(14,25,2.6),'red',3.5,.9);return i
def mukena_():
    i=P();i.put(box(9,24,55,56,7),'white',4.5,.8,rim=8);[i.put(rot(lambda g=g,y=y:box(12,y,52,y+1.6,.8),g,32,y),'white',2.6,.3,False,box(9,24,55,56,7)+1) for y,g in((34,1),(44,-1))];i.put(np.maximum(el(32,25,17,13),yy-30),'white',4.6,.9);[M(i,'melati',x,49,5) for x in(20,32,44)];i.put(box(28,22,36,57,1),'lilac',3.8,.7);i.put(np.minimum(el(28,27,5,3),el(36,27,5,3)),'lilac',4.1,.9);return i
def magnet_():
    i=P();i.put(box(7,10,57,54,4),'gold',3.8,1.);b=box(10,13,54,51,2);i.put(b,'blue',4.6,.5,False);i.put(np.maximum(poly([(8,52),(26,24),(44,52)]),b),'lilac',3.,.8,False);i.put(np.maximum(el(32,58,30,12),b),'leaf',3.3,.8,False);i.put(box(30,40,40,50,1),'white',4.5,.7);i.put(box(31.6,27,38.4,41,1),'white',4.6,.7);i.put(poly([(31,28),(39,28),(35,15)]),'gold',3.9,.8);i.flat(box(33.4,42,36.6,49,1),'maroon',2,1);return i
# --- Yogyakarta, the long way round
def jamu_(): i=botol('gold','leaf','jahe','oak');return i
def joss_():
    i=gelas('hitam',None,0,None,False,None,'oak');b=el(33,24,8,5);i.put(b,'hitam',1.6,1.2);i.flat(el(32,23.4,4.6,2.2),'orange',3.6,1,b);i.flat(el(33,23.2,2.2,1),'gold',4.4,1,b)
    for x in(24,32,40): i.put(np.abs(xx-x-np.sin(yy*.5+x)*1.8)-.8,'white',4.6,.3,False,box(0,2,64,15,0))
    return i
def ronde_(): i=P();i.put(np.maximum(el(32,34,26,26),-(yy-34)),'blue',4.1,1.1,rim=8);i.put(el(32,34,26,9),'white',4.6,.6);i.put(el(32,34.6,22,6.6),'gold',2.6,.7);[i.put(el(x,y,4.6,3.8),c,4.,1.2) for x,y,c in((20,32,'pink'),(31,36,'white'),(42,32,'lime'))];[i.flat(el(x,y,1.3,.8),'oak',3.3,1) for x,y in((26,31),(37,31),(25,38),(39,38))];[i.put(np.abs(xx-x-np.sin(yy*.5+x)*1.8)-.8,'white',4.6,.3,False,box(0,8,64,23,0)) for x in(24,32,40)];return i
def pecel_(i): i.put(el(32,40,20,8),'leaf',3.,.9);[i.put(rot(lambda x=x,y=y:el(x,y,8,2.6),g,x,y),c,3.6,1.) for x,y,g,c in((22,38,-20,'leaf'),(40,38,18,'lime'),(30,43,4,'leaf'))];[i.flat(rot(lambda x=x,y=y:seg(x-4,y,x+4,y,.8),g,x,y),'white',4.5,1) for x,y,g in((22,42,20),(28,36,-30),(38,42,-14),(43,36,30))];b=el(32,36,13,5.4);i.put(b,'oak',3.,1.3);[i.flat(el(x,y,1.1,.8),'tan',4.2,1) for x,y in((26,35),(31,38),(36,34),(39,37))];i.put(el(50,30,7,8),'tan',4.1,1.)
def jajan_():
    i=P();i.put(el(32,46,30,13),'leaf',3.,1.);i.flat(seg(4,46,60,46,.6),'lime',3.8,.8);[i.put(box(x-7,y-6,x+7,y+6,2),c,3.8,1.) for x,y,c in((17,36,'pink'),(33,32,'lime'),(48,37,'cream'))];[i.put(box(x-7,y-1,x+7,y+6,1),'white',4.5,.5) for x,y in((17,36),(33,32))];i.put(el(24,48,8,6),'leaf',3.8,1.2);[i.flat(el(x,y,1.1,.6),'white',4.8,1) for x,y in((20,45),(25,44),(28,47),(22,49))];i.put(el(42,49,8,5.6),'oak',3.,1.2);i.flat(el(41,47,3,1.6),'gold',4,.8);return i
def kucnas_(): i=P();i.put(poly([(8,50),(32,8),(56,50),(32,60)])-1,'tan',3.7,1.1,rim=8);i.put(poly([(8,50),(32,8),(32,60)])-.5,'tan',4.2,.9,False);i.flat(seg(32,10,32,59,.6),'oak',3.,.8);b=poly([(18,46),(32,22),(46,46),(32,52)]);i.put(b,'white',4.6,.6);[i.flat(el(x,y,1.8,1.),c,3.3,1,b) for x,y,c in((29,38,'red'),(35,41,'red'),(31,44,'orange'),(36,36,'leaf'),(27,43,'red'))];i.put(rot(lambda:seg(20,30,44,30,1.),-58,32,30),'oak',3.8,.8);return i
def blang_():
    i=P();b=np.maximum(el(32,40,24,26),yy-50);i.put(b,'coklat',2.6,1.1,rim=9);[i.flat(rot(lambda x=x,y=y,g=g:el(x,y-2.6,1.4,2.6),g,x,y),'gold',3.9,1,b+2) for x in(16,26,36,46) for y in(24,34,44) for g in(45,135,225,315)];i.put(np.maximum(poly([(6,52),(8,42),(32,50),(56,42),(58,52),(32,60)])-1,-99),'maroon',2.6,1.);[i.flat(seg(x,46+abs(32-x)*-.18+4,x+4,50+abs(32-x)*-.18+4,.8),'gold',3.8,1) for x in range(10,54,8)];i.put(el(56,38,6,5),'coklat',3.2,1.2);return i
def wayang_():
    i=P();i.put(seg(32,20,32,63,1.5),'oak',3.4,.8);b=np.minimum(np.minimum(poly([(18,50),(26,26),(40,26),(46,50),(32,54)])-1,el(30,19,8,8)),poly([(24,19),(12,23),(25,26)])-.6);i.put(b,'gold',3.3,1.,rim=5);i.put(np.minimum(poly([(26,14),(34,2),(50,6),(40,18)])-1,el(47,9,5)),'maroon',3.1,1.);i.put(seg(40,30,54,42,1.5),'gold',3.4,.8);i.put(seg(54,42,46,54,1.3),'gold',3.4,.8);i.put(seg(24,32,12,42,1.5),'gold',3.4,.8);[i.flat(el(x,y,1.3),'red',3,1,b) for x,y in((29,32),(35,32),(32,38),(27,44),(37,44),(32,48))];i.flat(seg(20,48,45,48,.9),'teal',3.,1,b);i.flat(el(26,19,1.2,.7),'hitam',.6,1);return i
def lurik_():
    i=P();i.put(np.maximum(np.abs(el(32,24,13,18))-1.6,yy-26),'oak',3.,.9);b=box(10,22,54,58,4);i.put(b,'maroon',3.1,1.,rim=6)
    for n,x in enumerate(range(12,54,4)): i.flat(np.abs(xx-x)-(.9 if n%2 else .5),('gold','teal','cream')[n%3],3.9,.9,b+1)
    i.put(box(26,20,38,28,2),'oak',3.4,.9);i.put(el(32,27,1.6),'gold',4.4,.7);return i
def bukut_(): i=P();i.put(box(8,10,54,58,2),'oak',2.6,1.);i.put(box(12,12,56,56,1),'tan',4.3,.6);i.put(box(8,8,52,54,2),'teal',2.8,1.,rim=5);i.put(box(8,8,15,54,1),'oak',2.9,.9);i.put(box(20,15,47,30,1),'cream',4.3,.5);teks(i,23,19,20,'oak',2);teks(i,23,24,14,'oak',2.4);i.put(poly([(33,50),(26,42),(33,34),(40,42)])-.5,'gold',3.8,.9);i.put(el(33,42,2.4),'maroon',3,.8);return i
def kitir_(): i=P();i.put(seg(32,30,36,63,1.6),'oak',3.8,.8);[i.put(rot(lambda:poly([(32,28),(32,4),(48,12)])-1,g,32,28),c,3.7,1.1) for g,c in((0,'rose'),(90,'gold'),(180,'teal'),(270,'lilac'))];i.put(el(32,28,3.6),'white',4.4,.9);return i
def andongm_(): i=P();[i.put(np.abs(el(x,46,9))-1.5,'gold',3.6,.9) for x in(20,42)];[i.put(seg(x-8,46,x+8,46,.7),'oak',3.4,.6) for x in(20,42)];[i.put(seg(x,38,x,54,.7),'oak',3.4,.6) for x in(20,42)];i.put(box(10,30,52,42,3),'maroon',3.1,1.);i.put(box(12,20,26,32,2),'rose',3.7,1.);i.put(np.maximum(el(30,14,25,10),yy-15),'hitam',2.4,1.1);[i.put(seg(x,14,x,31,1),'gold',3.8,.7) for x in(12,48)];i.put(seg(51,38,62,34,1.2),'oak',3.5,.8);i.put(el(54,24,3),'gold',4.4,.9);return i
# --- Sabang, things from the sea
def gurita_(i):
    for n,(y,g) in enumerate(((30,-7),(40,-3),(49,2))):
        rot(lambda y=y:(i.put(seg(4,y,60,y,1.),'oak',3.9,.7),[i.put(el(x,y,5.4,4.6),'maroon' if (k+n)%2 else 'rose',3.,1.3) for k,x in enumerate((14,24,34,44))],[i.flat(np.abs(el(x-.5,y+.5,2.6,2))-.5,'cream',4.3,.9) for x in(14,24,34,44)]),g,32,y)
    i.put(el(51,31,6.4,4.4),'coklat',2.6,1.2);[i.flat(el(x,y,1.1,.7),'tan',4.4,1) for x,y in((49,30),(53,32),(51,33))]
def ikanb_(i):
    i.put(el(32,41,25,9),'leaf',2.8,.9);b=np.minimum(el(28,38,18,8.4),poly([(42,38),(56,29),(53,38),(56,48)])-1);i.put(b,'coklat',3.3,1.4,rim=6);[i.flat(seg(x,31,x-4,45,1.),'hitam',1.2,.8,b+1) for x in(22,29,36)];i.flat(el(28,34,13,2),'orange',3.6,.6,b+1);i.put(el(15,36,2.1),'white',4.4,.5);i.flat(el(15,36,1),'hitam',.4,1);i.put(el(47,50,6,4),'red',3.1,1.1);i.put(el(23,49,4.4,3),'lime',4.,1.)
def udangb_(i):
    i.put(el(32,41,23,8),'red',2.7,.8)
    for x,y,f in((20,36,1),(35,33,1),(44,41,-1),(27,45,-1)): b=np.maximum(np.abs(el(x,y,7.4,6.6))-2.9,-(xx-x)*f-4);i.put(b,'orange',3.6,1.2);[i.flat(seg(x+np.cos(a)*4,y+np.sin(a)*3.6,x+np.cos(a)*10,y+np.sin(a)*9,.5),'red',2.4,.9,b+.6) for a in np.arange(-1.2,1.5,.5)+(0 if f>0 else 3.14)];i.put(poly([(x-3*f,y+5),(x-9*f,y+9),(x-8*f,y+3)])-.8,'red',3.3,1.)
    i.flat(el(33,40,3,1.4),'leaf',3.8,1)
def cumi_(i):
    [i.put(np.abs(el(x,y,6.4,5))-2.2,'gold',3.9,1.3) for x,y in((18,40),(31,44),(44,40),(24,33),(38,32),(31,37))];i.put(el(50,49,6.4,4.6),'white',4.4,.8);i.put(el(50,48.4,4.8,3),'red',3.4,.8);i.put(np.maximum(el(13,49,6,5),xx-14),'gold',4.4,.7)
def kepit_():
    i=piring(lambda i:i.put(el(32,42,22,8),'orange',2.9,.8));[i.put(np.minimum(seg(32+s*12,36,32+s*(24-k*2),30+k*7,1.7),seg(32+s*(24-k*2),30+k*7,32+s*(27-k*2),38+k*6,1.3)),'red',2.9,1.) for s in(-1,1) for k in range(3)];b=el(32,37,15,10.4);i.put(b,'red',3.4,1.4,rim=7);[i.flat(el(x,y,1.6,1.1),'orange',4.4,.8,b) for x,y in((26,33),(32,31.6),(38,33),(29,38),(35,38))]
    for s in(-1,1): i.put(seg(32+s*10,31,32+s*18,21,2.2),'red',3.,1.);i.put(np.maximum(el(32+s*19,16,6,7.4),-poly([(32+s*19,16),(32+s*16,6),(32+s*23,6)])),'red',3.5,1.3);i.put(el(32+s*4,28,1.5,1.8),'hitam',.6,.4)
    return i
def miesab_(): i=P();i.put(np.maximum(el(32,34,28,26),-(yy-34)),'red',3.3,1.1,rim=8);i.put(el(32,34,28,10),'white',4.6,.6);i.put(el(32,34.6,24,7.6),'gold',3.2,.6);[i.flat(np.abs(el(x,35,6+k*2,3+k))-.5,'gold',4.6,.9,el(32,34.6,23,7)) for x in(20,30,41) for k in(0,1)];i.put(el(41,30,8,5.6),'white',4.7,.8);i.put(el(41,29.6,3.6,2.8),'orange',3.9,1.);[i.put(el(x,y,4,2.4),'coklat',3.,1.) for x,y in((20,31),(27,37))];[i.flat(el(x,y,1.5,.8),'leaf',3.6,1) for x,y in((31,31),(24,34),(35,38),(47,37))];[i.put(np.abs(xx-x-np.sin(yy*.5+x)*1.8)-.8,'white',4.6,.3,False,box(0,4,64,20,0)) for x in(22,32)];return i
def rujak_(): 
    i=P();i.put(el(32,46,27,12),'leaf',2.9,1.1);[i.put(rot(lambda x=x,y=y:box(x-7,y-3,x+7,y+3,2),g,x,y),c,3.9,1.1) for x,y,g,c in((20,40,-20,'gold'),(34,37,10,'orange'),(45,42,-30,'lime'),(26,48,14,'pink'),(39,49,-8,'gold'),(30,42,40,'cream'))];i.put(np.maximum(el(32,45,19,8),-(yy-44+2*np.sin(xx*.5))),'coklat',3.,1.2);[i.flat(el(x,y,1.2,.8),'tan',4.5,1) for x,y in((24,48),(31,50),(38,48),(42,50),(28,52))];[i.put(seg(x,38,x+8,10,.8),'oak',4.,.6) for x in(40,46)];return i
def kuekac_():
    i=kotak('teal','hati','cream',0);i.put(el(28.5,37,14,13),'cream',4.5,.3);[(i.put(el(x,y,6.6,5),'tan',3.9,1.2),i.flat(el(x,y-.6,2.6,1.6),'gold',4.2,.9)) for x,y in((23,35),(35,35),(29,42))];return i
def kaosab_():
    i=P();b=np.minimum(box(17,12,47,59,2),np.minimum(poly([(19,11),(4,25),(12,34),(24,25)])-1,poly([(45,11),(60,25),(52,34),(40,25)])-1));b=np.maximum(b,-el(32,9,8,7));i.put(b,'white',4.3,.8,rim=6);i.put(np.maximum(np.abs(el(32,9,9,8))-1,-(yy-10)),'teal',3.2,.6,False);c=el(32,36,11.5);i.flat(c,'orange',4.2,1);i.flat(np.maximum(el(32,36,8),yy-38),'gold',4.6,1,c);i.flat(np.maximum(-(yy-38-1.4*np.sin(xx*.7)),c),'teal',3.3,1);i.flat(np.minimum(seg(38,46,36,32,.9),np.minimum(seg(36,32,30,31,1.),np.minimum(seg(36,32,42,31,1.),seg(36,32,39,27,1.)))),'coklat',2.,1,c);return i
def gelangk_():
    i=P();i.put(np.abs(el(32,34,23,19))-1.5,'oak',3.2,.9)
    for k in range(11): a=k*2*np.pi/11+.3;x,y=32+np.cos(a)*23,34+np.sin(a)*19;c=('white','pink','teal','cream')[k%4];i.put(el(x,y,4.4,3.8),c,4.,1.2);i.flat(seg(x,y-2.4,x,y+2.4,.4),'oak',2.4,.6)
    i.put(el(32,54,7.4,6.4),'pink',4.,1.2);[i.flat(seg(32,59,32+d*3.6,49,.5),'rose',2.6,.8) for d in(-1.4,-.7,0,.7,1.4)];return i
def magsab_():
    i=P();i.put(box(7,10,57,54,4),'teal',3.4,1.);b=box(10,13,54,51,2);i.put(b,'gold',4.4,.5,False);i.flat(np.maximum(el(42,26,7),b),'white',5,1);i.put(np.maximum(-(yy-36-1.2*np.sin(xx*.5)),b),'blue',3.3,.8,False);[i.flat(seg(x,y,x+6,y,.5),'white',4.8,.8,b) for x,y in((14,41),(26,45),(40,40),(44,47))];i.put(poly([(21,38),(25,16),(29,38)]),'white',4.5,.8);i.put(box(17,36,33,42,1),'metal',3.8,.8);i.put(el(25,15,3),'red',3.4,.9);return i
def sertif_():
    i=P();i.put(box(5,10,59,52,2),'gold',3.4,1.);b=box(8,13,56,49,1);i.put(b,'cream',4.5,.5);i.flat(np.abs(box(11,16,53,46,1))-.5,'teal',3.,1,b);i.put(poly([(28,29),(32,17),(36,29)]),'teal',3.2,.8);[i.flat(box(x0,y,x1,y+1.6,0),'oak',2.4,.9,b) for x0,x1,y in((18,46,32),(22,42,36))];i.put(el(46,44,6.4),'red',3.4,1.2);i.put(el(46,44,3.6),'gold',4.2,.9);[i.put(poly([(44+d,49),(48+d,49),(47+d*2,61),(43+d*2,59)])-.4,'red',2.9,.9) for d in(-2,2)];return i
def tiketk_():
    i=P();[rot(lambda c=c:(i.put(np.maximum(box(6,20,58,46,2),-np.minimum(el(44,19.5,3),el(44,46.5,3))),c,4.1,.9),i.flat(np.maximum(np.abs(xx-44)-.5,np.sin(yy*1.6)),'oak',2,.8)),g,32,33) for g,c in((-14,'gold'),(5,'cream'))]
    def f(): i.flat(poly([(12,34),(38,34),(34,40),(16,40)]),'blue',2.8,1);i.flat(box(18,29,32,34,0),'white',4.9,1);i.flat(box(26,24,30,29,0),'red',3,1);[i.flat(box(20+k*4,30.4,22+k*4,32.4,0),'navy',1.6,1) for k in range(3)];i.flat(np.abs(yy-42-np.sin(xx*.9))-.6,'teal',3.2,1,box(9,38,40,45,0));[i.flat(box(47,y,55,y+1.4,0),'oak',2.2,.9) for y in(26,31,36,40)]
    rot(f,5,32,33);return i
def masks_():
    i=P();i.put(np.maximum(np.abs(el(32,26,28,15))-2,-(yy-20)),'hitam',2.4,.8);i.put(np.minimum(seg(54,10,54,42,3.),seg(54,42,42,50,3.)),'orange',3.6,1.2);i.put(el(54,9,3.6,3.4),'red',3.4,1.);b=np.maximum(box(7,18,49,42,9),-el(28,45,6,8));i.put(b,'teal',3.,1.2,rim=5);[i.put(el(x,29,8.6,8),'blue',4.1,1.) for x in(18,38)];[i.glow(rot(lambda x=x:box(x-5,26,x+1,28,1),-30,x,27),.9) for x in(17,37)];i.put(el(28,39,5,5),'teal',2.6,.9);return i
def foto_l():
    i=P();i.put(rot(lambda:box(9,6,53,60,2),5),'white',4.6,.6)
    def f(): b=box(13,10,49,46,1);i.put(b,'blue',2.8,1.,False);i.flat(np.maximum(el(31,48,24,9),b),'pink',3.,1);[i.flat(np.maximum(el(x,y,r,r*1.3),b),c,3.2,1) for x,y,r,c in((18,42,4,'rose'),(42,41,5,'orange'),(33,43,3,'lilac'))];i.flat(el(28,26,8,4.6),'orange',3.6,1,b);i.flat(poly([(21,26),(14,21),(14,31)]),'orange',3.,1,b);i.flat(seg(27,22,27,30,1.2),'white',4.8,1,b);i.flat(el(33,25,1),'hitam',.4,1);[i.flat(np.abs(el(x,y,2))-.4,'white',5,.8,b) for x,y in((40,18),(43,24),(38,13))]
    rot(f,5);return i
# ------- Bromo: warm things
def uap(i,xs=(24,32,40),y1=20): [i.put(np.abs(xx-x-np.sin(yy*.5+x)*1.8)-.8,'white',4.6,.3,False,box(0,4,64,y1,0)) for x in xs];return i
def mug_(cair,w,top=None):
    i=P();i.put(np.maximum(el(51,38,8,9),-el(51,38,4.4,5.2)),w,3.4,.9);b=np.minimum(box(12,24,48,58,5),box(12,22,48,40,2));i.put(b,w,3.5,1.1,rim=7);i.put(el(30,24,18,5),w,4.3,.5);i.put(el(30,24.6,15.4,3.8),cair,2.6,.6)
    if top: i.flat(el(30,24.4,9,2),top,4.5,.9)
    [i.flat(el(x,y,1.,.8),'white',4.8,.9,b) for x,y in((18,34),(26,44),(38,36),(43,50),(20,52),(33,54))];i.glow(seg(17,32,17,52,1),.45);return uap(i,(22,30,38),18)
def aron_(i): i.put(np.maximum(el(26,34,14,13),yy-45),'gold',3.9,.9,rim=7);rg=np.random.default_rng(6);[i.flat(el(rg.uniform(15,38),rg.uniform(23,42),1.2,.7),'cream',4.6,.8,np.maximum(el(26,34,12,11),yy-44)) for _ in range(26)];i.put(el(44,42,8,4.6),'leaf',2.7,1.2);[i.put(rot(lambda x=x,y=y,g=g:el(x,y,6.4,2.1),g,x,y),'oak',3.2,1.) for x,y,g in((43,33,-22),(49,36,12))];i.put(el(17,46,5,3.2),'red',3.2,1.)
def kentang_(i): [i.put(el(x,y,7.4,6),'gold',3.3+.2*(n%2),1.3,rim=5) for n,(x,y) in enumerate(((20,40),(33,42),(45,39),(27,31),(39,30)))];[i.flat(el(x,y,1.2,.8),'leaf',3.,1) for x,y in((18,37),(30,40),(44,36),(28,28),(38,27),(35,44))];i.put(el(51,46,4.4,3.),'red',3.2,1.)
def syal_():
    i=P();i.put(np.maximum(el(32,24,24,15),-el(32,20,13,7)),'maroon',3.3,1.2,rim=7);[i.flat(rot(lambda g=g:seg(32,31,32,40,1.6),g,32,20),'gold',3.8,1,np.maximum(el(32,24,24,15),-el(32,20,13,7))) for g in(-62,-30,0,30,62)]
    for x,y1 in((24,58),(38,52)): b=box(x-6,32,x+6,y1,2);i.put(b,'maroon',3.,1.);[i.flat(box(x-7,y,x+7,y+2.4,0),'gold',3.8,1,b) for y in(y1-9,y1-15)];[i.put(seg(x+k,y1,x+k,y1+4,.8),'gold',3.6,.8,False) for k in(-4,-1,2,5)]
    return i
def kupluk_():
    i=P();i.put(np.maximum(el(32,38,23,27),yy-44),'teal',3.2,1.2,rim=9);[i.flat(np.abs(xx-32-k*6.4*(1-((44-yy)/40)**2*.6))-.5,'teal',1.8,.8,np.maximum(el(32,38,22,26),yy-44)) for k in(-3,-2,-1,0,1,2,3)];b=box(7,40,57,54,4);i.put(b,'cream',4.,1.);[i.flat(box(x,41,x+1,53,0),'oak',3.2,.6,b) for x in range(10,56,4)];i.put(el(32,10,8),'cream',4.4,1.2);[i.flat(el(32+np.cos(a)*5,10+np.sin(a)*5,1.1),'cream',3.2,.9) for a in np.arange(7)*.9];return i
def sarungt_():
    i=P();b=box(10,10,54,56,4);i.put(b,'maroon',2.9,1.,rim=7);[i.flat(box(10,y,54,y+w,0),c,t,.9,b) for y,w,c,t in((18,3,'gold',3.6),(30,2,'cream',4),(40,3,'gold',3.6),(50,1.4,'cream',4))];[i.flat(box(x,10,x+w,56,0),c,t,.55,b) for x,w,c,t in((18,3,'gold',3.6),(30,2,'cream',4),(42,3,'navy',2.))];i.put(box(8,24,56,34,3),'gold',3.7,.8);i.flat(box(8,28,56,29.4,0),'red',3,1);return i
def edel_():
    i=P();rg=np.random.default_rng(3);P_=[(20,18),(33,12),(45,20),(26,28),(39,29),(32,21)];[i.put(seg(32,58,x,y,.9),'leaf',2.6,.8) for x,y in P_];[i.put(rot(lambda x=x:el(x,44,2.4,7),g,x,44),'leaf',3.4,.9) for x,g in((24,-25),(40,25))]
    for x,y in P_: [i.put(el(x+np.cos(a)*4.4,y+np.sin(a)*4,3.2,2.8),'white',4.5,.7) for a in np.arange(6)*1.047];i.put(el(x,y,2.6),'gold',3.6,.8)
    i.put(box(24,46,40,52,2),'rose',3.8,1.);i.put(poly([(24,52),(40,52),(37,61),(27,61)])-.6,'tan',3.8,.9);return i
def jeepm_():
    i=P();i.put(el(32,57,26,4),'tan',4.,.5,False);i.put(box(6,26,58,48,4),'teal',3.2,1.1,rim=6);i.put(poly([(24,27),(28,11),(54,11),(56,27)])-1.5,'cream',4.2,.9);[i.put(box(x0,15,x1,26,1),'blue',4.2,.5) for x0,x1 in((30,40),(43,52))];i.flat(box(6,37,58,39.4,0),'cream',4.4,1,box(6,26,58,48,4));[(i.put(el(x,49,8.6),'hitam',1.6,1.2),i.put(el(x,49,3.8),'metal',4.,.9)) for x in(18,46)];i.put(el(8,33,3,3.4),'gold',4.4,.8);i.put(box(53,26,61,40,3),'hitam',2.,.9);i.glow(seg(12,29,22,29,.8),.6);return i
def magbr_():
    i=P();i.put(box(6,9,58,55,4),'maroon',3.1,1.);b=box(9,12,55,52,2);i.put(b,'orange',4.3,.5,False);i.flat(np.maximum(b,-(yy-20)),'pink',3.9,.9);i.flat(np.maximum(el(44,25,6),b),'gold',5,1)
    i.put(np.maximum(poly([(4,46),(24,18),(44,46)]),b),'lilac',2.6,.9);i.put(np.maximum(poly([(22,48),(32,30),(44,30),(54,48)]),b),'oak',2.8,1.1);i.put(np.maximum(poly([(4,52),(4,40),(15,26),(26,48),(28,54)]),b),'leaf',2.5,1.);i.put(el(38,30,5.4,1.6),'hitam',1.5,.5,False);[i.put(el(x,y,r,r*.8),'white',4.6,.7,False) for x,y,r in((38,26,3.4),(42,22,4),(47,18,4.4))];i.flat(np.maximum(b,-(yy-47)),'cream',4.1,.8);return i
def kaosbr_():
    i=P();b=np.minimum(box(17,12,47,59,2),np.minimum(poly([(19,11),(4,25),(12,34),(24,25)])-1,poly([(45,11),(60,25),(52,34),(40,25)])-1));b=np.maximum(b,-el(32,9,8,7));i.put(b,'navy',2.5,.9,rim=6);c=el(32,35,11.5);i.flat(c,'orange',4,1);i.flat(np.maximum(el(37,31,4),c),'gold',5,1);i.flat(np.maximum(poly([(20,46),(29,29),(40,46)]),c),'oak',2.2,1);i.flat(np.maximum(poly([(28,46),(34,37),(41,37),(48,46)]),c),'coklat',2.8,1);i.flat(box(22,50,42,52,0),'cream',4.3,1,b);return i
def marsh_(): i=P();i.put(rot(lambda:seg(32,18,32,70,1.5),40,32,32),'oak',3.,1.);[(i.put(rot(lambda y=y:box(24,y,40,y+13,4),40,32,32),'white',4.5,1.1,rim=6),i.flat(rot(lambda y=y:el(29,y+6,3.4,5),40,32,32),'tan',3.4,.7)) for y in(4,19)];return i
def fotobr_():
    i=P();i.put(rot(lambda:box(9,6,53,60,2),-5),'white',4.6,.6)
    def f(): b=box(13,10,49,46,1);i.put(b,'orange',4.,1.,False);i.flat(np.maximum(b,yy-20),'lilac',3.6,.8);i.flat(el(31,27,5),'gold',5,1,b);i.flat(np.maximum(poly([(8,48),(22,26),(36,48)]),b),'lilac',2.2,1);i.flat(np.maximum(poly([(26,48),(36,32),(44,32),(56,48)]),b),'oak',2.2,1);[i.flat(np.minimum(el(x,37,3),box(x-3.4,40,x+3.4,47,1)),c,1.6,1,b) for x,c in((28,'navy'),(34,'maroon'))]
    rot(f,-5);return i
A={
# es krim
'eskrim':lambda:cone('cream'),'es_vc':lambda:stik('cream','coklat',None,gigit=True),'es_kc':lambda:stik('coklat',None,'tan'),'es_st':lambda:stik('pink',None,'red',gigit=False,bentuk='kotak'),'es_mg':lambda:stik('orange',strip=(('gold',30,48),)),'es_sm':lambda:stik('red',strip=(('white',36,40),('leaf',40,50)),bentuk='kotak',tabur=None),'es_kh':lambda:stik('lime',None,'leaf'),'es_tl':lambda:stik('ungu','lilac'),'es_pl':lambda:stik('red',strip=(('red',0,15),('gold',15,26),('leaf',26,36),('blue',36,50)),bentuk='kotak'),'es_jr':lambda:stik('orange'),'es_ck':lambda:cone('coklat',None,('tan','gold')),'es_cs':lambda:cone('pink','cream',None,'red'),'es_cm':lambda:cone('lime','leaf',None),'es_cc':lambda:cup('coklat','coklat','gold'),'es_cv':lambda:cup('cream','biskuit','blue',None,'coklat'),'es_cd':lambda:cup('gold','durian','leaf'),'es_mc':lambda:mochi('coklat','coklat'),'es_ms':lambda:mochi('pink','red'),'es_md':lambda:mochi('gold','gold'),'es_sw':lambda:lapis3('cream'),'es_tub':tub,
# minuman
'air':lambda:botol('blue','navy','susu','blue',0,4.2),'air_b':lambda:botol('blue','teal','susu','teal',5,4.2),'teh':lambda:botol('oak','leaf','melati','leaf'),'teh_a':lambda:botol('orange','red','apel','red'),'teh_h':lambda:botol('lime','leaf','daun','white'),'teh_t':lambda:botol('tan','maroon','susu','gold'),'susu':lambda:karton('coklat','coklat'),'susu_s':lambda:karton('pink','stroberi'),'susu_p':lambda:karton('gold','pisang'),'susu_v':lambda:karton('blue','vanila'),'kopi_s':lambda:botol('coklat','cream','kopi','coklat'),'kopi_h':lambda:kaleng('hitam','kopi','gold'),'jus_j':lambda:botol('orange','white','jeruk','orange',2),'jus_b':lambda:botol('pink','white','jambu','leaf',2),'soda_l':lambda:kaleng('lime','lemon'),'soda_s':lambda:kaleng('red','stroberi'),'soda_a':lambda:kaleng('ungu','anggur'),'yog':lambda:botol('pink','pink','stroberi','white',-3,4.2),'iso':lambda:botol('blue','blue','lemon','navy',0,4.4),'kel_k':lambda:karton('teal','kelapa'),'teh_p':lambda:plastik('oak'),'sirup':lambda:plastik('red'),
# camilan
'keripik':lambda:bungkus('gold','kacang','red'),'kr_b':lambda:bungkus('red','cabe','gold'),'kr_r':lambda:bungkus('teal','laut'),'kr_k':lambda:bungkus('orange','keju'),'kr_s':lambda:bungkus('maroon','jahe','gold'),'kr_j':lambda:bungkus('blue','jagung','gold',-5),'pop':lambda:bungkus('rose','jagung','cream'),'coklat':lambda:batang('maroon','susu'),'ck_a':lambda:batang('blue','kacang'),'ck_m':lambda:batang('leaf','daun','lime'),'waf':lambda:batang('red','coklat','tan'),'waf_k':lambda:batang('gold','keju','tan'),'bis':lambda:batang('navy','biskuit','coklat'),'stk':lambda:kotak('red','coklat','gold'),'kct':lambda:bungkus('leaf','kacang','gold',-3),'gummy':lambda:bungkus('lilac','anggur','pink',-3),'permen':lambda:permen('oak','jahe'),'per_m':lambda:permen('teal','mint'),'per_s':lambda:permen('pink','stroberi'),'lol':lolipop,
# mi
'mi':lambda:bungkus('red','telur','gold',4),'mi_s':lambda:bungkus('gold','mangkuk','leaf',4),'mi_k':lambda:bungkus('orange','ayam','red',4),'mi_p':lambda:bungkus('hitam','cabe','red',4),'mi_a':lambda:bungkus('maroon','udang','gold',4),'mi_c':lambda:mangkukmi('red','ayam'),'mi_cs':lambda:mangkukmi('teal','udang'),
# roti & siap makan
'roti':lambda:roti('oak','coklat'),'rt_k':lambda:roti('gold','cream'),'rt_t':tawar,'sdw':sandwich,'don':donat,'oni':onigiri,'sos':sosis,'tlr_r':telur_,
# dapur
'minyak':lambda:botol('gold','red','jagung','red',4,4.),'gula':gula_,'garam':lambda:bungkus('blue','garam','white',-5),'kecap':lambda:botol('hitam','gold','kacang','red'),'sambal':lambda:botol('red','gold','cabe','leaf'),'telur':lambda:telur_(2),'tepung':lambda:karung('blue','gandum'),'tehc':lambda:kotak('leaf','daun'),'kopib':lambda:bungkus('coklat','kopi','gold',-4),'skm':lambda:kaleng('blue','susu','white'),'beras':lambda:karung('leaf','gandum'),
# perawatan
'masker':lambda:sheet('pink'),'msk_a':lambda:sheet('lime'),'tisu':lambda:tisu_('pink','melati'),'tis_b':lambda:tisu_('blue','gelembung',True),'sampo':lambda:pump('lilac','melati','lilac',False),'sabun':lambda:pump('teal','gelembung'),'odol':lambda:tube('blue','mint','blue'),'sunsc':lambda:tube('gold','matahari','orange'),'handc':lambda:tube('pink','hati','gold'),'lipb':lambda:lipstik_('pink'),'mkp':lambda:botol('lime','leaf','daun','gold',-5),'ples':lambda:kotak('tan','hati'),'jepit':jepit_,'jep_b':jepit2,
# kucing
'kuc':lambda:bungkus('orange','kucing','white',3),'kuc_t':lambda:tube('blue','ikan','orange'),
# kosmetik
'lipstik':lambda:lipstik_('maroon'),'lip_r':lambda:lipstik_('rose'),'lip_n':lambda:lipstik_('tan'),'parfum':lambda:parfum_('pink','melati'),'par_v':lambda:parfum_('gold','vanila'),'blush':lambda:blush_('pink'),
# kue
'kerupuk':kerupukP,'timphan':timphan_,'bhoi':bhoi,'meus':meuseukat,'keuk':keukarah,'dodol':dodol,'seupet':seupet,
# mixue
'sundae':lambda:cup('cream','coklat','red',None,'coklat'),'mx_s':lambda:cup('cream','stroberi','pink','pink','red'),'mx_m':lambda:cup('cream','mangga','orange',None,'orange'),'mx_c':lambda:cone('coklat','cream'),'boba':lambda:gelas('tan',None,10,None,True,'cream'),'bb_g':lambda:gelas('tan',None,10,'cream',False,'coklat'),'bb_t':lambda:gelas('ungu','talas',7,None,True,'lilac','lilac'),'lem':lambda:gelas('gold','lemon',0,None,False,None,'leaf'),'tea_p':lambda:gelas('orange','apel',0,None,True,'pink','pink'),'mx_k':lambda:gelas('coklat','kopi',0,'cream',False,'tan','hitam'),
# kantin dan kedai
'gurih':lambda:piring(nasi),'gorengan':lambda:piring(goreng),'timun':lambda:gelas('lime','daun',0,None,False,None,'leaf'),'bakso':bakso_,'esjr':lambda:gelas('orange','jeruk',0,None,False,None,'orange'),'piscok':lambda:piring(piscok),'jagung':jagungB,'sanger':lambda:gelas('tan','kopi',0,'cream',False,'coklat','white'),
# masakan sendiri, kado, toko baru
'nasgor':lambda:piring(nasgor_),'telurd':lambda:piring(dadar_),'panc':lambda:piring(panc_),'don_r':donr,'mi_r':mirebus,'tehm':lambda:cangkir('oak','melati','rose'),'kopit':lambda:cangkir('coklat','kopi','blue'),'kapas':kapas,
'pawpaw':pawpaw,'gelangb':gelangb,'kado':lambda:kado_(),'kado_f':lambda:kado_('navy','gold'),'bunga':bunga_,'topi':topi_,'kaos':lambda:kaos_('navy'),'ganci':ganci,
'vit':lambda:pump('orange','jeruk','white',False),'angin':lambda:botol('leaf','gold','mint','gold'),'madu':lambda:sendok('gold','matahari'),'notes':notes_,'pulpen':pulpen_,'stiker':stiker_,
'bakpia':bakpia_,'batik':batik_,'gudeg':gudeg_,'wedang':wedang_,'rawon':rawon_,'magnet':magnet_,'charger':charger_,'jaket':jaket_,'kamera':kamera_,'mukena':mukena_,
'sikat':sikat_,'bola':bola_,'sampo_k':lambda:pump('blue','kucing','orange',False),
# keliling Yogyakarta
'jamu':jamu_,'joss':joss_,'ronde':ronde_,'pecel':lambda:piring(pecel_),'jajan':jajan_,'kucnas':kucnas_,'blang':blang_,'wayang':wayang_,'lurik':lurik_,'bukut':bukut_,'kitir':kitir_,'andongm':andongm_,
# Sabang
'gurita':lambda:piring(gurita_),'ikanb':lambda:piring(ikanb_),'udangb':lambda:piring(udangb_),'cumi':lambda:piring(cumi_),'kepit':kepit_,'miesab':miesab_,'rujak':rujak_,'kuekac':kuekac_,'kaosab':kaosab_,'gelangk':gelangk_,'magsab':magsab_,'sertif':sertif_,'tiketk':tiketk_,'masks':masks_,'fotol':foto_l,
# Bromo
'kopih':lambda:mug_('coklat','red'),'tehh':lambda:mug_('orange','teal'),'sujah':lambda:mug_('cream','maroon','tan'),'coklath':lambda:mug_('coklat','pink','white'),'aron':lambda:piring(aron_),'kentang':lambda:piring(kentang_),'marsh':marsh_,'syalb':syal_,'kupluk':kupluk_,'sarungt':sarungt_,'edel':edel_,'jeepm':jeepm_,'magbr':magbr_,'kaosbr':kaosbr_,'fotobr':fotobr_,
}
if __name__=='__main__':
    K=list(A);W=16;H=-(-len(K)//W);sh=np.zeros((H*64,W*64,4))
    for n,k in enumerate(K): i=A[k]();sh[n//W*64:n//W*64+64,n%W*64:n%W*64+64]=np.dstack([np.clip(i.c,0,255),i.a*255])
    im=Image.fromarray(sh.round().astype(np.uint8));im.save('../site/art/produk.webp',lossless=True,exact=True);json.dump(K,open('_produk.json','w'));print(len(K),'barang',im.size,len(np.unique(sh[...,:3].reshape(-1,3).round(),axis=0)),'warna')
    bg=Image.new('RGBA',im.size,(246,211,196,255));bg.alpha_composite(im);b2=bg.resize((im.width*2,im.height*2),0);b2.crop((0,0,2048,b2.height//2)).save('out/produk1.png');b2.crop((0,b2.height//2,2048,b2.height)).save('out/produk2.png')
