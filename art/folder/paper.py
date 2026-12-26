import os, math, numpy as np, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from spec import *
D = os.path.dirname(os.path.abspath(__file__)); G = os.environ.get("GAME_FONTS", "C:/Program Files (x86)/Roblox/Versions/version-a35d937606da489c/content/fonts/")
rng = np.random.default_rng(7)
def font(n, s): return ImageFont.truetype((G if n in ("SpecialElite-Regular.ttf", "Kalam-Regular.ttf", "Oswald-Bold.ttf") else "C:/Windows/Fonts/") + n, s)
def noise(w, h, cell, stretch=(1, 1)):
    a = rng.random((max(2, int(h / cell / stretch[1]) + 2), max(2, int(w / cell / stretch[0]) + 2))) * 255
    return np.asarray(Image.fromarray(a.astype(np.uint8)).resize((w, h), Image.BICUBIC), float) / 255 - .5
def sheet(w, h, base, grain=9, blotch=14, edge=.16, reach=26, fibre=6):
    n = noise(w, h, 90) * blotch + noise(w, h, 30) * blotch * .6 + noise(w, h, 2) * grain + noise(w, h, 3, (7, 1)) * fibre + noise(w, h, 3, (1, 7)) * fibre * .7
    a = np.array(base, float)[None, None] + n[..., None] * np.array([1, 1, 1.1])
    y, x = np.mgrid[0:h, 0:w]; d = np.minimum(np.minimum(x, w - 1 - x), np.minimum(y, h - 1 - y)) + noise(w, h, 46) * reach * .5 + noise(w, h, 7) * 3
    k = np.clip(1 - d / reach, 0, 1) ** 1.6 * edge; return a * (1 - k[..., None] * np.array([.8, 1, 1.35]))
def img(a): return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
def shade(im, box, blur, k, off=(0, 0)):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rectangle([box[0] + off[0], box[1] + off[1], box[2] + off[0], box[3] + off[1]], fill=int(255 * k)); m = m.filter(ImageFilter.GaussianBlur(blur)); im.paste(Image.new("RGB", im.size, (62, 40, 18)), (0, 0), m)
def ring(im, c, r, k=.5):
    w, h = im.size; y, x = np.mgrid[0:h, 0:w]; a = np.arctan2(y - c[1], x - c[0]); d = np.hypot(x - c[0], y - c[1]) - r - np.sin(a * 3 + 1) * 1.4
    m = np.exp(-(d / 2.2) ** 2) * (.55 + .45 * np.sin(a * 1.5 + .6)) + np.exp(-((d + 5) / 5) ** 2) * .22; m = np.clip(m * k * (1 + noise(w, h, 9)), 0, 1)
    b = np.asarray(im, float); return img(b * (1 - m[..., None]) + np.array([104, 62, 26]) * m[..., None])
def ink(im, fn, col, wear=.35, rot=0, at=None, blur=0):
    w, h = im.size; m = Image.new("L", (w * 2, h * 2), 0); d = ImageDraw.Draw(m); fn(d); 
    if rot: m = m.rotate(rot, center=(at[0] * 2, at[1] * 2), resample=Image.BICUBIC)
    m = m.resize((w, h), Image.LANCZOS); a = np.asarray(m, float) / 255 * np.clip(1 - wear * (noise(w, h, 5) + .5) * 1.3 - wear * (noise(w, h, 1.6) + .5) * .5, 0, 1)
    b = np.asarray(im, float); return img(b * (1 - a[..., None]) + np.array(col, float) * a[..., None])
