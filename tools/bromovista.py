"""The Tengger caldera as one real terrain, seen from wherever the two of them stand.
Heights and distances follow the real mountain (km, origin = Bromo's crater, x east, y north), a little taller than life.
python3 bromovista.py [name ...] -> site/art/v_<name>.webp (+_g): strips stacked far to near; _g blue = how deep a pixel lies under the fog line"""
import sys,numpy as np
from PIL import Image
from core import *
import core
ramp('vulkan','1e1a22','40383e','6c5e5e','9c8c84','d0c0b0')
ramp('abu','2a2832','54505a','85808a','b8b2b6','e8e4e2')
ramp('savana','20381e','44682c','7a9c42','b2c65c','e4e49a')
ramp('kering','42341e','7c6230','b0904a','d8bc78','f4e4aa')
ramp('biru','283050','4a587e','7888ac','aab6ce','dce2ec')
VE=1.55;pi=np.pi
def fbm(x,y,s,o=5,g=.5):
    a=1.;t=0*x;n=0
    for i in range(o): t=t+a*(vn(x,y,s+i*7)-.5)*2;n+=a;a*=g;x=x*2.03+11.7;y=y*2.03+5.3
    return t/n
def rid(x,y,s,o=4):
    a=1.;t=0*x;n=0
    for i in range(o): t=t+a*(1-np.abs(vn(x,y,s+i*7)*2-1));n+=a;a*=.5;x=x*2.03+3.1;y=y*2.03+8.3
    return t/n
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def kerucut(x,y,cx,cy,H,r,n,sd,p=1.,dalam=.10,puncak=.0):
    """gullied cone: n ribs fanning down the flanks"""
    dx,dy=x-cx,y-cy;d=np.hypot(dx,dy);a=np.arctan2(dy,dx);d=d*(1+.10*fbm(np.cos(a)*1.7+sd,np.sin(a)*1.7,sd,3));u=np.clip(1-d/r,0,1);f=np.where(u>1-puncak,1,u/(1-puncak))**p
    w=a*n/(2*pi)+1.1*fbm(dx*3.2/r,dy*3.2/r,sd+2,3)+.5*np.sin(a*5+sd);v=np.abs(np.mod(w,1)*2-1);k=np.clip(u*5,0,1)*np.clip((1.02-u)*2.2,0,1);return H*f-H*dalam*(1-v)**1.3*k-H*dalam*.45*np.abs(np.mod(w*3,1)*2-1)*k*(u<.75)
