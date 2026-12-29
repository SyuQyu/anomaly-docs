import sys,numpy as np
from PIL import Image,ImageFilter
im=Image.open(sys.argv[1]).convert("RGB"); a=np.asarray(im).astype(float)
P=520; cx,cy,R=425,560,690
b=np.pad(a,((P,P),(P,P),(0,0)),mode="reflect")
bl=np.asarray(Image.fromarray(b.astype("uint8")).filter(ImageFilter.GaussianBlur(22))).astype(float)
h,w=b.shape[:2]; y,x=np.mgrid[0:h,0:w]; X=x-P; Y=y-P
out=np.maximum(np.maximum(-X,X-1023),np.maximum(-Y,Y-1023)); 
k=np.clip((out+34)/40,0,1)[...,None]; c=b*(1-k)+bl*k
fade=np.clip(1-np.maximum(out+34,0)/210,0,1)[...,None]**1.4; c=c*fade+np.array([9,8,8])*(1-fade)
r=np.hypot(X-cx,Y-cy)/R; v=np.clip((1.0-r)/.1,0,1)[...,None]; v=v*v*(3-2*v); c=c*(.12+.88*v)
S=int(R*1.02); q=c[cy+P-S:cy+P+S,cx+P-S:cx+P+S]
Image.fromarray(np.clip(q,0,255).astype("uint8")).resize((1024,1024),Image.LANCZOS).save("h/globe.png")
m=np.full((256,256),255,"uint8"); Image.fromarray(m).convert("RGB").save("h/globe_mask.png")
