import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mats import *
import json
HERE=os.path.dirname(os.path.abspath(__file__)); W=sys.argv[-1]; f=W.split("_")[0]; bpy.ops.wm.open_mainfile(filepath=os.path.join(HERE,"out","game_"+f+".blend")); S=bpy.context.scene; S.render.engine="CYCLES"
P=bpy.context.preferences.addons["cycles"].preferences; P.compute_device_type="OPTIX"; P.get_devices(); [setattr(d,"use",True) for d in P.devices]; S.cycles.device="GPU"; S.cycles.samples=64; S.cycles.use_denoising=True
G=lambda n:bpy.data.objects[n]
def area(p,sz,e,c,t):
    l=bpy.data.lights.new("a","AREA"); l.size=sz; l.energy=e; l.color=c; o=bpy.data.objects.new("a",l); o.location=p; o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat("-Z","Y").to_euler(); S.collection.objects.link(o)
s=T("Wall"); wall=s.done(s.scale(s.mix(s.noise(.4,.35,.65),"4A4842","37352F"),s.noise(4,.3,.7,a=.7,b=1.2)),s.noise(3,.3,.7),.85,.95,0,0,.4,dust=0)
def room(y,z): b=bmesh.new(); box(b,(0,y+.25,0),(60,.5,60)); obj("w",b,[wall],smooth=False); b=bmesh.new(); box(b,(0,0,z-.25),(60,60,.5)); obj("fl",b,[wall],smooth=False)
ink=mat("I","EBE1C8",.9); se="C:/Windows/Fonts/courbd.ttf"; RXY=(1400,900); lens=50
if f=="shelf":
    t=(0,0,5.4); p=(3,-31,7); lens=33; t=(.6,0,5.4); x=[-10.2,-1.6,8.9]
    for i,n in enumerate(("Shelf1","Shelf2","Shelf3")): G(n).location=(x[i],0,0); text(("FLUIDS","PARTS","TOOLS")[i],.72,TR(x[i],-1.24 if i==0 else -1.23,10.5),ink,se,.002)
    if W=="shelf_close": t=(-10.2,0,8.6); p=(-15.6,-9,9.4); lens=40
    room(1.6,0); area((-9,-13,16),5,5200,(1,.82,.6),(-6,0,5)); area((14,-14,12),5,3600,(.8,.88,1),(6,0,5))
elif f=="scale":
    t=(0,-.3,-.25); p=(3.2,-9.6,.4); room(0,-9); am=mat("Am","F0A63A",.5,0,6)
    mo="C:/Windows/Fonts/consolab.ttf"; cx=-.52; [text(q,z,TR(cx,-.755,y),am,mo,.001) for q,z,y in (("BAY 1  LOAD SCALE",.27,.78),("1,191 kg",.62,.24),("SPEC  1,190 kg",.27,-.32))]
    area((-3,-6,5),2,700,(1,.82,.6),t); area((5,-6,1),2,140,(.7,.82,1),t)
else:
    J=json.load(open(os.path.join(HERE,"out","phone.json"))); off=W=="phone_off"; G("PhoneHandset").matrix_world=Matrix(J["off" if off else "rest"]); G("CordRest" if off else "CordOff").hide_render=True
    b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=16,v_segments=10,radius=.14); b.transform(TR(*J["lamp"])); obj("lamp",b,[mat("L","7A0E0A",.2)])
    t=(-.6,0,1.1) if not off else (-1.9,0,.8); p=(4.4,-11.5,6.6) if not off else (1.6,-13.5,8.6); room(6,0); area((-6,-6,8),2.5,1300,(1,.82,.6),t); area((7,-5,4),3,260,(.7,.82,1),t)
wd=bpy.data.worlds.new("w"); S.world=wd; wd.use_nodes=True; wd.node_tree.nodes["Background"].inputs[0].default_value=(.3,.4,.45,1); wd.node_tree.nodes["Background"].inputs[1].default_value=.15; S.view_settings.view_transform="AgX"
c=bpy.data.cameras.new("c"); c.lens=lens; o=bpy.data.objects.new("c",c); S.collection.objects.link(o); S.camera=o; o.location=p; o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat("-Z","Y").to_euler(); S.render.resolution_x,S.render.resolution_y=RXY; S.render.filepath=os.path.join(HERE,"out",W+".png"); bpy.ops.render.render(write_still=True); print("DONE",W)
