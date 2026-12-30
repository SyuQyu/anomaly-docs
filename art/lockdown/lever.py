import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mats import *
HERE=os.path.dirname(os.path.abspath(__file__)); bpy.ops.wm.read_factory_settings(use_empty=True)
body=painted("Enamel","3C4540","2E3531",cut=.63,edge=.04); hazard=painted("Hazard","C99A24","A97C1C",cut=.62,stripe=("17150F",.3),edge=.02); plate=metal("Plate","6E6B66","5A3622",.55,.08); iron=metal("Iron","4C4844","5E3520",.54,.07,dust=.3); dark=metal("Slot","0E0D0C","14100D",ra=.8,rb=.95,ma=0,mb=0); red=painted("Red","A3160F","7E100B",cut=.64,edge=.03,bare="8C857A",rough=.42); sign=painted("Sign","CFA22B","B48820",cut=.66,edge=.03,rough=.45,ao=.03); ink=painted("Ink","15130F","1D1A15",cut=.68,amount=.8,chip="B48820",bare="B48820",edge=.002,ao=.02)
O=[]; B=bmesh.new
b=B(); box(b,(0,-.05,0),(1.56,.1,2.86),None,0,.03); O.append(obj("a",b,[body],angle=30))
b=B(); box(b,(0,-.2,.03),(1.24,.24,2.34),None,0,.05); O.append(obj("a",b,[body],angle=30))
b=B(); box(b,(0,-.325,.12),(1.02,.03,1.98),None,0,.008); O.append(obj("a",b,[hazard],angle=30))
b=B(); box(b,(0,-.345,.16),(.62,.03,1.74),None,0,.01); O.append(obj("a",b,[plate],angle=30))
b=B(); box(b,(0,-.352,.16),(.24,.03,1.6),None,0,0); O.append(obj("a",b,[dark],smooth=False))
b=B()
for s in (-1,1):
    n=18; R=.6; pts=[(-.33,-R)]+[(-.33-R*math.sin(pi*i/n)*.98,-R*math.cos(pi*i/n)) for i in range(1,n)]+[(-.33,R)]; f=[]
    for x in (s*.17,s*.25): f.append([b.verts.new((x,y,z-.1)) for y,z in pts])
    b.faces.new(f[0]); b.faces.new(f[1]); k=len(pts); [b.faces.new((f[0][i],f[0][(i+1)%k],f[1][(i+1)%k],f[1][i])) for i in range(k)]
    A=[Vector((s*.21,-.33-R*math.sin(pi*i/n),-.1-R*math.cos(pi*i/n))) for i in range(n+1)]; X=Vector((1,0,0)); K=[]
    for i,p in enumerate(A):
        d=Vector((0,-math.cos(pi*i/n),math.sin(pi*i/n))); q=X.cross(d); K.append([b.verts.new(p+(X*math.cos(2*pi*j/8)+q*math.sin(2*pi*j/8))*.055) for j in range(8)])
    [b.faces.new((K[i][j],K[i][(j+1)%8],K[i+1][(j+1)%8],K[i+1][j])) for i in range(n) for j in range(8)]; b.faces.new(K[0]); b.faces.new(K[-1])
    box(b,(s*.3,-.36,-.1),(.16,.06,1.24),None,0,.012)
O.append(obj("a",b,[iron],angle=40))
b=B(); cyl(b,(0,-.52,-.1),.07,.74,RY(pi/2),12); [cyl(b,(s*.31,-.52,-.1),.13,.08,RY(pi/2),6,bev=.012) for s in (-1,1)]; [cyl(b,(s*.28,-.52,-.1),.17,.02,RY(pi/2),16) for s in (-1,1)]
for x in (-.66,.66):
    for z in (-1.3,1.3): cyl(b,(x,-.115,z),.085,.03,RX(pi/2),14); cyl(b,(x,-.15,z),.06,.06,RX(pi/2)@RZ(x+z),6,bev=.01)
for x in (-.24,.24):
    for z in (-.44,.95): cyl(b,(x,-.365,z),.035,.02,RX(pi/2),8)