def tinggi(x,y):
    """metres/1000 above the sand sea"""
    xc,yc=.35,-1.05;dx,dy=x-xc,y-yc;a=np.arctan2(dy,dx);R0=4.35+.34*np.sin(2*a+.6)+.22*np.sin(3*a+1.1)+.3*fbm(np.cos(a)*2.1,np.sin(a)*2.1,41,4);d=np.hypot(dx,dy)
    deg=lambda c,w:np.exp(-(np.mod(a-c+pi,2*pi)-pi)**2/(2*w*w))
    rim=.40+.30*deg(1.86,.40)-.22*deg(1.12,.24)-.06*deg(-1.7,.6)+.08*deg(pi,.5)+.05*fbm(x*1.5,y*1.5,44,4)
    g=np.abs(np.mod(a*17+2.6*fbm(x*1.1,y*1.1,45,4),1)*2-1);g2=np.abs(np.mod(a*53+2.6*fbm(x*2.1,y*2.1,46,4),1)*2-1)
    e=(d-R0)+.20*(1-g)*ss(-.6,.1,d-R0)+.05*(1-g2)+.05*fbm(x*5,y*5,48,4);cl=ss(-.62,.10,e)**1.25
    luar=np.where(e>.1,-(e-.1)*.085+.10*rid(x*.8,y*.8,47,5)-.05,0)
    h=rim*cl+luar
    # the south-eastern floor and wall: soft green pleats, the "Teletubbies" side
    hi=np.exp(-((x-1.75)/1.15)**2-((y+2.35)/.8)**2);h=h+hi*(.10*(1+np.sin(x*9+2*fbm(x*1.3,y*1.3,51,3))*np.sin(y*8+1.3))+.03)*(1-cl)
    flo=.006*fbm(x*3,y*3,52,5)*(1-cl)
    bt=kerucut(x,y,-.62,.66,.40,.80,31,3,1.02,.13,.10)
    ab=np.arctan2(y,x);dk=np.hypot(x,y)*(1+.05*np.sin(ab*2+.5)+.03*fbm(np.cos(ab)*3,np.sin(ab)*3,60,3));rr=.36
    bib=.285*(1+.13*np.sin(ab*2+2.2)+.05*fbm(np.cos(ab)*4,np.sin(ab)*4,62,3));luarb=bib*np.clip(1-(dk-rr)/1.02,0,1)**1.35;gb=np.abs(np.mod(ab*18/(2*pi)*2+1.5*fbm(x*3,y*3,61,4),1)*2-1);luarb=luarb-.034*(1-gb)**1.4*np.clip((dk-rr)*5,0,1)*np.clip((1.35-dk)*3,0,1)
    br=np.where(dk<rr,bib-.25*ss(rr,rr*.30,dk),luarb)
    wd=kerucut(x,y,-1.42,-.72,.47,1.25,24,5,.95,.11,.0)+0;ks=kerucut(x,y,-.55,-1.20,.40,1.05,22,7,.95,.11,.0);sg=kerucut(x,y,.62,-1.30,.25,.85,20,8,1.05,.12,.06);wt=kerucut(x,y,-1.9,.35,.24,.7,18,9,1.1,.12,.1)
    L_=np.stack([bt,br,wd,ks,sg,wt]);m=L_.max(0);mk=np.where(m>.004,L_.argmax(0)+1,0);h=h+flo+np.maximum(m,0)*(1-cl)
    return h,cl,dk,mk,e
def jauh(x,y):
    """everything beyond the southern rim: Jambangan's ridges, then Semeru"""
    h=.42*rid(x*.28,y*.28,71,6)+.10*fbm(x*.9,y*.9,72,4)-.12;h=h*ss(-7.2,-9.5,y)
    jb=kerucut(x,y,-1.2,-13.6,.86,4.2,20,74,1.05,.10,.0);sm=kerucut(x,y,-2.0,-18.6,2.02,7.6,27,75,1.42,.07,.016);return np.maximum(h,0)+np.maximum(jb,0)*.8+np.maximum(sm,0)
_G={}
def peta(nm):
    if nm in _G: return _G[nm]
    import os;f='out/_vista_%s.npz'%nm
    if os.path.exists(f) and '--ulang' not in sys.argv: z=np.load(f);_G[nm]={k:z[k] for k in z.files};return _G[nm]
    x0,x1,y0,y1,res=dict(dekat=(-7.,7.6,-8.,7.4,.0080),jauh=(-15.,12.,-28.,-6.,.022))[nm];X,Y=np.meshgrid(np.arange(x0,x1,res),np.arange(y0,y1,res))
    if nm=='dekat': h,cl,dk,db,e=tinggi(X,Y)
    else: h=jauh(X,Y);cl=dk=db=e=0*h
    def bl(a,r):
        for ax in(0,1):
            c=np.cumsum(np.pad(a,[(r+1,r) if i==ax else (0,0) for i in(0,1)],mode='edge'),ax);a=(np.take(c,np.arange(2*r+1,c.shape[ax]),ax)-np.take(c,np.arange(0,c.shape[ax]-2*r-1),ax))/(2*r+1)
        return a
    gy,gx=np.gradient(h*VE,res);cv=(bl(h,5)-h)*40+(bl(h,16)-h)*16;G_=dict(h=h.astype('f4'),gx=gx.astype('f4'),gy=gy.astype('f4'),cv=cv.astype('f4'),cl=np.asarray(cl,'f4'),dk=np.asarray(dk,'f4'),db=np.asarray(db,'f4'),e=np.asarray(e,'f4'),B=np.array([x0,x1,y0,y1,res]));np.savez(f,**G_);_G[nm]=G_;return G_