MAN = (206, 172, 112); MANIN = (206, 176, 122)
def size(r): return r[2] - r[0], r[3] - r[1]
def outside():
    w, h = size(R["out"]); im = img(sheet(w, h, MAN, 9, 14, .24, 22)); s = w / W
    d = ImageDraw.Draw(im)
    for x in (7, 14): d.line([(x, 0), (x, h)], fill=(178, 142, 86), width=1); d.line([(x + 1, 0), (x + 1, h)], fill=(240, 214, 164), width=1)
    im = ring(im, (300, 392), 47, .55); im = ring(im, (322, 378), 47, .25)
    def form(d):
        S = 2; d.text((206 * S, 62 * S), "JOTHEM AUTO REPAIR", font=font("SpecialElite-Regular.ttf", 27 * S), fill=255, anchor="mm"); d.text((206 * S, 90 * S), "NIGHT SERVICE DEPARTMENT", font=font("SpecialElite-Regular.ttf", 16 * S), fill=220, anchor="mm")
        d.line([(56 * S, 110 * S), (356 * S, 110 * S)], fill=255, width=3); d.line([(56 * S, 114 * S), (356 * S, 114 * S)], fill=255, width=2)
        d.rounded_rectangle([56 * S, 140 * S, 356 * S, 232 * S], 8 * S, outline=255, width=6); d.text((206 * S, 191 * S), "CASE FILES", font=font("SpecialElite-Regular.ttf", 50 * S), fill=255, anchor="mm")
        for i, t in enumerate(("SHIFT", "BAY", "KEEP AT")): y = (276 + i * 34) * S; d.text((58 * S, y), t, font=font("SpecialElite-Regular.ttf", 16 * S), fill=230, anchor="ls"); d.line([(130 * S, y + 4), (356 * S, y + 4)], fill=190, width=2)
    im = ink(im, form, (54, 40, 26), .4)
    im = ink(im, lambda d: [d.text((142 * 2, (274 + i * 34) * 2), t, font=font("Kalam-Regular.ttf", 48), fill=255, anchor="ls") for i, t in enumerate(("Night", "1", "the office"))], (38, 44, 72), .15)
    def st(d): c = (150 * 2, 436 * 2); d.rounded_rectangle([c[0] - 200, c[1] - 44, c[0] + 200, c[1] + 44], 10, outline=255, width=8); d.text(c, "DO NOT REMOVE", font=font("SpecialElite-Regular.ttf", 47), fill=255, anchor="mm")
    return ink(im, st, (168, 34, 26), .62, 7, (150, 436))
def inside(back):
    r = R["back" if back else "in"]; w, h = size(r); im = img(sheet(w, h, MANIN, 8, 12, .2, 18)); s = h / H; d = ImageDraw.Draw(im)
    xs = (7, 14) if back else (w - 8, w - 15)
    for x in xs: d.line([(x, 0), (x, h)], fill=(186, 152, 98), width=1); d.line([(x + 1, 0), (x + 1, h)], fill=(246, 224, 178), width=1)
    if back:
        x0 = SX0 * s; y0 = (H / 2 - SY0 - SH) * s; shade(im, (x0, y0, x0 + SW * s, y0 + SH * s), 9, .75, (3, 5))
        a = np.asarray(im, float).copy(); k = np.clip(1 - np.arange(w) / 26, 0, 1)[None, :, None] * .35; im = img(a * (1 - k))
        tx = W * s; y1, y0 = (H / 2 - TAB["y0"]) * s, (H / 2 - TAB["y1"]) * s; tw = TAB["w"] * s
        lab = Image.new("RGB", (int((y1 - y0) - 26), int(tw - 7)), (240, 236, 222)); L = ImageDraw.Draw(lab); L.rectangle([0, 0, lab.size[0], 4], fill=(178, 36, 28)); L.text((lab.size[0] / 2, lab.size[1] / 2 + 3.5), "CASE FILES", font=font("SpecialElite-Regular.ttf", 17), fill=(40, 32, 26), anchor="mm")
        im.paste(lab.rotate(-90, expand=True), (int(tx + 1), int(y0 + 13)))
    else:
        x0 = (W + CX0) * s; y0 = (H / 2 - CY0 - CH) * s; shade(im, (x0, y0, x0 + CW * s, y0 + CH * s), 7, .6, (2, 4))
        a = np.asarray(im, float).copy(); k = np.clip(1 - np.arange(w)[::-1] / 26, 0, 1)[None, :, None] * .3; im = img(a * (1 - k))
    return im
