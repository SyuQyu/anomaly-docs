import sys, os
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hands"); exec(open(os.path.join(H, "make_hands.py")).read().replace("os.path.abspath(__file__)", "os.path.abspath(H)"))
import bmesh
from mathutils import Matrix, Vector
D = os.path.dirname(os.path.abspath(__file__)); bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; R = math.radians; T = lambda *p: Matrix.Translation(Vector(p)); RX, RY, RZ = [lambda d, a=a: Matrix.Rotation(R(d), 4, a) for a in "XYZ"]; S = lambda k: Matrix.Scale(k, 4); W = ARGS["w"]; F = lambda k, d: [float(q) for q in ARGS.get(k, d).split(",")]
with bpy.data.libraries.load(os.path.join(D, "out", "radiator.blend")) as (a, b): b.objects = list(a.objects)
O = {o.name: o for o in b.objects if o}
def put(n, M): o = O[n].copy(); sc.collection.objects.link(o); o.matrix_world = M; return o
def get(f, n):
    with bpy.data.libraries.load(f) as (a, b): b.objects = [n]
    o = b.objects[0]; sc.collection.objects.link(o); return o
def plain(n, c, r, metal=0.0, al=1.0, emit=0):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*c, 1); b.inputs["Roughness"].default_value = r; b.inputs["Metallic"].default_value = metal; b.inputs["Alpha"].default_value = al
    if emit: b.inputs["Emission Color"].default_value = (*c, 1); b.inputs["Emission Strength"].default_value = emit
    return m
def rigid(M3, at, k=1.0): return Matrix(np.vstack([np.hstack([np.asarray(M3) * k, np.array(at, float).reshape(3, 1)]), [0, 0, 0, 1]]).tolist())
def frame(x, y): x = unit(np.array(x, float)); y = np.array(y, float); y = unit(y - x * (y @ x)); return np.stack([x, y, np.cross(x, y)], 1)
GLOVE = {"HandPress": "U", "HandCan": "N", "HandPole": "O", "HandFist": "F", "HandDevice": "V", "HandBoard": "B"}
def glove(name, M, mirror=False):
    o = get(os.path.join(H, GLOVE[name] + "_tex.blend"), name)
    if mirror:
        for q in o.data.vertices: q.co.x = -q.co.x
        o.data.flip_normals()
    o.matrix_world = M; return o
def onpole(at, axis, elbow, k=2.1, mirror=False):
    pose, ext, ax = make_pole(); mr = v(-1, 1, 1) if mirror else v(1, 1, 1); arm = -pose["forearm"][:, 1]; at = np.array(at, float); axis = unit(np.array(axis, float))
    H3 = frame(ax * mr, arm * mr); W3 = frame(axis, np.array(elbow, float) - at); return glove("HandPole", rigid(W3 @ H3.T, at, k), mirror)
def box(c, s, m, bev=.04, rot=None):
    bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.matrix_world = T(*c) @ (rot or Matrix.Identity(4)) @ Matrix.Diagonal((*s, 1)); o.data.transform(Matrix.Diagonal((*s, 1))); o.matrix_world = T(*c) @ (rot or Matrix.Identity(4)); o.data.materials.append(m)
    if bev: q = o.modifiers.new("b", "BEVEL"); q.width = bev; q.segments = 3; o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons))
    return o
