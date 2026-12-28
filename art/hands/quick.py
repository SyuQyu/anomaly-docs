import sys, os, time
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "make_hands.py")).read())
from mathutils import Matrix, Vector
from concurrent.futures import ThreadPoolExecutor
D = os.path.dirname(os.path.abspath(__file__)); TD = os.path.join(D, "..", "tools", "out")
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
SC = ARGS["scene"]; V0 = float(ARGS.get("v", "0.22"))
def mat(n, c, r=.7):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = r
    if c is None:
        a = m.node_tree.nodes.new("ShaderNodeVertexColor"); a.layer_name = "Col"; m.node_tree.links.new(a.outputs[0], b.inputs["Base Color"])
    else: b.inputs["Base Color"].default_value = (*c, 1)
    return m
def rigid(R, t): return Matrix(np.vstack([np.hstack([R, np.array(t).reshape(3, 1)]), [0, 0, 0, 1]]).tolist())
def textured(fn, mirror):
    s, n = {"make_board": ("B", "HandBoard"), "make_device": ("V", "HandDevice"), "make_grip": ("K", "HandGrip"), "make_low": ("O", "HandPole"), "make_top": ("O", "HandPole"), "make_bucket": ("O", "HandPole")}[fn.__name__]
    o = get(os.path.join(D, s + "_tex.blend"), n)
    if s == "K": o.matrix_world = rigid(HELD[1], HELD[0])
    if s == "O":
        pose, M, off = fn(); mr = v(-1, 1, 1) if mirror else v(1, 1, 1)
        if mirror:
            for q in o.data.vertices: q.co.x = -q.co.x
            o.data.flip_normals()
        R = M * CM; at = M @ (v(0, *POLE) * mr) + off; o.matrix_world = rigid(R, at); print("wrist", fn.__name__, [round(float(x), 6) for x in at], [round(float(x), 6) for x in R.ravel()])
def old_hold(base):
    o = get(os.path.join(D, "D_tex.blend"), "HandHold"); o.matrix_world = base @ Matrix.Translation(Vector((.150 * 1.85, .16 * 1.85 - .2775, -.035 * 1.85)))
def hand(fn, mirror):
    if "tex" in ARGS: return textured(fn, mirror)
    pose, M, off = fn(); P, q, t = build(pose, V0); P = np.asarray(P, float); col, _, _ = paint(P, pose); col = col * 2.2
    Z = P[:, 2]; W = (P * np.array([-1. if mirror else 1., 1, 1])) @ M.T + off
    if SC == "held": W = W @ HELD[1].T + HELD[0]
    o = to_mesh(fn.__name__, W, q, t, col); 
    if mirror: o.data.flip_normals()
    o.data.materials.append(mat("g", None, .75)); return pose
def pole(a, b, r, c):
    a, b = Vector(a), Vector(b); bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=r, depth=(b - a).length, location=(a + b) / 2); o = bpy.context.object
    o.rotation_mode = "QUATERNION"; o.rotation_quaternion = (b - a).to_track_quat("Z", "Y"); o.data.materials.append(mat("p", c)); return o
