import json, os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bag import *
FLAT.update({"img:fuse"}); COL.update({"cream": ((232, 224, 200), "rubber"), "rub": ((226, 112, 34), "rubber"), "rubD": ((150, 62, 18), "rubber"), "rope": ((58, 58, 62), "canvas")})
NAMES = ["SpareFuse", "DoorWedge", "InstantCamera"]
def fuse():
    t = Tool("SpareFuse"); t.M = T(0, .170, 0) @ RZ(-15) @ T(0, -.170, 0); r = .064; wrap(t, r, .180, .170, "img:fuse", 24)
    for s in (1, -1):
        e = t.M; t.M = e @ T(0, .170, 0) @ Matrix.Diagonal((1, s, 1, 1)) @ T(0, -.170, 0)
        t.lathe([(r - .002, .252), (r + .009, .254), (r + .011, .260), (r + .011, .276), (r + .007, .280), (r + .007, .296), (r + .002, .304), (0, .304)], "gold", n=24, caps=False)
        t.plate([rrect(.062, .070, .014, 4), [(math.cos(R(a)) * .011, .010 + math.sin(R(a)) * .011) for a in range(0, 360, 36)][::-1]], .016, "gold", T(0, .327, 0), .003); t.M = e
    return t
def wedge():
    t = Tool("DoorWedge"); L, H, W = .33, .190, .135; a, b = -.165, .165; x1 = b - .058; t.plate([[(a, 0), (b, 0), (b, H), (x1, H), (a, .024)]], W, "rub", None, .004)
    dx, dy = x1 - a, H - .024; g = math.atan2(dy, dx); ln = math.hypot(dx, dy)
    for i in range(6): k = .13 + i * .145; t.box(V(a + dx * k - math.sin(g) * .003, .024 + dy * k + math.cos(g) * .003, 0), (.013, .012, W - .016), "rubD", .003, 1, Matrix.Rotation(g, 3, "Z"))
    t.box(V(0, .007, 0), (L + .008, .018, W + .008), "rubD", .003); t.box(V(b + .001, H * .52, 0), (.012, H * .72, W * .72), "rubD", .004)
    t.decal(V(.076, .070, W / 2 + .0012), .152, .0684, "img:wedge"); t.decal(V(.076, .070, -W / 2 - .0012), .152, .0684, "img:wedge", RY(180))
    t.lathe([(.020, 0), (.020, .006), (.014, .010)], "chrome", V(b - .030, H - .028, W / 2), (0, 0, 1), 14); t.lathe([(.020, 0), (.020, .006), (.014, .010)], "chrome", V(b - .030, H - .028, -W / 2), (0, 0, -1), 14)
    c = V(b - .030, H - .028, 0); t.tube([c + V(0, 0, W / 2 + .010), c + V(.003, .042, W / 2 + .004), c + V(.007, .086, .038), c + V(.008, .100, 0), c + V(.007, .086, -.038), c + V(.003, .042, -W / 2 - .004), c + V(0, 0, -W / 2 - .010)], .0085, "rope", 7, 3); return t
