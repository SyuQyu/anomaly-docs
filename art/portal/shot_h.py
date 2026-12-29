import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
HERE=os.path.dirname(os.path.abspath(__file__)); ARG=sys.argv[sys.argv.index("--")+1:]; mode=ARG[0]
bpy.ops.wm.open_mainfile(filepath=os.path.join(HERE,"h","portal.blend")); S=bpy.context.scene; S.render.engine="CYCLES"; CZ=4.9
P=bpy.context.preferences.addons["cycles"].preferences
P.compute_device_type="OPTIX"; P.get_devices(); [setattr(d,"use",True) for d in P.devices]; S.cycles.device="GPU"
with bpy.data.libraries.load(os.path.join(HERE,"h","dio_baked.blend")) as (a,b): b.objects=["Diorama"]
d=bpy.data.objects["Diorama"]; S.collection.objects.link(d); d.location=(0,0,CZ); d.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=2.6
def node(n): m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; [t.nodes.remove(x) for x in list(t.nodes) if x.type!="OUTPUT_MATERIAL"]; return m,t,t.nodes["Material Output"]
m,t,o=node("Pano"); N=t.nodes.new; L=t.links.new
g=N("ShaderNodeNewGeometry"); tr=N("ShaderNodeBsdfTransparent"); e=N("ShaderNodeEmission"); mx=N("ShaderNodeMixShader"); im=N("ShaderNodeTexEnvironment"); im.image=bpy.data.images.load(os.path.join(HERE,"h","room.png")); tc=N("ShaderNodeTexCoord"); L(tc.outputs["Object"],im.inputs[0]); L(im.outputs[0],e.inputs[0]); e.inputs[1].default_value=2.4
L(g.outputs["Backfacing"],mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(e.outputs[0],mx.inputs[2]); L(mx.outputs[0],o.inputs[0])
b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=48,v_segments=24,radius=3.74); pan=obj("Pano",b,m); pan.location=(0,0,CZ)
b=bmesh.new(); uvl=b.loops.layers.uv.new("UVMap"); nr,ns=9,48; RR=[]
for i in range(nr+1):
    ph=math.radians(90-(90-24)*i/nr); rr=3.68*math.cos(ph); RR.append([b.verts.new((rr*math.cos(2*pi*k/ns),rr*math.sin(2*pi*k/ns),-3.68*math.sin(ph))) for k in range(ns)] if i else [b.verts.new((0,0,-3.68))])
for i in range(nr):
    for k in range(ns):
        A,B=RR[i],RR[i+1]; f=b.faces.new((A[0],B[k],B[(k+1)%ns]) if i==0 else (A[k],B[k],B[(k+1)%ns],A[(k+1)%ns]))
        for lp in f.loops: ph=math.acos(max(-1,min(1,-lp.vert.co.z/3.68)))/math.radians(66); h=math.hypot(lp.vert.co.x,lp.vert.co.y)+1e-9; lp[uvl].uv=(.5+.5*ph*lp.vert.co.x/h,.5+.5*ph*lp.vert.co.y/h)
