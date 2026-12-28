import sys, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
random.seed(4); W, H = 1800, 1200; F = "C:/Windows/Fonts/"; f = lambda n, s: ImageFont.truetype(F + n, s)
im = Image.new("RGB", (W, H), (222, 208, 164)); d = ImageDraw.Draw(im)
for _ in range(26000):
    x, y = random.randrange(W), random.randrange(H); c = random.randint(-9, 6); d.point((x, y), (222 + c, 208 + c, 164 + c))
INK, SOFT, PEN, RED, GREEN = (34, 31, 26), (112, 102, 80), (28, 44, 92), (158, 34, 26), (38, 96, 52)
def t(x, y, s, n="courbd.ttf", z=34, c=INK, a="la"): d.text((x, y), s, font=f(n, z), fill=c, anchor=a)
L, R = 150, W - 90
d.rectangle((L, 60, L + 82, 142), fill=INK); t(L + 41, 101, "J", z=58, c=(222, 208, 164), a="mm")
t(L + 104, 60, "JOTHEM AUTO REPAIR", z=48); t(L + 104, 112, "NIGHT SERVICE DEPARTMENT", "cour.ttf", 28, SOFT)
t(R, 60, "SHIFT REPORT", z=48, a="ra"); t(R, 112, "No. 01   Closed 00:37", "cour.ttf", 28, SOFT, "ra")
d.line((L, 166, R, 166), fill=INK, width=4)
for i, (k, val) in enumerate((("Jobs done", "3"), ("Total earned", "$478.00"), ("Reputation", "0"), ("Cases open", "0"))):
    x = L + i * 392; t(x, 192, k, "cour.ttf", 30, SOFT); t(x, 226, val, "segoescb.ttf", 50, PEN)
y = 330; d.line((L, y, R, y), fill=SOFT, width=2)
C = (L, L + 70, L + 480, L + 800, L + 1040, L + 1290)
for x, s in zip(C, ("#", "Customer", "Vehicle", "Plate", "Your call", "Pay")): t(x, y + 14, s, "cour.ttf", 28, SOFT)
for i, r in enumerate((("1", "Rahmat Siregar", "Green Saloon", "NW 3179", "Released", "$150"), ("2", "Banana Cat", "Grey Kiri", "RD 2375", "Released", "$162"), ("3", "Joko Santoso", "White Kiri", "KA 4497", "Held", "$100"))):
    yy = y + 62 + i * 66
    for j, (x, s) in enumerate(zip(C, r)): t(x, yy, s, "courbd.ttf" if j < 4 else "segoescb.ttf", 38 if j < 4 else 40, INK if j < 4 else PEN)
    d.line((L, yy + 56, R, yy + 56), fill=(180, 166, 126), width=2)
    q = L + 1480; d.line((q, yy + 20, q + 14, yy + 38), fill=GREEN, width=7); d.line((q + 14, yy + 38, q + 44, yy - 4), fill=GREEN, width=7)
d.ellipse((C[1] - 26, y + 62 + 132 - 10, C[1] + 330, y + 62 + 132 + 54), outline=RED, width=5)
y = 640; t(L, y, "Shift notes", "cour.ttf", 30, SOFT)
for i, s in enumerate(("Joko: plate did not match the order. Car", "flashed its lights with the engine off.", "Held 1 car. Dispatch paid $80 + $20 polish.", "Cleaning $60.  Shop: 2 sales, $66.")): t(L, y + 42 + i * 56, s, "segoesc.ttf", 38, PEN)
t(R, y, "Total payment", "cour.ttf", 30, SOFT, "ra"); t(R, y + 36, "$412.00", "segoescb.ttf", 74, PEN, "ra")
st = Image.new("RGBA", (620, 210), (0, 0, 0, 0)); q = ImageDraw.Draw(st); q.rounded_rectangle((8, 8, 612, 202), 16, outline=GREEN + (225,), width=11); q.text((310, 70), "NIGHT 1", font=f("courbd.ttf", 62), fill=GREEN + (225,), anchor="mm"); q.text((310, 140), "CLEARED", font=f("courbd.ttf", 82), fill=GREEN + (225,), anchor="mm")
px = st.load()
for _ in range(9000):
    a, b = random.randrange(620), random.randrange(210); p = px[a, b]; px[a, b] = p[:3] + (p[3] // 3,)
st = st.rotate(9, expand=True, resample=Image.BICUBIC); im.paste(st, (R - 610, 800), st)
d.line((L, 1072, R, 1072), fill=SOFT, width=2); t(L, 1096, "[C] CASE FILES", z=40); t(R, 1096, "[E] NEXT NIGHT", z=40, a="ra")
im.save(sys.argv[1])
