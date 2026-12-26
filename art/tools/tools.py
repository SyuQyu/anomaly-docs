import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
def arc(cx, cy, r, a, b, n): return [(cx + math.cos(math.radians(a + (b - a) * i / n)) * r, cy + math.sin(math.radians(a + (b - a) * i / n)) * r) for i in range(n + 1)]
def rrect(w, h, r, n=4, cx=0, cy=0):
    q = []
    for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)): q += arc(cx + sx * (w / 2 - r), cy + sy * (h / 2 - r), r, a, a + 90, n)
    return q
def rz(d): return Matrix.Rotation(math.radians(d), 4, "Z")
def gauge():
    t = Tool("Gauge"); c = V(-.012, .30, 0); F = (0, 0, 1)
    t.lathe([(.112, -.036), (.128, -.034), (.139, -.022), (.142, 0), (.139, .024), (.129, .035), (.119, .036)], "redrub", c, F, 32)
    for i in range(12):
        a = 2 * math.pi * (i + .5) / 12; t.box(c + V(math.cos(a) * .141, math.sin(a) * .141, 0), (.012, .026, .05), "redrub", .004, 1, Matrix.Rotation(a, 3, "Z"))
    t.lathe([(.121, .030), (.121, .043), (.116, .046), (.109, .043), (.108, .036)], "chrome", c, F, 32, caps=False)
    t.decal(c + V(0, 0, .0372), .222, .222, "img:dial", disc=32)
    a = math.radians(225 - 33 / 60 * 270); d = V(math.cos(a), math.sin(a), 0); s = V(-d.y, d.x, 0); z = V(0, 0, .0405)
    bm = bmesh.new(); q = [c + z - d * .03 + s * .007, c + z - d * .03 - s * .007, c + z + d * .088 - s * .0018, c + z + d * .088 + s * .0018]; lo = [bm.verts.new(p) for p in q]; hi = [bm.verts.new(p + V(0, 0, .004)) for p in q]
    bm.faces.new(hi); bm.faces.new(lo[::-1]); [bm.faces.new((lo[i], lo[(i + 1) % 4], hi[(i + 1) % 4], hi[i])) for i in range(4)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); t.add(bm, "stop")
    t.cyl(c + V(0, 0, .036), c + V(0, 0, .050), .014, "black", n=12, bevel=.003)
    t.cyl(c + V(0, -.128, 0), c + V(0, -.166, 0), .017, "chrome", n=12); t.lathe([(.026, 0), (.028, .004), (.028, .024), (.026, .028)], "brass", c + V(0, -.196, 0), (0, 1, 0), 6)
    t.tube([c + V(0, -.19, 0), c + V(-.002, -.235, 0), c + V(.022, -.276, .004), c + V(.066, -.272, .008), c + V(.102, -.24, .01), c + V(.116, -.20, .01)], .0145, "black", 8, 4)
    e = c + V(.116, -.205, .01); u = V(.10, .995, 0).normalized(); t.cyl(e - u * .004, e + u * .022, .0205, "brass", n=6, bevel=.002); t.cyl(e + u * .02, e + u * .085, .0165, "chrome", n=12, bevel=.003)
    h = e + u * .098; w = V(.80, .60, 0).normalized(); t.cyl(h - w * .026, h + w * .030, .0245, "chrome", n=14, bevel=.005); t.cyl(h + w * .029, h + w * .036, .015, "black", n=12)
    return t
