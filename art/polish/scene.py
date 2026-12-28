import sys, os
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hands"); exec(open(os.path.join(H, "make_hands.py")).read().replace("os.path.abspath(__file__)", "os.path.abspath(H)"))
from mathutils import Matrix, Vector
D = os.path.dirname(os.path.abspath(__file__)); bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; R = math.radians; T = lambda *p: Matrix.Translation(Vector(p)); RX, RY, RZ = [lambda d, a=a: Matrix.Rotation(R(d), 4, a) for a in "XYZ"]
def get(f, n):
    with bpy.data.libraries.load(f) as (a, b): b.objects = [n]
    o = b.objects[0]; sc.collection.objects.link(o); return o
def glove(fn, mirror, side, name):
    f = os.path.join(H, side + "_tex.blend")
    if "coarse" not in ARGS and os.path.exists(f): return get(f, name)
    pose, M, off = fn(); P, q, t = build(pose, float(ARGS.get("v", ".24"))); P = np.asarray(P, float); col, _, _ = paint(P, pose); o = to_mesh(name, (P * np.array([-1. if mirror else 1., 1, 1])) @ M.T + off, q, t, col * 2.2)
    if mirror: o.data.flip_normals()
    m = bpy.data.materials.new("g"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = .75; a = m.node_tree.nodes.new("ShaderNodeVertexColor"); a.layer_name = "Col"; m.node_tree.links.new(a.outputs[0], b.inputs["Base Color"]); o.data.materials.append(m); return o
def plain(n, c, r, metal=0.0):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*c, 1); b.inputs["Roughness"].default_value = r; b.inputs["Metallic"].default_value = metal; return m
def quad(M, w, h, m, n=1):
    me = bpy.data.meshes.new("q"); V = []; F = []
    for j in range(n + 1):
        for i in range(n + 1): x, y = (i / n - .5) * w, (j / n - .5) * h; V.append((x, y, -.012 * x * x - .03 * y * y if n > 1 else 0))
    for j in range(n):
        for i in range(n): k = j * (n + 1) + i; F.append((k, k + 1, k + n + 2, k + n + 1))
    me.from_pydata(V, [], F); me.materials.append(m); me.polygons.foreach_set("use_smooth", [True] * len(F)); o = bpy.data.objects.new("q", me); o.matrix_world = M; sc.collection.objects.link(o); return o
def strokes(cx, cy, turn, alpha, seed, col=(.75, .74, .70)):
    rng = np.random.default_rng(seed); cu = bpy.data.curves.new("s", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = .006
    for _ in range(9):
        x, y = rng.normal(0, .28), rng.normal(0, .10); a = rng.normal(.5, .5); L = rng.uniform(.12, .36); sp = cu.splines.new("POLY"); sp.points.add(1)
        for p, s in zip(sp.points, (-1, 1)): p.co = (x + math.cos(a) * L * s, y + math.sin(a) * L * s * .6, .004, 1)
    m = plain("s", tuple(c * alpha + (1 - alpha) * k for c, k in zip(col, CAR)), .6); cu.materials.append(m); o = bpy.data.objects.new("s", cu); sc.collection.objects.link(o); o.matrix_world = T(cx, cy, .0) @ RZ(turn)
CAR = tuple(float(x) for x in ARGS.get("car", ".19,.018,.016").split(","))
quad(T(0, .4, 0), 14, 5.2, plain("car", CAR, .28), 40); quad(T(0, 3.6, -.45) @ RX(-24), 14, 1.6, plain("glass", (.012, .014, .016), .12)); quad(T(0, -.95, .035), 14, .12, plain("trim", (.012, .012, .013), .5))
quad(T(0, -2.9, .4) @ RX(-80), 14, 5, plain("floor", (.05, .048, .044), .9))
eye = Vector((0, .75, 5.2)); aim_ = Vector((0, .38, 0)); z = (eye - aim_).normalized(); x = Vector((0, 1, 0)).cross(z).normalized(); C = Matrix.Translation(eye) @ Matrix((x, z.cross(x), z)).transposed().to_4x4()
def haze(cx, cy, turn, a):
    m = plain("h", (.60, .57, .49), .8); t = m.node_tree; b = t.nodes["Principled BSDF"]; n = t.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 5; g = t.nodes.new("ShaderNodeTexGradient"); g.gradient_type = "SPHERICAL"; tc = t.nodes.new("ShaderNodeTexCoord"); mp = t.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1.1, 2.4, 1); t.links.new(tc.outputs["Object"], mp.inputs[0]); t.links.new(mp.outputs[0], g.inputs[0]); t.links.new(tc.outputs["Object"], n.inputs["Vector"])
    k = t.nodes.new("ShaderNodeMath"); k.operation = "MULTIPLY"; t.links.new(g.outputs[1], k.inputs[0]); t.links.new(n.outputs[0], k.inputs[1]); k2 = t.nodes.new("ShaderNodeMath"); k2.operation = "MULTIPLY"; k2.use_clamp = True; k2.inputs[1].default_value = a * 3.2; t.links.new(k.outputs[0], k2.inputs[0]); t.links.new(k2.outputs[0], b.inputs["Alpha"]); quad(T(cx, cy, .012) @ RZ(turn), 2.0, 1.0, m)