O.append(obj("a",b,[plate],angle=30))
b=B(); box(b,(0,-.335,-1.0),(.9,.03,.24),None,0,.008); O.append(obj("a",b,[sign],angle=30)); O.append(text("PULL DOWN",.19,TR(0,-.352,-1.0),ink,ext=.004))
b=B(); box(b,(0,-.03,2.46),(1.72,.05,.5),None,0,.02); O.append(obj("a",b,[iron],angle=30)); b=B(); box(b,(0,-.06,2.46),(1.62,.03,.41),None,0,.01); O.append(obj("a",b,[sign],angle=30)); O.append(text("LOCKDOWN",.36,TR(0,-.077,2.455),ink,ext=.005))
b=B(); [cyl(b,(x,-.08,2.46),.035,.02,RX(pi/2),8) for x in (-.74,.74)]
box(b,(0,-.02,1.62),(.5,.05,.34),None,0,.012); box(b,(0,-.32,1.5),(.62,.62,.07),None,0,.015)
b2=lathe([(0,1.53),(.33,1.53),(.33,1.6),(.3,1.66),(.27,1.7),(0,1.7)],24,"Z",False)
for q in b2.verts: q.co.y-=.32
o2=obj("a",b2,[iron]); O.append(o2)
for i in range(4):
    a=pi/4+i*pi/2; c,s=math.cos(a),math.sin(a); r=.3; P=[(r,1.62),(r,1.95),(r*.93,2.08),(r*.7,2.17),(r*.35,2.205),(0,2.21)]; tube(b,[(c*x,-.32+s*x,z) for x,z in P],.017,6)
for z in (1.86,): tube(b,[(.305*math.cos(2*pi*i/20),-.32+.305*math.sin(2*pi*i/20),z) for i in range(21)],.016,6)
O.append(obj("a",b,[iron],angle=40))
b=B(); x=.36; cyl(b,(x,-.14,-1.5),.13,.16,None,6,bev=.012); cyl(b,(x,-.14,-1.62),.105,.1,None,14); cyl(b,(x,-.14,-3.35),.068,3.38,None,12)
for z in (-2.3,-4.3): cyl(b,(x,-.14,z),.088,.09,None,12); box(b,(x,-.03,z),(.4,.05,.09),None,0,.008); [cyl(b,(x+s*.15,-.065,z),.028,.02,RX(pi/2),6) for s in (-1,1)]
O.append(obj("a",b,[iron],angle=40)); body_=join("LeverBody",O)
O=[]; b=B(); cyl(b,(0,0,0),.2,.26,RY(pi/2),20,bev=.02)
def bar(z0,z1,w0,w1,d0,d1):
    v=[b.verts.new((sx*w/2,sy*d/2,z)) for z,w,d in ((z0,w0,d0),(z1,w1,d1)) for sx,sy in ((-1,-1),(1,-1),(1,1),(-1,1))]; F=[(0,1,2,3),(4,5,6,7)]+[(i,(i+1)%4,4+(i+1)%4,4+i) for i in range(4)]; fs=[b.faces.new([v[i] for i in f]) for f in F]; bmesh.ops.bevel(b,geom=[e for e in {e for f in fs for e in f.edges}],offset=.018,segments=1,affect="EDGES",material=-1)
bar(.08,.55,.2,.17,.26,.2); bar(.53,1.18,.17,.15,.2,.15); cyl(b,(0,0,1.24),.13,.24,RY(pi/2),14,bev=.015); cyl(b,(0,0,1.24),.055,1.22,RY(pi/2),12); [cyl(b,(s*.59,0,1.24),.1,.06,RY(pi/2),6,bev=.01) for s in (-1,1)]; O.append(obj("a",b,[iron],angle=35))
for s in (-1,1):
    P=[(.05,.13),(.155,.13),(.17,.15),(.165,.2)]; z=.2
    while z<.5: P+=[(.15,z+.02),(.168,z+.045),(.168,z+.065)]; z+=.075
    P+=[(.175,.53),(.15,.555),(.05,.555)]; bb=lathe(P,20,"Z",True); T_=TR(0,0,1.24)@RY(s*pi/2); [setattr(q,"co",T_@q.co) for q in bb.verts]; O.append(obj("a",bb,[red],angle=50))
handle=join("LeverHandle",O); 
glass=mat("Glass","8A120D",.15); b=lathe([(0,1.7),(.245,1.7),(.25,1.74),(.245,1.93),(.215,2.04),(.14,2.12),(.06,2.15),(0,2.155)],28,"Z",False)
for q in b.verts:
    a=math.atan2(q.co.y,q.co.x); k=1+.02*math.cos(14*a); q.co.x*=k; q.co.y*=k; q.co.y-=.32
bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-4); dome=obj("LeverDome",b,[glass],angle=60)
for o in (body_,handle,dome): o.data.calc_loop_triangles(); print("TRIS",o.name,len(o.data.loop_triangles))
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE,"out","lever.blend"))
