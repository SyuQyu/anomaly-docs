import sys, os, time, pickle
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "make_hands.py")).read())
t0 = time.time()
side = ARGS["side"]; res = ARGS.get("res", "1080x450"); GAIN = float(ARGS.get("gain", "1.0"))
bpy.ops.wm.open_mainfile(filepath=os.path.join(OUT, side + ".blend"))
S = pickle.load(open(os.path.join(OUT, side + ".pkl"), "rb")); pose, M, off, pencil = S["pose"], S["M"], S["off"], S["pencil"]
Z = np.load(os.path.join(OUT, side + "_bake.npz")); pos, nor, a5, a1 = Z["pos"], Z["nor"], Z["a5"], Z["a1"]
SIZE = pos.shape[0]
mask = (np.abs(pos[..., :3]).sum(-1) > 1e-6).ravel()
P = pos[..., :3].reshape(-1, 3)[mask].astype(np.float32); N = nor[..., :3].reshape(-1, 3)[mask].astype(np.float32)
N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-6
eps = 0.05
base = np.stack(list(field(P, pose).values()), 1).min(1); out_ = np.stack(list(field(P + N * eps, pose).values()), 1).min(1)
if np.median(out_ - base) < 0: N = -N; print("flipped normals")
a5 = a5.ravel()[mask]; a1 = a1.ravel()[mask]
rng = np.random.default_rng(7); LAT = rng.random((32, 32, 32)).astype(np.float32)
def noise(Q, scale):
    q = Q * scale; i = np.floor(q).astype(int); f = (q - i).astype(np.float32); f = f * f * (3 - 2 * f); r = 0
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                w = (f[:, 0] if dx else 1 - f[:, 0]) * (f[:, 1] if dy else 1 - f[:, 1]) * (f[:, 2] if dz else 1 - f[:, 2])
                r = r + w * LAT[(i[:, 0] + dx) & 31, (i[:, 1] + dy) & 31, (i[:, 2] + dz) & 31]
    return r
def ramp(x, a, b): return np.clip((x - a) / (b - a), 0, 1)
parts = field(P, pose); names = list(parts); stack = np.stack([parts[n] for n in names], 1); who = np.array(names)[stack.argmin(1)]
best = np.full(len(P), 1e9, np.float32); dors = np.zeros(len(P), np.float32); along = np.zeros(len(P), np.float32); tipness = np.zeros(len(P), np.float32)
def seg(a, b, up, radius, tip):
    global best, dors, along, tipness
    t = unit(b - a); d = cone(P, a, b, radius, radius); m = d < best
    o = unit(up - t * (up @ t)).astype(np.float32)
    rel = P - a.astype(np.float32); rel = rel - (rel @ t.astype(np.float32))[:, None] * t.astype(np.float32); side_ = (rel @ o) / (np.linalg.norm(rel, axis=1) + 1e-6)
    if radius == 1.3: side_ = np.clip((P @ np.array([0, 0, 1], np.float32)) / 1.2, -1, 1)
    best = np.where(m, d, best); dors = np.where(m, side_, dors); along = np.where(m, (P - a.astype(np.float32)) @ t.astype(np.float32), along)
    if tip: tipness = np.where(m, ramp((P - a.astype(np.float32)) @ t.astype(np.float32) / np.linalg.norm(b - a), 0.5, 1.1), tipness)
    else: tipness = np.where(m, 0, tipness)
for name, pts in pose["fingers"].items():
    seg(BASE[name], pts[0], v(0, 0, 1), 1.3, False)
    for i in range(3):
        t = unit(pts[i + 1] - pts[i]); side_ax = v(1, 0, 0); up = np.cross(side_ax, t)
        seg(pts[i], pts[i + 1], up, RAD[name][i], i == 2)
T = pose["thumb"]
before = best.copy()
NAIL = unit(pose.get("nail", v(-0.55, 0.1, 0.8)))
for i in range(1, 3): seg(T[i], T[i + 1], NAIL, THUMB_RAD[i], i == 2)
if side in "EBVKOUN":
    seg(T[0], T[1], v(-0.55, 0.1, 0.8), THUMB_RAD[1], False); dors = np.where(best < before, -1, dors)
