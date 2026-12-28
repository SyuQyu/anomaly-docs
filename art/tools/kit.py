import bpy, bmesh, math, os, sys
import numpy as np
from mathutils import Vector, Matrix
D = os.path.dirname(os.path.abspath(__file__))
def V(*a): return Vector(a)
SIZES, FLAT = {}, set()
class Tool:
    def __init__(s, name): s.name = name; s.v = []; s.f = []; s.m = []; s.uv = []; s.mats = []; s.M = Matrix.Identity(4)
    def mat(s, n):
        if n not in s.mats: s.mats.append(n)
        return s.mats.index(n)
    def add(s, bm, mat, M=None, uv=None):
        M = s.M @ (M or Matrix.Identity(4)); b = len(s.v); bm.verts.ensure_lookup_table(); bm.verts.index_update()
        loc = [v.co.copy() for v in bm.verts]; s.v += [M @ c for c in loc]; k = s.mat(mat)
        for f in bm.faces:
            idx = [v.index for v in f.verts]
            if M.determinant() < 0: idx = idx[::-1]
            s.f.append([b + i for i in idx]); s.m.append(k); s.uv.append([uv(loc[i]) if uv else (0, 0) for i in idx])
        bm.free()
    def build(s, sharp=38):
        me = bpy.data.meshes.new(s.name); me.from_pydata([tuple(c) for c in s.v], [], s.f); 
        for n in s.mats: me.materials.append(MATS(n))
        me.polygons.foreach_set("material_index", s.m); me.polygons.foreach_set("use_smooth", [True] * len(s.f))
        u = me.uv_layers.new(name="src"); u.data.foreach_set("uv", [c for f in s.uv for p in f for c in p]); me.uv_layers.new(name="atlas")
        me.update(); me.set_sharp_from_angle(angle=math.radians(sharp))
        o = bpy.data.objects.new(s.name, me); bpy.context.scene.collection.objects.link(o); return o
    def box(s, c, size, mat, bevel=0.0, seg=1, rot=None, top=None):
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
        for v in bm.verts:
            v.co = Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))
            if top and v.co.y > 0: v.co.x *= top[0]; v.co.z *= top[1]
        if bevel: bmesh.ops.bevel(bm, geom=list(bm.edges), offset=bevel, segments=seg, profile=0.6, affect="EDGES", clamp_overlap=True)
        s.add(bm, mat, Matrix.Translation(c) @ (rot.to_4x4() if rot else Matrix.Identity(4)))
    def lathe(s, prof, mat, at=(0, 0, 0), axis=(0, 1, 0), n=24, caps=True, squash=None, start=0.0):
        bm = bmesh.new(); rows = []
        for r, h in prof:
            if r < 1e-6: rows.append([bm.verts.new((0, h, 0))])
            else: rows.append([bm.verts.new((math.cos(start + 2 * math.pi * i / n) * r, h, -math.sin(start + 2 * math.pi * i / n) * r)) for i in range(n)])
        for a, b in zip(rows, rows[1:]):
            for i in range(n):
                j = (i + 1) % n
                if len(a) == 1 and len(b) == 1: continue
                if len(a) == 1: bm.faces.new((a[0], b[j], b[i]))
                elif len(b) == 1: bm.faces.new((a[i], a[j], b[0]))
                else: bm.faces.new((a[i], a[j], b[j], b[i]))
        if caps:
            if len(rows[0]) > 1: bm.faces.new(rows[0][::-1])
            if len(rows[-1]) > 1: bm.faces.new(rows[-1])
        q = Vector((0, 1, 0)).rotation_difference(Vector(axis).normalized()).to_matrix().to_4x4()
        M = Matrix.Translation(at) @ q
        if squash: M = M @ Matrix.Diagonal((*squash, 1))
        s.add(bm, mat, M)
    def cyl(s, a, b, r, mat, r2=None, n=16, bevel=0.0):
        a, b = Vector(a), Vector(b); L = (b - a).length; r2 = r if r2 is None else r2
        p = [(r, 0), (r2, L)] if not bevel else [(r - bevel, 0), (r, bevel), (r2, L - bevel), (r2 - bevel, L)]
        s.lathe(p, mat, a, b - a, n)
    def tube(s, pts, r, mat, n=8, per=6, closed=False, ends=True, flat=None):
        P = smooth(pts, per, closed); m = len(P); bm = bmesh.new(); rows = []; up = None
        for i in range(m):
            t = (P[(i + 1) % m] - P[i - 1]) if closed else (P[min(i + 1, m - 1)] - P[max(i - 1, 0)]); t.normalize()
            if up is None: up = Vector((0, 0, 1)) if abs(t.z) < 0.9 else Vector((1, 0, 0))
            up = (up - t * up.dot(t)).normalized(); w = t.cross(up); rr = r(i / (m - 1)) if callable(r) else r
            rows.append([bm.verts.new(P[i] + (up * math.cos(2 * math.pi * k / n) * (flat or 1) + w * math.sin(2 * math.pi * k / n)) * rr) for k in range(n)])
        for i in range(m if closed else m - 1):
            a, b = rows[i], rows[(i + 1) % m]
            for k in range(n): j = (k + 1) % n; bm.faces.new((a[k], a[j], b[j], b[k]))
        if not closed and ends: bm.faces.new(rows[0][::-1]); bm.faces.new(rows[-1])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); s.add(bm, mat)
    def plate(s, loops, depth, mat, M=None, bevel=0.0, seg=1):
        cu = bpy.data.curves.new("c", "CURVE"); cu.dimensions = "2D"; cu.fill_mode = "BOTH"; cu.extrude = max(depth / 2 - bevel, 1e-5); cu.bevel_depth = bevel; cu.bevel_resolution = seg - 1; cu.offset = -bevel
        for q in loops:
            sp = cu.splines.new("POLY"); sp.points.add(len(q) - 1); sp.use_cyclic_u = True
            for p, c in zip(sp.points, q): p.co = (c[0], c[1], 0, 1)
        o = bpy.data.objects.new("c", cu); bpy.context.scene.collection.objects.link(o); dg = bpy.context.evaluated_depsgraph_get(); dg.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bm = bmesh.new(); bm.from_mesh(me)
        bpy.data.objects.remove(o); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.dissolve_degenerate(bm, dist=1e-6, edges=bm.edges); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); s.add(bm, mat, M)
    def decal(s, c, w, h, mat, M=None, bend=None, seg=1, disc=0):
        SIZES[mat] = (w, h)
        bm = bmesh.new()
        if disc:
            vs = [bm.verts.new((math.cos(2 * math.pi * i / disc) * w / 2, math.sin(2 * math.pi * i / disc) * h / 2, 0)) for i in range(disc)]; bm.faces.new(vs)
        else:
            g = [[bm.verts.new(((i / seg - .5) * w, (j - .5) * h, 0)) for i in range(seg + 1)] for j in (0, 1)]
            for i in range(seg): bm.faces.new((g[0][i], g[0][i + 1], g[1][i + 1], g[1][i]))
        T = Matrix.Translation(c) @ (M or Matrix.Identity(4)); uv = lambda p: (p.x / w + .5, p.y / h + .5)
        if bend:
            bm.verts.ensure_lookup_table(); src = {tuple(v.co): None for v in bm.verts}
            k = s.mat(mat); b = len(s.v); bm.verts.index_update(); loc = [v.co.copy() for v in bm.verts]; s.v += [s.M @ Vector(bend(p)) for p in loc]
            for f in bm.faces: s.f.append([b + v.index for v in f.verts]); s.m.append(k); s.uv.append([uv(loc[v.index]) for v in f.verts])
            bm.free(); return
        s.add(bm, mat, T, uv)