def ambil(G_,k,x,y):
    x0,x1,y0,y1,r=G_['B'];a=G_[k];u=np.clip((x-x0)/r,0,a.shape[1]-1.01);v=np.clip((y-y0)/r,0,a.shape[0]-1.01);i=u.astype(int);j=v.astype(int);f=u-i;g_=v-j
    return (a[j,i]*(1-f)+a[j,i+1]*f)*(1-g_)+(a[j+1,i]*(1-f)+a[j+1,i+1]*f)*g_
def tatap(cam,ke,fov,W_,H_,hor,jarak,nm,fog=.10,tebal=.12,buka=0):
    """cam/ke: (x,y,z km); hor: pixel row of the true horizon; returns rgba + normal/fog"""
    G_=peta(nm);cx,cy,cz=cam;yaw=np.arctan2(ke[1]-cy,ke[0]-cx);F=W_/2/np.tan(fov/2);cols=(np.arange(W_)-W_/2+.5)/F
    t=np.exp(np.linspace(np.log(jarak[0]),np.log(jarak[1]),2600))[:,None]
    ca,sa=np.cos(yaw),np.sin(yaw);dxw=ca+cols*sa;dyw=sa-cols*ca    # right of the view = clockwise
    X=cx+t*dxw;Y=cy+t*dyw;x0,x1,y0,y1,_=G_['B'];dl=(X>x0)&(X<x1)&(Y>y0)&(Y<y1);h=np.where(dl,ambil(G_,'h',X,Y),-9)*VE;h=np.where((ambil(G_,'cl',X,Y)>.01)&(Y>.9)&(t<buka),-9,h) if buka else h
    row=np.where(dl,hor-F*(h-cz*VE)/t,1e6);env=np.minimum.accumulate(row,0)
    al=np.zeros((H_,W_,4));ge=np.zeros((H_,W_,3));ge[...,:2]=.5;T_=np.zeros((H_,W_));idx=np.full((H_,W_),-1)
    rows=np.arange(H_)+.5
    for c in range(W_): idx[:,c]=np.searchsorted(-env[:,c],-rows)      # first step whose envelope reaches the row
    ok=idx<len(t);i=np.clip(idx,1,len(t)-1);cc=np.broadcast_to(np.arange(W_),idx.shape);a_=env[i-1,cc];b_=row[i,cc];f=np.clip((a_-rows[:,None])/(a_-b_+1e-6),0,1);f=np.where(a_>1e5,1,f);T_=t[i-1,0]*(1-f)+t[i,0]*f
    X=cx+T_*dxw;Y=cy+T_*dyw;Z=ambil(G_,'h',X,Y);gx=ambil(G_,'gx',X,Y);gy=ambil(G_,'gy',X,Y);cv=ambil(G_,'cv',X,Y)
    n=np.stack([-gx,-gy,np.ones_like(gx)]);n/=np.linalg.norm(n,axis=0);nr=n[0]*sa-n[1]*ca;nf=-(n[0]*ca+n[1]*sa);nz=n[2];sl=1-nz
    px=X*60;py=Y*60;det=vn(px*1.1,py*1.1,5)-.5;det2=vn(px*3.3,py*3.3,6)-.5;h_=(h2(np.arange(W_)[None]//1,np.arange(H_)[:,None]//1,9)-.5)
    tone=.9+3.5*np.clip((nr*-.42+nf*.42+nz*.62)*.8+.18,0,1)-np.clip(cv,-.35,1.1)*.95+.45*det+.25*det2+.22*h_
    LR=core.rampslab()
    def cat(rn,tt): q=np.clip(tt,0,T-1);q=np.round(q*30/(T-1))*(T-1)/30;k=np.minimum(q.astype(int),T-2);f=(q-k)[...,None];return LR[R(rn),k]*(1-f)+LR[R(rn),k+1]*f
    LAP=[]
    def lapis(rn,w,dt=0): LAP.append((rn,np.clip(w,0,1),dt))
    hal=det*.9+det2*.5     # ragged edges between coats
    if nm=='jauh': lapis('biru',1+0*X,.9);lapis('abu',ss(.9,1.5,Z/VE*1.0+.3*hal),.75);lapis('leaf',ss(.5,.1,Z/VE+.2*hal)*.35,.6)
    else:
        cl=ambil(G_,'cl',X,Y);dk=ambil(G_,'dk',X,Y);e=ambil(G_,'e',X,Y);B=G_['B'];mk=G_['db'][np.clip(((Y-B[2])/B[4]).round().astype(int),0,G_['db'].shape[0]-1),np.clip(((X-B[0])/B[4]).round().astype(int),0,G_['db'].shape[1]-1)];veg=fbm(X*4.5,Y*4.5,81,5)+.5*hal
        lapis('sage',1+0*X,-.1);lapis('leaf',ss(-.1,.25,-veg)*.75,.1);lapis('savana',ss(.10,.5,veg)*.6,-.1)
        dasar=ss(.10,.02,cl)*(mk<1);se=ss(-.7,-1.7,Y+.35*fbm(X*2,Y*2,82,4)-.25*(X-.6)+.2*hal)*(X>-3)
        lapis('vulkan',dasar,-.25+.5*fbm(X*9,Y*3,84,4));lapis('savana',dasar*se,.1);lapis('kering',dasar*se*ss(.1,.6,veg),.1)
        lapis('kering',(mk==1)*.55+(mk>2)*ss(-.3,.5,veg)*.6,-.35);lapis('walnut',((mk==1)|(mk>2))*ss(.02,.35,cv+.35*hal)*.7,.25);lapis('savana',((mk==1)|(mk>2))*ss(.0,.5,veg+.2)*ss(.25,-.05,cv)*.65,-.3)
        ash=(mk==2)+((mk>2)&(mk<6))*ss(1.25,.85,dk+.2*hal)*.8;lapis('vulkan',ash,.35-.9*(dk<.3)*(mk==2));lapis('abu',ash*ss(.45,.62,vn(Z*70+1.2*hal,X*3+Y*2,87))*.7,.2);lapis('terra',ash*ss(.66,.8,vn(Z*40+.9*hal,X*2,90))*.22,-.3)
        batu=ss(.25,.7,cl)*ss(.10,-.05,e)*ss(.36,.62,sl+.25*hal)*ss(.45,.62,vn(px*.35,py*.35,88)+.3*hal);lapis('walnut',batu*.75,.55);lapis('kering',batu*ss(.5,.8,vn(px*.2,Z*50,93))*.5,-.3)
        hut=ss(-.15,.02,e)*ss(.5,.8,cl);lapis('leaf',hut*.7,-.25+.9*det2);lapis('teal',hut*ss(.0,.3,det2)*.4,-.4)
        kb=ss(.12,.25,e)*ss(-.05,.25,fbm(X*3.1,Y*3.1,89,3))*ss(.6,.4,sl);s_=np.floor(X*17+Y*6);w=h2(s_,np.floor(Y*12),3);lapis('savana',kb*(w>.5)*.8);lapis('kering',kb*(w<=.5)*.6)
    # edges where something near stands in front of something far
    d1=np.maximum(np.roll(T_,1,0),np.maximum(np.roll(T_,1,1),np.roll(T_,-1,1)));edge=(d1>T_*1.10)&ok;tone=np.where(edge,tone-.75,tone)
    lab=0
    for rn,w,dt in LAP: lab=lab*(1-w[...,None])+cat(rn,tone+dt)*w[...,None]
    dr=vn(X*7,Y*7,91)-.5;lab=lab.copy();lab[...,1]+=dr*.014;lab[...,2]-=dr*.016
    al[...,:3]=np.clip(np.round(unok(lab)),0,255);al[...,3]=ok*255;ge[...,0]=nr*.5+.5;ge[...,1]=nz*.5+.5;ge[...,2]=np.clip((fog+tebal*.5-Z)/tebal,0,1)
    al[~ok]=0;ge[~ok]=(.5,.5,0);return al,ge
# ---- who stands where. strips: (camera, look at, fov deg, width, height, horizon row, (near, far) km, terrain, fog top, fog thickness)
CL=(1.62,2.58);PN=(-1.15,4.45)
LIHAT=dict(
 penanj=[((PN[0],PN[1],.36),(-.35,-9),67,1700,250,172,(3,40),'jauh',.45,.5),((PN[0],PN[1],.36),(-.35,-9),67,1700,330,96,(1.9,10.5),'dekat',.06,.13,5.2)],
 cemoro=[((CL[0],CL[1],.23),(-.42,-.1),72,1800,290,210,(3,40),'jauh',.4,.4),((CL[0],CL[1],.23),(-.42,-.1),72,1800,330,120,(.55,10.5),'dekat',.05,.10)],
 kawah=[((1.75,1.35,.035),(-.35,.25),80,1800,350,272,(.45,9),'dekat',.02,.06)],
 bibirk=[((.02,-.42,.33),(.2,3.4),88,1700,800,250,(.12,9),'dekat',.035,.09)],
 pasirb=[((1.0,2.35,.035),(-.45,.1),84,2000,350,264,(.5,9.5),'dekat',.02,.05,1.6)],
 jalanb=[((5.3,6.9,.05),(1.2,1.2),70,2000,340,230,(.5,9.5),'dekat',.0,.10)],
 savana=[((1.75,-1.05,.19),(2.1,-4.6),84,2000,370,200,(.5,9),'dekat',.02,.05)],
)
O=dict(lossless=True,quality=90,method=4,exact=True)
def buat(n):
    L=[tatap(v[0],v[1],np.radians(v[2]),*v[3:]) for v in LIHAT[n]];a=np.concatenate([l[0] for l in L]);g_=np.concatenate([l[1] for l in L])
    if n=='penanj': a=a[:,:1590];g_=g_[:,:1590];L=[(p_[:,:1590],q_[:,:1590]) for p_,q_ in L]
    Image.fromarray(a.astype(np.uint8)).save('../site/art/v_%s.webp'%n,**O);q=np.round(np.clip(g_,0,1)*63)*4;Image.fromarray(q.astype(np.uint8)).save('../site/art/v_%s_g.webp'%n,**O)
    # preview: everything composited over a dawn sky, with the fog roughly where it will be
    H_=max(l[0].shape[0]+ (0) for l in L);W_=a.shape[1];hb=LIHAT[n];P=np.zeros((470,W_,3));P[:]=np.linspace(0,1,470)[:,None,None]*np.array([150,70,0])+np.array([90,110,190])
    for (al,ge),v in zip(L,hb):
        y0=230-v[5];m=al[...,3]>0;s=np.s_[max(0,y0):y0+al.shape[0]];b=P[s];al=al[max(0,-y0):][:b.shape[0]];ge=ge[max(0,-y0):][:b.shape[0]];m=al[...,3]>0;c=al[...,:3]*.9;f=(ge[...,2]*.8)[...,None];c=c*(1-f)+np.array([226,206,214])*f;hz=.45 if v[7]=='jauh' else .06;c=c*(1-hz)+np.array([190,160,180])*hz;b[m]=c[m]
    Image.fromarray(np.clip(P,0,255).astype(np.uint8)).save('out/vista_%s.png'%n);print(n,a.shape)
if __name__=='__main__':
    if sys.argv[1:]==['peta']: [peta(k) for k in('dekat','jauh')];sys.exit()
    for n in [a for a in sys.argv[1:] if a[0]!='-'] or LIHAT: buat(n)
