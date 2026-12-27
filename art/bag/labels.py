from PIL import Image, ImageDraw, ImageFont
import random, os, math
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img") + "/"; os.makedirs(D, exist_ok=True)
F = "C:/Windows/Fonts/"; B, BK, TY = "arialbd.ttf", "ariblk.ttf", "courbd.ttf"
def f(n, s): return ImageFont.truetype(F + n, s)
def grit(im, a):
    p = im.load(); random.seed(3)
    for y in range(im.size[1]):
        for x in range(im.size[0]): r = random.randint(-a, a); p[x, y] = tuple(max(0, min(255, v + r)) for v in p[x, y])
    return im
def new(w, h, c): im = Image.new("RGB", (w, h), c); return im, ImageDraw.Draw(im)
def flame(d, x, y, s, a=(255, 150, 30), b=(255, 226, 110)):
    d.polygon([(x + px * s, y + py * s) for px, py in ((0, -1), (.30, -.45), (.42, -.62), (.62, .05), (.50, .62), (0, .92), (-.50, .62), (-.62, .10), (-.34, -.30), (-.20, -.12))], fill=a); d.polygon([(x + px * s, y + py * s) for px, py in ((.02, -.25), (.30, .28), (.22, .66), (0, .80), (-.22, .66), (-.28, .30))], fill=b)
im, d = new(512, 700, (232, 184, 42)); d.rectangle((0, 0, 512, 150), fill=(30, 30, 32)); d.text((256, 76), "TIRE", font=f(BK, 124), fill=(240, 196, 60), anchor="mm"); d.text((256, 220), "PATCH KIT", font=f(BK, 80), fill=(30, 30, 32), anchor="mm")
d.ellipse((96, 300, 416, 620), fill=(34, 34, 36)); d.ellipse((180, 384, 332, 536), fill=(232, 184, 42)); d.rounded_rectangle((286, 530, 492, 660), 22, fill=(200, 38, 28)); d.text((389, 594), "FIX", font=f(BK, 78), fill=(255, 255, 255), anchor="mm"); grit(im, 5).save(D + "patch.png")
im, d = new(1024, 512, (24, 28, 36))
for x in (0, 512, 1024):
    d.polygon([(x + a * 1.05, y) for a, y in ((44, 168), (-74, 326), (-6, 326), (-50, 470), (86, 284), (12, 284), (74, 168))], fill=(110, 230, 70)); d.text((x, 100), "VOLT", font=f(BK, 100), fill=(245, 245, 245), anchor="mm")
d.rectangle((0, 0, 1024, 26), fill=(110, 230, 70)); d.rectangle((0, 486, 1024, 512), fill=(110, 230, 70)); im.save(D + "can.png")
im, d = new(512, 660, (28, 112, 60)); random.seed(5)
for _ in range(54):
    x, y = random.randint(0, 30) * 16, random.randint(0, 40) * 16; q = [(x, y)]
    for _ in range(4): x += random.choice((-64, 0, 64, 32)); y += random.choice((-48, 0, 48, 64)); q.append((x, y))
    d.line(q, fill=(78, 176, 104), width=6); d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(222, 184, 88))
im.save(D + "pcb.png")
im, d = new(300, 300, (28, 29, 33)); d.text((150, 118), "SCAN", font=f(BK, 88), fill=(240, 240, 236), anchor="mm"); d.text((150, 206), "CHIP", font=f(BK, 72), fill=(110, 230, 120), anchor="mm"); d.ellipse((18, 18, 46, 46), fill=(90, 92, 98)); im.save(D + "ic.png")
im, d = new(512, 360, (200, 26, 20)); d.text((256, 112), "JUMP", font=f(BK, 146), fill=(250, 250, 246), anchor="mm"); d.text((256, 244), "PACK 12V", font=f(BK, 82), fill=(252, 214, 74), anchor="mm"); im.save(D + "jump.png")
im, d = new(420, 240, (238, 230, 208)); d.rectangle((8, 8, 412, 232), outline=(60, 50, 40), width=9); d.text((210, 120), "SALT", font=f(BK, 134), fill=(46, 38, 30), anchor="mm"); grit(im, 6).save(D + "salt.png")
W, H = 768, 700; im, d = new(W, H, (206, 32, 24))
d.rectangle((0, 70, W, 560), fill=(244, 240, 228)); t = Image.new("RGB", (366, 140), (244, 240, 228)); ImageDraw.Draw(t).text((183, 66), "FLARE", font=f(BK, 104), fill=(206, 32, 24), anchor="mm"); t = t.rotate(90, expand=True)
for x in (0, 384, 768): im.paste(t, (x - 70, 188)); flame(d, x, 132, 54)
d.rectangle((0, 56, W, 72), fill=(30, 30, 32)); d.rectangle((0, 558, W, 574), fill=(30, 30, 32)); im.save(D + "flare.png")
S = 600; im, d = new(S, S, (214, 176, 92)); d.ellipse((6, 6, S - 6, S - 6), fill=(246, 240, 222), outline=(120, 90, 40), width=8); c = S / 2
for i in range(60):
    a = math.radians(i * 6 - 90); r0, w = (232, 9) if i % 5 == 0 else (250, 4); d.line((c + math.cos(a) * r0, c + math.sin(a) * r0, c + math.cos(a) * 270, c + math.sin(a) * 270), fill=(40, 34, 28), width=w)
