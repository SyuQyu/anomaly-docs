import os
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
for f in sorted(os.listdir(HERE + "/out")):
    if f.startswith("raw_"):
        im = Image.open(f"{HERE}/out/{f}").convert("RGBA").resize((244, 244), Image.LANCZOS)
        base = Image.new("RGBA", (256, 256), (255, 255, 255, 0))
        base.paste(im, (6, 6))
        edge = base.getchannel("A").filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(0.8))
        out = Image.new("RGBA", (256, 256), (255, 255, 255, 0))
        out.putalpha(edge)
        Image.alpha_composite(out, base).save(f"{HERE}/out/{f[4:]}", optimize=True)
