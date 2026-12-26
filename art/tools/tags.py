from decals import *
def tag(name, t, lit=False, dim=False):
    w, h = 620, 150; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = font("consolab.ttf", 118); tw = d.textlength(t, font=f) + 60; bg = (242, 193, 78) if lit else (20, 20, 21); fg = (20, 20, 21) if lit else (232, 230, 220)
    d.rounded_rectangle([(w - tw) / 2, 4, (w + tw) / 2, h - 4], 10, fill=bg); mid(d, (w / 2, h / 2 + 4), t, f, fg); im.save(D + "/tag_" + name + ".png")
def card(name, a, b):
    im = Image.new("RGBA", (1600, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im); mid(d, (800, 92), a, font("consolab.ttf", 150), (244, 240, 226)); mid(d, (800, 210), b, font("consolab.ttf", 74), (242, 193, 78)); im.save(D + "/card_" + name + ".png")
for i, n in enumerate(("GAUGE", "SCAN", "JACK", "WRENCH")): tag(n, f"{i+1} {n}"); tag(n + "_lit", f"{i+1} {n}", True)
tag("BROOM", "BROOM"); tag("OIL", "OIL KIT")
card("scan", "SCANNER", "RELEASE Q TO TAKE"); card("pick", "TOOLBOX", "POINT AT A TOOL"); card("wrench", "WRENCH", "RELEASE Q TO TAKE"); card("gauge", "TIRE GAUGE", "RELEASE Q TO TAKE")
