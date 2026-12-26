from paper import *
F = lambda s: font("SpecialElite-Regular.ttf", s); K = lambda s: font("Kalam-Regular.ttf", s); INK, DIM, RED, PEN = (43, 38, 34), (106, 93, 75), (158, 42, 32), (40, 46, 84)
def wrap(d, t, f, w):
    out = [""]
    for p in t.split(" "):
        q = (out[-1] + " " + p).strip()
        if d.textlength(q, font=f) > w: out.append(p)
        else: out[-1] = q
    return out
def stamp(im, c, t, col, s=30, rot=4):
    m = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(m); w = d.textlength(t, font=F(s)) / 2 + 14; d.rounded_rectangle([c[0] - w, c[1] - s * .72, c[0] + w, c[1] + s * .72], 6, outline=col, width=4); d.text((c[0], c[1] + 2), t, font=F(s), fill=col, anchor="mm"); im.alpha_composite(m.rotate(rot, center=c, resample=Image.BICUBIC))
def head(im, d, n, title, tab, st, col):
    x, w = TABS[n]; s = 640 / SW; d.text(((x + w / 2) * s, 30), tab, font=F(30), fill=(250, 246, 236) if n != "Notes" else INK, anchor="mm")
    l = 72 if n == "Notes" else 28; d.text((l, 104), title, font=F(36), fill=INK, anchor="lm"); d.line([(l, 132), (612, 132)], fill=INK, width=3); stamp(im, (512, 98), st, col, 26)
def sheets(st="CONTAINED", col=(47, 107, 58)):
    S = {}
    for n in TABS: S[n] = Image.new("RGBA", (640, 880), (0, 0, 0, 0))
    im = S["Evidence"]; d = ImageDraw.Draw(im); head(im, d, "Evidence", "CASE FILE #0003", "EVIDENCE", st, col)
    for i, (a, b) in enumerate((("Related order", "ORDER 0003"), ("Vehicle", "Green Fairheaven"), ("Plate", "KX 2048 MT"), ("Arrived", "11:52 PM"))): d.text((338, 168 + i * 78), a, font=F(23), fill=DIM, anchor="lm"); d.text((338, 200 + i * 78), b, font=F(29), fill=INK, anchor="lm")
    d.text((28, 506), "Observation", font=F(23), fill=DIM, anchor="lm")
    for i, t in enumerate(wrap(d, "Held vehicle confirmed irregular. Kept off the road.", F(28), 580)): d.text((28, 540 + i * 34), t, font=F(28), fill=INK, anchor="lm")
    d.text((28, 640), "Irregularities", font=F(23), fill=DIM, anchor="lm")
    for i, t in enumerate(("- No breath in the cold air", "- Somebody sat in the empty car")): d.text((28, 682 + i * 42), t, font=K(35), fill=RED, anchor="lm")
    im = S["Records"]; d = ImageDraw.Draw(im); head(im, d, "Records", "CASE FILE #0003", "RECORDS", st, col)
    for i, (a, b) in enumerate((("Related order", "ORDER 0003"), ("Customer", "Wenny Gunawan"), ("Vehicle", "Green Fairheaven"), ("Plate", "KX 2048 MT"), ("Mileage", "84,210 mi"), ("Arrived", "11:52 PM"), ("Held at", "12:40 AM"), ("Disposition", "Held"), ("Payment", "$0.00"), ("Condition", "ANOMALOUS"))): y = 211 + i * 58; d.text((40, y), a, font=F(26), fill=DIM, anchor="lm"); d.text((250, y), b, font=F(29), fill=RED if i == 9 else INK, anchor="lm")
    im = S["Notes"]; d = ImageDraw.Draw(im); head(im, d, "Notes", "CASE FILE #0003", "NOTES", st, col)
    y = 178
    for p in ("Order 0003. Wenny Gunawan brought in a Green Fairheaven, plate KX 2048 MT, at 11:52 PM. Fault on record: flat tire. Vehicle held at 12:40 AM.", "", "Held vehicle confirmed irregular. Kept off the road.", "", "- No breath in the cold air.", "- Somebody sat in the empty car."):
        for t in wrap(d, p, K(33), 530): d.text((80, y - 5), t, font=K(33), fill=PEN, anchor="lm"); y += 36
    c = Image.new("RGBA", (624, 826), (0, 0, 0, 0)); d = ImageDraw.Draw(c); d.text((60, 74), "INDEX", font=F(40), fill=INK, anchor="lm"); d.line([(56, 104), (584, 104)], fill=INK, width=3)
    for i, (a, b, s, k) in enumerate((("CASE #0001", "Red Milano, 9:14 PM", "CLOSED", DIM), ("CASE #0002", "White Kiri, 10:31 PM", "UNRESOLVED", RED), ("CASE #0003", "Green Fairheaven, 11:52 PM", "CONTAINED", (47, 107, 58)))):
        y = 128 + i * 88
        if i == 2: d.rounded_rectangle([50, y - 4, 590, y + 76], 5, fill=(250, 214, 60, 120))
        d.text((64, y + 22), a, font=F(31), fill=INK, anchor="lm"); d.text((64, y + 56), b, font=F(24), fill=DIM, anchor="lm"); d.text((580, y + 22), s, font=F(24), fill=k, anchor="rm"); d.line([(56, y + 80), (584, y + 80)], fill=(190, 176, 142), width=2)
    d.text((312, 790), "[Q / E] PAGE   [UP / DOWN] CASE   [BKSP] PUT AWAY", font=F(20), fill=DIM, anchor="mm"); S["card"] = c
    f = Image.new("RGBA", (260, 296), (0, 0, 0, 0)); d = ImageDraw.Draw(f)
    d.rectangle([18, 18, 242, 227], fill=(46, 50, 54)); d.rectangle([18, 160, 242, 227], fill=(66, 66, 64))
    q = [(-150, 30), (-150, -14), (-118, -34), (-76, -40), (-40, -86), (48, -86), (92, -40), (140, -30), (152, -6), (152, 30)]; d.polygon([(130 + a * .62, 158 + b * .62) for a, b in q], fill=(54, 116, 70)); d.polygon([(130 + a * .62, 158 + b * .62) for a, b in ((-62, -42), (-34, -78), (44, -78), (76, -42))], fill=(20, 26, 32))
    for a in (-88, 88): d.ellipse([130 + a * .62 - 20, 156, 130 + a * .62 + 20, 196], fill=(18, 18, 20), outline=(150, 150, 150), width=4)
    d.text((130, 262), "Bay 1, 11:52 PM", font=K(30), fill=PEN, anchor="mm"); S["photo"] = f
    for k, v in S.items(): v.resize((v.size[0] * 2, v.size[1] * 2), Image.LANCZOS).save(D + "/img/m_" + k + ".png")
sheets()
