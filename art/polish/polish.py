import os, sys; D0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D0, "..", "tools"))
import kit; from kit import *
kit.D = D0
COL.update({"sponge": ((236, 118, 30), "grain"), "grip": ((44, 46, 51), "rubber"), "stripe": ((196, 30, 22), "rubber"), "tin": ((214, 176, 96), "metal"), "rimtin": ((222, 200, 150), "metal"), "duster": ((120, 172, 206), "plush"), "hemline": ((74, 122, 160), "plush"), "cream": ((226, 214, 182), "rubber")})
keep = MATS
def plush(name):
    if name in bpy.data.materials: return bpy.data.materials[name]
    COL[name + "_"] = (COL[name][0], "grain"); m = keep(name + "_"); m.name = name; return m
kit.MATS = lambda n: plush(n) if n in COL and COL[n][1] == "plush" else keep(n)
Z = (0, 0, 1)
def hash2(x, y, s): v = math.sin(x * 12.9898 * s + y * 78.233 + s * 3.1) * 43758.5453; return v - math.floor(v)
def soft(x, y, k, s):
    x, y = x * k, y * k; i, j = math.floor(x), math.floor(y); f, g = x - i, y - j; f, g = f * f * (3 - 2 * f), g * g * (3 - 2 * g)
    return (hash2(i, j, s) * (1 - f) + hash2(i + 1, j, s) * f) * (1 - g) + (hash2(i, j + 1, s) * (1 - f) + hash2(i + 1, j + 1, s) * f) * g - .5
def pad():
    t = Tool("PolishPad")
    t.lathe([(0, .004), (.52, 0), (.588, .010), (.625, .045), (.632, .09), (.620, .135), (.588, .165), (.54, .172)], "sponge", axis=Z, n=40, caps=False)
    t.lathe([(.520, .168), (.530, .176), (.530, .204), (.518, .214), (.40, .220)], "black", axis=Z, n=40, caps=False)
    t.lathe([(.405, .214), (.410, .232), (.385, .262), (.335, .300), (.316, .340), (.332, .388), (.352, .430), (.352, .470), (.330, .516), (.268, .560), (.160, .588), (0, .598)], "grip", axis=Z, n=36, caps=False)
    t.lathe([(.411, .222), (.419, .226), (.419, .240), (.402, .250)], "stripe", axis=Z, n=36, caps=False)
    return t
