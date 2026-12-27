import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..", "tools")]
import kit; from kit import *; from tools import rrect, arc; from mathutils import noise as N
kit.D = D = HERE; FLAT.update({"img:can", "img:flare"}); R = math.radians; RX, RY, RZ = [lambda d, a=a: Matrix.Rotation(R(d), 4, a) for a in "XYZ"]; T = lambda *a: Matrix.Translation(V(*a)); R3 = lambda d, a: Matrix.Rotation(R(d), 3, a)
COL.update({"canvas": ((104, 99, 66), "canvas"), "lining": ((58, 55, 44), "canvas"), "leather": ((112, 68, 38), "leather"), "pcb": ((28, 112, 60), "rubber"), "gold": ((226, 180, 78), "metal"), "burlap": ((198, 168, 118), "canvas"), "patchbox": ((232, 184, 42), "grain0"), "flarered": ((206, 32, 24), "rubber"), "clover": ((52, 158, 62), "rubber"), "cloverL": ((120, 206, 96), "rubber"), "tape": ((30, 31, 35), "rubber")})
HW, HD, DEEP = .80, .25, .40
def ring(y, g=0, n=56):
    k = -y / DEEP; bul = .035 * math.sin(math.pi * min(1, k)) + .02 * k; a, b, e = HW + bul + g, HD + bul * 1.3 + g, 5.0; out = []
    for i in range(n):
        t = 2 * math.pi * (i + .5) / n; c, s = math.cos(t), math.sin(t); c, s = math.copysign(abs(c) ** .7, c), math.copysign(abs(s) ** .7, s); r = (abs(c) ** e + abs(s) ** e) ** (-1 / e); out.append(V(c * r * a, y, s * r * b))
    return out
def wr(p, amp): return amp * (N.noise(V(p.x * 5, p.y * 9, p.z * 5)) + .5 * N.noise(V(p.x * 11, p.y * 13, p.z * 11 + 4)))
def nrm(p): return V(p.x / HW ** 2, 0, p.z / HD ** 2).normalized()
def sag(p): return .012 * math.cos(p.x * 7) * (1 if p.z > 0 else .5)
def shell(t, ys, g, mat, amp, inside, n=56):
    bm = bmesh.new(); rows = [[bm.verts.new(p + nrm(p) * wr(p, amp) + V(0, -sag(p) * (1 if y > -.05 else .4), 0)) for p in ring(y, g, n)] for y in ys]
    for a, b in zip(rows, rows[1:]):
        for i in range(n): j = (i + 1) % n; f = (a[i], a[j], b[j], b[i]); bm.faces.new(f if inside else f[::-1])
    c = bm.verts.new((0, ys[-1], 0))
    for i in range(n): j = (i + 1) % n; f = (rows[-1][i], rows[-1][j], c); bm.faces.new(f if inside else f[::-1])
    bm.normal_update(); f = bm.faces[0] if not hasattr(bm.faces, "ensure_lookup_table") else (bm.faces.ensure_lookup_table(), bm.faces[0])[1]
    out = f.normal.dot(nrm(f.calc_center_median())) > 0
    if out == inside: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    t.add(bm, mat)
def body():
    t = Tool("BagBody"); shell(t, [0, -.03, -.08, -.14, -.20, -.26, -.32, -.37, -.40], 0, "canvas", .022, False); shell(t, [0, -.06, -.16], -.022, "lining", .010, True)
    t.tube([p + nrm(p) * (-.008 + wr(p, .018)) + V(0, .004 - sag(p), 0) for p in ring(0)], .018, "leather", 6, 1, True)
    for x in (-.42, .42):
        z = HD + .062; t.box(V(x, -.21, z), (.050, .36, .012), "leather", .004); t.box(V(x, -.030, HD + .030), (.050, .080, .012), "leather", .004, 1, R3(-50, "X"))
        t.plate([rrect(.092, .080, .012, 3), rrect(.066, .054, .006, 3)[::-1]], .012, "chrome", T(x, -.12, z + .010), .003); t.cyl(V(x, -.146, z + .016), V(x, -.094, z + .016), .0055, "steel", n=6); t.box(V(x, -.176, z + .010), (.060, .014, .010), "leather", .003)
    return t
