cd "$(dirname "$0")"; for s in "$@"; do bash rb.sh scene.py w=$s pct=${PCT:-50} n=${N:-8} & done; wait
python - "$@" <<'P'
import sys
from PIL import Image
n=sys.argv[1:]; I=[Image.open(f"out/s_{k}.png").convert("RGB") for k in n]; w,h=I[0].size; S=Image.new("RGB",(w*min(2,len(I)),h*-(-len(I)//2)))
for i,x in enumerate(I): S.paste(x,(i%2*w,i//2*h))
S.save("out/draft.jpg",quality=88)
P
