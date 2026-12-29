import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
bpy.ops.wm.read_factory_settings(use_empty=True)
HERE=os.path.dirname(os.path.abspath(__file__)); CZ=4.9; random.seed(11)
def lin(h): return tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
def grime(n,a,b,cut=.5,soft=.08,scale=1.4,ra=.5,rb=.9,ma=0,mb=0,dust="4A4036",dustk=.55):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; N=t.nodes.new; L=t.links.new; p=t.nodes["Principled BSDF"]
    tc=N("ShaderNodeTexCoord"); z=N("ShaderNodeTexNoise"); z.inputs["Scale"].default_value=scale; z.inputs["Detail"].default_value=12; z.inputs["Roughness"].default_value=.7; L(tc.outputs["Object"],z.inputs["Vector"])
    r=N("ShaderNodeMapRange"); r.inputs["From Min"].default_value=cut-soft; r.inputs["From Max"].default_value=cut+soft; L(z.outputs["Fac"],r.inputs["Value"])
    f=N("ShaderNodeTexNoise"); f.inputs["Scale"].default_value=scale*7; f.inputs["Detail"].default_value=8; L(tc.outputs["Object"],f.inputs["Vector"]); fr=N("ShaderNodeMapRange"); fr.inputs["From Min"].default_value=.3; fr.inputs["From Max"].default_value=.7; fr.inputs["To Min"].default_value=.45; fr.inputs["To Max"].default_value=1.35; L(f.outputs["Fac"],fr.inputs["Value"])
    x=N("ShaderNodeMix"); x.data_type="RGBA"; x.inputs[6].default_value=lin(a); x.inputs[7].default_value=lin(b); L(r.outputs[0],x.inputs["Factor"])
    s=N("ShaderNodeVectorMath"); s.operation="SCALE"; L(x.outputs[2],s.inputs[0]); L(fr.outputs[0],s.inputs["Scale"])
    g=N("ShaderNodeNewGeometry"); sp=N("ShaderNodeSeparateXYZ"); L(g.outputs["Normal"],sp.inputs[0]); dr=N("ShaderNodeMapRange"); dr.inputs["From Min"].default_value=.2; dr.inputs["From Max"].default_value=1; dr.inputs["To Max"].default_value=dustk; L(sp.outputs["Z"],dr.inputs["Value"]); d=N("ShaderNodeMix"); d.data_type="RGBA"; L(dr.outputs[0],d.inputs["Factor"]); L(s.outputs[0],d.inputs[6]); d.inputs[7].default_value=lin(dust)
    ao=N("ShaderNodeAmbientOcclusion"); ao.inputs["Distance"].default_value=.7; ao.samples=6; q=N("ShaderNodeVectorMath"); q.operation="SCALE"; L(d.outputs[2],q.inputs[0]); L(ao.outputs["AO"],q.inputs["Scale"]); L(q.outputs[0],p.inputs["Base Color"])
    for k,u,v in (("Roughness",ra,rb),("Metallic",ma,mb)):
        o=N("ShaderNodeMapRange"); o.inputs["To Min"].default_value=u; o.inputs["To Max"].default_value=v; L(r.outputs[0],o.inputs["Value"]); L(o.outputs[0],p.inputs[k])
    bp=N("ShaderNodeBump"); bp.inputs["Strength"].default_value=.35; bp.inputs["Distance"].default_value=.06; L(f.outputs["Fac"],bp.inputs["Height"]); L(bp.outputs[0],p.inputs["Normal"])
    return m
