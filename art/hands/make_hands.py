import bpy, sys, math, os, json
import numpy as np
import openvdb

ARGS = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:]) if "--" in sys.argv else {}
OUT = ARGS.get("out", os.path.dirname(os.path.abspath(__file__)))
VOX = float(ARGS.get("vox", "0.14"))
CM = 21.0

def v(*a): return np.array(a, dtype=np.float64)
def unit(a): return a / np.linalg.norm(a)
def rot(axis, deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a)
    return {"x": np.array([[1,0,0],[0,c,-s],[0,s,c]]), "y": np.array([[c,0,s],[0,1,0],[-s,0,c]]), "z": np.array([[c,-s,0],[s,c,0],[0,0,1]])}[axis]

MCP = {"index": v(-2.75, 8.9, 0.0), "middle": v(-0.85, 9.3, 0.25), "ring": v(1.05, 8.95, 0.1), "pinky": v(2.8, 8.1, -0.35)}
LEN = {"index": (4.5, 2.6, 2.1), "middle": (4.9, 3.0, 2.2), "ring": (4.6, 2.8, 2.2), "pinky": (3.6, 2.0, 1.9)}
RAD = {"index": (1.12, 0.98, 0.92, 0.82), "middle": (1.14, 1.0, 0.94, 0.83), "ring": (1.1, 0.96, 0.9, 0.8), "pinky": (1.0, 0.86, 0.8, 0.72)}
BASE = {"index": v(-1.5, 1.2, 0.05), "middle": v(-0.5, 1.0, 0.2), "ring": v(0.55, 1.0, 0.15), "pinky": v(1.5, 1.2, -0.05)}
CMC = v(-2.1, 2.1, -1.1)
THUMB_LEN = (4.4, 3.3, 2.6)
THUMB_RAD = (1.45, 1.2, 1.08, 0.92)

def chain(name, spread, mcp, pip, dip, drop=None):
    p = MCP[name] + (drop if drop is not None else 0)
    pts = [p]; ang = 0
    for flex, length in zip((mcp, pip, dip), LEN[name]):
        ang += flex
        d = rot("z", -spread) @ v(0, math.cos(math.radians(ang)), -math.sin(math.radians(ang)))
        p = p + d * length
        pts.append(p)
    return pts

def solve(fn, x0, target, weight=0.02, steps=200):
    x0 = np.array(x0, float); x = x0.copy()
    def res(x): return np.concatenate([fn(x)[-1] - target, weight * (x - x0) / 10])
    for _ in range(steps):
        r = res(x); J = np.zeros((len(r), len(x)))
        for i in range(len(x)):
            e = np.zeros(len(x)); e[i] = 0.05
            J[:, i] = (res(x + e) - r) / 0.05
        x = x + np.linalg.solve(J.T @ J + 1e-6 * np.eye(len(x)), -J.T @ r) * 0.7
    return x

def aim(name, target, start=(0, 40, 50)):
    f = lambda x: chain(name, x[0], x[1], x[2], x[2] * 0.55)
    x = solve(f, start, target)
    print("IK", name, np.round(x, 1), "miss", round(float(np.linalg.norm(f(x)[-1] - target)), 2))
    return f(x)

def thumb_chain(x):
    p = CMC; pts = [p]
    for i, length in enumerate(THUMB_LEN):
        az, el = math.radians(x[2 * i]), math.radians(x[2 * i + 1])
        p = p + length * v(math.sin(az) * math.cos(el), math.cos(az) * math.cos(el), math.sin(el))
        pts.append(p)
    return pts

def aim_thumb(target, start):
    x = solve(thumb_chain, start, target, 0.05)
    print("IK thumb", np.round(x, 1), "miss", round(float(np.linalg.norm(thumb_chain(x)[-1] - target)), 2))
    return thumb_chain(x)

def smin(a, b, k):
    h = np.clip(k - np.abs(a - b), 0, None) / k
    return np.minimum(a, b) - h * h * k * 0.25

def smax(a, b, k): return -smin(-a, -b, k)

def cone(P, a, b, r1, r2):
    ba = (b - a); l2 = float(ba @ ba); rr = r1 - r2; a2 = l2 - rr * rr; il2 = 1 / l2
    pa = P - a.astype(np.float32)
    y = pa @ ba.astype(np.float32); z = y - l2
    c = pa * np.float32(l2) - y[:, None] * ba.astype(np.float32)
    x2 = np.einsum("ij,ij->i", c, c)
    y2 = y * y * l2; z2 = z * z * l2
    k = np.sign(rr) * rr * rr * x2
    d = (np.sqrt(x2 * a2 * il2) + y * rr) * il2 - r1
    m1 = np.sign(z) * a2 * z2 > k
    m2 = np.sign(y) * a2 * y2 < k
    d = np.where(m2, np.sqrt(x2 + y2) * il2 - r1, d)
    d = np.where(m1, np.sqrt(x2 + z2) * il2 - r2, d)
    return d

def tube(Q, y0, y1, r0, r1, flat, round_=0.15):
    t = np.clip((Q[:, 1] - y0) / (y1 - y0), 0, 1)
    r = r0 + (r1 - r0) * t
    rad = np.sqrt(Q[:, 0] ** 2 + (Q[:, 2] / flat) ** 2)
    side = (rad - r) * (0.5 + 0.5 * flat)
    cap = np.abs(Q[:, 1] - (y0 + y1) / 2) - abs(y1 - y0) / 2
    a = np.clip(np.stack([side + round_, cap + round_], 1), 0, None)
    return np.minimum(np.maximum(side, cap) + round_, 0) + np.sqrt((a * a).sum(1)) - round_

