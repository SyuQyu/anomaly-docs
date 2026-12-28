import bpy, os, sys, json
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); K = 10.0
bpy.ops.wm.read_factory_settings(use_empty=True)
info = {}; ONLY = [a[5:] for a in sys.argv if a.startswith("only=")]
for s, names in (("L", ["HandLeft"]), ("R", ["HandRight", "Pencil"]), ("S", ["HandStamp"]), ("P", ["HandPoint"]), ("G", ["HandGrab"]), ("H", ["HandLid"]), ("T", ["HandTray"]), ("F", ["HandFist"]), ("D", ["HandHold"]), ("C", ["HandCradle"]), ("E", ["HandTorch"]), ("B", ["HandBoard"]), ("V", ["HandDevice"]), ("K", ["HandGrip"]), ("O", ["HandPole"]), ("U", ["HandPress"]), ("N", ["HandCan"])):
    if ONLY and not set(ONLY) & set(names): continue
    with bpy.data.libraries.load(os.path.join(D, s + "_tex.blend")) as (a, b): b.objects = [n for n in names if n in a.objects and (not ONLY or n in ONLY)]
    todo = list(b.objects)
    for o in b.objects:
        if o.name == "HandPole":
            m = o.copy(); m.data = o.data.copy(); m.name = "HandPoleLeft"; m.data.name = "HandPoleLeft"; todo.append(m)
            for q in m.data.vertices: q.co.x = -q.co.x
            m.data.flip_normals()
    for o in todo:
        bpy.context.scene.collection.objects.link(o)
        o.data.validate(); o.data.update()
        o.data.calc_loop_triangles()
        T = np.array([tuple(q.vertices) for q in o.data.loop_triangles]); C = np.array([tuple(q.co) for q in o.data.vertices])
        if o.name == "Pencil":
            import bmesh
            bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free()
        else:
            vol = np.einsum("ij,ij->i", C[T[:, 0]], np.cross(C[T[:, 1]], C[T[:, 2]])).sum() / 6
            if vol < 0: o.data.flip_normals()
            print("volume", o.name, round(float(vol), 4), "flipped" if vol < 0 else "ok")
        o.data.update(); o.data.calc_loop_triangles()
        T = np.array([tuple(q.vertices) for q in o.data.loop_triangles]); C = np.array([tuple(q.co) for q in o.data.vertices])
        print("after", o.name, round(float(np.einsum("ij,ij->i", C[T[:, 0]], np.cross(C[T[:, 1]], C[T[:, 2]])).sum() / 6), 4))
        P = np.array([tuple(q.co) for q in o.data.vertices]); lo, hi = P.min(0), P.max(0)
        info[o.name] = {"center": ((lo + hi) / 2).round(6).tolist(), "size": (hi - lo).round(6).tolist(), "tris": sum(len(p.vertices) - 2 for p in o.data.polygons), "verts": len(P), "mean": P.mean(0).round(5).tolist()}
        o.data.vertices.foreach_set("co", (P * K).astype(np.float32).ravel()); o.data.update()
        for m in o.data.materials:
            for n in m.node_tree.nodes:
                if n.type == "TEX_IMAGE": n.image.pack()
bpy.ops.export_scene.gltf(filepath=os.path.join(D, "upload", (ONLY[0] if ONLY else "WorkGloves") + ".glb"), export_format="GLB", export_yup=False, export_apply=True, export_materials="EXPORT", export_image_format="AUTO")
json.dump(info, open(os.path.join(D, ("info_" + ONLY[0] if ONLY else "info") + ".json"), "w"), indent=1); print(json.dumps(info))
