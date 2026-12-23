import numpy as np
from PIL import Image, ImageFilter, ImageDraw
rng = np.random.default_rng(1997)

scan = np.zeros((64, 64, 4), np.uint8)
scan[..., :3] = 255
for y in range(64):
    scan[y, :, 3] = 255 if y % 4 < 2 else 0
Image.fromarray(scan).save("scan.png")

w, h = 512, 256
base = rng.random((h, w))
streak = np.zeros((h, w))
for y in range(h):
    k = int(rng.integers(3, 14))
    row = np.convolve(rng.random(w + k), np.ones(k) / k, "same")[:w]
    row = (row - row.min()) / (np.ptp(row) + 1e-6)
    streak[y] = row
noise = np.clip(0.55 * streak + 0.6 * (base ** 2), 0, 1)
for _ in range(60):
    y = int(rng.integers(0, h)); x = int(rng.integers(0, w - 90)); l = int(rng.integers(20, 90))
    noise[y, x:x + l] = np.clip(noise[y, x:x + l] + rng.uniform(0.3, 0.6), 0, 1)
stat = np.zeros((h, w, 4), np.uint8)
stat[..., :3] = 255
stat[..., 3] = (np.clip(noise - 0.18, 0, 1) * 255).astype(np.uint8)
Image.fromarray(stat).save("static.png")

s = 256
mask = Image.new("L", (s * 4, s * 4), 0)
ImageDraw.Draw(mask).rounded_rectangle((20, 20, s * 4 - 21, s * 4 - 21), 120, fill=255)
hard = np.asarray(mask.resize((s, s), Image.LANCZOS), np.float32) / 255
soft = np.asarray(mask.resize((s, s), Image.LANCZOS).filter(ImageFilter.GaussianBlur(14)), np.float32) / 255
alpha = np.maximum(1 - hard, np.clip((1 - soft) * 1.15, 0, 0.75))
bez = np.zeros((s, s, 4), np.uint8)
bez[..., 3] = (np.clip(alpha, 0, 1) * 255).astype(np.uint8)
Image.fromarray(bez).save("bezel.png")

n = 1024
unit = n / 520
yy, xx = np.mgrid[0:n, 0:n]
dx = (xx + 0.5 - n / 2) / unit
dy = (yy + 0.5 - n / 2) / unit
r = np.hypot(dx, dy)
a = np.radians(22.5)
side = np.abs(dx) * np.cos(a) + dy * np.sin(a)
dist = np.maximum.reduce([side + 4, r - 246, 96 - r])
def save(alpha, name):
    out = np.zeros((n, n, 4), np.uint8)
    out[..., :3] = 255
    out[..., 3] = (np.clip(alpha, 0, 1) * 255).astype(np.uint8)
    Image.fromarray(out).save(name)
save(0.5 - dist * unit, "wedge_fill.png")
save(np.minimum(0.5 - dist * unit, 0.5 + (dist + 2) * unit), "wedge_line.png")
