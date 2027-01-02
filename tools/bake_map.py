"""python3 bake_map.py house|street : write the textures of one map"""
import sys,numpy as np,importlib
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
m=importlib.import_module(sys.argv[1]);g=m.g;n=m.NAME;out=n in('jalan','utama','kampus','pantai','semadu','islamic','lsw','lswap','sub','jogja','tuguj','angkrg','alkid','tamansr','paris','btj','ulee','feri','baloh','hutans','iboih','rubiah','karang','kmnol','tigas','jalanb','cemoro','penanj','kemah','kawah','bibirk','pasirb','savana');zs=1 if out else 2
def sv(j): a,k=j;Image.fromarray(a.astype(np.uint8)).save('../site/art/'+k+'.webp',lossless=True,quality=90,method=4,exact=True)
if out: g.ao(rad=(2,4,8,14),nd=8)
else: g.ao()
g.outline();c,a=g.color();c[~a]=(16,9,22);q=lambda v:np.clip(np.round((v*.5+.5)*63),0,63)*4
if out: sky=g.sp==10;c[sky]=(90,130,200);h=np.dstack([np.clip(m.Hhi,0,255),np.clip(m.Hlo,0,255),m.Hhi*0])
else:
    K=2;H=np.zeros((m.D+14,m.W+40));yy,xx=np.mgrid[0:g.H,0:g.W];Yw=(yy-g.oy)/K+g.Z;Xw=xx/K;ok=(g.Z>2)&(Yw>7)&(g.oid>0);X=np.clip(Xw[ok].astype(int),0,H.shape[1]-1);Y=np.clip(Yw[ok].astype(int),0,H.shape[0]-1);np.maximum.at(H,(Y,X),g.Z[ok])
    for _ in range(2): nb=np.stack([np.roll(H,s,ax) for s in(1,-1) for ax in(0,1)]);H=np.where(H==0,np.where((nb>0).sum(0)>=3,nb.max(0),0),H)
    h=np.dstack([np.clip(H,0,127)*2]+[H*0]*2)
J=[(c,n),(np.dstack([q(g.N[...,0]),q(g.N[...,2]),np.round(np.clip(g.Z,0,255 if out else 127)*zs)]),n+'_g'),(np.dstack([np.round(g.em*31)*8,g.sp*20,np.where(getattr(m,'KOLAM',np.zeros(g.sp.shape,bool)),255,np.where((g.sp==6)&out,np.round(g.em*255),0))]),n+'_e'),(h,n+'_h')]
with ThreadPoolExecutor(4) as P: list(P.map(sv,J))
print(n,c.shape,h.shape)
if hasattr(m,'SOL'):
    import json
    W=[[int(np.floor(x0)),int(np.floor(y0)),int(np.ceil(x1)),int(np.ceil(y1))] for x0,x1,y0,y1,z1,*z in m.SOL if z1>6 and (not z or z[0]<20) and (not out or y1>getattr(m,'MINY',66)) and y0<m.D]+getattr(m,'MORE',[])
    open('_wall_'+n+'.json','w').write(json.dumps(W));print(len(W),'walls')
