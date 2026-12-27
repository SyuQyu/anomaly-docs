import bpy, sys, os, math
from mathutils import Matrix, Vector
D = os.path.dirname(os.path.abspath(__file__)); H = os.path.join(D, "..", "hands"); A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:]); R = math.radians
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; T = Matrix.Translation; X = lambda d: Matrix.Rotation(R(d), 4, "X"); Y = lambda d: Matrix.Rotation(R(d), 4, "Y"); Z = lambda d: Matrix.Rotation(R(d), 4, "Z")
def get(f, names):
    with bpy.data.libraries.load(f) as (a, b): b.objects = list(names)
    for n in names: o = bpy.data.objects[n]; sc.collection.objects.link(o); o.matrix_world = Matrix.Identity(4)
    return [bpy.data.objects[n] for n in names]
P = float(A.get("pitch", 24)); DP = .60; CASE = T((0, float(A.get("y", -.10)), float(A.get("z", -1.17)))) @ X(P)
Gauge, Scanner, Jack, Wrench, Broom, Oil = get(D + "/out/tools.blend", ["Gauge", "Scanner", "Jack", "Wrench", "BroomShort", "OilKit"]); Base, Lid = get(D + "/out/box.blend", ["Base", "Lid"])
Base.matrix_world = CASE; op = float(A.get("open", 100)); hinge = Vector((0, 0, -DP / 2)); Lid.matrix_world = CASE @ T(hinge) @ X(-op) @ T(-hinge)
lean = X(-float(A.get("lean", 9))); hov = A.get("hover", "")
def put(o, x, z, ry, k=1, name="", extra=Matrix.Identity(4), y=-.07):
    up = .07 if hov == name and name else 0; o.matrix_world = CASE @ T((x, y + up, z + up * .3)) @ lean @ Y(ry) @ extra @ Matrix.Scale(k, 4)
put(Gauge, -.665, -.02, 8, 1, "GAUGE"); put(Scanner, -.375, -.02, 6, 1, "SCAN"); put(Jack, .055, -.02, -14, 1.0, "JACK"); put(Wrench, .385, -.02, -8, .98, "WRENCH")
if A.get("c", "oil") == "oil": put(Oil, .655, -.01, -10, 1.0, "OIL"); Broom.hide_render = True
else: put(Broom, .66, -.02, -12, .80, "BROOM", Z(-7)); Oil.hide_render = True
def pic(img, w, M, glow=1):
    im = bpy.data.images.load(D + "/img/" + img + ".png"); h = w * im.size[1] / im.size[0]; me = bpy.data.meshes.new("p"); me.from_pydata([(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], [], [(0, 1, 2, 3)]); u = me.uv_layers.new(); u.data.foreach_set("uv", [0, 0, 1, 0, 1, 1, 0, 1])
    m = bpy.data.materials.new("p"); m.use_nodes = True; t = m.node_tree; b = t.nodes["Principled BSDF"]; n = t.nodes.new("ShaderNodeTexImage"); n.image = im; t.links.new(n.outputs[0], b.inputs["Base Color"]); t.links.new(n.outputs[1], b.inputs["Alpha"]); t.links.new(n.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = .45 * glow; me.materials.append(m); o = bpy.data.objects.new("p", me); sc.collection.objects.link(o); o.matrix_world = M
if "shut" in A:
    for o in (Gauge, Scanner, Jack, Wrench, Broom, Oil): o.hide_render = True
F = DP / 2 + .012
for n, x in (("GAUGE", -.585), ("SCAN", -.305), ("JACK", .03), ("WRENCH", .325), ("BROOM" if A.get("c", "oil") != "oil" else "OIL", .60)): pic("tag_" + n + ("_lit" if hov == n else ""), .265, CASE @ T((x, -.215, F)))
"shut" in A or pic("card_" + A.get("card", "pick"), 1.12, CASE @ T(hinge) @ X(-op) @ T(-hinge) @ T((0, .100, float(A.get("cz", .085)))) @ X(90), 1.4)
GLOVES = {}
def hand(f, n, M):
    if os.path.exists(os.path.join(H, f + "_tex.blend")): o, = get(os.path.join(H, f + "_tex.blend"), [n]); o.matrix_world = M; return o
    if not GLOVES:
        bpy.ops.import_scene.gltf(filepath=os.path.join(H, "WorkGloves.glb")); GLOVES.update({o.name.split(".")[0]: o for o in bpy.context.selected_objects if o.type == "MESH"})
        for o in GLOVES.values(): o.parent = None; o.rotation_mode = "QUATERNION"; o.hide_render = True
    o = GLOVES[n]; o.hide_render = False; o.matrix_world = M @ Matrix(((.1, 0, 0, 0), (0, 0, .1, 0), (0, -.1, 0, 0), (0, 0, 0, 1))); return o
if "hands" in A:
    l = hand("T", "HandTray", Matrix.Identity(4)) if A["hands"] == "tray" else hand("L", "HandLeft", T(Vector([float(v) for v in A.get("lh", "0,.2,-.5").split(",")])) @ T((-.86, 0, -.85)) @ Z(float(A.get("lz", 0))) @ Y(float(A.get("ly", 0))) @ X(float(A.get("lx", 0))) @ T((.86, 0, .85)))
    tip = Vector([float(v) for v in A.get("tip", "-.33,-.05,-.95").split(",")]); base = Vector((.634372 - .304372, -.624390 + .671265, -.598145 - .436515)); hand("P", "HandPoint", T(tip - base))
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (.016, .019, .024, 1); bg.inputs[1].default_value = 1; wk = float(A.get("amb", 5)); bg.inputs[1].default_value = wk
def lamp(p, e, size, col, kind="AREA", to=(0, 0, -1.1)):
    l = bpy.data.lights.new("l", kind); l.energy = e; l.color = col
    if kind == "AREA": l.size = size
    else: l.shadow_soft_size = size
    o = bpy.data.objects.new("l", l); o.location = p; o.rotation_euler = (Vector(to) - Vector(p)).to_track_quat("-Z", "Y").to_euler(); sc.collection.objects.link(o)
lamp((-.05, .62, -.35), 9, .3, (1, .86, .66)); lamp((1.2, .5, .3), 5, .5, (.75, .85, 1)); lamp((-1.5, .8, -.6), 6, .4, (1, .9, .8))
c = bpy.data.cameras.new("c"); c.clip_start = .01; c.sensor_fit = "VERTICAL"; co = bpy.data.objects.new("c", c); sc.collection.objects.link(co); sc.camera = co; rx, ry = [int(v) for v in A.get("res", "1280x720").split("x")]
c.angle_y = R(float(A.get("fov", 58))); sc.render.resolution_x, sc.render.resolution_y = rx, ry; sc.render.engine = "CYCLES"; sc.cycles.samples = int(A.get("s", 20)); sc.cycles.use_denoising = True; sc.view_settings.view_transform = "Standard"; sc.render.filepath = os.path.join(D, "out", A["o"] + ".png"); bpy.ops.render.render(write_still=True)
