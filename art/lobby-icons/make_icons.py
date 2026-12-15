import sys, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
OUT = sys.argv[1]
S = 1024
FONT = "C:/Windows/Fonts/impact.ttf"

def canvas():
    im = Image.new("L", (S, S), 0)
    return im, ImageDraw.Draw(im)

def rough(mask, seed, cuts):
    rng = np.random.default_rng(seed)
    a = np.asarray(mask.filter(ImageFilter.GaussianBlur(6)), dtype=np.float32) / 255
    noise = rng.random((S // 8, S // 8)).astype(np.float32)
    n = np.asarray(Image.fromarray((noise * 255).astype(np.uint8)).resize((S, S), Image.BICUBIC), dtype=np.float32) / 255
    fine = rng.random((S, S)).astype(np.float32)
    a = a + (n - 0.5) * 0.55 + (fine - 0.5) * 0.25
    m = (a > 0.5).astype(np.uint8) * 255
    out = Image.fromarray(m)
    d = ImageDraw.Draw(out)
    r = random.Random(seed)
    for i in range(cuts):
        x = r.randint(180, 840); y = r.randint(160, 860)
        L = r.randint(160, 340); ang = math.radians(r.choice([-38, -42, -48, 140]))
        w = r.randint(16, 26)
        d.line([(x, y), (x + L * math.cos(ang), y + L * math.sin(ang))], fill=0, width=w)
    for i in range(260):
        x = r.randint(0, S); y = r.randint(0, S); rad = r.randint(2, 7)
        d.ellipse([x - rad, y - rad, x + rad, y + rad], fill=0)
    out = out.filter(ImageFilter.GaussianBlur(1.2))
    return out

def save(mask, name):
    small = mask.resize((256, 256), Image.LANCZOS)
    rgba = Image.new("RGBA", small.size, (255, 255, 255, 0))
    rgba.putalpha(small)
    white = Image.new("RGBA", small.size, (255, 255, 255, 255))
    white.putalpha(small)
    white.save(f"{OUT}/{name}.png")

def gear():
    im, d = canvas()
    c = S / 2
    for i in range(8):
        a = i * math.pi / 4 + 0.15
        pts = []
        for da, rr in [(-0.2, 300), (-0.13, 410), (0.13, 410), (0.2, 300)]:
            pts.append((c + rr * math.cos(a + da), c + rr * math.sin(a + da)))
        d.polygon(pts, fill=255)
    d.ellipse([c - 320, c - 320, c + 320, c + 320], fill=255)
    d.ellipse([c - 130, c - 130, c + 130, c + 130], fill=0)
    return rough(im, 1, 2)

def calendar():
    im, d = canvas()
    d.rounded_rectangle([170, 230, 860, 880], radius=40, fill=255)
    d.rectangle([215, 400, 815, 835], fill=0)
    for x in (330, 512, 694):
        d.rounded_rectangle([x - 32, 140, x + 32, 320], radius=20, fill=255)
        d.ellipse([x - 22, 270, x + 22, 314], fill=0)
    f = ImageFont.truetype(FONT, 360)
    d.text((515, 635), "7", font=f, fill=255, anchor="mm")
    return rough(im, 2, 2)

def play():
    im, d = canvas()
    c = S / 2
    d.ellipse([c - 400, c - 400, c + 400, c + 400], fill=255)
    d.ellipse([c - 330, c - 330, c + 330, c + 330], fill=0)
    d.polygon([(c - 120, c - 210), (c - 120, c + 210), (c + 230, c)], fill=255)
    return rough(im, 3, 2)

def car():
    im, d = canvas()
    d.rounded_rectangle([110, 470, 910, 700], radius=70, fill=255)
    d.polygon([(250, 480), (360, 300), (680, 300), (800, 480)], fill=255)
    d.polygon([(330, 465), (405, 345), (500, 345), (500, 465)], fill=0)
    d.polygon([(545, 465), (545, 345), (645, 345), (720, 465)], fill=0)
    for x in (300, 720):
        d.ellipse([x - 120, 590, x + 120, 830], fill=0)
        d.ellipse([x - 95, 615, x + 95, 805], fill=255)
        d.ellipse([x - 38, 672, x + 38, 748], fill=0)
    d.rectangle([140, 540, 210, 590], fill=0)
    d.rectangle([815, 540, 880, 590], fill=0)
    return rough(im, 4, 2)

def rejoin():
    im, d = canvas()
    c = S / 2
    R = 290
    c = S / 2 - 30
    d.arc([c - R, c - R, c + R, c + R], start=45, end=315, fill=255, width=115)
    t = math.radians(315)
    ex, ey = c + R * math.cos(t), c + R * math.sin(t)
    dx, dy = -math.sin(t), math.cos(t)
    nx, ny = math.cos(t), math.sin(t)
    tip = (ex + dx * 190, ey + dy * 190)
    b1 = (ex + nx * 150 - dx * 10, ey + ny * 150 - dy * 10)
    b2 = (ex - nx * 150 - dx * 10, ey - ny * 150 - dy * 10)
    d.polygon([tip, b1, b2], fill=255)
    return rough(im, 5, 2)

def shop():
    im, d = canvas()
    d.arc([300, 150, 724, 560], start=180, end=360, fill=255, width=70)
    d.polygon([(110, 400), (914, 400), (820, 870), (204, 870)], fill=255)
    d.rectangle([110, 400, 914, 470], fill=255)
    for x in (300, 420, 540, 660):
        d.polygon([(x, 510), (x + 50, 510), (x + 40, 820), (x + 10, 820)], fill=0)
    d.rectangle([170, 640, 860, 670], fill=0)
    return rough(im, 6, 2)

for name, fn in [("Settings", gear), ("Daily", calendar), ("QuickPlay", play), ("FindCar", car), ("Rejoin", rejoin), ("Shop", shop)]:
    save(fn(), name)

sheet = Image.new("RGBA", (256 * 6 + 70, 300), (40, 38, 36, 255))
for i, name in enumerate(["Settings", "Daily", "Shop", "QuickPlay", "FindCar", "Rejoin"]):
    sheet.alpha_composite(Image.open(f"{OUT}/{name}.png"), (10 + i * 266, 20))
sheet.save(sys.argv[2])
print("ok")
