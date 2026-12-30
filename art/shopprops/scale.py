import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from head import *
start()
case=painted("Case","56665C","435047",cut=.6,edge=.04,rough=.5); dark=painted("Bezel","1B1C1B","121312",cut=.66,edge=.02,rough=.6); steel=metal("Steel","77736D","5C3823",.55,.08); scr=metal("Screen","050706","070908",ra=.18,rb=.3,ma=0,mb=0,dust=0); haz=painted("Hazard","C99A22","B08218",cut=.6,edge=.02,stripe=("17140F",.34)); brass=metal("Brass","C9A052","8A6630",.55,.1,ra=.32,rb=.6,ma=.9,mb=.7,sc=5); ink=painted("Stencil","D8CDB2","BCAF92",cut=.6,amount=.8,chip="435047",bare="435047",edge=.002,streak=.2,ao=.03); dink=paper("Ink","1A1510","120E0A"); rb=painted("BtnRed","8E2018","6E1812",edge=.02,cut=.7); gb=painted("BtnGreen","2F6B3A","24552D",edge=.02,cut=.7); yb=painted("BtnYellow","C08F1E","A67A18",edge=.02,cut=.7); rub=metal("Rubber","121110","191614",ra=.8,rb=.95,ma=0,mb=0)
O=[]; fo="C:/Windows/Fonts/arialbd.ttf"
b=B(); [box(b,(s*1.75,-.06,0),(.34,.12,3.5),None,0,.015) for s in (-1,1)]; O.append(obj("a",b,[steel],angle=30))
b=B(); box(b,(0,-.42,0),(4.7,.62,2.75),None,0,.07)
F=[(-.12,1.42),(-1.12,1.24),(-1.12,1.16),(-.12,1.34)]; V=[[b.verts.new((s*2.42,y,z)) for y,z in F] for s in (-1,1)]; [b.faces.new(v) for v in V]; [b.faces.new((V[0][i],V[0][(i+1)%4],V[1][(i+1)%4],V[1][i])) for i in range(4)]
for s in (-1,1):
    f=[[b.verts.new((s*x,y,z)) for y,z in ((-.7,1.3),(-1.1,1.2),(-.72,.35))] for x in (2.36,2.42)]; [b.faces.new(g) for g in f]; [b.faces.new((f[0][i],f[0][(i+1)%3],f[1][(i+1)%3],f[1][i])) for i in range(3)]
O.append(obj("a",b,[case],angle=30))
b=B(); cx,cz,w,h=-.52,.22,3.3,1.62; yy=-.73
for z in (cz+h/2+.07,cz-h/2-.07): box(b,(cx,yy-.05,z),(w+.28,.16,.14),None,0,.025)
for x in (cx-w/2-.07,cx+w/2+.07): box(b,(x,yy-.05,cz),(.14,.16,h),None,0,.025)
O.append(obj("a",b,[dark],angle=30)); b=B(); box(b,(cx,yy-.005,cz),(w,.03,h)); O.append(obj("a",b,[scr],smooth=False))
b=B(); [cyl(b,(cx+sx*(w/2+.07),yy-.14,cz+sz*(h/2+.07)),.032,.03,RX(pi/2),6) for sx in (-1,1) for sz in (-1,1)]
[cyl(b,(sx*2.2,yy-.01,sz*1.22),.05,.04,RX(pi/2),6) for sx in (-1,1) for sz in (-1,)]; [cyl(b,(s*1.75,-.14,z),.075,.06,RX(pi/2),6) for s in (-1,1) for z in (1.62,-1.62)]
for x in (1.45,2.0): cyl(b,(x,yy-.03,.98),.15,.07,RX(pi/2),16)
for z in (.42,-.05,-.52): cyl(b,(1.45,yy-.02,z),.17,.05,RX(pi/2),16)
cyl(b,(1.1,-.42,-1.5),.17,.26,None,8); tube(b,[(1.1+.0*i,-.42+.42*(1-math.cos(pi/2*i/6)) if i>0 else -.42,-2.05-.42*math.sin(pi/2*i/6)) for i in range(7)],.09,8); cyl(b,(1.1,-.42,-1.82),.09,.5,None,8); cyl(b,(1.1,-.04,-2.47),.18,.08,RX(pi/2),10); O.append(obj("a",b,[steel],angle=40))
b=B(); cyl(b,(1.45,yy-.1,.98),.1,.12,RX(pi/2),14,r2=.07); cyl(b,(1.45,yy-.07,.42),.12,.1,RX(pi/2),14,bev=.015); O.append(obj("a",b,[gb],angle=40)); b=B(); cyl(b,(2.0,yy-.1,.98),.1,.12,RX(pi/2),14,r2=.07); cyl(b,(1.45,yy-.07,-.52),.12,.1,RX(pi/2),14,bev=.015); O.append(obj("a",b,[rb],angle=40)); b=B(); cyl(b,(1.45,yy-.07,-.05),.12,.1,RX(pi/2),14,bev=.015); O.append(obj("a",b,[yb],angle=40))
for t,z in (("ZERO",.42),("TARE",-.05),("HOLD",-.52)): O.append(text(t,.17,TR(1.97,yy-.004,z),ink,fo,.002))
b=B(); box(b,(-.52,yy-.01,-1.0),(3.3,.03,.26),None,0,.008); O.append(obj("a",b,[haz],smooth=False)); b=B(); box(b,(1.72,yy-.01,-1.0),(.95,.03,.3),None,0,.01); O.append(obj("a",b,[brass],angle=30)); O.append(text("MAX 5000 KG",.135,TR(1.72,yy-.026,-1.0),dink,fo,.002))
join("ScaleUnit",O); finish("scale")
