import os, math
from PIL import Image, ImageDraw, ImageFont
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img"); F = "C:/Windows/Fonts/"
def font(n, s): return ImageFont.truetype(F + n, s)
def mid(d, xy, t, f, c): d.text(xy, t, font=f, fill=c, anchor="mm")
def dial():
    n = 1024; k = 2; im = Image.new("RGB", (n, n), (240, 238, 228)); d = ImageDraw.Draw(im); c = n / 2
    def at(v): return math.radians(225 - v / 60 * 270)
    def p(a, r): return (c + math.cos(a) * r, c - math.sin(a) * r)
    def band(a, b, col):
        q = [p(at(a + (b - a) * i / 40), 440) for i in range(41)] + [p(at(b - (b - a) * i / 40), 350) for i in range(41)]
        d.polygon(q, fill=col)
    band(0, 30, (205, 44, 34)); band(30, 36, (52, 158, 66)); band(36, 60, (205, 44, 34))
    for i in range(0, 61, 2):
        a = at(i); big = i % 10 == 0
        d.line([p(a, 445), p(a, 330 if big else 385)], fill=(24, 24, 26), width=14 if big else 6)
    for i in range(0, 61, 10): mid(d, p(at(i), 258), str(i), font("arialbd.ttf", 96), (22, 22, 24))
    mid(d, (c, c + 190), "PSI", font("arialbd.ttf", 104), (22, 22, 24))
    mid(d, (c, c + 300), "TIRE", font("arialbd.ttf", 92), (190, 34, 26))
    im.resize((512, 512), Image.LANCZOS).save(D + "/dial.png")
def car(d, x, y, s, col, w):
    q = [(-150, 30), (-150, -14), (-118, -34), (-76, -40), (-40, -86), (48, -86), (92, -40), (140, -30), (152, -6), (152, 30)]
    d.line([(x + a * s, y + b * s) for a, b in q + [q[0]]], fill=col, width=w, joint="curve")
    d.line([(x - 60 * s, y - 40 * s), (x + 80 * s, y - 40 * s)], fill=col, width=w)
    d.line([(x + 6 * s, y - 84 * s), (x + 6 * s, y - 40 * s)], fill=col, width=w)
    for a in (-88, 88): d.ellipse([x + a * s - 34 * s, y + 30 * s - 34 * s, x + a * s + 34 * s, y + 30 * s + 34 * s], fill=(6, 40, 58), outline=col, width=w)
def screen():
    im = Image.new("RGB", (1024, 740), (6, 40, 58)); d = ImageDraw.Draw(im)
    for i in range(0, 740, 74): d.line([(0, i), (1024, i)], fill=(9, 52, 74), width=3)
    for i in range(0, 1024, 74): d.line([(i, 0), (i, 740)], fill=(9, 52, 74), width=3)
    d.rectangle([0, 0, 1024, 120], fill=(24, 150, 190)); mid(d, (512, 60), "CAR SCAN", font("arialbd.ttf", 92), (240, 252, 255))
    car(d, 512, 340, 2.0, (120, 232, 255), 16)
    d.rounded_rectangle([90, 520, 934, 690], 30, fill=(224, 52, 36)); mid(d, (512, 604), "! ENGINE", font("arialbd.ttf", 122), (255, 246, 232))
    im.resize((512, 370), Image.LANCZOS).save(D + "/screen.png")
def label(name, w, h, bg, lines, r=0):
    im = Image.new("RGB", (w, h), bg); d = ImageDraw.Draw(im)
    for t, y, s, c, f in lines: mid(d, (w / 2, y), t, font(f, s), c)
    im.save(D + "/" + name + ".png"); return im
def oil():
    w, h = 512, 384; im = Image.new("RGB", (w, h), (238, 236, 228)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w, 20], fill=(20, 20, 22)); d.rectangle([0, h - 20, w, h], fill=(20, 20, 22))
    cx, cy, r = 120, 220, 74
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(20, 20, 22)); d.polygon([(cx - r * .92, cy - r * .4), (cx, cy - r * 2.15), (cx + r * .92, cy - r * .4)], fill=(20, 20, 22))
    d.arc([cx - 46, cy - 46, cx + 46, cy + 46], 95, 175, fill=(238, 236, 228), width=14)
    mid(d, (345, 140), "OIL", font("ariblk.ttf", 130), (20, 20, 22)); mid(d, (345, 268), "CLEANER", font("arialbd.ttf", 62), (176, 30, 22))
    im.save(D + "/oil.png")
dial(); screen(); oil()
label("ton", 512, 150, (186, 24, 18), [("2 TON", 76, 140, (244, 240, 230), "ariblk.ttf")])
label("mm", 128, 512, (0, 0, 0), [])
label("name", 1024, 170, (30, 31, 34), [("CAR SCANNER", 86, 118, (242, 176, 30), "arialbd.ttf")])
label("spray", 256, 256, (232, 60, 40), [("CLEAN", 128, 72, (250, 248, 240), "arialbd.ttf")])
def air():
    im = Image.new("RGB", (768, 300), (186, 24, 18)); d = ImageDraw.Draw(im); mid(d, (384, 138), "AIR", font("ariblk.ttf", 262), (246, 243, 234))
    d.rectangle([40, 268, 728, 284], fill=(246, 243, 234)); im.save(D + "/air.png")
air()