W = ARGS.get("w", "pad"); PX, PY, ROLL = [float(q) for q in ARGS.get("at", ".55,-.12,24").split(",")]
strokes(-.95, .05, 12, 1, 3); strokes(PX - .1, PY + .1, -10, .45 if W == "pad" else 0.05, 5); strokes(1.95, .1, 16, 1, 8)
haze(PX - .15, PY + .02, -8, .55 if W == "pad" else .9)
G = T(PX, PY, .01) @ RZ(ROLL)
for n in (["PolishPad", "PolishPaste"] if W == "pad" else ["PolishCloth"]): get(os.path.join(D, "out", "polish.blend"), n).matrix_world = G
glove(make_press, False, "U", "HandPress").matrix_world = G
TX = C @ T(*[float(q) for q in ARGS.get("tin", "-1.0,-1.22,-4.0").split(",")]) @ RX(float(ARGS.get("tilt", "-34"))) @ RZ(float(ARGS.get("troll", "-28")))
glove(make_can, True, "N", "HandCan").matrix_world = TX; get(os.path.join(D, "out", "polish.blend"), "PolishTin").matrix_world = TX @ RZ(float(ARGS.get("label", "28")))
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (.05, .052, .05, 1); bg.inputs[1].default_value = 1.2
def lookat(p, f): zz = (Vector(p) - Vector(f)).normalized(); xx = Vector((0, 1, 0)).cross(zz).normalized(); return Matrix((xx, zz.cross(xx), zz)).transposed().to_euler()
for p, e, s, c in (((.6, 3.4, 4.2), 190, 1.0, (1, .93, .80)), ((-3.2, 1.0, 4.6), 60, 1.0, (.84, .90, .86)), ((3.4, .4, 3.6), 40, 1.0, (.86, .9, .9))):
    l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.size = s; l.color = c; k = bpy.data.objects.new("l", l); k.location = p; k.rotation_euler = lookat(p, (0, -.2, 0)); sc.collection.objects.link(k)
c = bpy.data.cameras.new("c"); c.sensor_fit = "VERTICAL"; c.angle_y = R(50); co = bpy.data.objects.new("c", c); co.matrix_world = C; sc.collection.objects.link(co); sc.camera = co; r = sc.render; r.resolution_x, r.resolution_y = 1222, 676; r.resolution_percentage = int(ARGS.get("pct", "70")); r.engine = "CYCLES"; sc.cycles.samples = int(ARGS.get("n", "12")); sc.cycles.use_denoising = True; sc.view_settings.view_transform = "Standard"; r.filepath = os.path.join(D, "out", ARGS.get("o", "scene") + ".png"); bpy.ops.render.render(write_still=True)
