import bpy, sys, os, math, mathutils
D = os.path.dirname(os.path.abspath(__file__)); A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:]); names = A["n"].split(",")
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
with bpy.data.libraries.load(os.path.join(D, "out", A["f"] + ".blend")) as (a, b): b.objects = list(names)
m = bpy.data.materials.new("m"); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); g = t.nodes.new("ShaderNodeNewGeometry"); e = t.nodes.new("ShaderNodeEmission"); mx = t.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs[6].default_value = (.5, .5, .5, 1); mx.inputs[7].default_value = (1, 0, 1, 1); t.links.new(g.outputs["Backfacing"], mx.inputs[0])
d = t.nodes.new("ShaderNodeVectorMath"); d.operation = "DOT_PRODUCT"; t.links.new(g.outputs["Normal"], d.inputs[0]); t.links.new(g.outputs["Incoming"], d.inputs[1]); sm = t.nodes.new("ShaderNodeVectorMath"); sm.operation = "SCALE"; t.links.new(mx.outputs[2], sm.inputs[0]); t.links.new(d.outputs["Value"], sm.inputs["Scale"]); t.links.new(sm.outputs[0], e.inputs[0]); o = t.nodes.new("ShaderNodeOutputMaterial"); t.links.new(e.outputs[0], o.inputs[0])
W = float(A.get("w", ".5")); views = [(10, -25), (10, 155), (-50, 60), (70, 20)]
for i, n in enumerate(names):
    src = bpy.data.objects[n]; src.data.materials.clear(); src.data.materials.append(m)
    P = [v.co for v in src.data.vertices]; c = mathutils.Vector([(max(p[k] for p in P) + min(p[k] for p in P)) / 2 for k in range(3)]); k = W * .8 / max((p - c).length * 2 for p in P)
    for j, (rx, ry) in enumerate(views):
        q = src.copy(); sc.collection.objects.link(q); R = mathutils.Matrix.Rotation(math.radians(rx), 4, "X") @ mathutils.Matrix.Rotation(math.radians(ry), 4, "Y"); q.matrix_world = mathutils.Matrix.Translation(((i - (len(names) - 1) / 2) * W, (1.5 - j) * W, 0)) @ R @ mathutils.Matrix.Scale(k, 4) @ mathutils.Matrix.Translation(-c)
c = bpy.data.cameras.new("c"); c.type = "ORTHO"; c.sensor_fit = "HORIZONTAL"; c.ortho_scale = len(names) * W; co = bpy.data.objects.new("c", c); co.location = (0, 0, 5); sc.collection.objects.link(co); sc.camera = co
sc.render.engine = "CYCLES"; sc.cycles.samples = 4; sc.view_settings.view_transform = "Standard"; sc.render.resolution_x = len(names) * 260; sc.render.resolution_y = 1040; sc.render.filepath = os.path.join(D, "out", A["o"] + ".png"); bpy.ops.render.render(write_still=True)
