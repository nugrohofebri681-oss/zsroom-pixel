# airport pieces; exec after _townfn.py (and _shopfn.py) in a module that defines g, W, D, solid
def flat_(rn,d=0.,n=.25): return lambda X,V,lx,lv,w,h,w3=None:(full(X,rn),d+n*(vn(X*.04,V*.05,5)-.5)+.08*((X+V)%2),0)
def terazo(a,b='white',d=-.7,s=72,line='metal'):
    """big polished slabs with a soft streak of reflected light"""
    def f(X,Y,lx,lv,w,h,w3=None):
        i=X//s;j=Y//s;p=X%s;q=Y%s;t=d+(h2(i,j,4)-.5)*.22+.5*(vn(X*.02,Y*.006,12)-.5)+.25*(h2(X//2,Y//2,7)>.93);r=np.where(h2(X//2,Y//2,6)>.985,R(b),R(a));t=t+.45*np.exp(-((np.mod(X+Y*.15,170)-60)/16.)**2)
        t=t-np.where((p==0)|(q==0),.8,0)+np.where((p==1)|(q==1),.25,0);return r,t,0
    return f
def karpetlap(a,b,d=-1.1,s=40):
    def f(X,Y,lx,lv,w,h,w3=None):
        u=np.mod(X+(Y//s%2)*s/2,s)-s/2;v=np.mod(Y,s)-s/2;q=np.abs(u)+np.abs(v);m=(np.abs(np.hypot(u,v)-11)<1.6)|(q<4);t=d+.14*((X+Y)%2)+.3*(vn(X*.04,Y*.05,3)-.5);r=full(X,a);r,t=mix(r,t,m,b,d+.5);return r,t,0
    return f
def layar(x,z,w,h,Y,lines,head='KEBERANGKATAN',hc='yellow',px=8,bg='navy'):
    """flight board: amber rows on a dark screen"""
    g.obj();g.cube(x-2,Y-3,z-2,w+4,4,h+4,('black',.2),('black',.7));g.gr=SGN;g.obj(0);g.front(x,x+w,z,z+h,Y+1.1,lambda X,V,lx,lv,ww,hh,w3=None:(full(X,bg),-.9+.2*((lv//2)%2)+.3*lv/hh,.55),False)
    letter(head,x+w/2,z+h-px*.8,Y+1.4,px+2,hc,6,None,.9)
    for i,(s,c) in enumerate(lines): letter(s,x+w/2,z+h-px*.8-(i+1)*(px+2.2)-2,Y+1.4,px,c,5.8,None,.8)
    g.gr=0
def papanz(x,z,w,h,Y,s,bg='navy',fg='white',px=12,lit=True,edge='metal'):
    g.obj();g.cube(x-w/2-1.5,Y-4,z-1.5,w+3,4,h+3,(edge,.4),(edge,.8));g.obj(0);g.gr=SGN if lit else 0;g.front(x-w/2,x+w/2,z,z+h,Y+.1,lambda X,V,lx,lv,ww,hh,w3=None:(full(X,bg),-.5+.3*lv/hh,.4 if lit else 0),False);letter(s,x,z+h/2,Y+.4,px,fg,6,None,.8 if lit else 0);g.gr=0
def gantungz(x,y,z,w,h,s,bg='navy',fg='yellow',px=10):
    for a in(-w/2+6,w/2-6): g.obj();g.cube(x+a-.7,y-1,z+h,1.4,1.4,WH-z-h+4,('metal',.6))
    papanz(x,z,w,h,y,s,bg,fg,px);solid(x-w/2,x+w/2,y-4,y+1,z+h,z)
def checkin(x,y,rn='white',ac='teal',no='1',name='CHECK-IN',w=74):
    """desk with a screen above, scale belt at the side; walk up from the front"""
    g.obj();g.cube(x-w/2,y,0,w-22,20,31,lambda X,V,lx,lv,ww,h,w3=None:(np.where((lv>h*.42)&(lv<h*.62),R(ac),R(rn)),.15+np.where((lx<2)|(lx>ww-3),-.5,0)+.2*(vn(X*.05,V*.05,3)-.5),0),(rn,.5));g.obj(2);g.cube(x-w/2-2,y-2,31,w-18,23,3,(ac,-.1),(rn,.7))
    g.obj();g.cube(x-w/2+6,y+6,34,19,3,13,('black',.3));g.front(x-w/2+7.5,x-w/2+23.5,35.5,45.5,y+9.1,('screen',-.4,.3));g.obj();g.cube(x+2,y+7,34,9,7,2,('white',.6));letter(no,x-4,20,y+20.3,13,ac,2.6)
    g.obj();g.cube(x+w/2-21,y-14,0,20,37,12,('metal',-.2),lambda X,Y,lx,lv,ww,h,w3=None:(full(X,'black'),.2-np.where(lv%8<1,1,0)+.25*(lv%8==1),0));g.obj();g.cube(x+w/2-4,y+4,12,3,4,24,('metal',.5));g.front(x+w/2-6.5,x+w/2-.5,36,43,y+8.2,('screen',0,.4))
    solid(x-w/2-2,x+w/2,y-14,y+23,34)
def kursi(x,y,n=3,rn='teal',back=True,leg='metal'):
    """row of airport seats"""
    w=n*19;g.obj();g.cube(x-w/2,y+4,11,w,3,3,(leg,.3))
    for a in(-w/2+5,w/2-8): g.obj();g.cube(x+a,y,0,3,14,11,(leg,.1));g.cube(x+a-1,y+11,0,5,5,2,(leg,.4))
    for i in range(n):
        a=x-w/2+i*19
        if back: g.obj();g.sdf((a,a+19,y-5,y+5,16,42),[(box((a+9.5,y-1+0,29),(8.2,1.7,11),1.6),(rn,.1),2)])
        g.obj();g.sdf((a,a+19,y-3,y+17,12,20),[(box((a+9.5,y+7,15.6),(8.4,8,2.4),2),(rn,.4),2)])
    for i in range(n+1): a=x-w/2+i*19;g.obj();g.cube(a-1,y-1,17,2,14,8,('black',.2),(leg,.9))
    solid(x-w/2-1,x+w/2+1,y-4,y+15,17)
def tiang(x,y,rn='white',h=None,r=6,ed='metal',fl=None):
    h=h or WH+4;g.obj();g.sdf((x-r-3,x+r+3,y-r,y+r+1,0,h),[(cyl((x,y,0),r,h,.8,.8),lambda X,V,lx,lv,w,hh,w3:(np.where(w3[2]<9,R(ed),np.where(np.abs(w3[2]-44)<2.4,R(fl or ed),R(rn))),.1,0),1),(cyl((x,y,0),r+1.6,4,1,.8),(ed,.2),1)]);solid(x-r,x+r,y-r,y+r,h)
def antre(xs,y,rn='navy'):
    """queue posts with a belt between them"""
    for i,x in enumerate(xs):
        g.obj();g.sdf((x-5,x+5,y-4,y+5,0,30),[(cyl((x,y,0),4.2,2,.7,.8),('metal',.3),2),(cap((x,y,2),(x,y,27),1.1),('metal',.8),2),(ell((x,y,28),(1.9,1.7,1.9)),('metal',1),2)]);solid(x-3,x+3,y-2,y+3,28)
        if i: a=xs[i-1];g.obj();g.paint(a,x,y-27,y-20,lambda X,V:(np.abs(V-(y-25.5)-2.2*(1-((X-(a+x)/2)/((x-a)/2))**2))<1.5,rn,3.6),y+.4);solid(a,x,y-1,y+2,26)
def xray(x,y):
    """luggage scanner and the walk-through arch"""
    g.obj();g.cube(x-58,y-10,0,116,22,15,('metal',-.2),lambda X,Y,lx,lv,w,h,w3=None:(full(X,'black'),.3-np.where(lx%7<1,.9,0),0));g.obj();g.cube(x-24,y-16,0,48,34,50,('white',.1),('white',.5));g.front(x-22,x+22,30,46,y+18.1,('teal',-.2),False);letter('X-RAY',x,38,y+18.4,11,'white',6);g.front(x-16,x+16,14,27,y+18.1,('black',-.4),False)
    for i in range(8): g.front(x-15.5+i*4,x-12.5+i*4,14,27,y+18.4,('navy',.3-.2*(i%2)),False)
    g.obj();g.cube(x+32,y-20,15,20,5,26,('black',.3));g.front(x+34,x+50,24,38,y-14.9,lambda X,V,lx,lv,w,h,w3=None:(np.where(np.hypot(lx-w*.5,(lv-h*.45)*1.3)<9,R('orange'),np.where(vn(X*.15,V*.2,3)>.6,R('leaf'),R('blue'))),.6,.5),False);solid(x-58,x+58,y-16,y+18,16)
    a=x+92
    for s in(-15,15): g.obj();g.cube(a+s-3,y-6,0,6,12,66,('white',.2),('white',.5));g.front(a+s-1,a+s+1,8,58,y+6.1,('leaf' if s<0 else 'blue',1,.4),False)
    g.obj();g.cube(a-18,y-6,66,36,12,11,('navy',0),('navy',.6));letter('METAL',a,71.5,y+6.3,8,'white',6);[solid(a+s-3,a+s+3,y-6,y+6,70) for s in(-15,15)];solid(a-18,a+18,y-6,y+6,77,66)
def koper_(x,y,rn,h=26,w=17,z=0,st='gold'):
    g.obj();g.sdf((x-w/2-2,x+w/2+2,y-6,y+6,z,z+h+12),[(box((x,y,z+2+h/2),(w/2,4.6,h/2),2.6),lambda X,V,lx,lv,ww,hh,w3:(full(w3[0],rn),.2-np.where(np.mod(w3[0]-x+50,4.4)<.8,.9,0),0),2),(cap((x-3.4,y-2,z+h),(x-3.4,y-2,z+h+9),.7),('metal',.7),2),(cap((x+3.4,y-2,z+h),(x+3.4,y-2,z+h+9),.7),('metal',.7),2),(cap((x-3.8,y-2,z+h+9.4),(x+3.8,y-2,z+h+9.4),1.1),('black',.3),2)]+[(ell((x+s*(w/2-3),y+2,z+1.6),(1.8,1.6,1.7)),'black',1) for s in(-1,1)]);g.obj(3);g.front(x-2,x+4,z+h*.5,z+h*.5+5,y+4.8,(st,.5),False);solid(x-w/2,x+w/2,y-4,y+5,z+h)
def belt(x,y,w=300,h=66,loads=(),no='1',rn='white'):
    """baggage carousel: a flattened oval with plates, hole in the middle"""
    a,b=w/2,h/2;ri=b*.46;L_=a-b
    def dd(X,V): u=np.maximum(np.abs(X-x)-L_,0);return np.hypot(u,V-y)
    z=14
    def sis(X,V): u=np.maximum(np.abs(X-x)-L_,0);e=np.sqrt(np.clip(b*b-u*u,0,1e9));return (np.abs(X-x)<a)&(V>y+e-z-1)&(V<y+e),rn,3.1-.9*np.abs(X-x)/a-np.where(np.abs(np.mod(X,40))<.6,.6,0)
    g.obj();g.paint(x-a-1,x+a+1,y-z,y+b+1,sis,y+b,n=(0,1,0))
    k=g.K;X,Y=np.meshgrid(np.arange(int((x-a)*k),int((x+a)*k))/k,np.arange(int((y-b)*k),int((y+b)*k))/k);d=dd(X,Y);rim=(d>b-2)|(np.abs(d-ri)<1.2);hub=d<=ri-1
    r=np.where(hub,R(rn),np.where(rim,R('metal'),R('black')));t=np.where(hub,4.4-.5*(Y-y+b)/h,np.where(rim,5.,2.7-np.where(np.mod(np.where(np.abs(X-x)<L_,X,np.arctan2(Y-y,np.abs(X-x)-L_)*14),11)<1,1.1,0)+.5*(np.mod(X+Y,23)<2)));m=d<b
    g.obj();g.put((X*k).astype(int)[m],((Y-z)*k).astype(int)[m],z,(0,.1,1),r[m],t[m])
    g.obj();g.cube(x-36,y-4,z,72,8,36,('navy',-.1),('navy',.6));g.gr=SGN;letter('BAGASI '+no,x,z+27,y+4.3,13,'yellow',6,None,.9);g.gr=0
    for i,(u,s,c) in enumerate(loads): koper_(x+u,y+s*(b-9),c,16+(i*5)%8,18+(i*7)%7,z,('gold','white','pink')[i%3])
    solid(x-a,x+a,y-b,y+b,z+6)
def troli(x,y,rn='teal',n=1):
    for i in range(n): a=x+i*9;g.obj();g.sdf((a-16,a+18,y-9,y+10,0,40),[(box((a,y,8),(13,7,1),.8),('metal',.5),2),(cap((a-12,y-6,8),(a-15,y-6,34),1),('metal',.8),2),(cap((a-12,y+6,8),(a-15,y+6,34),1),('metal',.8),2),(cap((a-15,y-7,34),(a-15,y+7,34),1.6),(rn,.3),2),(box((a-9,y,16),(.8,6,7),.6),('metal',.3),1)]+[(ell((a+u,y+v,2.6),(2.4,1.4,2.4)),'black',1) for u in(-10,10) for v in(-6,6)]);
    solid(x-15,x+12+n*9,y-7,y+7,12)
def palmpot(x,y,sd=1,h=40,rn='white'):
    pot(x,y,0,8,11,rn,'band');g.obj(3);rs_=np.random.RandomState(sd)
    for i in range(13): g.leaf(x+rs_.uniform(-2,2),y-10,-pi/2+rs_.uniform(-1.15,1.15),h*rs_.uniform(.7,1.05),3.1,'leaf',3.1+rs_.uniform(-.7,.9),y+2+i*.02,rs_.uniform(.5,1.1)*(1 if rs_.rand()>.5 else -1),True,1,6)
    solid(x-7,x+7,y-5,y+5,h*.7)
def tong(x,y,c=('leaf','yellow','maroon')):
    for i,a in enumerate(c): g.obj();g.cube(x-15+i*10.5,y-5,0,9.5,10,20,(a,0),(a,.5));g.front(x-13+i*10.5,x-8+i*10.5,14,17,y+5.1,('black',0),False)
    solid(x-16,x+17,y-5,y+5,20)
# ---------------------------------------------------------------- aircraft, side view, nose to the right (flip=-1 to the left)
def pesawat(x,y,kind='atr',z=0,s=1.,flip=1,base='white',ac='maroon',tail='maroon',nm='',door=True,sh=True,gear=True):
    """side view at scale s; x is the middle of the body, y the ground line under the belly"""
    J=kind=='jet';L_=(150 if J else 122)*s;r=(17.5 if J else 14.5)*s;cz=z+(33 if J else 26)*s;f=flip
    if sh: g.obj(0);g.paint(x-L_*1.05,x+L_*1.05,y-9*s,y+9*s,lambda X,V:(np.hypot((X-x)/(L_*1.02),(V-y)/(8*s))<1,'ink',1.3),y-60,n=(0,0,1))
    # far wing and tailplane
    U=lambda u:x+f*u*s
    if J: g.obj();g.paint(min(U(-58),U(10))-4,max(U(-58),U(10))+4,y-cz-26*s,y-cz,lambda X,V:((lambda u,v:(v>0)&(v<22)&(u<8-v*2.2)&(u>-26-v*1.35))(f*(X-x)/s,-(V-y+cz)/s),base,3.0-.03*(-(V-y+cz)/s)),y-2)
    def body_(X,V):
        u=f*(X-x)/L_;v=(V-(y-cz))/r
        nose=np.clip((u-.72)/.28,0,1);ta=np.clip((-u-.42)/.58,0,1);hw=np.sqrt(np.clip(1-nose**2.3,0,1))*(1-.86*ta**1.25);c=-.62*ta**1.4+.16*nose**2
        q=(v-c)/np.maximum(hw,.02);m=(np.abs(q)<1)&(u<1)&(u>-1);nz=np.sqrt(np.clip(1-q*q,0,1))
        strip=(v>-.02+.0*u)&(v<.20);low=q>.62;w0=.34*(ta>0)*0
        rr=np.where(strip,R(ac),np.where(low,R('metal'),R(base)))
        sweep=(u<-.52)&(v<(.9+u*1.0)*1.4-.1);rr=np.where(sweep,R(tail),rr)
        t=3.9-q*1.15+.35*nz-.9*(q>.8)+.55*(np.abs(q+.52)<.10)-.25*(np.abs(np.mod(u*L_/s,24))<.5)
        # cockpit
        ck=(u>.80)&(u<.915)&(v>-.60+(u-.80)*2.4)&(v<-.22);rr=np.where(ck,R('navy'),rr);t=np.where(ck,2.6+1.4*(np.mod((X-x)*f/s,5)<1.2),t)
        # windows
        p=8.6 if J else 9.4;uu=f*(X-x)/s;wi=(np.abs(np.mod(uu,p)-p/2)<1.55)&(np.abs(v+.30)<.155)&(u<.66)&(u>-.56)&(~(np.abs(uu-(.60*L_/s if J else -.5*L_/s))<6));rr=np.where(wi,R('navy'),rr);t=np.where(wi,2.5+1.1*(v<-.32),t)
        return m,rr,t,0,(0*X,nz*.8+.1,-q*.8)
    g.obj();g.paint(x-L_-2,x+L_+2,y-cz-r*1.7,y-cz+r*1.3,body_,y)
    # fin
    def fin(X,V): u=f*(X-x)/s;v=-(V-(y-cz))/s;H=62 if J else 58;l0=L_/s;top_=v/H;return (v>r/s*.55)&(v<H)&(u>-l0*.99-top_*6)&(u<-l0*(.66 if J else .70)-top_*(l0*.19)),np.where((v>H*.44)&(v<H*.62),R(base),R(tail)),3.9+.5*(u+l0)/20-.5*(np.abs(u+l0*.99+top_*6-6)<.5)
    g.obj();g.paint(x-L_-14*s,x+L_+14*s,y-cz-64*s,y-cz,fin,y-.5)
    if J: g.obj();g.paint(min(U(-150),U(-118))-8,max(U(-150),U(-118))+8,y-cz-20*s,y-cz+2*s,lambda X,V:((lambda u,v:(np.abs(v-9-(-u-120)*.12)<2.3)&(u<-116)&(u>-150))(f*(X-x)/s,-(V-y+cz)/s),base,4.6-.1*(V-y+cz)),y+1)
    else: g.obj();g.paint(min(U(-136),U(-102))-4,max(U(-136),U(-102))+4,y-cz-64*s,y-cz-50*s,lambda X,V:((lambda u,v:(np.abs(v-58)<2.4)&(u<-106)&(u>-134))(f*(X-x)/s,-(V-y+cz)/s),base,4.9-.4*(-(V-y+cz)/s-58)),y+1)
    if J:  # near wing swept toward the viewer, engine under it
        g.obj();g.sdf((min(U(-4),U(36))-2,max(U(-4),U(36))+2,y+6*s,y+30*s,cz-21*s,cz+4*s),[(smin(2,cap((U(0),y+18*s,cz-9*s),(U(26),y+18*s,cz-9*s),8.4*s,9.6*s),cap((U(26),y+18*s,cz-9*s),(U(29),y+18*s,cz-9*s),9.4*s)),lambda X,V,lx,lv,w,h,w3:(np.where(f*(w3[0]-x)/s>27,R('metal'),np.where(f*(w3[0]-x)/s>20,R(ac),R(base))),.1,0),1.5)])
        g.paint(U(33)-7*s,U(33)+7*s,y+18*s-cz+15*s-9*s,y+18*s-cz+15*s+9*s,lambda X,V:(np.hypot((X-U(33))/(3.2*s),(V-y-3*s+cz)/(7.6*s))<1,'black',2.6),y+29*s) if 0 else None
        g.obj();g.paint(min(U(-64),U(34)),max(U(-64),U(34)),y-cz+1*s,y-cz+34*s,lambda X,V:((lambda u,v:(v>1)&(v<31)&(u<32-v*2.35)&(u>-14-v*1.5))(f*(X-x)/s,(V-y+cz)/s),base,4.5-.045*((V-y+cz)/s)-.7*((V-y+cz)/s>28.5)-.5*(np.abs(f*(X-x)/s+10+(V-y+cz)/s*1.7)<.7)),y+20*s,n=(0,.3,.95))
    else:  # high wing with nacelle and propeller
        g.obj();g.paint(min(U(-16),U(20)),max(U(-16),U(20)),y-cz-19*s,y-cz-9*s,lambda X,V:((np.abs(-(V-y+cz)/s-14.6)<2.6-.05*np.abs(f*(X-x)/s-4)),base,4.9-.3*(-(V-y+cz)/s-14)),y+2)
        g.obj();g.sdf((min(U(-20),U(34))-1,max(U(-20),U(34))+1,y+4*s,y+24*s,cz-2*s,cz+22*s),[(smin(3,cap((U(-14),y+14*s,cz+8*s),(U(10),y+14*s,cz+8*s),3.4*s,6.4*s),cap((U(10),y+14*s,cz+8*s),(U(24),y+14*s,cz+8.6*s),6.6*s,4.4*s)),lambda X,V,lx,lv,w,h,w3:(np.where(f*(w3[0]-x)/s>21,R(ac),R(base)),.2,0),2),(ell((U(29),y+14*s,cz+8.8*s),(3.4*s,2.8*s,2.8*s)),('metal',.4),2)])
        def sayap(X,V):
            a=f*(X-x)/s;v=(V-y+cz)/s+15.5;q=v/36;l=-12+q*6;r_=13-q*5;return (v>0)&(q<1)&(a>l)&(a<r_),np.where(q>.9,R(ac),R(base)),4.6-.5*q-.7*(a>r_-1.6)-.5*(np.abs(a-l-5)<.45)-.4*(np.abs(np.mod(v,12)-6)<.35)*(a<l+5)+.5*(a<l+1)
        g.obj();g.paint(min(U(-16),U(18)),max(U(-16),U(18)),y-cz-17*s,y-cz+22*s,sayap,y+21*s,n=(0,.3,.95))
        for a in(0,pi/3,2*pi/3): g.obj(3);g.line((U(30)-np.sin(a)*1.5*s*f,y+14*s-cz-8.8*s-np.cos(a)*17*s),(U(30)+np.sin(a)*1.5*s*f,y+14*s-cz-8.8*s+np.cos(a)*17*s),1.9*s,'black',3.2,y+25*s)
    # wheels
    for u,rr_ in(((.66*L_/s),3.6),((-6 if J else -3),4.8)) if gear else ():
        g.obj();g.cube(U(u)-1.1*s,y-1,z+3*s,2.2*s,2.4,cz-z-r*.75-3*s,('metal',.4))
        for e in(-3.4,3.4): g.obj();g.sdf((U(u+e)-6*s,U(u+e)+6*s,y-3,y+7,z,z+11*s),[(torus((U(u+e),y+2,z+rr_*s),(rr_-1.5)*s,1.6*s,1),'black',1),(ell((U(u+e),y+2.6,z+rr_*s),(1.8*s,1.4*s,1.8*s)),('metal',.6),2)])
    if door: a=U(.60*L_/s if J else -.5*L_/s);g.obj(2);g.front(a-4*s,a+4*s,cz-6.5*s,cz+8*s,y+r*.3,(base,.25));g.front(a-1.2*s,a+1.2*s,cz+2*s,cz+5*s,y+r*.3+.1,('navy',-.3),False)
    if nm: letter(nm,x+f*(.30 if J else .52)*L_,cz+r*(.62 if J else .66),y+r*.5,(10 if J else 8)*s,tail,3.2)
    if sh: solid(x-L_*.98,x+L_*.98,y-10*s,y+8*s,cz+r)
def tanggapesawat(x,y,h,rn='white',f=1):
    """rolling stairs climbing toward -f"""
    n=int(h/4);g.obj()
    for i in range(n): a=x+f*(n-i)*4.2;g.cube(min(a,a-f*4.2),y-8,0 if i%3==0 else max(0,i*4-3),4.4,16,4*(i+1)-(0 if i%3==0 else max(0,i*4-3)),('metal',.1-.1*(i%2)),('metal',.8))
    for s in(-8,8): g.line((x+f*(n+.5)*4.2,y+s-16),(x,y+s-h-17),1.6,rn,5,y+s+.5);[g.line((x+f*(n-i)*4.2,y+s-4*i-4),(x+f*(n-i)*4.2,y+s-4*i-17),.9,rn,4.4,y+s+.4) for i in range(0,n+1,3)]
    solid(min(x,x+f*(n+1)*4.2),max(x,x+f*(n+1)*4.2),y-9,y+9,h)
def mobil_(x,y,rn='white',flip=1,kind='mpv',s=1.):
    f=flip
    def cm(X,V,lx,lv,w,h,w3): a,b,c,n=w3;a=f*(a-x);r=np.where(c<9*s,R('black'),R(rn));t=.25-np.where((np.abs(a-4*s)<.5)|(np.abs(a+24*s)<.5),1.3,0)*(c>10*s)-np.where(np.abs(c-20*s)<.4,.7,0);return r,t,0
    P=lambda u,v,z:(x+f*u*s,y+v*s,z*s);hi=42 if kind=='mpv' else 38;wb=('black',.1)
    wl=[(torus(P(u,11,9.6),7*s,2.5*s,1),'black',1) for u in(-35,36)]+[(ell(P(u,12,9.6),(5*s,1.8*s,5*s)),('metal',.6),2) for u in(-35,36)]
    g.obj();g.sdf((x-66*s,x+66*s,y-17*s,y+17*s,0,50*s),[(smin(5*s,box(P(0,0,18),(58*s,13.5*s,9.5*s),6*s),box(P(-10,0,33),((40 if kind=='mpv' else 32)*s,11.8*s,10*s),7*s)),cm,2),(box(P(58,0,11),(2.4*s,12*s,2.4*s),1.2*s),('black',.3),1.5),(box(P(-58,0,11),(2.4*s,12*s,2.4*s),1.2*s),('black',.3),1.5),(ell(P(55,8,20.5),(3.4*s,3.8*s,2.6*s)),('glow',.3),2),(ell(P(-56,8,23),(2*s,3.4*s,4*s)),('maroon',.6),2.5),(box(P(8,13.6,23.5),(3*s,.7*s,.9*s),.4*s),('metal',.7),2),(box(P(-20,13.6,23.5),(3*s,.7*s,.9*s),.4*s),('metal',.7),2)]+wl,110)
    for a,b,sl,sr in((-46,-28,0,0),(-25,2,0,0),(5,20,0,9)):
        g.obj();x0,x1=(x+a*s,x+b*s) if f>0 else (x-b*s,x-a*s);l_,r_=(sl,sr) if f>0 else (sr,sl);Y=y+12.9*s;z0,z1=27*s,39.5*s
        g.paint(x0-10*s,x1+10*s,Y-z1,Y-z0,lambda X,V:((X>x0-l_*s*(V-Y+z1)/(z1-z0))&(X<x1+r_*s*(V-Y+z1)/(z1-z0)),'navy',2.9+1.4*((Y-V-z0)/(z1-z0))+1.2*(np.abs(np.mod(X+(Y-V)*.8,26)-9)<2.4)),Y,n=(0,.9,.2))
    solid(x-60*s,x+60*s,y-12*s,y+14*s,40*s)
def awanlangit(): g.gr=GLASS;g.obj(0);g.paint(-20,W+20,-OY,-70,lambda X,V:(V<-50,'blue',4.,0,(0,1,0)),-60);g.gr=9
