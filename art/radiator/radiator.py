import os, sys; D0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D0, "..", "tools"))
import kit; from kit import *
kit.D = D0; kit.FLAT |= {"img:max", "img:min"}
COL.update({"plas": ((40, 42, 47), "rubber"), "plasold": ((66, 58, 50), "rubber"), "alu": ((200, 204, 210), "metal"), "aluold": ((136, 116, 94), "metal"), "rust": ((122, 70, 38), "paint"), "ooze": ((92, 206, 74), "rubber"), "crack": ((8, 8, 8), "rubber"), "hose": ((30, 31, 34), "rubber"),
            "hoserib": ((44, 46, 50), "rubber"), "jug": ((52, 168, 92), "rubber"), "jugcap": ((238, 238, 232), "rubber"), "capy": ((240, 186, 24), "rubber"), "capk": ((32, 33, 36), "rubber"), "seat": ((26, 27, 30), "rubber"), "bush": ((58, 60, 66), "rubber"), "steelb": ((150, 154, 160), "metal")})
NX, NA = 1.30, math.radians(66); ND = V(0, math.sin(NA), -math.cos(NA)); NB = V(0, -.16, -.12); NL = .52; HR = .150; RX_ = 2.36
def rr(w, h, r, n=4):
    q = []
    for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)): q += [(sx * (w / 2 - r) + math.cos(math.radians(a + 90 * i / n)) * r, sy * (h / 2 - r) + math.sin(math.radians(a + 90 * i / n)) * r) for i in range(n + 1)]
    return q
SIDE = Matrix.Rotation(math.pi / 2, 4, "Y")
def radiator(old):
    t = Tool("RadiatorOld" if old else "RadiatorNew"); pl, al, br = ("plasold", "aluold", "rust") if old else ("plas", "alu", "steelb"); W = 3.9
    for y, h, d in ((-.24, .48, .66), (-2.44, .36, .60)):
        t.plate([rr(d, h, .13)], W, pl, Matrix.Translation(V(0, y, 0)) @ SIDE, .035, 2)
        for i in range(14): x = -W / 2 + .15 + i * (W - .30) / 13; t.box(V(x, y - .015, 0), (.055, h * .80, d + .045), pl, .012)
        lip = y - h / 2 + .02 if y > -1 else y + h / 2 - .02; t.box(V(0, lip, 0), (W + .06, .10, d + .07), al, .015)
    t.box(V(0, -1.375, 0), (W, 1.80, .30), al)
    for s in (1, -1): t.decal(V(0, -1.375, .153 * s), W, 1.80, "img:finsold" if old else "img:finsnew", None if s > 0 else Matrix.Rotation(math.pi, 4, "Y"))
    for s in (1, -1):
        t.box(V(s * 2.02, -1.36, 0), (.14, 2.30, .46), br, .02); t.lathe([(.10, 0), (.135, .03), (.135, 2.17), (.10, 2.20)], br, V(s * RX_, -2.44, 0), (0, 1, 0), 16)
        for yy in (-.44, -2.26): t.box(V(s * (RX_ - .14), yy, 0), (.24, .16, .13), br, .02)
        t.cyl(V(s * 1.45, -2.60, 0), V(s * 1.45, -2.80, 0), .12, pl, r2=.10, n=14, bevel=.02)
        b = V(s * NX, 0, 0) + NB; t.lathe([(.205, -.02), (.200, .10), (.165, .13), (.130, .16), (.128, NL - .09), (.146, NL - .07), (.146, NL - .03), (.126, NL), (.090, NL), (.088, NL - .22), (0, NL - .22)], pl, b, ND, 20, caps=False)
    if old:
        z = .335; P = [(.10, .02), (.17, -.07), (.13, -.13), (.24, -.24), (.20, -.30), (.29, -.42)]; bm = bmesh.new(); L = [bm.verts.new((x - .012 - .016 * (i in (2, 3)), y, z + .042)) for i, (x, y) in enumerate(P)]; Q = [bm.verts.new((x + .012 + .022 * (i in (2, 3)), y - .01, z + .042)) for i, (x, y) in enumerate(P)]
        [bm.faces.new((L[i + 1], Q[i + 1], Q[i], L[i])) for i in range(5)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); t.add(bm, "crack")
        for x, y, r, k in ((.23, -.27, .052, 1.5), (.30, -.44, .060, 1.3), (.27, -.60, .042, 2.6), (.20, -.40, .034, 1.6), (.34, -.72, .030, 2.2)): t.lathe([(r * math.sin(a), -r * math.cos(a)) for a in [math.pi * i / 7 for i in range(8)]], "ooze", V(x, y, z + (.03 if y > -.5 else -.15 + .0)), (0, 1, 0), 10, squash=(1, k, .55))
        t.decal(V(-.86, -.235, .3585), 1.05, .33, "img:hot")
    else: t.decal(V(0, -.235, .3585), 1.06, .33, "img:newlab")
    return t