def scanner():
    t = Tool("Scanner"); hw = lambda y: .118 if y > .24 else (.118 - .026 * min(1, (.24 - y) / .09) if y > .15 else .092 + .010 * (.15 - y) / .15)
    def out(g):
        ys = [.012, .06, .10, .15, .19, .24, .30, .355]; R = [(hw(y) + g, y) for y in ys]
        top = arc(.118 + g - .03, .355 + g, .03, 0, 90, 4); bot = arc(.102 + g - .028, .012 + .02 - g, .028, 270, 350, 4); q = bot + R[1:-1] + top
        return q + [(-x, y) for x, y in q[::-1]]
    t.plate([out(.006)], .058, "yellow", bevel=.010, seg=2); t.plate([out(-.012)], .074, "dark", bevel=.007, seg=2)
    t.plate([rrect(.196, .150, .012, 3, 0, .272)], .010, "black", Matrix.Translation(V(0, 0, .038)), .003); t.decal(V(0, .272, .0436), .178, .128, "img:screen")
    t.decal(V(0, .364, .0376), .15, .025, "img:name")
    p = V(0, .108, .037); t.lathe([(.046, 0), (.046, .006), (.042, .010)], "grey", p, (0, 0, 1), 24)
    for i in range(4):
        a = i * math.pi / 2; d = V(math.cos(a), math.sin(a), 0); s = V(-d.y, d.x, 0); bm = bmesh.new(); vs = [bm.verts.new(p + V(0, 0, .0108) + d * .036), bm.verts.new(p + V(0, 0, .0108) + d * .021 + s * .012), bm.verts.new(p + V(0, 0, .0108) + d * .021 - s * .012)]; bm.faces.new(vs); t.add(bm, "white")
    t.lathe([(.014, .008), (.014, .013), (.011, .015)], "yellow", p, (0, 0, 1), 14)
    for x, m in ((-.070, "green"), (.070, "stop")): t.lathe([(.0175, 0), (.0175, .010), (.0135, .014)], m, V(x, .152, .036), (0, 0, 1), 16)
    for x in (-.034, 0, .034): t.plate([rrect(.024, .013, .005, 2, x, .036)], .014, "grey", Matrix.Translation(V(0, 0, .034)), .003)
    t.cyl(V(.03, .378, 0), V(.03, .402, 0), .016, "black", n=10, bevel=.003); pts = [V(.03, .395, 0), V(.034, .424, 0), V(.066, .449, .002), V(.112, .44, .004), V(.146, .404, .006), V(.157, .355, .008), V(.158, .30, .008)]
    t.tube(pts, .0092, "black", 8, 4)
    b = V(.158, .30, .008); t.cyl(b + V(0, .012, 0), b + V(0, -.012, 0), .0135, "black", r2=.017, n=10); t.box(b + V(0, -.040, 0), (.046, .056, .030), "blue", .005, 1, None, (.8, .85)); t.box(b + V(0, -.083, 0), (.060, .034, .036), "black", .004); 
    for i in range(5): t.box(b + V(-.02 + i * .01, -.105, 0), (.005, .014, .014), "brass")
    return t
JACK = dict(pivot=V(.055, .102, 0), tip=V(-.135, .205, 0), hinge=V(.150, .108, 0))
def jack_body(t):
    side = [(-.192, .026), (-.186, .058), (-.150, .070), (.00, .078), (.075, .124), (.105, .132), (.165, .132), (.190, .112), (.196, .06), (.186, .034), (.13, .026)]
    for z in (-.058, .058): t.plate([side], .013, "red", Matrix.Translation(V(0, 0, z)), .003)
    t.box(V(.13, .060, 0), (.11, .07, .11), "red", .005); t.box(V(-.02, .036, 0), (.2, .012, .11), "dark")
    t.decal(V(-.052, .0485, .0655), .118, .0345, "img:ton")
    t.decal(V(-.052, .0485, -.0655), .118, .0345, "img:ton", Matrix.Rotation(math.pi, 4, "Y"))
    t.cyl(V(-.152, .036, -.078), V(-.152, .036, .078), .009, "steel", n=8)
    for z in (-.076, .076):
        s = 1 if z > 0 else -1; t.lathe([(.030, -.012), (.036, -.008), (.036, .008), (.030, .012)], "tyre", V(-.152, .036, z), (0, 0, s), 20); t.lathe([(.017, .010), (.017, .0145), (.008, .0165)], "steel", V(-.152, .036, z), (0, 0, s), 12)
        t.lathe([(.022, -.010), (.028, -.006), (.028, .006), (.022, .010)], "tyre", V(.168, .028, z), (0, 0, s), 16); t.lathe([(.013, .009), (.013, .0125), (.006, .014)], "steel", V(.168, .028, z), (0, 0, s), 10)
        t.lathe([(.013, 0), (.013, .006), (.009, .009)], "steel", V(.055, .102, .064 * s), (0, 0, s), 8)
    t.cyl(V(.12, .098, 0), V(-.015, .072, 0), .023, "steel", n=14, bevel=.004); t.cyl(V(-.012, .0725, 0), V(-.075, .061, 0), .010, "chrome", n=10)
