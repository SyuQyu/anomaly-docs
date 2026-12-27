import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from tools import rrect, arc
TANK = dict(y=.128, r=.098, half=.185)
def body():
    t = Tool("PumpBody"); y, r, h = TANK["y"], TANK["r"], TANK["half"]
    cap = [(0, 0), (r * .42, .006), (r * .72, .020), (r * .92, .040), (r, .064)]
    prof = cap + [(r, 2 * h - .064)] + [(a, 2 * h - b) for a, b in cap[::-1]]
    t.lathe(prof, "red", V(-h, y, 0), (1, 0, 0), 24, caps=False)
    for x in (-.112, .112): t.lathe([(r + .001, -.006), (r + .004, -.004), (r + .004, .004), (r + .001, .006)], "red", V(x, y, 0), (1, 0, 0), 24, caps=False)
    bend = lambda p: (p.x, y + math.sin(p.y / r) * (r + .0025), math.cos(p.y / r) * (r + .0025))
    g = lambda s: (lambda p: (s * p.x, y + math.sin(p.y / r + .10) * (r + .0025), s * math.cos(p.y / r + .10) * (r + .0025)))
    for s in (1, -1): panel(t, g(s), .205, .098, 1, 4)
    for s in (1, -1):
        t.lathe([(.040, -.015), (.052, -.010), (.052, .010), (.040, .015)], "tyre", V(-.118, .052, s * .108), (0, 0, s), 18); t.lathe([(.026, .012), (.026, .018), (.010, .021)], "steel", V(-.118, .052, s * .108), (0, 0, s), 14)
        t.box(V(.118, .034, s * .060), (.026, .060, .020), "dark", .003); t.cyl(V(.118, 0, s * .060), V(.118, .014, s * .060), .019, "black", n=12, bevel=.003)
    t.cyl(V(-.118, .052, -.10), V(-.118, .052, .10), .010, "steel", n=8); t.box(V(.118, .046, 0), (.030, .012, .13), "dark", .003); t.box(V(-.118, .052, 0), (.030, .030, .12), "dark", .003)
    top = y + r; t.box(V(-.005, top + .004, 0), (.235, .012, .100), "dark", .003)
    t.cyl(V(-.005, top + .058, 0), V(.112, top + .058, 0), .050, "dark", n=18, bevel=.008)
    for i in range(5): t.cyl(V(.012 + i * .018, top + .058, 0), V(.018 + i * .018, top + .058, 0), .0535, "grey", n=18)
    t.lathe([(.046, 0), (.046, .010), (.030, .016)], "black", V(.110, top + .058, 0), (1, 0, 0), 20)
    t.box(V(-.062, top + .040, 0), (.074, .068, .070), "steel", .005)
    for i in range(5): t.box(V(-.062, top + .058 + i * .015, 0), (.088, .006, .084), "steel")
    t.box(V(-.062, top + .138, 0), (.070, .020, .066), "black", .005)
    t.tube([V(-.062, top + .118, .044), V(-.052, top + .112, .072), V(-.02, top + .06, .078), V(.0, top + .018, .062), V(.004, top - .010, .044)], .0065, "brass", 6, 3)
    for s in (1, -1): t.tube([V(-.150, top - .030, s * .052), V(-.166, top + .08, s * .052), V(-.150, top + .168, s * .052), V(-.120, top + .182, s * .052), V(0, top + .184, s * .052), V(.120, top + .182, s * .052), V(.152, top + .160, s * .052), V(.160, top + .07, s * .052), V(.146, top - .030, s * .052)], .0085, "chrome", 7, 2)
    t.cyl(V(-.110, top + .182, -.052), V(-.110, top + .182, .052), .0070, "chrome", n=6); t.cyl(V(.110, top + .182, -.052), V(.110, top + .182, .052), .0070, "chrome", n=6)
    t.cyl(V(-.085, top + .184, .052), V(.085, top + .184, .052), .0165, "black", n=14, bevel=.004); t.cyl(V(-.085, top + .184, -.052), V(.085, top + .184, -.052), .0165, "black", n=14, bevel=.004)
    c = V(.150, top - .010, .040); t.cyl(V(.140, top - .045, .040), c, .008, "brass", n=8); t.lathe([(.024, -.008), (.028, -.004), (.028, .008), (.024, .011)], "chrome", c + V(0, .022, 0), (0, 0, 1), 20); t.decal(c + V(0, .022, .0118), .046, .046, "img:dial", disc=20)
    e = V(h - .006, y, 0); t.cyl(e, e + V(.022, 0, 0), .016, "brass", n=6, bevel=.002); t.cyl(e + V(.020, 0, 0), e + V(.052, 0, 0), .012, "chrome", n=12, bevel=.002)
    return t
