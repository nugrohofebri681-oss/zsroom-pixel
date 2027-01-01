# sea, sand and beach things; exec after _townfn in a module that defines g,W,D,F and HZ (screen height of the horizon)
SEA=6
def pasir(rn='sand',d=-1.15):
    def f(X,Y,lx,lv,w,h,w3=None):
        x=X/K;y=Y/K;q=vn(x*.012,y*.02,71);t=d+1.1*(q-.5)+.5*(vn(x*.07,y*.1,72)-.5)+.34*S(y*.9+5*vn(x*.03,y*.03,73))*(vn(x*.02,y*.03,74)>.52)+.34*(h2(X,Y,75)-.5);n=h2(X,Y,76)
        t=t+np.where(n>.985,1.1,np.where(n<.02,-1.1,0));c=vn(x*.5,y*.6,77);t=t-np.where(c>.9,.7,0);return full(X,rn),t,0
    return f
def laut(x0,x1,ya,yb,dist,rn='sand',foam=0):
    """water plus the strip of sand it washes over; em holds the distance to the waterline: .5 on the line, square-root steps, 26 units up the sand, 130 out to sea"""
    def f(X,Y,lx,lv,w,h,w3=None):
        x=X/K;y=Y/K;d=dist(x,y);r0,t0,_=pasir(rn,-1.5)(X,Y,lx,lv,w,h);u=-d
        t=np.interp(u,[0,10,34,80,190],[-.35,-1.1,-1.9,-2.9,-3.9])+.5*(vn(x*.03,y*.09,61)-.5)+.25*(vn(x*.2,y*.5,62)-.5);p=np.clip((vn(x*.016+.9*vn(x*.05,y*.1,66),y*.04,63)-.5)*5,0,1)*np.clip((u-14)/14,0,1)*np.clip((90-u)/30,0,1);t=t-.7*p
        return np.where(d<-10,R('laut'),r0),np.where(d<-10,t,t0),np.clip(np.where(d<0,.5-.5*np.sqrt(np.clip(-d,0,130)/130),.5+.5*np.sqrt(np.clip(d,0,26)/26)),.004,1)
    g.gr=SEA;g.obj(0);g.top(x0,x1,ya,yb,0,f,False);g.gr=0;m=(g.sp==SEA)&(g.em>.94);g.sp[m]=0;g.em[m]=0
def langit(): g.gr=GLASS;g.obj(0);g.paint(-20,W+20,-OY,HZ,lambda X,V:(V<HZ,'blue',4.,0,(0,1,0)),-60);g.gr=0
def tanjung(x0,x1,h,rn,t,Y,sd):
    g.gr=9;g.obj(0);g.paint(x0,x1,HZ-h*1.6,HZ+2,lambda X,V:(-V+HZ<h*np.clip((X-x0)/60,0,1)*np.clip((x1-X)/90,0,1)*(.55+.7*vn(X*.012,0*X,sd)+.12*vn(X*.1,0*X,sd+1)),rn,t+.5*(vn(X*.1,V*.2,sd+2)-.5),0,(0,.8,.6)),Y);g.gr=0
def kapal(x,v,s=1.,c='navy'):
    g.gr=9;g.obj(3);g.paint(x-24*s,x+24*s,v-15*s,v+1,lambda X,V:(((V>v-4*s)&(np.abs(X-x)<20*s+(v-V)*.8))|((V>v-9*s)&(V<=v-4*s)&(X>x+6*s)&(X<x+15*s))|((V>v-13*s)&(np.abs(X-x-11*s)<1.2*s))|((V>v-6.5*s)&(V<=v-4*s)&(X>x-16*s)&(X<x+3*s)),np.where(V>v-4*s,R(c),np.where(X>x+5*s,R('white'),R('terra'))),2.4),-56);g.gr=0
def layar(x,v,c,s=1.):
    """small sailing boat out on the water"""
    g.obj(3);g.paint(x-13*s,x+13*s,v-26*s,v+1,lambda X,V:(((V>v-4*s)&(np.abs(X-x)<9*s+(v-V)*.9))|((V<v-5*s)&(X>x+.6)&(X-x<(V-v+25*s)*.5))|((V<v-7*s)&(X<x-.6)&(x-X<(V-v+23*s)*.32))|((np.abs(X-x)<.6)&(V<v-3*s)),np.where(V>v-4*s,R('walnut'),np.where(X>x,R('white'),R(c))),3.4+.4*S(V)),-50)
