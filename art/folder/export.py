import bpy, os, json, math
import numpy as np
from mathutils import Matrix
D = os.path.dirname(os.path.abspath(__file__)); K = 10.0; bpy.ops.wm.read_factory_settings(use_empty=True); info = {}
N = ["Back", "Cover", "IndexCard", "Stack", "SheetEvidence", "SheetRecords", "SheetNotes", "Photo", "Clip"]
with bpy.data.libraries.load(os.path.join(D, "out", "folder.blend")) as (a, b): b.objects = list(N)
for n in N:
    o = bpy.data.objects[n]; bpy.context.scene.collection.objects.link(o); o.matrix_world = Matrix.Identity(4); me = o.data; me.name = n + "Mesh"; me.validate()
    P = np.array([tuple(v.co) for v in me.vertices]); lo, hi = P.min(0), P.max(0); info[n] = {"c": ((lo + hi) / 2).round(5).tolist(), "s": (hi - lo).round(5).tolist(), "t": sum(len(p.vertices) - 2 for p in me.polygons)}
    me.transform(Matrix.Scale(K, 4)); me.update()
    for m in me.materials:
        for x in m.node_tree.nodes:
            if x.type == "TEX_IMAGE" and not x.image.packed_file: x.image.pack()
bpy.ops.export_scene.gltf(filepath=os.path.join(D, "out", "CaseFolder.glb"), export_format="GLB", export_yup=False, export_apply=True, export_materials="EXPORT", export_image_format="AUTO")
json.dump(info, open(os.path.join(D, "out", "info.json"), "w")); print("INFO", json.dumps(info))
