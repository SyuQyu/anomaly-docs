import bpy, bmesh, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "tools")]
import kit
from kit import Tool, V, COL, tris
from tools import rrect
from mathutils import Matrix, Vector

kit.D = HERE
ARGS = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:])
R = math.radians
T = lambda *a: Matrix.Translation(V(*a))
RX, RY, RZ = [lambda d, a=a: Matrix.Rotation(R(d), 4, a) for a in "XYZ"]
COL.update({
    "gold": ((255, 196, 52), "rubber"), "goldD": ((132, 66, 12), "rubber"), "navy": ((34, 44, 104), "rubber"), "violet": ((112, 52, 200), "rubber"),
    "cream": ((238, 226, 196), "rubber"), "bag": ((214, 184, 122), "canvas"), "bagD": ((184, 150, 90), "canvas"), "leather": ((112, 62, 32), "leather"),
    "heart": ((226, 30, 44), "rubber"), "plaster": ((240, 196, 146), "rubber"), "pad": ((252, 232, 204), "rubber"), "wall": ((232, 214, 180), "rubber"),
    "roof": ((206, 48, 34), "rubber"), "door": ((168, 176, 186), "rubber"), "slab": ((74, 78, 86), "rubber"), "cash": ((66, 158, 84), "rubber"),
    "owl": ((126, 82, 52), "rubber"), "owlD": ((84, 52, 34), "rubber"), "belly": ((234, 208, 164), "rubber"), "iris": ((255, 196, 30), "rubber"),
    "beak": ((246, 140, 30), "rubber"), "moon": ((255, 220, 104), "rubber"), "car": ((34, 35, 42), "rubber"), "glass": ((120, 196, 236), "rubber"),
    "lamp": ((255, 244, 200), "rubber"), "pure": ((255, 255, 255), "rubber"), "inkd": ((22, 22, 26), "rubber"), "go": ((52, 190, 74), "rubber"),
})


