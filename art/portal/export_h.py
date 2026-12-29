import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import numpy as np, json
HERE=os.path.dirname(os.path.abspath(__file__)); W=sys.argv[-1]
G={"tire":(["Tire","Rim","Letters","Hands"],1024),"junk":(["Chains","Anchors","Pipes","Lamps","Ring","Slabs","Pit","Rebar"],1024)}[W]
bpy.ops.wm.open_mainfile(filepath=os.path.join(HERE,"h","portal.blend")); S=bpy.context.scene; S.render.engine="CYCLES"
P=bpy.context.preferences.addons["cycles"].preferences; P.compute_device_type="OPTIX"; P.get_devices(); [setattr(d,"use",True) for d in P.devices]; S.cycles.device="GPU"
O=[bpy.data.objects[n] for n in G[0]]
for o in O: o.select_set(True)
bpy.context.view_layer.objects.active=O[0]
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.smart_project(angle_limit=math.radians(62),island_margin=.0015,area_weight=0); bpy.ops.object.mode_set(mode="OBJECT")
mats={m for o in O for m in o.data.materials}; n=G[1]; res={}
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
S.render.bake.margin=3; S.cycles.samples=16
c=img("Color","sRGB"); emit("Base Color"); bpy.ops.object.bake(type="EMIT"); r=img("Rough","Non-Color"); emit("Roughness"); S.cycles.samples=4; bpy.ops.object.bake(type="EMIT"); me=img("Metal","Non-Color"); emit("Metallic"); bpy.ops.object.bake(type="EMIT")
for m in mats: t=m.node_tree; t.links.new(t.nodes["Principled BSDF"].outputs[0],[q for q in t.nodes if q.type=="OUTPUT_MATERIAL"][0].inputs[0])
nm=img("Normal","Non-Color"); S.cycles.samples=8; bpy.ops.object.bake(type="NORMAL")
g=lambda i:np.array(i.pixels[:]).reshape(n,n,4)
a,b=g(r),g(me); q=np.ones((n,n,4)); q[...,0]=1; q[...,1]=a[...,0]; q[...,2]=b[...,0]; mr=bpy.data.images.new(W+"MR",n,n,alpha=False); mr.colorspace_settings.name="Non-Color"; mr.pixels=q.ravel().tolist()
for i,k in ((c,"color"),(mr,"mr"),(nm,"normal")): i.filepath_raw=os.path.join(HERE,"h",f"{W}_{k}.png"); i.file_format="PNG"; i.save()
m=bpy.data.materials.new("M_"+W); m.use_nodes=True; t=m.node_tree; p=t.nodes["Principled BSDF"]; N=t.nodes.new; L=t.links.new
x=N("ShaderNodeTexImage"); x.image=c; L(x.outputs[0],p.inputs["Base Color"]); y=N("ShaderNodeTexImage"); y.image=mr; s=N("ShaderNodeSeparateColor"); L(y.outputs[0],s.inputs[0]); L(s.outputs[1],p.inputs["Roughness"]); L(s.outputs[2],p.inputs["Metallic"]); z=N("ShaderNodeTexImage"); z.image=nm; k=N("ShaderNodeNormalMap"); L(z.outputs[0],k.inputs[1]); L(k.outputs[0],p.inputs["Normal"])
for o in O:
    o.data.materials.clear(); o.data.materials.append(m)
    for f in o.data.polygons: f.material_index=0
J={"tire":{"PortalTire":["Tire","Rim","Letters"],"PortalHands":["Hands"]},"junk":{"PortalChains":["Chains","Anchors"],"PortalPipes":["Pipes","Lamps"],"PortalRing":["Ring"],"PortalRoad":["Slabs","Pit","Rebar"]}}[W]
for k,v in J.items():
    bpy.ops.object.select_all(action="DESELECT"); [bpy.data.objects[q].select_set(True) for q in v]; bpy.context.view_layer.objects.active=bpy.data.objects[v[0]]
    if len(v)>1: bpy.ops.object.join()
    o=bpy.context.view_layer.objects.active; o.name=k; o.data.name=k
for o in list(bpy.data.objects):
    if o.name not in J: bpy.data.objects.remove(o)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE,"h",f"game_{W}.blend")); print("DONE",W,{o.name:sum(len(f.vertices)-2 for f in o.data.polygons) for o in bpy.data.objects})
