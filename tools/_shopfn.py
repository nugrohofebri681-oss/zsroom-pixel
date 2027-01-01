# shared pieces for shop interiors; exec after _townfn.py
OB='/usr/share/fonts/truetype/freefont/FreeSansBoldOblique.ttf'
def steamer(x,y,z,n=3,r=11,h=8,open_=False):
    for i in range(n):
        g.obj();g.sdf((x-r-1,x+r+1,y-r,y+r,z+i*h,z+i*h+h+4),[(cyl((x,y,z+i*h),r,h-.6,.8,.8),lambda X,V,lx,lv,w,hh,w3:(np.where(np.mod(w3[2]-z,h)<1.6,R('walnut'),R('oak')),.5+.5*S(w3[0]*1.5)*S(w3[2]*1.9)+np.where(np.mod(w3[2]-z,h)<1.6,.6,0),0),1.5)]+([(ell((x,y,z+i*h+h-.6),(r-.6,(r-.6)*.8,2.6)),lambda X,V,lx,lv,w,hh,w3:(np.where(np.hypot(w3[0]-x,(w3[1]-y)/.8)>r*.78,R('walnut'),R('gold')),.2+.6*S(w3[0]*1.4+w3[1]*1.4)*S(w3[0]*1.4-w3[1]*1.4),0),1.5)] if i==n-1 else []))
def stove(x,y,w,h=34,n=2,fire=True):
    g.obj();g.cube(x,y,0,w,22,h,('metal',-.5),('black',.4));g.front(x+3,x+w-3,5,h-10,y+22.1,('black',-.2));g.front(x+5,x+w-5,h-14,h-12.5,y+22.3,('metal',1.2),False)
    for i in range(n*2): g.obj(3);g.ball(x+6+i*(w-12)/(n*2-1),y+22-h+4,1.4,'orange' if i%2 else 'metal',4.6,y+23)
    for i in range(n): cx=x+w*(i+.5)/n;g.obj(2);g.sdf((cx-10,cx+10,y+2,y+20,h,h+4),[(torus((cx,y+11,h+1.2),7.2,1.1,2,(1,.8,1)),'black',1)])
def cabinet(x,y,w,h,rn='metal',d=-.3,n=2,top='metal',td=.5):
    g.obj();g.cube(x,y,0,w,20,h,(rn,d),(top,td))
    for i in range(n): a=x+2+i*(w-4)/n;b=a+(w-4)/n-2;g.front(a,b,4,h-4,y+20.1,(rn,d+.2));g.front(b-3 if i%2==0 else a+2,b-2 if i%2==0 else a+3,h*.45,h*.72,y+20.4,('metal',1.5),False)
def chair(x,y,rn='orange',leg='black',f=1):
    """square stool with a low back on the f side: f=1 back at the right, -1 at the left"""
    for a in(-6,5): g.obj();g.cube(x+a,y-6,0,1.6,1.6,13,(leg,.4));g.cube(x+a,y+5,0,1.6,1.6,13,(leg,.4))
    g.obj();g.cube(x-8,y-7,13,16,14,3.4,(rn,-.1),(rn,.5));bx=x+(6 if f>0 else -8);g.obj();g.cube(bx,y-7,16,2.4,14,15,(rn,-.3),(rn,.5));solid(x-8,x+8,y-7,y+7,16.5)
def diner(x,y,w=52,d=30,rn='oak',ed='walnut',stuff=None):
    g.obj();g.cube(x-9,y-4,0,18,9,2,('black',.3));g.cube(x-2,y-1,2,4,4,20,('black',.5));g.obj();g.cube(x-w/2,y-d/2,22,w,d,3.2,(ed,.2),wood(rn,'x',.5));solid(x-w/2,x+w/2,y-d/2,y+d/2,26)
    if stuff: stuff(x,y,25.4)
def jarsticks(x,y,z):
    g.obj();g.sdf((x-5,x+6,y-4,y+4,z,z+15),[(cyl((x,y,z),2.8,6.4,.6,.8),('black',.4),1.5)]+[(cap((x+a*.6,y,z+5),(x+a*1.5,y+b,z+13),.45),('oak',.8),2) for a,b in((-1.6,.5),(-.6,-.5),(.4,.6),(1.5,0))])