def cemara(x,y,h,sd=0,w=34):
    """casuarina: a thin trunk under long hanging needles"""
    rs=np.random.RandomState(sd);g.obj(3);lean=rs.uniform(-7,7);n=22;P=[(x+lean*(i/n)**1.6+1.4*S(i*.8+sd),y-h*i/n) for i in range(n+1)]
    for i,(a,b) in enumerate(zip(P[:-1],P[1:])): g.line(a,b,6.2-4.6*i/n+1.8*(i==0),'walnut',2.7+(i%3)*.4,y)
    for lay in range(3):
        for i in range(190):
            k=rs.uniform(.26,1.02);j=min(n,int(k*n));cx,cy=P[j];r=w*(1.06-k)**.62*rs.uniform(.15,1.)*(1.1-.22*lay);s=rs.choice([-1,1]);a=rs.uniform(-.5,.35);px=cx+s*r*np.cos(a);py=y-h*min(k,1.)+r*.22+rs.uniform(-3,3)
            g.leaf(px,py,pi/2+s*rs.uniform(-.75,.15),rs.uniform(9,17),1.0,('sage','leaf','leaf')[(i+lay)%3],1.7+lay*.75+rs.uniform(-.4,.6)+.5*(s<0),y+.2+lay*.3,s*rs.uniform(-.3,.4),False)
    solid(x-2,x+2,y-2,y+2,h*.4);blob(x+lean*.6,y,w*.95,w*.5,h*.98,h*.3,sd,.42)
def rumbia(x0,x1,ez,eY,rz,rY,hip=26,rn='oak',sd=0):
    """palm-thatch roof, ragged at the eaves"""
    va,vb=eY-ez,rY-rz;ex=x1-x0
    def f(X,V):
        u=np.clip((va-V)/(va-vb),0,1);rg=2.6*h2(np.floor(X*1.3),0*X,sd);l=x0+hip*u;r=x1-hip*u;m=(X>l)&(X<r)&(V>vb)&(V<va+rg);row=np.mod(V-vb+1.4*h2(np.floor(X*.9),np.floor((V-vb)/8),sd+2),8)
        t=3.0+.9*(h2(np.floor(X*2),np.floor((V-vb)/8),sd+3)-.5)+.45*S(X*2.2+.4*S(V*.3))-np.where(row>6.7,1.3,0)+np.where(row<1.2,.6,0)+.5*u-1.4*(V>va-1);rr=np.where(vn(X*.06,V*.1,sd+5)>.66,R('walnut'),R(rn));return m,rr,np.where(rr==R('walnut'),t+.9,t)
    g.obj();zf=lambda v:0
    for k in range(int(va-vb)+5):
        v=vb+k;u=min(1,max(0,(va-v)/(va-vb)));g.paint(x0-1,x1+1,v,v+1,f,rY+(eY-rY)*(1-u),n=(0,.55,.83))
    g.obj();g.line((x0+hip,vb),(x1-hip,vb),3.4,'walnut',3.6,rY+2)
