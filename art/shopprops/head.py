import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mats import *
HERE=os.path.dirname(os.path.abspath(__file__)); B=bmesh.new
def start(): bpy.ops.wm.read_factory_settings(use_empty=True); random.seed(7)
def finish(n):
    for o in bpy.data.objects:
        if o.type=="MESH": o.data.calc_loop_triangles(); print("TRIS",o.name,len(o.data.loop_triangles))
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE,"out",n+".blend"))