def field(P, pose):
    parts = {}
    wr = pose.get("wr", 1.0)
    fingers = None
    for name, pts in pose["fingers"].items():
        r = RAD[name]
        f = cone(P, pts[0], pts[1], r[0], r[1])
        f = smin(f, cone(P, pts[1], pts[2], r[1] * 1.03, r[2]), 0.25)
        f = smin(f, cone(P, pts[2], pts[3], r[2] * 1.02, r[3]), 0.2)
        for j in (1, 2):
            t = unit(unit(pts[j + 1] - pts[j]) + unit(pts[j] - pts[j - 1]))
            q = P - pts[j].astype(np.float32)
            s = q @ t.astype(np.float32)
            near = np.exp(-(s / 0.75) ** 2) * (np.einsum("ij,ij->i", q, q) < 6.0)
            f = f - wr * 0.055 * np.cos(2 * math.pi * s / 0.62) * near + 0.02 * near
        fingers = f if fingers is None else smin(fingers, f, 0.12)
    palm = None
    for name in MCP:
        m = cone(P, BASE[name], pose["fingers"][name][0], 1.35, 1.24)
        palm = m if palm is None else smin(palm, m, 0.9)
    palm = smin(palm, cone(P, v(1.9, 1.9, -0.7), v(2.5, 6.0, -0.75), 1.25, 1.05), 1.0)
    T = pose["thumb"]
    palm = smin(palm, cone(P, v(-1.3, 1.5, -0.6), T[1], 1.45, THUMB_RAD[1]), 1.1)
    palm = smin(palm, cone(P, T[0] * 0.3 + T[1] * 0.7 + v(0.5, 0.4, 0.4), BASE["index"] * 0.35 + pose["fingers"]["index"][0] * 0.65 + v(0, 0, -0.35), 0.75, 0.9), 1.5)
    thumb = smin(cone(P, T[1], T[2], THUMB_RAD[1], THUMB_RAD[2]), cone(P, T[2], T[3], THUMB_RAD[2] * 1.04, THUMB_RAD[3]), 0.25)
    for j in (1, 2):
        t = unit(unit(T[j + 1] - T[j]) + unit(T[j] - T[j - 1]))
        q = P - T[j].astype(np.float32); s = q @ t.astype(np.float32)
        near = np.exp(-(s / 0.85) ** 2) * (np.einsum("ij,ij->i", q, q) < 7.0)
        thumb = thumb - wr * 0.06 * np.cos(2 * math.pi * s / 0.7) * near + 0.02 * near
    hand = smin(palm, fingers, 0.55)
    if "carve" in pose:
        b, n, e, inward = (a.astype(np.float32) for a in pose["carve"])
        hand = smax(hand, np.minimum((P - b) @ n, (P - e) @ inward), 0.7)
    hand = smin(hand, thumb, 0.7)
    Q = P @ pose["forearm"].astype(np.float32)
    hand = smin(hand, tube(Q, -2.5, 1.6, 2.35, 2.5, 0.78, 0.6), 1.1)
    parts["glove"] = hand
    knuckles = cone(P, pose["fingers"]["index"][0] + v(0.1, -0.35, 0.55), pose["fingers"]["pinky"][0] + v(-0.1, -0.1, 0.55), 1.05, 0.95)
    for a, b in (("index", "middle"), ("middle", "ring"), ("ring", "pinky")):
        knuckles = smin(knuckles, cone(P, pose["fingers"][a][0] + v(0, -0.3, 0.45), pose["fingers"][b][0] + v(0, -0.3, 0.45), 1.05, 1.05), 0.3)
    parts["pad"] = smax(hand - 0.17, np.maximum(knuckles, -(P[:, 2] + 0.1)), 0.12)
    parts["cuff"] = tube(Q, -4.6, -0.2, 2.95, 2.72, 0.8, 0.25) - wr * 0.05 * np.cos(2 * math.pi * Q[:, 1] / 0.55) * (Q[:, 1] < -2.4)
    strap = tube(Q, -2.15, -0.65, 3.08, 2.98, 0.81, 0.14)
    parts["strap"] = strap
    tab = np.maximum(tube(Q, -2.3, -0.5, 3.24, 3.14, 0.82, 0.14), np.maximum(np.abs(Q[:, 0] - 0.6) - 1.5, -Q[:, 2]))
    parts["tab"] = tab
    th = np.arctan2(Q[:, 2], Q[:, 0])
    y = Q[:, 1]
    fold = 0.16 * np.sin(y * 1.15 + 1.4 * np.sin(2 * th + 0.6)) + 0.12 * np.sin(y * 0.62 - 1.9 * np.sin(th + 1.1) + 2.0)
    fade = np.clip((-y - 6.2) / 2.0, 0, 1)
    sleeve = tube(Q, -max(34, pose.get("cut", 24) + 1), -3.4, 5.5, 3.75, 0.86, 0.3) - fold * fade
    hem = tube(Q, -6.0, -3.2, 4.12, 3.95, 0.87, 0.25)
    sleeve = np.minimum(sleeve, hem)
    inner = tube(Q, -4.6, -1.0, 3.45, 3.45, 0.86, 0.1)
    parts["sleeve"] = smax(sleeve, -inner, 0.1)
    return parts

