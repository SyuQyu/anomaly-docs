import bpy, bmesh, sys, os, math
import numpy as np
from mathutils import Vector, noise, Quaternion, Matrix
here = os.path.dirname(os.path.abspath(__file__))
stage = sys.argv[-1]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'
sc.cycles.device = 'CPU'
sc.cycles.samples = 40
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 3
sc.render.film_transparent = True
sc.render.image_settings.file_format = 'PNG'
sc.render.image_settings.color_mode = 'RGBA'
sc.view_settings.view_transform = 'Standard'
sc.render.threads_mode = 'FIXED'
sc.render.threads = 4
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (.012, .014, .022, 1)
rng = np.random.default_rng(7)
SUN = Vector((-.62, -.40, .68) if stage in ('near', 'crack', 'burst') else (.80, -.42, .42)).normalized()
if stage == 'other': SUN = Vector((.88, -.12, .40)).normalized()
if stage == 'home': SUN = Vector((-.75, -.45, .45)).normalized()
def nodes(name):
    m = bpy.data.materials.new(name); m.use_nodes = True
    t = m.node_tree; t.nodes.clear()
    return m, t, t.nodes.new('ShaderNodeOutputMaterial')
def crust(name, glow):
    m, t, o = nodes(name)
    a = t.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'rest'
    def img(f, cs):
        n = t.nodes.new('ShaderNodeTexEnvironment'); n.image = bpy.data.images.load(os.path.join(here, f)); n.image.colorspace_settings.name = cs
        t.links.new(a.outputs['Vector'], n.inputs[0]); return n
    b = t.nodes.new('ShaderNodeBsdfPrincipled')
    t.links.new(img(name + '.png', 'sRGB').outputs[0], b.inputs['Base Color'])
    t.links.new(img('rough.png', 'Non-Color').outputs[0], b.inputs['Roughness'])
    e = img(name + '_light.png', 'sRGB')
    t.links.new(e.outputs[0], b.inputs['Emission Color'])
    g = t.nodes.new('ShaderNodeNewGeometry'); d = t.nodes.new('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'; d.inputs[1].default_value = SUN; t.links.new(g.outputs['Normal'], d.inputs[0])
    q = t.nodes.new('ShaderNodeMapRange'); q.inputs[1].default_value = -.12; q.inputs[2].default_value = .30; q.inputs[3].default_value = glow; q.inputs[4].default_value = glow * .04; t.links.new(d.outputs['Value'], q.inputs[0]); t.links.new(q.outputs[0], b.inputs['Emission Strength'])
    t.links.new(b.outputs[0], o.inputs[0]); return m
def lava(power):
    m, t, o = nodes('lava')
    a = t.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'rest'
    l = t.nodes.new('ShaderNodeVectorMath'); l.operation = 'LENGTH'; t.links.new(a.outputs['Vector'], l.inputs[0])
    n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 9; t.links.new(a.outputs['Vector'], n.inputs['Vector'])
    k = t.nodes.new('ShaderNodeMath'); k.operation = 'MULTIPLY_ADD'; k.inputs[1].default_value = .22; t.links.new(n.outputs[0], k.inputs[0]); t.links.new(l.outputs['Value'], k.inputs[2])
    r = t.nodes.new('ShaderNodeValToRGB'); c = r.color_ramp
    c.elements[0].position = .62; c.elements[0].color = (1, .52, .16, 1)
    c.elements[1].position = 1.0; c.elements[1].color = (.012, .006, .005, 1)
    x = c.elements.new(.80); x.color = (.95, .17, .02, 1); x = c.elements.new(.92); x.color = (.22, .02, .005, 1)
    t.links.new(k.outputs[0], r.inputs[0])
    e = t.nodes.new('ShaderNodeEmission'); e.inputs[1].default_value = power; t.links.new(r.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], o.inputs[0]); return m
def emit(col, s):
    m, t, o = nodes('e'); e = t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (*col, 1); e.inputs[1].default_value = s; t.links.new(e.outputs[0], o.inputs[0]); return m