TINT = {"Evidence": (190, 48, 38), "Records": (48, 104, 164), "Notes": (226, 172, 46)}
def leaf(n):
    r = P[n]; w, h = size(r); s = w / SW; base = {"Evidence": (219, 208, 178), "Records": (210, 209, 190), "Notes": (228, 204, 112)}[n]; th = int(TH * s)
    im = img(sheet(w, h, base, 5, 7, .07, 16, 4)); d = ImageDraw.Draw(im)
    if n == "Notes":
        pitch = 40 / 640 * w; y = th + 96 / 640 * w
        while y < h - 20: d.line([(0, y), (w, y)], fill=(146, 176, 196), width=1); y += pitch
        for x in (50, 54): d.line([(x, th), (x, h)], fill=(206, 104, 92), width=1)
    if n == "Records":
        for i in range(0, 10, 2): y = th + (118 + i * 58) / 640 * w; b = Image.new("RGB", (w - 44, int(58 / 640 * w)), (196, 214, 200)); im.paste(Image.blend(im.crop((22, int(y), 22 + b.size[0], int(y) + b.size[1])), b, .42), (22, int(y)))
    t = np.array(TINT[n], float); a = np.asarray(im, float).copy(); a[:th] = np.clip(t + noise(w, th, 3)[..., None] * 10 + noise(w, th, 30)[..., None] * 16, 0, 255); a[th - 1:th + 2] *= .9; return img(a)
def card():
    w, h = size(P["card"]); im = img(sheet(w, h, (218, 203, 166), 5, 8, .1, 18, 4)); d = ImageDraw.Draw(im); 
    for x in (w * .5 - 96, w * .5 + 96): d.ellipse([x - 7, 10, x + 7, 24], fill=(150, 126, 86)); d.arc([x - 7, 10, x + 7, 24], 0, 180, fill=(250, 244, 226))
    return im
def photo():
    w, h = size(P["photo"]); im = img(sheet(w, h, (232, 229, 218), 3, 5, .06, 8, 2)); s = w / PW; d = ImageDraw.Draw(im); m = .022 * s; d.rectangle([m - 2, m - 2, w - m + 2, m + .262 * s + 2], fill=(196, 192, 182)); d.rectangle([m, m, w - m, m + .262 * s], fill=(38, 40, 44)); return im
def metal():
    w, h = size(P["metal"]); y = np.linspace(0, 1, h)[:, None]; v = .5 + .5 * np.sin(y * math.pi * 2 * 1.0 - .6); a = 96 + v ** 1.6 * 150; return img(np.repeat(a[..., None], w, 1).reshape(h, w, 1) * np.array([.97, .99, 1.03]))
def main():
    A = Image.new("RGB", (FOLD, FOLD), (214, 182, 124)); 
    for k, f in (("out", outside), ("in", lambda: inside(False)), ("back", lambda: inside(True)), ("edge", lambda: img(sheet(*size(R["edge"]), (206, 174, 116))))): 
        im = f(); r = R[k]; A.paste(im.resize((im.size[0] + 8, im.size[1] + 8)), (r[0] - 4, r[1] - 4)); A.paste(im, r[:2])
    A.save(D + "/out/CaseFolder.png"); B = Image.new("RGB", (2048, 1024), (232, 226, 208))
    for k, f in [(n, lambda n=n: leaf(n)) for n in TABS] + [("card", card), ("photo", photo), ("metal", metal), ("pedge", lambda: img(sheet(110, 110, (196, 186, 160)))), ("plain", lambda: img(sheet(300, 312, (204, 194, 166), 6, 12, .1)))]:
        im = f(); r = P[k]; B.paste(im.resize((im.size[0] + 6, im.size[1] + 6)), (r[0] - 3, r[1] - 3)); B.paste(im, r[:2])
    B.save(D + "/out/CasePapers.png")
if __name__ == "__main__": main()