def hose(s):
    t = Tool("HoseLeft" if s < 0 else "HoseRight"); e = V(s * NX, 0, 0) + NB + ND * (NL - .20); q = [e, e + ND * .35, e + ND * .72, e + ND * 1.04 + V(-s * .02, 0, -.03), e + V(-s * .10, 1.14, -.86), e + V(-s * .26, .98, -1.34), e + V(-s * .42, .55, -1.76), e + V(-s * .50, .10, -2.05), e + V(-s * .52, -.30, -2.30)]
    n = 60; rib = lambda u: HR + (.012 * math.sin(u * 190) if .34 < u < .86 else 0); t.tube(q, rib, "hose", 16, 14); t.lathe([(HR + .012, 0), (HR + .012, .30), (HR, .33)], "hoserib", e, ND, 18); t.lathe([(.105, -.004), (.10, .10), (0, .10)], "crack", e, ND, 14, caps=False)
    c = e + ND * .13; t.lathe([(HR + .014, 0), (HR + .026, .004), (HR + .026, .085), (HR + .014, .09)], "steelb", c, ND, 24, caps=False); R3 = V(0, 1, 0).rotation_difference(ND).to_matrix(); u = R3 @ V(0, 0, 1); u = (V(0, 1, 0) - ND * ND.y).normalized()
    B = Matrix((V(1, 0, 0), ND, V(1, 0, 0).cross(ND))).transposed(); t.box(c + ND * .045 + u * (HR + .055), (.15, .10, .075), "steelb", .012, 1, B); a = c + ND * .045 + u * (HR + .060); t.cyl(a + V(.07 * -s, 0, 0), a + V(.145 * -s, 0, 0), .048, "alu", n=6, bevel=.006); return t
def tank_shape(g=0.0, top=.62, low=-.62):
    w, d = 1.50 - 2 * g, 1.12 - 2 * g; rows = []
    for y, k in ((low + g, .90), (low + g + .05, .97), (low + .16, 1), (0, 1), (top - .16, 1), (top - .05, .95), (top - g, .84)): rows.append((y, [(x * k, z * k) for x, z in rr(w, d, .24 - g, 5)]))
    return rows
def loft(t, rows, mat, cap=True):
    bm = bmesh.new(); R = [[bm.verts.new((x, y, z)) for x, z in q] for y, q in rows]
    for a, b in zip(R, R[1:]):
        for i in range(len(a)): j = (i + 1) % len(a); bm.faces.new((a[i], a[j], b[j], b[i]))
    if cap: bm.faces.new(R[0]); bm.faces.new(R[-1][::-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); t.add(bm, mat)
def tank():
    t = Tool("CoolantTank"); loft(t, tank_shape(), "jugcap"); t.lathe([(.36, .58), (.36, .74), (.33, .76), (.30, .76), (.30, .60)], "jugcap", (0, 0, 0), (0, 1, 0), 28, caps=False); t.box(V(0, -.005, 0), (1.545, .05, 1.165), "jugcap", .02)
    for s in (1, -1): t.box(V(s * .84, -.02, 0), (.22, .09, .34), "jugcap", .02)
    return t
def marks():
    t = Tool("TankMarks"); [t.decal(V(.30, y, .568), .56, .19, m) for y, m in ((.26, "img:max"), (-.30, "img:min"))]; return t
def liquid():
    t = Tool("TankLiquid"); w, d = 1.44, 1.06; loft(t, [(0, [(x * .93, z * .93) for x, z in rr(w, d, .21, 5)]), (.08, rr(w, d, .21, 5)), (1, rr(w, d, .21, 5))], "ooze"); return t
def tcap():
    t = Tool("TankCap"); n = 40; bm = bmesh.new(); R = []
    for y, r, g in ((0, .395, 1), (.02, .41, 1), (.235, .41, 1), (.262, .392, 1), (.272, .365, 0)): R.append([bm.verts.new((math.cos(2 * math.pi * i / n) * (r - g * (.022 if i % 4 in (0, 1) else 0)), y, -math.sin(2 * math.pi * i / n) * (r - g * (.022 if i % 4 in (0, 1) else 0)))) for i in range(n)])
    for a, b in zip(R, R[1:]): [bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i])) for i in range(n)]
    bm.faces.new(R[0][::-1]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); t.add(bm, "capk"); t.decal(V(0, .2735, 0), .70, .70, "img:cap", Matrix.Rotation(-math.pi / 2, 4, "X"), disc=36); return t
