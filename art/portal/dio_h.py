import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
HERE=os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True)
F=-1.75; R=3.72; FR=math.sqrt(R*R-F*F)-.06
M=dict(conc=mat("conc","4F4B45",.8,0,noise=.55),line=mat("line","E0A326",.6,noise=.2),paint=mat("paint","6E2A22",.45,.1,noise=.45),glass=mat("glass","0D1720",.08,.2),chrome=mat("chrome","C9CDD2",.2,1),rub=mat("rub","1A1B1D",.8),red=mat("red","6A231C",.45,.2,noise=.15),blue=mat("blue","3A4A4C",.45,.2,noise=.15),yel=mat("yel","E3A41A",.5,noise=.15),dk=mat("dk","2A2D31",.5,.4,noise=.2),wood=mat("wood","8A5B34",.7,noise=.3),wh=mat("wh","9C937F",.5,noise=.05),lamp=mat("lamp","FFC98A",.4,emit=8),tail=mat("tail","FF3322",.4,emit=5),org=mat("org","A24A18",.5),fig=mat("fig","040405",1),eye=mat("eye","FFFFFF",.4,emit=16),soil=mat("soil","26282B",.9,noise=.4))
K=list(M); ML=[M[k] for k in K]; ix={k:i for i,k in enumerate(K)}
bm=bmesh.new()
# floor
random.seed(5); nn=40; rings=[]
for r,zz in ((FR,F),(FR*.985,F-.22),(FR*.8,F-.5),(FR*.55,F-.85),(FR*.28,F-1.2)): rings.append([bm.verts.new((r*math.cos(2*pi*i/nn)*(1 if zz>F-.1 else random.uniform(.9,1.03)),r*math.sin(2*pi*i/nn)*(1 if zz>F-.1 else random.uniform(.9,1.03)),zz-(0 if zz>F-.3 else random.uniform(0,.22)))) for i in range(nn)])
bm.faces.new(rings[0]).material_index=ix["conc"]; bm.faces.new(rings[-1][::-1]).material_index=ix["soil"]
for A,B in zip(rings,rings[1:]):
    for i in range(nn): bm.faces.new((A[i],A[(i+1)%nn],B[(i+1)%nn],B[i])).material_index=ix["soil"] if A is not rings[0] else ix["conc"]
box(bm,(-1.62,0,F+.006),(.09,5.2,.012),None,ix["line"]); box(bm,(1.62,0,F+.006),(.09,5.2,.012),None,ix["line"])
# car, nose toward -Y, built along X then rotated
c=bmesh.new(); L=3.9; W=1.62
def arch(cx,r,z0,n=8): return [(cx+r*math.cos(pi-pi*i/n),z0+r*math.sin(pi*i/n)) for i in range(n+1)]
wb=1.2; wr=.36
side=[(-1.95,.34)]+[(x,z) for x,z in arch(-wb,.45,.3)]+[(x,z) for x,z in arch(wb,.45,.3)]+[(1.95,.34),(1.99,.55),(1.93,.86),(1.86,.93),(.98,1.02),(-1.2,1.04),(-1.88,.99),(-1.97,.86),(-1.99,.55)]
def loft(b,poly,rows,mi):
    RR=[]
    for y,sx,dz in rows: RR.append([b.verts.new((x*sx,y,z+dz)) for x,z in poly])
    n=len(poly)
    for A,B in zip(RR,RR[1:]):
        for i in range(n): b.faces.new((A[i],A[(i+1)%n],B[(i+1)%n],B[i])).material_index=mi
    b.faces.new(RR[0]).material_index=mi; b.faces.new(RR[-1][::-1]).material_index=mi
w=W/2; loft(c,side,[(-w+.0,.985,0),(-w+.07,1,0),(w-.07,1,0),(w,.985,0)],ix["paint"])
def cab(x0,x1,x2,x3,z0,z1,wb_,wt,mi,b=c):
    v=[b.verts.new(p) for p in ((x0,-wb_,z0),(x3,-wb_,z0),(x3,wb_,z0),(x0,wb_,z0),(x1,-wt,z1),(x2,-wt,z1),(x2,wt,z1),(x1,wt,z1))]
    for q in ((0,3,2,1),(4,5,6,7),(0,1,5,4),(2,3,7,6),(1,2,6,5),(3,0,4,7)): b.faces.new([v[i] for i in q]).material_index=mi