def pipe(pts, r, m):
    cu = bpy.data.curves.new("p", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = r; cu.bevel_resolution = 6; sp = cu.splines.new("NURBS"); sp.points.add(len(pts) - 1); sp.use_endpoint_u = True; sp.order_u = 3
    for q, c in zip(sp.points, pts): q.co = (*c, 1)
    cu.materials.append(m); o = bpy.data.objects.new("p", cu); sc.collection.objects.link(o); return o
CAR = tuple(F("car", ".17,.016,.015")); paint, dark, floor, eng, metal, blk, lamp = plain("car", CAR, .28), plain("dark", (.028, .029, .031), .75), plain("floor", (.018, .018, .02), .9), plain("eng", (.05, .052, .056), .45), plain("met", (.42, .43, .45), .4, .85), plain("blk", (.004, .004, .004), 1), plain("lamp", (.6, .62, .64), .2, .3)
def bay():
    box((0, .16, 1.30), (9.4, .34, .95), paint, .12, RX(6)); box((0, -.50, 1.90), (9.4, 1.5, .5), paint, .2)
    for s in (1, -1): box((s * 4.45, .20, -2.6), (1.1, .5, 8.4), paint, .14, RZ(-s * 7)); box((s * 3.86, -.35, -2.6), (.2, 1.0, 8), dark, .05); box((s * 3.55, -.24, -.2), (.7, .4, 1.4), dark, .08); box((s * 3.5, .12, .72), (1.3, .26, .5), lamp, .1)
    box((0, -1.02, -3.95), (8, .1, 5.7), floor, 0); box((0, -1.02, 1.0), (8, .1, .85), floor, 0); [box((s * 3.4, -1.02, -.3), (1.6, .1, 1.7), floor, 0) for s in (1, -1)]; box((0, -4.0, -.35), (5.4, .1, 2.2), blk, 0)
    for z in (-1.12, .58): box((0, -2.5, z), (5.4, 3.0, .06), blk, 0)
    box((.1, -.35, -3.15), (2.9, 1.0, 1.7), eng, .16); box((.1, .22, -3.15), (2.3, .22, 1.2), dark, .08); [box((-.75 + i * .42, .34, -3.15), (.16, .10, 1.0), eng, .03) for i in range(5)]
    for i in range(4): x = -.8 + i * .6; pipe([(x, -.1, -2.4), (x, .0, -2.05), (x, -.4, -1.85), (x, -.95, -1.8)], .12, metal)
    box((2.75, -.40, -2.2), (1.0, 1.15, .8), dark, .06); box((2.75, .22, -2.2), (1.04, .12, .84), eng, .04); pipe([(1.4, .1, -3.6), (2.2, .35, -3.7), (2.9, .2, -3.3), (2.9, .15, -2.7)], .20, eng)
    pipe([(-2.6, -.6, -3.9), (-1.9, .1, -3.8), (-1.2, .05, -3.5)], .14, eng); box((-2.9, -.5, -3.2), (1.0, .8, 1.0), eng, .1); box((0, 1.2, -5.9), (9.5, 3.4, .2), dark, .1)
    box((0, 3.4, -5.2), (9.0, .16, 4.0), paint, .1, RX(-50)); wall = plain('wall', (.016, .016, .017), .95); box((0, 4, -13), (60, 40, .2), wall, 0); box((0, -4.2, 0), (60, .2, 60), wall, 0); [box((s * 15, 4, 0), (.2, 40, 60), wall, 0) for s in (1, -1)]
TK = T(-2.55, -.28, -1.55); LOW, FULL = .22, .86
def tank(level, cap=True, lift=0.0, turn=0):
    o = put("CoolantTank", TK); o.data = o.data.copy(); o.data.materials.clear(); o.data.materials.append(plain("gl", (.80, .82, .78), .3, 0, .40)); q = put("TankLiquid", TK @ T(0, -.58, 0) @ Matrix.Diagonal((1, level, 1, 1))); q.data = q.data.copy(); q.data.materials.clear(); q.data.materials.append(plain("lq", (.05, .60, .12), .3, 0, 1, .12)); put("TankMarks", TK)
    if cap: put("TankCap", TK @ T(0, .57 + lift, 0) @ RY(turn))
def hoses(off=0.0, which=("Left", "Right")):
    for n in which:
        s = -1 if n == "Left" else 1; P = Vector((s * (1.30 - .52), -.02, -2.75)); put("Hose" + n, T(*P) @ RX(off) @ T(*-P)) 
def steam(at, n=34, seed=1, k=1.0, lean=(.0, .0)):
    rng = np.random.default_rng(seed); M_ = {}
    for i in range(n):
        h = (i / n) ** .8; r = (.12 + .42 * h) * k; a = rng.uniform(0, 6.28); d = (.04 + .30 * h) * k * rng.uniform(.3, 1); p = (at[0] + math.cos(a) * d + lean[0] * h, at[1] + (.02 + 1.7 * h) * k, at[2] + math.sin(a) * d + lean[1] * h); q = int(h * 7)
        if q not in M_:
            m = bpy.data.materials.new("st"); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); N = t.nodes.new; o_ = N("ShaderNodeOutputMaterial"); vo = N("ShaderNodeVolumePrincipled"); vo.inputs["Color"].default_value = (.95, .96, .97, 1); g = N("ShaderNodeTexGradient"); g.gradient_type = "SPHERICAL"; c = N("ShaderNodeTexCoord"); t.links.new(c.outputs["Object"], g.inputs[0]); nz = N("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 2.6; ge = N("ShaderNodeNewGeometry"); t.links.new(ge.outputs["Position"], nz.inputs["Vector"])
            nm = N("ShaderNodeMapRange"); nm.inputs["From Min"].default_value = .38; nm.inputs["From Max"].default_value = .62; t.links.new(nz.outputs[0], nm.inputs[0]); mu = N("ShaderNodeMath"); mu.operation = "MULTIPLY"; t.links.new(g.outputs[1], mu.inputs[0]); t.links.new(nm.outputs[0], mu.inputs[1]); m2 = N("ShaderNodeMath"); m2.operation = "MULTIPLY"; m2.inputs[1].default_value = float(ARGS.get("fog", 6.5)) * (1 - .82 * q / 7) / k; t.links.new(mu.outputs[0], m2.inputs[0]); t.links.new(m2.outputs[0], vo.inputs["Density"]); t.links.new(vo.outputs[0], o_.inputs["Volume"]); M_[q] = m
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1); o = bpy.context.object; o.matrix_world = T(*p) @ S(r); o.data.materials.append(M_[q])
def drops(at, n=5, seed=2):
    rng = np.random.default_rng(seed); m = plain("dr", (.06, .62, .12), .15, 0, 1, .15)
    for i in range(n): bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1); o = bpy.context.object; r = rng.uniform(.028, .055); o.matrix_world = T(at[0] + rng.normal(0, .05), at[1] - .12 - i * .17, at[2] + rng.normal(0, .05)) @ Matrix.Diagonal((r, r * 1.6, r, 1)); o.data.materials.append(m); o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons))
