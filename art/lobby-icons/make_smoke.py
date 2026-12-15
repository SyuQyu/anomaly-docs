import numpy as np
from PIL import Image, ImageFilter

W, H = 1024, 256
rng = np.random.default_rng(7)


def noise(w, h, cell):
    gw, gh = w // cell + 2, h // cell + 2
    g = rng.random((gh, gw))
    img = Image.fromarray((g * 255).astype(np.uint8)).resize((gw * cell, gh * cell), Image.BICUBIC)
    return np.asarray(img, dtype=np.float32)[:h, :w] / 255.0


def fbm(w, h):
    total, amp, norm = np.zeros((h, w), np.float32), 1.0, 0.0
    for cell in (128, 64, 32, 16, 8):
        total += noise(w, h, cell) * amp
        norm += amp
        amp *= 0.55
    return total / norm


y = np.linspace(0, 1, H)[:, None]
x = np.linspace(0, 1, W)[None, :]

warp = fbm(W, H)
edge = 0.42 + (fbm(W, H) - 0.5) * 0.55 + (warp - 0.5) * 0.25
band = np.clip((y - edge) / 0.22, 0, 1)
band = band ** 0.6
bottom = np.clip((1.0 - y) / 0.06, 0, 1)
side = np.clip(np.minimum(x, 1 - x) / 0.16, 0, 1) ** 1.4
side = side * (0.75 + 0.5 * (fbm(W, H) - 0.5))

wisps = fbm(W, H)
density = band * bottom * side * (0.8 + 0.55 * wisps)
density = np.clip(density, 0, 1)

alpha = (density * 235).astype(np.uint8)
tone = (14 + 22 * wisps).astype(np.uint8)
rgba = np.dstack([tone, tone, (tone * 1.05).clip(0, 255).astype(np.uint8), alpha])
img = Image.fromarray(rgba, "RGBA").filter(ImageFilter.GaussianBlur(2.2))
img.save("SmokeStrip.png")