FW, FH = .80, .62
def flap():
    t = Tool("BagFlap"); nx, ny, r = 20, 12, .12
    def P(i, j, z): v = j / ny; h = v * FH; hw = FW - .02 if h < FH - r else FW - .02 - r + math.sqrt(max(0, r * r - (h - FH + r) ** 2)); return V((i / nx * 2 - 1) * hw, h, -.03 * math.sin(v * math.pi) + .012 * N.noise(V(i * .3, j * .3, 2)) + z)
    for z, m in ((.011, "lining"), (-.011, "canvas")):
        bm = bmesh.new(); g = [[bm.verts.new(P(i, j, z)) for i in range(nx + 1)] for j in range(ny + 1)]
        for j in range(ny):
            for i in range(nx): f = (g[j][i], g[j][i + 1], g[j + 1][i + 1], g[j + 1][i]); bm.faces.new(f if z > 0 else f[::-1])
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); t.add(bm, m)
    e = [P(0, j, 0) for j in range(0, 10)]; w = FW - .02 - r; e += [V(-w - r * math.cos(R(a)), FH - r + r * math.sin(R(a)), 0) for a in range(10, 91, 16)]; e = e + [V(-p.x, p.y, p.z) for p in e[::-1]]; t.tube(e, .0155, "leather", 6, 1)
    for x in (-.50, .50): t.lathe([(.017, 0), (.016, .005), (.009, .008)], "chrome", V(x, .546, .013), (0, 0, 1), 12)
    return t
def patch():
    t = Tool("TirePatch"); t.box(V(0, .17, 0), (.25, .34, .085), "yellow", .005); t.decal(V(0, .17, .0432), .240, .330, "img:patch"); return t
def chip():
    t = Tool("DiagnosticChip"); t.box(V(0, .15, 0), (.225, .29, .016), "pcb", .003); t.decal(V(0, .15, .0086), .219, .284, "img:pcb"); z = .020; t.box(V(0, .155, z), (.130, .130, .024), "black", .004); t.decal(V(0, .155, z + .0126), .120, .120, "img:ic")
    for i in range(6):
        for s in (-1, 1): t.box(V(s * .073, .105 + i * .020, .013), (.020, .009, .009), "gold"); t.box(V(-.050 + i * .020, .155 + s * .073, .013), (.009, .020, .009), "gold")
        t.box(V(-.075 + i * .030, .279, .0095), (.018, .030, .004), "gold")
    return t
def grip(t, at, ang, m):
    t.M = T(*at) @ RZ(ang)
    for s in (-1, 1): t.box(V(s * .011, -.040, 0), (.014, .100, .018), m, .003, 1, R3(s * 9, "Z"), (.7, 1)); t.box(V(s * .013, -.094, 0), (.010, .022, .014), "chrome", .002)
    t.cyl(V(0, -.036, -.013), V(0, -.036, .013), .008, "steel", n=8); t.M = Matrix.Identity(4)
def jump():
    t = Tool("JumpPack"); t.box(V(0, .135, 0), (.230, .27, .125), "black", .018, 2); t.plate([rrect(.205, .160, .016, 3)], .030, "red", T(0, .155, .060), .006); t.decal(V(0, .155, .0757), .186, .131, "img:jump")
    t.tube([V(-.070, .262, 0), V(-.072, .318, 0), V(-.046, .340, 0), V(.046, .340, 0), V(.072, .318, 0), V(.070, .262, 0)], .015, "dark", 8, 3)
    for s, m in ((-1, "red"), (1, "dark")): t.tube([V(s * .100, .255, -.02), V(s * .118, .286, 0), V(s * .136, .280, .02), V(s * .138, .245, .03)], .0085, m, 6, 3); grip(t, (s * .138, .245, .035), s * -3, m)
    return t
