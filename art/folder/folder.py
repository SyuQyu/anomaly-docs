import bpy, bmesh, math, os, sys, json
import numpy as np
from mathutils import Vector, Matrix
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from spec import *
SIZE = {"CaseFolder": (1024, 1024), "CasePapers": (2048, 1024)}
class Shape:
    def __init__(s, name, atlas): s.name, s.atlas, s.v, s.f, s.uv = name, atlas, [], [], []
    def px(s, r, u, v): w, h = SIZE[s.atlas]; return ((r[0] + (r[2] - r[0]) * u) / w, 1 - (r[1] + (r[3] - r[1]) * (1 - v)) / h)
    def slab(s, q, z, t, box, front, back, edge, M=Matrix.Identity(4), mirror=True):
        x0, y0, x1, y1 = box; n = len(q); b = len(s.v); f = lambda p: ((p[0] - x0) / (x1 - x0), (p[1] - y0) / (y1 - y0))
        s.v += [M @ Vector((p[0], p[1], z + t)) for p in q] + [M @ Vector((p[0], p[1], z)) for p in q]
        s.f.append([b + i for i in range(n)]); s.uv.append([s.px(front, *f(p)) for p in q])
        g = [f(p) for p in q]; s.f.append([b + n + i for i in range(n)][::-1]); s.uv.append([s.px(back, 1 - u if mirror else u, v) for u, v in g][::-1])
        for i in range(n): j = (i + 1) % n; s.f.append([b + i, b + n + i, b + n + j, b + j]); s.uv.append([s.px(edge, *c) for c in ((.2, .8), (.2, .2), (.8, .2), (.8, .8))])
    def tube(s, P, r, n, rect):
        P = [Vector(p) for p in P]; m = len(P); up = Vector((0, 0, 1)); rows = []; b = len(s.v)
        for i in range(m):
            t = (P[min(i + 1, m - 1)] - P[max(i - 1, 0)]).normalized(); u = (up - t * up.dot(t)).normalized(); w = t.cross(u)
            for k in range(n): a = 2 * math.pi * k / n; s.v.append(P[i] + (u * math.cos(a) + w * math.sin(a)) * r)
        for i in range(m - 1):
            for k in range(n): j = (k + 1) % n; s.f.append([b + i * n + k, b + i * n + j, b + (i + 1) * n + j, b + (i + 1) * n + k]); a, c = k / n, (k + 1) / n; s.uv.append([s.px(rect, .3, a), s.px(rect, .3, c), s.px(rect, .7, c), s.px(rect, .7, a)])
        for e, rev in ((0, False), (m - 1, True)): q = [b + e * n + k for k in range(n)]; s.f.append(q[::-1] if not rev else q); s.uv.append([s.px(rect, .5, .5)] * n)
    def build(s):
        me = bpy.data.meshes.new(s.name); me.from_pydata([tuple(c) for c in s.v], [], s.f); u = me.uv_layers.new(name="UVMap"); u.data.foreach_set("uv", [c for f in s.uv for p in f for c in p])
        me.materials.append(mat(s.atlas)); me.polygons.foreach_set("use_smooth", [s.name == "Clip"] * len(s.f)); me.update(); me.validate()
        bm = bmesh.new(); bm.from_mesh(me); vol = bm.calc_volume(signed=True); bm.free()
        if vol < 0: me.flip_normals()
        o = bpy.data.objects.new(s.name, me); bpy.context.scene.collection.objects.link(o); print("INFO", s.name, sum(len(f) - 2 for f in s.f), "vol", round(vol, 6)); return o
def mat(n):
    if n in bpy.data.materials: return bpy.data.materials[n]
    m = bpy.data.materials.new(n); m.use_nodes = True; t = m.node_tree; i = t.nodes.new("ShaderNodeTexImage"); i.image = bpy.data.images.load(os.path.join(D, "out", n + ".png")); t.links.new(i.outputs[0], t.nodes["Principled BSDF"].inputs[0]); t.nodes["Principled BSDF"].inputs["Roughness"].default_value = .8; return m
