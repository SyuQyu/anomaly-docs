import os
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)) + "/out/"
N = ["AllClasses", "DoubleCoins", "DoubleXp", "ExtraSlot", "SecondWind", "WorkshopTycoon", "NightOwl", "VipCar"]
C = [(224, 77, 116), (236, 190, 62), (66, 162, 231), (158, 61, 248), (242, 125, 72), (55, 173, 98), (84, 97, 235), (224, 77, 116)]
s = Image.new("RGB", (1480, 860), (30, 30, 30))
for i, n in enumerate(N):
    p = HERE + "raw_Pass" + n + ".png"
    if os.path.exists(p):
        im = Image.open(p).convert("RGBA")
        for size, box, at in ((340, 360, (i % 4 * 370, i // 4 * 370)), (88, 110, (i * 130, 745))):
            b = Image.new("RGB", (box, box), C[i])
            a = im.resize((size, size), Image.LANCZOS)
            b.paste(a, ((box - size) // 2,) * 2, a)
            s.paste(b, at)
s.save(HERE + "check.png")
