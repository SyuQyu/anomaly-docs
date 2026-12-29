import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
HERE=os.path.dirname(os.path.abspath(__file__)); bpy.ops.wm.read_factory_settings(use_empty=True); CZ=4.9
with bpy.data.libraries.load(os.path.join(HERE,"h","dio_baked.blend")) as (a,b): b.objects=["Diorama"]
d=bpy.data.objects["Diorama"]; bpy.context.scene.collection.objects.link(d); d.location=(0,0,CZ); d.name="PortalShop"
def tex(n,f,alpha=False):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; p=t.nodes["Principled BSDF"]; x=t.nodes.new("ShaderNodeTexImage"); x.image=bpy.data.images.load(os.path.join(HERE,"h",f)); x.image.pack(); t.links.new(x.outputs[0],p.inputs["Base Color"]); p.inputs["Roughness"].default_value=.6
    if alpha: t.links.new(x.outputs[1],p.inputs["Alpha"])
    return m
d.data.materials.clear(); d.data.materials.append(tex("M_shop","dio.png"))
def sphere(n,r,inward,m,fu):
    b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=40,v_segments=20,radius=r); bmesh.ops.recalc_face_normals(b,faces=b.faces)
    if inward: bmesh.ops.reverse_faces(b,faces=b.faces)
    uv=b.loops.layers.uv.new("UVMap")
    for f in b.faces:
        f.smooth=True; c=f.calc_center_median(); uc=fu(c)
        for l in f.loops:
            q=l.vert.co; u=fu(q) if math.hypot(q.x,q.y)>1e-4 else uc
            while u-uc>.5: u-=1
            while u-uc<-.5: u+=1
            l[uv].uv=(u,.5+math.asin(max(-1,min(1,q.z/r)))/pi)
    me=bpy.data.meshes.new(n); b.to_mesh(me); b.free(); me.materials.append(m); o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o); o.location=(0,0,CZ)
sphere("PortalRoom",3.74,True,tex("M_room","room.png"),lambda q:math.atan2(q.y,-q.x)/(2*pi)+.5)
sphere("PortalGlass",3.8,False,tex("M_glass","glass.png",True),lambda q:(math.atan2(q.y,q.x)/(2*pi)+.75)%1)
b=bmesh.new(); uv=b.loops.layers.uv.new("UVMap"); R=[]; nr,ns=8,40; A=math.radians(66)
for i in range(nr+1):
    t=A*i/nr; R.append([b.verts.new((3.68*math.sin(t)*math.cos(2*pi*k/ns),3.68*math.sin(t)*math.sin(2*pi*k/ns),-3.68*math.cos(t))) for k in range(ns)] if i else [b.verts.new((0,0,-3.68))])
for i in range(nr):
    for k in range(ns):
        f=b.faces.new((R[0][0],R[1][k],R[1][(k+1)%ns]) if i==0 else (R[i][k],R[i+1][k],R[i+1][(k+1)%ns],R[i][(k+1)%ns])); f.smooth=True
        f.normal_update()
        if f.normal.dot(f.calc_center_median())>0: f.normal_flip()
        for l in f.loops: q=l.vert.co; h=math.hypot(q.x,q.y)+1e-9; s=math.acos(max(-1,min(1,-q.z/3.68)))/A*.5; l[uv].uv=(.5+s*q.x/h,.5+s*q.y/h)
me=bpy.data.meshes.new("PortalVortex"); b.to_mesh(me); me.materials.append(tex("M_vortex","vortex.png")); o=bpy.data.objects.new("PortalVortex",me); bpy.context.scene.collection.objects.link(o); o.location=(0,0,CZ)
with bpy.data.libraries.load(os.path.join(HERE,"h","portal.blend")) as (a,b): b.objects=["Bulbs"]
o=bpy.data.objects["Bulbs"]; bpy.context.scene.collection.objects.link(o); o.name="PortalBulbs"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE,"h","game_inner.blend")); print("DONE inner")
bpy.data.objects.remove(bpy.data.objects["PortalGlass"]); bpy.data.objects.remove(bpy.data.objects["PortalShop"]); bpy.data.objects.remove(bpy.data.objects["PortalRoom"]); bpy.data.objects.remove(bpy.data.objects["PortalVortex"])
b=bmesh.new(); uv=b.loops.layers.uv.new("UVMap"); NR,NS=12,48; r=3.8
for side in (-1,1):
    G=[]
    for i in range(NR+1):
        t=pi/2*i/NR; G.append([b.verts.new((r*math.sin(t)*math.cos(2*pi*k/NS),side*r*math.cos(t),r*math.sin(t)*math.sin(2*pi*k/NS))) for k in range(NS)] if i else [b.verts.new((0,side*r,0))])
    for i in range(NR):
        for k in range(NS):
            j=(k+1)%NS; f=b.faces.new((G[0][0],G[1][k],G[1][j]) if i==0 else (G[i][k],G[i+1][k],G[i+1][j],G[i][j])); f.smooth=True; f.normal_update()
            if f.normal.dot(f.calc_center_median())<0: f.normal_flip()
            for l in f.loops: q=l.vert.co; l[uv].uv=(.5-side*q.x/(2*r*1.02),.5+q.z/(2*r*1.02))
me=bpy.data.meshes.new("PortalGlobe"); b.to_mesh(me); me.materials.append(tex("M_globe","globe.png")); o=bpy.data.objects.new("PortalGlobe",me); bpy.context.scene.collection.objects.link(o); o.location=(0,0,CZ)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE,"h","game_inner.blend")); print("DONE globe")