cab(-1.42,-1.0,.28,.86,1.0,1.5,w-.09,w-.24,ix["glass"]); cab(-1.06,-1.0,.26,.34,1.47,1.56,w-.21,w-.27,ix["paint"])
for s in (1,-1):
    for (x0,z0),(x1,z1) in (((.88,1.0),(.29,1.52)),((-.3,1.0),(-.3,1.52)),((-1.44,1.0),(-1.01,1.52))): tube(c,[(x0,s*(w-.085),z0),(x1,s*(w-.235),z1)],.042,5,ix["paint"])
    for x in (-wb,wb):
        cyl(c,(x,s*(w-.13),.3),wr,.26,RX(pi/2),20,ix["rub"],bev=.04); cyl(c,(x,s*(w-.0),.3),.22,.03,RX(pi/2),14,ix["chrome"]); cyl(c,(x,s*(w+.015),.3),.07,.03,RX(pi/2),8,ix["dk"])
        for k in range(5): box(c,(x,s*(w+.012),.3),(.055,.03,.36),RY(k*pi/5),ix["dk"])
    cyl(c,(1.96,s*.55,.72),.155,.08,RY(pi/2),16,ix["chrome"]); cyl(c,(1.995,s*.55,.72),.12,.04,RY(pi/2),16,ix["lamp"]); box(c,(-1.975,s*.55,.76),(.05,.34,.15),None,ix["tail"])
    box(c,(.62,s*(w+.07),1.06),(.12,.16,.11),None,ix["paint"],.02); box(c,(-.12,s*(w+.012),.86),(.2,.03,.04),None,ix["chrome"]); box(c,(-.95,s*(w+.012),.86),(.2,.03,.04),None,ix["chrome"])
box(c,(1.98,0,.72),(.05,.72,.2),None,ix["dk"]); [box(c,(2.005,0,.66+k*.06),(.02,.7,.018),None,ix["chrome"]) for k in range(3)]
for x in (2.0,-2.0): box(c,(x,0,.46),(.13,1.6,.13),None,ix["chrome"],.03)
box(c,(2.03,0,.33),(.03,.4,.11),None,ix["wh"]); box(c,(-.0,0,.3),(3.2,1.2,.1),None,ix["dk"])
me=bpy.data.meshes.new("c"); c.to_mesh(me); LIFT=.95
me.transform(Matrix.Translation((0,-.05,F+LIFT))@RZ(-pi/2)@Matrix.Scale(.93,4)); bm.from_mesh(me)
# two post lift
for s in (1,-1):
    box(bm,(s*1.33,.1,F+1.55),(.26,.34,3.1),None,ix["blue"],.03); box(bm,(s*1.33,.1,F+.05),(.6,.75,.1),None,ix["dk"],.02); box(bm,(s*1.17,.1,F+1.02),(.14,.42,.42),None,ix["yel"],.02)
    for y in (-.75,.85): box(bm,(s*.86,y*.55+.05,F+.98),(.72,.13,.1),RZ(s*(.75 if y>0 else -.75)*-1),ix["yel"],.02); cyl(bm,(s*.62,y*1.05,F+1.05),.1,.12,None,10,ix["dk"])
box(bm,(0,.1,F+3.05),(2.9,.2,.16),None,ix["blue"],.02)
# cabinet, tires, drum, cone, bench, lamps
def cabinet(x,y,rot):
    T=Matrix.Translation((x,y,F))@RZ(rot); q=lambda c_,s_,mi,b=.0:[setattr(v,"co",T@v.co) for v in box(bm,c_,s_,None,ix[mi],b)]
    q((0,0,.5),(.85,.45,.78),"red",.03); q((0,0,.92),(.9,.5,.05),"dk")
    for k in range(4): q((0,-.235,.24+k*.175),(.76,.03,.14),"red",.01); q((0,-.265,.28+k*.175),(.5,.03,.025),"chrome")
    q((0,.0,1.12),(.7,.36,.3),"red",.03); q((0,-.18,1.18),(.4,.03,.03),"chrome")
    for a in (-.35,.35): q((a,0,.05),(.1,.3,.1),"rub")
cabinet(-2.35,-.95,.95); 
for k,(x,y,m) in enumerate(((2.35,-1.0,0),(2.38,-.97,1),(2.32,-1.03,2))):
    lathe([(.22,-.1),(.4,-.12),(.45,0),(.4,.12),(.22,.1)],20,"Z",bm=bm); 
    for v in list(bm.verts)[-100:]: v.co+=Vector((x,y,F+.13+m*.25))
    for f in {f for v in list(bm.verts)[-100:] for f in v.link_faces}: f.material_index=ix["rub"]
cyl(bm,(2.3,1.15,F+.42),.33,.84,None,18,ix["blue"],bev=.03); [cyl(bm,(2.3,1.15,F+z),.345,.04,None,18,ix["blue"]) for z in (.28,.56)]
cyl(bm,(-.95,-2.5,F+.3),.17,.5,None,14,ix["org"],r2=.03); cyl(bm,(-.95,-2.5,F+.32),.125,.12,None,14,ix["wh"],r2=.095); box(bm,(-.95,-2.5,F+.03),(.42,.42,.05),None,ix["org"],.01)
T=Matrix.Translation((-2.3,1.1,F))@RZ(1.15)
for a in ((0,0,.68,1.2,.5,.07,"wood"),(-.52,-.18,.33,.08,.08,.66,"dk"),(.52,-.18,.33,.08,.08,.66,"dk"),(-.52,.18,.33,.08,.08,.66,"dk"),(.52,.18,.33,.08,.08,.66,"dk"),(.3,0,.82,.36,.26,.22,"red"),(-.3,.02,.78,.22,.16,.14,"dk")):
    for v in box(bm,a[:3],a[3:6],None,ix[a[6]],.01): v.co=T@v.co