bay()
exec(open(os.path.join(D, "steps.py")).read())
eye, to, fov = VIEW
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (.05, .052, .05, 1); bg.inputs[1].default_value = 1.4
def lookm(p, f): zz = (Vector(p) - Vector(f)).normalized(); xx = Vector((0, 1, 0)).cross(zz).normalized(); return Matrix((xx, zz.cross(xx), zz)).transposed()
for p, e, s, c in (((.8, 5.2, 2.6), 330, 1.1, (1, .92, .78)), ((-4.2, 4.0, 1.6), 120, 1.2, (.86, .92, .88)), ((3.8, 3.2, -1.0), 70, 1.2, (.86, .9, .9))):
    l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.size = s; l.color = c; k = bpy.data.objects.new("l", l); k.location = p; k.rotation_euler = lookm(p, (0, -.3, -.8)).to_euler(); sc.collection.objects.link(k)
c = bpy.data.cameras.new("c"); c.sensor_fit = "VERTICAL"; c.angle_y = R(fov); co = bpy.data.objects.new("c", c); co.matrix_world = Matrix.Translation(eye) @ lookm(eye, to).to_4x4(); sc.collection.objects.link(co); sc.camera = co; r = sc.render; r.resolution_x, r.resolution_y = 1222, 676; r.resolution_percentage = int(ARGS.get("pct", "50")); r.engine = "CYCLES"; sc.cycles.samples = int(ARGS.get("n", "8")); sc.cycles.volume_step_rate = 4; sc.cycles.volume_max_steps = 64; sc.cycles.volume_bounces = 0; sc.cycles.max_bounces = 5; sc.cycles.use_denoising = True; sc.view_settings.view_transform = "Standard"; r.filepath = os.path.join(D, "out", "s_" + W + ".png"); bpy.ops.render.render(write_still=True); print("done", W)