def outline(pts, k=5):
    out = []; n = len(pts)
    for i, (x, y, r) in enumerate(pts):
        if r <= 0: out.append((x, y)); continue
        c = Vector((x, y)); a = (Vector(pts[i - 1][:2]) - c); b = (Vector(pts[(i + 1) % n][:2]) - c); a.normalize(); b.normalize(); p, q = c + a * r, c + b * r
        for j in range(k + 1): t = j / k; out.append(tuple(p * (1 - t) ** 2 + c * 2 * t * (1 - t) + q * t ** 2))
    return out
def leaf(name):
    s = Shape("Sheet" + name, "CasePapers"); x, w = TABS[name]; top = SH; a, b = x, x + w; r = .012
    q = outline([(0, 0, r), (SW, 0, r), (SW, top, r), (b + .022, top, .012), (b, top + TH, .014), (a, top + TH, .014), (a - .022, top, .012), (0, top, r)] if a - .022 > 0 else [])
    s.slab(q, 0, .003, (0, 0, SW, SH + TH), P[name], P["plain"], P["pedge"]); return s
def main():
    bpy.ops.wm.read_factory_settings(use_empty=True); L = []
    b = Shape("Back", "CaseFolder"); q = outline([(0, -H / 2, 0), (W, -H / 2, .035), (W, TAB["y0"] - .03, .012), (W + TAB["w"], TAB["y0"], .02), (W + TAB["w"], TAB["y1"], .02), (W, TAB["y1"] + .03, .012), (W, H / 2, .035), (0, H / 2, 0)])
    b.slab(q, -T, T, (0, -H / 2, W + .0651, H / 2), R["back"], R["back"], R["edge"]); L.append(b)
    c = Shape("Cover", "CaseFolder"); c.slab(outline([(-W, -H / 2, .035), (0, -H / 2, 0), (0, H / 2, 0), (-W, H / 2, .035)]), -T, T, (-W, -H / 2, 0, H / 2), R["in"], R["out"], R["edge"]); L.append(c)
    k = Shape("IndexCard", "CasePapers"); k.slab(outline([(CX0, CY0, .012), (CX0 + CW, CY0, .012), (CX0 + CW, CY0 + CH, .012), (CX0, CY0 + CH, .012)]), 0, .003, (CX0, CY0, CX0 + CW, CY0 + CH), P["card"], P["plain"], P["pedge"]); L.append(k)
    g = Shape("Stack", "CasePapers")
    for i, (a, dx, dy) in enumerate(((1.5, .012, -.006), (-.9, -.006, .004), (.5, .006, 0))):
        M = Matrix.Translation((SX0 + SW / 2 + dx, SY0 + SH / 2 + dy - .004, i * .0022)) @ Matrix.Rotation(math.radians(a), 4, "Z"); g.slab(outline([(-SW / 2, -SH / 2, .008), (SW / 2, -SH / 2, .008), (SW / 2, SH / 2, .008), (-SW / 2, SH / 2, .008)], 3), 0, .002, (-SW / 2, -SH / 2, SW / 2, SH / 2), P["plain"], P["plain"], P["pedge"], M)
    L.append(g)
    for n in TABS: L.append(leaf(n))
    f = Shape("Photo", "CasePapers"); f.slab(outline([(-PW / 2, -PH / 2, .008), (PW / 2, -PH / 2, .008), (PW / 2, PH / 2, .008), (-PW / 2, PH / 2, .008)], 3), 0, .004, (-PW / 2, -PH / 2, PW / 2, PH / 2), P["photo"], P["plain"], P["pedge"]); L.append(f)
    p = Shape("Clip", "CasePapers"); z = .0075; lo = -.0065; arc = lambda cx, cy, r, a, b, z, n=7: [(cx + math.cos(math.radians(a + (b - a) * i / n)) * r, cy + math.sin(math.radians(a + (b - a) * i / n)) * r, z) for i in range(n + 1)]
    path = [(-.030, .0135, z)] + arc(.046, 0, .0135, 90, -90, z) + arc(-.040, .0025, .016, -90, -270, z) + [(0, .0185, z)] + arc(.056, 0, .0185, 90, -90, z) + [(-.022, -.0185, z)]
    p.tube(path, .0036, 6, P["metal"]); L.append(p)
    for s in L: s.build()
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(D, "out", "folder.blend"))
if __name__ == "__main__": main()