def slab(B, n, size, c, col):
    w, h, t = (q / 2 for q in size); V = [(np.array(c) + B @ np.array((x, y, z))).tolist() for x in (-w, w) for y in (-h, h) for z in (-t, t)]
    me = bpy.data.meshes.new(n); me.from_pydata(V, [], [(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); me.materials.append(mat(n, col)); sc.collection.objects.link(bpy.data.objects.new(n, me))
def get(f, n):
    with bpy.data.libraries.load(f) as (a, b): b.objects = [n]
    o = b.objects[0]; sc.collection.objects.link(o); return o
eye, at, fov, res, foc = (0, 0, 0), None, 70, (1222, 676), (0, -.2, -1.1)
if SC == "board":
    hand(make_board, True); B = board_basis(); slab(B, "Board", (1.58, 1.10, .05), (.0001, -.0503, -1.0297), (.25, .13, .07)); slab(B, "Sheet", (1.44, .96, .006), (0, -.04, -1.0), (.62, .55, .38))
    if "page" in ARGS:
        me = bpy.data.meshes.new("Page"); me.from_pydata([(np.array((0, -.04, -1.0)) + B @ np.array((x, y, .0045))).tolist() for x, y in ((-.72, -.48), (.72, -.48), (.72, .48), (-.72, .48))], [], [(0, 1, 2, 3)]); u = me.uv_layers.new()
        for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): u.data[i].uv = q
        m = mat("page", (1, 1, 1), .9); z = m.node_tree.nodes.new("ShaderNodeTexImage"); z.image = bpy.data.images.load(ARGS["page"]); m.node_tree.links.new(z.outputs[0], m.node_tree.nodes["Principled BSDF"].inputs["Base Color"]); me.materials.append(m); sc.collection.objects.link(bpy.data.objects.new("Page", me))
elif SC == "device":
    k = 1.5988439 / .312; E = [math.radians(x) for x in (8, -176, -1)]
    Rm = Matrix.Rotation(E[1], 4, "Y") @ Matrix.Rotation(E[0], 4, "X") @ Matrix.Rotation(E[2], 4, "Z") @ Matrix.Rotation(math.pi, 4, "Y"); base = Matrix.Translation((.1482731, -.1381909, -1.1678393)) @ Rm @ Matrix.Translation((-.032 * k, -.22848 * k, -.0075 * k))
    o = get(os.path.join(TD, "tools.blend"), "Scanner"); o.matrix_world = base @ Matrix.Scale(k, 4); hand(make_device, True)
elif SC == "held":
    pos, Q, piv, k = (1.05, -1.12, -2.2), (0.934544921, 0.098224625, -0.342020124, -0.0191346332, 0.973629296, 0.227332219, 0.355330408, -0.205907747, 0.911779702), (0, .2775, 0), 1.85
    base = Matrix.Translation(pos) @ Matrix(np.array(Q).reshape(3, 3).tolist()).to_4x4(); o = get(os.path.join(TD, "tools.blend"), "Scanner"); o.matrix_world = base @ Matrix.Translation(-Vector(piv)) @ Matrix.Scale(k, 4); (hand(make_grip, False) if "old" not in ARGS else old_hold(base)); foc = (.9, -.8, -2.2)
elif SC in ("broom", "down"):
    o = get(os.path.join(TD, "tools.blend"), "Broom"); P = np.array([tuple(q.co) for q in o.data.vertices]); lo, hi = P.min(0), P.max(0); k = 5.25 / (hi - lo)[1]; print("wrist broom", lo.round(3), hi.round(3)); up = -BROOM["d"]; X = unit(np.cross(up, v(0, 0, 1))); R = np.stack([X, up, np.cross(X, up)], 1)
    top = P[P[:, 1] > hi[1] - .05 * (hi - lo)[1]].mean(0); o.matrix_world = rigid(R, BROOM["top"]) @ Matrix.Scale(k, 4) @ Matrix.Translation(-Vector((top[0], hi[1], top[2])))
    hand(make_low, False); hand(make_top, True); foc = (.5, -1.0, -2.4)
if "tilt" in ARGS:
    e = Matrix.Rotation(math.radians(-float(ARGS["tilt"])), 4, "X"); eye = (0, 0, 0)
elif SC == "bucket":
    o = get(os.path.join(TD, "tools.blend"), "OilKit"); P = np.array([tuple(q.co) for q in o.data.vertices]); lo, hi = P.min(0), P.max(0); print("wrist kit", lo.round(3), hi.round(3)); k = 1.3867499828338623 / (hi - lo)[1]
    o.matrix_world = rigid(BUCKET[1], BUCKET[0]) @ Matrix.Scale(k, 4) @ Matrix.Translation(-Vector((lo + hi) / 2)); hand(make_bucket, False); foc = (.6, -1.0, -2.6)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = tuple(float(x) for x in ARGS.get("sky", ".14,.15,.15").split(",")) + (1,); bg.inputs[1].default_value = 1.1
for p, e_, size, c in (((-.1, 1.2, -.6), 9, .6, (1, .93, .8)), ((2.2, .8, .2), 9, .8, (.85, .9, .9)), ((-1.6, .3, .2), 4, .6, (1, .95, .9))):
    l = bpy.data.lights.new("l", "AREA"); l.energy = e_ * float(ARGS.get("lit", "1")); l.color = c; l.size = size; q = bpy.data.objects.new("l", l); q.location = p; q.rotation_euler = (Vector(foc) - Vector(p)).to_track_quat("-Z", "Y").to_euler(); sc.collection.objects.link(q)
c = bpy.data.cameras.new("c"); c.clip_start = .08; c.sensor_fit = "VERTICAL"; c.angle_y = math.radians(70); co = bpy.data.objects.new("c", c); sc.collection.objects.link(co); sc.camera = co
if "tilt" in ARGS: co.rotation_euler = (-math.radians(float(ARGS["tilt"])), 0, 0)
if "eye" in ARGS:
    e6 = [float(x) for x in ARGS["eye"].split(",")]; co.location = e6[:3]; co.rotation_euler = (Vector(e6[3:6]) - Vector(e6[:3])).to_track_quat("-Z", "Y").to_euler(); c.angle_y = math.radians(45)
r = sc.render; r.resolution_x, r.resolution_y = res; r.resolution_percentage = int(ARGS.get("pct", 70)); r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = [float(x) for x in ARGS.get("crop", "0,1,0,1").split(",")]
r.engine = "CYCLES"; sc.cycles.samples = 10; sc.cycles.use_denoising = True; sc.view_settings.view_transform = "Standard"; r.filepath = ARGS["o"]; bpy.ops.render.render(write_still=True); print("done quick")