for i in range(1, 13): a = math.radians(i * 30 - 90); d.text((c + math.cos(a) * 192, c + math.sin(a) * 192), str(i), font=f(BK, 66), fill=(36, 30, 26), anchor="mm")
def hand(deg, l, w, col): a = math.radians(deg - 90); n = a + math.pi / 2; d.polygon([(c + math.cos(n) * w - math.cos(a) * 36, c + math.sin(n) * w - math.sin(a) * 36), (c + math.cos(a) * l, c + math.sin(a) * l), (c - math.cos(n) * w - math.cos(a) * 36, c - math.sin(n) * w - math.sin(a) * 36)], fill=col)
hand(305, 140, 15, (24, 22, 22)); hand(60, 214, 11, (24, 22, 22)); d.ellipse((c - 18, c - 18, c + 18, c + 18), fill=(176, 30, 24)); im.save(D + "dial.png")
im, d = new(900, 520, (30, 31, 35)); d.rounded_rectangle((250, 40, 650, 480), 10, fill=(240, 234, 214)); d.rectangle((250, 40, 650, 130), fill=(196, 34, 26)); d.ellipse((276, 62, 322, 108), fill=(255, 255, 255)); d.text((486, 86), "REC", font=f(BK, 70), fill=(255, 255, 255), anchor="mm"); d.text((450, 220), "CCTV", font=f(BK, 128), fill=(30, 30, 32), anchor="mm"); d.text((450, 350), "FILM", font=f(BK, 120), fill=(30, 30, 32), anchor="mm")
for y in (426, 452): d.line((276, y, 624, y), fill=(150, 144, 130), width=4)
for x in (136, 764):
    d.rounded_rectangle((x - 100, 110, x + 100, 410), 12, fill=(12, 12, 14)); d.ellipse((x - 86, 174, x + 86, 346), fill=(74, 58, 44)); d.ellipse((x - 50, 210, x + 50, 310), fill=(236, 234, 228))
    for k in range(6): a = k * math.pi / 3; d.line((x + math.cos(a) * 24, 260 + math.sin(a) * 24, x + math.cos(a) * 44, 260 + math.sin(a) * 44), fill=(40, 40, 44), width=11)
    d.ellipse((x - 22, 238, x + 22, 282), fill=(20, 20, 22))
im.save(D + "tape.png")
im, d = new(300, 130, (222, 180, 84)); d.rectangle((6, 6, 294, 124), outline=(130, 92, 30), width=7); d.text((150, 64), "LUCK", font=f(BK, 88), fill=(70, 44, 12), anchor="mm"); im.save(D + "luck.png")
ITEMS = {"TirePatch": ("PATCH", "TIRE PATCH KIT", "Fixes a flat tire without swapping the wheel."), "DiagnosticChip": ("CHIP", "DIAGNOSTIC CHIP", "One instant scan of a car."), "JumpPack": ("JUMP", "JUMP PACK", "Finishes a dead battery job in one step."), "SaltPouch": ("SALT", "SALT POUCH", "Throw it to drive a lurker back once."), "EnergyDrink": ("DRINK", "ENERGY DRINK", "Walk 30% faster for 20 seconds."), "Flare": ("FLARE", "FLARE", "Lights the area around you for 60 seconds."), "PocketWatch": ("WATCH", "POCKET WATCH", "Tells you how many wrong customers are left tonight."), "CctvFilm": ("FILM", "CCTV FILM", "Replay the last 10 seconds of a camera once."), "LuckyCharm": ("CHARM", "LUCKY CHARM", "+50% coins from the shift you use it in.")}
if __name__ == "__main__":
    import textwrap
    for i, (n, (s, t, x)) in enumerate(ITEMS.items()):
        for lit in (0, 1):
            im, d = new(520, 170, (240, 196, 74) if lit else (214, 204, 174)); d.text((22, 12), s, font=f(BK, 76), fill=(28, 26, 22)); d.text((22, 110), "KEY " + str(5 + i % 5), font=f(B, 44), fill=(96, 84, 60)); d.text((500, 82), "x" + str(1 + i * 2 % 5), font=f(BK, 66), fill=(150, 34, 24) if lit else (60, 54, 44), anchor="ra"); grit(im, 7).save(D + "tag_" + n + ("_lit" if lit else "") + ".png")
        im, d = new(1200, 330, (222, 211, 180)); d.text((46, 26), t, font=f(BK, 84), fill=(34, 30, 25)); d.text((1150, 44), str(1 + i * 2 % 5) + " LEFT", font=f(BK, 60), fill=(150, 34, 24), anchor="ra"); d.line((46, 146, 1154, 146), fill=(34, 30, 25), width=5)
        for k, l in enumerate(textwrap.wrap(x, 32)): d.text((46, 170 + k * 66), l, font=f(TY, 56), fill=(54, 48, 40))
        grit(im, 5).save(D + "card_" + n + ".png")