def jack_arm(t):
    a, b = JACK["pivot"], JACK["tip"]; d = b - a; L = d.length; R = Matrix.Rotation(math.atan2(d.y, d.x), 4, "Z"); old = t.M; t.M = old @ Matrix.Translation(a) @ R
    prof = [(-.018, -.026), (.05, -.030), (L - .004, -.016), (L + .010, 0), (L - .004, .016), (.05, .024), (-.018, .020)]
    for z in (-.034, .034): t.plate([prof], .011, "red", Matrix.Translation(V(0, 0, z)), .0025)
    t.box(V(L * .46, -.016, 0), (L * .62, .010, .066), "red", .003); t.M = old
    t.cyl(a + V(0, 0, -.06), a + V(0, 0, .06), .010, "steel", n=8)
def jack_saddle(t):
    b = JACK["tip"]; t.box(b + V(0, .004, 0), (.044, .034, .054), "dark", .004); t.lathe([(.020, .016), (.026, .024), (.043, .030), (.046, .036), (.046, .044), (.038, .046), (.034, .040), (0, .040)], "steel", b, (0, 1, 0), 20, caps=False)
    for i in range(4):
        a = i * math.pi / 2 + math.pi / 4; t.box(b + V(math.cos(a) * .041, .049, math.sin(a) * .041), (.012, .014, .020), "steel", .002, 1, Matrix.Rotation(-a, 3, "Y"))
def jack_handle(t, end=V(.196, .432, 0)):
    h = JACK["hinge"]; d = (end - h).normalized(); t.cyl(h + V(0, 0, -.045), h + V(0, 0, .045), .016, "dark", n=10, bevel=.002); t.cyl(h - d * .012, h + d * .078, .0195, "red", n=12, bevel=.003)
    t.cyl(h + d * .07, end - d * .11, .0115, "chrome", n=10); t.cyl(end - d * .125, end, .0175, "black", n=12, bevel=.005)
    for i in range(4): t.cyl(end - d * (.108 - i * .024), end - d * (.100 - i * .024), .0195, "black", n=12)
def jack():
    t = Tool("Jack"); t.cut = [0]
    for f in (jack_body, jack_arm, jack_saddle, jack_handle): f(t); t.cut.append(len(t.f))
    return t
def lug():
    t = Tool("LugWrench"); r = .0165; pts = [V(.055, 0, 0), V(.20, 0, 0), V(.285, 0, 0), V(.318, -.012, 0), V(.330, -.045, 0), V(.330, -.12, 0), V(.330, -.20, 0)]
    t.lathe([(.020, .012), (.020, 0), (.0305, 0), (.0325, .003), (.0325, .058), (.026, .070), (.0165, .078)], "chrome", (0, 0, 0), (1, 0, 0), 18, caps=False); t.lathe([(0, .012), (.020, .012)], "dark", (0, 0, 0), (1, 0, 0), 6, caps=False)
    t.tube(pts, r, "chrome", 10, 3); t.cyl(V(.330, -.115, 0), V(.330, -.275, 0), .0245, "redrub", n=14, bevel=.006)
    for i in range(3): t.cyl(V(.330, -.150 - i * .040, 0), V(.330, -.160 - i * .040, 0), .0255, "black", n=14)
    return t
def wrench():
    t = Tool("Wrench"); J = V(0, .385, 0); R = .088; w = .033; tilt = 14; a0 = math.degrees(math.asin(w / R)); M = Matrix.Translation(J) @ rz(-tilt)
    jaw = arc(0, 0, R, 90 - a0, 90 - a0 - (360 - 2 * a0), 40); jaw = [(x * (1.0 if y < 0 else 1 - .12 * y / R), y * (1.12 if y > 0 else 1)) for x, y in jaw]; f = w * .866
    slot = [(-f, .012), (-w * .52, -.026), (0, -.034), (w * .52, -.026), (f, .012)]; t.plate([jaw + slot], .040, "chrome", M, .006, 2)
    r = V(0, .064, 0); t.plate([arc(r.x, r.y, .064, 0, 342, 19 * 2), arc(r.x, r.y, .037, 0, 300, 5)[::-1]], .036, "chrome", None, .005, 2)
    sh = [(-.026, .11), (.026, .11), (.024, .20), (.030, .30), (.046, .335), (-.046, .335), (-.030, .30), (-.024, .20)]; t.plate([sh], .026, "chrome", None, .006, 2)
    for s in (1, -1): t.plate([rrect(.024, .15, .011, 4, 0, .215)], .003, "groove", Matrix.Translation(V(0, 0, s * .0135)), .0008)
    return t