for y in (-1.0,1.2):
    box(bm,(0,y,1.72),(1.5,.24,.08),None,ix["dk"]); box(bm,(0,y,1.67),(1.36,.12,.04),None,ix["lamp" if y<0 else "dk"])
    for x in (-.6,.6): cyl(bm,(x,y,2.35),.015,1.25,None,5,ix["dk"])
# the thing behind the car
g=bmesh.new(); z=lambda h:h
tube(g,[(0,0,1.05),(0,.02,1.5),(0,-.03,1.95),(0,-.06,2.08)],.13,8,ix["fig"]); [tube(g,[(s*.09,0,1.1),(s*.13,-.03,.55),(s*.12,.02,.0)],.065,6,ix["fig"]) for s in (1,-1)]
tube(g,[(-.3,0,1.9),(0,-.02,1.98),(.3,0,1.9)],.085,6,ix["fig"]); [tube(g,[(s*.3,0,1.9),(s*.4,-.02,1.35),(s*.36,-.12,.75),(s*.37,-.15,.55)],.05,6,ix["fig"]) for s in (1,-1)]
hd=bmesh.ops.create_uvsphere(g,u_segments=14,v_segments=10,radius=.17,matrix=Matrix.Translation((.03,-.1,2.28))@RY(.25)@Matrix.Diagonal((.9,1,1.3,1)))["verts"]
for f in {f for v in hd for f in v.link_faces}: f.material_index=ix["fig"]
for s in (1,-1): 
    e=bmesh.ops.create_uvsphere(g,u_segments=8,v_segments=6,radius=.034,matrix=Matrix.Translation((.03+s*.07,-.255,2.31-s*.02)))["verts"]
    for f in {f for v in e for f in v.link_faces}: f.material_index=ix["eye"]
me=bpy.data.meshes.new("g"); g.to_mesh(me); me.transform(Matrix.Translation((.72,2.55,F))@RZ(pi-.25)@Matrix.Scale(1.25,4)); bm.from_mesh(me)
d=obj("Diorama",bm,ML,angle=30)
# room shell for the panorama
rm=[mat("wall","3F3D38",.9,noise=.6),mat("wall2","262F2E",.9,noise=.6),mat("rib","54504A",.8,.2,noise=.6),M["red"],M["dk"],mat("dead","6A6659",.6,noise=.3),M["conc"],mat("sky","5E7078",.5,emit=.25),M["yel"]]
b=bmesh.new(); Q=9.0; H=8.5; f0=F*2.4
box(b,(0,0,f0),(2*Q,2*Q,.1),None,6); box(b,(0,0,f0+H),(2*Q,2*Q,.1),None,1)
for k in range(4):
    T=RZ(k*pi/2)
    def w_(c_,s_,mi):
        for v in box(b,c_,s_,None,mi): v.co=T@v.co
    w_((0,Q,f0+H/2),(2*Q,.1,H),0); w_((0,Q-.08,f0+1.1),(2*Q,.1,2.2),1); w_((0,Q-.15,f0+2.25),(2*Q,.12,.12),8)
    for x in (-Q+.4,-3.4,3.4,Q-.4): w_((x,Q-.25,f0+H/2),(.5,.4,H),3)
    if k%2==0:
        for i in range(17): w_((0,Q-.2,f0+.2+i*.33),(6.0,.14+.1*(i%2),.31),2)
        w_((0,Q-.2,f0+5.9),(6.4,.5,.4),8)
    else:
        for x in (-6,0,6): w_((x,Q-.1,f0+5.2),(3.6,.12,1.5),7); [w_((x+j,Q-.18,f0+5.2),(.09,.12,1.5),4) for j in (-1.2,0,1.2)]
        for z_ in (1.0,2.0,3.0): w_((0,Q-.5,f0+z_),(5.6,.8,.08),4)
        random.seed(k); 
        for z_ in (1.0,2.0,3.0):
            for i in range(9): h=random.uniform(.3,.75); w_((-2.5+i*.62,Q-.5,f0+z_+h/2+.04),(random.uniform(.25,.5),.45,h),random.choice((3,8,2,0,1)))
for x in (-5,0,5):
    box(b,(x,0,f0+H-.35),(.3,2*Q,.4),None,4)
    for y in (-5.5,0,5.5): box(b,(x+2.4,y,f0+H-.5),(.5,3.2,.1),None,5)
room=obj("Room",b,rm,smooth=False)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE,"h","dio.blend")); print("TRIS",sum(len(p.vertices)-2 for p in d.data.polygons))