n1 = noise(P, 0.55); n2 = noise(P + 9, 1.9); n3 = noise(P + 21, 7.0)
C = np.zeros((len(P), 3), np.float32)
def rgb(*c): return np.array(c, np.float32) / 255
g = who == "glove"
back = ramp(dors, -0.02, 0.06)[:, None]
leather = rgb(74, 64, 55) * (0.80 + 0.28 * n2 + 0.16 * n3)[:, None]
knit = rgb(66, 69, 77) * (0.86 + 0.16 * n3 + 0.10 * np.sin(along * 26))[:, None]
glove = leather * (1 - back) + knit * back
worn = (tipness * (0.45 + 0.7 * n2))[:, None]
glove = glove * (1 - 0.45 * worn) + rgb(126, 111, 94) * 0.45 * worn
seam = np.exp(-((dors - 0.02) / 0.05) ** 2)[:, None]
glove = glove * (1 - 0.62 * seam)
stitch = (np.exp(-((dors - 0.17) / 0.035) ** 2) * (np.mod(along, 0.42) < 0.27))[:, None]
glove = glove * (1 - 0.75 * stitch) + rgb(158, 150, 132) * 0.75 * stitch
def patch(line, inside, dash, tint):
    global glove
    glove = np.where(inside[:, None], glove * np.array(tint, np.float32), glove)
    glove = glove * (1 - 0.6 * np.exp(-(line / 0.075) ** 2))[:, None]
    s_ = (np.exp(-((line - 0.21) / 0.05) ** 2) * (np.mod(dash, 0.42) < 0.27))[:, None]
    glove = glove * (1 - 0.8 * s_) + rgb(150, 140, 120) * 0.8 * s_
