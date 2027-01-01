from pathlib import Path
import numpy as np
from PIL import Image
here = Path(__file__).parent
size = 1024
rng = np.random.default_rng(6)
y, x = np.mgrid[0:size, 0:size]
d = np.hypot(x - size / 2, y - size / 2) / (size / 2)
base = np.stack([14 - 9 * d, 20 - 12 * d, 34 - 20 * d], -1).clip(4, 255)
for _ in range(170):
    sx, sy, r, v = rng.integers(20, size - 20), rng.integers(20, size - 20), rng.uniform(.8, 2.4), rng.uniform(60, 220)
    g = np.exp(-((x[sy-9:sy+9, sx-9:sx+9] - sx) ** 2 + (y[sy-9:sy+9, sx-9:sx+9] - sy) ** 2) / (2 * r * r))
    base[sy-9:sy+9, sx-9:sx+9] += g[..., None] * v
space = Image.fromarray(base.clip(0, 255).astype("uint8")).convert("RGBA")
earth = Image.open(here / "earth_sky.png")
a = np.asarray(earth).astype(float)
inside = np.hypot(x - 512, y - 512) < 366
a[inside, :3] = (a[inside, :3] * 1.22 + 6).clip(0, 255)
earth = Image.fromarray(a.astype("uint8"), "RGBA")
big = earth.resize((1100, 1100), Image.LANCZOS)
space.alpha_composite(big.crop((38, 38, 1062, 1062)))
space.convert("RGB").resize((512, 512), Image.LANCZOS).save(here / "badge_last_goodbye.png")
