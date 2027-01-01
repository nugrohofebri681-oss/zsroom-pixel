from room import *
from PIL import Image
g.ao();g.outline();c,a=g.color()
c[~a]=(18,10,22)
# side wall + front lip strips (screen space)
def strip(x0,x1,y0,y1): pass
Image.fromarray(c).save('../out/room_flat.png')
np.savez_compressed('../out/room.npz',c=c,a=a,Z=g.Z,N=g.N,em=g.em,sp=g.sp,oid=g.oid,occ=g.occ)