tn = T[3] - T[2]; tl = np.linalg.norm(tn); tu = unit(tn); td = unit(NAIL - tu * (NAIL @ tu)); tw = np.cross(tu, td)
rt = P - T[2].astype(np.float32); fa = rt @ tu.astype(np.float32); ang = np.arctan2(rt @ tw.astype(np.float32), rt @ td.astype(np.float32)) * 1.05
near = np.linalg.norm(P - (T[2] + tn * 0.7).astype(np.float32), axis=1) < 2.6
patch(np.where(near, fa - 0.35 * tl, 9.0), near & (fa > 0.35 * tl), ang, (0.62, 0.62, 0.66))
rb = P - T[1].astype(np.float32); ax = unit(T[1] - CMC).astype(np.float32); s0 = rb @ ax; rad0 = np.linalg.norm(rb - s0[:, None] * ax, axis=1)
palm = (dors < 0.05) & (P[:, 1] < 9.2) & (P[:, 1] > 0.2)
c0 = np.array([0.7, 5.0], np.float32); q0 = (P[:, :2] - c0) / np.array([2.7, 3.0], np.float32); r0 = np.sqrt((q0 ** 2).sum(1) + 1e-6)
if side not in "BVKOUN": patch(np.where(palm & (P[:, 2] < -0.2), (1 - r0) * 2.6, 9.0), palm & (P[:, 2] < -0.2) & (r0 < 1), np.arctan2(q0[:, 1], q0[:, 0]) * 2.8, (0.72, 0.70, 0.70))
C[g] = glove[g]
Q = P @ pose["forearm"].astype(np.float32); th = np.arctan2(Q[:, 2], Q[:, 0])
def setc(name, c): C[who == name] = c[who == name]
setc("pad", rgb(48, 48, 52) * (0.9 + 0.2 * n3 - 0.25 * (np.mod(P[:, 1], 0.7) < 0.16))[:, None])
setc("cuff", rgb(62, 64, 71) * (0.78 + 0.22 * np.cos(2 * math.pi * Q[:, 1] / 0.55) + 0.14 * n3)[:, None])
setc("strap", rgb(42, 42, 46) * (0.9 + 0.2 * n3)[:, None])
setc("tab", rgb(104, 101, 94) * (0.8 + 0.3 * n2)[:, None])
weave = 0.05 * np.sin(Q[:, 1] * 22 + th * 60) + 0.05 * np.sin(Q[:, 1] * 22 - th * 60)
sl = rgb(58, 70, 104) * (0.80 + 0.26 * n2 + 0.14 * n3 + weave)[:, None]
hemline = np.exp(-((Q[:, 1] + 5.55) / 0.07) ** 2) * (np.mod(th * 4, 0.5) < 0.32)
sl = sl * (1 - 0.7 * hemline)[:, None] + rgb(150, 150, 150) * (0.7 * hemline)[:, None]
sl = sl * (1 - 0.25 * ramp(Q[:, 1], -7.5, -3.2))[:, None]
setc("sleeve", sl)
grime = ramp(n1, 0.52, 0.86) * (0.35 + 0.65 * n2)
C = C * (1 - 0.5 * grime)[:, None] + rgb(34, 28, 22) * (0.32 * grime)[:, None]
C *= (0.30 + 0.70 * np.clip(a5, 0, 1) ** 1.1)[:, None] * (0.45 + 0.55 * np.clip(a1 * 1.08, 0, 1) ** 1.4)[:, None]
mir = np.array([-1.0, 1, 1]) if side in "LHTCEBVN" else np.ones(3)
WN = (N * mir) @ M.T; WN /= np.linalg.norm(WN, axis=1, keepdims=True)
C *= (0.90 + 0.22 * WN[:, 1] + 0.05 * WN[:, 2])[:, None] * GAIN
full = np.zeros((SIZE * SIZE, 3), np.float32); full[mask] = np.clip(C, 0, 1); full[~mask] = np.median(C, 0)
img = bpy.data.images.new("HandTex", SIZE, SIZE); img.pixels.foreach_set(np.concatenate([full, np.ones((SIZE * SIZE, 1), np.float32)], 1).ravel())
name = {"L": "HandLeft", "R": "HandRight", "S": "HandStamp", "P": "HandPoint", "G": "HandGrab", "H": "HandLid", "T": "HandTray", "F": "HandFist", "D": "HandHold", "C": "HandCradle", "E": "HandTorch", "B": "HandBoard", "V": "HandDevice", "K": "HandGrip", "O": "HandPole", "U": "HandPress", "N": "HandCan"}[side]
img.filepath_raw = os.path.join(OUT, name + ".png"); img.file_format = "PNG"; img.save()
print("tex", round(time.time() - t0, 1), {k: int((who == k).sum()) for k in names})
ob = bpy.data.objects[name]
def flat(nm, image=None, col=None):
    m = bpy.data.materials.new(nm); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.75
    if image:
        n = m.node_tree.nodes.new("ShaderNodeTexImage"); n.image = image; m.node_tree.links.new(n.outputs[0], b.inputs["Base Color"])
    else: b.inputs["Base Color"].default_value = (*col, 1)
    return m
ob.data.materials.clear(); ob.data.materials.append(flat("GloveMat", img))
if side == "R":
    V, F, Cc = pencil_mesh(*pencil)
    me = bpy.data.meshes.new("Pencil"); me.from_pydata((V @ M.T + off).tolist(), [], F); pe = bpy.data.objects.new("Pencil", me); bpy.context.scene.collection.objects.link(pe)
    cs = sorted(set(Cc)); atlas = np.ones((64, 64, 4), np.float32)
    uv = me.uv_layers.new(name="UVMap")
    enc = lambda c: np.where(np.array(c) <= 0.0031308, np.array(c) * 12.92, 1.055 * np.array(c) ** (1 / 2.4) - 0.055)
    for i, c in enumerate(cs): atlas[:, i * 8:(i + 1) * 8, :3] = enc(c)
    pi = bpy.data.images.new("PencilTex", 64, 64); pi.pixels.foreach_set(atlas.ravel()); pi.filepath_raw = os.path.join(OUT, "Pencil.png"); pi.file_format = "PNG"; pi.save()
    for p, c in zip(me.polygons, Cc):
        for l in p.loop_indices: uv.data[l].uv = ((cs.index(c) + 0.5) / 8, 0.5)
    me.materials.append(flat("PencilMat", pi))
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, side + "_tex.blend"))
print("done", side, round(time.time() - t0, 1))
