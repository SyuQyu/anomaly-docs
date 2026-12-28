import sys, os
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hands"); exec(open(os.path.join(H, "make_hands.py")).read().replace("os.path.abspath(__file__)", "os.path.abspath(H)"))
from mathutils import Matrix, Vector
D = os.path.dirname(os.path.abspath(__file__)); bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def look(e, f):
    z = (Vector(e) - Vector(f)).normalized(); x = Vector((0, 1, 0)).cross(z).normalized(); y = z.cross(x); return Matrix((x, y, z)).transposed().to_euler()
fn, props, mirror = {"press": (make_press, ["PolishPad", "PolishPaste"], False), "cloth": (make_press, ["PolishCloth"], False), "can": (make_can, ["PolishTin"], True)}[ARGS["s"]]
pose, M, off = fn(); P, q, t = build(pose, float(ARGS.get("v", ".24"))); P = np.asarray(P, float); col, _, _ = paint(P, pose); W = (P * np.array([-1. if mirror else 1., 1, 1])) @ M.T + off
o = to_mesh("hand", W, q, t, col * 2.2); vol = 0
if mirror: o.data.flip_normals()
m = bpy.data.materials.new("g"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = .75; a = m.node_tree.nodes.new("ShaderNodeVertexColor"); a.layer_name = "Col"; m.node_tree.links.new(a.outputs[0], b.inputs["Base Color"]); o.data.materials.append(m)
with bpy.data.libraries.load(os.path.join(D, "out", "polish.blend")) as (x, y): y.objects = props
for z in y.objects: sc.collection.objects.link(z)
print("thumb", [p.round(1).tolist() for p in pose["thumb"]])
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (.13, .135, .14, 1); bg.inputs[1].default_value = 1.3
for p, e, s, c in (((-1.5, 2.6, 3), 150, .9, (1, .95, .86)), ((2.6, .6, 2.6), 60, .9, (.86, .92, 1))):
    l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.size = s; l.color = c; k = bpy.data.objects.new("l", l); k.location = p; k.rotation_euler = (-Vector(p)).to_track_quat("-Z", "Y").to_euler(); sc.collection.objects.link(k)
views = {"front": ((.0, .5, 5), (0, -.25, 0)), "side": ((4.6, .6, 1.9), (0, -.2, .3)), "top": ((-1.6, 3.6, 3.2), (0, 0, .2))} if ARGS["s"] != "can" else {"front": ((.2, -3.0, 4.2), (0, -.2, 0)), "side": ((-4.4, -1.4, 1.6), (0, -.2, -.1)), "top": ((3.2, 1.6, 3.2), (0, 0, -.1))}
c = bpy.data.cameras.new("c"); c.angle = math.radians(32); co = bpy.data.objects.new("c", c); sc.collection.objects.link(co); sc.camera = co; r = sc.render; r.resolution_x = r.resolution_y = 560; r.engine = "CYCLES"; sc.cycles.samples = 10; sc.cycles.use_denoising = True; sc.view_settings.view_transform = "Standard"
for n in ARGS.get("views", "front,side,top").split(","):
    e, f = views[n]; co.location = e; co.rotation_euler = look(e, f); r.filepath = os.path.join(D, "out", f"pose_{ARGS['s']}_{n}.png"); bpy.ops.render.render(write_still=True)