def broom(short=False):
    t = Tool("BroomShort" if short else "Broom"); n = 44; rows = []; bm = bmesh.new(); rng = np.random.default_rng(3)
    prof = [(0, .150, .046), (.05, .143, .045), (.12, .122, .042), (.185, .094, .036), (.235, .062, .029), (.262, .043, .026)]; jit = rng.uniform(-.011, .011, n)
    for k, (y, a, b) in enumerate(prof):
        row = []
        for i in range(n):
            q = 2 * math.pi * i / n; c, s = math.cos(q), math.sin(q); x = math.copysign(abs(c) ** .72, c) * a; z = math.copysign(abs(s) ** .8, s) * b; g = 1 + (.075 if i % 2 else -.045) * (1 if k < 4 else .4); row.append(bm.verts.new((x * (1 + (g - 1) * .35), y + (jit[i] if k == 0 else 0), z * g)))
        rows.append(row)
    for a, b in zip(rows, rows[1:]):
        for i in range(n): bm.faces.new((a[i], b[i], b[(i + 1) % n], a[(i + 1) % n]))
    m = bm.verts.new((0, .022, 0)); [bm.faces.new((rows[0][i], rows[0][(i + 1) % n], m)) for i in range(n)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); t.add(bm, "straw")
    def ring(y, k=1.05, r=.0055):
        for (y0, a0, b0), (y1, a1, b1) in zip(prof, prof[1:]):
            if y0 <= y <= y1: f = (y - y0) / (y1 - y0); a = a0 + (a1 - a0) * f; b = b0 + (b1 - b0) * f
        t.tube([V(math.copysign(abs(math.cos(q)) ** .72, math.cos(q)) * a * k, y, math.copysign(abs(math.sin(q)) ** .8, math.sin(q)) * b * k * 1.06) for q in [2 * math.pi * i / 20 for i in range(20)]], r, "thread", 6, 1, True)
    ring(.108); ring(.135); ring(.205)
    t.lathe([(.040, .248), (.046, .256), (.044, .285), (.030, .318), (.021, .338), (.017, .340)], "redrub", (0, 0, 0), (0, 1, 0), 18, squash=(1, 1, .72)); top = .62 if short else 1.0
    t.cyl(V(0, .33, 0), V(0, top, 0), .0145, "wood", r2=.0135, n=12); t.lathe([(.0165, 0), (.0175, .004), (.0175, .042), (.012, .052), (0, .054)], "redrub", V(0, top - .04, 0), (0, 1, 0), 12, caps=False); return t
