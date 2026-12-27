import sys, os, time
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "make_hands.py")).read())
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
t0 = time.time()
side = ARGS["side"]; TRIS = int(ARGS.get("tris", "2800")); SIZE = int(ARGS.get("tex", "1024"))
if side in "LH": pose, M, off = make_left() if side == "L" else make_lid(); mirror = np.array([-1.0, 1, 1])
elif side == "S": pose, M, off = make_stamp(); mirror = np.array([1.0, 1, 1])
elif side in "PG": pose, M, off, tip = make_point() if side == "P" else make_grab(); mirror = np.array([1.0, 1, 1]); print("done tip", side, (M @ tip + off).round(5).tolist())
else: pose, M, off, pencil = make_right(); mirror = np.array([1.0, 1, 1])
P, quads, tris = build(pose, VOX)
P = np.asarray(P, float)
hi = to_mesh("Hi", P, quads, tris)
print("hi", len(P), round(time.time() - t0, 1))
LV = float(ARGS.get("lovox", "0.17"))
LP, lq, lt = build(dict(pose, wr=0.0), LV); LP = np.asarray(LP, float)
lo = to_mesh("Lo", LP, lq, lt); me = lo.data
sm = lo.modifiers.new("s", "SMOOTH"); sm.factor = 0.5; sm.iterations = 3
bpy.context.view_layer.objects.active = lo; lo.select_set(True); hi.select_set(False)
bpy.ops.object.modifier_apply(modifier="s")
SLEEVE = int(ARGS.get("sleeve", "480"))
for part, want in (("sleeve", SLEEVE), ("hand", TRIS - SLEEVE)):
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="DESELECT"); bpy.ops.mesh.select_mode(type="FACE"); bpy.ops.object.mode_set(mode="OBJECT")
    me = lo.data; cen = np.empty(len(me.polygons) * 3, np.float32); me.polygons.foreach_get("center", cen)
    along_ = cen.reshape(-1, 3) @ pose["forearm"].astype(np.float32)[:, 1]
    sel = (along_ < -6.6) if part == "sleeve" else (along_ >= -6.6)
    me.polygons.foreach_set("select", sel); have = sum(len(p.vertices) - 2 for p in me.polygons if p.select)
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.decimate(ratio=want / have); bpy.ops.object.mode_set(mode="OBJECT")
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.quads_convert_to_tris(); bpy.ops.object.mode_set(mode="OBJECT")
lo.data.polygons.foreach_set("use_smooth", np.ones(len(lo.data.polygons), bool))
lv = np.array([tuple(q.co) for q in lo.data.vertices]) @ pose["forearm"]
print("lo sleeve verts", int((lv[:, 1] < -6.4).sum()), "hand verts", int((lv[:, 1] >= -6.4).sum()))
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
bpy.ops.uv.smart_project(angle_limit=math.radians(70), island_margin=0.006, area_weight=0.6, correct_aspect=True)
bpy.ops.object.mode_set(mode="OBJECT")
print("lo", len(lo.data.vertices), len(lo.data.polygons), round(time.time() - t0, 1))
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = 24; sc.cycles.use_denoising = False
def bake(kind, samples=1):
    m = bpy.data.materials.new(kind); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); em = nt.nodes.new("ShaderNodeEmission"); nt.links.new(em.outputs[0], out.inputs[0])
    if kind == "pos": src = nt.nodes.new("ShaderNodeNewGeometry").outputs["Position"]
    elif kind == "nor": src = nt.nodes.new("ShaderNodeNewGeometry").outputs["Normal"]
    else:
        ao = nt.nodes.new("ShaderNodeAmbientOcclusion"); ao.inputs["Distance"].default_value = 5.0 if kind == "ao5" else 0.45; ao.samples = 16; ao.only_local = True; src = ao.outputs["Color"]
    nt.links.new(src, em.inputs[0]); hi.data.materials.clear(); hi.data.materials.append(m)
    img = bpy.data.images.new(kind, SIZE, SIZE, float_buffer=True, alpha=True); img.colorspace_settings.name = "Non-Color"
    tm = bpy.data.materials.new("t" + kind); tm.use_nodes = True; n = tm.node_tree.nodes.new("ShaderNodeTexImage"); n.image = img; tm.node_tree.nodes.active = n
    lo.data.materials.clear(); lo.data.materials.append(tm)
    hi.select_set(True); lo.select_set(True); bpy.context.view_layer.objects.active = lo
    sc.cycles.samples = samples
    bpy.ops.object.bake(type="EMIT", use_selected_to_active=True, cage_extrusion=0.35, max_ray_distance=0.9, margin=6)
    a = np.empty(SIZE * SIZE * 4, np.float32); img.pixels.foreach_get(a); return a.reshape(SIZE, SIZE, 4)
pos = bake("pos"); nor = bake("nor"); a5 = bake("ao5", 3)[..., 0]; a1 = bake("ao1", 3)[..., 0]
print("baked", round(time.time() - t0, 1))
np.savez(os.path.join(OUT, side + "_bake.npz"), pos=pos, nor=nor, a5=a5, a1=a1)
bpy.data.objects.remove(hi)
W = np.array([tuple(q.co) for q in lo.data.vertices]) * mirror
W = W @ M.T + off
lo.data.vertices.foreach_set("co", W.astype(np.float32).ravel())
if side in "LH": lo.data.flip_normals()
lo.data.materials.clear(); lo.data.update()
lo.name = {"L": "HandLeft", "R": "HandRight", "S": "HandStamp", "P": "HandPoint", "G": "HandGrab", "H": "HandLid"}[side]; lo.data.name = lo.name
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, side + ".blend"))
import pickle
pickle.dump({"pose": pose, "M": M, "off": off, "pencil": pencil if side == "R" else None}, open(os.path.join(OUT, side + ".pkl"), "wb"))
print("done", side, round(time.time() - t0, 1))
