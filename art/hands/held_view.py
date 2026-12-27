import bpy, sys, os, math, json
import numpy as np
from mathutils import Matrix, Vector
A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:]); D = os.path.dirname(os.path.abspath(__file__)); TD = os.path.join(D, "..", "tools", "out")
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; T = lambda p: Matrix.Translation(Vector(p)); unit = lambda a: a / np.linalg.norm(a)
VIEW = {"Wrench": ((.96, -.8, -2.2), (0.924024045, -0.264959633, -0.275637358, 0.344023734, 0.890736341, 0.297046214, 0.166814968, -0.369303644, 0.914214194), (0, .6, 0), 3.0),
        "Jack": ((.60, -.99, -2.45), [x for r in Matrix.Rotation(math.radians(4), 3, "X") @ Matrix.Rotation(math.radians(-35), 3, "Y") @ Matrix.Rotation(math.radians(-3), 3, "Z") for x in r], (.168 * 1.2, .364 * 1.2, 0), 2.8 * 1.2),
        "Gauge": ((1.05, -1.02, -2.25), (0.936116815, 0.0818996057, -0.342020124, -0.0510634892, 0.99385339, 0.098224625, 0.347962409, -0.074484989, 0.934544921), (-.038, .323, 0), 1.9),
        "Scanner": ((1.05, -1.12, -2.2), (0.934544921, 0.098224625, -0.342020124, -0.0191346332, 0.973629296, 0.227332219, 0.355330408, -0.205907747, 0.911779702), (0, .2775, 0), 1.85),
        "Torch": ((-.62, -.42, -1.75), [x for r in Matrix.Rotation(math.radians(-26), 3, "X") @ Matrix.Rotation(math.radians(-25), 3, "Y") @ Matrix(((0, 0, 1), (0, 1, 0), (-1, 0, 0))) for x in r], (0, 0, 0), 1)}
