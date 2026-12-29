import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
HERE=os.path.dirname(os.path.abspath(__file__)); W=sys.argv[-1]
bpy.ops.wm.open_mainfile(filepath=os.path.join(HERE,"h","dio.blend")); S=bpy.context.scene; S.render.engine="CYCLES"
P=bpy.context.preferences.addons["cycles"].preferences
for t in ("OPTIX","CUDA"):
    try: P.compute_device_type=t; P.get_devices(); [setattr(d,"use",True) for d in P.devices]; S.cycles.device="GPU"; break
    except Exception as e: print(e)
d=bpy.data.objects["Diorama"]; room=bpy.data.objects["Room"]; wd=bpy.data.worlds.new("w"); S.world=wd; wd.use_nodes=True; wd.node_tree.nodes["Background"].inputs[0].default_value=(.35,.55,.7,1); S.view_settings.view_transform="Standard"
def area(p,s,e,c,t=(0,0,-1.7)):
    l=bpy.data.lights.new("a","AREA"); l.size=s; l.energy=e; l.color=c; o=bpy.data.objects.new("a",l); o.location=p; o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat("-Z","Y").to_euler(); S.collection.objects.link(o)
if W=="room":
    d.hide_render=True; wd.node_tree.nodes["Background"].inputs[1].default_value=.05
    area((2.4,5.5,3.0),1.2,110,(1,.72,.42),(1,8,-3)); area((0,-3,3.5),2,40,(1,.62,.35)); area((-7,-2,1),2,45,(.55,.7,.65),(-9,-2,0)); area((3,-8,0),1.5,50,(1,.18,.08),(3,-9,-2))
    c=bpy.data.cameras.new("c"); c.type="PANO"; c.panorama_type="EQUIRECTANGULAR"; o=bpy.data.objects.new("c",c); o.rotation_euler=(pi/2,0,0); S.collection.objects.link(o); S.camera=o; S.render.resolution_x=1024; S.render.resolution_y=512; S.cycles.samples=160; S.cycles.use_denoising=True; S.render.filepath=os.path.join(HERE,"h","room.png"); bpy.ops.render.render(write_still=True)
else:
    room.hide_render=True; wd.node_tree.nodes["Background"].inputs[1].default_value=.12
    area((0,-1.2,3.2),1.0,62,(1,.68,.36)); area((-5,-5,3),2,34,(1,.75,.5)); area((5,2,2.5),2,26,(.6,.75,.7)); area((0,1.7,-.9),.5,16,(1,.12,.05),(.7,2.6,-.4)); area((2.5,5,1.5),1.5,18,(1,.45,.25))
    bpy.context.view_layer.objects.active=d; d.select_set(True); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=.002); bpy.ops.object.mode_set(mode="OBJECT")
    im=bpy.data.images.new("dio",1024,1024); 
    for m in d.data.materials: n=m.node_tree.nodes.new("ShaderNodeTexImage"); n.image=im; m.node_tree.nodes.active=n
    S.cycles.samples=220; S.render.bake.margin=4; bpy.ops.object.bake(type="COMBINED"); im.filepath_raw=os.path.join(HERE,"h","dio.png"); im.file_format="PNG"; im.save()
    d.data.materials.clear(); m=bpy.data.materials.new("DioBaked"); m.use_nodes=True; t=m.node_tree; x=t.nodes.new("ShaderNodeTexImage"); x.image=im; e=t.nodes["Principled BSDF"]; e.inputs["Base Color"].default_value=(0,0,0,1); e.inputs["Roughness"].default_value=1; e.inputs["Specular IOR Level"].default_value=0; e.inputs["Emission Strength"].default_value=1; t.links.new(x.outputs[0],e.inputs["Emission Color"]); d.data.materials.append(m)
    for p in d.data.polygons: p.material_index=0
    bpy.data.objects.remove(room); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE,"h","dio_baked.blend"))
print("DONE",W)
