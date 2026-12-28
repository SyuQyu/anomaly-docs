import bpy, os, json
import numpy as np
from mathutils import Matrix
D = os.path.dirname(os.path.abspath(__file__)); K = 10.0; N = ["RadiatorOld", "RadiatorNew", "HoseLeft", "HoseRight", "RadiatorSeat", "CoolantTank", "TankMarks", "TankLiquid", "TankCap", "CoolantJug", "JugCap"]; bpy.ops.wm.read_factory_settings(use_empty=True); info = {}
with bpy.data.libraries.load(os.path.join(D, "out", "radiator.blend")) as (a, b): b.objects = list(N)
for n in N:
    o = bpy.data.objects[n]; bpy.context.scene.collection.objects.link(o); me = o.data; me.name = n + "Mesh"; me.validate(); me.calc_loop_triangles(); P = np.array([tuple(q.co) for q in me.vertices]); T = np.array([tuple(q.vertices) for q in me.loop_triangles]); lo, hi = P.min(0), P.max(0)
    info[n] = {"c": ((lo + hi) / 2).round(5).tolist(), "s": (hi - lo).round(5).tolist(), "t": len(T), "vol": round(float(np.einsum("ij,ij->i", P[T[:, 0]], np.cross(P[T[:, 1]], P[T[:, 2]])).sum() / 6), 4)}; me.transform(Matrix.Scale(K, 4)); me.update()
    for m in me.materials:
        for x in m.node_tree.nodes:
            if x.type == "TEX_IMAGE" and not x.image.packed_file: x.image.pack()
bpy.ops.export_scene.gltf(filepath=os.path.join(D, "out", "CarRadiator.glb"), export_format="GLB", export_yup=False, export_apply=True, export_materials="EXPORT", export_image_format="AUTO"); json.dump(info, open(os.path.join(D, "out", "info.json"), "w")); print("INFO", json.dumps(info))
