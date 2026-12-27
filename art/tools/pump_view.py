import bpy, sys, os, math, bmesh
from mathutils import Matrix, Vector
D = os.path.dirname(os.path.abspath(__file__)); A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:]); R = math.radians; T = Matrix.Translation
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
with bpy.data.libraries.load(D + "/out/pump.blend") as (a, b): b.objects = ["PumpBody", "PumpGauge", "PumpNeedle", "TireNail", "TireCut"]
O = {o.name: o for o in b.objects}
def show(n, M): o = O[n]; sc.collection.objects.link(o); o.matrix_world = M; return o
def mat(n, c, r=.8, m=0, bump=0):
    x = bpy.data.materials.new(n); x.use_nodes = True; b = x.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*c, 1); b.inputs["Roughness"].default_value = r; b.inputs["Metallic"].default_value = m
    if bump: z = x.node_tree.nodes.new("ShaderNodeTexNoise"); z.inputs["Scale"].default_value = bump; q = x.node_tree.nodes.new("ShaderNodeBump"); q.inputs["Strength"].default_value = .25; x.node_tree.links.new(z.outputs[0], q.inputs["Height"]); x.node_tree.links.new(q.outputs[0], b.inputs["Normal"])
    return x
rub, met, flo, bod, drk = mat("r", (.022, .021, .020), .85, 0, 40), mat("m", (.42, .43, .45), .35, .8), mat("f", (.13, .13, .125), .9, 0, 6), mat("b", (.05, .13, .22), .3), mat("d", (.006, .006, .006), 1)
def mesh(n, vs, fs, m, smooth=True):
    me = bpy.data.meshes.new(n); me.from_pydata(vs, [], fs); me.polygons.foreach_set("use_smooth", [smooth] * len(fs)); me.materials.append(m); me.update(); o = bpy.data.objects.new(n, me); sc.collection.objects.link(o); return o
def ring(n, prof, m, seg=96, f=None):
    vs = []; fs = []; k = len(prof)
    for i in range(seg):
        a = 2 * math.pi * i / seg
        for r, z in prof: p = Vector((math.cos(a) * r, math.sin(a) * r, z)); vs.append(f(p) if f else p)
    for i in range(seg):
        for j in range(k - 1): a, b = i * k + j, ((i + 1) % seg) * k + j; fs.append((a, b, b + 1, a + 1))
    return mesh(n, vs, fs, m)
sink = float(A.get("sink", ".22")); floor = -1.5 + sink; HW = .54
def flat(p):
    r = math.hypot(p.x, p.y); 
    if p.y < floor + .5 and r > 1.12: k = min(1, max(0, (floor + .5 - p.y) / (.5 + sink))); p.z *= 1 + .9 * sink * math.sin(k * math.pi * .8) 
    p.y = max(p.y, floor + (.012 if r < 1.49 else 0)); return p
prof = [(1.08, -.36), (1.14, -.47), (1.26, -HW), (1.38, -.52), (1.46, -.44), (1.5, -.36), (1.5, .36), (1.46, .44), (1.38, .52), (1.26, HW), (1.14, .47), (1.08, .36)]; ring("tire", prof, rub, 120, flat)
for g in (() if "hurt" in A else (-.18, 0, .18)): ring("groove", [(1.502, g - .025), (1.502, g + .025)], drk, 120, lambda p: flat(p) if p.y > floor + .02 else Vector((p.x * .1, floor + .3, 0)))
ring("line", [(1.33, .5385), (1.345, .5345)], drk, 120, flat); ring("line", [(1.17, .497), (1.185, .504)], drk, 120, flat)
ring("rim", [(1.10, .40), (1.10, .46), (1.04, .47), (1.0, .42), (.97, .20), (.0, .16)], met); ring("rimb", [(1.09, .4), (1.09, -.4)], met)
for i in range(5):
    a = i * 2 * math.pi / 5 + math.pi / 2; bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.matrix_world = Matrix.Rotation(a, 4, "Z") @ T((.55, 0, .32)) @ Matrix.Diagonal((.98, .24, .12, 1)); o.data.materials.append(met); m = o.modifiers.new("b", "BEVEL"); m.width = .03; m.segments = 2
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=.05, depth=.1, location=(math.cos(a + .63) * .24, math.sin(a + .63) * .24, .36)); bpy.context.object.data.materials.append(met)
bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=.36, depth=.12, location=(0, 0, .33)); bpy.context.object.data.materials.append(met)
va = R(float(A.get("va", 205))); vp = Vector((math.cos(va) * 1.03, math.sin(va) * 1.03, .47)); bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=.028, depth=.18, location=vp + Vector((0, 0, .06))); bpy.context.object.data.materials.append(drk)
mesh("floor", [(-30, floor, -30), (30, floor, -30), (30, floor, 30), (-30, floor, 30)], [(3, 2, 1, 0)], flo, False)
def body():
    N = 40; top = []; pts = [(-6, -.95), (-1.78, -.95)] + [(math.cos(math.pi - math.pi * i / N) * 1.78, math.sin(math.pi - math.pi * i / N) * 1.80 - .05 + sink * .5) for i in range(N + 1)] + [(1.78, -.95), (6, -.95)]; vs = []; fs = []
    for x, y in pts: vs += [(x, y, .50), (x, max(y, 2.7), .42)]
    for i in range(len(pts) - 1): fs.append((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1))
    k = len(vs)
    for x, y in pts: vs += [(x, y, .50), (x, y, -1.5)]
    for i in range(len(pts) - 1): fs.append((k + 2 * i, k + 2 * i + 1, k + 2 * i + 3, k + 2 * i + 2))
    mesh("body", vs, fs, bod, False); mesh("dark", [(-6, floor, -1.4), (6, floor, -1.4), (6, 4, -1.4), (-6, 4, -1.4)], [(0, 1, 2, 3)], drk, False)
