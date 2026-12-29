import bpy,os,json,numpy as np
from mathutils import Matrix
HERE=os.path.dirname(os.path.abspath(__file__)); H=os.path.join(HERE,"h"); K=10.0; bpy.ops.wm.read_factory_settings(use_empty=True); info={}
for f in ("game_tire","game_junk","game_inner"):
    with bpy.data.libraries.load(os.path.join(H,f+".blend")) as (a,b): b.objects=[n for n in a.objects if n.startswith("Portal")]
    for o in b.objects: bpy.context.scene.collection.objects.link(o)
bpy.context.view_layer.update()
for o in list(bpy.data.objects):
    me=o.data; T=o.matrix_world.copy(); me.transform(T); o.matrix_world=Matrix(); me.name=o.name; me.validate(); me.calc_loop_triangles()
    P=np.array([tuple(q.co) for q in me.vertices]); t=np.array([tuple(q.vertices) for q in me.loop_triangles]); lo,hi=P.min(0),P.max(0); c=(lo+hi)/2
    info[o.name]={"c":c.round(4).tolist(),"s":(hi-lo).round(4).tolist(),"t":len(t),"vol":round(float(np.einsum("ij,ij->i",P[t[:,0]]-c,np.cross(P[t[:,1]]-c,P[t[:,2]]-c)).sum()/6),2)}
    me.transform(Matrix.Scale(K,4)); me.update()
for n in ("M_shop","M_room","M_vortex"):
    m=bpy.data.materials[n]; t=m.node_tree; x=[q for q in t.nodes if q.type=="TEX_IMAGE"][0]; im=x.image; w,h=im.size; a=np.array(im.pixels[:]).reshape(h,w,4); l=np.clip(.8+.2*a[...,:3].max(-1),0,1); q=np.ones((h,w,4)); q[...,:3]=l[...,None]; e=bpy.data.images.new(n+"Mask",w,h); e.pixels=q.ravel().tolist(); e.pack(); y=t.nodes.new("ShaderNodeTexImage"); y.image=e; p=t.nodes["Principled BSDF"]; t.links.new(y.outputs[0],p.inputs["Emission Color"]); p.inputs["Emission Strength"].default_value=1
for i in bpy.data.images:
    if i.source=="FILE" and not i.packed_file: i.pack()
bpy.ops.export_scene.gltf(filepath=os.path.join(H,"HorrorPortal.glb"),export_format="GLB",export_yup=True,export_apply=True,export_image_format="AUTO"); json.dump(info,open(os.path.join(H,"info.json"),"w")); print("DONE",json.dumps(info))