rubber=grime("Rubber","302D2B","5E5142",.56,.12,.9,.8,.95,dustk=.6); rust=grime("Rust","7A4326","3B2A22",.5,.1,1.7,.9,.7,.1,.5,dust="4B3322",dustk=.35); iron=grime("Iron","4A423C","6A3A20",.52,.06,1.9,.5,.95,.8,.05,dust="42352B",dustk=.35)
paint=grime("OldPaint","E2D3A8","2A2624",.655,.03,2.3,.75,.9,dustk=.15); road=grime("Road","5A554F","3A3530",.5,.15,1.1,.9,.9,dust="4A433B",dustk=.5); dirt=grime("Dirt","1C1613","0E0B0A",.5,.2,1.3,.55,.35,dustk=0)
skin=grime("Skin","6B6158","231C19",.53,.12,2.2,.32,.5,dustk=.05); nail=grime("Nail","120E0C","2E241B",.5,.1,3,.35,.6,dustk=0); bulb=mat("Bulb","FFC271",.4,emit=9)
up=Matrix.Translation((0,0,CZ)); LEAN=RX(math.radians(-3))@RY(math.radians(4))
def vtube(bm,pts,rs,n=10,mi=0):
    P=[Vector(p) for p in pts]; R=[]; pa=None
    for i,p in enumerate(P):
        d=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized()
        a=(pa-d*pa.dot(d)).normalized() if pa else d.cross(Vector((.3,1,.2))).normalized(); pa=a; b=d.cross(a)
        R.append([bm.verts.new(p+(a*math.cos(2*pi*k/n)+b*math.sin(2*pi*k/n))*rs[i]) for k in range(n)])
    for A,B in zip(R,R[1:]):
        for k in range(n): bm.faces.new((A[k],A[(k+1)%n],B[(k+1)%n],B[k])).material_index=mi
    bm.faces.new(R[0]).material_index=mi; bm.faces.new(R[-1]).material_index=mi
def resample(pts,step):
    P=[Vector(p) for p in pts]; o=[P[0]]; acc=0
    for a,b in zip(P,P[1:]):
        L_=(b-a).length; s=step-acc
        while s<=L_: o.append(a+(b-a)*(s/L_)); s+=step
        acc=(acc+L_)%step
    return o
def chain(bm,pts,size=.36,r=.085):
    P=resample(pts,size*1.32)
    for i in range(len(P)-1):
        d=(P[i+1]-P[i]).normalized(); q=d.to_track_quat("X","Z").to_matrix().to_4x4(); M=Matrix.Translation((P[i]+P[i+1])/2)@q@RX(pi/2*(i%2)+.3)
        ring=[]
        for k in range(8):
            a=2*pi*k/8; c=Vector((size*.98*math.cos(a),size*.6*math.sin(a),0)); n_=Vector((math.cos(a),math.sin(a),0)); ring.append([bm.verts.new(M@(c+(n_*math.cos(2*pi*j/4)+Vector((0,0,1))*math.sin(2*pi*j/4))*r)) for j in range(4)])
        for k in range(8):
            for j in range(4): bm.faces.new((ring[k][j],ring[(k+1)%8][j],ring[(k+1)%8][(j+1)%4],ring[k][(j+1)%4]))
# tire: worn, missing blocks, dented
prof=[(4.78,-1.0),(5.02,-1.22),(5.45,-1.4),(5.95,-1.37),(6.25,-1.2),(6.36,-.98),(6.4,-.5),(6.42,0),(6.4,.5),(6.36,.98),(6.25,1.2),(5.95,1.37),(5.45,1.4),(5.02,1.22),(4.78,1.0)]
bm=lathe(prof,72); N=38
for i in range(N):
    for side in (1,-1):
        if random.random()<.13: continue
        a=2*pi*(i+(0 if side>0 else .5))/N; h=random.uniform(.16,.36)
        box(bm,(0,0,0),(h,.98,.68),RY(-a)@Matrix.Translation((6.36+h/2,side*.62,0))@RX(side*.42+random.uniform(-.06,.06))@RY(random.uniform(-.08,.08)),0,.05)
        if random.random()<.85: box(bm,(0,0,0),(.22,.36,.5),RY(-a)@Matrix.Translation((6.3,side*1.24,.05))@RZ(-side*.62),0,.04)
for v in bm.verts:
    a=math.atan2(v.co.z,v.co.x); k=1+.012*math.sin(3*a+1)+.009*math.sin(7*a)
    v.co.x*=k; v.co.z*=k; v.co.y+=.09*math.sin(2*a+.6)
tire=obj("Tire",bm,[rubber])
def letters(txt,size,rad,side):
    B=bmesh.new(); f=bpy.data.fonts.load("C:/Windows/Fonts/impact.ttf"); W=[]; O=[]
    for ch in txt:
        if ch==" ": W.append(size*.36); O.append(None); continue
        cu=bpy.data.curves.new("c","FONT"); cu.body=ch; cu.font=f; cu.size=size; cu.extrude=.035; cu.resolution_u=3; cu.align_x="CENTER"; o=bpy.data.objects.new("c",cu); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update(); O.append(bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))); W.append(o.dimensions.x); bpy.data.objects.remove(o)
    gap=size*.12; x=-(sum(W)+gap*(len(W)-1))/2
    for i,(me,w) in enumerate(zip(O,W)):
        c=x+w/2; x+=w+gap
        if not me: continue
        jit=random.uniform(-.05,.05); dz=0; 
        if i==14: jit=.5; dz=-.3
        me.transform(RZ(0 if side<0 else pi)@RY(c/rad)@Matrix.Translation((0,-1.4-.03,rad-size*.36+dz))@RY(jit)@RX(pi/2)); B.from_mesh(me)
    return B