def build(pose, vox):
    pts = np.array([p for f in pose["fingers"].values() for p in f] + pose["thumb"] + [v(-4, 0, -3), v(4, 0, 3)] + [pose["forearm"] @ v(x, -float(pose.get("cut", 24)), z) for x in (-5.5, 5.5) for z in (-5, 5)])
    lo = pts.min(0) - 2.2; hi = pts.max(0) + 2.2
    n = np.ceil((hi - lo) / vox).astype(int)
    axes = [np.float32(lo[i]) + np.arange(n[i], dtype=np.float32) * np.float32(vox) for i in range(3)]
    n = (np.ceil(n / 8) * 8).astype(int); axes = [np.float32(lo[i]) + np.arange(n[i], dtype=np.float32) * np.float32(vox) for i in range(3)]
    def value(P):
        d = None
        for a in field(P, pose).values(): d = a if d is None else np.minimum(d, a)
        Q = P @ pose["forearm"].astype(np.float32)
        return np.maximum(d, -Q[:, 1] - float(pose.get("cut", 24)))
    m = n // 8; mid = [a.reshape(-1, 8).mean(1) for a in axes]
    far = value(np.stack([g.ravel() for g in np.meshgrid(*mid, indexing="ij")], 1).astype(np.float32))
    near = np.flatnonzero(np.abs(far) < 4 * vox * 1.7321 * 1.4 + 0.3)
    B = np.repeat(np.clip(far, -3, 3).astype(np.float32)[:, None], 512, 1)
    cell = np.stack([g.ravel() for g in np.meshgrid(*[np.arange(8)] * 3, indexing="ij")], 1)
    for i in range(0, len(near), 1500):
        k = near[i:i + 1500]; at = (np.stack(np.unravel_index(k, m), 1)[:, None] * 8 + cell[None]).reshape(-1, 3)
        B[k] = value(np.stack([axes[q][at[:, q]] for q in range(3)], 1)).reshape(-1, 512)
    G = B.reshape(*m, 8, 8, 8).transpose(0, 3, 1, 4, 2, 5).reshape(n)
    grid = openvdb.FloatGrid(); grid.background = 3.0
    grid.copyFromArray(np.clip(G, -3, 3))
    P, tris, quads = grid.convertToPolygons(0.0, 0.0)
    P = P * vox + lo
    faces = np.concatenate([quads[:, [0, 1, 2]], quads[:, [0, 2, 3]]]) if len(quads) else tris
    return P, quads, tris

COLORS = {"glove": (0.030, 0.031, 0.034), "pad": (0.014, 0.014, 0.016), "cuff": (0.020, 0.021, 0.024), "strap": (0.011, 0.011, 0.013), "tab": (0.055, 0.055, 0.058), "sleeve": (0.040, 0.055, 0.105)}

def paint(P, pose):
    parts = field(P.astype(np.float32), pose)
    names = list(parts); stack = np.stack([parts[n] for n in names], 1)
    who = stack.argmin(1)
    return np.array([COLORS[n] for n in names])[who], who, names

def to_mesh(name, P, quads, tris, col=None):
    me = bpy.data.meshes.new(name)
    me.from_pydata(P.tolist(), [], [tuple(int(i) for i in q) for q in quads] + [tuple(int(i) for i in t) for t in tris])
    if col is not None:
        at = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
        at.data.foreach_set("color", np.concatenate([col, np.ones((len(col), 1))], 1).astype(np.float32).ravel())
    me.polygons.foreach_set("use_smooth", np.ones(len(me.polygons), bool))
    me.update()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob

def left_pose():
    flex = float(ARGS.get("flex", "14"))
    fingers = {
        "index": chain("index", -7, flex - 1, 7, 5),
        "middle": chain("middle", -1, flex, 7, 5),
        "ring": chain("ring", 4, flex, 7, 5),
        "pinky": chain("pinky", 9, flex - 1, 7, 5),
    }
    d = rot("x", -(flex + 7)) @ v(0, 1, 0)
    n = rot("x", -(flex + 7)) @ v(0, 0, -1)
    mid = (fingers["index"][2] + fingers["middle"][2]) / 2
    return fingers, d, n, mid

def board_basis():
    X = v(0.999780655, 0.0206242576, -0.00363661302)
    Y = v(-0.0209424198, 0.984591722, -0.173610091)
    Z = np.cross(X, Y)
    return np.stack([X, Y, Z], 1)

def make_left():
    fingers, d, n, mid = left_pose()
    back = mid + n * 0.98
    t = 1.0
    phi = float(ARGS.get("phi", "36"))
    edge = float(ARGS.get("edge", "1.0"))
    side = np.cross(d, n)
    target = fingers["index"][0] * 0.5 + fingers["middle"][0] * 0.5
    along = lambda p: (p - back) @ d
    front = lambda p: (p - back) @ n
    tipd = along(target) + float(ARGS.get("reach", "5.4"))
    thumb_side = v(-1, 0, 0)
    tip = back + d * tipd + thumb_side * float(ARGS.get("tside", "1.0")) + n * (t + 0.92)
    T = aim_thumb(tip, [-38, -38, -16, -22, 4, -6])
    pose = {"fingers": fingers, "thumb": T, "forearm": rot("z", float(ARGS.get("ldev", "8"))) @ rot("x", float(ARGS.get("lflex", "-14"))), "cut": 21}
    B = board_basis()
    c, s = math.cos(math.radians(phi)), math.sin(math.radians(phi))
    dw = B @ v(c, s, 0); uw = B @ v(-s, c, 0); nw = B @ v(0, 0, 1)
    H = np.stack([-thumb_side * -1, d, n], 1)
    M = np.stack([uw, dw, nw], 1) @ np.stack([v(1, 0, 0), d * v(-1, 1, 1), n * v(-1, 1, 1)], 1).T
    pose["carve"] = (back - n * 0.05, n, back + d * (along(target) + edge), c * d - s * thumb_side)
    anchor_hand = (back + d * (along(target) + edge)) * v(-1, 1, 1)
    y = float(ARGS.get("ly", "-0.24"))
    anchor_world = v(0.0001, -0.0503, -1.0297) + B @ v(-0.79, y + 0.05, -0.025)
    M = M / CM
    off = anchor_world - M @ anchor_hand
    return pose, M, off

