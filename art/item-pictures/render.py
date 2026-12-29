import bpy, os, sys, math
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
ARGS = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:])
SETS = {
    "items": ["TirePatch", "DiagnosticChip", "JumpPack", "SaltPouch", "EnergyDrink", "Flare", "PocketWatch", "CctvFilm", "LuckyCharm"],
    "extras": ["SpareFuse", "DoorWedge", "InstantCamera"],
}
TURN = {
    "TirePatch": (14, -26, 5), "DiagnosticChip": (18, -28, 6), "JumpPack": (18, -30, 0), "SaltPouch": (14, -20, 0),
    "EnergyDrink": (16, -18, 9), "Flare": (12, -16, 0), "PocketWatch": (10, -24, 0), "CctvFilm": (14, -26, 5),
    "LuckyCharm": (12, -24, 5), "SpareFuse": (14, 8, -8), "DoorWedge": (22, 28, 0), "InstantCamera": (15, -24, 4),
}
FILL = 0.90
R = math.radians


def rot(axis, deg):
    return Matrix.Rotation(R(deg), 4, axis)


def lamp(scene, place, energy, size, color):
    light = bpy.data.lights.new("l", "AREA")
    light.energy, light.size, light.color = energy, size, color
    node = bpy.data.objects.new("l", light)
    node.location = place
    node.rotation_euler = (-Vector(place)).to_track_quat("-Z", "Y").to_euler()
    scene.collection.objects.link(node)


bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
names = SETS[ARGS["set"]]
with bpy.data.libraries.load(os.path.join(HERE, "..", "bag", "out", ARGS["set"] + ".blend")) as (src, dst):
    dst.objects = list(names)
for n in names:
    scene.collection.objects.link(bpy.data.objects[n])
    bpy.data.objects[n].hide_render = True

cam = bpy.data.cameras.new("c")
cam.type, cam.clip_start = "ORTHO", 0.01
node = bpy.data.objects.new("c", cam)
node.location = (0, 0, 5)
scene.collection.objects.link(node)
scene.camera = node
world = bpy.data.worlds.new("w")
scene.world = world
world.use_nodes = True
back = world.node_tree.nodes["Background"]
back.inputs[0].default_value = (0.62, 0.66, 0.74, 1)
back.inputs[1].default_value = 0.85
lamp(scene, (-0.9, 1.5, 1.9), 46, 0.5, (1, 0.97, 0.90))
lamp(scene, (1.7, 0.3, 1.5), 14, 0.7, (0.85, 0.92, 1))
lamp(scene, (0.8, 1.2, -1.4), 60, 0.5, (1, 1, 1))
scene.render.resolution_x = scene.render.resolution_y = 512
scene.render.film_transparent = True
scene.render.engine = "CYCLES"
scene.cycles.samples = 40
scene.cycles.use_denoising = True
scene.view_settings.view_transform = "Standard"

for n in names:
    ob = bpy.data.objects[n]
    pitch, yaw, roll = TURN[n]
    turn = rot("Z", roll) @ rot("X", pitch) @ rot("Y", yaw)
    pts = [turn @ v.co for v in ob.data.vertices]
    lo = Vector([min(p[i] for p in pts) for i in range(3)])
    hi = Vector([max(p[i] for p in pts) for i in range(3)])
    ob.matrix_world = Matrix.Translation(-(lo + hi) / 2) @ turn
    cam.ortho_scale = max(hi.x - lo.x, hi.y - lo.y) / FILL
    ob.hide_render = False
    scene.render.filepath = os.path.join(HERE, "out", "raw_" + n + ".png")
    bpy.ops.render.render(write_still=True)
    ob.hide_render = True
    print("DONE", n)
