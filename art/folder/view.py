import bpy, sys, os, math
from mathutils import Matrix, Vector
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from spec import *
A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:]); HD = A["hands"]; R_ = math.radians
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; TR = lambda *a: Matrix.Translation(a); X = lambda d: Matrix.Rotation(R_(d), 4, "X"); Y = lambda d: Matrix.Rotation(R_(d), 4, "Y"); Z = lambda d: Matrix.Rotation(R_(d), 4, "Z")
def get(f, names):
    with bpy.data.libraries.load(f) as (a, b): b.objects = list(names)
    for n in names: sc.collection.objects.link(bpy.data.objects[n])
    return [bpy.data.objects[n] for n in names]
N = ["Back", "Cover", "IndexCard", "Stack", "SheetEvidence", "SheetRecords", "SheetNotes", "Photo", "Clip"]; O = dict(zip(N, get(D + "/out/folder.blend", N)))
F = TR(float(A.get("x", 0)), float(A.get("y", -.02)), float(A.get("z", -1.0))) @ X(-10) @ Z(1.2); th = float(A.get("open", 7)); HZ = .022
B = F @ Y(-5); C = F @ TR(0, 0, HZ) @ Y(th) @ TR(0, 0, -HZ)
def pic(img, w, M):
    im = bpy.data.images.load(D + "/img/" + img + ".png"); h = w * im.size[1] / im.size[0]; me = bpy.data.meshes.new("p"); me.from_pydata([(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], [], [(0, 1, 2, 3)]); u = me.uv_layers.new(); u.data.foreach_set("uv", [0, 0, 1, 0, 1, 1, 0, 1])
    m = bpy.data.materials.new("p"); m.use_nodes = True; t = m.node_tree; b = t.nodes["Principled BSDF"]; n = t.nodes.new("ShaderNodeTexImage"); n.image = im; t.links.new(n.outputs[0], b.inputs["Base Color"]); t.links.new(n.outputs[1], b.inputs["Alpha"]); b.inputs["Roughness"].default_value = 1; me.materials.append(m); o = bpy.data.objects.new("p", me); sc.collection.objects.link(o); o.matrix_world = M
O["Back"].matrix_world = B; O["Stack"].matrix_world = B @ TR(0, 0, .0005); O["Cover"].matrix_world = C; O["IndexCard"].matrix_world = C @ TR(0, 0, .0005); pic("m_card", CW, C @ TR(CX0 + CW / 2, CY0 + CH / 2, .0045))
order = A.get("order", "Notes,Records,Evidence").split(",")
lay = .009
for i, n in enumerate(order):
    M = B @ TR(SX0, SY0, lay); lay += .0165 if n == "Evidence" else .0045; O["Sheet" + n].matrix_world = M; pic("m_" + n, SW, M @ TR(SW / 2, (SH + TH) / 2, .0038))
    if n == "Evidence": Q = M @ TR(.02 + PW / 2, SH - .29, .0035) @ Z(2.5); O["Photo"].matrix_world = Q; pic("m_photo", PW, Q @ TR(0, 0, .0052)); O["Clip"].matrix_world = M @ TR(.028, SH - .235, .0035)
L, = get(os.path.join(HD, "L_tex.blend"), ["HandLeft"]); 
lh = [float(v) for v in A.get("lh", "-.09,0,.08").split(",")]; L.matrix_world = TR(*lh)
Pn, = get(os.path.join(HD, "P_tex.blend"), ["HandPoint"]); tip = Vector([float(v) for v in A.get("tip", ".80,-.36,-.86").split(",")]); base = Vector((.330, .046875, -1.03466)); Pn.matrix_world = Matrix.Translation(tip - base)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (.016, .019, .024, 1); bg.inputs[1].default_value = float(A.get("amb", 9))
def lamp(p, e, size, col, to=(0, 0, -1)):
    l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.color = col; l.size = size; o = bpy.data.objects.new("l", l); o.location = p; o.rotation_euler = (Vector(to) - Vector(p)).to_track_quat("-Z", "Y").to_euler(); sc.collection.objects.link(o)
lamp((-.3, 1.0, .1), 16, .4, (1, .88, .7)); lamp((1.2, .5, .3), 5, .5, (.75, .85, 1))
c = bpy.data.cameras.new("c"); c.clip_start = .01; c.sensor_fit = "VERTICAL"; co = bpy.data.objects.new("c", c); sc.collection.objects.link(co); sc.camera = co; rx, ry = [int(v) for v in A.get("res", "1280x720").split("x")]
c.angle_y = R_(float(A.get("fov", 62))); sc.render.resolution_x, sc.render.resolution_y = rx, ry; sc.render.engine = "CYCLES"; sc.cycles.samples = int(A.get("s", 12)); sc.cycles.use_denoising = True; sc.view_settings.view_transform = "Standard"; sc.render.filepath = os.path.join(D, "out", A["o"] + ".png"); bpy.ops.render.render(write_still=True)
