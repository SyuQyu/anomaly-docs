import numpy as np
from PIL import Image, ImageFilter
r = np.random.default_rng(2)
home = Image.open('home.png').convert('RGB').resize((2048, 1024), Image.LANCZOS); li = Image.open('home_light.png').convert('RGB').resize((2048, 1024), Image.LANCZOS)
h = np.asarray(home, np.float32) / 255; l = np.asarray(li, np.float32) / 255
lm = l.max(-1)
def fb(w, hh, s0):
    o = np.zeros((hh, w), np.float32); a = 1; t = 0
    for k in range(5):
        n = max(2, s0 * 2 ** k); g = r.random((max(2, n * hh // w), n)).astype(np.float32); g = np.concatenate([g, g[:, :1]], 1)
        o += a * np.asarray(Image.fromarray(g).resize((w, hh), Image.BICUBIC)); t += a; a *= .55
    return o / t
nz = fb(2048, 1024, 24)
y = np.linspace(1, 0, 1024)[:, None] + (nz - .5) * .55
stops = [(0, (1, .62, .22), 1), (.35, (1, .42, .08), .85), (.62, (.85, .16, .02), .5), (.84, (.24, .05, .03), .12), (1, (.13, .10, .09), 0)]
xs = [s[0] for s in stops]
lav = np.stack([np.interp(y, xs, [s[1][k] for s in stops]) for k in range(3)], -1); lem = np.interp(y, xs, [s[2] for s in stops])
col = np.concatenate([np.clip(h * (1 - lm[..., None]) + np.array([1, .72, .35]) * lm[..., None], 0, 1), lav])
em = np.concatenate([np.clip(lm * .9, 0, 1), lem])
rg = np.asarray(Image.open('rough.png').convert('L').resize((2048, 1024)), np.float32) / 255
rg = np.concatenate([rg, np.ones_like(rg)])
sv = lambda a, n, s=None: (lambda i: i if s is None else i.resize((s, s), Image.LANCZOS))(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))).save('up/' + n)
sv(col, 'earth_color.png'); sv(em, 'earth_glow.png', 1024); sv(rg, 'earth_rough.png', 512)
p = Image.open('r_other.png').convert('RGBA').resize((900, 900), Image.LANCZOS)
c = Image.new('RGBA', (1024, 1024)); c.paste(p, (62, 62)); a = np.asarray(c, np.float32) / 255
rgb, al = a[..., :3], a[..., 3:]
rgb = np.where(rgb > .5, .5 + (rgb - .5) * .7, rgb)
g = np.asarray(Image.fromarray((al[..., 0] * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(26)), np.float32)[..., None] / 255
yy, xx = np.mgrid[0:1024, 0:1024]; rad = np.hypot(xx - 511.5, yy - 511.5) / 512
edge = np.clip((1 - rad) / .10, 0, 1)[..., None]
ga = (g * .55 * edge) * (1 - al)
A = al + ga; C = (rgb * al + np.array([.35, .6, 1]) * ga) / np.maximum(A, 1e-4)
sv(np.concatenate([C, A], -1), 'earth_sky.png')
s = np.zeros((1024, 1024, 4), np.float32); s[..., :3] = 1
im = np.zeros((1024, 1024), np.float32); tint = np.ones((1024, 1024, 3), np.float32)
for i in range(900):
    x, y2 = r.integers(3, 1021, 2); b = r.random() ** 3 * .9 + .1; im[y2, x] = max(im[y2, x], b)
    if b > .55: im[y2 - 1:y2 + 2, x - 1:x + 2] = np.maximum(im[y2 - 1:y2 + 2, x - 1:x + 2], b * .45)
    tint[y2 - 1:y2 + 2, x - 1:x + 2] = [(1, .86, .7), (.75, .86, 1), (1, 1, 1)][i % 3]
s[..., :3] = tint; s[..., 3] = im; sv(s, 'stars.png')
n = 26000; an = r.random(n) * 6.2832; R = 400 + r.normal(0, 15, n) + 7 * np.sin(an * 5); w = r.random(n)
acc = np.zeros((1024, 1024, 3), np.float32); X = np.clip(511.5 + np.cos(an) * R, 1, 1022); Y = np.clip(511.5 + np.sin(an) * R, 1, 1022)
np.add.at(acc, (Y.astype(int), X.astype(int)), np.where(w[:, None] < .5, [1, .62, .28], [1, .32, .10]) * (.35 + r.random((n, 1)) * .9))
def bl(a, q):
    f = np.fft.fftfreq(1024); G = np.exp(-2 * (np.pi * q) ** 2 * (f[:, None] ** 2 + f[None] ** 2))
    return np.stack([np.fft.ifft2(np.fft.fft2(a[..., k]) * G).real.astype(np.float32) for k in range(3)], -1).clip(0)
acc = acc + bl(acc, 1) * 1.6 + bl(acc, 7) * 1.5 + bl(acc, 26) * 1.6
A = np.clip(acc.max(-1, keepdims=True), 0, 1); sv(np.concatenate([np.clip(acc / np.maximum(acc.max(-1, keepdims=True), 1e-4), 0, 1), A], -1), 'ring.png')
yy, xx = np.mgrid[0:256, 0:256]; d = np.hypot(xx - 127.5, yy - 127.5) / 127.5
q = np.clip(1 - d, 0, 1); sv(np.concatenate([np.ones((256, 256, 3)), (q ** 2.6 * .8 + np.clip(1 - d / .22, 0, 1) * .5)[..., None]], -1), 'soft_light.png')
