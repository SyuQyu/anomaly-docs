import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from head import *
start()
grey=painted("PostGrey","5F635E","4A4D49",cut=.56,edge=.03,rough=.6); green=painted("PostGreen","2F4236","24352B",cut=.6,edge=.035,rough=.55)
steel=metal("Steel","77736D","5C3823",.55,.08); tray=painted("Tray","8C8C82","77776E",cut=.61,edge=.025,rough=.55); planks=wood("Planks","5A4029","33241A")
red=painted("SignRed","7A1E17","5A150F",cut=.62,edge=.03,rough=.55); trim=painted("Trim","A8812C","8A6820",cut=.6,edge=.02,rough=.5)
def peg():
    s=T("Peg"); base=s.scale(s.mix(s.noise(1.2,.35,.65),"545850","42463F"),s.noise(7,.3,.7,a=.75,b=1.2))
    x=s.N("ShaderNodeSeparateXYZ"); s.L(s.tc,x.inputs[0])
    def cell(o):
        q=s.N("ShaderNodeMath"); q.operation="PINGPONG"; s.L(o,q.inputs[0]); q.inputs[1].default_value=.2; r=s.N("ShaderNodeMath"); r.operation="POWER"; s.L(q.outputs[0],r.inputs[0]); r.inputs[1].default_value=2; return r.outputs[0]
    a=s.N("ShaderNodeMath"); a.operation="ADD"; s.L(cell(x.outputs["X"]),a.inputs[0]); s.L(cell(x.outputs["Z"]),a.inputs[1]); base=s.mix(s.rng(a.outputs[0],.0021,.0034,1,0),base,"0B0B0A")
    return s.done(base,s.noise(3.2,.62,.68,det=12),.6,.85,.1,.3)
pegm=peg()
def bolt(b,p,r=.05,ax="Y"): cyl(b,p,r,.05,RX(pi/2) if ax=="Y" else RY(pi/2),6)
def bar(b,p,q,w,t):
    p,q=Vector(p),Vector(q); d=q-p; M=d.to_track_quat("Z","Y").to_matrix().to_4x4(); box(b,(p+q)/2,(w,t,d.length),M)
def old(n,w,H):
    O=[]; hw=w/2; yf,yb=-1.02,1.02; b=B()
    for sx in (-1,1):
        for y,top in ((yf,10.98),(yb,9.1)):
            s=1 if y>0 else -1
            box(b,(sx*(hw-.13),y+s*.05,top/2),(.26,.05,top),None,0,.008); box(b,(sx*(hw-.025),y-s*.06,top/2),(.05,.22,top),None,0,.008); box(b,(sx*(hw-.13),y-s*.03,.03),(.36,.34,.06),None,0,.01)
        for z in H: box(b,(sx*(hw-.1),0,z-.2),(.05,2.0,.17),None,0,.008)
        bar(b,(sx*(hw-.07),-.95,.5),(sx*(hw-.07),.95,2.5),.12,.03); bar(b,(sx*(hw-.07),.95,6.7),(sx*(hw-.07),-.95,8.4),.12,.03)
        bar(b,(sx*(hw-.07),.98,8.95),(sx*(hw-.07),-.95,10.5),.12,.04)
    for z in H:
        for y in (yf-.035,yb+.02): box(b,(0,y,z-.13),(w-.04,.05,.2),None,0,.01)
    bar(b,(-hw+.1,yb+.09,.5),(hw-.1,yb+.09,8.5),.14,.03); bar(b,(hw-.1,yb+.12,.5),(-hw+.1,yb+.12,8.5),.14,.03)
    O.append(obj("a",b,[grey],angle=30)); b=B()
    for z in H:
        for sx in (-1,1): bolt(b,(sx*(hw-.13),yf-.08,z-.13))
    cyl(b,(0,yb+.15,4.5),.07,.05,RX(pi/2),6); [bolt(b,(sx*(hw-.16),yf-.24,z),.06) for sx in (-1,1) for z in (10.28,10.76)]; O.append(obj("a",b,[steel],angle=40)); b=B()
    for z in H:
        for i in range(3): box(b,(random.uniform(-.02,.02),-.66+i*.66,z-.06),(w-.18,.62,.12),RX(random.uniform(-.01,.01)),0,.015)
    O.append(obj("a",b,[planks],angle=30)); b=B()
    for i,z in enumerate((10.29,10.76)): box(b,(random.uniform(-.03,.03),yf-.15,z),(w+random.uniform(-.02,.04),.12,.46),RY(random.uniform(-.003,.003)),0,.02)
    O.append(obj("a",b,[red],angle=30)); return join(n,O)
def new(n,w,H,mid):
    O=[]; hw=w/2; yf,yb=-.98,.98; b=B()
    for sx in (-1,1):
        box(b,(sx*(hw-.15),yf,5.5),(.3,.24,11.0),None,0,.03); box(b,(sx*(hw-.15),yb,4.85),(.3,.24,9.7),None,0,.03); box(b,(sx*(hw-.15),0,.1),(.34,2.24,.2),None,0,.03)
        for z in H: box(b,(sx*(hw-.13),0,z-.17),(.08,1.8,.2),None,0,.01)
        bar(b,(sx*(hw-.15),.95,9.6),(sx*(hw-.15),-.9,10.6),.16,.08)
    if mid: box(b,(0,yb-.02,4.85),(.26,.18,9.7),None,0,.03)
    box(b,(0,yb,9.6),(w-.5,.2,.2),None,0,.02); box(b,(0,yf+.1,.3),(w-.5,.08,.5),None,0,.02)
    O.append(obj("a",b,[green],angle=30)); b=B()
    for z in H: box(b,(0,0,z-.04),(w-.36,1.92,.08),None,0,.012); box(b,(0,yf-.06,z-.1),(w-.56,.06,.24),None,0,.016)
    k=3 if mid else 2; dw=(w-.6)/k
    for i in range(k): box(b,((i-(k-1)/2)*dw,yf+.02,.92),(dw-.06,.1,.68),None,0,.025)
    O.append(obj("a",b,[tray],angle=30)); b=B()
    for i in range(k):
        x=(i-(k-1)/2)*dw; box(b,(x,yf-.1,.98),(.62,.05,.07),None,0,.012); [box(b,(x+s*.28,yf-.06,.98),(.05,.08,.06)) for s in (-1,1)]
    for sx in (-1,1):
        for z in H: bolt(b,(sx*(hw-.15),yf-.13,z-.12),.055)
        for z in (10.22,10.8): bolt(b,(sx*(hw-.15),yf-.3,z),.065)
    O.append(obj("a",b,[steel],angle=40)); b=B(); box(b,(0,yb-.02,5.0),(w-.4,.04,9.0)); O.append(obj("a",b,[pegm],smooth=False)); b=B()
    box(b,(0,yf-.19,10.51),(w-.12,.1,.9),None,0,.01); O.append(obj("a",b,[red],angle=30)); b=B()
    for z in (10.03,10.99): box(b,(0,yf-.21,z),(w,.2,.08),None,0,.015)
    for s in (-1,1): box(b,(s*(hw-.02),yf-.21,10.51),(.08,.2,1.0),None,0,.015)
    O.append(obj("a",b,[trim],angle=30)); return join(n,O)
old("Shelf1",6.6,(.63,2.62,4.61,6.6,8.58)); N=(1.48,3.42,5.37,7.31,9.2); new("Shelf2",6.6,N,False); new("Shelf3",10.1,N,True); finish("shelf")