def make_right():
    tipdir = unit(v(float(ARGS.get("px", "0.27")), 0.40, -0.92))
    grip = v(-2.35, 10.9, -6.6)
    r = 0.42
    out = v(-1, 0, 0) - tipdir * (v(-1, 0, 0) @ tipdir); out = unit(out)
    up = unit(np.cross(tipdir, out)); up = up if up[1] > 0 else -up
    fingers = {
        "index": aim("index", grip + up * (r + 0.80) - out * 0.15 + tipdir * 0.5, (0, 45, 45)),
        "middle": aim("middle", grip - out * (r + 0.72) - up * 0.55 + tipdir * 0.5, (-4, 50, 60)),
        "ring": chain("ring", -2, 58, 74, 38),
        "pinky": chain("pinky", 0, 60, 72, 38),
    }
    T = aim_thumb(grip + out * (r + 0.80) - up * 0.45 - tipdir * 0.5, [-28, -32, -8, -38, 14, -36])
    pose = {"fingers": fingers, "thumb": T, "forearm": rot("z", float(ARGS.get("rdev", "-6"))) @ rot("x", float(ARGS.get("rflex", "18"))), "cut": 21}
    pencil = (grip + tipdir * 3.6, grip - tipdir * 11.0, r)
    vec = lambda k, d: np.array([float(x) for x in ARGS.get(k, d).split(",")])
    Yh = unit(vec("yh", "-0.02,0.94,-0.2")); Zh = -vec("pn", "-0.61,0.13,-0.75"); Zh = unit(Zh - Yh * (Zh @ Yh))
    R = np.stack([np.cross(Yh, Zh), Yh, Zh], 1)
    M = R / CM
    tip_world = v(float(ARGS.get("tx", "0.62")), float(ARGS.get("ty", "-0.36")), float(ARGS.get("tz", "-0.95")))
    off = tip_world - M @ pencil[0]
    return pose, M, off, pencil

def pencil_mesh(a, b, r):
    axis = unit(b - a); L = np.linalg.norm(b - a)
    u = unit(np.cross(axis, v(0.3, 0.8, 0.1))); w = np.cross(axis, u)
    rings = [(0.0, 0.05), (0.55, 0.13), (1.9, r * 0.92), (2.0, r), (L - 2.3, r), (L - 2.3, r * 1.07), (L - 1.1, r * 1.07), (L - 1.1, r * 0.98), (L - 0.15, r * 0.95), (L, r * 0.7)]
    cols = [(0.012, 0.012, 0.014), (0.55, 0.33, 0.15), (0.55, 0.33, 0.15), (0.60, 0.27, 0.035), (0.60, 0.27, 0.035), (0.32, 0.32, 0.33), (0.32, 0.32, 0.33), (0.42, 0.11, 0.11), (0.42, 0.11, 0.11), (0.42, 0.11, 0.11)]
    V, F, C = [], [], []
    for k in range(len(rings) - 1):
        (s0, r0), (s1, r1) = rings[k], rings[k + 1]
        base = len(V)
        for s, rr in ((s0, r0), (s1, r1)):
            for i in range(6):
                g = math.radians(60 * i); V.append(a + axis * s + (u * math.cos(g) + w * math.sin(g)) * rr)
        c = cols[k] if k else cols[0]
        C += [c] * 6
        for i in range(6):
            j = (i + 1) % 6
            F.append((base + i, base + j, base + 6 + j, base + 6 + i))
    base = len(V)
    F.append(tuple(range(base - 1, base - 7, -1))[::-1]); C.append(cols[-1])
    F.append(tuple(range(5, -1, -1))); C.append(cols[0])
    return np.array(V), F, C

STAMP = {"y": 7.75, "z": -2.75, "top": -5.2, "tip": 6.3}

def make_stamp():
    a = lambda k, d: float(ARGS.get(k, d))
    m, p, d = a("smcp", "60"), a("spip", "98"), a("sdip", "52")
    fingers = {
        "index": chain("index", -1, m - 4, p - 2, d),
        "middle": chain("middle", 0, m, p, d),
        "ring": chain("ring", 1, m + 3, p + 1, d),
        "pinky": chain("pinky", 2, m + 6, p + 2, d - 4),
    }
    T = aim_thumb(v(a("thx", "-5.9"), a("thy", "8.7"), a("thz", "-3.6")), [-34, -4, -14, -16, 22, -28])
    pose = {"fingers": fingers, "thumb": T, "forearm": rot("z", a("sdev", "10")) @ rot("x", a("sflex", "-6")), "cut": 21}
    n = board_basis()[:, 2]
    Xw = -n
    Yw = v(*[float(q) for q in ARGS.get("sy", "-0.55,0.83,0").split(",")]); Yw = unit(Yw - Xw * (Yw @ Xw))
    M = np.stack([Xw, Yw, np.cross(Xw, Yw)], 1) / CM * a("ss", "0.82")
    tip = v(STAMP["tip"], STAMP["y"], STAMP["z"])
    at = v(0, -0.04, -0.997) + board_basis() @ v(a("px_", "0.498"), a("py_", "-0.074"), 0)
    return pose, M, at - M @ tip


def case_basis():
    t = math.radians(float(ARGS.get("tilt", "-22")))
    return np.stack([v(1, 0, 0), v(0, math.cos(t), math.sin(t)), v(0, -math.sin(t), math.cos(t))], 1)

CASE = v(0.0, -0.02, -1.04)

def reach_frame():
    vec = lambda k, d: np.array([float(x) for x in ARGS.get(k, d).split(",")])
    Yh = unit(vec("ry", "-0.34,0.80,-0.50")); Zh = vec("rz", "-0.10,0.42,0.90"); Zh = unit(Zh - Yh * (Zh @ Yh))
    return np.stack([np.cross(Yh, Zh), Yh, Zh], 1) / CM * float(ARGS.get("rs", "0.66"))

