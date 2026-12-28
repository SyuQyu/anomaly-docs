import sys, os
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out"); o, cols, *f = sys.argv[1:]; I = [Image.open(os.path.join(D, x)).convert("RGB") for x in f]; c = int(cols); w, h = I[0].size; n = -(-len(I) // c); S = Image.new("RGB", (w * c, h * n))
for i, x in enumerate(I): S.paste(x.resize((w, h)), (i % c * w, i // c * h))
S.save(os.path.join(D, o), quality=90)
