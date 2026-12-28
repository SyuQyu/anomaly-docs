import sys, os, time
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "make_hands.py")).read())
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
t0 = time.time()
side = ARGS["side"]; TRIS = int(ARGS.get("tris", "2800")); SIZE = int(ARGS.get("tex", "1024"))
if side in "LHTCEBVN": pose, M, off = {"L": make_left, "H": make_lid, "T": make_tray, "C": make_cradle, "E": make_torch, "B": make_board, "V": make_device, "N": make_can}[side](); mirror = np.array([-1.0, 1, 1])
elif side in "SFDKOU": pose, M, off = {"S": make_stamp, "F": make_fist, "D": make_hold, "K": make_grip, "O": make_bare, "U": make_press}[side](); mirror = np.array([1.0, 1, 1])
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
def unfold(sel):
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="DESELECT"); bpy.ops.object.mode_set(mode="OBJECT")
    lo.data.polygons.foreach_set("select", sel); bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.uv.smart_project(angle_limit=math.radians(70), island_margin=0.006, area_weight=0.6, correct_aspect=True); bpy.ops.object.mode_set(mode="OBJECT")
def spread():
    me = lo.data; n = len(me.polygons); cen = np.empty(n * 3, np.float32); me.polygons.foreach_get("center", cen); cen = cen.reshape(-1, 3)
    T = pose["thumb"]; F = pose["fingers"]; near = [np.minimum(cone(cen, T[1] * .4 + T[2] * .6, T[2], THUMB_RAD[1], THUMB_RAD[2]), cone(cen, T[2], T[3], THUMB_RAD[2], THUMB_RAD[3]))]
    for k in F: near.append(np.min([cone(cen, F[k][0] * (.6 if i == 0 else 1) + F[k][1] * (.4 if i == 0 else 0) if i == 0 else F[k][i], F[k][i + 1], RAD[k][i], RAD[k][i + 1]) for i in range(3)], 0))
    palm = np.min([cone(cen, BASE[k], F[k][0], 1.35, 1.24) for k in F] + [cone(cen, v(-1.3, 1.5, -0.6), T[1], 1.45, THUMB_RAD[1])], 0)
    who = np.stack(near + [palm], 1).argmin(1); arm = cen @ pose["forearm"].astype(np.float32)[:, 1] < -0.4; who[arm] = 9
    for g in np.unique(who): unfold(who == g)
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.select_all(action="SELECT"); bpy.ops.uv.average_islands_scale(); bpy.ops.object.mode_set(mode="OBJECT")
    uv = me.uv_layers.active.data; k = np.repeat(who, 3) == 9; a = np.empty(len(uv) * 2, np.float32); uv.foreach_get("uv", a); a = a.reshape(-1, 2); a[k] *= float(ARGS.get("sleeveuv", "0.6")); uv.foreach_set("uv", a.ravel())
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.select_all(action="SELECT"); bpy.ops.uv.pack_islands(margin=0.006, rotate=True); bpy.ops.object.mode_set(mode="OBJECT")
def overlap(size=1024):
    uv = lo.data.uv_layers.active.data; a = np.empty(len(uv) * 2, np.float32); uv.foreach_get("uv", a); hit = np.zeros((size, size), np.int32)
    for t in a.reshape(-1, 3, 2) * size:
        x0, y0 = np.floor(t.min(0)).astype(int).clip(0, size - 1); x1, y1 = np.ceil(t.max(0)).astype(int).clip(0, size); X, Y = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5)
        e = [(t[(i + 1) % 3, 0] - t[i, 0]) * (Y - t[i, 1]) - (t[(i + 1) % 3, 1] - t[i, 1]) * (X - t[i, 0]) for i in range(3)]
        hit[y0:y1, x0:x1] += (np.all([q > .01 for q in e], 0) | np.all([q < -.01 for q in e], 0))
    print("done uv", side, "used", round(float((hit > 0).mean()), 3), "overlap", round(float((hit > 1).sum() / max((hit > 0).sum(), 1)), 5))
if side in "HTFDCEBVKOUN": spread()
else: unfold(np.ones(len(lo.data.polygons), bool))
overlap()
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
if side in "LHTCEBVN": lo.data.flip_normals()
lo.data.materials.clear(); lo.data.update()
lo.name = {"L": "HandLeft", "R": "HandRight", "S": "HandStamp", "P": "HandPoint", "G": "HandGrab", "H": "HandLid", "T": "HandTray", "F": "HandFist", "D": "HandHold", "C": "HandCradle", "E": "HandTorch", "B": "HandBoard", "V": "HandDevice", "K": "HandGrip", "O": "HandPole", "U": "HandPress", "N": "HandCan"}[side]; lo.data.name = lo.name
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, side + ".blend"))
import pickle
pickle.dump({"pose": pose, "M": M, "off": off, "pencil": pencil if side == "R" else None}, open(os.path.join(OUT, side + ".pkl"), "wb"))
print("done", side, round(time.time() - t0, 1))
