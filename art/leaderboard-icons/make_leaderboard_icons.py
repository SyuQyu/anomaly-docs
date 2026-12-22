import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
S = 4
W = 128 * S
WHITE = (255, 255, 255, 255)
CLEAR = (0, 0, 0, 0)


def canvas():
    img = Image.new("RGBA", (W, W), CLEAR)
    return img, ImageDraw.Draw(img)


def finish(img, name):
    alpha = img.getchannel("A").resize((128, 128), Image.LANCZOS)
    out = Image.new("RGBA", (128, 128), WHITE)
    out.putalpha(alpha)
    out.save(os.path.join(HERE, name))


def moon():
    img, d = canvas()
    d.ellipse((80, 70, 440, 430), fill=WHITE)
    d.ellipse((190, 30, 500, 340), fill=CLEAR)
    star(d, 372, 150, 58, 24)
    finish(img, "Nights.png")


def star(d, cx, cy, big, small, points=5):
    pts = []
    for i in range(points * 2):
        r = big if i % 2 == 0 else small
        a = -math.pi / 2 + i * math.pi / points
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=WHITE)


def warning():
    img, d = canvas()
    d.polygon([(256, 66), (466, 430), (46, 430)], fill=WHITE)
    d.rounded_rectangle((234, 190, 278, 326), radius=18, fill=CLEAR)
    d.ellipse((230, 346, 282, 398), fill=CLEAR)
    finish(img, "Anomalies.png")


def perfect():
    img, d = canvas()
    star(d, 256, 270, 216, 92)
    finish(img, "Perfect.png")


def wrench():
    img, d = canvas()
    d.line((150, 362, 340, 172), fill=WHITE, width=78)
    d.ellipse((274, 66, 446, 238), fill=WHITE)
    d.polygon([(360, 152), (400, 20), (500, 20), (500, 120)], fill=CLEAR)
    d.ellipse((322, 114, 398, 190), fill=CLEAR)
    d.ellipse((80, 288, 224, 432), fill=WHITE)
    d.ellipse((124, 332, 180, 388), fill=CLEAR)
    finish(img, "Cars.png")


def clock():
    img, d = canvas()
    d.ellipse((66, 66, 446, 446), fill=WHITE)
    d.ellipse((108, 108, 404, 404), fill=CLEAR)
    d.line((256, 262, 256, 160), fill=WHITE, width=34)
    d.line((250, 256, 330, 306), fill=WHITE, width=34)
    d.ellipse((238, 238, 274, 274), fill=WHITE)
    finish(img, "Playtime.png")


def trophy_mask(size):
    k = size / 1024
    img = Image.new("L", (size, size), 0)
    d = ImageDraw.Draw(img)

    def box(*v):
        return [x * k for x in v]

    d.ellipse(box(120, 200, 420, 500), fill=255)
    d.ellipse(box(190, 260, 380, 440), fill=0)
    d.ellipse(box(604, 200, 904, 500), fill=255)
    d.ellipse(box(644, 260, 834, 440), fill=0)
    d.rectangle(box(280, 150, 744, 380), fill=255)
    d.pieslice(box(280, 120, 744, 640), 0, 180, fill=255)
    d.rectangle(box(462, 600, 562, 780), fill=255)
    d.polygon([(x * k, y * k) for x, y in ((360, 760), (664, 760), (724, 880), (300, 880))], fill=255)
    return img


def trophy():
    m = trophy_mask(1024).resize((128, 128), Image.LANCZOS)
    out = Image.new("RGBA", (128, 128), WHITE)
    out.putalpha(m)
    out.save(os.path.join(HERE, "Trophy.png"))


def rough_trophy():
    sys.argv = ["x", HERE, os.path.join(HERE, "_sheet.png")]
    source = open(os.path.join(HERE, "..", "lobby-icons", "make_icons.py"), encoding="utf8").read()
    scope = {}
    exec(source.split("for name, fn in [")[0], scope)
    scope["save"](scope["rough"](trophy_mask(1024), 9, 2), "HudTrophy")


moon()
warning()
perfect()
wrench()
clock()
trophy()
rough_trophy()
names = ["Trophy", "Nights", "Anomalies", "Perfect", "Cars", "Playtime", "HudTrophy"]
sheet = Image.new("RGBA", (140 * len(names), 140), (21, 21, 21, 255))
for i, n in enumerate(names):
    im = Image.open(os.path.join(HERE, n + ".png")).resize((128, 128))
    sheet.alpha_composite(im, (6 + i * 140, 6))
sheet.save(sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "_sheet.png"))
