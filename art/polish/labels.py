import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img"); F = "C:/Windows/Fonts/"
def font(n, s): return ImageFont.truetype(F + n, s)
def label():
    W, H = 2048, 200; im = Image.new("RGB", (W, H), (172, 22, 16)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 16], fill=(232, 190, 92)); d.rectangle([0, H - 16, W, H], fill=(232, 190, 92))
    for i in range(3):
        x = W * (i + .5) / 3; d.text((x, H / 2), "CAR POLISH", font=font("ariblk.ttf", 96), fill=(250, 244, 226), anchor="mm")
        s = W * i / 3; q = []
        for k in range(16): a = math.pi * k / 8; r = (40, 13, 22, 13)[k % 4]; q.append((s + math.cos(a) * r, H / 2 + math.sin(a) * r))
        for o in (0, W): d.polygon([(a + o, b) for a, b in q], fill=(250, 222, 130))
    im.save(D + "/label.png")
def paste():
    n = 1024; y, x = np.mgrid[0:n, 0:n] / n * 2 - 1; y = -y; r = np.hypot(x, y); a = np.arctan2(y, x); rng = np.random.default_rng(4)
    def noise(k):
        g = Image.fromarray((rng.random((k, k)) * 255).astype(np.uint8)).resize((n, n), Image.BICUBIC); return np.asarray(g) / 255 - .5
    w = r + .05 * noise(6); h = .0125 * np.sin(w * 26 - a * 1.0 + noise(5) * 1.6) * np.clip((.92 - r) * 6, 0, 1)
    c = np.hypot((x - .16) / .42, (y + .1) / .33); h -= .06 * np.exp(-c ** 4); h += .016 * np.exp(-((c - 1.12) / .16) ** 2); h += .012 * noise(14) + .0016 * noise(70); h += .12 * np.clip((r - .9) * 8, 0, 1)
    gy, gx = np.gradient(h * n / 2); lit = np.clip(.80 - gx * .55 + gy * -.75 * -1 * -1, .38, 1.12)
    base = np.array([222, 208, 172]); im = np.clip(base * lit[..., None] * (1 - .10 * np.exp(-c ** 4))[..., None], 0, 255).astype(np.uint8)
    Image.fromarray(im).filter(ImageFilter.GaussianBlur(1.2)).resize((512, 512), Image.LANCZOS).save(D + "/paste.png")
label(); paste()
