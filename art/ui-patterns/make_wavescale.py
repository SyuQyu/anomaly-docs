import sys
from PIL import Image, ImageDraw
out = sys.argv[1]
R = 64
SS = 4
r = R * SS
W, H = 2 * r, r
periods = 4
cw, ch = W * periods, H * periods
canvas = Image.new("RGBA", (cw, ch), (255, 255, 255, 0))
line = int(R * 0.05 * SS)
rings = [1.0, 0.8, 0.6, 0.4, 0.2]
row_step = r // 2
row = 0
y = -r
while y <= ch + r:
    offset = 0 if row % 2 == 0 else r
    x = -2 * r + offset
    while x <= cw + 2 * r:
        mask = Image.new("L", (cw, ch), 0)
        md = ImageDraw.Draw(mask)
        md.ellipse([x - r, y - r, x + r, y + r], fill=255)
        alpha = canvas.getchannel("A")
        alpha.paste(0, mask=mask)
        canvas.putalpha(alpha)
        d = ImageDraw.Draw(canvas)
        for k in rings:
            rr = int(r * k) - line // 2
            d.ellipse([x - rr, y - rr, x + rr, y + rr], outline=(255, 255, 255, 255), width=line)
        x += 2 * r
    y += row_step
    row += 1
crop = canvas.crop((W, H, 2 * W, 2 * H))
crop = crop.resize((W // SS, H // SS), Image.LANCZOS)
crop.save(out)
print(crop.size)