def make_point():
    a = lambda k, d: float(ARGS.get(k, d))
    fingers = {
        "index": chain("index", a("ispr", "-3"), a("imcp", "13"), a("ipip", "12"), a("idip", "8")),
        "middle": chain("middle", 1, 58, 88, 50),
        "ring": chain("ring", 2, 62, 90, 50),
        "pinky": chain("pinky", 3, 60, 86, 46),
    }
    T = aim_thumb(v(a("thx", "-2.5"), a("thy", "10.3"), a("thz", "-4.9")), [-30, -24, 0, -34, 22, -22])
    pose = {"fingers": fingers, "thumb": T, "forearm": rot("z", a("pdev", "-10")) @ rot("x", a("pflex", "10")), "cut": 33}
    M = reach_frame()
    tip = fingers["index"][3] + v(0, 0.5, -0.7)
    at = CASE + case_basis() @ v(a("atx", "0.33"), a("aty", "0.06"), 0.03)
    return pose, M, at - M @ tip, tip

def make_grab():
    a = lambda k, d: float(ARGS.get(k, d))
    fingers = {
        "index": chain("index", -3, a("gi", "38"), 52, 34),
        "middle": chain("middle", 0, a("gm", "42"), 56, 36),
        "ring": chain("ring", 3, a("gr", "46"), 58, 36),
        "pinky": chain("pinky", 6, a("gp", "46"), 56, 34),
    }
    T = aim_thumb(v(a("gtx", "-3.4"), a("gty", "9.6"), a("gtz", "-6.6")), [-34, -30, -8, -40, 14, -40])
    pose = {"fingers": fingers, "thumb": T, "forearm": rot("z", a("pdev", "-10")) @ rot("x", a("pflex", "10")), "cut": 33}
    M = reach_frame()
    _, _, off, _ = make_point()
    return pose, M, off, v(a("gx", "-1.6"), a("gy", "12.6"), a("gz", "-5.6"))


def lid_basis():
    t = math.radians(12)
    return np.stack([v(1, 0, 0), v(0, math.cos(t), math.sin(t)), v(0, -math.sin(t), math.cos(t))], 1)

def forearm_to(M, world):
    f = unit(unit(M.T @ unit(world)) * v(-1, 1, 1)); x = unit(v(1, 0, 0) - f * f[0])
    return np.stack([x, f, np.cross(x, f)], 1)

def make_lid():
    a = lambda k, d: float(ARGS.get(k, d))
    fl = a("lfl", "16")
    fingers = {
        "index": chain("index", -5, fl - 1, 9, 6),
        "middle": chain("middle", -1, fl, 9, 6),
        "ring": chain("ring", 3, fl, 9, 6),
        "pinky": chain("pinky", 8, fl - 1, 9, 6),
    }
    d = rot("x", -(fl + 8)) @ v(0, 1, 0); n = rot("x", -(fl + 8)) @ v(0, 0, -1)
    back = (fingers["index"][2] + fingers["middle"][2]) / 2 + n * 1.25
    base = ((fingers["index"][0] + fingers["middle"][0]) / 2 - back) @ d
    T = aim_thumb(back + d * (base + a("lreach", "4.3")) + v(-1, 0, 0) * a("lside", "-1.5") + n * 1.65, [-38, -38, -16, -22, 4, -6])
    phi = math.radians(a("lphi", "36")); c, s = math.cos(phi), math.sin(phi)
    B = lid_basis()
    M = np.stack([B @ v(-s, c, 0), B @ v(c, s, 0), B[:, 2]], 1) @ np.stack([v(1, 0, 0), d * v(-1, 1, 1), n * v(-1, 1, 1)], 1).T
    edge = back + d * (base + a("ledge", "-1.0"))
    pose = {"fingers": fingers, "thumb": T, "forearm": forearm_to(M, v(0.42, 0.86, -0.28)), "cut": 23, "carve": (back - n * 0.05, n, edge, c * d + s * v(1, 0, 0))}
    M = M / CM
    hinge = v(0, -0.17 + 0.255 * math.sin(math.radians(26)), -1.16 - 0.255 * math.cos(math.radians(26)))
    return pose, M, hinge + B @ v(-0.80, a("lh", "0.185"), -0.03) - M @ (edge * v(-1, 1, 1))

def arm_hand(f):
    f = unit(f); x = unit(v(1, 0, 0) - f * f[0]); return np.stack([x, f, np.cross(x, f)], 1)

def clamp_fingers(fl, pip):
    fingers = {n: chain(n, s, fl - k, pip, 8) for n, s, k in (("index", -5, 1), ("middle", -1, 0), ("ring", 3, 0), ("pinky", 8, 1))}
    d = rot("x", -(fl + 8)) @ v(0, 1, 0); n = rot("x", -(fl + 8)) @ v(0, 0, -1)
    back = (fingers["index"][2] + fingers["middle"][2]) / 2 + n * 1.2
    return fingers, d, n, back, ((fingers["index"][0] + fingers["middle"][0]) / 2 - back) @ d

def make_tray():
    a = lambda k, d: float(ARGS.get(k, d)); fingers, d, n, back, base = clamp_fingers(a("tfl", "14"), 12); mr = v(-1, 1, 1)
    T = aim_thumb(back + d * (base + a("treach", "2.8")) + v(-1, 0, 0) * 0.4 + n * 7.3, [-38, -38, -16, -22, 4, -6])
    t = math.radians(24); C = np.array([[1, 0, 0], [0, math.cos(t), -math.sin(t)], [0, math.sin(t), math.cos(t)]])
    B = C @ np.stack([v(1, 0, 0), v(0, 0, -1), v(0, 1, 0)], 1); p = math.radians(a("tphi", "62")); c, s = math.cos(p), math.sin(p)
    M = np.stack([B @ v(-s, c, 0), B @ v(c, s, 0), B[:, 2]], 1) @ np.stack([v(1, 0, 0), d * mr, n * mr], 1).T
    edge = back + d * (base - 1.0)
    pose = {"fingers": fingers, "thumb": T, "forearm": forearm_to(M, v(0.12, 0.80, -0.58)), "cut": 27, "carve": (back - n * 0.05, n, edge, c * d + s * v(1, 0, 0))}
    M = M / CM * a("ts", "0.82"); return pose, M, v(0, -0.10, -1.17) + C @ v(-0.885, -0.27, a("tz", "0.10")) - M @ (edge * mr)

