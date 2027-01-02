"""contact sheet: python3 sheet.py out.png cols scale a.png b.png ..."""
import sys
from PIL import Image
o,c,s,*L=sys.argv[1:];c=int(c);I=[Image.open(f).convert('RGB') for f in L];w,h=max(i.width for i in I),max(i.height for i in I);S=Image.new('RGB',(w*c,h*-(-len(I)//c)))
for n,i in enumerate(I): S.paste(i,(n%c*w,n//c*h))
S.resize((int(S.width*float(s)),int(S.height*float(s)))).save(o)