def smooth(pts, per, closed=False):
    P = [Vector(p) for p in pts]; out = []; n = len(P)
    for i in range(n if closed else n - 1):
        a = P[i - 1] if closed or i > 0 else P[0] * 2 - P[1]; b, c = P[i], P[(i + 1) % n]; e = P[(i + 2) % n] if closed or i + 2 < n else P[-1] * 2 - P[-2]
        for k in range(per): t = k / per; out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - e) * t * t + (3 * b - a - 3 * c + e) * t ** 3))
    if not closed: out.append(P[-1])
    return out
def lin(c): return tuple(((x / 255) / 12.92 if x / 255 <= .04045 else ((x / 255 + .055) / 1.055) ** 2.4) for x in c)
COL = {
    "red": ((186, 24, 18), "paint"), "redrub": ((196, 30, 22), "rubber"), "black": ((30, 31, 34), "rubber"), "dark": ((48, 50, 55), "rubber"), "grey": ((112, 116, 122), "rubber"),
    "chrome": ((205, 210, 216), "metal"), "steel": ((150, 154, 160), "metal"), "brass": ((214, 168, 74), "metal"), "yellow": ((240, 172, 26), "rubber"),
    "green": ((44, 176, 72), "rubber"), "stop": ((222, 42, 30), "rubber"), "white": ((236, 234, 226), "rubber"), "wood": ((190, 138, 82), "wood"), "straw": ((226, 180, 84), "straw"), "thread": ((190, 30, 24), "rubber"),
    "blue": ((26, 104, 196), "rubber"), "blueL": ((60, 140, 226), "rubber"), "grain": ((196, 178, 142), "grain"), "cloth": ((226, 108, 34), "cloth"), "groove": ((116, 120, 127), "metal"), "tyre": ((26, 27, 29), "rubber"),
    "box": ((178, 22, 16), "paint"), "boxin": ((40, 41, 45), "rubber"), "foam": ((30, 31, 34), "grain"),
}
def node(t, k, **a):
    n = t.nodes.new(k)
    for x, y in a.items(): setattr(n, x, y)
    return n