def wrap(name, c, R, spread, tip=0.0, ms=range(30, 91, 4), ps=range(40, 111, 5)):
    best = None; r = RAD[name]; o = v(0, c[0], c[1]); flat = v(0, 1, 1)
    for m in ms:
        for p in ps:
            for d in range(20, 81, 6):
                q = chain(name, spread, m, p, d); e = 0
                for k in range(3):
                    A, B = q[k] * flat, q[k + 1] * flat; t = np.clip(((o - A) @ (B - A)) / ((B - A) @ (B - A)), 0, 1)
                    g = np.linalg.norm(o - A - t * (B - A)) - R - (r[k] + r[k + 1]) / 2; e += (g * (6 if g < 0 else 1)) ** 2
                if tip: e += tip * (np.linalg.norm(o - q[3] * flat) - R - r[3]) ** 2
                if best is None or e < best[0]: best = (e, q)
    return best[1]

FIST = (7.5, -3.0)

def make_fist():
    fingers = {n: wrap(n, (FIST[0] + dy, FIST[1] + dz), 1.5, s) for n, s, dy, dz in (("index", -2, 1.15, 0), ("middle", 0, 0.4, 0), ("ring", 1, -0.4, 0), ("pinky", 3, -1.25, -0.05))}
    T = aim_thumb(v(-3.9, 9.4, -5.8), [-34, -30, -8, -40, 14, -40]); M = np.eye(3) / CM
    vec = np.array([float(x) for x in ARGS.get("fa", "-0.50,0.86,-0.06").split(",")])
    return {"fingers": fingers, "thumb": T, "forearm": arm_hand(vec), "cut": 33}, M, -(M @ v(0, *FIST))

def make_hold():
    fingers, d, n, back, base = clamp_fingers(22, 14)
    T = aim_thumb(back + d * (base + 1.6) + v(-1, 0, 0) * -0.4 + n * 4.25, [-38, -38, -16, -22, 4, -6]); p = math.radians(30); c, s = math.cos(p), math.sin(p)
    M = np.stack([v(s, c, 0), v(-c, s, 0), v(0, 0, 1)], 1) @ np.stack([v(-1, 0, 0), d, n], 1).T; edge = back + d * (base - 1.0)
    vec = np.array([float(x) for x in ARGS.get("da", "-0.58,0.74,-0.34").split(",")])
    pose = {"fingers": fingers, "thumb": T, "forearm": arm_hand(M.T @ vec), "cut": 33, "carve": (back - n * 0.05, n, edge, c * d + s * v(1, 0, 0))}
    M = M / CM; return pose, M, -(M @ edge)

def make_cradle():
    cy, cz, R = 7.4, -4.1, 2.6
    fingers = {n: wrap(n, (cy + dy, cz), R, s) for n, s, dy in (("index", -3, -0.1), ("middle", 0, 0.02), ("ring", 2, -0.02), ("pinky", 5, -0.1))}
    T = aim_thumb(v(-4.2, 7.6, -6.9), [-50, -40, -12, -50, 30, -30]); rad = math.radians
    a, b = v(0.055, 0.102, 0), v(-0.135, 0.197, 0); X = unit(b - a); up = np.cross(v(0, 0, 1), -X); lean, skew = rad(38), rad(12)
    Y = -v(0, 0, 1) * math.cos(lean) + up * math.sin(lean); X, Y = X * math.cos(skew) + Y * math.sin(skew), Y * math.cos(skew) - X * math.sin(skew)
    M = np.stack([X, Y, np.cross(X, Y)], 1) / CM
    pose = {"fingers": fingers, "thumb": T, "forearm": arm_hand(v(0.053, 0.995, 0.087)), "cut": 46}
    return pose, M, -(M @ v(0, cy, cz))

def make_torch():
    cy, cz = 6.2, -3.25; rad = math.radians; tilt, roll = rad(18), rad(74); ct, st = math.cos(tilt), math.sin(tilt)
    fingers = {n: wrap(n, (cy - MCP[n][0] * math.tan(tilt), cz), 1.75, s, 1.5, range(40, 105, 4), range(30, 111, 5)) for n, s in (("index", -2), ("middle", 0), ("ring", 1), ("pinky", 3))}
    T = [CMC]
    for q, l in zip((v(-5.2, 5.3, -2.2), v(-5.7, 8.6, -3.0), v(-5.1, 9.4, -5.4)), THUMB_LEN): T.append(T[-1] + unit(q - T[-1]) * l)
    X = v(-1, 0, 0); Y = v(0, 0, 1) * math.cos(roll) + v(0, 1, 0) * math.sin(roll); u, w = v(ct, st, 0), v(-st, ct, 0)
    M = np.stack([X, Y, np.cross(X, Y)], 1) @ np.stack([u, w, np.cross(u, w)], 1).T / CM
    return {"fingers": fingers, "thumb": T, "forearm": arm_hand(v(0.263, 0.961, -0.079)), "cut": 46}, M, -(M @ v(0, cy, cz))


def press(t, phi, edge, fl=16.0, pip=9.0):
    fingers, d, n, back, base = clamp_fingers(fl, pip); c, s = math.cos(phi), math.sin(phi); E = back + d * (base + edge)
    right, up = c * d + s * v(1, 0, 0), s * d - c * v(1, 0, 0)
    at = lambda r, u, h: E + r * right + u * up + h * n
    seen = lambda p: np.array([(p - E) @ right, (p - E) @ up, (p - E) @ n])
    return fingers, d, n, E, right, up, at, seen

