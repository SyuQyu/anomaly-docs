import sys

import numpy as np
from PIL import Image

out = sys.argv[1]
R = 128
SS = 4
FALLOFF = 5
r = R * SS
W, H = 2 * r, r
yy, xx = np.mgrid[0:H * 3, 0:W * 3].astype(np.float32)
shade = np.zeros((H * 3, W * 3), np.float32)
row = 0
y = -r
while y <= H * 3 + r:
    x = -2 * r + (0 if row % 2 == 0 else r)
    while x <= W * 3 + 2 * r:
        distance = np.hypot(xx - x, yy - y) / r
        inside = distance <= 1
        shade[inside] = distance[inside] ** FALLOFF
        x += 2 * r
    y += r // 2
    row += 1
alpha = Image.fromarray((shade[H:2 * H, W:2 * W] * 255).astype(np.uint8)).resize((2 * R, R), Image.LANCZOS)
image = Image.new("RGBA", alpha.size, (255, 255, 255, 0))
image.putalpha(alpha)
image.save(out)
print(image.size)