b1=letters("CAR REPAIR SHOP",1.3,5.66,-1); b2=letters("CAR REPAIR SHOP",1.3,5.66,1); me=bpy.data.meshes.new("t"); b2.to_mesh(me); b1.from_mesh(me); let=obj("Letters",b1,paint,smooth=False)
for v in let.data.vertices:
    a=math.atan2(v.co.z,v.co.x); k=1+.012*math.sin(3*a+1)+.009*math.sin(7*a); v.co.x*=k; v.co.z*=k; v.co.y+=.09*math.sin(2*a+.6)
bm=lathe([(4.42,-1.12),(4.55,-1.3),(5.0,-1.38),(5.08,-1.24),(4.84,-1.05),(4.84,1.05),(5.08,1.24),(5.0,1.38),(4.55,1.3),(4.42,1.12),(4.5,.8),(4.5,-.8)],72)
for i in range(18):
    for s in (1,-1):
        if random.random()<.25: continue
        cyl(bm,(0,0,0),.13,.17,RY(-2*pi*(i+.5)/18)@Matrix.Translation((4.78,s*1.38,0))@RX(pi/2),6,bev=.02)
for v in bm.verts: a=math.atan2(v.co.z,v.co.x); k=1+.01*math.sin(3*a+1); v.co.x*=k; v.co.z*=k; v.co.y+=.09*math.sin(2*a+.6)
rim=obj("Rim",bm,rust)
for o in (tire,let,rim): o.data.transform(up@LEAN)
# broken ring that turns
bm=bmesh.new(); r=4.12; sec=[(r-.17,-.2),(r,-.24),(r,.24),(r-.17,.2)]; seg=56; gone=7; R=[]
for i in range(seg-gone+1):
    a=2*pi*i/seg; j=random.uniform(-.03,.03) if i not in (0,seg-gone) else .1; R.append([bm.verts.new(((q+j)*math.cos(a),y*(1 if i%9 else .8),(q+j)*math.sin(a))) for q,y in sec])
for A,B in zip(R,R[1:]):
    for k in range(4): bm.faces.new((A[k],A[(k+1)%4],B[(k+1)%4],B[k]))
bm.faces.new(R[0]); bm.faces.new(R[-1])
for i in range(22): 
    a=2*pi*(i+.5)/seg*2.1
    if a<2*pi*(seg-gone)/seg: cyl(bm,(0,0,0),.05,.42,RY(-a)@Matrix.Translation((r+.12,random.uniform(-.1,.1),0))@RY(pi/2)@RX(random.uniform(-.4,.4)),5,r2=.0)
ring=obj("Ring",bm,rust); ring.location=(0,0,CZ)
# road burst open
bm=bmesh.new(); cone=bmesh.ops.create_circle(bm,cap_ends=True,segments=40,radius=6.4,matrix=Matrix.Translation((0,0,.03)))
pit=obj("Pit",bm,dirt)
bm=bmesh.new()
def slab(r0,r1,a0,a1,t,tilt,lift):
    j=lambda k:random.uniform(-k,k); ps=[(r0+j(.12),a0+j(.03)),(r1+j(.35),a0+j(.05)),(r1+j(.4),(a0+a1)/2+j(.05)),(r1+j(.35),a1+j(.05)),(r0+j(.12),a1+j(.03))]
    C=Vector(((r0+r1)/2*math.cos((a0+a1)/2),(r0+r1)/2*math.sin((a0+a1)/2),0)); ax=Vector((-math.sin((a0+a1)/2),math.cos((a0+a1)/2),0)); M=Matrix.Translation(C+Vector((0,0,lift)))@Matrix.Rotation(tilt,4,ax)@Matrix.Rotation(j(.07),4,"X")@Matrix.Translation(-C)
    T=[bm.verts.new(M@Vector((r_*math.cos(a)*.985,r_*math.sin(a)*.985,0))) for r_,a in ps]; B=[bm.verts.new(M@Vector((r_*math.cos(a),r_*math.sin(a),-t))) for r_,a in ps]
    bm.faces.new(T); bm.faces.new(B[::-1]); [bm.faces.new((T[i],B[i],B[(i+1)%5],T[(i+1)%5])) for i in range(5)]
