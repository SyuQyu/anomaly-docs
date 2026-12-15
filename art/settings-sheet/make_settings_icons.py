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


def speaker_body(d):
    d.polygon([(96, 200), (170, 200), (262, 116), (262, 396), (170, 312), (96, 312)], fill=WHITE)


def speaker():
    img, d = canvas()
    speaker_body(d)
    d.arc((236, 186, 336, 326), -50, 50, fill=WHITE, width=LINE)
    d.arc((240, 128, 412, 384), -50, 50, fill=WHITE, width=LINE)
    finish(img, "Speaker.png")


def monitor():
    img, d = canvas()
    d.rectangle((70, 96, 442, 338), outline=WHITE, width=LINE * 2)
    d.rectangle((226, 338, 286, 400), fill=WHITE)
    d.rectangle((160, 396, 352, 424), fill=WHITE)
    finish(img, "Monitor.png")


def gamepad():
    img, d = canvas()
    d.rounded_rectangle((70, 160, 442, 352), radius=90, fill=WHITE)
    d.ellipse((86, 260, 206, 420), fill=WHITE)
    d.ellipse((306, 260, 426, 420), fill=WHITE)
    d.rectangle((136, 236, 156, 300), fill=CLEAR)
    d.rectangle((114, 258, 178, 278), fill=CLEAR)
    for cx, cy in ((340, 236), (372, 268), (340, 300), (308, 268)):
        d.ellipse((cx - 13, cy - 13, cx + 13, cy + 13), fill=CLEAR)
    finish(img, "Gamepad.png")


def wind():
    img, d = canvas()
    d.line((70, 200, 330, 200), fill=WHITE, width=LINE)
    d.arc((290, 120, 370, 200), -180, 90, fill=WHITE, width=LINE)
    d.line((70, 280, 400, 280), fill=WHITE, width=LINE)
    d.line((110, 360, 300, 360), fill=WHITE, width=LINE)
    d.arc((260, 360, 340, 440), 270, 540, fill=WHITE, width=LINE)
    finish(img, "Wind.png")


def sliders():
    img, d = canvas()
    for y, x in ((140, 320), (256, 180), (372, 280)):
        d.line((80, y, 432, y), fill=WHITE, width=LINE)
        d.rectangle((x - 26, y - 40, x + 26, y + 40), fill=WHITE)
    finish(img, "Sliders.png")


def motion():
    img, d = canvas()
    d.rectangle((250, 150, 430, 362), outline=WHITE, width=LINE * 2)
    for y, x0 in ((190, 150), (256, 80), (322, 150)):
        d.line((x0, y, 210, y), fill=WHITE, width=LINE)
    finish(img, "Motion.png")


def eye():
    img, d = canvas()
    pts = []
    for i in range(0, 361, 6):
        a = math.radians(i)
        pts.append((256 + 190 * math.cos(a), 256 + 110 * math.sin(a) * (1 - 0.35 * abs(math.cos(a)))))
    d.line(pts + [pts[0], pts[1]], fill=WHITE, width=LINE, joint="curve")
    d.ellipse((196, 196, 316, 316), fill=WHITE)
    d.ellipse((238, 238, 274, 274), fill=CLEAR)
    finish(img, "Eye.png")


def calendar():
    img, d = canvas()
    d.rectangle((86, 110, 426, 420), outline=WHITE, width=LINE)
    d.rectangle((86, 110, 426, 180), fill=WHITE)
    for x in (170, 342):
        d.rectangle((x - 12, 70, x + 12, 140), fill=WHITE)
    for row in range(3):
        for col in range(4):
            x = 130 + col * 74
            y = 220 + row * 64
            d.rectangle((x, y, x + 36, y + 32), fill=WHITE)
    finish(img, "Calendar.png")


def check():
    img, d = canvas()
    d.line([(96, 270), (204, 380), (420, 140)], fill=WHITE, width=LINE * 3, joint="curve")
    finish(img, "Check.png")


for make in (speaker, monitor, gamepad, wind, sliders, motion, eye, calendar, check):
    make()