m,t,o=node("Vortex"); N=t.nodes.new; L=t.links.new; e=N("ShaderNodeEmission"); im=N("ShaderNodeTexImage"); im.image=bpy.data.images.load(os.path.join(HERE,"h","vortex.png")); L(im.outputs[0],e.inputs[0]); e.inputs[1].default_value=1.3; g=N("ShaderNodeNewGeometry"); tr=N("ShaderNodeBsdfTransparent"); mx=N("ShaderNodeMixShader"); L(g.outputs["Backfacing"],mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(e.outputs[0],mx.inputs[2]); L(mx.outputs[0],o.inputs[0])
vor=obj("Vortex",b,m); vor.location=(0,0,CZ)
m,t,o=node("Glass"); N=t.nodes.new; L=t.links.new; im=N("ShaderNodeTexImage"); im.image=bpy.data.images.load(os.path.join(HERE,"h","glass.png")); df=N("ShaderNodeBsdfPrincipled"); df.inputs["Roughness"].default_value=.55; tr=N("ShaderNodeBsdfTransparent"); mx=N("ShaderNodeMixShader"); g=N("ShaderNodeNewGeometry"); iv=N("ShaderNodeMath"); iv.operation="SUBTRACT"; iv.inputs[0].default_value=1; L(g.outputs["Backfacing"],iv.inputs[1]); mm=N("ShaderNodeMath"); mm.operation="MULTIPLY"; L(im.outputs[1],mm.inputs[0]); L(iv.outputs[0],mm.inputs[1]); L(im.outputs[0],df.inputs["Base Color"]); L(im.outputs[0],df.inputs["Emission Color"]); df.inputs["Emission Strength"].default_value=.12; L(mm.outputs[0],mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(df.outputs[0],mx.inputs[2]); L(mx.outputs[0],o.inputs[0])
b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=48,v_segments=24,radius=3.8); b.loops.layers.uv.verify(); sh=obj("GlassBall",b,m); sh.location=(0,0,CZ)
uv=sh.data.uv_layers.active.data
for p in sh.data.polygons:
    us=[]
    for li in p.loop_indices:
        c_=sh.data.vertices[sh.data.loops[li].vertex_index].co; us.append([(math.atan2(c_.y,c_.x)/(2*pi)+.75)%1,.5+math.asin(max(-1,min(1,c_.z/3.8)))/pi])
    if max(u[0] for u in us)-min(u[0] for u in us)>.5:
        for u in us: u[0]+=1 if u[0]<.5 else 0
    for li,u in zip(p.loop_indices,us): uv[li].uv=u
wd=bpy.data.worlds.new("w"); S.world=wd; wd.use_nodes=True; wd.node_tree.nodes["Background"].inputs[0].default_value=(.03,.037,.042,1); wd.node_tree.nodes["Background"].inputs[1].default_value=.35
b=bmesh.new(); bmesh.ops.create_grid(b,x_segments=1,y_segments=1,size=80); gr=obj("Ground",b,mat("asphalt","26241F",.6,0,noise=.35))
def area(p,s,en,c,tg=(0,0,5)):
    l=bpy.data.lights.new("a","AREA"); l.size=s; l.energy=en; l.color=c; q=bpy.data.objects.new("a",l); q.location=p; q.rotation_euler=(Vector(tg)-Vector(p)).to_track_quat("-Z","Y").to_euler(); S.collection.objects.link(q)
area((-9,16,13),6,2300,(.55,.66,.75)); area((10,-15,12),6,1500,(.55,.64,.72)); area((-13,-10,9),5,650,(.75,.6,.45)); area((13,3,8),4,900,(.6,.66,.7)); area((-13,-1,8),4,700,(.65,.62,.6))
for s in (-1,1):
    l=bpy.data.lights.new("b","SPOT"); l.energy=900; l.color=(1,.66,.33); l.spot_size=1.9; l.spot_blend=.6; l.shadow_soft_size=.2; q_=bpy.data.objects.new("b",l); q_.location=(.1*s,s*2.75,CZ+6.35); q_.rotation_euler=(Vector((0,s*2.6,0))-q_.location).to_track_quat("-Z","Y").to_euler(); S.collection.objects.link(q_)
    l=bpy.data.lights.new("g","AREA"); l.size=2.4; l.energy=60; l.color=(1,.5,.22); q_=bpy.data.objects.new("g",l); q_.location=(0,s*3.9,3.4); q_.rotation_euler=(Vector((0,s*8,0))-q_.location).to_track_quat("-Z","Y").to_euler(); S.collection.objects.link(q_)
c=bpy.data.cameras.new("c"); cam=bpy.data.objects.new("c",c); S.collection.objects.link(cam); S.camera=cam; c.lens=34; S.view_settings.view_transform="AgX"; S.view_settings.look="AgX - Medium High Contrast"; S.view_settings.exposure=.75
pose_v=vor
def pose(az,dist=20,h=5.2,tz=5.9,t=0):
    a=math.radians(az); cam.location=(dist*math.sin(a),-dist*math.cos(a),h); cam.rotation_euler=(Vector((0,0,tz))-cam.location).to_track_quat("-Z","Y").to_euler()
    vor.rotation_euler=(0,0,math.radians(-t*2))
    bpy.data.objects["Ring"].rotation_euler=(RZ(math.radians(35+t*.5))@RX(.35)).to_euler()
S.cycles.use_denoising=True; S.cycles.denoiser="OPTIX"; S.cycles.transparent_max_bounces=16; S.cycles.max_bounces=5
if mode=="still":
    S.render.resolution_x=S.render.resolution_y=int(ARG[1]); S.cycles.samples=int(ARG[2])
    for az in ARG[3:]: pose(float(az)); S.render.filepath=os.path.join(HERE,"h",f"v{az}.png"); bpy.ops.render.render(write_still=True)
else:
    S.render.use_persistent_data=True; S.render.resolution_x=S.render.resolution_y=480; S.cycles.samples=16; n=int(ARG[1])
    for i in range(int(ARG[2]),n,int(ARG[3])): pose(360*i/n,t=360*i/n); S.render.filepath=os.path.join(HERE,"h","turn",f"{i:03d}.png"); bpy.ops.render.render(write_still=True)
print("DONE")
