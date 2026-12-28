import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img"); F = "C:/Windows/Fonts/"
def font(n, s): return ImageFont.truetype(F + n, s)
def fins(name, old):
    W, H = 1024, 448; y, x = np.mgrid[0:H, 0:W].astype(float); P = 28; q = y % P; tube = q < 9
    zig = np.abs(((x + (y // P % 2) * 7) % 14) - 7) / 7; fin = np.abs((q - 9) / (P - 9) - zig) < .24
    g = np.where(tube, .80 - .30 * np.abs(q - 3.5) / 5, np.where(fin, .66, .16)); c = np.stack([g * 222, g * 226, g * 232], -1); rng = np.random.default_rng(6)
    def noise(k, j): return np.asarray(Image.fromarray((rng.random((k, j)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)) / 255.
    if old:
        d = np.clip(noise(5, 9) * 1.5 - .25, 0, 1)[..., None] * .62; c = c * (1 - d) + np.array([92, 66, 42]) * d * (g[..., None] * .8 + .35)
        for cx, w, L, s in ((560, 60, 400, 1.), (610, 34, 260, .8), (500, 30, 200, .7), (180, 26, 170, .6), (870, 30, 230, .5)):
            m = np.exp(-((x - cx - 14 * np.sin(y / 37 + cx)) / (w * (.55 + .5 * y / L))) ** 2) * np.clip((L - y) / 90, 0, 1) * s * (.65 + .5 * noise(20, 40)); m = np.clip(m, 0, .92)[..., None]; c = c * (1 - m) + np.array([92, 196, 74]) * m * (g[..., None] * .55 + .5)
        for bx, by in ((300, 180), (730, 300), (400, 330)): m = (np.exp(-(((x - bx) / 50) ** 2 + ((y - by) / 14) ** 2)) * .8)[..., None]; c = c * (1 - m) + np.array([60, 60, 62]) * m
    else: c = c * (1.02 + .10 * (noise(3, 8) - .5))[..., None]
    Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).save(D + f"/{name}.png")
def tag(name, bg, lines, size, tri=False):
    W, H = size; im = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(im); d.rectangle([8, 8, W - 9, H - 9], outline=(20, 20, 20), width=6); x0 = 0
    if tri: h = H - 60; d.polygon([(40 + h * .58, 30), (40, 30 + h), (40 + h * 1.16, 30 + h)], fill=(20, 20, 20)); d.text((40 + h * .58, 30 + h * .62), "!", font=font("ariblk.ttf", int(h * .62)), fill=bg, anchor="mm"); x0 = 40 + h * 1.16
    for t, f, s, yy, col in lines: d.text(((x0 + W) / 2, H * yy), t, font=font(f, s), fill=col, anchor="mm")
    im.save(D + f"/{name}.png")
def newlab():
    W, H = 640, 200; im = Image.new("RGB", (W, H), (240, 240, 236)); d = ImageDraw.Draw(im); d.rectangle([0, 0, W, 58], fill=(24, 112, 60)); d.text((W / 2, 30), "NEW RADIATOR", font=font("ariblk.ttf", 46), fill=(255, 255, 255), anchor="mm"); rng = np.random.default_rng(2); x = 150
    while x < 490: w = int(rng.integers(3, 11)); d.rectangle([x, 78, x + w, 160], fill=(20, 20, 20)); x += w + int(rng.integers(4, 10))
    d.text((W / 2, 178), "0 41790 88213 5", font=font("arialbd.ttf", 24), fill=(20, 20, 20), anchor="mm"); im.save(D + "/newlab.png")
def jug():
    W, H = 640, 640; im = Image.new("RGB", (W, H), (246, 246, 240)); d = ImageDraw.Draw(im); d.rectangle([0, 0, W, 210], fill=(18, 120, 62)); d.text((W / 2, 108), "COOLANT", font=font("ariblk.ttf", 116), fill=(255, 255, 255), anchor="mm")
    d.rounded_rectangle([150, 330, 490, 520], 14, fill=(30, 34, 38)); d.rectangle([190, 292, 450, 344], fill=(30, 34, 38)); d.rectangle([90, 400, 150, 440], fill=(30, 34, 38)); d.rectangle([490, 400, 550, 440], fill=(30, 34, 38))
    for i in range(9): d.rectangle([174 + i * 34, 360, 190 + i * 34, 496], fill=(120, 204, 150))
    d.rectangle([0, 566, W, H], fill=(18, 120, 62)); d.text((W / 2, 602), "FOR ALL CARS", font=font("arialbd.ttf", 50), fill=(255, 255, 255), anchor="mm"); im.save(D + "/jug.png")
def marks():
    for n in ("MAX", "MIN"):
        im = Image.new("RGB", (320, 110), (238, 238, 232)); d = ImageDraw.Draw(im); d.rectangle([0, 46 if n == "MAX" else 50, 120, 62 if n == "MAX" else 60], fill=(196, 24, 18) if n == "MAX" else (20, 20, 20)); d.text((222, 54), n, font=font("ariblk.ttf", 74), fill=(196, 24, 18) if n == "MAX" else (20, 20, 20), anchor="mm"); im.save(D + f"/{n.lower()}.png")
def cap():
    n = 512; im = Image.new("RGB", (n, n), (240, 186, 24)); d = ImageDraw.Draw(im); k = (24, 24, 26); d.ellipse([14, 14, n - 14, n - 14], outline=k, width=14)
    d.polygon([(256, 84), (118, 312), (394, 312)], fill=k); d.text((256, 232), "!", font=font("ariblk.ttf", 170), fill=(240, 186, 24), anchor="mm"); d.text((256, 382), "HOT", font=font("ariblk.ttf", 110), fill=k, anchor="mm"); im.save(D + "/cap.png")
fins("finsnew", False); fins("finsold", True); newlab(); jug(); marks(); cap(); tag("hot", (240, 186, 24), [("CAUTION", "ariblk.ttf", 74, .32, (20, 20, 20)), ("HOT WATER", "ariblk.ttf", 60, .70, (20, 20, 20))], (640, 200), True)