def air(col, s):
    m, t, o = nodes('air')
    g = t.nodes.new('ShaderNodeNewGeometry')
    f = t.nodes.new('ShaderNodeLayerWeight'); f.inputs[0].default_value = .5
    p = t.nodes.new('ShaderNodeMath'); p.operation = 'POWER'; p.inputs[1].default_value = 3.2; t.links.new(f.outputs['Facing'], p.inputs[0])
    d = t.nodes.new('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'; d.inputs[1].default_value = SUN; t.links.new(g.outputs['Normal'], d.inputs[0])
    q = t.nodes.new('ShaderNodeMapRange'); q.inputs[1].default_value = -.35; q.inputs[2].default_value = .7; q.inputs[3].default_value = .10; q.inputs[4].default_value = 1; t.links.new(d.outputs['Value'], q.inputs[0])
    k = t.nodes.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; t.links.new(p.outputs[0], k.inputs[0]); t.links.new(q.outputs[0], k.inputs[1])
    e = t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (*col, 1); e.inputs[1].default_value = s
    tr = t.nodes.new('ShaderNodeBsdfTransparent'); mx = t.nodes.new('ShaderNodeMixShader')
    t.links.new(k.outputs[0], mx.inputs[0]); t.links.new(tr.outputs[0], mx.inputs[1]); t.links.new(e.outputs[0], mx.inputs[2]); t.links.new(mx.outputs[0], o.inputs[0]); return m
def ball(mat, r, seg=5):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=seg, radius=1)
    la = bm.verts.layers.float_vector.new('rest')
    for v in bm.verts: v[la] = v.co.copy(); v.co *= r
    for f in bm.faces: f.smooth = True
    me = bpy.data.meshes.new('b'); bm.to_mesh(me); bm.free(); me.materials.append(mat)
    o = bpy.data.objects.new('b', me); sc.collection.objects.link(o); return o
def wob(p):
    q = noise.noise_vector(p * 4.5) * .055 + noise.noise_vector(p * 14) * .022
    return (p + q).normalized() * p.length
def shatter(mat, lav, hit, count, seed):
    r = np.random.default_rng(seed); S = []
    for i in range(count):
        z = 1 - (2 * i + 1) / count; a = i * 2.39996 + r.random() * .5
        S.append(Vector((math.sqrt(1 - z * z) * math.cos(a), math.sqrt(1 - z * z) * math.sin(a), z)) + Vector(r.normal(0, .12, 3)))
    side = hit.orthogonal().normalized()
    for i in range(count // 2):
        a = r.random() * 6.283; s = abs(r.normal(0, .55))
        S.append(hit + (Quaternion(hit, a) @ side) * s)
    S = [s.normalized() for s in S]
    base = bmesh.new(); bmesh.ops.create_icosphere(base, subdivisions=5, radius=1); src = bpy.data.meshes.new('s'); base.to_mesh(src); base.free()
    out = []
    for i, s in enumerate(S):
        bm = bmesh.new(); bm.from_mesh(src)
        for j in sorted(range(len(S)), key=lambda j: -S[j].dot(s))[1:15]:
            bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=S[j] - s, clear_outer=True)
        far = [v for v in bm.verts if v.co.dot(s) < -.1]
        if far: bmesh.ops.delete(bm, geom=far, context='VERTS')
        if len(bm.faces) < 4: bm.free(); continue
        for f in bm.faces: f.smooth = True
        ed = [e for e in bm.edges if e.is_boundary]
        for k in (.88, .70, .5):
            g = bmesh.ops.extrude_edge_only(bm, edges=ed)['geom']
            for v in g:
                if isinstance(v, bmesh.types.BMVert): v.co = v.co.normalized() * k
            for f in g:
                if isinstance(f, bmesh.types.BMFace): f.material_index = 1
            ed = [e for e in g if isinstance(e, bmesh.types.BMEdge) and e.is_boundary and abs(e.verts[0].co.length - k) < .01 and abs(e.verts[1].co.length - k) < .01]
        bmesh.ops.contextual_create(bm, geom=ed)
        for f in bm.faces:
            if all(abs(v.co.length - .5) < .01 for v in f.verts): f.material_index = 1
        la = bm.verts.layers.float_vector.new('rest')
        for v in bm.verts: v.co = wob(v.co); v[la] = v.co.copy()
        c = s * .82
        for v in bm.verts: v.co -= c
        me = bpy.data.meshes.new('p'); bm.to_mesh(me); bm.free()
        me.materials.append(mat); me.materials.append(lav)
        o = bpy.data.objects.new('p', me); sc.collection.objects.link(o); o.location = c
        out.append((o, s, c))
    return out
