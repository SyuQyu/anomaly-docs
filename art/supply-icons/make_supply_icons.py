import math
from PIL import Image, ImageDraw

S = 4
W = 128 * S
LINE = 7 * S
WHITE = (255, 255, 255, 255)
CLEAR = (0, 0, 0, 0)


def canvas():
    img = Image.new("RGBA", (W, W), CLEAR)
    return img, ImageDraw.Draw(img)


def finish(img, name):
    img.resize((128, 128), Image.LANCZOS).save(name)


def ring(d, cx, cy, r, width=LINE):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=WHITE, width=width)


def tire_patch():
    img, d = canvas()
    cx, cy = 256, 256
    ring(d, cx, cy, 180)
    ring(d, cx, cy, 92)
    for i in range(12):
        a = i * math.pi / 6
        d.line((cx + 136 * math.cos(a), cy + 136 * math.sin(a), cx + 166 * math.cos(a), cy + 166 * math.sin(a)), fill=WHITE, width=LINE)
    d.rounded_rectangle((300, 300, 440, 440), radius=18, fill=CLEAR)
    d.rounded_rectangle((300, 300, 440, 440), radius=18, outline=WHITE, width=LINE)
    d.line((340, 370, 400, 370), fill=WHITE, width=LINE)
    d.line((370, 340, 370, 400), fill=WHITE, width=LINE)
    finish(img, "TirePatch.png")


def chip():
    img, d = canvas()
    d.rounded_rectangle((146, 146, 366, 366), radius=26, outline=WHITE, width=LINE)
    d.rounded_rectangle((206, 206, 306, 306), radius=12, fill=WHITE)
    for k in range(4):
        t = 186 + k * 46
        d.line((t, 146, t, 92), fill=WHITE, width=LINE)
        d.line((t, 366, t, 420), fill=WHITE, width=LINE)
        d.line((146, t, 92, t), fill=WHITE, width=LINE)
        d.line((366, t, 420, t), fill=WHITE, width=LINE)
    finish(img, "DiagnosticChip.png")


def jump_pack():
    img, d = canvas()
    d.rounded_rectangle((96, 168, 416, 400), radius=30, outline=WHITE, width=LINE)
    d.rectangle((140, 128, 196, 168), fill=WHITE)
    d.rectangle((316, 128, 372, 168), fill=WHITE)
    d.line((144, 252, 196, 252), fill=WHITE, width=LINE)
    d.line((170, 226, 170, 278), fill=WHITE, width=LINE)
    d.line((316, 252, 368, 252), fill=WHITE, width=LINE)
    d.line((198, 330, 314, 330), fill=WHITE, width=LINE)
    finish(img, "JumpPack.png")


def salt_pouch():
    img, d = canvas()
    body = [(176, 196), (336, 196), (404, 300), (404, 380), (366, 430), (146, 430), (108, 380), (108, 300)]
    d.polygon(body, outline=WHITE, width=LINE)
    d.line((176, 196, 336, 196), fill=WHITE, width=LINE)
    d.polygon([(196, 196), (316, 196), (346, 112), (166, 112)], outline=WHITE, width=LINE)
    d.line((150, 168, 362, 168), fill=WHITE, width=LINE)
    for x, y in ((206, 316), (256, 352), (306, 316), (232, 392), (284, 392)):
        d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=WHITE)
    finish(img, "SaltPouch.png")


def pocket_watch():
    img, d = canvas()
    cx, cy = 256, 288
    ring(d, cx, cy, 160)
    d.rectangle((228, 98, 284, 128), fill=WHITE)
    ring(d, 256, 72, 28, LINE // 1)
    for i in range(12):
        a = i * math.pi / 6
        r0 = 120 if i % 3 == 0 else 132
        d.line((cx + r0 * math.cos(a), cy + r0 * math.sin(a), cx + 146 * math.cos(a), cy + 146 * math.sin(a)), fill=WHITE, width=LINE)
    d.line((cx, cy, cx, cy - 92), fill=WHITE, width=LINE)
    d.line((cx, cy, cx + 70, cy + 34), fill=WHITE, width=LINE)
    d.ellipse((cx - 16, cy - 16, cx + 16, cy + 16), fill=WHITE)
    finish(img, "PocketWatch.png")


def cctv_film():
    img, d = canvas()
    for cx in (176, 336):
        ring(d, cx, 196, 84)
        ring(d, cx, 196, 20)
        for i in range(4):
            a = i * math.pi / 2 + math.pi / 4
            d.ellipse((cx + 48 * math.cos(a) - 14, 196 + 48 * math.sin(a) - 14, cx + 48 * math.cos(a) + 14, 196 + 48 * math.sin(a) + 14), fill=WHITE)
    d.rounded_rectangle((96, 296, 416, 432), radius=22, outline=WHITE, width=LINE)
    for k in range(5):
        x = 130 + k * 64
        d.rectangle((x, 318, x + 28, 340), fill=WHITE)
        d.rectangle((x, 388, x + 28, 410), fill=WHITE)
    finish(img, "CctvFilm.png")


def lucky_charm():
    img, d = canvas()
    cx, cy = 248, 228
    for i in range(4):
        a = i * math.pi / 2
        for side in (-1, 1):
            b = a + side * 0.42
            px, py = cx + 92 * math.cos(b), cy + 92 * math.sin(b)
            d.ellipse((px - 52, py - 52, px + 52, py + 52), fill=WHITE)
    for i in range(4):
        a = i * math.pi / 2 + math.pi / 4
        d.line((cx, cy, cx + 160 * math.cos(a), cy + 160 * math.sin(a)), fill=CLEAR, width=LINE)
    d.ellipse((cx - 26, cy - 26, cx + 26, cy + 26), fill=WHITE)
    d.line([(cx + 2, cy + 120), (cx + 22, cy + 190), (cx + 74, cy + 246)], fill=WHITE, width=LINE + 4, joint="curve")
    finish(img, "LuckyCharm.png")


tire_patch()
chip()
jump_pack()
salt_pouch()
pocket_watch()
cctv_film()
lucky_charm()
