import bpy, bmesh, os, math, json
import numpy as np
from mathutils import Vector, noise, Quaternion
here = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
mat = bpy.data.materials.new('Earth')
dirv = Vector((.83, 0, .56)).normalized()
RH = Quaternion((.2, .3, 1), 3.6)
hit = (RH.inverted() @ dirv).normalized()
def uv(me, rest, lava):
    lay = me.uv_layers.new(name='UVMap')
    for f in me.polygons:
        us = []
        for l in f.loop_indices:
            p = rest[me.loops[l].vertex_index]; n = p.normalized()
            u = -math.atan2(n.y, n.x) / (2 * math.pi) + .5
            v = math.atan2(n.z, math.hypot(n.x, n.y)) / math.pi + .5
            us.append([l, u, v, p.length])
        if max(q[1] for q in us) - min(q[1] for q in us) > .5:
            for q in us:
                if q[1] < .5: q[1] += 1
        for l, u, v, r in us:
            lay.data[l].uv = (u * 3 + v * 2, .01 + .48 * min(max((r - .5) / .5, 0), 1)) if f.index in lava else (u, .5 + .5 * min(max(v, .004), .996))
bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=56, v_segments=28, radius=1)
for f in bm.faces: f.smooth = True
me = bpy.data.meshes.new('Earth'); bm.to_mesh(me); bm.free(); me.materials.append(mat)
uv(me, [v.co.copy() for v in me.vertices], set())
o = bpy.data.objects.new('Earth', me); sc.collection.objects.link(o)
def wob(p):
    q = noise.noise_vector(p * 4.5) * .05 + noise.noise_vector(p * 14) * .018
    return (p + q).normalized() * p.length
r = np.random.default_rng(3); S = []
for i in range(20):
    z = 1 - (2 * i + 1) / 20; a = i * 2.39996 + r.random() * .5
    S.append(Vector((math.sqrt(1 - z * z) * math.cos(a), math.sqrt(1 - z * z) * math.sin(a), z)) + Vector(r.normal(0, .12, 3)))
side = hit.orthogonal().normalized()
for sg in (1, -1):
    for i in range(8):
        S.append(hit * sg + (Quaternion(hit, i * 2.39996 + r.random()) @ side) * (.12 + .11 * i))
S = [s.normalized() for s in S]
base = bmesh.new(); bmesh.ops.create_icosphere(base, subdivisions=4, radius=1); src = bpy.data.meshes.new('s'); base.to_mesh(src); base.free()
tot = 0; n = 0
for i, s in enumerate(S):
    bm = bmesh.new(); bm.from_mesh(src)
    for j in sorted(range(len(S)), key=lambda j: -S[j].dot(s))[1:15]:
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=S[j] - s, clear_outer=True)
    far = [v for v in bm.verts if v.co.dot(s) < -.1]
    if far: bmesh.ops.delete(bm, geom=far, context='VERTS')
    if len(bm.faces) < 4: bm.free(); continue
    bmesh.ops.dissolve_degenerate(bm, dist=.012, edges=bm.edges[:])
    for f in bm.faces: f.smooth = True
    ed = [e for e in bm.edges if e.is_boundary]
    for k in (.86, .5):
        g = bmesh.ops.extrude_edge_only(bm, edges=ed)['geom']
        for v in g:
            if isinstance(v, bmesh.types.BMVert): v.co = v.co.normalized() * k
        for f in g:
            if isinstance(f, bmesh.types.BMFace): f.material_index = 1
        ed = [e for e in g if isinstance(e, bmesh.types.BMEdge) and e.is_boundary and abs(e.verts[0].co.length - k) < .01 and abs(e.verts[1].co.length - k) < .01]
    bmesh.ops.contextual_create(bm, geom=ed)
    for f in bm.faces:
        if all(abs(v.co.length - .5) < .01 for v in f.verts): f.material_index = 1
    sharp = [e for e in bm.edges if len({f.material_index for f in e.link_faces}) > 1]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    lav = [f.material_index == 1 for f in bm.faces]
    for v in bm.verts: v.co = wob(v.co)
    bmesh.ops.split_edges(bm, edges=sharp)
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    n += 1; name = 'P%02d' % n
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    L = {f.index for f in me.polygons if f.material_index == 1}
    uv(me, [v.co.copy() for v in me.vertices], L)
    for f in me.polygons: f.material_index = 0
    me.materials.append(mat)
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o)
    c = s * .8
    me.transform(__import__('mathutils').Matrix.Translation(-c)); o.location = c
    me.calc_loop_triangles(); tot += len(me.loop_triangles)
print('PIECES', n, 'TRIS', tot, 'HIT', tuple(hit))
bpy.ops.export_scene.gltf(filepath=os.path.join(here, 'up', 'LastEarth.glb'), export_format='GLB', export_yup=True, export_materials='EXPORT', export_apply=True)