def boxfood(x,y,z,cols=('orange','gold','orange','cream')):
    g.obj();g.cube(x-9,y-6,z,18,12,4,('black',.5),('black',1));g.obj(3)
    for i in range(3):
        for j in range(2): g.ball(x-5.4+i*5.4,y-2.6+j*5-z-4.6,2.5,cols[(i+j*2)%len(cols)],4.3,y-2+j*5,sq=1.15)
def plate(x,y,z,rn='white'): g.obj();g.sdf((x-8,x+8,y-6,y+6,z,z+3),[(cyl((x,y,z),6.6,1.3,.5,.75),(rn,.4),1)])
def lanternh(x,y,z,rn='orange',s=1.,top=None):
    g.line((x,y-z-8*s),(x,y-(top or z+26)),.7,'black',3,y);g.obj();g.sdf((x-9*s,x+9*s,y-7*s,y+7*s,z-10*s,z+10*s),[(ell((x,y,z),(7.6*s,6.4*s,8.2*s)),lambda X,V,lx,lv,w,h,w3:(np.where(np.abs(w3[2]-z)>6.6*s,R('black'),R(rn)),.9+.6*S(np.arctan2(w3[1]-y,w3[0]-x)*9),np.where(np.abs(w3[2]-z)>6.6*s,0,.8)),1.5)]);g.line((x,y-z+8*s),(x,y-z+17*s),1.,rn,4.5,y+6)
def board(x0,x1,z0,z1,Y=1.6,rn='black',ed='orange',d=-.5): g.obj();g.front(x0,x1,z0,z1,Y,(ed,-.1));g.obj(0);g.front(x0+1.5,x1-1.5,z0+1.5,z1-1.5,Y+.1,(rn,d),False)
def kopitiam_mat(x0,x1,y0,y1,rn,ed,txt=None,tc='white'):
    tx=text(txt,11)>0 if txt else None
    def f(X,Y,lx,lv,w,h,w3=None):
        e=np.minimum(np.minimum(lx,w-1-lx),np.minimum(lv,h-1-lv));r=np.where((e<4)|((e>7)&(e<9)),R(ed),R(rn));t=-.9+.35*((lx+lv)%2)+.3*((lx//2)%2)
        if tx is not None: hh,ww=tx.shape;a=lx-(w-ww)//2;b=lv-(h-hh)//2;q=(a>=0)&(b>=0)&(a<ww)&(b<hh);q=q&tx[np.clip(b,0,hh-1),np.clip(a,0,ww-1)];r=np.where(q,R(tc),r);t=np.where(q,.3,t)
        return r,t,0
    g.obj(0);g.top(x0,x1,y0,y1,.6,f,False)
def frontwall(a,b,rn,ed): g.obj();g.cube(0,D-2,0,a,4,3,(rn,0),(ed,.3));g.cube(b,D-2,0,W-b,4,3,(rn,0),(ed,.3))
def till(x,y,z,rn='black'):
    g.obj();g.cube(x-12,y-7,z,24,14,5,(rn,.5),(rn,.9));g.sdf((x-15,x+15,y-9,y+5,z+4,z+27),[(box((x,y-3,z+17),(12,1.8,8),1.3),(rn,.7),2),(cap((x,y-3,z+5),(x,y-3,z+10),1.6),rn,1)])
    g.front(x-10.4,x+10.4,z+10.5,z+23.5,y-.8,lambda X,V,lx,lv,w,h,w3=None:(np.where(lv>h-6,R('orange'),np.where((lx%14<11)&(lv%9<7),R('blue'),R('navy'))),np.where(lv>h-6,.3,np.where((lx%14<11)&(lv%9<7),.9,-.6)),.4),False)
def plantpot(x,y,rn='terra',pat='band',sd=1,r=10,z=0): pot(x,y,z,r,r*1.3,rn,pat);bush(x,y,z+r*1.3,17,r*3.3,4.8,'leaf',1.1,sd,3.4,.8);solid(x-r*.9,x+r*.9,y-7,y+6,z+r*3)