def smear():
    t = Tool("PolishPaste"); bm = bmesh.new(); n = 56; rows = []
    prof = [(-.030, .001), (.012, .004), (.034, .022), (.022, .044), (-.004, .050)]
    for r, h in prof:
        rows.append([bm.verts.new((math.cos(a) * q, math.sin(a) * q, max(h * (1 + 1.5 * soft(math.cos(a) * 2 + 9, math.sin(a) * 2 + 9, 2.2, 5)), .001)) ) for a, q in ((2 * math.pi * i / n, .620 + r * (1 + 2.4 * max(0, soft(math.cos(2 * math.pi * i / n) + 4, math.sin(2 * math.pi * i / n) + 4, 3.1, 7) + .15)) + .02 * soft(math.cos(2 * math.pi * i / n) + 4, math.sin(2 * math.pi * i / n) + 4, 6, 3)) for i in range(n))])
    for a, b in zip(rows, rows[1:]):
        for i in range(n): j = (i + 1) % n; bm.faces.new((a[i], a[j], b[j], b[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); t.add(bm, "cream"); return t
def cloth():
    t = Tool("PolishCloth")
    def sheet(w, h, turn, z, thick, mound, seed, nx, ny, at=(0, 0)):
        top, low, on = [], [], []; bm = bmesh.new(); c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn)); hem = .045
        cut = lambda n, L: [-1, -1 + hem * 2 / L] + [-1 + hem * 2 / L + (2 - hem * 4 / L) * i / (n - 2) for i in range(1, n - 2)] + [1 - hem * 2 / L, 1]
        U, W = cut(nx, w), cut(ny, h)
        for j in range(ny + 1):
            for i in range(nx + 1):
                u, v = U[i], W[j]; k = (abs(u) ** 14 + abs(v) ** 14) ** (1 / 14); g = max(abs(u), abs(v)); q = g / k if k > 1e-6 else 1
                x, y = u * q * w / 2, v * q * h / 2; e = max(0, g - .4) / .6
                x += .14 * e * soft(x + seed, y, 1.9, seed); y += .14 * e * soft(x + 5, y + seed, 1.7, seed + 1)
                r = math.hypot(x, y * 1.12); a = math.atan2(y, x); m = mound * math.exp(-(r / .36) ** 2.6)
                fold = 0
                for ang, off, wid, amp in FOLDS if mound else ():
                    d = -math.sin(ang) * x + math.cos(ang) * y - off - .05 * math.sin((math.cos(ang) * x + math.sin(ang) * y) * 5 + seed); l = math.cos(ang) * x + math.sin(ang) * y
                    fold += amp * math.exp(-(d / wid) ** 2) * max(0, min(1, (l - .16) / .16)) * (1 - .35 * max(0, l - .5))
                zz = z + thick + m + fold + (.05 if mound else .015) * soft(x + 7, y + 7, 3.4, seed + 4) + .035 * e * soft(x + 1, y + 9, 2.6, seed + 6); edge = max(0, g - .93) / .07
                zz = zz - (zz - z - thick * .5) * edge ** 2 * .55; p = (at[0] + x * c - y * s, at[1] + x * s + y * c); top.append(bm.verts.new((*p, max(zz, z + .010)))); low.append(bm.verts.new((*p, z)))
        f = lambda i, j: j * (nx + 1) + i; rim = []
        for j in range(ny):
            for i in range(nx): q = bm.faces.new((top[f(i, j)], top[f(i + 1, j)], top[f(i + 1, j + 1)], top[f(i, j + 1)])); (rim if i in (0, nx - 1) or j in (0, ny - 1) else on).append(q)
        ring = [f(i, 0) for i in range(nx)] + [f(nx, j) for j in range(ny)] + [f(i, ny) for i in range(nx, 0, -1)] + [f(0, j) for j in range(ny, 0, -1)]
        for a_, b_ in zip(ring, ring[1:] + ring[:1]): rim.append(bm.faces.new((low[a_], low[b_], top[b_], top[a_])))
        for v in [v for v in bm.verts if not v.link_faces]: bm.verts.remove(v)
        for q in rim: q.tag = True
        for want, m_ in ((False, "duster"), (True, "hemline")):
            n_ = bm.copy(); n_.faces.ensure_lookup_table(); bm.faces.ensure_lookup_table(); bmesh.ops.delete(n_, geom=[n_.faces[i] for i, q in enumerate(bm.faces) if q.tag != want], context="FACES"); t.add(n_, m_)
        bm.free()
    FOLDS = [(math.radians(d), o, w_, a_) for d, o, w_, a_ in ((38, .02, .055, .10), (74, -.03, .05, .075), (118, .02, .06, .10), (152, -.02, .05, .08), (-8, .03, .06, .085), (-52, 0, .055, .10), (-96, .02, .05, .07), (-140, -.02, .06, .095))]
    sheet(1.66, 1.36, -5, 0, .030, 0, 2.0, 14, 12, (.02, -.03))
    sheet(1.62, 1.32, 5, .032, .030, 0, 5.0, 14, 12, (-.02, .02))
    sheet(1.56, 1.26, -1, .064, .034, .46, 8.0, 34, 28)
    return t
def tin():
    t = Tool("PolishTin"); r, h = .52, .34
    t.lathe([(0, -h + .012), (r - .05, -h + .012), (r - .025, -h), (r - .008, -h + .006), (r, -h + .022), (r, -h + .034)], "tin", axis=Z, n=48, caps=False)
    t.lathe([(r, -.036), (r + .012, -.030), (r + .016, -.016), (r + .010, -.003), (r - .004, .002), (r - .018, -.004), (r - .022, -.018), (r - .022, -.05)], "rimtin", axis=Z, n=48, caps=False)
    q = (h - .070); t.decal((0, 0, 0), 2 * math.pi * r, q, "img:label", bend=lambda p: (math.sin(p.x / r) * (r + .0005), -math.cos(p.x / r) * (r + .0005), -h + .034 + q / 2 + p.y), seg=48)
    t.decal((0, 0, -.030), (r - .020) * 2, (r - .020) * 2, "img:paste", disc=48)
    return t
if __name__ == "__main__":
    bpy.ops.wm.read_factory_settings(use_empty=True); objs = [f().build(s) for f, s in ((pad, 40), (smear, 80), (cloth, 80), (tin, 40))]; print("INFO", {o.name: tris(o) for o in objs}, sum(tris(o) for o in objs))
    [setattr(n, "only_local", True) for m in bpy.data.materials if m.use_nodes for n in m.node_tree.nodes if n.type == "AMBIENT_OCCLUSION"]
    atlas(objs, 1024, os.path.join(D0, "out", "polish.png"), boost=1.7); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(D0, "out", "polish.blend"), compress=True)