def oilkit():
    t = Tool("OilKit"); H = .172; r = lambda y: .094 + (.130 - .094) * y / H; n = 32
    t.lathe([(.088, 0), (.094, .004), (r(.03), .03), (r(.032) + .003, .034), (r(.040) + .003, .040), (r(.044), .044), (r(.14), .14), (r(.145) + .004, .146), (.1325, H - .006), (.137, H), (.1335, H + .005), (.127, H), (.118, .12), (.112, .118)], "blue", (0, 0, 0), (0, 1, 0), n, caps=False)
    t.lathe([(.114, .122), (.06, .130), (0, .136)], "grain", (0, 0, 0), (0, 1, 0), n, caps=False); t.lathe([(.089, .001), (0, .001)], "blue", (0, 0, 0), (0, -1, 0), n, caps=False)
    for s in (1, -1): t.lathe([(.017, -.004), (.017, .006), (.010, .010)], "steel", V(s * .1305, .150, 0), (s, 0, 0), 12)
    t.tube([V(math.cos(a) * .140, .152 + math.sin(a) * .155, -.03 * math.sin(a)) for a in [math.pi * i / 10 for i in range(11)]], .0055, "chrome", 6, 2); t.tube([V(math.cos(a) * .142, .152 + math.sin(a) * .157, -.03 * math.sin(a)) for a in [math.pi * (.5 + (i - 2) * .06) for i in range(5)]], .0125, "black", 8, 2)
    w, h = .17, .1125; bend = lambda p: (math.sin(p.x / .118 - .12) * (r(p.y + .091) + .0035), p.y + .091, math.cos(p.x / .118 - .12) * (r(p.y + .091) + .0035)); t.decal(V(0, 0, 0), w, h * .80, "img:oil", bend=bend, seg=10)
    b = V(-.045, .105, -.012); t.lathe([(.034, 0), (.036, .006), (.036, .085), (.030, .105), (.0165, .118), (.0165, .135)], "white", b, (0, 1, 0), 20); t.lathe([(.0365, .035), (.0365, .078)], "stop", b, (0, 1, 0), 20, caps=False)
    q = b + V(0, .135, 0); t.cyl(q, q + V(0, .018, 0), .020, "stop", n=14, bevel=.002); t.box(q + V(-.006, .034, 0), (.056, .026, .026), "stop", .005); t.box(q + V(-.042, .035, 0), (.020, .016, .016), "white", .003); t.box(q + V(-.027, .006, 0), (.010, .042, .014), "stop", .003, 1, Matrix.Rotation(math.radians(-22), 3, "Z"))
    t.M = Matrix.Translation(V(.052, .118, .0)) @ Matrix.Rotation(math.radians(-16), 4, "Z") @ Matrix.Rotation(math.radians(-6), 4, "X"); t.cyl(V(0, 0, 0), V(0, .105, 0), .0125, "wood", n=10); t.box(V(0, .118, 0), (.070, .026, .030), "wood", .006); 
    for i in range(7):
        for j in (-1, 1): t.box(V(-.027 + i * .009, .142, j * .0065), (.0068, .028, .009), "white", 0, 1, None, (1.15, 1.2))
    t.M = Matrix.Identity(4)
    bm = bmesh.new(); g = []; U = 7; W = 8
    for i in range(U + 1):
        a = math.radians(52 + 44 * i / U); row = []
        for j in range(W + 1):
            s = j / W; fold = math.sin(i * 1.9) * .007
            if s < .3: k = s / .3; rad = .118 + .018 * k; y = .150 + (.183 - .150) * math.sin(k * math.pi / 2)
            else: k = (s - .3) / .7; rad = .143 + .004 * math.sin(k * 5) + fold * k - .012 * k; y = .183 - (.085 + .016 * math.sin(i * 1.1)) * k
            row.append(bm.verts.new((math.sin(a) * rad, y, math.cos(a) * rad)))
        g.append(row)
    for i in range(U):
        for j in range(W): bm.faces.new((g[i][j], g[i][j + 1], g[i + 1][j + 1], g[i + 1][j]))
    bm.normal_update(); nor = {v: v.normal.copy() for v in bm.verts}; first = list(bm.faces); twin = {v: bm.verts.new(v.co + nor[v] * .004) for v in list(nor)}
    for f in first: bm.faces.new([twin[v] for v in f.verts][::-1])
    for e in [e for e in bm.edges if e.is_boundary and e.verts[0] in twin and e.verts[1] in twin]: bm.faces.new((e.verts[0], e.verts[1], twin[e.verts[1]], twin[e.verts[0]]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); t.add(bm, "cloth"); return t
if __name__ == "__main__":
    A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:]); bpy.ops.wm.read_factory_settings(use_empty=True); size = int(A.get("size", 1024))
    L = [gauge(), scanner(), jack(), wrench(), broom(), oilkit(), lug()]; objs = []
    for i, t in enumerate(L): o = t.build(); o.location = (i * 2.0, 0, 0); objs.append(o); print("TRIS", o.name, tris(o))
    bpy.context.view_layer.update(); atlas(objs, size, os.path.join(D, "out", "tools.png"))
    j = bpy.data.objects["Jack"]; cut = L[2].cut
    for n, a, z in zip(("JackBody", "JackArm", "JackSaddle", "JackHandle"), cut, cut[1:]):
        k = j.copy(); k.data = j.data.copy(); k.name = n; bpy.context.scene.collection.objects.link(k); bm = bmesh.new(); bm.from_mesh(k.data); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm, geom=[f for i, f in enumerate(bm.faces) if not a <= i < z], context="FACES"); bm.to_mesh(k.data); bm.free(); print("TRIS", n, tris(k))
    b = bpy.data.objects["Broom"]; k = b.copy(); k.data = b.data.copy(); k.name = "BroomShort"; bpy.context.scene.collection.objects.link(k)
    for v in k.data.vertices:
        if v.co.y > .5: v.co.y -= .38
    k.data.update(); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(D, "out", "tools.blend"))