def panel(t, bend, w, h, n=3, m=6):
    bm = bmesh.new(); k = t.mat("img:air"); b = len(t.v); loc = [Vector(((i / n - .5) * w, (j / m - .5) * h, 0)) for j in range(m + 1) for i in range(n + 1)]; pts = [Vector(bend(p)) for p in loc]; t.v += pts
    for j in range(m):
        for i in range(n):
            a = j * (n + 1) + i; q = [a, a + 1, a + n + 2, a + n + 1]; t.f.append([b + x for x in q]); t.m.append(k); t.uv.append([(loc[x].x / w + .5, loc[x].y / h + .5) for x in q])
    bm.free()
def gauge():
    t = Tool("PumpGauge"); c = V(0, .22, 0); F = (0, 0, 1)
    t.lathe([(.112, -.036), (.128, -.034), (.139, -.022), (.142, 0), (.139, .024), (.129, .035), (.119, .036)], "yellow", c, F, 32)
    for i in range(12):
        a = 2 * math.pi * (i + .5) / 12; t.box(c + V(math.cos(a) * .141, math.sin(a) * .141, 0), (.012, .026, .05), "yellow", .004, 1, Matrix.Rotation(a, 3, "Z"))
    t.lathe([(.121, .030), (.121, .043), (.116, .046), (.109, .043), (.108, .036)], "chrome", c, F, 32, caps=False); t.decal(c + V(0, 0, .0372), .222, .222, "img:dial", disc=32)
    t.cyl(c + V(0, -.128, 0), c + V(0, -.160, 0), .017, "chrome", n=12); t.lathe([(.026, 0), (.028, .004), (.028, .024), (.026, .028)], "brass", c + V(0, -.186, 0), (0, 1, 0), 6)
    t.cyl(V(0, .020, 0), V(0, .036, 0), .020, "brass", n=12); t.box(V(0, .010, 0), (.040, .040, .040), "steel", .006); t.cyl(V(0, .006, -.016), V(0, .006, -.092), .0165, "chrome", n=12, bevel=.003); t.cyl(V(0, .006, -.060), V(0, .006, -.084), .0215, "black", n=12, bevel=.003)
    t.cyl(V(.016, .006, 0), V(.050, .006, 0), .0135, "brass", n=6, bevel=.002); t.cyl(V(.048, .006, 0), V(.084, .006, 0), .0155, "black", n=12, bevel=.003)
    return t
def needle():
    t = Tool("PumpNeedle"); bm = bmesh.new(); q = [V(-.034, .0085, 0), V(-.034, -.0085, 0), V(.092, -.0022, 0), V(.092, .0022, 0)]; lo = [bm.verts.new(p) for p in q]; hi = [bm.verts.new(p + V(0, 0, .004)) for p in q]
    bm.faces.new(hi); bm.faces.new(lo[::-1]); [bm.faces.new((lo[i], lo[(i + 1) % 4], hi[(i + 1) % 4], hi[i])) for i in range(4)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); t.add(bm, "black"); t.cyl(V(0, 0, -.002), V(0, 0, .012), .016, "black", n=14, bevel=.003); return t
