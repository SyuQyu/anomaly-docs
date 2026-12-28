import sys,json
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
src,out=sys.argv[1],sys.argv[2]
im=Image.open(src).convert('L')
_a=np.asarray(im).copy()
for _y in range(572,586): _a[_y,135:165]=_a[570,135:165]
im=Image.fromarray(_a)
def smooth(s):
    big=im.resize((int(im.width*s*2),int(im.height*s*2)),Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.6*s))
    a=np.asarray(big,dtype=np.float32)/255
    a=np.clip((a-.5)*3.2+.5,0,1)
    return Image.fromarray((a*255).astype('uint8')).resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
def poly(s,pts,size):
    m=Image.new('L',(size[0]*2,size[1]*2),0);ImageDraw.Draw(m).polygon([(x*s*2,y*s*2) for x,y in pts],fill=255);return m.resize(size,Image.LANCZOS)
cx,cy=325.5,570.0
s=1.2
A=smooth(s)
tri=[(250,60),(860,440),(860,620),(560,620),(520,560),(520,359),(500,347.5),(495,345),(360,270),(360,520),(330,570),(290,592),(238,592),(236,588),(262,560),(280,500),(280,60)]
def cut(pts,box):
    m=poly(s,pts,A.size)
    a=np.minimum(np.asarray(A),np.asarray(m))
    return Image.fromarray(a).crop([int(round(v*s)) for v in box])
P={}
P['T1']=([(280,120),(289,145-16),(360,272),(362,520),(330,575),(290,597),(236,593),(238,587),(262,560),(280,500)],(230,140,362,600))
P['T2']=([(283,134),(353,260),(496,344.5),(507,350.5),(665,446),(810,447),(300,130)],(284,140,800,450))
P['T3']=([(664,444),(810,444),(810,500),(560,600),(560,560),(600,470)],(566,440,800,578))
P['J1']=([(400,381),(413,381.6),(494,344.8),(507,351),(520,351),(520,572),(400,572)],(406,340,512,572))
r=184
P['J2']=([(cx-2,cy+60),(400,568),(520,568),(520,760),(cx-2,760)],(cx-r,cy-r,cx+r,cy+r))
P['J3']=([(cx+2,cy+60),(cx+2,760),(130,760),(130,440),(178,471),(256,519),(243,560),(236.5,586),(238,591.5),(262,632)],(cx-r,cy-r,cx+r,cy+r))
pos={'J2':(2,2),'J3':(448,2),'T1':(896,2-0),'T2':(2,448),'J1':(630,448),'T3':(2,826)}
sheet=Image.new('RGBA',(1024,1024),(255,255,255,0));info={}
for k,(pts,box) in P.items():
    c=cut(pts,box);w=Image.new('RGBA',c.size,(255,255,255,0));w.putalpha(c)
    if k=='T1' and pos[k][0]+c.width>1024:
        pos[k]=(1024-c.width,pos[k][1])
    sheet.paste(w,pos[k]);info[k]=dict(rect=[*pos[k],c.width,c.height],box=[box[0],box[1],box[2]-box[0],box[3]-box[1]])
sheet.save(out+'/sheet.png')
s=1.46;F=smooth(s)
bx=(120,95,820,795)
f=F.crop([int(round(v*s)) for v in bx]).resize((1024,1024),Image.LANCZOS)
w=Image.new('RGBA',(1024,1024),(255,255,255,0));w.putalpha(f);w.save(out+'/full.png')
bg=Image.new('L',(1024,1024),0);bg.paste(f.resize((640,640),Image.LANCZOS),(192,192))
g=np.asarray(bg.filter(ImageFilter.GaussianBlur(14)),dtype=np.float32)*.55+np.asarray(bg.filter(ImageFilter.GaussianBlur(46)),dtype=np.float32)*.9
g=Image.fromarray(np.clip(g,0,255).astype('uint8')).resize((512,512),Image.LANCZOS)
w=Image.new('RGBA',(512,512),(255,255,255,0));w.putalpha(g);w.save(out+'/glow.png')
n=256;y,x=np.mgrid[0:n,0:n];d=np.hypot(x-127.5,y-127.5)/127.5
v=np.clip(1-d,0,1)**2.6*.75+np.clip(1-d/.22,0,1)**1.2*.6
w=Image.new('RGBA',(n,n),(255,255,255,0));w.putalpha(Image.fromarray((np.clip(v,0,1)*255).astype('uint8')));w.save(out+'/spark.png')
json.dump(info,open(out+'/info.json','w'));print(json.dumps(info))
c=Image.new('RGB',(1400,700),(0,0,0))
col=dict(T1=(255,90,90),T2=(90,255,90),T3=(90,140,255),J1=(255,220,80),J2=(255,90,255),J3=(90,255,255))
re=Image.new('RGB',(840,840),(0,0,0))
for k,i in info.items():
    p=sheet.crop([i['rect'][0],i['rect'][1],i['rect'][0]+i['rect'][2],i['rect'][1]+i['rect'][3]])
    re.paste(Image.new('RGB',p.size,col[k]),(int(round((i['box'][0]-120)*1.2)),int(round((i['box'][1]-95)*1.2))),p.getchannel('A'))
c.paste(re.resize((700,700)),(0,0));ff=Image.new('RGB',(1024,1024));ff.paste((225,225,225),(0,0),Image.open(out+'/full.png').getchannel('A'));c.paste(ff.resize((700,700)),(700,0));c.save(out+'/check.png')
orig=np.asarray(im,dtype=float)[95:795,120:820];mine=np.asarray(f.resize((700,700),Image.LANCZOS),dtype=float)
print('full vs original mean diff',abs(orig-mine).mean()/255)
u=np.zeros((840,840))
for k,i in info.items():
    a=np.asarray(sheet.getchannel('A').crop([i['rect'][0],i['rect'][1],i['rect'][0]+i['rect'][2],i['rect'][1]+i['rect'][3]]),dtype=float)
    x=int(round((i['box'][0]-120)*1.2));y=int(round((i['box'][1]-95)*1.2));u[y:y+a.shape[0],x:x+a.shape[1]]=np.maximum(u[y:y+a.shape[0],x:x+a.shape[1]],a)
q=np.asarray(f.resize((840,840),Image.LANCZOS),dtype=float);dd=abs(u-q);print('pieces vs full',dd.mean()/255,(dd>128).sum(),np.argwhere(dd>128)[:5]/1.2+[95,120])
