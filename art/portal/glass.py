import numpy as np,random,math
from PIL import Image,ImageDraw,ImageFilter
rng=random.Random(4); W,H=2048,1024
def noise(sc,seed):
    r=np.random.default_rng(seed); o=np.zeros((H,W)); amp=1
    for k in range(6):
        g=r.random((max(2,int(sc*2**k)),max(4,int(sc*2**(k+1))))); g=np.concatenate([g,g[:,:1]],1); im=Image.fromarray((g*255).astype("uint8")).resize((W,H),Image.BICUBIC); o+=amp*np.asarray(im)/255; amp*=.55
    return (o-o.min())/(o.max()-o.min())
g=noise(3,1); g2=noise(9,2); y=np.linspace(0,1,H)[:,None]
A=np.clip((g-.5)*1.5,0,1)*.5+np.clip(g2-.55,0,1)*.5+np.clip((y-.68)*2.6,0,.75)*(.5+.8*g2)+np.clip((.22-y)*3,0,.6)*(.5+g2)
L=Image.new("L",(W,H),0); D=ImageDraw.Draw(L)
def crack(x,y,a,l,w,dp=0):
    while l>0:
        s=rng.uniform(14,34); a+=rng.uniform(-.38,.38); nx,ny=x+s*math.cos(a),y+s*math.sin(a); D.line((x,y,nx,ny),fill=255,width=max(1,int(w))); x,y=nx,ny; l-=s; w*=.96
        if rng.random()<.2 and dp<3: crack(x,y,a+rng.choice((-1,1))*rng.uniform(.5,1.1),l*.55,w*.7,dp+1)
for cx,cy,m in ((1130,230,9),(1420,250,8),(1720,330,6)):
    for k in range(m): crack(cx,cy,2*math.pi*k/m+rng.uniform(-.2,.2),rng.uniform(110,300),2.6)
    for rr in (26,60,105):
        p=[(cx+rr*rng.uniform(.75,1.2)*math.cos(q*.55),cy+rr*rng.uniform(.75,1.2)*math.sin(q*.55)) for q in range(12)]
        for q in range(11):
            if rng.random()<.7: D.line((*p[q],*p[q+1]),fill=220,width=2)
hp=Image.new("L",(W,H),0)
def handp(cx,cy,s,rot,fl):
    t=Image.new("L",(400,400),0); q=ImageDraw.Draw(t); q.ellipse((140,190,265,320),fill=210)
    for (a,l,w) in ((-24*fl,135,27),(-9*fl,165,29),(5*fl,168,29),(20*fl,140,25),(62*fl,105,29)):
        r_=math.radians(a); bx,by=202+58*math.sin(r_),250-52*math.cos(r_)
        for k in range(14): u=k/13; x_,y_=bx+math.sin(r_)*l*u,by-math.cos(r_)*l*u; e=w/2*(1.12 if k in (0,5,9,13) else .86); q.ellipse((x_-e,y_-e,x_+e,y_+e),fill=int(rng.uniform(150,235)))
    for k in range(3): q.line((150+k*40,320,150+k*40+rng.uniform(-8,8),392),fill=90,width=18)
    t=t.filter(ImageFilter.GaussianBlur(3)).rotate(rot).resize((int(400*s),int(400*s))); hp.paste(t,(int(cx-200*s),int(cy-200*s)))
for a in ((170,560,.72,16,1),(1890,530,.72,-14,-1),(730,640,.6,12,1),(1330,560,.6,-18,-1),(1560,470,.6,8,1)): handp(*a)
hv=np.asarray(hp)/255*(.5+.7*g2); ck=np.asarray(L)/255; ckb=np.asarray(L.filter(ImageFilter.GaussianBlur(5)))/255
al=np.clip(A*.9+.05,0,.93); base=np.stack([.09+.10*g2,.075+.075*g2,.055+.05*g2],-1)
C=base*(1-hv[...,None]*.85)+np.array([.62,.58,.5])*hv[...,None]*.85; al=np.maximum(al,hv*.8); cc=np.clip(ck+ckb*.35,0,1)[...,None]; C=C*(1-cc)+np.array([.42,.40,.36])*cc; al=np.maximum(al,np.clip(ck*.75+ckb*.15,0,1))
Image.fromarray((np.dstack([C,al]).clip(0,1)*255).astype("uint8"),"RGBA").save("h/glass.png")
n=512; y,x=np.mgrid[0:n,0:n]; x=(x+.5)/n*2-1; y=(y+.5)/n*2-1; r=np.hypot(x,y)+1e-6; t=np.arctan2(y,x); l=np.log(r+.05); f=lambda k,w,p:.5+.5*np.sin(k*t+w*l+p)
v=.6*f(2,6,0)**3+.4*f(5,10,1.3)**4+.25*f(9,-6,2)**5; v=v*(.3+.9*np.exp(-r*1.8)); core=np.exp(-(r/.13)**2)
c=np.clip(np.stack([.03+.62*v**1.4,.018+.17*v**1.8,.012+.05*v**2],-1)*(1-core[...,None]*.95),0,1)**(1/1.5); Image.fromarray((c*255).astype("uint8")).save("h/vortex.png")
