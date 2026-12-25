import sys
from PIL import Image
out=sys.argv[1]; cols=int(sys.argv[2]); fs=[Image.open(f) for f in sys.argv[3:]]
w=max(f.width for f in fs); h=max(f.height for f in fs); r=-(-len(fs)//cols)
s=Image.new("RGB",(w*cols,h*r))
for i,f in enumerate(fs): s.paste(f,((i%cols)*w,(i//cols)*h))
s.save(out,quality=88)
