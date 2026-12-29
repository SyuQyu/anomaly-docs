from labels import *
W, H = 854, 380; im, d = new(W, H, (176, 208, 214)); p = im.load()
for x in range(W):
    a = ((x / W * 2) % 1) * 2 * math.pi; k = .80 + .20 * math.cos(a)
    for y in range(H): p[x, y] = tuple(int(c * k) for c in (184, 218, 224))
for cx in (0, W // 2, W):
    d.rectangle((cx - 78, 0, cx - 58, H), fill=(240, 250, 250)); d.rectangle((cx + 82, 0, cx + 90, H), fill=(222, 240, 242)); q = [(cx + 17 * math.sin(y / 15), y) for y in range(0, H + 1, 3)]
    d.line(q, fill=(110, 70, 32), width=12, joint="curve")
d.rectangle((0, 112, W, 268), fill=(196, 34, 26)); d.rectangle((0, 112, W, 122), fill=(246, 240, 226)); d.rectangle((0, 258, W, 268), fill=(246, 240, 226))
for cx in (0, W // 2, W): d.text((cx, 189), "FUSE", font=f(BK, 100), fill=(255, 255, 255), anchor="mm")
im.save(D + "fuse.png")
im, d = new(400, 180, (30, 30, 32)); d.rectangle((8, 8, 392, 172), outline=(240, 196, 60), width=8); d.text((200, 58), "DOOR", font=f(BK, 74), fill=(240, 196, 60), anchor="mm"); d.text((200, 124), "WEDGE", font=f(BK, 74), fill=(255, 255, 255), anchor="mm"); im.save(D + "wedge.png")
S = 400; im, d = new(S, S, (14, 16, 20)); c = S / 2
for r, col in ((196, (26, 28, 34)), (160, (14, 20, 34)), (132, (24, 48, 88)), (96, (32, 78, 136)), (58, (16, 30, 58))): d.ellipse((c - r, c - r, c + r, c + r), fill=col)
d.ellipse((104, 88, 176, 154), fill=(214, 236, 250)); d.ellipse((238, 246, 276, 282), fill=(112, 170, 214)); im.save(D + "lens.png")
im, d = new(300, 200, (248, 246, 232)); d.rectangle((6, 6, 294, 194), outline=(92, 94, 98), width=10)
for x in range(34, 280, 26): d.line((x, 14, x, 186), fill=(214, 212, 196), width=8)
d.polygon([(168, 30), (96, 112), (142, 112), (126, 172), (206, 86), (158, 86)], fill=(240, 172, 26)); im.save(D + "flash.png")
im, d = new(520, 420, (244, 241, 230)); d.rectangle((40, 36, 480, 400), fill=(64, 78, 92)); d.rectangle((40, 300, 480, 400), fill=(38, 42, 46)); d.rectangle((300, 90, 420, 300), fill=(104, 122, 134))
d.ellipse((168, 98, 272, 222), fill=(16, 16, 20)); d.polygon([(120, 400), (134, 262), (186, 214), (254, 214), (306, 262), (320, 400)], fill=(16, 16, 20)); d.ellipse((190, 146, 212, 168), fill=(236, 60, 40)); d.ellipse((228, 146, 250, 168), fill=(236, 60, 40)); grit(im, 5).save(D + "photo.png")
im, d = new(600, 60, (217, 75, 61))
for i, col in enumerate(((217, 60, 48), (242, 158, 44), (244, 208, 72), (62, 160, 92), (48, 128, 200))): d.rectangle((0, i * 12, 600, i * 12 + 12), fill=col)
im.save(D + "stripe.png")
im, d = new(420, 130, (44, 45, 50)); d.text((210, 62), "INSTANT", font=f(BK, 82), fill=(244, 240, 228), anchor="mm"); im.save(D + "snap.png")