def nail():
    t = Tool("TireNail"); old = t.M; t.M = Matrix.Rotation(math.radians(-48), 4, "Y") @ Matrix.Rotation(math.radians(14), 4, "X"); h = .118
    t.lathe([(.013, -.004), (.043, 0), (.046, .003), (.046, .009), (.042, .012), (0, .012)], "nail", V(0, 0, h), (0, 0, 1), 16, caps=False); t.cyl(V(0, 0, -.045), V(0, 0, h - .003), .0135, "nail", n=10)
    for i in range(3): t.lathe([(.0135, -.002), (.0155, 0), (.0135, .002)], "nail", V(0, 0, h - .018 - i * .010), (0, 0, 1), 10, caps=False)
    t.M = old; n = 18; bm = bmesh.new(); rng = np.random.default_rng(5); q = lambda i: 2 * math.pi * i / n; w = [.027 + rng.uniform(-.002, .007) for _ in range(n)]
    c = bm.verts.new((0, 0, -.002)); a = [bm.verts.new((math.cos(q(i)) * .021, math.sin(q(i)) * .019, .005)) for i in range(n)]; b = [bm.verts.new((math.cos(q(i)) * w[i], math.sin(q(i)) * w[i], 0)) for i in range(n)]; inner = [bm.faces.new((c, a[i], a[(i + 1) % n])) for i in range(n)]
    for i in range(n): j = (i + 1) % n; bm.faces.new((b[i], b[j], a[j], a[i]))
    split(t, bm, inner, "deep2"); return t
def split(t, bm, inner, edge="torn"):
    bm.faces.index_update(); bm.faces.ensure_lookup_table(); idx = {f.index for f in inner}; bm2 = bm.copy(); bm2.faces.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.index in idx], context="FACES"); bmesh.ops.delete(bm2, geom=[f for f in bm2.faces if f.index not in idx], context="FACES"); t.add(bm, edge); t.add(bm2, "deep")
def cut():
    t = Tool("TireCut"); n = 16; L = .30; rng = np.random.default_rng(9); bm = bmesh.new(); inner = []
    R = []
    for i in range(1, n):
        f = i / n; x = (f - .5) * L; k = math.sin(math.pi * f) ** .75; y = .016 * math.sin(f * 4.4 - .4) + rng.uniform(-.002, .002); w = .0215 * k + rng.uniform(-.002, .002); q = (.0060 + .0055 * k) * (.5 + .5 * k) + rng.uniform(-.001, .0022)
        R.append([bm.verts.new(v) for v in ((x, y - w - q, 0), (x, y - w, .003 + .010 * k), (x, y, .003), (x, y + w * .8, .003 + .014 * k), (x, y + w + q, 0))])
    e0, e1 = bm.verts.new((-L / 2, -.007, 0)), bm.verts.new((L / 2, -.012, 0))
    for a, b in zip(R, R[1:]):
        for j in range(4):
            f = bm.faces.new((a[j], b[j], b[j + 1], a[j + 1])); inner += [f] if j in (1, 2) else []
    for j in range(4):
        f = bm.faces.new((e0, R[0][j], R[0][j + 1])); g = bm.faces.new((R[-1][j], e1, R[-1][j + 1])); inner += [f, g] if j in (1, 2) else []
    split(t, bm, inner); return t
COL.update({"torn": ((148, 140, 128), "rubber"), "deep2": ((44, 42, 40), "rubber"), "deep": ((3, 3, 3), "decal"), "nail": ((206, 206, 204), "metal")})
if __name__ == "__main__":
    A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:]); bpy.ops.wm.read_factory_settings(use_empty=True); L = []
    for i, t in enumerate((body(), gauge(), needle(), nail(), cut())): o = t.build(); o.location = (i * 2.0, 0, 0); L.append(o); print("INFO TRIS", o.name, tris(o))
    bpy.context.view_layer.update(); atlas(L, int(A.get("size", 1024)), os.path.join(D, "out", "pump.png"), 1.8); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(D, "out", "pump.blend"))