def lay_thumb(at, seen, p1, ang, lift, bend=0.0):
    q = [CMC, at(*p1)]; a = math.radians(ang); b = math.radians(ang + bend)
    q[1] = q[0] + unit(q[1] - q[0]) * THUMB_LEN[0]; k = seen(q[1])
    for l, g, h in ((THUMB_LEN[1], a, lift[0]), (THUMB_LEN[2], b, lift[1])):
        dh = h - k[2]; f = math.sqrt(max(l * l - dh * dh, .01)); k = k + np.array([math.cos(g) * f, math.sin(g) * f, dh]); q.append(at(*k))
    print("thumb seen", [seen(x).round(2).tolist() for x in q]); return q

def make_board():
    a = lambda k, d: float(ARGS.get(k, d)); t = 1.05; phi = math.radians(a("bphi", "34")); fingers, d, n, E, right, up, at, seen = press(t, phi, a("bedge", "1.4"), a("bfl", "16"))
    T = lay_thumb(at, seen, (a("b1r", "0.8"), a("b1u", "1.6"), a("b1h", "1.6")), a("bang", "44"), (t + 1.25, t + 0.95), a("bbend", "0"))
    B = board_basis(); mr = v(-1, 1, 1); M = np.stack([B @ v(1, 0, 0), B @ v(0, 1, 0), B @ v(0, 0, 1)], 1) @ np.stack([right * mr, up * mr, n * mr], 1).T
    pose = {"fingers": fingers, "thumb": T, "forearm": forearm_to(M, -v(*[float(q) for q in ARGS.get("barm", "-0.6,-0.75,0.28").split(",")])), "cut": 34, "carve": (E - n * 0.05, n, E, right), "nail": n - v(.35, 0, 0)}
    M = M / CM; return pose, M, v(.0001, -.0503, -1.0297) + B @ v(-.79, a("bh", "-0.26"), -.025) - M @ (E * mr)

DEV = np.array([[0.997348905, -0.0208480265, 0.0697170645], [0.0109929759, 0.990250945, 0.138860479], [-0.0719323605, -0.137725964, 0.987854898]])

def make_device():
    a = lambda k, d: float(ARGS.get(k, d)); t = a("vt", "3.0"); phi = math.radians(a("vphi", "44")); fingers, d, n, E, right, up, at, seen = press(t, phi, a("vedge", "-0.6"), a("vfl", "8"), 12)
    T = lay_thumb(at, seen, (a("v1r", "0.6"), a("v1u", "1.4"), a("v1h", "4.0")), a("vang", "50"), (t + 1.35, t + 1.0), a("vbend", "0"))
    B = DEV; mr = v(-1, 1, 1); M = np.stack([B[:, 0], B[:, 1], B[:, 2]], 1) @ np.stack([right * mr, up * mr, n * mr], 1).T
    pose = {"fingers": fingers, "thumb": T, "forearm": forearm_to(M, -v(*[float(q) for q in ARGS.get("varm", "-0.52,-0.80,0.28").split(",")])), "cut": 40, "carve": (E - n * 0.05, n, E, right), "nail": n - v(.35, 0, 0)}
    M = M / CM * a("vs", "1.45"); return pose, M, v(-.0067, .107, -1.0) + B @ v(a("vx", "-.65"), a("vy", "-.55"), -.03) - M @ ((E + n * t) * mr)

def make_grip():
    a = lambda k, d: float(ARGS.get(k, d)); phi = math.radians(a("gphi", "24")); de = math.radians(a("gde", "4")); c, s = math.cos(phi), math.sin(phi); W, t = 7.8, a("gt", "2.6")
    d, n, x = v(0, math.cos(de), -math.sin(de)), v(0, -math.sin(de), -math.cos(de)), v(1, 0, 0)
    fingers = {k: chain(k, sp, a("g1", "16") + e, a("g2", "70"), a("g3", "54")) for k, sp, e in (("index", 1, 0), ("middle", 1, 0), ("ring", 2, 0), ("pinky", 4, 6))}
    right, up = -c * d - s * x, s * d - c * x
    E = fingers["middle"][1] + right * a("gin", "0.75") + n * a("gback", "0.7") - up * a("gup", "1.2")
    at = lambda r, u, h: E + r * right + u * up + h * n; seen = lambda p: np.array([(p - E) @ right, (p - E) @ up, (p - E) @ n])
    print("fingers seen", {k: [seen(q).round(1).tolist() for q in p] for k, p in fingers.items()})
    q = [CMC]; k = seen(CMC)
    for l, g, h in ((THUMB_LEN[0], a("ta", "63"), a("ha", "3.1")), (THUMB_LEN[1], a("tb", "73"), t + a("hb", "1.1")), (THUMB_LEN[2], a("tc", "75"), t + a("hc", "1.0"))):
        w = math.radians(g); dh = h - k[2]; f = math.sqrt(max(l * l - dh * dh, .01)); k = k + np.array([-math.cos(w) * f, math.sin(w) * f, dh]); q.append(at(*k))
    print("thumb seen", [seen(p).round(2).tolist() for p in q])
    M = np.stack([v(1, 0, 0), v(0, 1, 0), v(0, 0, 1)], 1) @ np.stack([right, up, n], 1).T
    arm = unit(v(*[float(z) for z in ARGS.get("garm", "0.66,-0.66,0.36").split(",")])); Q = HELD[1]; vec = -(M.T @ (Q.T @ arm))
    pose = {"fingers": fingers, "thumb": q, "forearm": arm_hand(vec), "cut": 36, "nail": n - v(.5, 0, 0)}
    print("wrist bend", round(math.degrees(math.acos(unit(vec)[1])), 1))
    M = M / CM * a("gs", "1.0"); return pose, M, v(-.100 * 1.85, a("gy", ".065") * 1.85 - .2775, -.030 * 1.85) - M @ E

HELD = (v(1.05, -1.12, -2.2), np.array([[0.934544921, 0.098224625, -0.342020124], [-0.0191346332, 0.973629296, 0.227332219], [0.355330408, -0.205907747, 0.911779702]]))