TORCH = [(-.577, 0), (-.577, .05), (-.565, .072), (-.54, .083), (-.36, .083), (-.35, .080), (.21, .080), (.215, .086), (.235, .088), (.245, .086), (.30, .104), (.33, .107), (.46, .107), (.465, .1145), (.55, .1145), (.577, .10), (.577, .085), (.53, .08), (.53, 0)]
def torch(n=40):
    vs = [(x, r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n)) for x, r in TORCH for i in range(n)]
    me = bpy.data.meshes.new("Torch"); me.from_pydata(vs, [], [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for k in range(len(TORCH) - 1) for i in range(n)]); me.shade_smooth()
    m = bpy.data.materials.new("Torch"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (.018, .018, .019, 1); b.inputs["Roughness"].default_value = .55; me.materials.append(m)
    o = bpy.data.objects.new("Torch", me); sc.collection.objects.link(o); return o
HOLD = json.load(open(os.path.join(D, "held.json")))
def get(f, n):
    with bpy.data.libraries.load(f) as (a, b): b.objects = [n]
    o = b.objects[0]; sc.collection.objects.link(o); return o
def grip(tool):
    h = HOLD[tool]; pos, Q, piv, k = VIEW[tool]; at = np.array(h["spot"]) * k - np.array(piv)
    if h["hand"] == "HandHold": return T(at)
    s = math.radians(18); u = np.array([-math.cos(s), math.sin(s), 0]); ax = unit(np.array(h["axis"])); Qm = np.array(Q).reshape(3, 3)
    f = Qm.T @ np.array(h["face"]); f = unit(f - ax * (f @ ax)); w = unit(np.array([math.sin(s), math.cos(s), 0]))
    return T(at) @ Matrix((np.stack([ax, f, np.cross(ax, f)], 1) @ np.stack([u, w, np.cross(u, w)], 1).T).tolist()).to_4x4()
if A["tool"] != "Screen":
    n = A["tool"]; pos, Q, piv, k = VIEW[n]; shift = Vector((-.32, .06, 0) if n == "Jack" else (-.42, .12, 0)) if "phone" in A and n != "Torch" else Vector((0, 0, 0)); base = T(Vector(pos) + shift) @ Matrix(np.array(Q).reshape(3, 3).tolist()).to_4x4()
    o = torch() if n == "Torch" else get(os.path.join(TD, "tools.blend"), n); o.matrix_world = base @ T(-Vector(piv)) @ Matrix.Scale(k, 4)
    h = HOLD[n]
    if "hand" in h: L = {"HandHold": "D", "HandFist": "F"}[h["hand"]]; G = grip(n); g = get(os.path.join(A.get("hd", D), L + "_tex.blend"), h["hand"]); g.matrix_world = base @ G; print("grip", n, [round(x, 5) for r in G for x in r])
    if "left" in h: G = T(np.array(h["left"]["spot"]) * k - np.array(piv)); g = get(os.path.join(A.get("hd", D), {"HandCradle": "C", "HandTorch": "E"}[h["left"]["hand"]] + "_tex.blend"), h["left"]["hand"]); g.matrix_world = base @ G; print("grip left", n, [round(x, 5) for r in G for x in r], "view", [round(x, 6) for r in base for x in r])
else:
    k = 1.5988439 / .312; E = [math.radians(float(x)) for x in A.get("turn", "8,-176,-1").split(",")]
    Rm = Matrix.Rotation(E[1], 4, "Y") @ Matrix.Rotation(E[0], 4, "X") @ Matrix.Rotation(E[2], 4, "Z") @ Matrix.Rotation(math.pi, 4, "Y"); base = T((.1482731, -.1381909, -1.1678393)) @ Rm @ T((-.032 * k, -.22848 * k, -.0075 * k))
    o = get(os.path.join(TD, "tools.blend"), "Scanner"); o.matrix_world = base @ Matrix.Scale(k, 4)
    if "old" in A: 
        bpy.ops.import_scene.gltf(filepath=os.path.join(D, "WorkGloves.glb"))
        for q in [q for q in bpy.context.selected_objects if q.type == "MESH"]:
            q.parent = None; q.rotation_mode = "QUATERNION"; q.hide_render = not q.name.startswith("HandLeft"); q.matrix_world = T((-1.0080986 + 1.1428230, -.81728 + .68728, -.8987372 + .7627010)) @ Matrix(((.1, 0, 0, 0), (0, 0, .1, 0), (0, -.1, 0, 0), (0, 0, 0, 1)))
    else:
        B = Matrix.Rotation(math.radians(12), 4, "X"); a26 = math.radians(26); at = Vector((0, -.17 + .255 * math.sin(a26), -1.16 - .255 * math.cos(a26))) + B @ Vector((-.80, .185, -.03))
        g = get(os.path.join(A.get("hd", D), "H_tex.blend"), "HandLid"); sp = [float(x) for x in A.get("spot", "-.70,.86,.125").split(",")]; G = T(sp) @ Matrix.Rotation(math.radians(float(A.get("roll", 16))), 4, "Z") @ B.inverted() @ T(-at); g.matrix_world = base @ G; print("grip Screen", [round(x, 5) for r in base @ G for x in r])
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (.10, .105, .10, 1); bg.inputs[1].default_value = 1.6
for p, e, size, c in (((-.1, 1.2, -1.0), 60, .5, (1, .9, .72)), ((2.6, .8, -.6), 34, .8, (.8, .86, .8)), ((-1.4, .7, -.4), 16, .4, (1, .92, .8))):
    l = bpy.data.lights.new("l", "AREA"); l.energy = e * (.2 if A["tool"] == "Screen" else 1); l.color = c; l.size = size; q = bpy.data.objects.new("l", l); q.location = p; q.rotation_euler = (Vector((0, -.2, -1.1) if A["tool"] == "Screen" else (-.6, -.6, -1.7) if A["tool"] == "Torch" else (.9, -.8, -2.2)) - Vector(p)).to_track_quat("-Z", "Y").to_euler(); sc.collection.objects.link(q)
c = bpy.data.cameras.new("c"); c.clip_start = .1; c.sensor_fit = "VERTICAL"; c.angle_y = math.radians(70); co = bpy.data.objects.new("c", c); sc.collection.objects.link(co); sc.camera = co
sc.render.resolution_x, sc.render.resolution_y = (1410, 676) if "phone" in A else (1222, 676); r = sc.render; r.resolution_percentage = int(A.get("pct", 100)); r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = [float(x) for x in A.get("crop", "0.45,1,0,0.65").split(",")]
r.engine = "CYCLES"; sc.cycles.samples = 24; sc.cycles.use_denoising = True; sc.view_settings.view_transform = "Standard"; r.filepath = A["o"]; bpy.ops.render.render(write_still=True)
