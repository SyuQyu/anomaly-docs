import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mats import *
HERE=os.path.dirname(os.path.abspath(__file__)); bpy.ops.wm.read_factory_settings(use_empty=True); random.seed(4)
red=painted("BoxRed","7C1F16","5E1710",cut=.6,edge=.045,rough=.5); lidm=painted("LidRed","6E1B13","501410",cut=.57,edge=.045,rough=.5); steel=metal("Steel","77736D","5C3823",.55,.08); brass=metal("Brass","A5782E","5F431C",.55,.1,ra=.32,rb=.6,ma=.9,mb=.7,sc=5); dark=metal("Dark","0C0B0A","100D0B",ra=.85,rb=.95,ma=0,mb=0); planks=wood("Planks","4A3524","2B1F16"); white=painted("Stencil","D8CDB2","BCAF92",cut=.56,amount=.95,chip="6A1B13",bare="6A1B13",edge=.002,streak=.25,ao=.03); pap=paper("Paper","E4DABB","CBB88C"); note=paper("Note","EFE9D6","DDD2B4"); wd=painted("Pencil","C08A1E","A8741A",cut=.66,edge=.01); tip=wood("Tip","C9A56F","A98452"); cord=wood("Cord","8E8063","6C6049")
O=[]; B=bmesh.new
b=B()
for i in range(3): box(b,((i-1)*.71+random.uniform(-.01,.01),-.06,5.15+random.uniform(-.07,.07)),(.69,.1,3.5+random.uniform(-.12,.12)),RY(random.uniform(-.008,.008)),0,.015)
O.append(obj("a",b,[planks],angle=30))
b=B(); [box(b,(0,-.02,z),(2.0,.05,.22),None,0,.01) for z in (3.75,6.55)]; O.append(obj("a",b,[planks],angle=30))
b=B()
for i in range(3):
    for z in (3.7,6.83):
        for d in (-.18,.2): cyl(b,((i-1)*.71+d,-.115,z+random.uniform(-.04,.02)),.03,.016,RX(pi/2),7)
O.append(obj("a",b,[steel],angle=30))
b=B(); yf=-.98; box(b,(0,-.545,4.22),(1.66,.85,1.3),None,0,.035); 
for z in (3.6,): box(b,(0,-.55,z),(1.74,.92,.08),None,0,.02)
for s in (-1,1): box(b,(s*.8,yf+.01,4.25),(.09,.04,1.22),None,0,.012)
O.append(obj("a",b,[red],angle=30))
b=B()
for s in (-1,1):
    for z in (3.78,4.1,4.42,4.74): cyl(b,(s*.8,yf-.02,z),.028,.022,RX(pi/2),8,r2=.018)
O.append(obj("a",b,[steel],angle=60))
prof=[(-.08,5.36),(-1.06,4.93),(-1.06,4.8),(-.99,4.8),(-.99,4.885),(-.08,5.29)]; b=B(); F=[[b.verts.new((s*.9,y,z)) for y,z in prof] for s in (-1,1)]; k=len(prof); [b.faces.new(f) for f in F]; [b.faces.new((F[0][i],F[0][(i+1)%k],F[1][(i+1)%k],F[1][i])) for i in range(k)]
for s in (-1,1):
    f=[[b.verts.new((s*x,y,z)) for y,z in ((-.08,5.33),(-1.03,4.91),(-1.03,4.8),(-.08,4.8))] for x in (.84,.9)]; [b.faces.new(g) for g in f]; [b.faces.new((f[0][i],f[0][(i+1)%4],f[1][(i+1)%4],f[1][i])) for i in range(4)]
