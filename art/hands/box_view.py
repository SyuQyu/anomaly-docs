import bpy, sys, os, math, mathutils, numpy as np
A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:]); D = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
s = A["s"]; n = {"P": "HandPoint", "G": "HandGrab"}[s]
with bpy.data.libraries.load(os.path.join(D, s + "_tex.blend")) as (a, b): b.objects = [n]
for o in b.objects: sc.collection.objects.link(o)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (0.35, 0.37, 0.4, 1); bg.inputs[1].default_value = 0.9
for loc, e in (((0.8, 1.3, 0.6), 26), ((-1.4, 0.6, 0.2), 10)):
    l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.size = 0.6; o = bpy.data.objects.new("l", l); o.location = loc
    o.rotation_euler = (mathutils.Vector((0, -0.2, -1)) - mathutils.Vector(loc)).to_track_quat("-Z", "Y").to_euler(); sc.collection.objects.link(o)
cam = bpy.data.cameras.new("c"); cam.sensor_fit = "VERTICAL"; cam.clip_start = 0.01; co = bpy.data.objects.new("c", cam); sc.collection.objects.link(co); sc.camera = co
sc.render.engine = "CYCLES"; sc.cycles.samples = 8; sc.cycles.use_denoising = True; sc.view_settings.view_transform = "Standard"
cam.angle_y = math.radians(66); sc.render.resolution_x, sc.render.resolution_y = 900, 480; sc.render.filepath = os.path.join(D, "lookbox_" + s + ".png"); bpy.ops.render.render(write_still=True)