def salt():
    t = Tool("SaltPouch"); n = 28; q = [(.080, .0), (.118, .022), (.140, .065), (.143, .115), (.128, .165), (.095, .210), (.052, .238), (.040, .252), (.054, .272), (.084, .300), (.092, .318), (.080, .312), (.045, .270)]; bm = bmesh.new(); rows = []
    for k, (r, h) in enumerate(q): f = min(1, max(0, (h - .17) / .08)); rows.append([bm.verts.new(V(math.cos(a) * r * (1 + .15 * f * math.cos(7 * a) + .07 * N.noise(V(math.cos(a) * 1.6, h * 9, math.sin(a) * 1.6))), h + .008 * f * math.cos(7 * a + 1), math.sin(a) * r * .84 * (1 + .15 * f * math.cos(7 * a)))) for a in [2 * math.pi * i / n for i in range(n)]])
    for a, b in zip(rows, rows[1:]):
        for i in range(n): j = (i + 1) % n; bm.faces.new((a[i], b[i], b[j], a[j]))
    bm.faces.new(rows[0]); t.add(bm, "burlap"); t.tube([V(math.cos(R(a)) * .047, .250, math.sin(R(a)) * .040) for a in range(0, 360, 30)], .009, "leather", 6, 1, True)
    for x, e in ((.020, .062), (-.004, .012)): t.tube([V(x * .4, .250, .042), V((x + e) / 2, .215, .088), V(e, .180, .114)], .0065, "leather", 5, 3)
    t.decal(V(0, .098, .1235), .165, .094, "img:salt", RX(-3)); return t
def wrap(t, r, h, y, m, n): t.decal(V(0, 0, 0), 2 * math.pi * r, h, m, None, lambda p: V(math.sin(p.x / r) * r, p.y + y, math.cos(p.x / r) * r), n)
def drink():
    t = Tool("EnergyDrink"); r = .088; wrap(t, r, .27, .165, "img:can", 28); t.lathe([(.062, .0), (.074, .008), (r, .030)], "chrome", n=28); t.lathe([(r, .300), (.072, .326), (.072, .334), (.066, .334), (.063, .326), (0, .326)], "chrome", n=28); t.box(V(0, .3285, .016), (.024, .004, .052), "steel", .0015); t.lathe([(.013, 0), (.013, .003)], "groove", V(0, .3262, -.030), n=10); return t
def flare():
    t = Tool("Flare")
    for x, z, a in ((-.052, .012, 7), (.052, -.012, -7)):
        t.M = T(x, 0, z) @ RZ(a); r = .046; wrap(t, r, .27, .150, "img:flare", 20); t.lathe([(r - .006, .0), (r, .006), (r, .015)], "flarered", n=20); t.lathe([(r, .285), (r + .005, .287), (r + .005, .350), (r - .002, .358), (0, .358)], "yellow", n=20)
        for k in range(10): b = 2 * math.pi * k / 10; t.box(V(math.cos(b) * (r + .005), .318, math.sin(b) * (r + .005)), (.004, .05, .006), "yellow", 0, 1, Matrix.Rotation(-b, 3, "Y"))
    t.M = Matrix.Identity(4); return t