def cubes(pos, size, mat, seed=1):
    r = np.random.default_rng(seed); n = len(pos)
    u = np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], float)
    F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    q, _ = np.linalg.qr(r.normal(size=(n, 3, 3)))
    st = r.uniform(.5, 1.3, (n, 1, 3))
    V = np.einsum('nij,nkj->nki', q, u[None] * st * np.asarray(size).reshape(-1, 1, 1)) + np.asarray(pos)[:, None]
    fs = [tuple(i * 8 + k for k in f) for i in range(n) for f in F]
    me = bpy.data.meshes.new('c'); me.from_pydata(V.reshape(-1, 3).tolist(), [], fs); me.materials.append(mat)
    o = bpy.data.objects.new('c', me); sc.collection.objects.link(o); return o
def lamp(p, col, e, r=.3):
    l = bpy.data.lights.new('l', 'POINT'); l.energy = e; l.color = col; l.shadow_soft_size = r
    o = bpy.data.objects.new('l', l); sc.collection.objects.link(o); o.location = p
s = bpy.data.lights.new('s', 'SUN'); s.energy = 7; s.angle = .02; s.color = (1, .95, .88)
so = bpy.data.objects.new('s', s); sc.collection.objects.link(so); so.rotation_euler = SUN.to_track_quat('Z', 'Y').to_euler()
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); sc.collection.objects.link(co); sc.camera = co
cam.lens = 60; co.location = (0, -9, 0); co.rotation_euler = (math.pi / 2, 0, 0)
RH = Quaternion((.2, .3, 1), 3.6); RO = Quaternion((.2, .3, 1), 3.45)
def pose(o, q, p): o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = q; o.location = p
H = crust('home', 2.6); O = H
dirv = Vector((.83, 0, .56)).normalized()
def two(gap):
    d = dirv * (1 + gap / 2); return -d, d
sc.render.resolution_x, sc.render.resolution_y = 1280, 720
if stage in ('home', 'other'):
    sc.render.resolution_x = sc.render.resolution_y = 900
    co.location = (0, -7, 0); cam.lens = 100
    pose(ball(H if stage == 'home' else O, 1, 6), RH if stage == 'home' else RO, (0, 0, 0))
    ball(air((.35, .6, 1), 1.6), 1.025, 6)
elif stage == 'near':
    co.location = (0, -11.5, 0)
    a, b = two(.10)
    pose(ball(H, 1, 6), RH, a); pose(ball(O, 1, 6), RO, b)
    ball(air((.35, .6, 1), 1.5), 1.025, 6).location = a; ball(air((.35, .6, 1), 1.5), 1.025, 6).location = b
    lamp((0, -.12, 0), (1, .45, .15), 18, .05)