def anyam(rn='oak',d=0.):
    def f(X,V,lx,lv,w,h,w3=None): a=((X//5)+(V//5))%2;return full(X,rn),d+np.where(a==0,.5*S((X%5)*.9),-.5+.4*S((V%5)*.9))-np.where((X%5==0)|(V%5==0),.6,0),0
    return f
def payungp(x,y,ca,cb,h=62,r=32):
    g.obj();g.line((x,y),(x+3,y-h),2,'white',3.8,y)
    def f(X,V): u=(X-x-3)/r;k=np.sqrt(np.clip(1-u*u,0,1));top=y-h-11*k;bot=y-h+6*k-1.5*np.abs(S(u*pi*2.5));m=(np.abs(u)<1)&(V>top)&(V<bot);i=np.floor((np.arcsin(np.clip(u,-1,1))/pi+.5)*8).astype(int);return m,np.where(i%2==0,R(ca),R(cb)),3.5-.9*u+.5*(y-h-V)/8-.3*((np.arcsin(np.clip(u,-1,1))/pi*8+4)%1<.08)
    g.obj();g.paint(x-r,x+r+6,y-h-14,y-h+9,f,y+4,n=(0,.5,.85));g.ball(x+3,y-h-12,1.5,'gold',4.6,y+5);solid(x-1,x+5,y-1,y+1,h);blob(x+3,y,r,r*.5,h+8,h-4,int(x),0.)
def tikar(x,y,w,d,ca,cb): g.obj(3);g.top(x-w/2,x+w/2,y-d/2,y+d/2,.3,lambda X,Y,lx,lv,ww,h,w3=None:(np.where((lx//9+(lv//9))%2==0,R(ca),np.where(lx//9%4==1,R(cb),R('cream'))),-1.1+.3*S(lx*1.6)-np.where((lx<3)|(lx>ww-4),.8,0),0),True)
def ban(x,y,c,z=0,r=11): g.obj();g.sdf((x-r-4,x+r+4,y-r,y+r,z,z+9),[(torus((x,y,z+4),r,3.6,2,(1,1.35,1)) if 0 else torus((x,y,z+4),r,3.6,2),lambda X,V,lx,lv,w,h,w3:(np.where((np.floor((np.arctan2(w3[1]-y,w3[0]-x)/pi+1)*4)%2)==0,R(c),R('white')),.3,0),2)])
def karang(x,y,r,h,sd=0,rn='metal'):
    g.obj();g.sdf((x-r-3,x+r+3,y-r*.8,y+r*.8,-2,h+4),[(disp(ell((x,y,h*.25),(r,r*.7,h*.78)),lambda P:2.6*(vn(P[0]*.16+sd,P[2]*.18+P[1]*.1,sd)-.5)+.9*(vn(P[0]*.5,P[2]*.5,sd+1)-.5),.7),lambda X,V,lx,lv,w,hh,w3:(np.where(vn(w3[0]*.15,w3[2]*.3,sd+4)>.70-.14*(w3[2]<5),R('leaf'),R(rn)),-1.3+1.2*(vn(w3[0]*.3,w3[2]*.3,sd+3)-.5),0),.6)],60,.8);solid(x-r*.9,x+r*.9,y-r*.55,y+r*.55,h)
def perahu(x,y,ca,cb,nm,L_=132,fl=1,kayu=True):
    """painted fishing boat, hauled up on logs"""
    for a in((-40,34) if kayu else ()): g.obj();g.sdf((x+a-5,x+a+5,y-10,y+12,0,8),[(cap((x+a,y-9,3.4),(x+a,y+11,3.4),3.2),('walnut',.2),1)])
    def top(u): return 23+15*np.clip((u-.35)/.65,0,1)**1.8+9*np.clip((-u-.5)/.5,0,1)**1.6
    def f(X,V):
        u=(X-x)/(L_/2)*fl;z=y+10-V;tp=top(u);bt=(5 if kayu else 9)+15*np.abs(u)**4.5;m=(np.abs(u)<1)&(z<tp)&(z>bt);k=(z-bt)/(tp-bt+1e-6);r=np.where(k>.80,R(cb),np.where(k>.66,R('white'),np.where(k<.22,R('maroon'),R(ca))));t=3.5+.5*S(z*2.1)*.5-1.1*(1-k)**2-.5*np.abs(u)**3+.3*(vn(X*.1,V*.5,3)-.5)
        e=np.hypot((u-.74)*11,(k-.50)*3.4);r=np.where(e<1,R('white'),r);r=np.where(e<.5,R('ink'),r);t=np.where(e<1,4.4,t);return m,r,t
    g.obj();g.front(x-L_*.40,x+L_*.40,18,25,y-8,('walnut',-1.2));g.top(x-L_*.42,x+L_*.42,y-9,y+9,17,wood('oak','x',-.6));g.obj();g.paint(x-L_/2,x+L_/2,y-36,y+8,f,y+10,n=(0,.95,.25))
    for a in(-.44,-.05,.3): g.obj();g.cube(x+a*L_*.5-3,y-9,22,7,18,2,wood('oak','z',.4))
    g.obj();g.line((x-6*fl,y-20),(x-6*fl,y-96),2.4,'oak',3.6,y);g.line((x-6*fl,y-94),(x+44*fl,y-38),.6,'ink',2,y);g.line((x-6*fl,y-94),(x-48*fl,y-36),.6,'ink',2,y)
    for i in range(6): q=i/6+.1;xx,vv=x-6*fl+50*fl*q,y-94+56*q;g.obj(3);g.paint(xx-4,xx+4,vv,vv+7,lambda X,V:(np.abs(X-xx)<3.2*(1-(V-vv)/7),('maroon','gold','teal')[i%3],3.8),y+1)
    letter(nm,x+8*fl,15.4,y+10.4,10,'white',5.6,'ink');solid(x-L_*.48,x+L_*.48,y-9,y+10,24)
def papanpijak(x0,x1,y0,y1,z):
    g.obj();g.top(x0,x1,y0,y1,z,lambda X,Y,lx,lv,w,h,w3=None:(full(X,'oak'),-.9+.8*(h2(Y//9,0*X,5)-.5)+.5*S(lx*.35+4*vn(lx*.05,Y*.2,6))*.6-np.where(Y%9==0,1.9,0)+np.where(Y%9==1,.5,0)-np.where(((lx==4)|(lx==w-5))&(Y%9==4),1.6,0),0),False)
def jembatan(x0,x1,y0,y1,z=9,ry=None):
    papanpijak(x0,x1,y0,y1,z);g.obj();g.front(x0,x1,0,z,y1,wood('walnut','x',-.3))
    for x in(x0-1,x1+1):
        ys=np.arange(y0,y1+1,17)
        for v in ys: g.obj();g.cube(x-1.6,v-1.6,-4 if v<y1-3 else 0,3.2,3.2,z+27,wood('walnut','z',.2),('oak',.3))
        g.obj();g.cube(x-1,y0,z+20,2,y1-y0,2.4,('oak',.0),('oak',.1))
def bintangl(x,y,c='orange',r=5): g.obj(3);g.paint(x-r,x+r,y-r*.7,y+r*.7,lambda X,V:((lambda a,q:q<r*(.42+.55*np.abs(np.cos(a*2.5))**3))(np.arctan2((V-y)/.7,X-x)+pi/2,np.hypot(X-x,(V-y)/.7)),c,3.7+.3*S(X*3)),y+2,n=(0,.3,.95))
def kerangk(x,y,c='pink'): g.obj(3);g.paint(x-3,x+3,y-2.4,y+1.6,lambda X,V:(np.hypot((X-x)/2.8,(V-y)/2.)<1,c,3.9+.6*S((X-x)*3.2)),y+2)
def air(dist,x0,x1,ya=-60,yb=None,lim=-2.,boleh=lambda x,y:False,st=20):
    """walls over the water, as column strips"""
    o=[];yb=yb or D
    for x in range(int(x0),int(x1),st):
        ys=np.arange(ya,yb,2.);w=np.array([all(dist(np.array([float(q)]),np.array([v]))[0]<lim for q in(x+2,x+st-2)) and not boleh(x+st/2,v) for v in ys]);a=None
        for v,k in zip(list(ys)+[yb],list(w)+[False]):
            if k and a is None: a=v
            if not k and a is not None: o.append([x,int(a),x+st,int(v)]);a=None
    return o
def titi(x0,x1,y0,y1):
    """wooden footbridge running left to right above the water"""
    g.obj()
    for x in np.arange(x0+6,x1,34): g.cube(x-2,y1-5,-22,4,4,22,wood('walnut','z',-.5))
    g.obj();g.top(x0,x1,y0,y1,.4,lambda X,Y,lx,lv,w,h,w3=None:(full(X,'oak'),-.7+.9*(h2(X//11,0*X,5)-.5)+.45*S(lv*.3+3*vn(X*.2,lv*.05,6))-np.where(X%11==0,2.,0)+np.where(X%11==1,.5,0)-np.where(((lv==5)|(lv==h-6))&(X%11==5),1.6,0),0),False);g.front(x0,x1,-8,.4,y1,wood('walnut','x',-.1))
    for v in(y0+1,y1-1):
        for x in np.arange(x0+6,x1,34): g.obj();g.cube(x-1.6,v-1.6,0,3.2,3.2,24,wood('walnut','z',.3),('oak',.6))
        g.obj();g.cube(x0+4,v-1,20,x1-x0-8,2,2.2,('oak',.3),('oak',.6));g.line((x0+6,v-11),(x1-6,v-11),1.,'cream',4,v+.6)
    solid(x0+4,x1-4,y0-1,y0+2,20);solid(x0+4,x1-4,y1-2,y1+1,20)