BROOM = {"top": v(.42, -.56, -2.25), "d": unit(v(.10, -.86, -.50)), "low": 1.2, "high": .30, "elbow": (v(1.02, -1.75, -.55), v(-.62, -1.65, -.5))}
POLE = (7.3, -3.0)

def make_pole():
    a = lambda k, d: float(ARGS.get(k, d)); cy, cz = POLE; tl = math.tan(math.radians(a("plean", "8")))
    fingers = {k: wrap(k, (cy - MCP[k][0] * tl, cz), a("pr", "1.45"), sp, a("ptip", "1.0"), range(40, 101, 4), range(40, 111, 5)) for k, sp in (("index", -1), ("middle", 0), ("ring", 1), ("pinky", 3))}
    q = [CMC]; tgt = [(a("p1x", "-4.4"), a("p1y", "5.0"), a("p1z", "-3.6")), (a("p2x", "-4.2"), a("p2y", "7.4"), a("p2z", "-5.6")), (a("p3x", "-2.2"), a("p3y", "8.6"), a("p3z", "-6.6"))]
    for l, g in zip(THUMB_LEN, tgt): q.append(q[-1] + unit(v(*g) - q[-1]) * l)
    print("thumb", [p.round(1).tolist() for p in q])
    ext = math.radians(a("pext", "14")); return {"fingers": fingers, "thumb": q, "forearm": arm_hand(v(0, math.cos(ext), -math.sin(ext))), "cut": 60, "nail": unit((q[2] + q[3]) / 2 - v(q[3][0], *POLE))}, ext, v(math.cos(math.atan(tl)), -math.sin(math.atan(tl)), 0)

def on_pole(where, elbow, thumb_up, mirror):
    pose, ext, ax = make_pole(); mr = v(-1, 1, 1) if mirror else v(1, 1, 1); c0 = v(0, *POLE)
    axis = BROOM["d"]; to = unit(elbow - where); to = unit(to - axis * (to @ axis))
    h = [ax * mr, unit(-pose["forearm"][:, 1] - ax * (-pose["forearm"][:, 1] @ ax)) * mr]; w = [axis, to]
    H = np.stack([h[0], h[1], np.cross(h[0], h[1])], 1); W = np.stack([w[0], w[1], np.cross(w[0], w[1])], 1); M = W @ H.T / CM
    return pose, M, where - M @ (c0 * mr)

def make_low(): return on_pole(BROOM["top"] + BROOM["d"] * BROOM["low"], BROOM["elbow"][0], True, False)
def make_top(): return on_pole(BROOM["top"] + BROOM["d"] * BROOM["high"], BROOM["elbow"][1], True, True)

def make_bare():
    pose, _, _ = make_pole(); M = np.eye(3) / CM; return pose, M, -(M @ v(0, *POLE))

BUCKET = (v(.74, -1.42, -2.75), rot("x", 14) @ rot("y", 172))

def make_bucket():
    a = lambda k, d: float(ARGS.get(k, d)); R = BUCKET[1]; axis = R @ v(-1, 0, 0) * a("side", "-1"); top = BUCKET[0] + R @ v(a("kx", "0"), a("ky", ".64"), a("kz", "0")); keep = BROOM["d"]; BROOM["d"] = unit(axis)
    out = on_pole(top, v(1.0, -1.35, -.3), True, False); BROOM["d"] = keep; return out


PUCK = v(0.0, 8.2, -7.35)

def make_press():
    a = lambda k, d: float(ARGS.get(k, d)); cx, cy = 0.0, a("ucy", "8.6"); R = a("ur", "5.5"); z = a("uz", "-4.75")
    at = lambda g, rr, zz: v(cx + math.sin(math.radians(g)) * rr, cy + math.cos(math.radians(g)) * rr, zz)
    fingers = {k: aim(k, at(g, R + dr, z + dz), (s, 22, 46)) for k, g, dr, dz, s in (("index", -33, .35, 0, -6), ("middle", -9, .75, 0, -1), ("ring", 14, .6, 0, 4), ("pinky", 40, -.1, .1, 10))}
    T = [CMC]
    for d, l in zip(((-.52, .77, -.37), (-.27, .86, -.43), (-.03, .90, -.43)), THUMB_LEN): T.append(T[-1] + unit(v(*d)) * l)
    ext = math.radians(a("uext", "24")); side = math.radians(a("uside", "-6"))
    pose = {"fingers": fingers, "thumb": T, "forearm": arm_hand(v(math.sin(side) * math.cos(ext), math.cos(side) * math.cos(ext), -math.sin(ext))), "cut": 36, "nail": v(-.45, 0, .85)}
    M = np.eye(3) / 10; return pose, M, -(M @ PUCK)

def make_can():
    a = lambda k, d: float(ARGS.get(k, d)); c, R = v(a("ncx", "-0.2"), a("ncy", "7.3"), 0), 5.2
    fingers = {}
    for k, s, m, p, d in (("index", -9, 4, a("np1", "76"), 46), ("middle", -2, 2, a("np1", "76") - 2, 48), ("ring", 5, 3, a("np1", "76"), 46), ("pinky", 17, 4, a("np1", "76") - 8, 42)): fingers[k] = chain(k, s, m, p, d)
    T = aim_thumb(v(a("ntx", "-6.4"), a("nty", "8.8"), a("ntz", "-4.9")), [-50, -30, -20, -30, -4, -20])
    pose = {"fingers": fingers, "thumb": T, "forearm": arm_hand(v(a("nfx", "0.05"), .97, a("nfz", "-0.18"))), "cut": 40, "nail": v(-.8, 0, .6)}
    M = np.diag([-1., 1, -1]) / 10
    return pose, M, v(-c[0] * .1, -c[1] * .1, -.48)