def jug():
    t = Tool("CoolantJug"); w, d = 1.24, .80; rows = []
    for y, k, kz in ((-.95, .93, .90), (-.90, 1, 1), (.10, 1, 1), (.30, .985, .98), (.52, .84, .86), (.70, .60, .66), (.78, .40, .52)): rows.append((y, [(x * k + (.22 * max(0, (y - .3) / .48) if y > .3 else 0), z * kz) for x, z in rr(w, d, .17, 5)]))
    loft(t, rows, "jug"); t.lathe([(.17, .74), (.17, .90), (.15, .92), (.12, .92), (.12, .76), (0, .76)], "jug", V(.22, 0, 0), (0, 1, 0), 22, caps=False)
    t.tube([V(.06, .80, 0), V(-.16, .885, 0), V(-.44, .84, 0), V(-.68, .66, 0), V(-.745, .40, 0), V(-.74, .10, 0), V(-.66, -.12, 0), V(-.54, -.20, 0)], .125, "jug", 14, 6)
    for s in (1, -1): t.decal(V(.02, -.38, .4035 * s), .96, .90, "img:jug", None if s > 0 else Matrix.Rotation(math.pi, 4, "Y"))
    return t
def jugcap(): t = Tool("JugCap"); t.lathe([(.185, 0), (.195, .01), (.195, .14), (.175, .16), (0, .16)], "jugcap", (0, 0, 0), (0, 1, 0), 24, caps=False); return t
def seat():
    t = Tool("RadiatorSeat"); w, d = 5.0, .92
    for s in (1, -1): t.box(V(0, -.05, s * (d / 2 + .05)), (w + .2, .12, .10), "seat", .02); t.box(V(s * (w / 2 + .05), -.05, 0), (.10, .12, d), "seat", .02); t.box(V(s * 1.45, -2.86, 0), (.52, .20, .52), "bush", .05, 2); t.lathe([(.13, .10), (.13, .015), (0, .015)], "crack", V(s * 1.45, -2.855, 0), (0, 1, 0), 16, caps=False)
    return t
if __name__ == "__main__":
    bpy.ops.wm.read_factory_settings(use_empty=True); L = [radiator(True), radiator(False), hose(-1), hose(1), tank(), marks(), liquid(), tcap(), jug(), jugcap(), seat()]; objs = []
    for i, x in enumerate(L): o = x.build(); o.location = (i * 9, 0, 0); objs.append(o)
    bpy.context.view_layer.update(); print("INFO", {o.name: tris(o) for o in objs}, sum(tris(o) for o in objs))
    by = {o.name: o for o in objs}; atlas([by[n] for n in ("RadiatorOld", "RadiatorNew", "HoseLeft", "HoseRight", "RadiatorSeat")], 1024, os.path.join(D0, "out", "radiator.png"), boost=1.2)
    atlas([by[n] for n in ("CoolantTank", "TankMarks", "TankLiquid", "TankCap", "CoolantJug", "JugCap")], 1024, os.path.join(D0, "out", "coolant.png"), boost=1.9, shape="AABB"); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(D0, "out", "radiator.blend"), compress=True); print("done")
