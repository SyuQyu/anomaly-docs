from PIL import Image, ImageDraw

S = 4
W = 128 * S
LINE = 7 * S
WHITE = (255, 255, 255, 255)


def canvas():
    img = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    return img, ImageDraw.Draw(img)


def finish(img, name):
    img.resize((128, 128), Image.LANCZOS).save(name)


def coins():
    img, d = canvas()
    for top in (300, 230, 160, 90):
        d.ellipse((112, top, 400, top + 100), fill=(0, 0, 0, 0))
        d.rectangle((112, top + 50, 400, top + 120), fill=(0, 0, 0, 0))
        d.arc((112, top + 20, 400, top + 120), 0, 180, fill=WHITE, width=LINE)
        d.line((112, top + 50, 112, top + 70), fill=WHITE, width=LINE)
        d.line((400, top + 50, 400, top + 70), fill=WHITE, width=LINE)
        d.ellipse((112, top, 400, top + 100), outline=WHITE, width=LINE)
    d.ellipse((216, 116, 296, 164), outline=WHITE, width=LINE // 2)
    finish(img, "Coins.png")


def drink():
    img, d = canvas()
    d.rounded_rectangle((168, 96, 344, 430), radius=34, outline=WHITE, width=LINE)
    d.line((168, 150, 344, 150), fill=WHITE, width=LINE)
    d.line((168, 378, 344, 378), fill=WHITE, width=LINE)
    d.line((226, 70, 286, 70), fill=WHITE, width=LINE)
    bolt = [(276, 178), (214, 272), (256, 272), (232, 352), (300, 246), (258, 246), (288, 178)]
    d.polygon(bolt, fill=WHITE)
    finish(img, "EnergyDrink.png")


def flare():
    img, d = canvas()
    d.line((140, 400, 320, 200), fill=WHITE, width=LINE * 2)
    d.line((120, 422, 150, 390), fill=WHITE, width=LINE * 3)
    d.line((300, 222, 336, 182), fill=(0, 0, 0, 0), width=LINE)
    cx, cy = 352, 164
    for dx, dy in ((0, -1), (1, -1), (1, 0), (1, 1), (-1, -1), (0, 1), (-1, 0)):
        d.line((cx + dx * 34, cy + dy * 34, cx + dx * 84, cy + dy * 84), fill=WHITE, width=LINE)
    d.ellipse((cx - 22, cy - 22, cx + 22, cy + 22), fill=WHITE)
    finish(img, "Flare.png")


def ticket():
    img, d = canvas()
    x0, y0, x1, y1 = 76, 150, 436, 362
    d.rectangle((x0, y0, x1, y1), outline=WHITE, width=LINE)
    r = 34
    cy = (y0 + y1) // 2
    for cx in (x0, x1):
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(0, 0, 0, 0))
        d.arc((cx - r, cy - r, cx + r, cy + r), 270 if cx == x0 else 90, 90 if cx == x0 else 270, fill=WHITE, width=LINE)
    for y in range(y0 + 22, y1 - 10, 34):
        d.line((176, y, 176, y + 16), fill=WHITE, width=LINE // 2)
    import math
    pts = []
    sx, sy = 300, cy
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rad = 64 if i % 2 == 0 else 26
        pts.append((sx + rad * math.cos(ang), sy + rad * math.sin(ang)))
    d.polygon(pts, fill=WHITE)
    finish(img, "FreePull.png")


def hazard():
    size = 64
    img = Image.new("RGBA", (size * S, size * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    n = size * S
    band = n // 4
    for k in range(-4, 8):
        o = k * band * 2
        d.polygon([(o, n), (o + band, n), (o + band + n, 0), (o + n, 0)], fill=WHITE)
    img.resize((size, size), Image.LANCZOS).save("Hazard.png")


coins()
drink()
flare()
ticket()
hazard()
