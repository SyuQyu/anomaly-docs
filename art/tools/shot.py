import bpy, sys, os, math, mathutils
D = os.path.dirname(os.path.abspath(__file__)); A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:]); names = A["n"].split(",")
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
with bpy.data.libraries.load(os.path.join(D, "out", A.get("f", "tools") + ".blend")) as (a, b): b.objects = list(names)
W = float(A.get("w", ".5"))
for i, n in enumerate(names):
    o = bpy.data.objects[n]; sc.collection.objects.link(o); o.location = ((i - (len(names) - 1) / 2) * W, 0, 0); o.rotation_euler = (math.radians(float(A.get("rx", "10"))), math.radians(float(A.get("ry", "-18"))), 0)
    if n in ("Broom", "OilKit", "LugWrench", "Jack", "Wrench", "Gauge", "Scanner") and "fit" in A:
        P = [v.co for v in o.data.vertices]; k = float(A["fit"]) / max(max(p[i] for p in P) - min(p[i] for p in P) for i in (0, 1)); c = [(max(p[i] for p in P) + min(p[i] for p in P)) / 2 for i in range(3)]; o.scale = (k, k, k); o.location = o.location + mathutils.Vector((-c[0] * k, -c[1] * k + float(A.get("cy", ".22")), 0))
    if n.startswith("Broom") and "up" in A: o.rotation_euler = (0, 0, math.pi); o.location.y = .62
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (.32, .34, .37, 1); bg.inputs[1].default_value = 1.1
for loc, e in (((-1.2, 1.8, 2.2), 60), ((1.8, .9, 1.6), 22)):
    l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.size = .8; o = bpy.data.objects.new("l", l); o.location = loc; o.rotation_euler = (mathutils.Vector((0, .2, 0)) - mathutils.Vector(loc)).to_track_quat("-Z", "Y").to_euler(); sc.collection.objects.link(o)
c = bpy.data.cameras.new("c"); c.type = "ORTHO"; c.sensor_fit = "HORIZONTAL"; c.ortho_scale = len(names) * W; co = bpy.data.objects.new("c", c); co.location = (0, float(A.get("cy", ".22")), 5); sc.collection.objects.link(co); sc.camera = co
sc.render.engine = "CYCLES"; sc.cycles.samples = 24; sc.cycles.use_denoising = True; sc.view_settings.view_transform = "Standard"; rx = int(A.get("rx_", "1600")); sc.render.resolution_x = rx; sc.render.resolution_y = int(rx * float(A.get("h", ".55")) / (len(names) * W)); sc.render.filepath = os.path.join(D, "out", A["o"] + ".png"); bpy.ops.render.render(write_still=True)