elif stage in ('crack', 'burst'):
    L = lava(5 if stage == 'crack' else 6)
    a, b = two(-.34 if stage == 'crack' else -.5)
    r = np.random.default_rng(5)
    for m, q, p, sg, sd in ((H, RH, a, 1, 1), (O, RO, b, -1, 2)):
        hit = (q.inverted() @ (dirv * sg)).normalized()
        for o, sv, c in shatter(m, L, hit, 44, sd):
            wd = q @ sv; near = max(0, (wd.dot(dirv * sg) + .55) / 1.55)
            wc = p + q @ c
            if stage == 'crack':
                k = .012 + .16 * near ** 3; tw = .25 * near ** 4; wc = wc + wd * k
                if near > .88: wc += (wd - dirv * sg * wd.dot(dirv * sg)).normalized() * .30 * r.random() + Vector((0, -.12, 0))
                o.scale = (1 - .035 - .05 * near,) * 3
            else:
                out = wc.normalized(); k = .16 + 1.05 * near ** 1.5 * (.5 + r.random()); tw = 1.5 * near + .12
                wc = wc + wd * .14 + out * k
                o.scale = (1 - .06 - .25 * near,) * 3
            pose(o, Quaternion(Vector(r.normal(size=3)).normalized(), tw * r.uniform(-1, 1)) @ q, wc)
        if stage == 'crack':
            g = ball(L, .74); g.location = p
            for v in g.data.attributes['rest'].data: v.vector = v.vector * .70
    perp = np.array(Vector((0, 1, 0)).cross(dirv)); dv = np.array(dirv)
    def spray(n, lo, hi, thick, sd):
        q = np.random.default_rng(sd); an = q.random(n) * 6.283; R = lo + (hi - lo) * q.random(n) ** 1.6
        return (np.cos(an) * R)[:, None] * perp + (np.sin(an) * R)[:, None] * np.array([0, 1, 0]) + (q.normal(0, thick, n))[:, None] * dv
    rock = crust('home', 0)
    if stage == 'crack':
        cubes(spray(900, .55, 1.7, .10, 1), rng.uniform(.003, .011, 900), emit((1, .22, .04), 2.4), 1)
        cubes(spray(260, .55, 1.4, .07, 2), rng.uniform(.003, .012, 260), emit((1, .45, .14), 4), 2)
        gm, gt, go = nodes('g'); gb = gt.nodes.new('ShaderNodeBsdfPrincipled'); gb.inputs['Base Color'].default_value = (.13, .1, .09, 1); gb.inputs['Roughness'].default_value = 1; gt.links.new(gb.outputs[0], go.inputs[0])
        cubes(spray(500, .6, 2.0, .16, 3), rng.uniform(.004, .022, 500), gm, 3)
        lamp((0, -.8, 0), (1, .4, .12), 60, .2)
    else:
        def cloud(n, R, sd):
            q = np.random.default_rng(sd); v = q.normal(size=(n, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
            rr = R * q.random(n) ** .55; p = v * rr[:, None]; return p + dv * (p @ dv)[:, None] * .5
        cubes(cloud(2600, .62, 1), rng.uniform(.012, .04, 2600), emit((1, .62, .28), 7), 1)
        cubes(cloud(3800, 1.25, 2), rng.uniform(.01, .045, 3800), emit((1, .30, .06), 4), 2)
        cubes(cloud(2600, 2.0, 3), rng.uniform(.006, .035, 2600), emit((.85, .10, .015), 2.2), 3)
        lamp((0, -.9, 0), (1, .5, .2), 260, .4); lamp((0, .2, .4), (1, .5, .2), 160, .4)
elif stage == 'ring':
    n = 9000; q = np.random.default_rng(4); an = q.random(n) * 6.283
    R = 1.75 + q.normal(0, .075, n) + .03 * np.sin(an * 5)
    p = np.stack([np.cos(an) * R, np.sin(an) * R, q.normal(0, .035, n)], -1)
    M = np.array((Matrix.Rotation(-.42, 3, 'Y') @ Matrix.Rotation(.62, 3, 'X')))
    p = p @ M.T
    k = q.random(n)
    cubes(p[k < .5], rng.uniform(.003, .011, (k < .5).sum()), emit((1, .5, .2), 4), 1)
    cubes(p[k >= .5], rng.uniform(.003, .013, (k >= .5).sum()), emit((1, .22, .06), 3), 2)
    ball(emit((1, .85, .65), 14), .035)
sc.render.filepath = os.path.join(here, 'r_' + stage + '.png')
bpy.ops.render.render(write_still=True)
