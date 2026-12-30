import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mats import *
HERE=os.path.dirname(os.path.abspath(__file__)); W=sys.argv[-1]; f="lever" if W.startswith("lever") else "feedback"; bpy.ops.wm.open_mainfile(filepath=os.path.join(HERE,"out","game_"+f+".blend")); S=bpy.context.scene; S.render.engine="CYCLES"
P=bpy.context.preferences.addons["cycles"].preferences; P.compute_device_type="OPTIX"; P.get_devices(); [setattr(d,"use",True) for d in P.devices]; S.cycles.device="GPU"; S.cycles.samples=64; S.cycles.use_denoising=True
s=T("Wall"); wall=s.done(s.scale(s.mix(s.noise(.8,.35,.65),"4A4842","37352F"),s.noise(6,.3,.7,a=.7,b=1.2)),s.noise(3,.3,.7),.85,.95,0,0,.4,dust=0); b=bmesh.new(); box(b,(0,.25,0),(14,.5,12)); obj("w",b,[wall],smooth=False); b=bmesh.new(); box(b,(0,-3,-4.35 if f=="lever" else -4.4),(14,9,.5)); obj("fl",b,[wall],smooth=False)
wd=bpy.data.worlds.new("w"); S.world=wd; wd.use_nodes=True; wd.node_tree.nodes["Background"].inputs[0].default_value=(.3,.4,.45,1); wd.node_tree.nodes["Background"].inputs[1].default_value=.12; S.view_settings.view_transform="AgX"
def area(p,sz,e,c,t):
    l=bpy.data.lights.new("a","AREA"); l.size=sz; l.energy=e; l.color=c; o=bpy.data.objects.new("a",l); o.location=p; o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat("-Z","Y").to_euler(); S.collection.objects.link(o)
t=(0,-.3,.62) if f=="lever" else (0,-.4,-.05)
area((-2.6,-4,3.4),1.2,190,(1,.82,.6),t); area((3.4,-3.2,1.2),1.5,60,(.65,.8,1),t); area((.5,-1.2,4.2),.6,40,(1,.7,.45),t)
if f=="lever":
    h=bpy.data.objects["LeverHandle"]; h.location=(0,-.52,-.1); h.rotation_euler=(math.radians(24 if W=="lever_up" else 24+118),0,0); g=bpy.data.objects["LeverDome"].data.materials[0].node_tree.nodes["Principled BSDF"]
    if W=="lever_down": g.inputs["Emission Color"].default_value=(1,.03,.015,1); g.inputs["Emission Strength"].default_value=9; l=bpy.data.lights.new("r","POINT"); l.energy=45; l.color=(1,.08,.04); o=bpy.data.objects.new("r",l); o.location=(0,-.85,1.9); S.collection.objects.link(o)
else:
    ink=mat("I","2A211A",.9); fo="C:/Windows/Fonts/courbd.ttf"; [setattr(text(q,z,TR(0,-.145,y)@RY(-.026),ink,fo,.001),"visible_shadow",False) for q,z,y in (("FEEDBACK",.33,1.17),("Found a bug?",.19,.86),("Got an idea? Tell us.",.145,.65))]
c=bpy.data.cameras.new("c"); c.lens=54; o=bpy.data.objects.new("c",c); S.collection.objects.link(o); S.camera=o; p=(1.7,-7.4,1.1) if f=="lever" else (2.5,-7.4,1.0); p=(-1.9,-7.2,.6) if W=="lever_down" else p; o.location=p; o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat("-Z","Y").to_euler(); S.render.resolution_x=760; S.render.resolution_y=960; S.render.filepath=os.path.join(HERE,"out",W+".png"); bpy.ops.render.render(write_still=True)