def watch():
    t = Tool("PocketWatch"); c = V(0, .148, 0); F = (0, 0, 1); t.lathe([(.090, -.026), (.122, -.018), (.136, -.004), (.138, .008), (.133, .020), (.122, .026), (.114, .024), (.112, .017)], "gold", c, F, 32, caps=True); t.decal(c + V(0, 0, .0185), .226, .226, "img:dial", disc=32)
    t.cyl(c + V(0, .132, 0), c + V(0, .160, 0), .015, "gold", n=10); t.lathe([(.020, 0), (.025, .005), (.025, .020), (.020, .026)], "gold", c + V(0, .158, 0), (0, 1, 0), 12)
    t.tube([c + V(math.cos(R(a)) * .036, .188 + math.sin(R(a)) * .034, 0) for a in range(0, 360, 30)], .0062, "gold", 6, 1, True)
    q = smooth([c + V(.034, .196, .0), c + V(.090, .176, .012), c + V(.136, .110, .020), c + V(.150, .020, .022), c + V(.142, -.070, .024), c + V(.120, -.135, .026)], 24); L = [0]
    for a, b in zip(q, q[1:]): L.append(L[-1] + (b - a).length)
    m = 14
    for k in range(m):
        s = L[-1] * (k + .5) / m; i = min(range(len(L)), key=lambda i: abs(L[i] - s)); d = (q[min(i + 1, len(q) - 1)] - q[max(i - 1, 0)]).normalized(); w = V(0, 0, 1) if k % 2 else d.cross(V(0, 0, 1)); t.tube([q[i] + d * math.cos(R(a)) * .0165 + w * math.sin(R(a)) * .0095 for a in range(0, 360, 60)], .0036, "gold", 4, 1, True)
    return t
def tape():
    t = Tool("CctvFilm"); y = .205; t.box(V(0, y, 0), (.285, .170, .046), "tape", .005); t.decal(V(0, y, .0235), .275, .159, "img:tape"); t.box(V(0, y + .0855, 0), (.20, .002, .030), "white"); t.box(V(.007, .058, -.004), (.285, .116, .046), "tape", .005, 1, R3(-1.5, "Z")); t.box(V(.007, .066, .0195), (.17, .070, .002), "white", 0, 1, R3(-1.5, "Z")); return t
def charm():
    t = Tool("LuckyCharm"); c = V(0, .165, 0)
    def leaf(k): return [(x * k, y * k) for x, y in [(0, .010), (.020, .034), (.040, .062), (.053, .090), (.052, .112), (.038, .127), (.018, .127), (0, .113)] + [(-x, y) for x, y in ((.018, .127), (.038, .127), (.052, .112), (.053, .090), (.040, .062), (.020, .034))]]
    for a in (45, 135, 225, 315):
        M = Matrix.Translation(c) @ RZ(a); t.plate([leaf(1.0)], .040, "clover", M @ RX(-7), .010, 2); t.box(M @ V(0, .056, .0215), (.007, .074, .004), "cloverL", .0015, 1, (M @ RX(-2)).to_3x3())
    t.lathe([(.020, .016), (.020, .026), (.013, .031), (0, .032)], "gold", c, (0, 0, 1), 14); t.tube([c + V(0, -.02, -.004), c + V(.006, -.070, -.006), c + V(.030, -.125, -.004)], .009, "clover", 6, 4)
    t.tube([c + V(math.cos(R(a)) * .030, .146 + math.sin(R(a)) * .030, -.002) for a in range(0, 360, 30)], .0055, "gold", 6, 1, True); t.tube([c + V(math.cos(R(a)) * .013, .104 + math.sin(R(a)) * .017, .0) for a in range(0, 360, 45)], .0045, "gold", 5, 1, True)
    t.plate([rrect(.135, .060, .008, 3)], .012, "gold", T(-.002, .032, .020), .002); t.decal(V(-.002, .032, .0265), .126, .054, "img:luck"); return t
if __name__ == "__main__":
    A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:]); bpy.ops.wm.read_factory_settings(use_empty=True); sets = {"case": [body, flap], "items": [patch, chip, jump, salt, drink, flare, watch, tape, charm]}; L = []
    for i, m in enumerate(sets[A["set"]]): o = m().build(); o.location = (i * 2.5, 0, 0); L.append(o); print("TRIS", o.name, tris(o))
    bpy.context.view_layer.update(); atlas(L, int(A.get("size", 1024)), os.path.join(D, "out", A["set"] + ".png"), float(A.get("boost", 1.0 if A["set"] == "case" else 2.3))); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(D, "out", A["set"] + ".blend"))