def camera():
    t = Tool("InstantCamera"); t.box(V(0, .052, .004), (.306, .104, .128), "black", .014, 2); t.box(V(0, .163, 0), (.296, .136, .108), "cream", .018, 2); t.decal(V(0, .1075, .0690), .284, .026, "img:stripe"); t.box(V(0, .1075, .061), (.292, .032, .014), "dark", .003)
    t.decal(V(0, .030, .0686), .130, .040, "img:snap"); c = V(-.022, .135, .050); t.lathe([(.078, 0), (.078, .020), (.071, .027), (.071, .046), (.064, .053), (.056, .053), (.054, .044)], "dark", c, (0, 0, 1), 28); t.lathe([(.0725, .031), (.0745, .033), (.0745, .038), (.0725, .040)], "chrome", c, (0, 0, 1), 28, caps=False); t.decal(c + V(0, 0, .0452), .106, .106, "img:lens", disc=28)
    t.box(V(.102, .188, .054), (.074, .054, .016), "dark", .005); t.decal(V(.102, .188, .0625), .064, .043, "img:flash"); t.box(V(-.122, .200, .054), (.032, .030, .014), "black", .004); t.box(V(-.122, .200, .0605), (.020, .018, .003), "blueL")
    t.lathe([(.021, 0), (.021, .006), (.016, .008), (.016, .018), (.012, .021), (0, .021)], "red", V(.112, .229, .005), (0, 1, 0), 16); t.box(V(-.018, .232, -.010), (.226, .010, .028), "black", .003)
    M = T(-.018, .290, -.010) @ RZ(-2) @ RX(-4); t.box(M @ V(0, 0, 0), (.196, .128, .006), "white", .001, 1, M.to_3x3()); t.decal(V(0, 0, 0), .194, .126, "img:photo", M @ T(0, 0, .0036))
    for s in (-1, 1): t.lathe([(.013, 0), (.013, .008), (.008, .010)], "chrome", V(s * .148, .180, 0), (s, 0, 0), 12)
    return t
def lamp(p, e, size, col, to):
    l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.color = col; l.size = size; o = bpy.data.objects.new("l", l); o.location = p; o.rotation_euler = (Vector(to) - Vector(p)).to_track_quat("-Z", "Y").to_euler(); bpy.context.scene.collection.objects.link(o)
bpy.ops.wm.read_factory_settings(use_empty=True); L = []; out = os.path.join(D, "out")
for i, m in enumerate((fuse, wedge, camera)): o = m().build(); o.location = (i * 2.5, 0, 0); L.append(o); print("TRIS", o.name, tris(o))
bpy.context.view_layer.update(); atlas(L, 1024, os.path.join(out, "extras.png"), 1.9, .008); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, "extras.blend"))
sc = bpy.context.scene; c = bpy.data.cameras.new("c"); co = bpy.data.objects.new("c", c); sc.collection.objects.link(co); sc.camera = co; w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (.30, .31, .33, 1); bg.inputs[1].default_value = 1
c.type = "ORTHO"; c.ortho_scale = 1.42; co.location = (0, -.01, 5); lamp((-1.2, 1.8, 2.2), 60, .8, (1, 1, 1), (0, 0, 0)); lamp((1.8, .9, 1.6), 22, .8, (1, 1, 1), (0, 0, 0)); G = []
for i, o in enumerate(L):
    o.matrix_world = T((i - 1) * .44, .03, 0) @ RX(12) @ RY((-20, -24, -20)[i]); g = o.copy(); sc.collection.objects.link(g); g.matrix_world = T((i - 1) * .44, -.38, 0) @ RX(24) @ RY((30, 38, 34)[i])
sc.render.resolution_x, sc.render.resolution_y = 1500, 900; sc.render.engine = "CYCLES"; sc.cycles.samples = 12; sc.cycles.use_denoising = True; sc.view_settings.view_transform = "Standard"; sc.render.filepath = os.path.join(out, "extras_view.png"); bpy.ops.render.render(write_still=True)
bpy.ops.wm.open_mainfile(filepath=os.path.join(out, "extras.blend")); info = {}
for n in NAMES:
    o = bpy.data.objects[n]; o.matrix_world = Matrix.Identity(4); me = o.data; me.name = n + "Mesh"; me.validate(); P = np.array([tuple(v.co) for v in me.vertices]); lo, hi = P.min(0), P.max(0); info[n] = {"c": ((lo + hi) / 2).round(5).tolist(), "s": (hi - lo).round(5).tolist(), "t": tris(o)}; me.transform(Matrix.Scale(10, 4)); me.update()
for i in bpy.data.images:
    if i.users and not i.packed_file and i.has_data: i.pack()
bpy.ops.export_scene.gltf(filepath=os.path.join(out, "ItemExtras.glb"), export_format="GLB", export_yup=False, export_apply=True, export_materials="EXPORT", export_image_format="AUTO"); json.dump(info, open(os.path.join(out, "extras.json"), "w")); print("INFO", json.dumps(info))
