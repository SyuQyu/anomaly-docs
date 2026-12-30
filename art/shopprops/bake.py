import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); W=sys.argv[-1]; bpy.ops.wm.open_mainfile(filepath=os.path.join(HERE,"out",W+".blend")); S=bpy.context.scene; S.render.engine="CYCLES"
P=bpy.context.preferences.addons["cycles"].preferences; P.compute_device_type="OPTIX"; P.get_devices(); [setattr(d,"use",True) for d in P.devices]; S.cycles.device="GPU"
O=sorted([o for o in bpy.data.objects if o.type=="MESH"],key=lambda o:o.name); n={"shelf":2048}.get(W,1024)
for i,o in enumerate(O): o.location=(i*14,0,0)
bpy.ops.object.select_all(action="DESELECT"); [o.select_set(True) for o in O]; bpy.context.view_layer.objects.active=O[0]
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=.002,area_weight=0); bpy.ops.object.mode_set(mode="OBJECT")
for o in O:
    uv=o.data.uv_layers.active.data
    for f in o.data.polygons:
        k=o.data.materials[f.material_index].name.split(".")[0]
        if k in ("Ink","Stencil","SignRed","Dial"):
            for l in f.loop_indices: uv[l].uv*=1.5
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.select_all(action="SELECT"); bpy.ops.uv.pack_islands(margin=.002,rotate=True); bpy.ops.object.mode_set(mode="OBJECT")
mats={m for o in O for m in o.data.materials if m}
def img(k,cs):
    i=bpy.data.images.new(W+k,n,n,alpha=False); i.colorspace_settings.name=cs
    for m in mats:
        t=m.node_tree; x=t.nodes.get("BK") or t.nodes.new("ShaderNodeTexImage"); x.name="BK"; x.image=i; [setattr(q,"select",False) for q in t.nodes]; x.select=True; t.nodes.active=x
    return i
def emit(inp):
    for m in mats:
        t=m.node_tree; p=t.nodes["Principled BSDF"]; e=t.nodes.get("EM") or t.nodes.new("ShaderNodeEmission"); e.name="EM"; s=p.inputs[inp]
        for l in list(e.inputs[0].links): t.links.remove(l)
        if s.links: t.links.new(s.links[0].from_socket,e.inputs[0])
        else: v=s.default_value; e.inputs[0].default_value=tuple(v) if hasattr(v,"__len__") else (v,v,v,1)
        t.links.new(e.outputs[0],[q for q in t.nodes if q.type=="OUTPUT_MATERIAL"][0].inputs[0])
S.render.bake.margin=4; S.cycles.samples=32; c=img("Color","sRGB"); emit("Base Color"); bpy.ops.object.bake(type="EMIT"); r=img("Rough","Non-Color"); emit("Roughness"); S.cycles.samples=16; bpy.ops.object.bake(type="EMIT"); me=img("Metal","Non-Color"); emit("Metallic"); bpy.ops.object.bake(type="EMIT")
for m in mats: t=m.node_tree; t.links.new(t.nodes["Principled BSDF"].outputs[0],[q for q in t.nodes if q.type=="OUTPUT_MATERIAL"][0].inputs[0])
nm=img("Normal","Non-Color"); bpy.ops.object.bake(type="NORMAL")
g=lambda i:np.array(i.pixels[:]).reshape(n,n,4); a,b=g(r),g(me); q=np.ones((n,n,4)); q[...,1]=a[...,0]; q[...,2]=b[...,0]; mr=bpy.data.images.new(W+"MR",n,n,alpha=False); mr.colorspace_settings.name="Non-Color"; mr.pixels=q.ravel().tolist()
for i,k in ((c,"color"),(mr,"mr"),(nm,"normal")): i.filepath_raw=os.path.join(HERE,"out",f"{W}_{k}.png"); i.file_format="PNG"; i.save()
m=bpy.data.materials.new("M_"+W); m.use_nodes=True; t=m.node_tree; p=t.nodes["Principled BSDF"]; N=t.nodes.new; L=t.links.new
x=N("ShaderNodeTexImage"); x.image=c; L(x.outputs[0],p.inputs["Base Color"]); y=N("ShaderNodeTexImage"); y.image=mr; s=N("ShaderNodeSeparateColor"); L(y.outputs[0],s.inputs[0]); L(s.outputs[1],p.inputs["Roughness"]); L(s.outputs[2],p.inputs["Metallic"]); z=N("ShaderNodeTexImage"); z.image=nm; k=N("ShaderNodeNormalMap"); L(z.outputs[0],k.inputs[1]); L(k.outputs[0],p.inputs["Normal"])
for o in O:
    o.data.materials.clear(); o.data.materials.append(m)
    for f in o.data.polygons: f.material_index=0
    o.location=(0,0,0)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE,"out","game_"+W+".blend")); print("DONE",W)