for r0,r1,n,o in ((3.9,5.3,13,0),(5.3,6.6,17,.2),(6.6,7.6,21,.05)):
    for i in range(n):
        a0=2*pi*(i+o)/n+.02; a1=2*pi*(i+1+o)/n-.02; m_=(a0+a1)/2; side=abs(math.cos(m_)); door=side<.5
        if r0>6.5 and random.random()<.35: continue
        k=(7.8-r0)/4; slab(r0,r1,a0,a1,.45,(-.06 if door else -(.15+.5*k*side)*random.uniform(.6,1.2)),(.05 if door else .1+.62*k*side*random.uniform(.7,1.25)))
for i in range(46):
    a=random.uniform(0,2*pi); 
    if abs(math.cos(a))<.42: continue
    q=random.uniform(4.2,8.3); s=random.uniform(.12,.42); box(bm,(q*math.cos(a),q*math.sin(a),s*.3),(s,s*random.uniform(.6,1),s*.6),RZ(random.uniform(0,6))@RX(random.uniform(-.6,.6)),0,s*.12)
slabs=obj("Slabs",bm,road,smooth=False)
bm=bmesh.new()
for a,l in ((.35,1.6),(.12,1.2),(-.42,1.4),(2.75,1.7),(3.2,1.1),(3.6,1.5)):
    p=Vector((6.0*math.cos(a),6.0*math.sin(a),.2)); vtube(bm,bez(p,p+Vector((.3*math.cos(a),.3*math.sin(a),l*.5)),p+Vector((.5*math.cos(a+.6),.5*math.sin(a+.6),l*.8)),p+Vector((1.1*math.cos(a+.3),1.1*math.sin(a+.3),l)),6),[.05]*7,6)
rebar=obj("Rebar",bm,rust)
# chains over the tire, pinned in the road
bm=bmesh.new()
def over(ang,dy,sx):
    a=math.radians(ang); d=Vector((math.sin(a),0,math.cos(a))); C=Vector((0,0,CZ)); sd=Vector((0,1,0))
    top=[C+d*6.78+sd*y for y in (-.95,-.4,.2,.8)]; f=[C+d*(6.1)+sd*-1.62,C+d*5.2+sd*-1.72]; b_=[C+d*6.1+sd*1.62,C+d*5.2+sd*1.72]
    g0=Vector((sx,-3.9+dy,.55)); g1=Vector((sx,3.9-dy,.55))
    sag=lambda A,B:[A+(B-A)*t-Vector((0,0,.55*math.sin(pi*t))) for t in (.15,.3,.45,.6,.75,.9)]
    chain(bm,[g0]+sag(g0,f[1])+[f[1],f[0]]+top+[b_[0],b_[1]]+sag(b_[1],g1)+[g1]); 
    return g0,g1
A_=[]
for ang,dy,sx in ((49,.9,6.9),(-47,1.1,-6.9),(72,-.2,6.6)): A_+=over(ang,dy,sx)
chains=obj("Chains",bm,iron)
bm=bmesh.new()
for g in A_: box(bm,g+Vector((0,0,-.28)),(.8,.8,.3),RZ(random.uniform(0,1)),0,.05); cyl(bm,g+Vector((0,0,-.05)),.14,.4,None,8)
anch=obj("Anchors",bm,rust)
# lamps on bent pipe
bm=bmesh.new(); bl=bmesh.new()
for s in (-1,1):
    T=Vector((-.4*s,0,CZ+6.5)); e=T+Vector((.5*s,s*3.0,.35)); vtube(bm,bez(T,T+Vector((0,0,1.5)),e+Vector((0,-s*.7,1.3)),e,12),[.09]*13,8)
    M=Matrix.Translation(e)@RX(s*.5); n=16; 
    lathe([(.1,.12),(.22,.05),(.34,-.12),(.72,-.45),(.76,-.45),(.4,-.08),(.26,.12),(.12,.2)],16,"Z",bm=(q:=bmesh.new())); q.transform(M); mt=bpy.data.meshes.new("q"); q.to_mesh(mt); bm.from_mesh(mt)
    bmesh.ops.create_uvsphere(bl,u_segments=10,v_segments=8,radius=.2,matrix=M@Matrix.Translation((0,0,-.27))@Matrix.Diagonal((1,1,1.25,1)))
