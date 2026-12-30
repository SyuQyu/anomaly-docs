import bpy, bmesh, math, random
from mathutils import Matrix, Vector
pi=math.pi
def mat(n,col,rough=.5,metal=0,emit=0,ecol=None,wear=None,noise=.0):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; b=t.nodes["Principled BSDF"]
    c=tuple(int(col[i:i+2],16)/255 for i in (0,2,4)); c=tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(1,)
    b.inputs["Base Color"].default_value=c; b.inputs["Roughness"].default_value=rough; b.inputs["Metallic"].default_value=metal
    if emit: b.inputs["Emission Color"].default_value=c; b.inputs["Emission Strength"].default_value=emit
    if noise or wear:
        N=t.nodes.new; L=t.links.new
        tc=N("ShaderNodeTexCoord"); nz=N("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=1.6; nz.inputs["Detail"].default_value=9; nz.inputs["Roughness"].default_value=.65; L(tc.outputs["Object"],nz.inputs["Vector"])
        mr=N("ShaderNodeMapRange"); mr.inputs["From Min"].default_value=.3; mr.inputs["From Max"].default_value=.7; mr.inputs["To Min"].default_value=1-noise; mr.inputs["To Max"].default_value=1+noise; L(nz.outputs["Fac"],mr.inputs["Value"])
        mul=N("ShaderNodeVectorMath"); mul.operation="SCALE"; mul.inputs[0].default_value=c[:3]; L(mr.outputs["Result"],mul.inputs["Scale"]); out=mul.outputs[0]
        if wear:
            w=tuple((int(wear[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
            bv=N("ShaderNodeBevel"); bv.inputs["Radius"].default_value=.09; g=N("ShaderNodeNewGeometry"); d=N("ShaderNodeVectorMath"); d.operation="DOT_PRODUCT"; L(bv.outputs[0],d.inputs[0]); L(g.outputs["Normal"],d.inputs[1])
            r=N("ShaderNodeMapRange"); r.inputs["From Min"].default_value=.995; r.inputs["From Max"].default_value=.86; L(d.outputs["Value"],r.inputs["Value"])
            n2=N("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value=5; n2.inputs["Detail"].default_value=6; L(tc.outputs["Object"],n2.inputs["Vector"])
            r2=N("ShaderNodeMapRange"); r2.inputs["From Min"].default_value=.42; r2.inputs["From Max"].default_value=.6; L(n2.outputs["Fac"],r2.inputs["Value"])
            mm=N("ShaderNodeMath"); mm.operation="MULTIPLY"; L(r.outputs["Result"],mm.inputs[0]); L(r2.outputs["Result"],mm.inputs[1])
            mx=N("ShaderNodeMix"); mx.data_type="RGBA"; L(mm.outputs[0],mx.inputs["Factor"]); L(out,mx.inputs[6]); mx.inputs[7].default_value=w; out=mx.outputs[2]
        L(out,b.inputs["Base Color"])
    return m
def obj(n,bm,m,smooth=True,angle=35,par=None):
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new(n); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o)
    for x in (m if isinstance(m,(list,tuple)) else [m]): me.materials.append(x)
    if smooth:
        for p in me.polygons: p.use_smooth=True
        me.set_sharp_from_angle(angle=math.radians(angle))
    return o
def lathe(prof,n=64,axis="Y",closed=True,bm=None,mi=0):
    bm=bm or bmesh.new(); R=[]
    for i in range(n):
        a=2*pi*i/n; c,s=math.cos(a),math.sin(a)
        R.append([bm.verts.new((r*c,y,r*s) if axis=="Y" else (r*c,r*s,y)) for r,y in prof])
    k=len(prof)
    for i in range(n):
        A,B=R[i],R[(i+1)%n]
        for j in range(k if closed else k-1):
            f=bm.faces.new((A[j],A[(j+1)%k],B[(j+1)%k],B[j])); f.material_index=mi
    return bm
def box(bm,c,s,M=None,mi=0,bev=0,taper=None):
    v=bmesh.ops.create_cube(bm,size=1)["verts"]
    for q in v:
        q.co=Vector((q.co.x*s[0],q.co.y*s[1],q.co.z*s[2]))
        if taper and q.co.z>0: q.co.x*=taper[0]; q.co.y*=taper[1]
    F={f for q in v for f in q.link_faces}
    for f in F: f.material_index=mi
    if bev:
        E={e for q in v for e in q.link_edges}; r=bmesh.ops.bevel(bm,geom=list(E),offset=bev,segments=1,affect="EDGES",profile=.5,material=-1); v=list({q for f in r["faces"] for q in f.verts}|{q for q in v if q.is_valid})
    T=Matrix.Translation(c)@(M or Matrix()); 
    for q in v: q.co=T@q.co
    return v
def cyl(bm,c,r,h,M=None,n=12,mi=0,r2=None,bev=0):
    v=bmesh.ops.create_cone(bm,cap_ends=True,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=h)["verts"]
    for f in {f for q in v for f in q.link_faces}: f.material_index=mi
    if bev:
        E={e for q in v for e in q.link_edges if abs(e.calc_face_angle(0))>1}; rr=bmesh.ops.bevel(bm,geom=list(E),offset=bev,segments=1,affect="EDGES",material=-1); v=list({q for f in rr["faces"] for q in f.verts}|{q for q in v if q.is_valid})
    T=Matrix.Translation(c)@(M or Matrix())
    for q in v: q.co=T@q.co
    return v
def tube(bm,pts,r,n=8,mi=0):
    P=[Vector(p) for p in pts]; R=[]; up=Vector((0,0,1))
    for i,p in enumerate(P):
        d=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized(); a=d.cross(up if abs(d.x)<.6 and False else (Vector((1,0,0)) if abs(d.x)<.7 else up)).normalized(); b=d.cross(a)
        R.append([bm.verts.new(p+(a*math.cos(2*pi*k/n)+b*math.sin(2*pi*k/n))*r) for k in range(n)])
    for A,B in zip(R,R[1:]):
        for k in range(n): bm.faces.new((A[k],A[(k+1)%n],B[(k+1)%n],B[k])).material_index=mi
    bm.faces.new(R[0]).material_index=mi; bm.faces.new(R[-1]).material_index=mi
def bez(a,b,c,d,n=14):
    a,b,c,d=map(Vector,(a,b,c,d)); return [a*(1-t)**3+b*3*t*(1-t)**2+c*3*t*t*(1-t)+d*t**3 for t in [i/n for i in range(n+1)]]
RX=lambda a:Matrix.Rotation(a,4,"X"); RY=lambda a:Matrix.Rotation(a,4,"Y"); RZ=lambda a:Matrix.Rotation(a,4,"Z")