def text(t, s, size, depth, mat, M, bevel=0.0025):
    cu = bpy.data.curves.new("t", "FONT")
    cu.font = bpy.data.fonts.load("C:/Windows/Fonts/ariblk.ttf", check_existing=True)
    cu.body, cu.size, cu.extrude, cu.bevel_depth = s, size, depth / 2, bevel
    cu.space_character = 0.92
    ob = bpy.data.objects.new("t", cu)
    bpy.context.scene.collection.objects.link(ob)
    dg = bpy.context.evaluated_depsgraph_get()
    dg.update()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    bm = bmesh.new()
    bm.from_mesh(me)
    bpy.data.objects.remove(ob)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    xs, ys = [v.co.x for v in bm.verts], [v.co.y for v in bm.verts]
    off = Vector(((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, 0))
    for v in bm.verts:
        v.co -= off
    t.add(bm, mat, M)


def ball(t, c, size, mat, M=None, n=24):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=n, v_segments=n // 2, radius=1)
    t.add(bm, mat, T(*c) @ (M or Matrix.Identity(4)) @ Matrix.Diagonal((*size, 1)))


def disc(t, r, depth, mat, M, rim=None, n=48):
    old = t.M
    t.M = old @ M
    b = min(depth * 0.3, 0.008)
    t.lathe([(r - b, -depth / 2), (r, -depth / 2 + b), (r, depth / 2 - b), (r - b, depth / 2)], mat, (0, 0, 0), (0, 0, 1), n)
    if rim:
        t.lathe([(r * 0.80, depth / 2 - 0.002), (r * 0.80, depth / 2 + 0.007), (r * 0.84, depth / 2 + 0.010), (r * 0.93, depth / 2 + 0.010), (r * 0.98, depth / 2)], rim, (0, 0, 0), (0, 0, 1), n, caps=False)
    t.M = old


def button(t, s, at, r, mat, size):
    disc(t, r, 0.034, mat, T(*at), "pure")
    text(t, s, size, 0.016, "pure", T(at[0], at[1], at[2] + 0.024))


def classes():
    t = Tool("AllClasses")
    for name, ang, z in (("wrench", 24, 0), ("eye", -24, 0.016), ("star", 0, 0.036)):
        t.M = T(0, -0.12, z) @ RZ(ang) @ T(0, 0.30, 0)
        t.plate([rrect(0.216, 0.316, 0.022, 5)], 0.013, "cream", None, 0.003)
        t.decal(V(0, 0, 0.0072), 0.204, 0.300, "img:class_" + name)
    t.M = Matrix.Identity(4)
    return t


def coins():
    t = Tool("DoubleCoins")
    for x, z, n, r in ((-0.105, -0.05, 7, 0.078), (0.115, -0.06, 5, 0.078)):
        for i in range(n):
            t.lathe([(r - 0.006, 0), (r, 0.005), (r, 0.021), (r - 0.006, 0.026)], "gold", V(x + math.sin(i * 2.1) * 0.006, i * 0.0275, z + math.cos(i * 1.7) * 0.004), n=36)
    disc(t, 0.128, 0.034, "gold", T(0.012, 0.128, 0.075) @ RX(-8), "gold")
    text(t, "2X", 0.128, 0.018, "goldD", T(0.012, 0.128, 0.075) @ RX(-8) @ T(0, 0, 0.022))
    return t


def xp():
    t = Tool("DoubleXp")
    ring = lambda r: [(math.cos(R(a)) * r, math.sin(R(a)) * r) for a in range(30, 390, 60)]
    t.plate([ring(0.175)], 0.052, "gold", None, 0.012, 2)
    t.plate([ring(0.145)], 0.020, "violet", T(0, 0, 0.026), 0.004)
    text(t, "XP", 0.150, 0.024, "pure", T(-0.004, -0.008, 0.044), 0.003)
    button(t, "2X", (0.122, 0.128, 0.055), 0.064, "stop", 0.066)
    return t


def slot():
    t = Tool("ExtraSlot")
    t.box(V(0, 0.120, 0), (0.310, 0.240, 0.120), "bag", 0.030, 3)
    t.box(V(0, 0.185, 0.054), (0.322, 0.130, 0.034), "bagD", 0.014, 2)
    t.box(V(0, 0.244, 0.008), (0.322, 0.026, 0.118), "bagD", 0.012, 2)
    for x in (-0.085, 0.085):
        t.box(V(x, 0.160, 0.074), (0.034, 0.140, 0.010), "leather", 0.003)
        t.plate([rrect(0.054, 0.044, 0.006, 3), rrect(0.034, 0.024, 0.003, 3)[::-1]], 0.010, "gold", T(x, 0.112, 0.082), 0.002)
        t.box(V(x, 0.085, 0.066), (0.030, 0.040, 0.010), "leather", 0.003)
    t.tube([V(-0.070, 0.250, 0), V(-0.066, 0.296, 0), V(-0.036, 0.316, 0), V(0.036, 0.316, 0), V(0.066, 0.296, 0), V(0.070, 0.250, 0)], 0.013, "leather", 10, 4)
    button(t, "+1", (0.128, 0.050, 0.100), 0.078, "go", 0.086)
    return t


def wind():
    t = Tool("SecondWind")
    pts = []
    for i in range(72):
        a = 2 * math.pi * i / 72
        pts.append((16 * math.sin(a) ** 3 * 0.0108, (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) * 0.0108))
    pts = [(x, y if y > -0.120 else -0.120 + (y + 0.120) * 0.55) for x, y in pts]
    bm, rows = bmesh.new(), []
    for k in range(13):
        a = math.pi * (k / 12 - 0.5)
        k2 = 0.62 + 0.38 * max(0.0, math.cos(a)) ** 0.55
        rows.append([bm.verts.new((x * k2, y * k2 + 0.006 * (1 - k2), 0.058 * math.sin(a))) for x, y in pts[::-1]])
    for p, q in zip(rows, rows[1:]):
        for i in range(len(p)):
            j = (i + 1) % len(p)
            bm.faces.new((p[i], p[j], q[j], q[i]))
    for row, side in ((rows[0], -0.060), (rows[-1], 0.060)):
        mid = bm.verts.new((0, 0.01, side))
        for i in range(len(row)):
            bm.faces.new((row[i], row[(i + 1) % len(row)], mid))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    t.add(bm, "heart")
    M = T(0.004, 0.012, 0.058) @ RZ(32)
    t.plate([rrect(0.250, 0.078, 0.038, 8)], 0.014, "plaster", M, 0.004, 2)
    t.plate([rrect(0.084, 0.066, 0.008, 3)], 0.008, "pad", M @ T(0, 0, 0.009), 0.002)
    for s in (-1, 1):
        for x in (0.066, 0.092):
            for y in (-0.018, 0.018):
                t.cyl(M @ V(s * x, y, 0.004), M @ V(s * x, y, 0.0085), 0.0052, "leather", n=10)
    return t


def garage():
    t = Tool("WorkshopTycoon")
    t.box(V(0, 0.010, 0.012), (0.390, 0.024, 0.270), "slab", 0.005)
    t.box(V(0, 0.110, -0.010), (0.330, 0.190, 0.200), "wall", 0.004)
    t.box(V(0, 0.214, -0.004), (0.372, 0.036, 0.250), "roof", 0.008, 2)
    t.box(V(0, 0.238, -0.010), (0.300, 0.020, 0.180), "slab", 0.004)
    t.box(V(-0.030, 0.098, 0.092), (0.214, 0.156, 0.012), "slab", 0.003)
    for i in range(6):
        t.box(V(-0.030, 0.034 + i * 0.0245, 0.100), (0.194, 0.021, 0.012), "door", 0.004)
    t.box(V(0.122, 0.120, 0.091), (0.056, 0.056, 0.008), "slab", 0.002)
    t.box(V(0.122, 0.120, 0.095), (0.044, 0.044, 0.006), "glass", 0.002)
    for i, (x, z) in enumerate(((0.118, 0.142), (0.124, 0.138), (0.114, 0.140))):
        t.box(V(x, 0.036 + i * 0.027, z), (0.100, 0.025, 0.054), "cash", 0.003, 1, Matrix.Rotation(R((4, -5, 3)[i]), 3, "Y"))
        t.box(V(x, 0.036 + i * 0.027, z), (0.026, 0.0265, 0.0555), "cream", 0.002, 1, Matrix.Rotation(R((4, -5, 3)[i]), 3, "Y"))
    disc(t, 0.090, 0.030, "gold", T(-0.030, 0.292, 0.110) @ RX(-6), "gold")
    text(t, "$", 0.120, 0.016, "goldD", T(-0.030, 0.292, 0.110) @ RX(-6) @ T(0, 0, 0.020))
    return t


def owl():
    t = Tool("NightOwl")
    arc = [V(math.cos(R(a)) * 0.165, math.sin(R(a)) * 0.165, -0.034) for a in range(96, 361, 12)]
    t.tube(arc, lambda k: 0.004 + 0.048 * math.sin(math.pi * k) ** 0.8, "moon", 20, 4)
    t.M = T(0.042, -0.012, 0.010)
    ball(t, (0, 0, 0), (0.096, 0.118, 0.080), "owl")
    ball(t, (0, 0.092, 0.006), (0.098, 0.080, 0.078), "owl")
    ball(t, (0, -0.018, 0.026), (0.066, 0.082, 0.064), "belly")
    for s in (-1, 1):
        t.lathe([(0.032, 0), (0.018, 0.034), (0, 0.066)], "owlD", V(s * 0.062, 0.140, 0), (s * 0.45, 1, 0), 12)
        ball(t, (s * 0.092, -0.004, 0.004), (0.026, 0.088, 0.058), "owlD", RZ(s * 8))
        disc(t, 0.047, 0.020, "pure", T(s * 0.043, 0.100, 0.078) @ RY(s * 10))
        disc(t, 0.036, 0.012, "iris", T(s * 0.043, 0.100, 0.088) @ RY(s * 10))
        disc(t, 0.021, 0.010, "inkd", T(s * 0.042, 0.100, 0.095) @ RY(s * 10))
        ball(t, (s * 0.042 + 0.009, 0.110, 0.101), (0.007, 0.007, 0.004), "pure")
        for k in (-1, 0, 1):
            ball(t, (s * 0.036 + k * 0.014, -0.112, 0.052), (0.009, 0.013, 0.020), "beak")
    t.lathe([(0.018, 0), (0.012, 0.018), (0, 0.040)], "beak", V(0, 0.082, 0.082), (0, -0.75, 0.66), 14)
    t.M = Matrix.Identity(4)
    return t


def limo():
    t = Tool("VipCar")
    side = [(-0.196, 0.044), (0.200, 0.044), (0.208, 0.086), (0.194, 0.118), (0.122, 0.132), (0.070, 0.216), (-0.150, 0.220), (-0.190, 0.136), (-0.204, 0.112)]
    t.plate([side], 0.200, "car", None, 0.012, 3)
    glass = [(-0.150, 0.142), (0.092, 0.142), (0.058, 0.202), (-0.130, 0.204)]
    for s in (1, -1):
        t.plate([glass], 0.006, "glass", T(0, 0, s * 0.1005), 0.001)
        for x in (-0.064, 0.012):
            t.box(V(x, 0.173, s * 0.103), (0.013, 0.070, 0.008), "car", 0.002)
        t.box(V(-0.020, 0.128, s * 0.1015), (0.290, 0.010, 0.008), "gold", 0.002)
        for x in (-0.118, 0.128):
            t.lathe([(0.052, 0), (0.058, 0.006), (0.058, 0.032), (0.052, 0.038)], "tyre", V(x, 0.054, s * 0.072), (0, 0, s), 32)
            t.lathe([(0.036, 0.034), (0.036, 0.042), (0.024, 0.044), (0.012, 0.040), (0.012, 0.046), (0, 0.046)], "gold", V(x, 0.054, s * 0.072), (0, 0, s), 24)
        t.box(V(0.202, 0.102, s * 0.064), (0.016, 0.030, 0.046), "lamp", 0.004)
        t.box(V(-0.200, 0.106, s * 0.070), (0.012, 0.024, 0.038), "stop", 0.003)
    t.box(V(0.101, 0.1745, 0), (0.090, 0.006, 0.160), "glass", 0.002, 1, Matrix.Rotation(R(-58.2), 3, "Z"))
    t.box(V(0.206, 0.076, 0), (0.012, 0.040, 0.070), "gold", 0.003)
    text(t, "VIP", 0.066, 0.008, "gold", T(0.004, 0.088, 0.104), 0.001)
    at = V(-0.040, 0.222, 0)
    t.lathe([(0.076, 0), (0.081, 0.005), (0.081, 0.028), (0.076, 0.033)], "gold", at, n=36)
    for i in range(6):
        a = R(i * 60 + 30)
        p = at + V(math.cos(a) * 0.070, 0.024, math.sin(a) * 0.070)
        t.lathe([(0.034, 0), (0.018, 0.044), (0.005, 0.078)], "gold", p, (math.cos(a) * 0.22, 1, math.sin(a) * 0.22), 4)
        ball(t, p + V(math.cos(a) * 0.018, 0.084, math.sin(a) * 0.018), (0.013,) * 3, "stop", None, 12)
    return t


MAKE = {"AllClasses": (classes, 10, -16, 0), "DoubleCoins": (coins, 14, -16, 0), "DoubleXp": (xp, 8, -20, 0), "ExtraSlot": (slot, 14, -18, 0), "SecondWind": (wind, 10, -20, 0), "WorkshopTycoon": (garage, 18, -24, 0), "NightOwl": (owl, 8, -14, 0), "VipCar": (limo, 20, -28, 0)}
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
names = ARGS["set"].split(",")
objs = {}
for n in names:
    objs[n] = MAKE[n][0]().build()
    objs[n].hide_render = True
    print("DONE built", n, tris(objs[n]))
for m in bpy.data.materials:
    tree = m.node_tree
    em = next(x for x in tree.nodes if x.type == "EMISSION")
    out = next(x for x in tree.nodes if x.type == "OUTPUT_MATERIAL")
    p = tree.nodes.new("ShaderNodeBsdfPrincipled")
    p.inputs["Roughness"].default_value = 0.42
    gain = tree.nodes.new("ShaderNodeVectorMath")
    gain.operation = "SCALE"
    gain.inputs["Scale"].default_value = 1.12
    tree.links.new(em.inputs[0].links[0].from_socket, gain.inputs[0])
    tree.links.new(gain.outputs[0], p.inputs["Base Color"])
    tree.links.new(p.outputs[0], out.inputs[0])


def lamp(place, energy, size, color):
    light = bpy.data.lights.new("l", "AREA")
    light.energy, light.size, light.color = energy, size, color
    node = bpy.data.objects.new("l", light)
    node.location = place
    node.rotation_euler = (-Vector(place)).to_track_quat("-Z", "Y").to_euler()
    scene.collection.objects.link(node)


cam = bpy.data.cameras.new("c")
cam.type, cam.clip_start = "ORTHO", 0.01
eye = bpy.data.objects.new("c", cam)
eye.location = (0, 0, 5)
scene.collection.objects.link(eye)
scene.camera = eye
world = bpy.data.worlds.new("w")
scene.world = world
world.use_nodes = True
back = world.node_tree.nodes["Background"]
back.inputs[0].default_value = (0.62, 0.66, 0.74, 1)
back.inputs[1].default_value = 0.85
lamp((-0.9, 1.5, 1.9), 46, 0.5, (1, 0.97, 0.90))
lamp((1.7, 0.3, 1.5), 14, 0.7, (0.85, 0.92, 1))
lamp((0.8, 1.2, -1.4), 60, 0.5, (1, 1, 1))
scene.render.resolution_x = scene.render.resolution_y = 512
scene.render.film_transparent = True
scene.render.engine = "CYCLES"
scene.render.threads_mode, scene.render.threads = "FIXED", 3
scene.cycles.samples = int(ARGS.get("samples", 40))
scene.cycles.use_denoising = True
scene.view_settings.view_transform = "Standard"
os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
for n, ob in objs.items():
    _, pitch, yaw, roll = MAKE[n]
    turn = RZ(roll) @ RX(pitch) @ RY(yaw)
    pts = [turn @ v.co for v in ob.data.vertices]
    lo = Vector([min(p[i] for p in pts) for i in range(3)])
    hi = Vector([max(p[i] for p in pts) for i in range(3)])
    ob.matrix_world = Matrix.Translation(-(lo + hi) / 2) @ turn
    cam.ortho_scale = max(hi.x - lo.x, hi.y - lo.y) / 0.90
    ob.hide_render = False
    scene.render.filepath = os.path.join(HERE, "out", "raw_Pass" + n + ".png")
    bpy.ops.render.render(write_still=True)
    ob.hide_render = True
    print("DONE", n)
