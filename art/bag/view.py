import bpy, os, sys, math, json; from mathutils import Matrix, Vector
D = os.path.dirname(os.path.abspath(__file__)); A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:]); R = math.radians; T = lambda *a: Matrix.Translation(Vector(a)); RX, RY, RZ = [lambda d, a=a: Matrix.Rotation(R(d), 4, a) for a in "XYZ"]
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; I = ["TirePatch", "DiagnosticChip", "JumpPack", "SaltPouch", "EnergyDrink", "Flare", "PocketWatch", "CctvFilm", "LuckyCharm"]
def load(f, names):
    with bpy.data.libraries.load(os.path.join(D, "out", f + ".blend")) as (a, b): b.objects = list(names)
    for n in names: sc.collection.objects.link(bpy.data.objects[n])
load("case", ["BagBody", "BagFlap"]); load("items", I); O = bpy.data.objects
def pic(W, w, h, img, emit):
    me = bpy.data.meshes.new("p"); me.from_pydata([(-w/2, -h/2, 0), (w/2, -h/2, 0), (w/2, h/2, 0), (-w/2, h/2, 0)], [], [(0, 1, 2, 3)]); u = me.uv_layers.new(); u.data.foreach_set("uv", [0, 0, 1, 0, 1, 1, 0, 1]); m = bpy.data.materials.new("i"); m.use_nodes = True; t = m.node_tree; b = t.nodes["Principled BSDF"]; i = t.nodes.new("ShaderNodeTexImage"); i.image = bpy.data.images.load(D + "/img/" + img + ".png"); t.links.new(i.outputs[0], b.inputs["Base Color"]); t.links.new(i.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = emit; b.inputs["Roughness"].default_value = .8; me.materials.append(m); o = bpy.data.objects.new("p", me); sc.collection.objects.link(o); o.matrix_world = W
def lamp(p, e, size, col, to):
    l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.color = col; l.size = size; o = bpy.data.objects.new("l", l); o.location = p; o.rotation_euler = (Vector(to) - Vector(p)).to_track_quat("-Z", "Y").to_euler(); sc.collection.objects.link(o)
c = bpy.data.cameras.new("c"); c.clip_start = .01; co = bpy.data.objects.new("c", c); sc.collection.objects.link(co); sc.camera = co; w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes["Background"]
if "sheet" in A:
    for i, n in enumerate(I): O[n].matrix_world = T((i % 5 - 2 + (.5 if i > 4 else 0)) * .42, -.45 * (i // 5), 0) @ RX(12) @ RY(-20)
    for n in ("BagBody", "BagFlap"): O[n].hide_render = True
    c.type = "ORTHO"; c.ortho_scale = 2.1; co.location = (0, -.05, 5); bg.inputs[0].default_value = (.30, .31, .33, 1); bg.inputs[1].default_value = 1; lamp((-1.2, 1.8, 2.2), 60, .8, (1, 1, 1), (0, 0, 0)); lamp((1.8, .9, 1.6), 22, .8, (1, 1, 1), (0, 0, 0)); sc.render.resolution_x, sc.render.resolution_y = 1500, 700
else:
    P = float(A.get("pitch", 26)); CASE = T(0, float(A.get("y", -.17)), float(A.get("z", -1.16))) @ RX(P); O["BagBody"].matrix_world = CASE; FW = CASE @ T(0, 0, -.255) @ RX(float(A.get("flap", -14))); O["BagFlap"].matrix_world = FW; load_ = A.get("load", ",".join(I[:5])).split(","); sel = A.get("sel", "SaltPouch")
    pic(FW @ T(0, .425, .030) @ RZ(-1.2), 1.06, .2915, "card_" + (sel if sel in load_ else load_[0]), .10); yaw = (10, -8, 6, -6, -14)
    for n in I:
        if n not in load_: O[n].hide_render = True; continue
        i = load_.index(n); up = n == sel; O[n].matrix_world = CASE @ T((i - 2) * .30, -.155 + (.10 if up else 0), .02 + (.03 if up else 0)) @ RX(-10) @ RY(yaw[i])
        pic(CASE @ T((i - 2) * .2825, -.232, .338) @ RZ((-1.5, 1, -.6, 1.4, -1)[i]), .236, .0772, "tag_" + n + ("_lit" if up else ""), .22 if up else .06)
    bpy.ops.import_scene.gltf(filepath=os.path.join(D, "..", "hands", "WorkGloves.glb")); H = {o.name.split(".")[0]: o for o in bpy.context.selected_objects if o.type == "MESH"}; F = Matrix(((.1, 0, 0, 0), (0, 0, .1, 0), (0, -.1, 0, 0), (0, 0, 0, 1)))
    for n, o in H.items():
        o.parent = None; o.rotation_mode = "QUATERNION"; o.hide_render = n not in (("HandLeft", "HandPoint") if "lh" in A else ("HandPoint",))
        if n == "HandLeft": o.matrix_world = T(*map(float, A.get("lh", "-.13,.02,-.16").split(","))) @ F
        if n == "HandPoint": o.matrix_world = T(*(Vector(map(float, A.get("tip", ".335,.02,-.80").split(","))) - Vector((.33, .046881, -1.03466)))) @ F
    if "lh" not in A:
        with bpy.data.libraries.load(os.path.join(A.get("hd", os.path.join(D, "..", "hands")), "H_tex.blend")) as (a, b): b.objects = ["HandLid"]
        sc.collection.objects.link(b.objects[0])
    bg.inputs[0].default_value = (.020, .021, .020, 1); bg.inputs[1].default_value = 3; g = float(A.get("g", .85)); to = (0, -.05, -1.1); lamp((-.1, .75, -.45), 9 * g, .35, (1, .90, .72), to); lamp((1.3, .6, .3), 5 * g, .5, (.80, .86, .80), to); lamp((-1.4, .7, -.4), 4 * g, .4, (1, .92, .8), to)
    c.sensor_fit = "VERTICAL"; c.angle_y = R(66); sc.render.resolution_x, sc.render.resolution_y = int(A.get("w", 1222)), 676
sc.render.film_transparent = "sheet" not in A; sc.render.engine = "CYCLES"; sc.cycles.samples = 24; sc.cycles.use_denoising = True; sc.view_settings.view_transform = "Standard"; sc.render.filepath = os.path.join(D, "out", A["o"] + ".png"); bpy.ops.render.render(write_still=True)
