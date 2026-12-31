import numpy as np
from PIL import Image
import os, sys
out = os.path.dirname(os.path.abspath(__file__))
W, H = 2048, 1024
rng = np.random.default_rng(11)
lon = (np.arange(W) + .5) / W * 2 * np.pi
lat = np.pi / 2 - (np.arange(H) + .5) / H * np.pi
LO, LA = np.meshgrid(lon, lat)
P = np.stack([np.cos(LA) * np.cos(LO), np.cos(LA) * np.sin(LO), np.sin(LA)], -1).astype(np.float32)
N = 64
G = {}
def noise(p, seed):
    if seed not in G:
        G[seed] = np.random.default_rng(seed).random((N, N, N)).astype(np.float32)
    g = G[seed]
    i = np.floor(p).astype(int); f = p - i; f = f * f * (3 - 2 * f)
    r = 0
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                w = (f[..., 0] if dx else 1 - f[..., 0]) * (f[..., 1] if dy else 1 - f[..., 1]) * (f[..., 2] if dz else 1 - f[..., 2])
                r = r + w * g[(i[..., 0] + dx) % N, (i[..., 1] + dy) % N, (i[..., 2] + dz) % N]
    return r
def fbm(p, s, o, seed):
    a, t, r = 1, 0, 0
    for k in range(o):
        r = r + a * noise(p * s + 17.3 * k + 100, seed); t += a; a *= .52; s *= 2.05
    return r / t
def ss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
warp = np.stack([fbm(P, 2.2, 4, s) for s in (1, 2, 3)], -1) - .5
h = fbm(P + warp * .9, 1.55, 8, 4)
h = h + (fbm(P, 9, 5, 5) - .5) * .12
sea = np.quantile(h, .60)
land = ss(sea - .004, sea + .006, h)
hi = np.clip((h - sea) / (h.max() - sea), 0, 1)
dep = np.clip((sea - h) / (sea - h.min()), 0, 1)
moist = fbm(P + 5, 3.1, 5, 6)
d = fbm(P, 26, 4, 7)
def C(*c): return np.array(c, np.float32) / 255
def mix(a, b, t): return a + (b - a) * t[..., None]
ice = ss(.86, .94, np.abs(P[..., 2]) + (fbm(P, 6, 4, 8) - .5) * .35)
clouds = ss(.54, .74, fbm(P * np.array([1, 1, 1.9], np.float32) + warp * 1.6, 3.0, 7, 9))
city = ss(.54, .62, fbm(P, 11, 3, 10)) * land * (1 - ice) * (1 - ss(.35, .6, hi))
dots = np.random.default_rng(3).random((H, W)) ** 7
lights = city * ss(.12, .75, dots) + ss(.004, .0, np.abs(h - sea - .006)) * ss(.3, .85, dots) * .45 * (1 - ice)
def build(name, pal, mirror):
    c = mix(pal['shallow'] * np.ones(P.shape, np.float32), pal['deep'], ss(0, .35, dep))
    l = mix(pal['wet'] * np.ones(P.shape, np.float32), pal['dry'], ss(.44, .60, moist))
    l = mix(l, pal['rock'], ss(.32, .62, hi))
    l = l * (.72 + .56 * d[..., None])
    c = mix(c, l, land)
    c = mix(c, pal['ice'] * (.85 + .3 * d[..., None]), ice)
    base = c
    c = mix(c, pal['cloud'], clouds * .62)
    e = lights[..., None] * pal['light'] * (1 - .6 * clouds[..., None])
    for n, a in ((name, c), (name + '_light', e)):
        a = np.clip(a, 0, 1)
        if mirror: a = a[:, ::-1]
        Image.fromarray((a * 255).astype(np.uint8)).save(os.path.join(out, n + '.png'))
build('home', dict(shallow=C(38, 86, 104), deep=C(13, 32, 56), wet=C(52, 76, 46), dry=C(134, 122, 84), rock=C(108, 98, 88), ice=C(205, 214, 218), cloud=C(214, 219, 220), light=C(255, 186, 96)), False)
build('other', dict(shallow=C(92, 34, 34), deep=C(34, 10, 16), wet=C(74, 64, 56), dry=C(126, 100, 84), rock=C(70, 58, 58), ice=C(196, 180, 172), cloud=C(176, 150, 142), light=C(255, 74, 40)), True)
rough = 1 - .62 * (1 - land) * (1 - ice) * (1 - clouds)
Image.fromarray((np.clip(rough, 0, 1) * 255).astype(np.uint8)).save(os.path.join(out, 'rough.png'))
Image.fromarray((np.clip(land * (.25 + .75 * hi) + clouds * .2, 0, 1) * 255).astype(np.uint8)).save(os.path.join(out, 'bump.png'))