def MATS(name):
    if name in bpy.data.materials: return bpy.data.materials[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); L = t.links.new
    def math_(op, a, b=None, c=None, clamp=False):
        n = node(t, "ShaderNodeMath", operation=op, use_clamp=clamp)
        for i, x in enumerate((a, b, c)):
            if x is None: continue
            if isinstance(x, (int, float)): n.inputs[i].default_value = x
            else: L(x, n.inputs[i])
        return n.outputs[0]
    def mul(col, f, op="MULTIPLY"):
        n = node(t, "ShaderNodeVectorMath", operation="SCALE"); L(col, n.inputs[0]); L(f, n.inputs["Scale"]) if not isinstance(f, (int, float)) else setattr(n.inputs["Scale"], "default_value", f); return n.outputs[0]
    def mix(a, b, f):
        n = node(t, "ShaderNodeMix", data_type="RGBA"); L(a, n.inputs[6]); L(b, n.inputs[7]) if not isinstance(b, tuple) else setattr(n.inputs[7], "default_value", (*b, 1)); L(f, n.inputs[0]) if not isinstance(f, (int, float)) else setattr(n.inputs[0], "default_value", f); return n.outputs[2]
    geo = node(t, "ShaderNodeNewGeometry"); tc = node(t, "ShaderNodeTexCoord"); sep = node(t, "ShaderNodeSeparateXYZ"); L(geo.outputs["Normal"], sep.inputs[0])
    def noise(scale, detail=3, stretch=None):
        n = node(t, "ShaderNodeTexNoise"); n.inputs["Scale"].default_value = scale; n.inputs["Detail"].default_value = detail; s = tc.outputs["Object"]
        if stretch: mp = node(t, "ShaderNodeMapping"); mp.inputs["Scale"].default_value = stretch; L(s, mp.inputs[0]); s = mp.outputs[0]
        L(s, n.inputs["Vector"]); return n.outputs[0]
    if name.startswith("img:"):
        im = node(t, "ShaderNodeTexImage"); im.image = bpy.data.images.load(os.path.join(D, "img", name[4:] + ".png"), check_existing=True); uv = node(t, "ShaderNodeUVMap", uv_map="src"); L(uv.outputs[0], im.inputs[0]); col = im.outputs[0]; kind = "decal"
    else:
        base, kind = COL[name]; r = node(t, "ShaderNodeRGB"); r.outputs[0].default_value = (*lin(base), 1); col = r.outputs[0]
    ao = node(t, "ShaderNodeAmbientOcclusion", samples=12); ao.inputs["Distance"].default_value = 0.09
    lit = math_("ADD", math_("MULTIPLY", sep.outputs[1], .16), math_("ADD", math_("MULTIPLY", sep.outputs[2], .1), .84))
    if kind == "metal":
        tt = math_("ADD", math_("MULTIPLY", sep.outputs[1], .5), math_("ADD", .5, math_("ADD", math_("MULTIPLY", sep.outputs[0], .12), math_("MULTIPLY", math_("SUBTRACT", noise(5, 1, (1.6, .8, 1)), .5), .85))))
        rp = node(t, "ShaderNodeValToRGB"); L(tt, rp.inputs[0]); e = rp.color_ramp.elements
        e[0].position = 0; e[0].color = (.16, .16, .16, 1); e[1].position = 1; e[1].color = (1.25, 1.25, 1.25, 1)
        for p_, c in ((.3, .30), (.44, .50), (.54, .66), (.64, 1.1), (.76, .56)): q = e.new(p_); q.color = (c, c, c, 1)
        lit = rp.outputs[0]
        col = mul(col, lit); col = mul(col, math_("ADD", .82, math_("MULTIPLY", noise(60, 2), .36)))
    else:
        col = mul(col, lit)
    if kind == "wood": col = mul(col, math_("ADD", .55, math_("MULTIPLY", noise(26, 4, (1, .06, 1)), .9)))
    if kind == "straw": col = mul(col, math_("ADD", .25, math_("MULTIPLY", noise(70, 3, (1, .03, .6)), 1.5)))
    if kind == "grain": col = mul(col, math_("ADD", .35, math_("MULTIPLY", noise(190, 1), 1.3)))
    if kind == "cloth": col = mul(col, math_("ADD", .7, math_("MULTIPLY", noise(20, 3), .6)))
    if kind == "canvas": col = mul(mul(col, math_("ADD", .42, math_("MULTIPLY", noise(6, 6), 1.1))), math_("ADD", .72, math_("MULTIPLY", noise(150, 1), .56)))
    if kind == "leather": col = mul(mul(col, math_("ADD", .5, math_("MULTIPLY", noise(9, 6), 1))), math_("ADD", .8, math_("MULTIPLY", noise(80, 2), .4)))
    if kind == "rubber": col = mul(col, math_("ADD", .72, math_("MULTIPLY", noise(17, 5), .5)))
    if kind == "paint": col = mul(col, math_("ADD", .62, math_("MULTIPLY", noise(9, 6), .7)))
    if kind in ("metal", "paint", "rubber"):
        bv = node(t, "ShaderNodeBevel", samples=8); bv.inputs["Radius"].default_value = .006; dt = node(t, "ShaderNodeVectorMath", operation="DOT_PRODUCT"); L(bv.outputs[0], dt.inputs[0]); L(geo.outputs["Normal"], dt.inputs[1])
        edge = math_("MULTIPLY", math_("SUBTRACT", 1, dt.outputs["Value"]), 5, clamp=True)
        if kind == "paint": edge = math_("MULTIPLY", edge, math_("MULTIPLY", math_("SUBTRACT", noise(22, 4), .42), 5, clamp=True), clamp=True); col = mix(col, lin((196, 186, 178)), math_("MULTIPLY", edge, .75))
        else: col = mix(col, tuple(min(1, c * 1.9 + .05) for c in lin(COL[name][0])), math_("MULTIPLY", edge, .5 if kind == "metal" else .32))
    k = math_("ADD", .3, math_("MULTIPLY", math_("POWER", ao.outputs["AO"], 1.3), .7)) if kind != "decal" else math_("ADD", .7, math_("MULTIPLY", ao.outputs["AO"], .3))
    col = mul(col, k)
    em = node(t, "ShaderNodeEmission"); L(col, em.inputs[0]); out = node(t, "ShaderNodeOutputMaterial"); L(em.outputs[0], out.inputs[0]); return m
