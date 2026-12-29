import sys,os,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import re
HERE=os.path.dirname(os.path.abspath(__file__)); src=open(os.path.join(HERE,"model_h.py")).read()
bpy.ops.wm.open_mainfile(filepath=os.path.join(HERE,"h","portal.blend")); random.seed(21)
pre=re.search(r"^LEAN=.*$|^.*LEAN=.*$",src,re.M).group(0); up_=re.search(r"^.*\bup=.*$",src,re.M).group(0)
fn=src[src.index("def letters("):src.index("b1=letters(")].replace("if i==14: jit=.5; dz=-.3","if i==17: jit=.2; dz=-.06").replace("gap=size*.12","gap=size*.09").replace("size*.36); O.append(None)","size*.3); O.append(None)")
CZ=4.9; exec(up_); exec(pre) if pre!=up_ else None; exec(fn)
SZ=1.06; b1=letters("CAR REPAIR ANOMALY",SZ,5.66,-1); b2=letters("CAR REPAIR ANOMALY",SZ,5.66,1); me=bpy.data.meshes.new("t"); b2.to_mesh(me); b1.from_mesh(me)
n=bpy.data.meshes.new("Letters2"); b1.to_mesh(n)
for v in n.vertices:
    a=math.atan2(v.co.z,v.co.x); k=1+.012*math.sin(3*a+1)+.009*math.sin(7*a); v.co.x*=k; v.co.z*=k; v.co.y+=.09*math.sin(2*a+.6)
n.transform(up@LEAN); o=bpy.data.objects["Letters"]; n.materials.append(o.data.materials[0])
print("DONE old",[tuple(round(q,2) for q in o.dimensions)],o.matrix_world.translation[:]); o.data=n; bpy.context.view_layer.update(); print("DONE new",o.dimensions[:])
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE,"h","portal.blend"))
