import bpy, os, sys, math
from mathutils import Vector, Matrix
D = os.path.dirname(os.path.abspath(__file__)); A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:])
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
with bpy.data.libraries.load(os.path.join(D, "out", "polish.blend")) as (a, b): b.objects = list(a.objects)
O = {o.name: o for o in b.objects}
for o in O.values(): sc.collection.objects.link(o)
T = lambda *p: Matrix.Translation(Vector(p)); RX = lambda d: Matrix.Rotation(math.radians(d), 4, "X"); RY = lambda d: Matrix.Rotation(math.radians(d), 4, "Y")
for n in ("PolishPad", "PolishPaste"): O[n].matrix_world = T(-1.45, .1, 0) @ RX(-42) @ RY(14)
O["PolishTin"].matrix_world = T(0, -.05, 0) @ RX(-42); O["PolishCloth"].matrix_world = T(1.6, -.05, 0) @ RX(-38) @ RY(-10)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (.12, .125, .13, 1); bg.inputs[1].default_value = 1.4
for p, e, s, c in (((-1.5, 2.6, 3), 160, .9, (1, .95, .86)), ((2.6, 1.2, 2.4), 60, .9, (.86, .92, 1))):
    l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.size = s; l.color = c; q = bpy.data.objects.new("l", l); q.location = p; q.rotation_euler = (-Vector(p)).to_track_quat("-Z", "Y").to_euler(); sc.collection.objects.link(q)
c = bpy.data.cameras.new("c"); c.type = "ORTHO"; c.ortho_scale = 5.0; co = bpy.data.objects.new("c", c); co.location = (0, 0, 6); sc.collection.objects.link(co); sc.camera = co
r = sc.render; r.resolution_x, r.resolution_y = 1500, 560; r.engine = "CYCLES"; sc.cycles.samples = 20; sc.cycles.use_denoising = True; sc.view_settings.view_transform = "Standard"; r.filepath = os.path.join(D, "out", A.get("o", "props") + ".png"); bpy.ops.render.render(write_still=True)
