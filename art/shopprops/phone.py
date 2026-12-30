import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from head import *
start()
_d=T.done
def smooth(s,col,wear,ra,rb,ma,mb,bump=.3,ao=.35,dust=.4): return _d(s,col,wear,ra,rb,ma,mb,bump*.12,ao,dust*.5)
T.done=smooth
iv=painted("Ivory","B7A98A","A09171",cut=.68,edge=.03,rough=.34,chip="6A5A42",bare="54483A",streak=.35); blk=painted("Black","1C1B1A","141312",cut=.72,edge=.02,rough=.35,chip="3A3630",bare="4A453E"); chrome=metal("Chrome","A8A49C","6B5A48",.62,.08,ra=.22,rb=.6,ma=.95,mb=.6,sc=4); face=paper("Dial","E2D8BC","C9BC98"); ink=paper("Ink","1A1510","120E0A"); rub=metal("Rubber","161412","221D18",ra=.7,rb=.9,ma=0,mb=0); hole=metal("Hole","060505","080706",ra=.9,rb=.95,ma=0,mb=0,dust=0)
fo="C:/Windows/Fonts/arialbd.ttf"; O=[]
P=[(-1.95,.12),(-2.0,.42),(-.62,1.8),(-.1,2.02),(1.35,2.02),(1.8,1.7),(1.95,.12)]; b=B(); W=lambda z:1.98-.5*max(0,z-.3)/1.72
L=[[b.verts.new((s*W(z),y,z)) for y,z in P] for s in (-1,1)]; [b.faces.new(v) for v in L]; k=len(P); [b.faces.new((L[0][i],L[0][(i+1)%k],L[1][(i+1)%k],L[1][i])) for i in range(k)]
bmesh.ops.recalc_face_normals(b,faces=b.faces); bmesh.ops.bevel(b,geom=b.edges[:],offset=.15,segments=3,affect="EDGES",profile=.5,material=-1); O.append(obj("a",b,[iv],angle=50))
b=B(); [cyl(b,(sx*1.5,sy*1.5,.07),.2,.14,None,10) for sx in (-1,1) for sy in (-1,1)]; O.append(obj("a",b,[rub],angle=40))
a=Vector((0,-2.0,.42)); c=Vector((0,-.62,1.8)); nn=Vector((0,-1,1)).normalized(); D=TR(*((a+c)/2+Vector((0,0,0))))@RX(pi/4); D=D@TR(0,.02,0)
b=lathe([(.86,0),(1.0,0),(1.02,.05),(.98,.1),(.9,.1)],40,"Z"); b.transform(D); O.append(obj("a",b,[chrome],angle=40)); b=B(); cyl(b,(0,0,.03),.9,.05,None,40); b.transform(D); O.append(obj("a",b,[face],angle=40))
AN=[math.radians(62+i*27.5) for i in range(10)]; b=B(); cyl(b,(0,0,0),.84,.05,None,48,bev=.012); wh=obj("wheel",b,[blk],angle=40); b=B(); [cyl(b,(.61*math.cos(t),.61*math.sin(t),0),.142,.3,None,16) for t in AN]; cut=obj("cut",b,[blk],smooth=False); md=wh.modifiers.new("b","BOOLEAN"); md.object=cut; md.operation="DIFFERENCE"; md.solver="EXACT"
bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(wh.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(cut); bpy.data.objects.remove(wh); me.transform(D@TR(0,0,.14)); w=bpy.data.objects.new("a",me); bpy.context.scene.collection.objects.link(w); [setattr(p,"use_smooth",True) for p in me.polygons]; me.set_sharp_from_angle(angle=math.radians(40)); O.append(w)
TX=lambda x,y,z:D@TR(x,y,z)@RX(-pi/2)
for i,t in enumerate(AN): O.append(text("1234567890"[i],.2,TX(.61*math.cos(t),.61*math.sin(t),.062),ink,fo,.002,1))
b=lathe([(0,.19),(.27,.19),(.31,.17),(.31,.12),(0,.12)],24,"Z",closed=False); b.transform(D); O.append(obj("a",b,[chrome],angle=40)); b=B(); cyl(b,(0,0,.193),.24,.012,None,24); b.transform(D); O.append(obj("a",b,[face],angle=40)); O.append(text("DISPATCH",.085,TX(0,.05,.202),ink,fo,.001,1)); O.append(text("DIAL 9",.075,TX(0,-.07,.202),ink,fo,.001,1))
b=B(); t=math.radians(-28); box(b,(0,0,0),(.34,.07,.04),TR(.84*math.cos(t),.84*math.sin(t),.2)@RZ(t),0,.012); box(b,(0,0,0),(.07,.09,.18),TR(1.0*math.cos(t),1.0*math.sin(t),.12)@RZ(t),0,.012); b.transform(D); O.append(obj("a",b,[chrome],angle=30))
b=lathe([(.13,0),(.2,0),(.2,.06),(.15,.1),(.13,.1)],20,"Z"); b.transform(D@TR(-1.33,-.72,0)); O.append(obj("a",b,[chrome],angle=40))
b=B()
for sx in (-1,1):
    box(b,(sx*.98,.72,2.24),(.52,1.5,.56),None,0,.07,taper=(.9,.95))
    for sy in (-1,1): box(b,(sx*.98,.72+sy*.6,2.74),(.42,.24,.6),RX(-sy*.16),0,.07,taper=(.8,.7))
O.append(obj("a",b,[iv],angle=40)); b=B(); [cyl(b,(sx*.98,.72,2.6),.11,.22,None,12,bev=.02) for sx in (-1,1)]; O.append(obj("a",b,[chrome],angle=40)); b=B(); cyl(b,(-1.86,1.05,.5),.14,.3,RY(pi/2),10); O.append(obj("a",b,[rub],angle=40)); base=join("PhoneBase",O)
O=[]; b=B(); R=[]; nS,nR=16,14
for i in range(nS+1):
    u=i/nS*2-1; x=u*1.98; z=.62*(1-abs(u)**2.6)-.02; dz=-.62*2.6*abs(u)**1.6*(1 if u>0 else -1)/1.98; d=Vector((1,0,dz)).normalized(); n=Vector((-d.z,0,d.x)); ww=.33+.17*abs(u)**3; hh=.25+.05*abs(u)**3
    R.append([b.verts.new(Vector((x,0,z))+Vector((0,1,0))*(ww*abs(math.cos(q))**.75*(1 if math.cos(q)>=0 else -1))+n*(hh*abs(math.sin(q))**.75*(1 if math.sin(q)>=0 else -1))) for q in [2*pi*j/nR for j in range(nR)]])
[b.faces.new((A[j],A[(j+1)%nR],C[(j+1)%nR],C[j])) for A,C in zip(R,R[1:]) for j in range(nR)]; b.faces.new(R[0]); b.faces.new(R[-1]); O.append(obj("a",b,[iv],angle=50))
for s in (-1,1):
    b=lathe([(0,.27),(.3,.27),(.5,.16),(.62,-.02),(.68,-.2),(.68,-.3),(.6,-.4),(.3,-.43),(0,-.43)],26,"Z",closed=False); b.transform(TR(s*1.95,0,-.02)@RY(s*.1)); O.append(obj("a",b,[iv],angle=50))
    b=lathe([(.69,-.19),(.705,-.21),(.705,-.235),(.69,-.255)],26,"Z"); b.transform(TR(s*1.95,0,-.02)@RY(s*.1)); O.append(obj("a",b,[blk],angle=50)); b=B(); cyl(b,(0,0,-.437),.06,.012,None,8); [cyl(b,(r*math.cos(2*pi*i/m),r*math.sin(2*pi*i/m),-.434 if r<.25 else -.42),.045,.02,None,6) for r,m in ((.17,6),(.33,11)) for i in range(m)]; b.transform(TR(s*1.95,0,-.02)@RY(s*.1)); O.append(obj("a",b,[hole],smooth=False))
b=B(); cyl(b,(-2.62,0,-.05),.12,.22,RY(pi/2),10); O.append(obj("a",b,[rub],angle=40)); hs=join("PhoneHandset",O)
REST=TR(0,.72,2.5); OFF=TR(-4.55,-.15,.7)@RZ(math.radians(-68))@RX(math.radians(90))
def coil(n,A,B1,C,E,turns):
    q=[Vector(p) for p in bez(A,B1,C,E,60)]; ln=[0]
    for i in range(60): ln.append(ln[-1]+(q[i+1]-q[i]).length)
    def at(s):
        s*=ln[-1]; i=max(0,min(59,next((j for j in range(60) if ln[j+1]>=s),59))); f=(s-ln[i])/(ln[i+1]-ln[i]); return q[i].lerp(q[i+1],f),(q[i+1]-q[i]).normalized()
    pts=[]; N=turns*7; r=.135
    for i in range(N+1):
        s=i/N; p,d=at(s); u=d.cross(Vector((0,0,1))); u=u.normalized() if u.length>.05 else Vector((0,1,0)); v=d.cross(u); g=min(1,s*12,(1-s)*12); a=2*pi*i/7; pts.append(p+(u*math.cos(a)+v*math.sin(a))*r*g)
    b=B(); tube(b,pts,.048,4)
    return obj(n,b,[rub],angle=80)
e0=REST@Vector((-2.72,0,-.05)); e1=OFF@Vector((-2.72,0,-.05)); plug=Vector((-2.0,1.05,.5))
coil("CordRest",e0,(-3.6,.9,2.3),(-3.5,1.3,-.55),plug,30); coil("CordOff",e1,tuple(OFF@Vector((-3.7,0,-.05))+Vector((0,0,-.25))),(-3.0,1.6,-.2),plug,30)
import json; q=lambda M:[list(r) for r in M]; json.dump({"rest":q(REST),"off":q(OFF),"lamp":list(D@Vector((-1.33,-.72,.08)))},open(os.path.join(HERE,"out","phone.json"),"w")); finish("phone")
