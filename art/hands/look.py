import bpy, sys, os, math, mathutils
A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:]); D = os.path.dirname(os.path.abspath(__file__))
import numpy as np
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
for s, names in ((("S", ["HandStamp"]),) if A["v"][0] == "s" else (("L", ["HandLeft"]), ("R", ["HandRight", "Pencil"]))):
    with bpy.data.libraries.load(os.path.join(D, s + "_tex.blend")) as (a, b): b.objects = [n for n in names if n in a.objects]
    for o in b.objects: sc.collection.objects.link(o)
X = np.array((0.999780655, 0.0206242576, -0.00363661302)); Y = np.array((-0.0209424198, 0.984591722, -0.173610091)); B = np.stack([X, Y, np.cross(X, Y)], 1)
def slab(n, size, c, col):
    w, h, t = (q / 2 for q in size); V = [(np.array(c) + B @ np.array((x, y, z))).tolist() for x in (-w, w) for y in (-h, h) for z in (-t, t)]
    me = bpy.data.meshes.new(n); me.from_pydata(V, [], [(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); m = bpy.data.materials.new(n); m.use_nodes = True
    m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*col, 1); me.materials.append(m); sc.collection.objects.link(bpy.data.objects.new(n, me))
slab("Board", (1.58, 1.10, 0.05), (0.0001, -0.0503, -1.0297), (0.16, 0.08, 0.04)); slab("Sheet", (1.44, 0.96, 0.006), (0, -0.04, -1.0), (0.62, 0.55, 0.38))
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (0.35, 0.37, 0.4, 1); bg.inputs[1].default_value = 0.8
for loc, e in (((0.8, 1.3, 0.6), 26), ((-1.4, 0.6, 0.2), 10)):
    l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.size = 0.6; o = bpy.data.objects.new("l", l); o.location = loc
    o.rotation_euler = (mathutils.Vector((0, -0.2, -1)) - mathutils.Vector(loc)).to_track_quat("-Z", "Y").to_euler(); sc.collection.objects.link(o)
cam = bpy.data.cameras.new("c"); cam.sensor_fit = "VERTICAL"; cam.clip_start = 0.01; co = bpy.data.objects.new("c", cam); sc.collection.objects.link(co); sc.camera = co
sc.render.engine = "CYCLES"; sc.cycles.samples = 8; sc.cycles.use_denoising = True; sc.view_settings.view_transform = "Standard"
v = {"main": (None, None, 70, (1400, 584)), "l": ((-0.55, -0.1, -0.35), (-0.82, -0.38, -1.0), 50, (700, 600)), "r": ((0.55, 0.0, -0.35), (0.78, -0.42, -0.9), 55, (700, 600)), "s": (None, None, 70, (1400, 584)), "sb": ((0.15, -0.75, -0.35), (0.55, -0.15, -0.8), 50, (700, 600)), "sr": ((0.35, 0.35, -0.2), (0.6, -0.15, -0.75), 50, (700, 600))}[A["v"]]
if v[0]: co.location = v[0]; co.rotation_euler = (mathutils.Vector(v[1]) - mathutils.Vector(v[0])).to_track_quat("-Z", "Y").to_euler()
cam.angle_y = math.radians(v[2]); sc.render.resolution_x, sc.render.resolution_y = v[3]; sc.render.filepath = os.path.join(D, "look_" + A["v"] + ".png"); bpy.ops.render.render(write_still=True)