bmesh.ops.bevel(b,geom=[e for e in b.edges if e.calc_length()>.3],offset=.014,segments=1,affect="EDGES",material=-1); O.append(obj("a",b,[lidm],angle=30))
sl=math.atan2(.43,.98); LM=TR(0,-.57,5.147)@RX(sl)
b=B(); box(b,(0,0,0),(0,0,0)) if 0 else None
for c,s in (((0,.1,.02),(1.24,.05,.04)),((0,-.1,.02),(1.24,.05,.04)),((-.6,0,.02),(.05,.16,.04)),((.6,0,.02),(.05,.16,.04))): box(b,(0,0,0),s,LM@TR(*c),0,.008)
O.append(obj("a",b,[steel],angle=30)); b=B(); box(b,(0,0,0),(1.16,.16,.02),LM@TR(0,0,.005)); O.append(obj("a",b,[dark],smooth=False))
b=B(); cyl(b,(0,-.09,5.36),.04,1.7,RY(pi/2),10); [cyl(b,(x,-.09,5.36),.047,.02,RY(pi/2),10) for x in (-.57,-.28,0,.28,.57)]; [cyl(b,(s*.86,-.09,5.36),.055,.03,RY(pi/2),10) for s in (-1,1)]
box(b,(0,-1.075,4.86),(.22,.03,.2),None,0,.008); box(b,(0,-1.03,4.66),(.22,.03,.3),None,0,.008); box(b,(0,-1.0,4.62),(.3,.03,.16),None,0,.006)
[cyl(b,(s*.1,-1.022,4.62),.022,.02,RX(pi/2),7) for s in (-1,1)]
tube(b,[(.075*math.cos(a),-1.1,4.66+.0+.11*math.sin(a)) for a in [pi*i/10 for i in range(11)]],.022,8); O.append(obj("a",b,[steel],angle=40))
b=B(); box(b,(0,-1.1,4.54),(.27,.12,.24),None,0,.028); cyl(b,(0,-1.165,4.55),.045,.02,RX(pi/2),12); O.append(obj("a",b,[brass],angle=30)); b=B(); cyl(b,(0,-1.176,4.56),.014,.008,RX(pi/2),8); box(b,(0,-1.176,4.535),(.012,.008,.04)); O.append(obj("a",b,[dark],smooth=False))
O.append(text("FEEDBACK",.36,TR(0,yf+.008,4.13),white,ext=.004))
def sheet(w,h,M,bend,m,nx=2,nz=5):
    b=B(); g=[[b.verts.new((w*(i/nx-.5),bend(j/nz)[0],bend(j/nz)[1]*h)) for i in range(nx+1)] for j in range(nz+1)]; [b.faces.new((g[j][i],g[j][i+1],g[j+1][i+1],g[j+1][i])) for j in range(nz) for i in range(nx)]
    b.transform(M); bmesh.ops.solidify(b,geom=b.faces[:],thickness=.012); return obj("a",b,[m],angle=50)
O.append(sheet(.62,.5,LM@TR(-.2,.01,-.06)@RX(-sl*.5)@RY(.09)@RZ(.06),lambda t:(-.2*t*t,t-.05*t*t),note)); O.append(sheet(.46,.36,LM@TR(.24,-.02,-.06)@RX(-sl*.2)@RY(-.16)@RZ(-.1),lambda t:(.12*t*t,t),pap))
b=B(); nx,nz=10,8; g=[]
for j in range(nz+1):
    r=[]
    for i in range(nx+1):
        u,v=i/nx-.5,j/nz-.5; c=max(0,(u*1.0+-v*1.0)-.62); c2=max(0,(-u-v)-.72); r.append(b.verts.new((u*1.9,-.125-c*c*3.0-c2*c2*3.5-.006*math.sin(9*u+4*v),6.13+v*1.22+c*.12)))
    g.append(r)
[b.faces.new((g[j][i],g[j][i+1],g[j+1][i+1],g[j+1][i])) for j in range(nz) for i in range(nx)]; b.transform(TR(0,0,6.13)@RY(-.026)@TR(0,0,-6.13)); bmesh.ops.solidify(b,geom=b.faces[:],thickness=.01); O.append(obj("a",b,[pap],angle=60))
b=B(); [(cyl(b,(x,-.15,6.64),.03,.05,RX(pi/2),10),cyl(b,(x,-.18,6.64),.045,.02,RX(pi/2),10)) for x in (-.84,.84)]; O.append(obj("a",b,[red],angle=40))
PM=TR(1.02,-.2,4.05)@RY(-.07)@RX(.04)
b=B(); cyl(b,(0,0,0),.045,.62,PM,6); O.append(obj("a",b,[wd],angle=30)); b=B(); cyl(b,(0,0,0),.045,.12,PM@TR(0,0,-.37)@RX(pi),6,r2=.012); O.append(obj("a",b,[tip],angle=30)); b=B(); cyl(b,(0,0,0),.012,.03,PM@TR(0,0,-.435)@RX(pi),6,r2=.003); O.append(obj("a",b,[dark])); b=B(); cyl(b,(0,0,0),.048,.08,PM@TR(0,0,.34),10); O.append(obj("a",b,[steel]))
b=B(); tube(b,bez((1.0,-.13,5.3),(1.12,-.2,5.0),(.94,-.24,4.7),(1.0,-.2,4.36),10),.014,5); cyl(b,(1.0,-.12,5.32),.03,.03,RX(pi/2),8); O.append(obj("a",b,[cord],angle=60))
o=join("FeedbackBox",O); o.data.transform(TR(0,0,-5.15)); o.data.calc_loop_triangles(); print("TRIS",o.name,len(o.data.loop_triangles)); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE,"out","feedback.blend"))
