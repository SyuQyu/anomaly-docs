from kit import *
def lin(h): return tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
class T:
    def __init__(s,n):
        s.m=bpy.data.materials.new(n); s.m.use_nodes=True; s.t=s.m.node_tree; s.p=s.t.nodes["Principled BSDF"]; s.L=s.t.links.new; s.tc=s.N("ShaderNodeTexCoord").outputs["Object"]
    def N(s,k): return s.t.nodes.new(k)
    def noise(s,sc,lo,hi,det=9,a=0,b=1,st=None):
        n=s.N("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=sc; n.inputs["Detail"].default_value=det; n.inputs["Roughness"].default_value=.68
        v=s.tc
        if st: q=s.N("ShaderNodeMapping"); q.inputs["Scale"].default_value=st; s.L(v,q.inputs[0]); v=q.outputs[0]
        s.L(v,n.inputs["Vector"]); return s.rng(n.outputs["Fac"],lo,hi,a,b)
    def rng(s,x,lo,hi,a=0,b=1):
        r=s.N("ShaderNodeMapRange"); r.inputs["From Min"].default_value=lo; r.inputs["From Max"].default_value=hi; r.inputs["To Min"].default_value=a; r.inputs["To Max"].default_value=b; s.L(x,r.inputs["Value"]); return r.outputs[0]
    def math(s,op,a,b):
        q=s.N("ShaderNodeMath"); q.operation=op; q.use_clamp=True
        for i,x in enumerate((a,b)):
            if isinstance(x,(int,float)): q.inputs[i].default_value=x
            else: s.L(x,q.inputs[i])
        return q.outputs[0]
    def mix(s,f,a,b):
        x=s.N("ShaderNodeMix"); x.data_type="RGBA"; s.L(f,x.inputs["Factor"])
        for i,c in ((6,a),(7,b)):
            if isinstance(c,str): x.inputs[i].default_value=lin(c)
            else: s.L(c,x.inputs[i])
        return x.outputs[2]
    def scale(s,c,k):
        q=s.N("ShaderNodeVectorMath"); q.operation="SCALE"; s.L(c,q.inputs[0]); s.L(k,q.inputs["Scale"]); return q.outputs[0]
    def edge(s,rad=.035,lo=.996,hi=.9):
        b=s.N("ShaderNodeBevel"); b.inputs["Radius"].default_value=rad; b.samples=8; g=s.N("ShaderNodeNewGeometry"); d=s.N("ShaderNodeVectorMath"); d.operation="DOT_PRODUCT"; s.L(b.outputs[0],d.inputs[0]); s.L(g.outputs["Normal"],d.inputs[1]); return s.rng(d.outputs["Value"],lo,hi)
    def up(s,k):
        g=s.N("ShaderNodeNewGeometry"); q=s.N("ShaderNodeSeparateXYZ"); s.L(g.outputs["Normal"],q.inputs[0]); return s.rng(q.outputs["Z"],.3,1,0,k)
    def done(s,col,wear,ra,rb,ma,mb,bump=.3,ao=.35,dust=.4):
        col=s.mix(s.up(dust),col,"4F463A"); a=s.N("ShaderNodeAmbientOcclusion"); a.inputs["Distance"].default_value=ao; a.samples=8
        col=s.scale(col,s.rng(a.outputs["AO"],0,1,.22,1)); s.L(col,s.p.inputs["Base Color"]); s.L(s.rng(wear,0,1,ra,rb),s.p.inputs["Roughness"]); s.L(s.rng(wear,0,1,ma,mb),s.p.inputs["Metallic"])
        b=s.N("ShaderNodeBump"); b.inputs["Strength"].default_value=bump; b.inputs["Distance"].default_value=.02; h=s.math("ADD",s.noise(26,.3,.7,b=.4),s.math("MULTIPLY",s.math("SUBTRACT",1,wear),.6)); s.L(h,b.inputs["Height"]); s.L(b.outputs[0],s.p.inputs["Normal"]); return s.m
def painted(n,a,b,chip="6B4530",bare="77736C",cut=.6,rough=.5,edge=.035,stripe=None,amount=1.0,streak=.5,ao=.35):
    s=T(n); base=s.mix(s.noise(2.2,.35,.65),a,b)
    if stripe:
        x=s.N("ShaderNodeSeparateXYZ"); s.L(s.tc,x.inputs[0]); q=s.N("ShaderNodeMath"); q.operation="ADD"; s.L(x.outputs["X"],q.inputs[0]); s.L(x.outputs["Z"],q.inputs[1]); f=s.N("ShaderNodeMath"); f.operation="MULTIPLY"; s.L(q.outputs[0],f.inputs[0]); f.inputs[1].default_value=1/stripe[1]; g=s.N("ShaderNodeMath"); g.operation="FRACT"; s.L(f.outputs[0],g.inputs[0]); base=s.mix(s.rng(g.outputs[0],.49,.51),base,stripe[0])
    base=s.scale(base,s.noise(9,.3,.7,a=.72,b=1.18)); base=s.mix(s.noise(5,.5,.8,b=streak,st=(3.2,3.2,.35)),base,"2A1C14")
    e=s.math("MULTIPLY",s.edge(edge),s.noise(7,.4,.56)); c=s.noise(3.4,cut,cut+.035,det=12); w=s.math("MULTIPLY",s.math("MAXIMUM",e,c),amount)
    under=s.mix(s.noise(11,.4,.6),chip,bare); return s.done(s.mix(w,base,under),w,rough,.72,.05,.55,ao=ao)
def metal(n,a,b,cut=.5,soft=.1,ra=.38,rb=.85,ma=.85,mb=.2,sc=3,bump=.35,dust=.35):
    s=T(n); w=s.noise(sc,cut-soft,cut+soft,det=12); c=s.scale(s.mix(w,a,b),s.noise(14,.3,.7,a=.65,b=1.25)); e=s.math("MULTIPLY",s.edge(.02),s.noise(8,.4,.6,b=.6)); return s.done(s.mix(e,c,"9A948A"),w,ra,rb,ma,mb,bump,dust=dust)
def wood(n,a,b):
    s=T(n); g=s.noise(3,.35,.68,det=12,st=(5,5,.45)); c=s.mix(g,a,b); c=s.scale(c,s.noise(18,.3,.7,a=.6,b=1.3,st=(4,4,.25))); e=s.math("MULTIPLY",s.edge(.03),s.noise(6,.4,.6,b=.7)); return s.done(s.mix(e,c,"8A7458"),g,.75,.9,0,0,.6)
def paper(n,a,b): 
    s=T(n); g=s.noise(2.5,.45,.75); return s.done(s.scale(s.mix(g,a,b),s.noise(12,.3,.7,a=.88,b=1.06)),g,.85,.95,0,0,.15,dust=.05,ao=.08)
def text(t,size,M,m,font="C:/Windows/Fonts/impact.ttf",ext=.008,res=2):
    cu=bpy.data.curves.new("t","FONT"); cu.body=t; cu.font=bpy.data.fonts.load(font); cu.size=size; cu.extrude=ext; cu.resolution_u=res; cu.align_x="CENTER"; cu.align_y="CENTER"; o=bpy.data.objects.new("t",cu); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); me.transform(M@RX(pi/2)); q=bpy.data.objects.new("Text",me); bpy.context.scene.collection.objects.link(q); me.materials.clear(); me.materials.append(m); return q
def join(n,L):
    bpy.ops.object.select_all(action="DESELECT"); [o.select_set(True) for o in L]; bpy.context.view_layer.objects.active=L[0]; bpy.ops.object.join(); o=L[0]; o.name=n; o.data.name=n; return o
TR=lambda x,y,z:Matrix.Translation((x,y,z))
