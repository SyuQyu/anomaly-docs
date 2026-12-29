import math, os
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, K = 340, 500, 3


def star(cx, cy, r, inner=0.45, n=5):
    return [(cx + math.sin(math.pi * i / n) * r * (1 if i % 2 == 0 else inner), cy - math.cos(math.pi * i / n) * r * (1 if i % 2 == 0 else inner)) for i in range(2 * n)]


def card(name, top, bottom, draw):
    im = Image.new("RGB", (W * K, H * K), (250, 248, 240))
    d = ImageDraw.Draw(im)
    face = Image.new("RGB", (1, 256))
    for y in range(256):
        face.putpixel((0, y), tuple(int(a + (b - a) * y / 255) for a, b in zip(top, bottom)))
    face = face.resize(im.size)
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((22 * K, 22 * K, (W - 22) * K, (H - 22) * K), 26 * K, fill=255)
    im.paste(face, (0, 0), mask)
    draw(d, lambda *p: [v * K for v in p], W / 2, H / 2)
    im.resize((W, H), Image.LANCZOS).save(os.path.join(HERE, "img", "class_" + name + ".png"))


WHITE = (255, 255, 255)


def wrench(d, s, cx, cy):
    d.line(s(cx - 62, cy + 100, cx + 40, cy - 60), fill=WHITE, width=44 * K)
    d.ellipse(s(cx - 90, cy + 72, cx - 34, cy + 128), fill=WHITE)
    d.ellipse(s(cx - 14, cy - 142, cx + 106, cy - 22), fill=WHITE)
    d.polygon(s(cx + 34, cy - 74, cx + 62, cy - 160, cx + 128, cy - 118, cx + 70, cy - 66), fill=(47, 128, 226))


def shield(d, s, cx, cy):
    d.polygon(s(cx, cy - 130, cx + 98, cy - 92, cx + 90, cy + 34, cx, cy + 128, cx - 90, cy + 34, cx - 98, cy - 92), fill=WHITE)
    d.line(s(cx - 44, cy - 4, cx - 8, cy + 40, cx + 52, cy - 46), fill=(34, 150, 84), width=24 * K, joint="curve")


def crown(d, s, cx, cy):
    d.polygon([v * K for p in star(cx, cy + 4, 128, 0.46) for v in p], fill=WHITE)


def eye(d, s, cx, cy):
    pts = [(cx - 116 + 232 * i / 40, cy - 74 * math.sin(math.pi * i / 40)) for i in range(41)] + [(cx + 116 - 232 * i / 40, cy + 74 * math.sin(math.pi * i / 40)) for i in range(41)]
    d.polygon([v * K for p in pts for v in p], fill=WHITE)
    d.ellipse(s(cx - 50, cy - 50, cx + 50, cy + 50), fill=(118, 48, 190))
    d.ellipse(s(cx - 22, cy - 22, cx + 22, cy + 22), fill=WHITE)


def flame(d, s, cx, cy):
    d.polygon(s(cx + 6, cy - 140, cx + 54, cy - 66, cx + 72, cy - 92, cx + 98, cy + 26, cx + 62, cy + 104, cx, cy + 128, cx - 62, cy + 104, cx - 94, cy + 26, cx - 60, cy - 44, cx - 34, cy - 10), fill=WHITE)
    d.polygon(s(cx, cy - 4, cx + 42, cy + 60, cx + 26, cy + 104, cx - 26, cy + 104, cx - 42, cy + 60), fill=(214, 50, 34))


card("wrench", (74, 160, 246), (30, 98, 204), wrench)
card("shield", (72, 196, 118), (22, 126, 68), shield)
card("star", (255, 206, 70), (232, 142, 18), crown)
card("eye", (164, 90, 236), (94, 34, 166), eye)
card("flame", (246, 88, 66), (184, 30, 22), flame)