body()
def onwall(deg, r=1.29, z=.535): a = R(deg); return T((math.cos(a) * r, math.sin(a) * r, z)) @ Matrix.Rotation(a - math.pi / 2, 4, "Z")
if A.get("hurt") == "nail": show("TireNail", onwall(float(A.get("at", 118)), 1.29) @ Matrix.Rotation(R(float(A.get("rz", 0))), 4, "Z") @ Matrix.Scale(2.6, 4))
if A.get("hurt") == "cut": show("TireCut", onwall(float(A.get("at", 118)), 1.28) @ Matrix.Rotation(R(float(A.get("rz", 28))), 4, "Z") @ Matrix.Scale(2.5, 4))
def tube(pts, r, m):
    cu = bpy.data.curves.new("h", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = r; cu.bevel_resolution = 3; sp = cu.splines.new("NURBS"); sp.points.add(len(pts) - 1); sp.use_endpoint_u = True; sp.order_u = 4
    for q, c in zip(sp.points, pts): q.co = (*c, 1)
    o = bpy.data.objects.new("h", cu); cu.materials.append(m); sc.collection.objects.link(o)
if "pump" in A:
    S = 4.7; P = Vector((-2.75, floor, 1.45)); M = T(P) @ Matrix.Rotation(R(20), 4, "Y") @ Matrix.Scale(S, 4); show("PumpBody", M); e = M @ Vector((.235, .128, 0)); G = T(vp + Vector((-.02, -.02, .30))) @ Matrix.Rotation(R(-8), 4, "Y") @ Matrix.Scale(2.3, 4) @ T((0, -.006, .092)); show("PumpGauge", G)
    psi = float(A.get("psi", 16)); show("PumpNeedle", G @ T((0, .22, .0405)) @ Matrix.Rotation(R(225 - psi / 60 * 270), 4, "Z")); h = G @ Vector((-.02, .006, 0)); red = mat("red", (.55, .02, .015), .5)
    e2 = e + M.to_3x3() @ Vector((.12, -.02, 0)); g = G @ Vector((.084, .006, 0)); tube([e, e2, Vector((-1.2, floor + .1, 2.1)), Vector((-.6, floor + .06, 1.9)), Vector((-.1, floor + .06, 1.5)), Vector((.0, floor + .5, 1.15)), g + Vector((.35, -.05, .05)), g], .055, red)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (.20, .23, .27, 1); bg.inputs[1].default_value = float(A.get("amb", .8))
def lamp(p, e, s, c, to=(0, 0, .3)): l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.size = s; l.color = c; o = bpy.data.objects.new("l", l); o.location = p; o.rotation_euler = (Vector(to) - Vector(p)).to_track_quat("-Z", "Y").to_euler(); sc.collection.objects.link(o)
lamp((-3, 4.5, 6), 520, 1.6, (1, .90, .74)); lamp((4, 1.5, 5), 160, 1.5, (.75, .86, 1))
V3 = lambda s: Vector([float(v) for v in s.split(",")]); c = bpy.data.cameras.new("c"); c.sensor_fit = "VERTICAL"; c.angle_y = R(float(A.get("fov", 45))); co = bpy.data.objects.new("c", c); e_ = V3(A.get("eye", "-1,1.2,7")); z_ = (e_ - V3(A.get("to", "-.8,-.1,.4"))).normalized(); x_ = Vector((0, 1, 0)).cross(z_).normalized(); y_ = z_.cross(x_); co.matrix_world = Matrix(((x_.x, y_.x, z_.x, e_.x), (x_.y, y_.y, z_.y, e_.y), (x_.z, y_.z, z_.z, e_.z), (0, 0, 0, 1))); sc.collection.objects.link(co); sc.camera = co
sc.render.engine = "CYCLES"; sc.cycles.samples = int(A.get("s", 32)); sc.cycles.use_denoising = True; sc.view_settings.view_transform = "Standard"; sc.render.resolution_x, sc.render.resolution_y = [int(v) for v in A.get("res", "1280x720").split("x")]; sc.render.filepath = D + "/out/" + A["o"] + ".png"; bpy.ops.render.render(write_still=True)
