import bpy, sys, os, math
from mathutils import Matrix, Vector
D = os.path.dirname(os.path.abspath(__file__)); A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:]); bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; T = lambda *p: Matrix.Translation(Vector(p)); RX, RY, RZ = [lambda d, a=a: Matrix.Rotation(math.radians(d), 4, a) for a in "XYZ"]
with bpy.data.libraries.load(os.path.join(D, "out", "radiator.blend")) as (a, b): b.objects = list(a.objects)
O = {o.name: o for o in b.objects}
def put(n, M): o = O[n].copy(); sc.collection.objects.link(o); o.matrix_world = M; return o
def look(e, f): z = (Vector(e) - Vector(f)).normalized(); x = Vector((0, 1, 0)).cross(z).normalized(); return Matrix((x, z.cross(x), z)).transposed().to_euler()
def glass(o, c, al):
    m = bpy.data.materials.new("gl"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*c, 1); b.inputs["Alpha"].default_value = al; b.inputs["Roughness"].default_value = .35; o.data = o.data.copy(); o.data.materials.clear(); o.data.materials.append(m)
w = A.get("w", "rad"); V = Vector
if w == "rad":
    put("RadiatorOld", T(-2.6, 0, 0) @ RY(16)); put("RadiatorNew", T(2.6, 0, 0) @ RY(-10)); eye, to = (0, 2.6, 11), (0, -1.05, 0)
elif w == "back": put("RadiatorNew", T(0, 0, 0)); put("HoseLeft", T(0, 0, 0)); put("HoseRight", T(0, 0, 0)); put("RadiatorSeat", T(0, 0, 0)); eye, to = (3.2, 4.0, 6.4), (0, -.5, -.6)
else:
    G = T(-2.0, 0, 0) @ RY(14); glass(put("CoolantTank", G), (.86, .87, .84), .42); glass(put("TankLiquid", G @ T(0, -.58, 0) @ Matrix.Diagonal((1, .84, 1, 1))), (.06, .55, .12), 1); put("TankMarks", G); put("TankCap", G @ T(0, .56, 0)); put("CoolantJug", T(1.0, .30, 0) @ RY(-12)); put("JugCap", T(1.0, .30, 0) @ RY(-12) @ T(.22, .82, 0)); eye, to = (0, 1.9, 6), (-.4, .1, 0)
p = bpy.data.worlds.new("w"); sc.world = p; p.use_nodes = True; bg = p.node_tree.nodes["Background"]; bg.inputs[0].default_value = (.17, .175, .18, 1); bg.inputs[1].default_value = 1.2
for q, e, s, c in (((-3, 5, 6), 520, 1.6, (1, .95, .86)), ((5, 2, 5), 220, 1.4, (.86, .92, 1))): l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.size = s; l.color = c; k = bpy.data.objects.new("l", l); k.location = q; k.rotation_euler = look(q, (0, -.4, 0)); sc.collection.objects.link(k)
c = bpy.data.cameras.new("c"); c.sensor_fit = "VERTICAL"; c.angle_y = math.radians(float(A.get("fov", 32))); co = bpy.data.objects.new("c", c); co.location = eye; co.rotation_euler = look(eye, to); sc.collection.objects.link(co); sc.camera = co; r = sc.render; r.resolution_x, r.resolution_y = 1000, 460; r.engine = "CYCLES"; sc.cycles.samples = 12; sc.cycles.use_denoising = True; sc.view_settings.view_transform = "Standard"; r.filepath = os.path.join(D, "out", "p_" + w + ".png"); bpy.ops.render.render(write_still=True)
