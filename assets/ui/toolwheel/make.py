import numpy as np, sys, os
from PIL import Image
out = sys.argv[1]
rng = np.random.default_rng(7)

def smooth_noise(x, terms, amp, seed):
    r = np.random.default_rng(seed)
    v = np.zeros_like(x, dtype=np.float64)
    for k in range(terms):
        f = r.uniform(1, 9) * (k + 1)
        v += np.sin(x * f + r.uniform(0, 6.283)) / (k + 1)
    return v * amp / 1.6

S = 2048
c = S / 2
y, x = np.mgrid[0:S, 0:S].astype(np.float64)
dx, dy = x - c + 0.5, y - c + 0.5
r = np.hypot(dx, dy)
theta = np.arctan2(dx, -dy)
R = S / 2
rin_base, rout_base = 0.43 * R, 0.965 * R
half = np.radians(45 / 2) - np.radians(1.9)
rin = rin_base + smooth_noise(theta * 8, 6, 5.0, 1) + rng.normal(0, 0.6, theta.shape)
rout = rout_base + smooth_noise(theta * 8, 6, 7.0, 2) + rng.normal(0, 0.8, theta.shape)
side = (half - np.abs(theta)) * r
side = side + smooth_noise(r / 40, 6, 4.0, 3) + rng.normal(0, 0.6, r.shape)
m = np.minimum(np.minimum(r - rin, rout - r), side)
fill = np.clip(m / 2.0, 0, 1)
from PIL import ImageFilter
nz = Image.fromarray(((rng.normal(0, 1, m.shape) * 40 + 128).clip(0, 255)).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))
grain = 0.86 + 0.14 * (np.asarray(nz, dtype=np.float64) - 128) / 40
fill_a = fill
w = 6.0
line = np.clip(1.25 - np.abs(m - 2.0) / w, 0, 1)
line = np.clip(line * (0.9 + 0.1 * np.clip(rng.normal(0, 1, m.shape), -1, 1)), 0, 1)
def save(alpha, name, size, shade=None):
    a = (np.clip(alpha, 0, 1) * 255).astype(np.uint8)
    if shade is None:
        img = Image.new("RGBA", (S, S), (255, 255, 255, 0))
    else:
        g = (np.clip(shade, 0, 1) * 255).astype(np.uint8)
        img = Image.merge("RGBA", [Image.fromarray(g)] * 3 + [Image.fromarray(a)])
    img.putalpha(Image.fromarray(a))
    img = img.resize((size, size), Image.LANCZOS)
    img.save(os.path.join(out, name))
save(fill_a, "wedge_fill.png", 1024, np.clip(grain, 0.7, 1.0))
save(line, "wedge_line.png", 1024)

T = 512
y, x = np.mgrid[0:T, 0:T].astype(np.float64)
dx, dy = (x - T / 2 + 0.5) / (T / 2), (y - T / 2 + 0.5) / (T / 2)
ax, ay = np.abs(dx), np.abs(dy)
star = np.clip(1 - (np.sqrt(ax) + np.sqrt(ay)) / np.sqrt(0.95), 0, 1)
star = np.clip(star * 6, 0, 1)
glow = np.clip(1 - np.hypot(dx, dy) / 0.35, 0, 1) ** 2 * 0.5
a = np.clip(star + glow, 0, 1)
img = Image.new("RGBA", (T, T), (255, 255, 255, 0))
img.putalpha(Image.fromarray((a * 255).astype(np.uint8)))
img.resize((128, 128), Image.LANCZOS).save(os.path.join(out, "star.png"))

Q = 512
y, x = np.mgrid[0:Q, 0:Q].astype(np.float64)
px, py = x - Q / 2 + 0.5, y - Q / 2 + 0.5
rr = Q * 0.17
a = np.zeros_like(px)
for ox, oy in ((0, -1), (1, 0), (0, 1), (-1, 0)):
    d = np.hypot(px - ox * rr * 0.95, py - oy * rr * 0.95)
    a = np.maximum(a, np.clip(1 - np.abs(d - rr) / 9, 0, 1))
dd = np.abs(px) + np.abs(py)
a = np.maximum(a, np.clip(1 - np.abs(dd - rr * 0.5) / 7, 0, 1) * (dd < rr * 0.7))
img = Image.new("RGBA", (Q, Q), (255, 255, 255, 0))
img.putalpha(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)))
img.resize((128, 128), Image.LANCZOS).save(os.path.join(out, "ornament.png"))

prev = Image.new("RGBA", (1024, 1024), (40, 38, 36, 255))
f = Image.open(os.path.join(out, "wedge_fill.png"))
l = Image.open(os.path.join(out, "wedge_line.png"))
for i in range(8):
    col = (122, 96, 64) if i == 0 else (22, 22, 20)
    tint = Image.new("RGBA", f.size, col + (0,))
    tint.putalpha(f.getchannel("A"))
    prev.alpha_composite(tint.rotate(-45 * i))
    lt = Image.new("RGBA", l.size, (200, 200, 196, 0))
    lt.putalpha(l.getchannel("A"))
    prev.alpha_composite(lt.rotate(-45 * i))
s = Image.open(os.path.join(out, "star.png")).resize((40, 40))
prev.alpha_composite(s, (492, 0))
prev.save(os.path.join(out, "preview.png"))
print("ok")
