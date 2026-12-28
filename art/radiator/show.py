import os
from PIL import Image, ImageDraw, ImageFont
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out"); W, H, B = 855, 473, 46; f = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 26)
S = Image.new("RGB", (W * 2 + 6, B + 393 + 3 * (B + H)), (16, 16, 16)); d = ImageDraw.Draw(S)
d.text((16, B / 2), "NEW MODELS: old and new radiator, coolant tank, coolant jug", font=f, fill=(255, 255, 255), anchor="lm")
for i, n in enumerate(("rad", "cool")): S.paste(Image.open(f"{D}/p_{n}.png").convert("RGB").resize((W, 393), Image.LANCZOS), (i * (W + 6), B))
for i, (n, t) in enumerate((("open", "1  Open the hot cap slowly"), ("pull", "2  Pull off both hoses"), ("lift", "3  Lift the old radiator out"), ("fit", "4  Put the new radiator in"), ("push", "5  Push both hoses back on"), ("pour", "6  Fill coolant to the MAX line"))):
    x, y = i % 2 * (W + 6), B + 393 + i // 2 * (B + H); d.text((x + 16, y + B / 2), t, font=f, fill=(255, 255, 255), anchor="lm"); S.paste(Image.open(f"{D}/s_{n}.png").convert("RGB").resize((W, H), Image.LANCZOS), (x, y + B))
S.save(D + "/show.jpg", quality=90); print(S.size)
