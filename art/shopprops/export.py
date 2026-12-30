import bpy,os,json,numpy as np
from mathutils import Matrix
H=os.path.join(os.path.dirname(os.path.abspath(__file__)),"out"); K=10.0; bpy.ops.wm.read_factory_settings(use_empty=True); info={}
for f in ("shelf","scale","phone"):
    with bpy.data.libraries.load(os.path.join(H,"game_"+f+".blend")) as (a,b): b.objects=[n for n in a.objects if n.startswith(("Shelf","Scale","Phone","Cord"))]
    for o in b.objects: bpy.context.scene.collection.objects.link(o)
for o in list(bpy.data.objects):
    me=o.data; o.matrix_world=Matrix(); me.name=o.name; me.validate(); me.calc_loop_triangles(); P=np.array([tuple(q.co) for q in me.vertices]); t=np.array([tuple(q.vertices) for q in me.loop_triangles]); lo,hi=P.min(0),P.max(0); c=(lo+hi)/2
    info[o.name]={"c":c.round(4).tolist(),"s":(hi-lo).round(4).tolist(),"t":len(t),"vol":round(float(np.einsum("ij,ij->i",P[t[:,0]]-c,np.cross(P[t[:,1]]-c,P[t[:,2]]-c)).sum()/6),3)}; me.transform(Matrix.Scale(K,4)); me.update()
for i in bpy.data.images:
    if i.source in ("FILE","GENERATED") and i.size[0]:
        n=(i.filepath+i.name).lower(); big=1024 if "shelf" in n else 512
        if "color" in n: big=1024
        if i.size[0]>big: i.scale(big,big)
        i.pack()
bpy.ops.export_scene.gltf(filepath=os.path.join(H,"ShopProps.glb"),export_format="GLB",export_yup=True,export_apply=True,export_image_format="AUTO"); json.dump(info,open(os.path.join(H,"info.json"),"w")); print("DONE",json.dumps(info))
