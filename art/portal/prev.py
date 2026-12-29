import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
HERE=os.path.dirname(os.path.abspath(__file__)); az=float(sys.argv[-1]); bpy.ops.wm.open_mainfile(filepath=os.path.join(HERE,"h","portal.blend")); S=bpy.context.scene
with bpy.data.libraries.load(os.path.join(HERE,"h","game_inner.blend")) as (a,b): b.objects=["PortalGlobe"]
g=bpy.data.objects["PortalGlobe"]; S.collection.objects.link(g); m=g.data.materials[0]; t=m.node_tree; x=[q for q in t.nodes if q.type=="TEX_IMAGE"][0]; x.image=bpy.data.images.load(os.path.join(HERE,"h","globe.png")); p=t.nodes["Principled BSDF"]; t.links.new(x.outputs[0],p.inputs["Emission Color"]); p.inputs["Emission Strength"].default_value=1.4
for o in list(S.objects):
    if o.type in("LIGHT","CAMERA"): bpy.data.objects.remove(o)
def L(loc,e,c,s): d=bpy.data.lights.new("l","AREA"); d.energy=e; d.color=c; d.size=s; o=bpy.data.objects.new("l",d); o.location=loc; o.rotation_euler=(Vector((0,0,4.5))-Vector(loc)).to_track_quat("-Z","Y").to_euler(); S.collection.objects.link(o)
q=math.radians(az); sx,sy=math.sin(q),-math.cos(q)
L((sx*9,sy*9,14),900,(1,.75,.5),3); L((sx*16+6,sy*16,6),700,(.8,.85,1),8)
c=bpy.data.cameras.new("c"); c.lens=34; o=bpy.data.objects.new("c",c); o.location=(sx*17,sy*17,5.2); o.rotation_euler=(Vector((0,0,5.4))-o.location).to_track_quat("-Z","Y").to_euler(); S.collection.objects.link(o); S.camera=o
w=bpy.data.worlds.new("w"); w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.01,.01,.013,1); S.world=w
S.render.engine="CYCLES"; P=bpy.context.preferences.addons["cycles"].preferences; P.compute_device_type="OPTIX"; P.get_devices(); [setattr(d,"use",True) for d in P.devices]; S.cycles.device="GPU"; S.cycles.samples=40; S.cycles.use_denoising=True
S.render.resolution_x=S.render.resolution_y=760; S.render.resolution_percentage=100; S.render.filepath=os.path.join(HERE,"h",f"p{int(az)}.png"); bpy.ops.render.render(write_still=True); print("DONE",[ob.name for ob in S.objects])