def atlas(objs, size, file, boost=2.2, margin=0.004, shape="CONCAVE"):
    sc = bpy.context.scene; bpy.ops.object.select_all(action="DESELECT")
    for o in objs: o.data.uv_layers.active = o.data.uv_layers["atlas"]; o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]; bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=margin, area_weight=0.2, correct_aspect=True, scale_to_bounds=False); bpy.ops.object.mode_set(mode="OBJECT")
    for o in objs:
        u = o.data.uv_layers["atlas"].data; q = o.data.uv_layers["src"].data; me = o.data; area = lambda p: abs(sum(u[i].uv.cross(u[j].uv) for i, j in zip(p.loop_indices, list(p.loop_indices)[1:] + [p.loop_indices[0]]))) / 2
        rest = [p for p in me.polygons if not me.materials[p.material_index].name.startswith("img:")]; k = math.sqrt(sum(area(p) for p in rest) / max(1e-9, sum(p.area for p in rest))) if rest else .13
        for p in me.polygons:
            n = me.materials[p.material_index].name
            if n in FLAT:
                for i in p.loop_indices: u[i].uv = (q[i].uv.x * SIZES[n][0] * k, q[i].uv.y * SIZES[n][1] * k)
    boosted(objs, boost)
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.select_all(action="SELECT"); bpy.ops.uv.pack_islands(udim_source="CLOSEST_UDIM", rotate=True, scale=True, margin_method="SCALED", margin=margin, shape_method=shape); bpy.ops.object.mode_set(mode="OBJECT")
    inside(objs)
    img = bpy.data.images.new(os.path.basename(file), size, size); used = set()
    for o in objs:
        for m in o.data.materials:
            if m.name in used: continue
            used.add(m.name); n = m.node_tree.nodes.new("ShaderNodeTexImage"); n.image = img; n.name = "BAKE"; uv = m.node_tree.nodes.new("ShaderNodeUVMap"); uv.uv_map = "atlas"; m.node_tree.links.new(uv.outputs[0], n.inputs[0]); m.node_tree.nodes.active = n
    sc.render.engine = "CYCLES"; sc.cycles.samples = 12; sc.cycles.use_denoising = False; sc.render.bake.margin = 6; sc.view_settings.view_transform = "Standard"
    bpy.ops.object.bake(type="EMIT", margin=6); img.filepath_raw = file; img.file_format = "PNG"; img.save()
    fin = bpy.data.materials.new(os.path.splitext(os.path.basename(file))[0]); fin.use_nodes = True; n = fin.node_tree.nodes.new("ShaderNodeTexImage"); n.image = img; fin.node_tree.links.new(n.outputs[0], fin.node_tree.nodes["Principled BSDF"].inputs[0]); fin.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = .55
    for o in objs:
        o.data.uv_layers.remove(o.data.uv_layers["src"]); o.data.uv_layers["atlas"].name = "UVMap"
        o.data.materials.clear(); o.data.materials.append(fin); o.data.polygons.foreach_set("material_index", [0] * len(o.data.polygons))
    return fin
def boosted(objs, k):
    for o in objs:
        me = o.data; u = me.uv_layers["atlas"].data; left = [p for p in me.polygons if me.materials[p.material_index].name.startswith("img:")]
        while left:
            grp = [left.pop()]; vs = set(grp[0].vertices); go = True
            while go:
                go = False
                for p in list(left):
                    if vs & set(p.vertices): grp.append(p); vs |= set(p.vertices); left.remove(p); go = True
            li = [i for p in grp for i in p.loop_indices]; c = sum((u[i].uv for i in li), Vector((0, 0))) / len(li)
            for i in li: u[i].uv = c + (u[i].uv - c) * k
def inside(objs):
    P = [d.uv for o in objs for d in o.data.uv_layers["atlas"].data]; a = Vector((min(p.x for p in P), min(p.y for p in P))); b = Vector((max(p.x for p in P), max(p.y for p in P)))
    if a.x >= 0 and a.y >= 0 and b.x <= 1 and b.y <= 1: return
    k = .994 / max(b.x - a.x, b.y - a.y)
    for o in objs:
        for d in o.data.uv_layers["atlas"].data: d.uv = (d.uv - a) * k + Vector((.003, .003))
def tris(o): return sum(len(p.vertices) - 2 for p in o.data.polygons)