lamp=obj("Lamps",bm,rust); bul=obj("Bulbs",bl,bulb)
# exhaust pipes and torn hoses
bm=bmesh.new()
for s,y in ((1,-1.75),(-1,1.75)):
    vtube(bm,bez((s*5.9,y*1.5,.2),(s*7.3,y*1.35,2.2),(s*5.6,y*1.1,3.4),(s*6.5,y*1.05,5.6),18),[.24]*13+[.3]*3+[.27]*3,12); 
    vtube(bm,[(s*6.62,y*1.05,5.7),(s*6.85,y*1.05,6.6),(s*7.0,y*1.05,7.0)],[.34,.34,.24],12)
pipe=obj("Pipes",bm,rust)
# the hands that hold the rim from inside
def finger(bm,P,r):
    P=[Vector(p) for p in P]; pts=[]; rs=[]; c=.2; S_=[]
    for k in range(len(P)-1):
        a,b=P[k],P[k+1]; l=(b-a).length
        for u in ((0,.12,.5,.88) if k==0 else (.12,.5,.88)): S_.append((a+(b-a)*u,k,u))
        if k<len(P)-2: S_.append((b+((a-b).normalized()+(P[k+2]-b).normalized())*.035,k+1,-1))
    S_.append((P[-1],len(P)-2,1.0))
    for p,k,u in S_:
        base=r*(1-.13*(k+max(u,0))); rs.append(base*(1.28 if u==-1 else 1.08 if u in (.12,.88) else .74)); pts.append(p)
    rs[-1]*=.6; vtube(bm,pts,rs,9,0); D=(P[-1]-P[-2]).normalized(); B_=(P[-1]-P[-2]).normalized()+(P[-2]-P[-3]).normalized()*-.25; e=P[-1]
    vtube(bm,[e-D*.16,e+D*.12,e+D*.42+(D-(P[-2]-P[-3]).normalized())*.12,e+D*.7+(D-(P[-2]-P[-3]).normalized())*.3],[rs[-1]*1.3,rs[-1]*1.05,rs[-1]*.6,.012],7,1)
def hand(ang,sign,spread,f):
    bm_=bmesh.new(); C=Vector((0,0,CZ)); D=lambda a:Vector((math.sin(math.radians(a)),0,math.cos(math.radians(a)))); Y=lambda y:Vector((0,f*y,0)); w=C+D(ang)*2.05+Y(.55)
    for o,l in ((-1.5,.8),(-.5,1.1),(.5,1.0),(1.5,.7)):
        a=ang+o*spread*.8; a2=ang+o*spread*1.12+sign*random.uniform(-1,1); a3=ang+o*spread*1.35
        finger(bm_,[w+(C+D(a)*3.2+Y(1.0)-w)*.1,C+D(a)*3.2+Y(1.25),C+D(a2)*(4.25+.12*l)+Y(2.25),C+D(a3)*(5.15+.25*l)+Y(1.98),C+D(a3)*(5.5+.55*l)+Y(1.62)],.2)
    t=ang+sign*spread*3.0; finger(bm_,[w,C+D(ang+sign*spread*1.9)*2.95+Y(1.2),C+D(t)*3.75+Y(1.95),C+D(t+sign*4)*4.6+Y(1.9),C+D(t+sign*6)*4.95+Y(1.62)],.2)
    vtube(bm_,[C+D(ang)*2.95+Y(.95),C+D(ang)*2.5+Y(.75),w,C+D(ang)*1.3+Y(.35),C+D(ang)*.4+Y(-.2)],[.34,.4,.24,.2,.2],10)
    return bm_
b1=hand(-68,-1,10.5,-1); b2=hand(113,1,10.5,-1); me=bpy.data.meshes.new("t"); b2.to_mesh(me); b1.from_mesh(me); hands=obj("Hands",b1,[skin,nail],angle=60)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE,"h","portal.blend"))
print("TRIS",{o.name:sum(len(p.vertices)-2 for p in o.data.polygons) for o in bpy.data.objects if o.type=="MESH"})
